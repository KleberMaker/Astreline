import bpy,sys,os,time,math,random,numpy as np
from pathlib import Path
from mathutils import Vector as V,Matrix,Quaternion,Euler
from math import sin,cos,pi,radians as rad,exp,sqrt
from bpy_extras.object_utils import world_to_camera_view
T=2*pi
U=1.75/810
def W(q):return V((q[0],-q[2],836-q[1]))*U
def inv(q):return V((q.x/U,836-q.z/U,-q.y/U))
def unit(q):return tuple(round(a,3) for a in q)
def bs(m):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def mod(n):
 p=src/(n+'.py');exec(compile(p.read_text(encoding="utf-8-sig"),str(p),'exec'),globals());print(n,round(time.time()-t0,1),flush=True)
def get(c,p):return next(o for o in c if o.name.startswith(p))
def empty(n,parent,col,pos):
 o=bpy.data.objects.new(n,None);col.objects.link(o);o.empty_display_size=.019;o.empty_display_type='SPHERE'
 if parent:
  o.parent=parent;o.matrix_parent_inverse=parent.matrix_world.inverted()
 o.location=pos;return o
def update():
 rig.update_tag();bpy.context.view_layer.update()
def load(p):
 bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False)
 global S,R,rig,pb,char,studio,props,staff,spell,grip,hand,wall,prism,master
 S=bpy.context.scene;R=S.render
 S.frame_set(1);bpy.context.view_layer.update()
 rig=next(o for o in S.objects if o.type=='ARMATURE')
 pb=rig.pose.bones;char=get(S.collection.children,'ASTRELINE')
 studio=get(S.collection.children,'STUDIO')
 props=get(char.children,'10');staff=get(props.children,'A');spell=get(props.children,'B')
 grip=get(staff.objects,'Prise');hand=get(spell.objects,'Point d’émission');wall=get(studio.objects,'Fond')
 prism=get(staff.objects,'Prisme céleste')
 master=S.camera
 bpy.context.preferences.filepaths.save_version=0
def display():
 print('Scene',S.name,'camera',master.name,len(pb),list(rig.keys()), 'actions',[(a.name,a.users) for a in bpy.data.actions])
 for n in ['Main.R','IK · Main.R','Main.L','IK · Main.L','Tête','Regard','Tresse.02','Cuisse.R','Avant-bras.L']:
  p=pb[n];print(n,unit(inv(p.head)),unit(inv(p.tail)),unit(p.rotation_euler),p.parent.name)
 print('effets',[(o.name,o.type, o.parent.name if o.parent else '') for o in list(staff.objects)[-21:]])
 print('magie',[(o.name,o.type,unit(o.location)) for o in list(spell.objects)[:6]])
 print('lumières',[(o.name,o.data.energy) for o in S.objects if o.type=='LIGHT'])
 for o in (grip,hand,prism):print(o.name,unit(inv(o.matrix_world.translation)), 'échelle',unit(o.matrix_world.to_scale()))
 print('shader',[(m.name,bs(m).inputs['Emission Strength'].default_value) for m in prism.data.materials])
 print('view',S.view_settings.view_transform,S.view_settings.look,S.view_settings.exposure,flush=True)
def screen(f,n,pct=25,samples=6):
 S.frame_set(f);R.resolution_percentage=pct
 if R.engine=='CYCLES':S.cycles.samples=samples
 else:S.eevee.taa_render_samples=samples
 R.image_settings.media_type='IMAGE';R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB'
 R.filepath=str(D/'Etudes'/(n+'.png'));bpy.ops.render.render(write_still=True)
def eevee():
 R.engine='BLENDER_EEVEE';R.use_persistent_data=True
 S.eevee.taa_render_samples=8;S.eevee.taa_samples=16;R.compositor_device='GPU'
 S.eevee.use_fast_gi=False;S.eevee.use_raytracing=False;S.eevee.shadow_step_count=6;S.eevee.shadow_ray_count=2
 S.eevee.shadow_pool_size='1024';S.eevee.shadow_resolution_scale=.605
 for i in bpy.data.lights:
  i.use_shadow_jitter=False
  if i.type=='POINT' or i.name.startswith(('Sol ','Oeil','Argent','Détour')):i.use_shadow=False
  if i.type=='AREA':i.shadow_filter_radius=1.67
 for n in S.compositing_node_group.nodes:
  if n.type=='GLARE':n.inputs['Quality'].default_value='Medium'
 R.use_motion_blur=True;R.motion_blur_shutter=.34;S.eevee.motion_blur_max=58
 R.resolution_x=2160;R.resolution_y=3840;R.resolution_percentage=100;R.fps=24;R.fps_base=1.

