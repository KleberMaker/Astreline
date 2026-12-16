import bpy,bmesh,numpy as np,math,random,sys,os,time
from pathlib import Path
from math import sin,cos,pi,sqrt,exp,atan2,asin,acos,radians as rad
from mathutils import Vector as V,Matrix,Quaternion
from mathutils.bvhtree import BVHTree
SRC=Path(__file__).parent.resolve()
D=SRC.parent
ROOT=D.parents[2]
orig=D.parent/'V2'
mode=sys.argv[-1];start_time=time.time();rng=random.Random(137)
def mod(n):
 p=SRC/(n+'.py')
 if p.exists():exec(compile(p.read_text(encoding="utf-8-sig"),str(p),'exec'),globals());print(n,round(time.time()-start_time,1),flush=True)
def load(p):
 bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False)
 global S,R,rig,pb,char,skincol,facecol,eyescol,mouthcol,haircol,studio,head
 S=bpy.context.scene;R=S.render;S.frame_set(1);bpy.context.view_layer.update()
 rig=next(o for o in S.objects if o.type=='ARMATURE')
 pb=rig.pose.bones;char=next(c for c in S.collection.children if 'ASTRELINE' in c.name)
 facecol,eyescol,mouthcol,haircol=[next(c for c in char.children if c.name.startswith(n)) for n in ('01','02','03','04')]
 studio=next((c for c in S.collection.children if 'STUDIO' in c.name),None)
 head=next(o for o in facecol.objects if o.name.startswith('Tête'))
def update():
 rig.update_tag();bpy.context.view_layer.update()
def unload():
 for o in list(facecol.objects)+list(eyescol.objects):bpy.data.objects.remove(o,do_unlink=True)
 bpy.data.orphans_purge(do_recursive=True)
def components(me):
 b=bmesh.new();b.from_mesh(me);b.verts.ensure_lookup_table()
 pool=set(b.verts);out=[]
 while pool:
  q=[pool.pop()];count=0
  while len(q):
   a=q.pop();count+=1
   for e in a.link_edges:
    j=e.other_vert(a)
    if j in pool:pool.remove(j);q.append(j)
  out.append(count)
 print(me.name,'composantes',len(out),'verts',len(b.verts),'faces',len(b.faces),'quad',sum(1 for f in b.faces if len(f.verts)==4),'frontières',sum(e.is_boundary for e in b.edges),'max valence',max(len(v.link_edges) for v in b.verts),'libres',sum(1 for v in b.verts if not v.link_edges),'surfaces nulles',sum(1 for f in b.faces if f.calc_area()<1.e-13),flush=True);b.free()
load(orig/'Astreline-V2.blend')
bpy.context.preferences.filepaths.save_version=0
util=(orig/'Sources'/'outils.py').read_text(encoding='utf-8-sig')
exec(util[:util.index('char=coll(')]+util[util.index('def obj('):util.index('skin=mat(')]+util[util.index('weights={}') :])
def loc(w):
 v=inv(w);return V((v.x/F,37+(v.y-26)/F,(v.z-14)/F))
def world(q):return W(H(*q))
def dept(q):return V((q.x,-q.z,q.y))
def optix():
 pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.get_devices()
 for dev in pref.devices:dev.use=(dev.type=='OPTIX')
 if any(d.use for d in pref.devices):S.cycles.device='GPU'
 R.use_persistent_data=True
optix()
oldhead=BVHTree.FromPolygons([loc(head.matrix_world@v.co) for v in head.data.vertices],[tuple(f.vertices) for f in head.data.polygons])
def capture(n,ang=0,h=757,pix=740,samples=6,center=(0,359,0),elev=0,w=None,sub='Etudes'):
 ca=next(o for o in S.objects if o.type=='CAMERA' and o.name.startswith('04'))
 ca.hide_render=False;S.camera=ca
 a=rad(ang);e=rad(elev)
 aim=V((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))
 ca.location=world(center)+aim*1.72;ca.rotation_euler=(-aim).to_track_quat('-Z','Y').to_euler()
 R.resolution_x=w or int(pix*.81);R.resolution_y=pix;R.resolution_percentage=100
 ca.data.ortho_scale=h*U*F*max(1,R.resolution_x/pix)
 S.cycles.samples=samples;S.cycles.use_denoising=True
 R.filepath=str(D/sub/(n+'.png'));R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB'
 bpy.ops.render.render(write_still=True)
def basics():
 for o in list(facecol.objects):
  if not o.name.startswith(('Éph','Grain')):components(o.data)
 print('COLLS',[(c.name,len(c.objects)) for c in char.children])
 print('os',list(pb.keys())[:30])
 print('materials',[m.name for m in bpy.data.materials])
 print('jawpivot',loc(pb['Mandibule'].head),'eye',loc(pb['Œil.L'].head))
 for o in facecol.objects:
  if o.name.startswith(('Oreille','Hélix','Anthélix','Conque')):
   pts=[loc(o.matrix_world@v.co) for v in o.data.vertices]
   gaps=[(p-q).dot(norm) for p in pts for q,norm,*_ in [oldhead.find_nearest(p)]]
   print(o.name,'hors surface (mm)',round(max(gaps)*F*U*1000,3),'surface sans intersection',round(min(gaps)*F*U*1000,3))
 haircol.hide_render=True
 capture('avant',0,h=887,pix=887,w=590,center=(0,443.5,0))
 capture('avantProfil',90,h=887,pix=887,w=590,center=(0,443.5,0))
 capture('avantOreille',132,h=263,pix=602,w=652,center=(168,373,-66))
if mode in ('epreuves','filaire','poses'):mod('epreuves')
elif mode=='etat':basics()
else:
 unload();mod('matiere');mod('forme');mod('finition');mod('details');mod('mouvements');mod('rendus')

