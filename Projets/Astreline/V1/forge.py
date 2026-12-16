import bpy,bmesh,numpy as np,sys,os,math,random,time
from pathlib import Path
from math import sin,cos,pi,sqrt,exp,atan2,acos,radians as rad
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
bpy.ops.wm.read_factory_settings(use_empty=True)
S=bpy.context.scene
S.name="Astreline  |  La clef d’azur"
D=Path(__file__).parent.resolve()
ROOT=D.parents[2]
args=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
mode=args[0] if args else 'face'
rng=random.Random(137);T=2*pi
scale=.001235;sl=.119;cs=sqrt(1-sl**2)
def world(p):
 x,y,d=p;return ((x-512)*scale,-d*scale,(1460-y+sl*d)*scale/cs)
def view(v):return (v[0]/scale+512,1460-(v[2]*cs+v[1]*sl)/scale,-v[1]/scale)
def col(n,parent=None):
 c=bpy.data.collections.new(n);(parent if parent!=None else S.collection).children.link(c);return c
model=col('ASTRELINE   /   Magicienne')
def group(n,par=model):
 global C;C=col(n,par);return C
portrait=group('01   Visage  •  yeux et maquillage')
def link(o,m=None):
 C.objects.link(o)
 if m!=None:o.data.materials.append(m)
 return o
def srgb(h):
 if type(h)!=str:return h
 return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in [0,2,4])+(1,)
def sh(m):return next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
def nd(m,ty,x,y):
 n=m.node_tree.nodes.new('ShaderNode'+ty);n.location=(x,y);return n
def mat(n,h,r=.45,met=0,e=0,detail=None,sheen=0,coat=0):
 m=bpy.data.materials.new(n);m.use_nodes=True;m.diffuse_color=srgb(h)
 p=sh(m);p.location=(100,100)
 for key,value in [('Base Color',srgb(h)),('Roughness',r),('Metallic',met),('Coat Weight',coat),('Sheen Weight',sheen),('Specular IOR Level',.34)]:
  p.inputs[key].default_value=value
 if e:
  p.inputs['Emission Color'].default_value=srgb(h);p.inputs['Emission Strength'].default_value=e
 if detail:
  freq,amp,alt=detail
  L=m.node_tree.links.new;t=nd(m,'TexCoord',-1050,50);a=nd(m,'TexNoise',-825,65);a.inputs['Scale'].default_value=freq;a.inputs['Detail'].default_value=3.5;a.inputs['Roughness'].default_value=.67;L(t.outputs['Object'],a.inputs[0])
  b=nd(m,'Bump',-200,-220);b.inputs['Strength'].default_value=amp;b.inputs['Distance'].default_value=.00034
  L(a.outputs[0],b.inputs['Height']);L(b.outputs[0],p.inputs['Normal'])
  if alt:
   u=nd(m,'ValToRGB',-420,140);a1,a2=u.color_ramp.elements;a1.position=.20;a2.position=.80;a1.color=srgb(alt);a2.color=srgb(h);L(a.outputs[0],u.inputs[0]);L(u.outputs[0],p.inputs['Base Color'])
 return m
def paint(m):
 v=nd(m,'VertexColor',-450,270);v.layer_name='Pigment';m.node_tree.links.new(v.outputs[0],sh(m).inputs[0]);return m
def tint(o,colors):
 ca=o.data.color_attributes.new(name='Pigment',type='FLOAT_COLOR',domain='POINT');ca.data.foreach_set('color',np.asarray(colors,'f').ravel())
def mix(a,b,t):return a+(b-a)*t
def sat(a):return min(1,max(0,a))
def smooth(a,b,t):
 t=sat((t-a)/(b-a));return t*t*(3-2*t)
def ga(t):return exp(-t*t)
def blend(a,b,t):return tuple(mix(x,y,t) for x,y in zip(a,b))
def point(a,b,t):return Vector(a).lerp(Vector(b),t)
def spl(ps,u):
 n=len(ps)-1;u=sat(u)*n;i=max(0,min(n-1,int(u)));t=u-i
 a,b,c,d=ps[max(0,i-1)],ps[i],ps[i+1],ps[min(n,i+2)]
 return tuple(y+.5*t*(z-x+t*(2*x-5*y+4*z-w+t*(3*(y-z)+w-x))) for x,y,z,w in zip(a,b,c,d))
def table(tab,v):
 if v<=tab[0][0]:return tab[0][1:]
 if v>=tab[-1][0]:return tab[-1][1:]
 i=0
 while tab[i+1][0]<v:i+=1
 a,b,c,d=tab[max(0,i-1)],tab[i],tab[i+1],tab[min(i+2,len(tab)-1)]
 l=c[0]-b[0];t=(v-b[0])/l
 return tuple(y+(z-y)*t*t*(3-2*t)+t*(1-t)*l*((z-x)*(1-t)/(c[0]-a[0])-(w-y)*t/(d[0]-b[0])) for x,y,z,w in zip(a[1:],b[1:],c[1:],d[1:]))
def bevel(o,b,seg=3):
 if b:
  m=o.modifiers.new('Arêtes polies','BEVEL');m.width=b*scale;m.segments=seg;m.limit_method='ANGLE';m.angle_limit=.57;m.harden_normals=True
 return o
def mesh(n,vs,fs,m,sm=True,th=0,bev=0,sub=0,flip=False,orient=False):
 me=bpy.data.meshes.new(n);me.from_pydata([world(p) for p in vs],[],[f[::-1] for f in fs] if flip else fs);me.update()
 if orient:
  bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
 o=link(bpy.data.objects.new(n,me),m)
 if sm:me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
 if sub:
  mo=o.modifiers.new('Modelé','SUBSURF');mo.levels=min(2,sub);mo.render_levels=sub
 if th:
  mo=o.modifiers.new('Épaisseur','SOLIDIFY');mo.thickness=th*scale;mo.offset=0;mo.use_even_offset=False
 return bevel(o,bev)
def quads(nx,ny,wrap=False):
 k=nx if wrap else nx+1
 return [(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(ny) for i in range(nx)]
def grid(n,fn,nx,ny,m,wrap=False,flip=True,**kw):
 vs=[fn(i/nx,j/ny) for j in range(ny+1) for i in range(nx if wrap else nx+1)]
 return mesh(n,vs,quads(nx,ny,wrap),m,flip=flip,**kw)
def uv(n,c,r,m,rot=None,nu=32,nv=20):
 def f(u,v):
  a=u*T;b=(v-.5)*pi;q=Vector((cos(b)*sin(a)*r[0],sin(b)*r[1],cos(b)*cos(a)*r[2]))
  return Vector(c)+(rot@q if rot!=None else q)
 return grid(n,f,nu,nv,m,True)
def rod(n,ps,r,m,cycle=False,res=3,lin=False):
 cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.resolution_u=res;cu.bevel_depth=scale*(r if isinstance(r,(int,float)) else 1);cu.bevel_resolution=2;cu.use_fill_caps=True
 s=cu.splines.new('POLY' if lin else 'BEZIER');ss=s.points if lin else s.bezier_points;ss.add(len(ps)-1);s.use_cyclic_u=cycle
 for i,p in enumerate(ps):
  b=ss[i];b.co=(*world(p),1.) if lin else world(p)
  if not lin:b.handle_left_type=b.handle_right_type='AUTO'
  if not isinstance(r,(int,float)):b.radius=max(.005,r[i])
 return link(bpy.data.objects.new(n,cu),m)
def line(n,fn,r,m,k=36,cycle=False):
 return rod(n,[fn(i/k) for i in range(k+(not cycle))],[r(i/k) for i in range(k+(not cycle))] if callable(r) else r,m,cycle,lin=True)
def axes(vec,front=(0,0,1)):
 t=Vector(vec).normalized();a=t.cross(Vector(front))
 if a.length<.0001:a=t.cross(Vector((0,1,0)))
 a.normalize();return a,a.cross(t).normalized()
def sweep(n,ps,m,nu=24,steps=4,front=(0,0,1),flute=None,caps=True,**kw):
 vs=[];k=steps*(len(ps)-1);last=None
 for j in range(k+1):
  u=j/k;p=spl(ps,u);t=Vector(spl(ps,u+.001)[:3])-Vector(spl(ps,u-.001)[:3]);a,b=axes(t,front if last==None else last);last=b
  for i in range(nu):
   an=T*i/nu;v=flute(u,an) if flute else 1
   vs.append(Vector(p[:3])+v*(a*(sin(an)*p[3])+b*(cos(an)*(p[4] if len(p)>4 else p[3]))))
 fs=quads(nu,k,True)
 if caps:fs.extend([tuple(range(nu)),tuple(range(k*nu,(k+1)*nu))[::-1]])
 return mesh(n,vs,fs,m,flip=True,**kw)
def loftfn(prof,fold=None):
 def f(a,u):
  x,y,d,w,h,*extra=spl(prof,u);v=fold(a,u) if fold else 0
  return Vector((x+(w+v)*sin(a),y+(extra[0] if extra else 0)*sin(a)+(extra[1] if len(extra)>1 else 0)*cos(a),d+(h+v)*cos(a)))
 return f
def loft(n,prof,m,fold=None,nu=64,steps=4,**kw):
 fn=loftfn(prof,fold);grid(n,lambda u,v:fn(T*u,v),nu,steps*(len(prof)-1),m,True,**kw);return fn
def circ(n,c,a,b,r,m):
 return line(n,lambda u:Vector(c)+Vector(a)*cos(T*u)+Vector(b)*sin(T*u),r,m,56,True)
def light(n,pos,watts,color,size,target=None,y=None):
 da=bpy.data.lights.new(n,'AREA' if target else 'POINT');o=link(bpy.data.objects.new(n,da));o.location=world(pos);da.energy=watts;da.color=color
 if target:
  da.shape='DISK' if y==None else 'RECTANGLE';da.size=size*scale
  if y:da.size_y=y*scale
  o.rotation_euler=(Vector(world(target))-o.location).to_track_quat('-Z','Y').to_euler()
 else:da.shadow_soft_size=size*scale
 return o
def gemmat(n,h,e):return mat(n,h,.18,.33,e,coat=.45)
gold=mat('Or ancien  •  brossé','d9b689',.32,.81,detail=(255,.085,'916044'),coat=.14)
edge=mat('Électrum  •  arêtes','f5d6a1',.255,.79,coat=.27)
brass=mat('Bronze brun  •  ciselure','a87854',.38,.73,detail=(161,.12,'67412e'))
patina=mat('Creux  •  bronze patiné','4b2d26',.41,.63)
thread=mat('Fil d’or  •  broderies','e3bc8c',.395,.55,detail=(950,.14,'b58152'))
aqua=gemmat('Éther  •  lagon','04c5b7',.77);seag=gemmat('Éther  •  ombre','05606a',.26);ice=gemmat('Éther  •  éclats','5dfbe9',1.28);deep=gemmat('Éther  •  azur','057f88',.55)
glow=mat('Magie  •  source','47ffda',.27,.1,3.8);spark=mat('Magie  •  étoiles','a2fff1',.25,.04,7.)
dark=mat('Ombres chaudes','331d21',.65)
skin=mat('Peau  •  hâle pêche','d29377',.49,detail=(1190,.074,None))
face=paint(mat('Carnation  •  poudre et fard','d29377',.48,detail=(1420,.07,None)))
for m in (skin,face):
 p=sh(m);p.inputs['Subsurface Weight'].default_value=.066;p.inputs['Subsurface Scale'].default_value=.003
 p.inputs['Subsurface Radius'].default_value=(1,.38,.22)
kohl=mat('Khôl brun nuit','21151a',.57);brow=mat('Sourcil  •  ébène','311f1e',.56,detail=(710,.09,'1b1015'))
lip=paint(mat('Lèvres  •  bois de rose','ae5d57',.38,detail=(900,.12,None),coat=.09));water=mat('Ligne humide','bf7164',.24)
sclera=paint(mat('Sclérotique  •  ivoire','f6e2d5',.24,coat=.33));iris=paint(mat('Iris  •  malachite','159583',.21,coat=.38))
hair=mat('Chevelure  •  aubergine','342128',.385,.05,detail=(151,.10,'21151c'),sheen=.075,coat=.1)
hair2=mat('Chevelure  •  acajou','462a2e',.40,.035,detail=(127,.1,'2b1820'),sheen=.09)
hair3=mat('Chevelure  •  satin','573531',.43,.04,sheen=.12)
hair4=mat('Chevelure  •  reflets','764a3e',.41,.08,sheen=.09)
inky=mat('Mèches  •  ombre','1b1018',.52)
vio=mat('Drap  •  bleu myrtille','48416c',.57,.026,detail=(523,.31,'29223f'),sheen=.17)
viol=mat('Satin  •  améthyste','584e7a',.51,.07,detail=(500,.255,'352e54'),sheen=.16)
mid=mat('Revers  •  indigo','302640',.59,detail=(330,.18,'1e192e'),sheen=.12)
ivory=mat('Brocart  •  champagne','f4dfc9',.48,.02,detail=(390,.145,'c5a891'),sheen=.15)
cream=mat('Soie  •  perle','fbe8d6',.4,.02,detail=(600,.14,'d4b8a4'),sheen=.14)
lace=mat('Jacquard ton sur ton','d8b398',.52,.11)
pants=mat('Sergé  •  prune noir','453c43',.65,detail=(595,.25,'251e27'),sheen=.14)
leather=mat('Cuir  •  cendre','45303a',.445,.04,detail=(406,.19,'251b24'),coat=.075)
brown=mat('Cuir  •  acajou ciré','74463b',.42,.03,detail=(333,.18,'46282b'),coat=.12)
welt=mat('Tranche de cuir','28171b',.55)
seam=mat('Fil  •  noisette','906352',.61)
boot=mat('Veau  •  brun de Maure','594449',.39,.06,detail=(330,.16,'35282d'),coat=.12)

# Sculpture originale de la tête, dans un espace facial local
cont=[(-85,2,2,-6),(-79,25,30,-5),(-65,45,54,-7),(-45,56,66,-7),(-23,59,68,-7),(-6,58.4,67,-7),(7,58.2,66,-6),(17,56.9,63.5,-4),(30,53.8,58,0),(44,48,51,5),(54,42,44,10),(63,30,31,21),(69,20,20,32),(73,11,11,39),(74.5,.5,.5,46)]
nose=[(-22,0,8),(-12,1,7),(-4,3.8,6),(5,7.8,5.6),(14,13.7,6.4),(18,16.3,7.2),(21,15.2,7.8),(24,10.8,6.3),(26,4.7,4.3),(28,1.3,4),(31,0,4)]
def H(x,y,d):
 X=.93358*x+.35837*d;Y=y
 return Vector((518+.9914*X-.1306*Y,117.7+.1306*X+.9914*Y,26+.93358*d-.35837*x))
def relief(x,y):
 X=abs(x);n,w=table(nose,y)
 return (n*ga(x/w)+6.65*ga((X-8.2)/3.7)*ga((y-21.2)/4.2)-3.4*ga((X-6.3)/2.3)*ga((y-23.1)/1.4)
 +3.25*ga((X-25)/19)*ga((y+13)/6)-5.35*ga((X-24)/14)*ga(y/8.6)
 +3.8*ga((X-34)/14)*ga((y-14)/12)+3.6*ga(x/20)*ga((y-36)/11)-1.4*ga(x/11)*ga((y-49)/3)
 +3.9*ga(x/14)*ga((y-59)/8)+.82*ga((X-3.1)/1.7)*ga((y-30)/5)-.68*ga(x/2)*ga((y-30)/5)-1.3*ga((X-19)/2.7)*ga((y-39)/2.5))
def F(x,y):
 w,r,d=table(cont,y);s=sqrt(max(0,1-(x/w)**2));return d+r*s**.79+relief(x,y)*smooth(.12,.42,s)
def P(x,y,lift=0):return H(x,y,F(x,y)+lift)
def pigment(x,y,z):
 X=abs(x);c=srgb('c78d74')
 for color,t in [('b36c58',.38*ga((X-46)/17)*ga((y-22)/29)),('e27a6f',.55*ga((X-32)/17)*ga((y-16)/8)),('eea28c',.48*ga(x/12)*ga((y-18)/6)),('9f5747',.36*ga((X-10)/4)*ga((y-16)/12)),('6d3736',.96*ga((X-23)/16)*ga((y+3)/8)),('592b31',.85*ga((X-32)/12)*ga((y+4)/5)),('8d5149',.48*ga((X-23)/14)*ga((y-4)/3.9)),('542728',.86*ga((X-6)/3)*ga((y-23)/1.65)),('a3534b',.5*ga(x/18)*ga((y-39)/6)),('9c5549',.26*ga(x/14)*ga((y-49)/3.5))]:
  if t>.001:c=blend(c,srgb(color),t*z)
 return c
colors=[]
def head(u,v):
 y=-85+159.5*v;a=(u-.5)*T;w,r,d=table(cont,y);x=w*sin(a);z=cos(a)
 colors.append(pigment(x,y,smooth(.05,.4,z)))
 return H(x,y,F(x,y) if z>0 else d+r*z)
uv('Dessous du menton',H(0,59,19),(28.3,12.5,30),skin)
o=grid('Visage   /   volumes et ailes du nez',head,288,289,face,True,sub=1);tint(o,colors)
for s in (-1,1):
 uv('Pavillon',H(s*58,22,-2),(10,18,8),skin)
 uv('Conque',H(s*60,22,4),(5.5,10,3.5),mat('Oreille • rosé','ac6054'))
 line('Hélix',lambda t:H(s*(58+8.5*cos(5.5*t-1.6)),22+15*sin(5.5*t-1.6),5),1.75,skin)
 line('Anthélix',lambda t:H(s*(59+4*cos(4.5*t-2)),23+8*sin(4.5*t-2),7),1.2,skin)
 uv('Lobe',H(s*59,34,1),(6.4,7.4,5),skin)
 line('Narine',lambda t:P(s*(3.25+t*6.6),23.62-1.6*sin(pi*t)+.18*t,0.2),lambda t:1.04*sin(pi*t)**.53,dark)
 line('Sillon alaire',lambda t:P(s*(11.2+1.35*sin(t*pi)),18.7+t*5,.04),lambda t:.24*sin(pi*t),water)
 # Regard formé par des surfaces convexes bordées de deux paupières
 def bounds(t):
  y=1.6-3.55*t
  return y-5.22*sin(t*pi)**.77*(.80+.45*t),y+3.45*sin(t*pi)**.8
 def eyept(t,v,offset=0):
  a,b=bounds(t);x=(10.5+t*28.6)*s;y=mix(a,b,v)
  return P(x,y,.28+offset+3.75*sin(t*pi)**.79*(.8+.2*sin(pi*v)))
 colors=[]
 def eye(t,v):
  a,b=bounds(t);y=mix(a,b,v);x=(10.5+28.6*t)*s
  f=sat(1-.55*ga(v/.31)-.6*abs(2*t-1)**3)
  colors.append(blend(srgb('974c46'),srgb('c6b7a9'),f));return eyept(t,v)
 ob=grid('Globe • blanc nacré',eye,42,16,sclera,flip=s==1);tint(ob,colors)
 colors=[]
 def ie(t,v):
  x=24.8*s-1.75+5.88*(2*t-1);q=(s*x-10.5)/28.6;l,h=bounds(q);cy=-.98;dh=sqrt(max(0,1-(2*t-1)**2))*5.94
  y=mix(max(l,cy-dh),min(h,cy+dh),v);z=(y-l)/(h-l)
  xx=(x-24.8*s+1.75)/5.88;yy=(y-cy)/5.94;r=sqrt(xx*xx+yy*yy);an=atan2(yy,xx)
  c=blend(srgb('055051'),srgb('3bbda6'),sat(.5+yy*.48+.16*sin(47*an+5*r)+.11*sin(an*75)+.10*sin(an*109)))
  c=blend(c,srgb('081519'),max(smooth(.78,1,r),smooth(.47,.37,r),.72*smooth(.28,-.75,yy)))
  colors.append(c);return eyept(q,z,.14+.32*(1-r*r))
 ob=grid('Iris • fibres radiales',ie,88,50,iris);tint(ob,colors)
 for X,Y,r in [(-2.2,-2.62,.66),(2.6,.38,.24),(-.6,-2.95,.28)]:
  q=(24.8+s*(X-1.75)-10.5)/28.6;l,h=bounds(q);uv('Reflet du regard',eyept(q,(Y-l)/(h-l),.63),(r,r,.42),spark,nu=14,nv=10)
 for top in [0,1]:
  colors=[]
  def lid(t,v):
   a=bounds(t)[top];w=sin(pi*t)**.66;y=a+(1 if top else -1)*v*w*(5.2 if top else 6.6)
   c=blend(srgb('b07462' if top else '622f2d'),srgb('cd8e72' if top else '9b6254'),v)
   colors.append(blend(c,srgb('52292a'),.38*ga((v-.76)/.15) if not top else 0))
   return P((10.5+28.6*t)*s,y,.14+(.39+3.8*w)*(1-v)**1.5+1.52*w*sin(pi*v)-v**4*.42)
  ob=grid('Paupière mobile' if not top else 'Paupière inférieure',lid,54,10,face,flip=(s==1)==bool(top));tint(ob,colors)
  line('Liseré de cils',lambda t:eyept(t,top,.44),lambda t:(.28+.36*t if top else .71+1.46*t)*sin(pi*t)**.38,kohl,46)
 line('Trait de khôl',lambda t:P((36+8*t)*s,-4.28-1.5*t,2.4*(1-t)+.3),lambda t:1.1*(1-t)+.02,kohl,18)
 for j in range(32):
  t=.08+.90*j/32;q=eyept(t,0,.26);l=(1.9+t*2.7)*rng.uniform(.65,1.08)
  rod('Cils supérieurs',[q,q+Vector((s*l*.36,-.45,l*.51)),q+Vector((s*l*.78,-l*.66,l*.91))],[.34,.23,.015],kohl)
 def browp(t,v):
  x=8.1+34*t;y=-12.6-4.9*sin(pi*t*.8)+3.14*t+3.4*smooth(.56,1,t)
  return P(s*x,y+(v-.5)*5.35*(.8+.2*sin(pi*t))*(1-t**4)*smooth(0,.05,t)**.2,.31+.38*sin(pi*v))
 grid('Arc dessiné',browp,48,7,brow,flip=s==1,th=.32)
 for j in range(32):
  t=.91*j/32
  rod('Poils du sourcil',[browp(t,1),browp(t+.037,.42)+Vector((0,0,.24)),browp(t+.087,-.08)],[.12,.21,.01],inky)
def mouthline(x):
 return 38.7+ .51*ga(x/3.2)-.54*ga((abs(x)-12)/3.2)+.18*x/18
for lower in (True,False):
 colors=[]
 def lips(u,v):
  x=(u-.5)*38.6;t=sin(pi*u)**.73;w=abs(x);y=mouthline(x)+((6.24+.78*ga(x/9)) if lower else -(5.36+1.36*ga((w-4.4)/3.2)-.5*ga(x/2)))*v*t
  d=t*(1.9*(1-v)+sin(pi*v)* (2.84 if lower else 2.45))+.19-.58*v**6
  c=blend(srgb('672c30'),srgb('c6756b' if lower else 'a7504d'),sin(pi*v*.81)**.52)
  colors.append(blend(c,srgb('da957b'),v**11*.75));return P(x,y,d)
 ob=grid('Lèvre inférieure' if lower else 'Arc de Cupidon',lips,72,17,lip,flip=lower);tint(ob,colors)
line('Commissures',lambda t:P((t-.5)*40,mouthline((t-.5)*40),.26+sin(t*pi)**.73*2.12),lambda t:.16+.60*sin(t*pi)**.31,dark,55)
def jewel(n,c,w,h,d,angle=0,frame=True,magic=False,orient=0):
 def pt(x,y,z):
  a=rad(angle);b=rad(orient);X=x*cos(a)-y*sin(a)
  return Vector(c)+Vector((X*cos(b)+z*sin(b),x*sin(a)+y*cos(a),z*cos(b)-X*sin(b)))
 ring=[(0,-h),(w,0),(0,h),(-w,0)]
 if frame:
  vs=[pt(x*s,y*s,z) for z,s in [(-d*.93,1.06),(-d*.18,1.27),(.16*d,1.12),(.21*d,.92)] for x,y in ring]
  ob=mesh(n+' • chaton',vs,quads(4,3,True)+[(0,1,2,3)],gold,sm=False,bev=min(1,w*.1),orient=True)
  rod(n+' • filet',[pt(x*1.17,y*1.17,.11*d) for x,y in ring],min(1.05,w*.13),edge,True,lin=True)
 vs=[pt(x,y,0) for x,y in ring]+[pt(x*.49,y*.46,.69*d) for x,y in ring]+[pt(0,-.04*h,d),pt(0,0,-.76*d)]
 fs=[];ms=[]
 for i in range(4):
  j=(i+1)%4;fs.extend([(i,j,i+4),(i+4,j,j+4),(i+4,j+4,8),(j,i,9)])
  ms.extend([[1,2,3,1],[0,2,2,1],[2,0,3,2],[3,1,0,3]][i])
 o=mesh(n,vs,fs,aqua,False,orient=True);o.data.materials.append(seag);o.data.materials.append(ice);o.data.materials.append(deep)
 if magic:o.data.materials.append(glow);ms[5]=ms[9]=4;ms[8]=ms[6]=0;ms[2]=3;ms[1]=0;ms[7]=3
 for f,i in zip(o.data.polygons,ms):f.material_index=i
 if w>5:rod(n+' • éclat',[pt(0,-h,0),pt(-w*.49,0,d*.69),pt(0,h,0)],[.06,w*.044,.03],ice,lin=True)

def mod(part):
 f=D/(part+'.py')
 if f.exists():exec(compile(f.read_text(encoding="utf-8-sig"),str(f),'exec'),globals())
mod('coiffure')
if mode!='face':
 for part in ('habit','jambes','bras','sceptre','parure'):mod(part)
mod('studio')
if mode=='face':render(close,670,726,10,'Etudes/portrait')
elif mode=='dos':render(rear,776,1144,9,'Etudes/dos')
elif mode=='detail':
 render(cam('Visage',(526,195,30),381,408,16,-7),704,754,12,'Etudes/visage')
 render(cam('Taille',(529,557,55),482,428,36,-4),820,728,9,'Etudes/ceinture')
 render(cam('Chausse',(475,1242,5),582,576,16,-3),800,792,8,'Etudes/bottes')
 render(cam('Prise',(200,408,232),240,220,-42,-1),552,506,8,'Etudes/prise')
elif mode=='profil':render(side,620,985,8,'Etudes/profil')
elif mode=='save':mod('save')
elif mode=='diag':mod('diag')
else:render(hero,812,1218,9,'Etudes/'+mode)

