"""Shared helpers. Start every script through bl.py, never with a plain `blender -b`:
python bl.py script.py [--blend file.blend] --option value"""
import bpy, sys, argparse, os
from mathutils import Vector

def args(setup):
    p = argparse.ArgumentParser(); setup(p)
    return p.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])

def meshes(): return [o for o in bpy.context.scene.objects if o.type == 'MESH']

def tris(o):
    o.data.calc_loop_triangles(); return len(o.data.loop_triangles)

def select(objs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs: o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]

def save(path):
    path = os.path.abspath(path); os.makedirs(os.path.dirname(path), exist_ok=True)
    if os.path.exists(path): sys.exit('STOP: exists, choose a new name: ' + path)
    bpy.ops.wm.save_as_mainfile(filepath=path); print('SAVED', path)

def color_material(o, name):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    c = nt.nodes.new('ShaderNodeVertexColor'); c.layer_name = 'Col'
    nt.links.new(c.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = .8
    o.data.materials.clear(); o.data.materials.append(m)

def run(main):
    """Blender exits 0 after a Python error; make failures visible."""
    import traceback
    try: main()
    except SystemExit: raise
    except BaseException: traceback.print_exc(); sys.stdout.flush(); sys.stderr.flush(); os._exit(1)
