# Patron des trois longueurs de la redingote. Développement autour du bassin.
def tailswt(p):
 x,y,d=p;X=abs(x);u=smooth(350,493,y)*smooth(-55,63,d)
 k=(.125+.38*smooth(0,81,d))*smooth(6,43,X)
 return mixw(spinewt(y),unit('Cuisse'+side(sign(x))),u*k)
def jupe(s,u,y,r=0):
 t=sat((y-335)/365);o=smooth(338,540,y)
 a=mx(.376+.195*smooth(315,454,y)+.192*smooth(465,648,y),pi,u)
 w=80+68*t;f=83+13*sin(3*t);b=-54-91*t
 b-=11*ga((y-568)/124)
 drape=2.2*sin(9*a-.56)+6.7*cos(14*a+.72*sin(2*t))+.88*sin(24*a+2*t)+4.8*cos(7*a-1.6*t)
 fold=(.21+1.01*t)*drape*smooth(337,410,y)
 X=(w+fold)*sin(a)+7*sin(1.7*pi*t)*sin(a)**3
 z=mx(b,f,(1+cos(a))*.5)+fold*cos(a)+6*ga((a-.916)/.35)*ga((y-431)/72)
 X+=-s*17*t*t*smooth(.0,.63,u)
 Q=shape(a,min(y,399),6)
 P=Q.lerp(V((X,y,z)),smooth(322,399,y))
 P=outward(P,a,r);P.x*=s
 # Contre-pli le long du mollet. Le bas de la doublure retourne à l'intérieur.
 P.x-=s*(16*smooth(648,746,y)*ga((u-.255)/.075)+5*ga((u-.129)/.082)*ga((y-525)/66))
 P.x+=s*7*sin(T*u*1.83)*sin(pi*t)**2
 P.z+=4*sin(12*a+2.7*t)*sin(pi*t)**2
 return P
def robes(s,k,u,v,r=0):
 end=[[(0,658),(.11,618),(.215,690),(.263,741),(.32,719),(.59,647),(.811,630),(1,646)],
 [(0,597),(.096,575),(.20,627),(.273,689),(.327,671),(.53,625),(.79,603),(1,623)],
 [(0,484),(.059,450),(.146,504),(.32,525),(.47,540),(.678,484),(.81,550),(.931,482),(1,447)]][k]
 e=table(end,u)[0];y=mx(313+3*k,e,v)
 u0=[0,.03+.042*smooth(452,606,y),.017+.021*smooth(346,506,y)][k]
 uu=mx(u0,1.0006,u)
 return jupe(s,uu,y,r+k*3.1)
def tracer4(n,c,f,points,w,m,wt,z=.67,N=42):
 def strip(u,v):
  a,b=spl(points,v)
  a1,b1=spl(points,min(1,v+.001));a0,b0=spl(points,max(0,v-.001))
  pa=V(f(a1,b1,z))-V(f(a0,b0,z))
  da=(V(f(a+.0004,b,z))-V(f(a-.0004,b,z)))/.0008
  db=(V(f(a,b+.0004,z))-V(f(a,b-.0004,z)))/.0008
  q=V(f(a,b,z))
  return q+pa.cross(da.cross(db)).normalized()*((w(v) if callable(w) else w)*(u-.5))
 return patch(n,c,strip,2,N,m,wt,.24,1)
for s in (-1,1):
 for k,cloth in enumerate([ivory,vio,viol]):
  def f(u,v,r=0):return robes(s,k,u,v,r)
  patch(['Revers de brocart','Longue traîne','Surjupe en pointes'][k],manteau,f,84,45 if k<2 else 32,cloth,tailswt,1.21,1,.24,flip=s==1)
  for t,r,m,width in [(0,1,thread if k else jacq,1.07),(1,.74,thread if k else satin,1.05)]:
   cord('Liséré de bord',manteau,lambda u:f(u,.999,r) if t else f(.001,u,r),width,m,tailswt,136 if t else 64)
  for small,width in [(.012,.021),(.051,.008)] if k else [(.019,.007)]:
   patch('Passementerie',manteau,lambda u,v:f(u,1-small-width*v,1.02),112,3,thread if k else jacq,tailswt,.23,1)
  if k:
   for j in ([.248,.57,.829] if k==1 else [.229,.551,.83]):
    cord('Couture rayon',manteau,lambda t:f(j,.066+.912*t,.91),.73,thread,tailswt,48)
   pts=[(.002,.966),(.016,.86),(.065,.735),(.102,.654),(.106,.589),(.08,.51),(.081,.422)]
   for flip in (False,True):
    p=[(x if not flip else .131-x,z) for x,z in pts]
    tracer4('Rinceaux',manteau,f,p,lambda v:(.28+sin(pi*(.102+.87*v))**.81)*2.65,thread,tailswt,1.15,58)
   for e in [-1,1]:
    tracer4('Croissant',manteau,f,[(.238,.948),(.24+.05*e,.918),(.24+.086*e,.852),(.24+.093*e,.786)],lambda v:3.71*(1-v)+.31,thread,tailswt,1.19)
  else:
   tracer4('Larmes de soie',manteau,f,[(.002,.952),(.022,.934),(.034,.88),(.017,.821),(.002,.79)],2.3,jacq,tailswt,1.15)
   tracer4('Larmes de soie',manteau,f,[(.052,.963),(.025,.924),(.006,.89)],1.9,jacq,tailswt,1.13)
 # incrustation dorsale ivoire
 def backpanel(u,v,r=0):
  a=(.001+.091*v**.78)*u;y=mx(433,635-6*u,v)
  return jupe(s,1.001-a,y,5.35+r)
 patch('Queue de pie  /  soie',manteau,backpanel,14,30,ivory,tailswt,.85,1,flip=s==-1)
 cord('Bord à la feuille',manteau,lambda t:backpanel(.995,t,.88),1.69,thread,tailswt,58)
 tracer4('Aurore',manteau,backpanel,[(.011,.979),(.28,.916),(.51,.824),(.303,.759),(.003,.684),(.26,.556),(.003,.402)],2.3,thread,tailswt,1.04)

# Déformation de la traîne réglable en pose, sans cache de simulation.
rig['Brise']=0.
rig.id_properties_ui('Brise').update(min=0.,max=1.,description='Soulever les pans de la redingote vers la droite d’Astreline',default=0.)
for ob in manteau.objects:
 if ob.type!='MESH':continue
 ob.shape_key_add(name="Repos")
 k=ob.shape_key_add(name="Brise latérale")
 co=np.zeros(len(k.data)*3,'f');k.data.foreach_get('co',co);q=co.reshape((-1,3))
 x=q[:,0]/U;y=836-q[:,2]/U;z=-q[:,1]/U
 t=np.clip((y-374)/315,0.,1.);t=t*t*(3-2*t)
 h=1/(1+np.exp((x+3)/21))
 outer=1/(1+np.exp((z-42)/12))
 q[:,0]-=U*t*(h*(21+26*outer)-3.4+9*outer)
 q[:,2]+=U*t*(h*(12+16*outer)+6*np.sin(x*.042))
 q[:,1]+=U*t*(h*(3+15*outer)+9*np.sin((x+y*.3)/29))
 k.data.foreach_set('co',co)
 driver=k.driver_add('value').driver;driver.type='AVERAGE'
 var=driver.variables.new();var.name='brise';var.type='SINGLE_PROP';var.targets[0].id=rig;var.targets[0].data_path='["Brise"]'

