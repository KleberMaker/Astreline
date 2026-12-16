import bpy,bmesh,numpy as np,math,random,sys,os,time
from pathlib import Path
from math import sin,cos,pi,sqrt,exp,atan2,asin,acos,radians as rad
from mathutils import Vector as V,Matrix,Quaternion
from mathutils.bvhtree import BVHTree
SRC=Path(__file__).parent.resolve()
D=SRC.parent;ROOT=D.parents[2]
assetdir=ROOT/'assets/Modeles/Personnages/Astreline/Revisions/V4'
file1=assetdir/'Astreline-V4-Asset.blend';file2=D/'Astreline-V4.blend'
mode=sys.argv[-1];begin=time.time();rng=random.Random(631)
def mod(n):
 p=SRC/(n+'.py')
 if p.exists():exec(compile(p.read_text(encoding="utf-8-sig"),str(p),'exec'),globals());print(n,round(time.time()-begin,1),flush=True)
def source(f):return (D.parent/(f+'.py')).read_text(encoding='utf-8-sig')
def part(src,a,b):return src[src.index(a):src.index(b,src.index(a))]
def update():
 rig.update_tag();bpy.context.view_layer.update()
def load(p):
 bpy.ops.wm.open_mainfile(filepath=str(p),load_ui=False)
 global S,R,rig,pb,char,body,hands,feet,seams,haircol,studio,head,bod
 S=bpy.context.scene;R=S.render;S.frame_set(1);bpy.context.view_layer.update()
 rig=next(o for o in S.objects if o.type=='ARMATURE')
 pb=rig.pose.bones;char=next(c for c in S.collection.children if 'ASTRELINE' in c.name)
 haircol,body,hands,feet,seams=[next(c for c in char.children if c.name.startswith(n)) for n in ('04','05','06','07','08')]
 studio=next((c for c in S.collection.children if 'STUDIO' in c.name),None)
 head=next(o for o in S.objects if o.name.startswith('Tête •'))
 bod=next(o for o in body.objects if o.name.startswith('Silhouette'))
 bpy.context.preferences.filepaths.save_version=0
def optix():
 pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.get_devices()
 for dev in pref.devices:dev.use=(dev.type=='OPTIX')
 if any(d.use for d in pref.devices):S.cycles.device='GPU'
 R.use_persistent_data=True
load(D.parent/'V3/Astreline-V3.blend')
util=source('V2/Sources/outils')
exec(util[:util.index('char=coll(')]+part(util,'def obj(','skin=mat(')+util[util.index('weights={}') :])
exec(source('V2/Sources/corps').split('Bv=[]')[0])
exec(source('V2/Sources/extremites').split('for s in [-1,1]:')[0]);trbone=lambda j:'Tresse.%02d'%(j+1)
exec(source('V2/Sources/poses').split('def gesto')[0])
bpy.context.view_layer.layer_collection.children[char.name].children[haircol.name].exclude=False
ac=rig.animation_data.action;rig.animation_data.action=None;bpy.data.actions.remove(ac)
S.timeline_markers.clear();reset();update()
optix()
def draw(n,ang=0,h=920,pix=940,samples=6,center=(0,426,12),elev=2,w=None,sub='Etudes',lens=0):
 ca=next(o for o in S.objects if o.type=='CAMERA' and o.name.startswith('01'))
 S.camera=ca
 a=rad(ang);e=rad(elev)
 aim=V((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))
 R.resolution_x=w or int(pix*.75);R.resolution_y=pix;R.resolution_percentage=100
 span0=h*U*max(1,R.resolution_x/pix)
 ca.data.type='PERSP' if lens else 'ORTHO';ca.data.lens=lens or 65
 ca.data.ortho_scale=span0;ca.data.sensor_fit='AUTO';ca.data.sensor_width=36
 ca.location=W(center)+aim*(lens*span0/36 if lens else 3.2)
 ca.rotation_euler=(-aim).to_track_quat('-Z','Y').to_euler()
 S.cycles.samples=samples;S.cycles.use_denoising=True
 R.filepath=str(D/sub/(n+'.png'));R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB'
 if n!='préparer':bpy.ops.render.render(write_still=True)
costume=coll('09   Costume  ·  Astronome',char)
tunic=coll('A   Pourpoint et col',costume)
manteau=coll('B   Redingote et doublure',costume)
cape=coll('C   Capeline et épaulières',costume)
sleeves=coll('D   Manches et gantelets',costume)
belt=coll('E   Ceintures et bouclerie',costume)
bag=coll('F   Escarcelle et fiole',costume)
boots=coll('G   Bottes et jambières',costume)
jewels=coll('H   Bijoux',costume)
props=coll('10   Astrolabe et magie',char)
staff=coll('A   Sceptre',props);spell=coll('B   Volutes',props)
for nom in ('outils','habit','pans','bras','accessoires','capeline','liaison','studio','pose','enchante','rendu'):mod(nom)

if mode.startswith('planche'):mod('planche')
if mode.startswith('export'):mod('livrer')
