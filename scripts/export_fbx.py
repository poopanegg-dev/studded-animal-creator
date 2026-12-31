"""FBX with the pack author's exact settings, then re-import and compare.
python bl.py export_fbx.py --blend animal.blend --out Animal.fbx"""
import bpy, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *

def facts():
    r = {'tris': sorted(tris(o) for o in meshes()), 'bones': sum(len(o.data.bones) for o in bpy.context.scene.objects if o.type == 'ARMATURE'),
         'coloured': sum(len(o.data.color_attributes) > 0 for o in meshes()), 'actions': len(bpy.data.actions)}
    P = [o.matrix_world @ v.co for o in meshes() for v in o.data.vertices]; r['height'] = round(max(p.z for p in P) - min(p.z for p in P), 3); return r

def main():
    a = args(lambda p: p.add_argument('--out', required=True)); out = os.path.abspath(a.out)
    if os.path.exists(out): sys.exit('STOP: exists, choose a new name: ' + out)
    bpy.context.scene.frame_set(0); before = facts()
    bpy.ops.object.select_all(action='SELECT')
    bpy.ops.export_scene.fbx(filepath=out, use_selection=True, object_types={'ARMATURE', 'MESH'}, apply_unit_scale=True, apply_scale_options='FBX_SCALE_UNITS',
        mesh_smooth_type='OFF', colors_type='SRGB', prioritize_active_color=True, add_leaf_bones=False, primary_bone_axis='Y', secondary_bone_axis='X',
        armature_nodetype='NULL', bake_anim=bool(bpy.data.actions), bake_anim_use_all_bones=True, bake_anim_use_nla_strips=False, bake_anim_use_all_actions=False,
        bake_anim_force_startend_keying=True, bake_anim_step=1.0, bake_anim_simplify_factor=0.0, path_mode='COPY', embed_textures=True, axis_forward='-Z', axis_up='Y')
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=out); after = facts()
    bad = [k for k in ('tris', 'bones', 'coloured') if before[k] != after[k]] + (['actions'] if before['actions'] and not after['actions'] else [])
    print('BEFORE', before); print('AFTER ', after); print('FBX', 'FAIL ' + str(bad) if bad else 'OK', out)
    if bad: sys.stdout.flush(); os._exit(1)
run(main)
