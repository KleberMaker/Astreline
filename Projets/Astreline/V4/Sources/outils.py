# Conservation des matériaux et du dessin des accessoires de la première étude.
v1=source('V1/forge')
legacy=globals().copy();legacy.update(Vector=V,scale=.001235,sl=.119,cs=sqrt(1-.119**2),C=boots,world=W)
lJ=source('V1/jambes');lP=source('V1/parure');lH=source('V1/habit')
exec(part(v1,'def link(','model=col(') if False else part(v1,'def link(','skin=mat(')+part(v1,'vio=mat(','# Sculpture')+part(v1,'def jewel(','def mod(')+part(lJ,'def band(','lp=[')+part(lH,'def outer(','bodyprof=')+part(lP,'def fabric(','# Double rang'),legacy)
for name in 'gold edge brass patina thread aqua seag ice deep glow spark vio viol mid ivory cream lace pants leather brown welt seam boot'.split():globals()[name]=legacy[name]
oldset=set(char.all_objects)
def glaze(m,e=0):
 p=bs(m);p.inputs['Emission Strength'].default_value=e;p.inputs['Emission Color'].default_value=m.diffuse_color
for m,e in [(aqua,.49),(seag,.114),(ice,1.18),(deep,.31),(glow,2.38)]:glaze(m,e)
def blendmat(n,c,r,met=0,bump=None,coat=0,sheen=0):
 return mat('IV   /   '+n,c,r=r,met=met,bump=bump,coat=coat,sheen=sheen)
ink=blendmat('Cuir de Cordoue','4b3434',.51,.02,(780,.21,.00017),.043)
goldp=blendmat('Or pâle','ffe0ac',.26,.72,(462,.14,.00014),.21)
satin=blendmat('Satin craie','e9cdb5',.44,.025,(900,.159,.00013),.04,.11)
jacq=blendmat('Damas','c2a282',.491,.25,(1226,.1,.000152),.04,.09)
glove=blendmat('Peau d’agneau','3c2d38',.465,.035,(941,.21,.00013),.095)
navy=blendmat('Drap d’encre','29263e',.642,.015,(675,.26,.00018),0,.19)
skinf=mat('IV   /   Carnation','c48b6d',.477,skin=True,bump=(1450,.31,.00017))
def skincls():
 # La combinaison existante sert de support au pantalon et au haut du buste.
 for ob in list(seams.objects):
  if not ob.name.startswith(('Genou','Fuseau')):ob.hide_render=True;ob.hide_set(True)
 feet.hide_render=True;feet.hide_viewport=True
 me=bod.data;me.materials[0]=pants;me.materials[1]=pants
 me.materials.append(skinf);me.materials.append(glove)
 for face in me.polygons:
  x,y,d=inv(face.center);a=abs(x)
  if y<228 and a<194:face.material_index=2
  elif a>172 and y<249:face.material_index=3
 for ob in hands.objects:
  if ob.name.startswith('Paume'):ob.data.materials[0]=glove
  elif not ob.name.startswith('Ongle'):
   ob.data.materials.append(glove)
   for f in ob.data.polygons:
    if abs(inv(f.center).x)<(279 if ob.name.startswith('Pouce') else 295):f.material_index=1
skincls()
def bevel(ob,b):
 if b:
  be=ob.modifiers.new('Roulé','BEVEL');be.width=U*b;be.segments=3;be.limit_method='ANGLE';be.angle_limit=.62;be.harden_normals=True
 return ob
def bind(o,wt):
 if isinstance(wt,str):weights[o]=wt
 else:weightmap(o,[wt(inv(v.co)) for v in o.data.vertices])
 return o
def patch(n,c,fn,nx,ny,m,wt,th=.7,sub=1,be=0,wrap=False,flip=True,uvwt=False):
 vs=[];gw=[]
 for j in range(ny+1):
  for i in range(nx if wrap else nx+1):
   u=i/nx;v=j/ny;q=V(fn(u,v));vs.append(q)
   if not isinstance(wt,str):gw.append(wt(u,v,q) if uvwt else wt(q))
 ob=mesh(n,c,vs,faces(nx,ny,wrap),m,sub,wt if isinstance(wt,str) else gw,flip=flip,th=th)
 return bevel(ob,be)
def cord(n,c,fn,r,m,wt,k=36,N=7,sub=0,uvwt=False,front=(0,0,1)):
 ps=[V(fn(i/k)) for i in range(k+1)]
 rr=[r(i/k) for i in range(k+1)] if callable(r) else r
 bones=wt if isinstance(wt,str) else [g for j,q in enumerate(ps) for g in [wt(j/k,q) if uvwt else wt(q)] for _ in range(N)]
 return tube(n,c,ps,rr,m,bones,N,sub,front)
def path(n,c,ps,r,m,wt,k=26,N=7):
 return cord(n,c,lambda t:spl(ps,t),r,m,wt,k,N)
def oval(n,c,center,ax,ay,r,m,bone,N=40):
 return cord(n,c,lambda t:V(center)+V(ax)*cos(t*T)+V(ay)*sin(t*T),r,m,bone,N,8)
def ball(n,c,p,sz,m,wt,rot=None):
 ob=uv(n,c,p,sz,m,wt if isinstance(wt,str) else None,rot=rot,nu=18,nv=10)
 if not isinstance(wt,str):bind(ob,wt)
 return ob
def block(n,c,p,sz,m,wt,rot=None,b=.72):
 if rot==None:rot=Matrix.Identity(3)
 a,h,l=sz
 vs=[V(p)+rot@V((x*a*.5,y*h*.5,z*l*.5)) for z in (-1,1) for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]]
 ob=mesh(n,c,vs,faces(4,1,True)+[(0,1,2,3),(7,6,5,4)],m,orient=True,sm=False)
 return bevel(bind(ob,wt),b)
def ringbuckle(n,c,p,w,h,ang,yaw,wt):
 rot=Matrix.Rotation(rad(yaw),3,'Y')@Matrix.Rotation(rad(ang),3,'Z')
 z=lambda x,y,d=0:V(p)+rot@V((x,y,d))
 for b in (-1,1):
  block(n,c,z(b*w*.5,0),(2.21,h+1.93,2.8),gold,wt,rot,.55)
  block(n,c,z(0,b*h*.5),(w+1.8,2.14,2.8),gold,wt,rot,.54)
 path('Ardillon',c,[z(-w*.54,0,1),z(-w*.24,0,1.9),z(.54,0,1.5)],.87,edge,wt,12)
 ball('Œillet',c,z(0,0,.1),(1.72,1.72,.8),welt,wt,rot)
def gem(n,c,p,w,h,d,wt,ang=0,yaw=0):
 rot=Matrix.Rotation(rad(yaw),3,'Y')@Matrix.Rotation(rad(ang),3,'Z')
 pt=lambda x,y,z:V(p)+rot@V((x,y,z))
 border=[(0,-h),(w,0),(0,h),(-w,0)]
 vs=[pt(x*s,y*s,z) for z,s in [(-d,1.06),(-d*.21,1.33),(.16*d,1.15),(.20*d,.92)] for x,y in border]
 ob=mesh(n+'   ·   or',c,vs,faces(4,3,True)+[(0,1,2,3)],gold,sm=False,orient=True);bevel(bind(ob,wt),min(.53,w*.093))
 vs=[pt(x,y,0) for x,y in border]+[pt(x*.49,y*.46,.69*d) for x,y in border]+[pt(0,-.04*h,d),pt(0,0,-.76*d)]
 fs=[];ms=[]
 for i in range(4):
  j=(i+1)%4;fs.extend([(i,j,i+4),(i+4,j,j+4),(i+4,j+4,8),(j,i,9)])
  ms.extend([[1,2,3,1],[0,2,2,1],[2,0,3,2],[3,1,0,3]][i])
 o=mesh(n,c,vs,fs,aqua,sm=False,orient=True);bind(o,wt)
 for m in (seag,ice,deep):o.data.materials.append(m)
 for f,i in zip(o.data.polygons,ms):f.material_index=i
 return o
def outward(p,a,r=0):return V(p)+V((r*sin(a),0,r*cos(a)))
def sign(x):return 1 if x>=0 else -1
def torsoW(p):
 x,y,d=p;X=abs(x);u=spinewt(y)
 if y<232 and X>27:
  return mixw(u,armwt(sign(x),X,y,d),smooth(154,183,y)*smooth(234,213,y)*smooth(24,62,X)*.43)
 return u
def booty(p):return legwt(sign(p.x),p.y,abs(p.x),p.z)
def softm(p):return spinewt(p.y)
def handw(p):return armwt(sign(p.x),abs(p.x),p.y,p.z)
def dplane(s):return V((s,0,0))

