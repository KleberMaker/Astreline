import bpy,math,sys,random,numpy as np,time
from pathlib import Path
from math import sin,cos,pi,sqrt,exp
from mathutils import Vector,Matrix
D=Path(__file__).parent.resolve()
S=bpy.context.scene
S.name="Astreline   /   Éclats d’éther"
R=S.render
N=192;fps=24;TAU=math.tau
S.frame_start=1;S.frame_end=N;R.fps=fps;R.fps_base=1.
bpy.context.preferences.filepaths.save_version=0
static=S.camera
master=bpy.data.objects['ASTRELINE | Lumières']
perso=next(c for c in bpy.data.collections if c.name.startswith('ASTRELINE'))
studio=next(c for c in bpy.data.collections if c.name.startswith('STUDIO'))
hand=next(c for c in perso.children if c.name.startswith('12 '))
staff=next(c for c in perso.children if c.name.startswith('13 '))
modelFX=bpy.data.collections.new('17   Éclats  •  sillages animés')
perso.children.link(modelFX)
def world(x,y,d):
 return Vector(((x-512)*.001235,-d*.001235,(1460-y+.119*d)*.001235/sqrt(1-.119**2)))
def new(n,da,c):
 o=bpy.data.objects.new(n,da);c.objects.link(o);return o
def follow(o,parent):
 m=o.matrix_world.copy();o.parent=parent;o.matrix_parent_inverse=parent.matrix_world.inverted();o.matrix_world=m
def K(o,k,f):o.keyframe_insert(data_path=k,frame=f)
def loop(f):return (f-1)*TAU/N
def peak(a,m=2):return (.5+.5*cos(a))**m
def pa(t):return .49+2.89*peak(4*t-.49,2.4)+.74*peak(8*t-2.56,6)
def sa(t):return .58+2.50*peak(4*t-2.47,1.9)+.63*peak(8*t+.44,3.8)
def keys(o,pair,f):
 for n,v in pair.items():
  setattr(o,n,v);K(o,n,f)
def geo_coord(o):
 m=o.matrix_world
 return [m@Vector(x) for x in o.bound_box]
bpy.context.view_layer.update()
for f in range(1,N+2,2):
 t=loop(f)
 for name,value in [('Prisme',pa(t)),('Sort',sa(t)),('Bijoux',.87+.34*peak(4*t-1.42,2.2))]:
  master[name]=value;K(master,'["'+name+'"]',f)
# Pivot du cristal, rotation indépendante du croissant porté par le personnage.
p0=world(192,168,257)
hub=new('Prisme   /   lévitation',None,modelFX);hub.empty_display_size=.047;hub.location=p0
bpy.context.view_layer.update();follow(hub,bpy.data.objects['Prise du sceptre | Pivot'])
bpy.context.view_layer.update()
for ob in staff.objects:
 if ob.name.startswith(('Prisme céleste','Prisme • réfraction','Lueur du prisme','Caustique du cristal')):follow(ob,hub)
for f in range(1,N+2,2):
 t=loop(f)
 keys(hub,{'location':p0+Vector((.002*sin(2*t),.0025*sin(3*t),.007*sin(4*t-.4))),'rotation_euler':(.051*sin(3*t),.058*cos(4*t),-t+.115*sin(4*t))},f)
# Lueurs au poignet et autour du prisme
flame=next(m for m in bpy.data.materials if m.name.startswith('Sort') and 'source' in m.name)
star=next(m for m in bpy.data.materials if m.name.startswith('Sort') and 'étoiles' in m.name)
teal=next(m for m in bpy.data.materials if m.name.startswith('Sort') and 'lagon' in m.name)
crystal=bpy.data.objects['Prisme céleste'].data.materials[4]
def bead(n,r,m,center,par):
 vs=[];fs=[];nu=10;nv=6
 for j in range(nv+1):
  a=pi*(j/nv-.5)
  for i in range(nu):
   b=TAU*i/nu
   vs.append((r*cos(a)*cos(b),r*cos(a)*sin(b),r*sin(a)))
 for j in range(nv):
  for i in range(nu):
   a=j*nu+i;b=j*nu+(i+1)%nu;fs.append((a,b,b+nu,a+nu))
 me=bpy.data.meshes.new(n);me.from_pydata(vs,[],fs);me.materials.append(m)
 ob=new(n,me,modelFX);ob.location=center;ob.parent=par;ob.matrix_parent_inverse=par.matrix_world.inverted()
 return ob
rng=random.Random(44)
for j in range(19):
 phase=rng.random()*TAU
 p=bead('Astrolabe • étincelle',.001235*rng.uniform(.59,1.64),crystal,p0,bpy.data.objects['Prise du sceptre | Pivot'])
 for f in range(1,N+2,3):
  t=loop(f);a=t*(2+j%3)+phase;d=1+.088*sin(3*t+phase);x=75*cos(a)*d;y=16*sin(a)*d
  q=world(195+.868*x+.496*y,165-.496*x+.868*y+4*sin(4*t+phase),258+45*sin(a)+5*cos(a)+6*cos(t*3+phase))
  size=(.26+peak(3*t+phase,2.8)*1.13)*(.69+pa(t)*.23)
  keys(p,{'location':q,'scale':(size,)*3},f)
for j,ob in enumerate(o for o in staff.objects if o.name.startswith('Scintillement')):
 org=ob.location.copy()
 for f in range(1,N+2,3):
  t=loop(f);a=j*2.39+3*t
  keys(ob,{'location':org+Vector((.011*cos(a),.009*sin(a),.018*sin(2*t+j))),'scale':(.25+1.6*peak(a,2.5),)*3},f)
# Les courbes de pose sont conservées dans la scène et masquées au profit de filaments animés.
pivot=bpy.data.objects['Volutes | Pivot']
for o in hand.objects:
 if o.type=='CURVE':o.hide_render=True;o.hide_viewport=True
def trail(u,t,j):
 a=TAU*1.155*u-3*t+1.65*j+.32*sin(4*t+4.4*u)
 ap=6.8+9*sin(pi*u)**.7+1.5*cos(3*t+6*u)
 x=888+12*sin(1.94*pi*u+.53*sin(3*t))+(6+7*u)*sin(t*2+u*5)+ap*cos(a)*(.75+.19*j)
 y=650-u*(106+12*sin(4*t-1.2)+6*sin(3*t+j*.3))+2*sin(7*u+2*t+j)
 z=79+9*sin(u*6+t*3)+ap*1.10*sin(a)+4*j
 return world(x,y,z)
def strand(t,j):
 vs=[];last=Vector((0,1,0))
 for k in range(85):
  u=k/84
  q=trail(u,t,j);tan=(trail(min(u+.001,1),t,j)-trail(max(0,u-.001),t,j)).normalized()
  a=tan.cross(last).normalized();b=a.cross(tan).normalized();last=b
  radius=(.00163,.00103,.00075,.00048)[j]*(.041+.96*(sin(pi*u)**.71))*(.50+.70*peak(10*u-6*t+1.8*j,2.6))*(.88+.09*sa(t))
  for i in range(8):
   h=i*TAU/8;vs.append(q+radius*(a*cos(h)+b*sin(h)))
 return vs
for j in range(4):
 n='Volute  /  '+('cœur','spirale','flamme','fil de lumière')[j]
 me=bpy.data.meshes.new(n)
 fs=[(8*k+i,8*(k+1)+i,8*(k+1)+(i+1)%8,8*k+(i+1)%8) for k in range(84) for i in range(8)]
 me.from_pydata([(p-pivot.location) for p in strand(0,j)],[],fs);me.materials.append([flame,teal,flame,star][j])
 ob=new(n,me,modelFX);ob.parent=pivot;ob.location=(0,0,0)
 ob.shape_key_add(name='Base')
 for f in range(1,N+1,3):
  h=ob.shape_key_add(name='Flux %03d'%f,from_mix=False)
  h.data.foreach_set('co',np.array([p-pivot.location for p in strand(loop(f),j)],dtype='f').ravel())
  for k in [f] if f!=1 else [f,N+1]:
   for w,v in [(-3,0),(0,1),(3,0)]:
    h.value=v;K(h,'value',k+w)
 act=me.shape_keys.animation_data.action
 for fc in act.layers[0].strips[0].channelbag(act.slots[0]).fcurves:
  for p in fc.keyframe_points:p.interpolation='LINEAR'
for j,ob in enumerate(o for o in hand.objects if o.name.startswith('Poussière')):
 phase=rng.random();a0=rng.random()*TAU;r0=rng.uniform(3,24);period=2+(j%3);s0=rng.uniform(.65,1.73)
 for f in range(1,N+2,2):
  t=loop(f);u=(phase+t*period/TAU)%1.
  a=a0+u*TAU*1.35-t*2;v=sin(pi*u)**.85
  pt=trail(u,t,0)+Vector((cos(a)*r0,sin(a)*r0,5*sin(a*2)))*.001235
  fade=max(0.,min(1.,(f-181)/12.));fade=fade*fade*(3.-2.*fade)
  flicker=(1-fade)*peak(a*1.3,1.7)+fade*peak((a+2*TAU)*1.3,1.7)
  sz=s0*(.5+.25*sa(t))*v*(.65+.74*flicker)
  if u<.045 or u>.955:sz=.002
  keys(ob,{'location':pt,'scale':(sz,sz,sz*1.11)},f)
for j in range(7):
 p=bead('Éther • perle en ascension',.0016,star,Vector(),pivot)
 for f in range(1,N+2,2):
  t=loop(f);u=(j/7+3*t/TAU)%1.;sz=(sin(pi*u)**1.4)*(.57+.3*sa(t))
  if u<.045 or u>.955:sz=.002
  keys(p,{'location':trail(u,t,j%3),'scale':(sz,)*3},f)
for f in range(1,N+2,2):
 t=loop(f)
 for ob,u in [(bpy.data.objects['Feu follet'],.967),(bpy.data.objects['Reflet • feu follet'],.86),(bpy.data.objects['Reflet • paume'],.185)]:
  q=trail(u,t,0);keys(ob,{'location':q},f)
  if ob.type=='MESH':keys(ob,{'scale':(.58+sa(t)*.21,)*3},f)
# Angle de champ vertical, orbitale à rayon et hauteur variables.
S.frame_set(1);bpy.context.view_layer.update()
camera=new('06   Orbite  /  Éclats d’éther',bpy.data.cameras.new('Portrait animé • 78 mm'),studio)
camera.data.type='PERSP';camera.data.lens=78;camera.data.sensor_fit='VERTICAL';camera.data.sensor_height=36
camera.data.clip_start=.1;camera.data.clip_end=40;camera.data.passepartout_alpha=1.;S.camera=camera
floor=bpy.data.objects['Fond de studio'];floor.scale=(2.25,2.25,1)
def polar(t):
 a=t-.305*sin(t)-.055*sin(2*t)+.014
 b=.079+.102*sin(a-.12)+.056*sin(2*a+.53)
 return a,b
# Projection des points extrêmes pour garder la tête, les talons et le sceptre dans le cadre
V=[]
for ob in perso.all_objects:
 if ob.type not in ('MESH','CURVE') or ob.hide_render:continue
 if ob.type=='MESH':
  a=np.empty(3*len(ob.data.vertices),dtype='f');ob.data.vertices.foreach_get('co',a)
  a=a.reshape(-1,3)[::max(1,len(a)//1200)]
  V.extend(a@np.array(ob.matrix_world.to_3x3()).T+np.array(ob.matrix_world.translation))
 elif ob.name.startswith(('Cheveu','Fibre','Échappée','Orbite','Ciselure','Scintillement')):V.extend(geo_coord(ob))
V=np.array(V);V=V[(V[:,2]<.095)|(V[:,2]>1.69)|(np.abs(V[:,0])>.27)|(np.abs(V[:,1])>.178)]
origin=np.array([.005,0,.914])
V-=origin
Dproj=[];frames=[]
for i in range(N):
 a,b=polar(loop(i+1))
 M=np.array([(cos(a),sin(a),0),(-sin(a)*sin(b),cos(a)*sin(b),cos(b)),(sin(a)*cos(b),-cos(a)*cos(b),sin(b))])
 pts=V@M.T
 d=4.62
 for _ in range(4):
  proj=pts[:,:2]*(d/(d-pts[:,2:]))
  low=proj.min(0);high=proj.max(0);ctr=(low+high)*.5
  dims=high-low
  d=max(dims[0]*16/9/.873,dims[1]/.904)*78/36
 # Plan de composition en coordonnées caméra
 Dproj.append((ctr[0],ctr[1],d));frames.append((a,b,M))
A=np.array(Dproj)
def smooth(A,sg):
 t=np.arange(-int(3*sg),int(3*sg)+1);w=np.exp(-.5*(t/sg)**2);w/=sum(w)
 return sum(np.roll(A,k,axis=0)*ww for k,ww in zip(t,w))
Fr=smooth(A,6.45);Fr[:,2]=smooth(A,8.35)[:,2]+.095
minimum=1;maxima=[]
for i in range(N+1):
 j=i%N;a,b,M=frames[j]
 q=Fr[j].copy();q[1]-=.010
 p=origin+M.T@q
 camera.location=p;camera.rotation_euler=(pi*.5-b,0,a+(TAU if i==N else 0))
 K(camera,'location',i+1);K(camera,'rotation_euler',i+1)
 pts=(V@M.T)-q;rel=np.abs(pts[:,:2]*78/(-pts[:,2:]*36)*[16/9,1]);maximum=rel.max(0);maxima.append(maximum)
print('CAMERA',np.min(Fr,axis=0),np.max(Fr,axis=0),'marges',.5-np.max(maxima,axis=0),flush=True)
for f,n in [(1,'Le prisme'),(42,'La paume'),(96,'La cape'),(146,'Le croissant'),(182,'Retour au regard')]:S.timeline_markers.new(n,frame=f)
S.frame_set(1)

exec(compile((D/'contact.py').read_text(encoding="utf-8-sig"),'contact.py','exec'))
R.engine='BLENDER_EEVEE';R.use_persistent_data=True
S.eevee.taa_render_samples=6;S.eevee.taa_samples=16;R.compositor_device='GPU'
S.eevee.use_fast_gi=False;S.eevee.use_raytracing=False;S.eevee.shadow_step_count=6;S.eevee.shadow_ray_count=2
S.eevee.shadow_pool_size='1024';S.eevee.shadow_resolution_scale=.545
S.eevee.shadow_step_count=5
for i in bpy.data.lights:
 i.use_shadow_jitter=False
 if i.type=='POINT' or i.name.startswith(('Reflet vertical','Sol ')):i.use_shadow=False
 if i.type=='AREA':i.shadow_filter_radius=1.6
 if 'paume' in i.name:i.shadow_soft_size=.039
for n in S.compositing_node_group.nodes:
 if n.type=='GLARE':
  n.inputs['Quality'].default_value='Medium'
  n.inputs['Strength'].default_value*=1.42
  if n.inputs['Size'].default_value>.4:n.inputs['Size'].default_value=.59
R.use_motion_blur=True;R.motion_blur_shutter=.33;S.eevee.motion_blur_max=58
R.resolution_x=2160;R.resolution_y=3840;R.resolution_percentage=100
R.image_settings.media_type='VIDEO';R.image_settings.file_format='FFMPEG';R.ffmpeg.format='MPEG4';R.ffmpeg.codec='H264'
R.ffmpeg.constant_rate_factor='PERC_LOSSLESS';R.ffmpeg.ffmpeg_preset='GOOD';R.ffmpeg.gopsize=24;R.ffmpeg.audio_codec='NONE'
R.filepath='//Rendus/Astreline-Travelling.mp4'
for ar in bpy.context.screen.areas:
 if ar.type=='VIEW_3D':
  ar.spaces.active.camera=camera;ar.spaces.active.region_3d.view_perspective='CAMERA';ar.spaces.active.region_3d.view_camera_zoom=4
S.frame_set(1)
bpy.context.view_layer.update()
for o in bpy.context.selected_objects:o.select_set(False)
camera.select_set(True);bpy.context.view_layer.objects.active=camera
txt=bpy.data.texts.new('Travelling  |  Repères');txt.use_fake_user=True
txt.write("""ÉCLATS D’ÉTHER
8 secondes  /  24 images par seconde  /  UHD vertical

La caméra 06 fait un tour complet. La pose du personnage est fixe.
Les images 1 et 193 se correspondent. Le rendu s’arrête à 192 pour une lecture en boucle sans arrêt.
L’objet ASTRELINE | Lumières anime les puissances Prisme, Sort et Bijoux.
La collection 17 contient les filaments et les particules. Les courbes de la pose d’origine sont masquées.
Le rendu EEVEE inclut deux halos produits à partir de la passe Émission.
""")
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Astreline-Travelling.blend'),compress=True)
if 'pre' in sys.argv:
 R.resolution_percentage=23;R.image_settings.media_type='IMAGE';R.image_settings.file_format='JPEG';R.image_settings.quality=95;R.use_motion_blur=False
 for f in [1,17,40,58,77,97,125,145,163,180,193]:
  S.frame_set(f);R.filepath=str(D/'Etudes'/('angle-%03d.jpg'%f));bpy.ops.render.render(write_still=True)

