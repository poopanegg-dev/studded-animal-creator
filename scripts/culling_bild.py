import bpy,sys,os
from mathutils import Vector
sc=bpy.context.scene;sc.frame_set(0);sc.render.engine='BLENDER_WORKBENCH';d=sc.display.shading;d.light='STUDIO';d.color_type='VERTEX';d.show_backface_culling=True;sc.render.resolution_x=700;sc.render.resolution_y=500;sc.render.resolution_percentage=100
cam=bpy.data.objects.new('c',bpy.data.cameras.new('c'));sc.collection.objects.link(cam);sc.camera=cam;cam.data.type='ORTHO';cam.data.ortho_scale=4.6
for i,v in enumerate(((-.5,-1,.2),(.5,-1,.2))):
    v=Vector(v).normalized();cam.location=Vector((0,-2.6,2.4))+v*30;cam.rotation_euler=v.to_track_quat('Z','Y').to_euler();sc.render.filepath=os.path.abspath(sys.argv[-1]+f'_{i}.png');bpy.ops.render.render(write_still=True)
