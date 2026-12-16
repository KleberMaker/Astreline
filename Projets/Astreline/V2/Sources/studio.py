def cam(n,target,w,h,a=0,b=0):
 t=W(target);a=rad(a);b=rad(b)
 q=V((sin(a)*cos(b),-cos(a)*cos(b),sin(b)))
 ca=bpy.data.cameras.new(n);ca.type='ORTHO';ca.ortho_scale=max(w,h)*U;ca.clip_start=.01;ca.clip_end=30;ca.passepartout_alpha=1
 o=obj(n,ca,studio);o.location=t+q*2.15;o.rotation_euler=(-q).to_track_quat('-Z','Y').to_euler();return o
def light(n,pos,watts,color,size,target,h=None):
 da=bpy.data.lights.new(n,'AREA');o=obj(n,da,studio);o.location=W(pos);da.energy=watts;da.color=color
 da.shape='DISK' if h==None else 'RECTANGLE';da.size=size*U
 if h:da.size_y=h*U
 o.rotation_euler=(W(target)-o.location).to_track_quat('-Z','Y').to_euler()
 return o
def setup():
 bg=bpy.data.worlds.new('Studio • grège');S.world=bg;bg.use_nodes=True;g=bg.node_tree.nodes.get('Background');g.inputs[0].default_value=(.48,.46,.54,1);g.inputs[1].default_value=.31
 m=mat('Fond • ardoise','79727c',.84);bs(m).inputs['Emission Color'].default_value=sr('79727c');bs(m).inputs['Emission Strength'].default_value=.91
 profile=[(.0001,0),(1.2,0),(2.3,0)]+[(2.3+1.48*sin(i*pi/42),1.48*(1-cos(i*pi/42))) for i in range(1,22)]+[(3.78,8)]
 bg=mesh('Fond de studio',studio,[(r*sin(T*j/128),r*cos(T*j/128),z) for r,z in profile for j in range(128)],faces(128,len(profile)-1,True),m,ws=True)
 bg.hide_set(True);bg.hide_select=True
 light('Grande boîte  •  ivoire',(-548,-320,667),61,(1,.86,.75),562,(0,260,5))
 light('Argent',(650,113,532),30,(.77,.84,1),576,(0,430,0))
 light('Liseré  •  chignon',(-384,194,-396),68,(1,.76,.62),305,(0,265,14),854)
 light('Détourage  •  lin',(561,-255,-325),49,(.85,.89,1),491,(0,250,6),713)
 light('Oeil  •  réflecteur',(-31,130,570),11,(1,.91,.84),259,(0,75,0),433)
 light('Sol  •  rebond',(-322,670,336),12,(1,.87,.82),441,(0,615,0))
 R.engine='CYCLES';S.cycles.samples=36;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=3;S.cycles.sample_clamp_indirect=4
 try:
  pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.get_devices()
  for dev in pref.devices:dev.use=(dev.type=='OPTIX')
  if any(d.use for d in pref.devices):S.cycles.device='GPU'
 except:pass
 S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.81
 R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB';R.resolution_percentage=100
setup()
front=cam('01   Corps  /  face',(0,424,0),785,900,0,3.4)
sidecam=cam('02   Corps  /  profil',(0,424,0),785,900,90,3.4)
rear=cam('03   Corps  /  dos',(0,424,0),785,900,180,3.4)
close=cam('04   Portrait  /  face',(0,106,7),150,202)
closide=cam('05   Portrait  /  profil',(0,106,7),150,202,90)
clo3=cam('06   Portrait  /  trois quarts',(0,106,7),150,202,32)
cloback=cam('07   Coiffure  /  nuque',(0,106,7),150,202,180)
posecam=cam('08   Étude  /  geste',(0,418,0),771,928,19,4.2)
S.camera=front
def render(cam,w,h,samp,path):
 S.camera=cam;R.resolution_x=w;R.resolution_y=h;S.cycles.samples=samp;R.filepath=str(D/(path+'.png'));bpy.ops.render.render(write_still=True)
def previewHead():
 for i,ca in enumerate((close,closide,clo3,cloback)[:3 if mode=='cran' else 4]):
  if mode=='cran':
   ca.data.ortho_scale=168*U;ca.location.z+=20*U
  render(ca,573,716,6,'Etudes/'+mode+str(i))
def previewBody():
 if mode=='forme':
  render(front,825,946,8,'Etudes/forme0');render(sidecam,500,968,8,'Etudes/forme1');render(rear,825,946,7,'Etudes/forme2')
 if mode=='geste':mod('essai')
 if mode=='prise':mod('pose')
 if mode=='controle':mod('controle')

