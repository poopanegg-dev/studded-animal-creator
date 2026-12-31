"""Turns closed or plate-like islands whose faces point inwards. Blender shows both sides, Roblox only the front.
python bl.py fix_normals.py --blend animal.blend --out animal_v2.blend   (without --out: only report)"""
import bpy, bmesh, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from mathutils.bvhtree import BVHTree

def inward(bm, skin=None):
    seen, bad = set(), []
    for f in bm.faces:
        if f in seen: continue
        st, g = [f], []; seen.add(f)
        while st:
            a = st.pop(); g.append(a)
            for e in a.edges:
                for q in e.link_faces:
                    if q not in seen: seen.add(q); st.append(q)
        gs = set(g); vol = 0; c = g[0].verts[0].co
        if skin and any(sum(q in gs for q in e.link_faces) == 1 for q0 in g for e in q0.edges):
            # open plate lying on the body (eyes): its front must look the same way as the skin behind it
            for q in g:
                hit = skin.find_nearest(q.calc_center_median())
                vol += q.calc_area() * q.normal.dot(hit[1])
            if vol < 0: bad.append(g)
            continue
        for q in g:
            v = [x.co - c for x in q.verts]
            for i in range(1, len(v) - 1): vol += v[0].dot(v[i].cross(v[i + 1]))
        if len(g) > 1 and vol < -1e-9: bad.append(g)
    return bad

def main():
    a = args(lambda p: p.add_argument('--out'))
    big = max(meshes(), key=lambda o: len(o.data.polygons))
    for o in meshes():
        bm = bmesh.new(); bm.from_mesh(o.data); skin = None
        if o != big:
            m = o.matrix_world.inverted() @ big.matrix_world
            skin = BVHTree.FromPolygons([m @ v.co for v in big.data.vertices], [p.vertices[:] for p in big.data.polygons])
        bad = inward(bm, skin)
        print('INWARD', o.name, len(bad))
        if bad and a.out:
            bmesh.ops.reverse_faces(bm, faces=[f for g in bad for f in g]); bm.normal_update(); print('AFTER ', o.name, len(inward(bm, skin))); bm.to_mesh(o.data)
        bm.free()
    if a.out:
        if os.path.exists(a.out): sys.exit('STOP: exists')
        bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(a.out))
if __name__ == '__main__': run(main)
