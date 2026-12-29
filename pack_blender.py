import bpy, os
from mathutils import Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=os.path.abspath('web/Kuala-Perlis.glb'))
sc=bpy.context.scene
sc.unit_settings.system='METRIC'
for ob in sc.objects:
 if ob.type!='MESH':continue
 if ob.name=='Feri':
  d=Vector((-76,87.15,-2.05))
 else:
  d=sum((Vector(v) for v in ob.bound_box),Vector())/8
  d.z=0
 for v in ob.data.vertices:v.co-=d
 ob.location=d
 ob.data.update()
bpy.ops.object.select_all(action='DESELECT')
bpy.ops.import_scene.gltf(filepath=os.path.abspath('web/Collision.glb'))
for ob in bpy.context.selected_objects:
 ob.display_type='WIRE';ob.hide_render=True;ob.hide_set(True)
bpy.ops.object.select_all(action='DESELECT')
for area in bpy.context.screen.areas:
 if area.type=='VIEW_3D':
  space=area.spaces.active
  space.region_3d.view_distance=209
  space.region_3d.view_location=(-47,26,0)
  space.region_3d.view_rotation=Vector((.54,-1,-.83)).to_track_quat('-Z','Y')
  space.clip_end=5000
  space.overlay.show_overlays=False
  space.shading.color_type='VERTEX'
  space.shading.show_cavity=True
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath('web/Kuala-Perlis.blend'),compress=True)
print('saved',[(ob.name,len(ob.data.polygons)) for ob in sc.objects if ob.type=='MESH'])
