"""PASS/WARN/FAIL report plus 5 views for comparison with the reference sheet.
python bl.py audit.py --blend animal.blend --views out/prefix [--stage mesh|rigged]"""
import bpy, sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
from mathutils.kdtree import KDTree
from collections import Counter
bad = 0
def say(level, text):
    global bad; bad += level == 'FAIL'; print(f'{level:4} {text}')

def main():
    a = args(lambda p: (p.add_argument('--views'), p.add_argument('--stage', default='rigged', choices=['mesh', 'rigged'])))
    sc = bpy.context.scene; ms = meshes(); total = sum(map(tris, ms)); body = max(ms, key=tris)
    say('PASS' if 3900 <= total <= 12000 else 'WARN', f'{total} triangles (target 4,000-12,000)')
    for o in ms:
        m = o.data; n = tris(o)
        if n > 20000: say('FAIL', f'{o.name}: {n} triangles, Roblox limit is 20,000 per mesh')
        d = sum(p.area < 1e-9 for p in m.polygons); d and say('WARN', f'{o.name}: {d} degenerate faces')
        ec = Counter(k for p in m.polygons for k in p.edge_keys); b = sum(v == 1 for v in ec.values()); nm = sum(v > 2 for v in ec.values())
        if o == body: say('PASS' if b + nm <= 80 else 'WARN', f'{o.name}: {b} open, {nm} non-manifold edges (pack: 0-71)')
        if any(abs(s - 1) > 1e-4 for s in o.scale): say('FAIL', f'{o.name}: scale not applied')
        if len([s for s in o.material_slots if s.material]) > 1: say('FAIL', f'{o.name}: more than one material, Studio would split it')
    m = body.data; c = m.color_attributes.get('Col')
    say('PASS' if c and m.color_attributes.active_color == c else 'FAIL', f'{body.name}: active vertex colour "Col"')
    if any(x.type == 'TEX_IMAGE' for s in body.material_slots if s.material for x in s.material.node_tree.nodes): say('FAIL', 'body has a texture: it would hide the studs')
    kd = KDTree(len(m.vertices)); [kd.insert(v.co, v.index) for v in m.vertices]; kd.balance()
    q = 100 * sum(kd.find((-v.co.x, v.co.y, v.co.z))[2] < .01 for v in m.vertices) / len(m.vertices)
    say('PASS' if q > 98 else 'WARN', f'{q:.0f}% mirror-symmetric (pack: 100%)')
    P = [o.matrix_world @ v.co for o in ms for v in o.data.vertices]; lo = [min(p[i] for p in P) for i in range(3)]; hi = [max(p[i] for p in P) for i in range(3)]
    say('PASS' if abs(lo[2]) < .02 else 'WARN', f'lowest point z={lo[2]:.3f}'); print('     size', [round(hi[i] - lo[i], 2) for i in range(3)])
    rigs = [o for o in sc.objects if o.type == 'ARMATURE']
    if a.stage == 'rigged':
        if len(rigs) != 1: say('FAIL', f'{len(rigs)} armatures, need 1')
        else:
            r = rigs[0]; nb = len(r.data.bones); say('PASS' if 17 <= nb <= 25 else 'WARN', f'{nb} bones (target 17-25)')
            names = {b.name for b in r.data.bones}
            for o in ms:
                g = {x.index: x.name for x in o.vertex_groups}
                w = [[x.weight for x in v.groups if x.weight > 1e-4 and g[x.group] in names] for v in o.data.vertices]
                say('PASS' if max(map(len, w)) <= 4 else 'FAIL', f'{o.name}: max {max(map(len, w))} bone influences (limit 4)')
                k = sum(not x for x in w); k and say('FAIL', f'{o.name}: {k} vertices without a bone')
                k = sum(bool(x) and abs(sum(x) - 1) > .01 for x in w); k and say('WARN', f'{o.name}: {k} vertices not normalised')
            act = r.animation_data and r.animation_data.action
            if not act: say('FAIL', 'no idle action')
            else:
                f0, f1 = map(int, act.frame_range); sec = (f1 - f0) / sc.render.fps
                say('PASS' if 8 <= sec <= 12 else 'WARN', f'idle "{act.name}" {sec:.1f} s at {sc.render.fps} fps (target 8-12 s)')
                pose = lambda f: (sc.frame_set(f), {b.name: b.matrix_basis.copy() for b in r.pose.bones})[1]
                diff = lambda A, B: max(abs(A[k][i][j] - B[k][i][j]) for k in A for i in range(4) for j in range(4))
                A, B, A1, B1 = pose(f0), pose(f1), pose(f0 + 1), pose(f1 - 1)
                say('PASS' if diff(A, B) < 1e-3 else 'FAIL', f'loop gap {diff(A, B):.5f}')
                v = max(abs((A1[k][i][j] - A[k][i][j]) - (B[k][i][j] - B1[k][i][j])) for k in A for i in range(4) for j in range(4))
                say('PASS' if v < .02 else 'WARN', f'speed jump at the loop point {v:.4f}'); sc.frame_set(f0)
                still = [b for b in names if max(diff({b: A[b]}, {b: pose(f)[b]}) for f in range(f0, f1, 20)) < 1e-4]; still and print('     bones that never move:', still); sc.frame_set(f0)
    if a.views:
        base = os.path.abspath(a.views); os.makedirs(os.path.dirname(base), exist_ok=True)
        for o in bpy.data.objects: o.hide_render = o.type != 'MESH'
        sc.render.engine = 'BLENDER_WORKBENCH'; s = sc.display.shading; s.light = 'STUDIO'; s.color_type = 'VERTEX'
        sc.view_settings.view_transform = 'Standard'; sc.render.resolution_x = sc.render.resolution_y = 640; sc.render.image_settings.file_format = 'PNG'
        w = sc.world or bpy.data.worlds.new('w'); sc.world = w; w.color = (.06, .06, .07); sc.render.film_transparent = False
        cam = bpy.data.objects.new('auditcam', bpy.data.cameras.new('auditcam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.type = 'ORTHO'
        C = (Vector(lo) + Vector(hi)) / 2; cam.data.ortho_scale = max(hi[i] - lo[i] for i in range(3)) * 1.25
        for n, d in {'1_three_quarter': (-.7, -1, .3), '2_front': (0, -1, 0), '3_back': (0, 1, 0), '4_left': (1, 0, 0), '5_right': (-1, 0, 0)}.items():
            d = Vector(d).normalized(); cam.location = C + d * 60; cam.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
            sc.render.filepath = f'{base}_{n}.png'; bpy.ops.render.render(write_still=True)
    print('RESULT', 'FAIL' if bad else 'OK'); sys.stdout.flush()
    if bad: os._exit(1)
run(main)
