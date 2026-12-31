"""Stage A (video steps 1-3): import -> merge by distance -> decimate -> repaint with a flat palette.
python bl.py prepare.py --input raw.glb --out A.blend --name Fire_Fox --tris 9000 --palette "#F2ECE2,#CB2244" [--turn 180]
--turn rotates around Z so that the animal looks to -Y. The raw file is never changed."""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from mathutils import Matrix
from mathutils.bvhtree import BVHTree
from mathutils.geometry import barycentric_transform
from collections import Counter

def oklab(c):
    r, g, b = [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c[:3]]
    l = (.4122 * r + .5363 * g + .0515 * b) ** (1/3); m = (.2119 * r + .6807 * g + .1074 * b) ** (1/3); s = (.0883 * r + .2817 * g + .63 * b) ** (1/3)
    return (.2105 * l + .7936 * m - .0041 * s, 1.978 * l - 2.4286 * m + .4506 * s, .0259 * l + .7828 * m - .8087 * s)

def main():
    a = args(lambda p: (p.add_argument('--input', required=True), p.add_argument('--out', required=True), p.add_argument('--name', required=True),
        p.add_argument('--tris', type=int, default=9000), p.add_argument('--palette', required=True), p.add_argument('--turn', type=float, default=0), p.add_argument('--merge', type=float, default=.0001)))
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    ext = a.input.lower().rsplit('.', 1)[-1]
    {'glb': bpy.ops.import_scene.gltf, 'gltf': bpy.ops.import_scene.gltf, 'fbx': bpy.ops.import_scene.fbx, 'obj': bpy.ops.wm.obj_import}[ext](filepath=os.path.abspath(a.input))
    ms = meshes()
    if not ms: sys.exit('STOP: no mesh in file')
    for o in ms:
        w = o.matrix_world.copy(); o.parent = None; o.matrix_world = w
    select(ms)
    if len(ms) > 1: bpy.ops.object.join()
    o = bpy.context.view_layer.objects.active
    for x in list(bpy.data.objects):
        if x != o: bpy.data.objects.remove(x)
    o.modifiers.clear(); o.matrix_world = Matrix.Rotation(math.radians(a.turn), 4, 'Z') @ o.matrix_world
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    o.name = o.data.name = a.name; print('TRIS raw', tris(o))
    src = o.data.copy(); src.calc_loop_triangles(); lt = src.loop_triangles          # colour source, full detail
    bvh = BVHTree.FromPolygons([v.co for v in src.vertices], [t.vertices[:] for t in lt])
    size = max(o.dimensions)
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.mesh.remove_doubles(threshold=size * a.merge); bpy.ops.object.mode_set(mode='OBJECT'); print('TRIS merged', tris(o))
    if tris(o) > a.tris:
        m = o.modifiers.new('d', 'DECIMATE'); m.ratio = a.tris / tris(o); m.use_collapse_triangulate = True
        bpy.ops.object.modifier_apply(modifier='d')
    print('TRIS decimated', tris(o))
    # colour lookup in the raw model: base colour texture > vertex colour > material colour
    pal = [tuple(int(h.strip().lstrip('#')[i:i+2], 16) / 255 for i in (0, 2, 4)) for h in a.palette.split(',')]; labs = [oklab(p) for p in pal]
    tex = {}
    for i, m in enumerate(src.materials):
        if not (m and m.node_tree): continue
        b = next((n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if not b: continue
        n = b.inputs['Base Color'].links[0].from_node if b.inputs['Base Color'].is_linked else None
        while n and n.type != 'TEX_IMAGE':
            l = next((l for s in n.inputs for l in s.links), None); n = l.from_node if l else None
        if n and n.image: tex[i] = ('i', n.image.size[0], n.image.size[1], n.image.pixels[:])
        else:
            c = b.inputs['Base Color'].default_value
            tex[i] = ('c', [12.92 * x if x <= .0031308 else 1.055 * x ** (1/2.4) - .055 for x in c[:3]])
    uv = src.uv_layers.active; vc = src.color_attributes.active_color
    print('COLOUR SOURCE', 'texture' if any(t[0] == 'i' for t in tex.values()) else 'vertex colour' if vc else 'material')
    def sample(p):
        hit = bvh.find_nearest(p)
        if hit[2] is None: return 0
        t = lt[hit[2]]; s = tex.get(t.material_index)
        if s and s[0] == 'i' and uv:
            A, B, C = [src.vertices[i].co for i in t.vertices]
            q = barycentric_transform(hit[0], A, B, C, *[uv.data[l].uv.to_3d() for l in t.loops])
            x = int((q.x % 1) * s[1]) % s[1]; y = int((q.y % 1) * s[2]) % s[2]; k = 4 * (y * s[1] + x); c = s[3][k:k+3]
        elif vc: c = vc.data[t.loops[0] if vc.domain == 'CORNER' else t.vertices[0]].color_srgb
        else: c = s[1] if s else (.5, .5, .5)
        L = oklab(c); return min(range(len(pal)), key=lambda i: sum((L[k] - labs[i][k]) ** 2 for k in range(3)))
    me = o.data; pick = []
    for p in me.polygons:
        vs = [me.vertices[i].co for i in p.vertices]
        pick.append(Counter([sample(p.center)] * 2 + [sample(p.center.lerp(v, .55)) for v in vs]).most_common(1)[0][0])
    # a lone face whose neighbours all agree on another colour is bake noise
    ek = {}
    for p in me.polygons:
        for k in p.edge_keys: ek.setdefault(k, []).append(p.index)
    fixed = 0
    for p in me.polygons:
        n = [pick[j] for k in p.edge_keys for j in ek[k] if j != p.index]
        if len(n) >= 3 and len(set(n)) == 1 and n[0] != pick[p.index]: pick[p.index] = n[0]; fixed += 1
    while me.color_attributes: me.color_attributes.remove(me.color_attributes[0])
    while me.uv_layers: me.uv_layers.remove(me.uv_layers[0])
    col = me.color_attributes.new('Col', 'FLOAT_COLOR', 'CORNER')
    for p in me.polygons:
        p.use_smooth = False; p.material_index = 0
        for l in p.loop_indices: col.data[l].color_srgb = (*pal[pick[p.index]], 1)
    me.color_attributes.active_color = col; color_material(o, a.name)
    used = Counter(pick); print('PALETTE faces', {a.palette.split(',')[i].strip(): used.get(i, 0) for i in range(len(pal))}, 'noise fixed', fixed)
    save(a.out)
run(main)
