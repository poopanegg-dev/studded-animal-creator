"""Stage B (video steps 4-5), after the hand fixes: cut in half -> mirror -> dissolve degenerate -> delete loose -> 4 studs tall.
python bl.py finish.py --blend A_fixed.blend --body Fire_Fox --out B.blend [--keep +x|-x|none] [--height 4] [--ao 0.35]
Run BEFORE rigging. --keep none for animals that are asymmetric on purpose. --ao paints soft shadows into the vertex colours."""
import bpy, bmesh, sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from mathutils.bvhtree import BVHTree

def main():
    a = args(lambda p: (p.add_argument('--body', required=True), p.add_argument('--out', required=True), p.add_argument('--keep', default='+x', choices=['+x', '-x', 'none']),
        p.add_argument('--height', type=float, default=4), p.add_argument('--ao', type=float, default=.35)))
    if any(x.type == 'ARMATURE' for x in bpy.data.objects): sys.exit('STOP: already rigged; mirroring would break the weights')
    o = bpy.data.objects[a.body]
    for m in meshes():
        select([m]); bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    if a.keep != 'none':
        xs = [v.co.x for v in o.data.vertices]; cx = (min(xs) + max(xs)) / 2
        for m in meshes():
            for v in m.data.vertices: v.co.x -= cx
        for m in meshes():
            bm = bmesh.new(); bm.from_mesh(m.data); s = 1 if a.keep == '+x' else -1; e = max(o.dimensions) * 1e-4
            bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], dist=e, plane_co=(0, 0, 0), plane_no=(s, 0, 0), clear_inner=True)
            for v in bm.verts:
                if abs(v.co.x) < e * 2: v.co.x = 0
            bm.to_mesh(m.data); bm.free(); select([m])
            k = m.modifiers.new('mirror', 'MIRROR'); k.use_clip = True; k.use_mirror_merge = True; k.merge_threshold = e * 2; k.use_mirror_u = m != o
            bpy.ops.object.modifier_apply(modifier='mirror')
    for m in meshes():
        bm = bmesh.new(); bm.from_mesh(m.data); e = max(o.dimensions) * 1e-4
        bmesh.ops.dissolve_degenerate(bm, dist=e, edges=bm.edges[:])
        seen, dup = set(), []
        for f in bm.faces:
            k = frozenset(f.verts); dup.append(f) if k in seen else seen.add(k)
        bmesh.ops.delete(bm, geom=dup, context='FACES_ONLY')
        bmesh.ops.triangulate(bm, faces=bm.faces[:])
        bmesh.ops.delete(bm, geom=[x for x in bm.edges if not x.link_faces], context='EDGES')
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
        if m == o: bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:])
        bm.to_mesh(m.data); bm.free()
        for p in m.data.polygons: p.use_smooth = False
    P = [v.co for m in meshes() for v in m.data.vertices]
    lo = [min(p[i] for p in P) for i in range(3)]; hi = [max(p[i] for p in P) for i in range(3)]; s = a.height / (hi[2] - lo[2])
    cx = 0 if a.keep != 'none' else (lo[0] + hi[0]) / 2; cy = (lo[1] + hi[1]) / 2
    for m in meshes():
        for v in m.data.vertices: v.co = ((v.co.x - cx) * s, (v.co.y - cy) * s, (v.co.z - lo[2]) * s)
        m.data.update()
    if a.ao > 0:
        me = o.data; bvh = BVHTree.FromPolygons([v.co for v in me.vertices], [p.vertices[:] for p in me.polygons]); random.seed(1)
        dirs = []
        for i in range(40):
            z = 1 - 2 * (i + .5) / 40; r = math.sqrt(1 - z * z); t = i * 2.39996; dirs.append(Vector((r * math.cos(t), r * math.sin(t), z)))
        col = me.color_attributes['Col']; reach = a.height * .3
        for p in me.polygons:
            n = p.normal
            for l in p.loop_indices:
                q = me.vertices[me.loops[l].vertex_index].co.lerp(p.center, .12) + n * .01; occ = tot = 0
                for d in dirs:
                    w = d.dot(n)
                    if w > .05:
                        tot += w; h = bvh.ray_cast(q, d, reach)
                        if h[0] is not None: occ += w * (1 - h[3] / reach)
                k = 1 - a.ao * min(1, 1.4 * occ / tot); c = col.data[l].color_srgb; col.data[l].color_srgb = (c[0] * k, c[1] * k, c[2] * (k * .85 + .15), 1)
    print('TRIS final', {m.name: tris(m) for m in meshes()}); save(a.out)
run(main)
