import bpy,sys,os
from pathlib import Path
from mathutils import Vector
SRC=Path(__file__).parent.resolve();D=SRC.parent
S=bpy.context.scene
R=S.render
mode=sys.argv[-1]
R.use_persistent_data=True
S.cycles.denoiser='OPENIMAGEDENOISE'
pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.get_devices()
for dev in pref.devices:dev.use=(dev.type=='OPTIX')
if any(d.use for d in pref.devices):S.cycles.device='GPU'
rig=next(o for o in S.objects if o.type=='ARMATURE')
assert len(rig.pose.bones)==74
assert rig.animation_data.action!=None
assert not bpy.data.libraries
def render(n,x,y,smp,name,fr=1,h=None):
 c=next(o for o in S.objects if o.type=='CAMERA' and o.name.startswith(str(n).zfill(2)))
 S.camera=c;S.frame_set(fr);bpy.context.view_layer.update();R.resolution_x=x;R.resolution_y=y
 if h:c.data.ortho_scale=h*(1.75/810)
 R.filepath=str(D/(name+'.png'));S.cycles.samples=smp
 if mode in ('final','crane','rendus') or not Path(R.filepath).exists():
  print('RENDER',name,fr,x,y,'caméra',c.name,flush=True)
  bpy.ops.render.render(write_still=True)
 else:print('déjà rendu',name)
for fr in (1,19,32,72):
 S.frame_set(fr);bpy.context.view_layer.update()
 print(fr,rig['Cligner.L'],rig['Sourire'],rig.pose.bones['Main.L'].head[:],flush=True)
for bloc in [*bpy.data.shape_keys,rig]:
 if bloc.animation_data:
  for driver in bloc.animation_data.drivers:assert driver.driver.is_valid,(bloc.name,driver.data_path)
if mode in ('rendus','final'):
 render(4,1104,1440,24,'Etudes/F1')
 render(1,1332,1620,16,'Etudes/B1')
 render(8,1080,1620,22,'Rendus/Astreline-V2-Geste',32,910)
 render(5,1104,1440,21,'Etudes/F2')
 render(7,1104,1440,19,'Etudes/F3')
 render(2,642,1620,15,'Etudes/B2')
 render(3,1332,1620,16,'Etudes/B3')
elif mode=='expressions':
 render(6,1000,1300,18,'Etudes/E1',36,196)
 render(4,1000,1300,18,'Etudes/E2',19,196)
 next(c for c in bpy.data.collections if c.name.startswith('04  ')).hide_render=True
 render(4,1000,1300,18,'Etudes/E3',1,180)
elif mode=='materiel':
 S.frame_set(1);bpy.context.view_layer.update()
 S.render.engine='BLENDER_WORKBENCH'
 d=S.display.shading;d.color_type='VERTEX';d.light='STUDIO';d.show_cavity=True
 render(4,530,688,1,'Etudes/Solide')
 render(1,715,837,1,'Etudes/SolideT')
if mode in ('crane','final'):
 next(c for c in bpy.data.collections if c.name.startswith('04  ')).hide_render=True
 for i in [4,5,7]:
  ca=next(o for o in S.objects if o.type=='CAMERA' and o.name.startswith(str(i).zfill(2)))
  ca.location.z+=9*(1.75/810)
  render(i,1032,1320,19,'Etudes/N'+str({4:1,5:2,7:3}[i]),1,177)
