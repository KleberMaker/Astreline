import bpy,sys,math,os
from pathlib import Path
from mathutils import Vector,Matrix
D=Path(__file__).parent.resolve()
S=bpy.context.scene
arg=sys.argv[-1]
m=bpy.data.objects['ASTRELINE | Lumières']
c=bpy.context.preferences.addons['cycles'].preferences;c.compute_device_type='OPTIX';c.get_devices()
for dev in c.devices:dev.use=(dev.type=='OPTIX')
if any(d.use for d in c.devices):S.cycles.device='GPU'
def update():
 m.update_tag();bpy.context.view_layer.update()
def power():
 return [round(o.data.energy,4) for o in S.objects if o.type=='LIGHT' and o.data.type=='POINT']
def strengths():
 return [round(n.inputs['Emission Strength'].default_value,4) for mat in bpy.data.materials if mat.name.startswith(('Sort ','Prisme ','Éther ')) for n in mat.node_tree.nodes if n.type=='BSDF_PRINCIPLED']
update();base=power(),strengths();print('DRIVERS',base)
for key in ('Prisme','Bijoux','Sort'):
 m[key]=.25;update();v=power(),strengths();print('TEST',key,v);assert v[0]!=base[0] and v[1]!=base[1];m[key]=1.;update()
assert (power(),strengths())==base
print('FICHIERS',list(bpy.utils.blend_paths(absolute=True)),len(bpy.data.libraries))
model=next(x for x in bpy.data.collections if x.name.startswith('ASTRELINE'))
print('CATALOGUE',model.asset_data.catalog_id,len(model.all_objects),'PREVIEW',model.preview.image_size[:] if model.preview else 'None',flush=True)
assert len(model.all_objects)>1400 and not bpy.data.libraries and not [i for i in bpy.data.images if i.source=='FILE' and not i.packed_file]
def render(w,h,samp,p):
 S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=samp;S.render.filepath=str(D/(p+'.png'));bpy.ops.render.render(write_still=True)
def multi():
 studio=next(x for x in bpy.data.collections if x.name.startswith('STUDIO'))
 S.collection.children.unlink(model)
 for j,(x,a) in enumerate([(-1.285,-.569),(-.012,.744),(1.14,3.336)]):
  o=bpy.data.objects.new('Astreline %d'%j,None);o.instance_type='COLLECTION';o.instance_collection=model;o.location=(x,0,0);o.rotation_euler.z=-a;S.collection.objects.link(o)
 for o in list(studio.objects):
  if o.type=='LIGHT' and o.data.type=='AREA':
   if 'boîte' in o.name or 'argent' in o.name or 'Contre' in o.name:
    q=o.copy();q.data=o.data.copy();q.data.energy*=.53;q.location.x+=1.46 if q.location.x<0 else -1.6;studio.objects.link(q)
 bpy.data.objects['Fond de studio'].scale=(1.68,1.68,1)
 S.camera.data.ortho_scale=3.835;S.camera.location.z+=.017
if arg=='test':
 render(768,1152,8,'Etudes/reouverture')
 multi();render(1500,825,8,'Etudes/planche')
if arg=='multi':
 multi();render(3600,1980,26,'Rendus/Astreline-Trois-Vues')
if arg=='art':
 render(2560,3840,42,'Rendus/Astreline')

