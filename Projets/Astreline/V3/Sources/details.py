
# Surface cornéenne et couleur de l'iris en quads, sans pôle au centre pupillaire.
skinTree=BVHTree.FromPolygons(P3,G3)
def frontray(x,y):
 p=skinTree.ray_cast(V((x,y,426)),V((0,0,-1)))[0]
 if p:return p.z
 return surf(x,y)
def placard(n,bone,fn,matr,res,s):
 rgb=[]
 def coord(u,v):
  a,b=sqdisc(u*2-1,v*2-1)
  p,c=fn(a,b,s);rgb.append(c)
  return H(*p)
 return grid(n+side(s),eyescol,coord,res,res,matr,bones=bone,colors=rgb,flip=s==1)
def sclera(a,b,s):
 x=91+51*a;y=326+51*b;d=eyeball(x,y)
 t=sat((x-46.5)/90.3)
 y0=arcEye(t)[1];y1=arcEye(t,True)[1]
 c=blend(ink('c1b2a7'),ink('8a574d'),.49*smooth(.28,.92,abs(a)))
 c=blend(c,ink('693c36'),max(.67*smooth(.36,.92,abs(a)),.805*smooth(18,-4,y-y0),.59*smooth(8,-3,y1-y)))
 c=blend(c,ink('412326'),smooth(.47,.91,abs(a))*.82)
 c=blend(c,ink('ad665b'),smooth(59.3,54,x)*.96)
 c=blend(c,ink('ffe3cb'),.81*ga((x-53.2)/2.05)*ga((y-338.6)/1.07))
 return (s*x,y,d-3.8*smooth(.93,.99,a*a+b*b)),c
def cornea(a,b,s):
 v=sqrt(a*a+b*b);r=19.75*v;phi=atan2(a,b)
 x=19.75*a;y=19.75*b
 d=sqrt(61**2-r*r)+.80+1.85*(1-v*v)+.30*ga(v/.64)
 f=.124*sin(63*phi+v*5)+.113*cos(phi*112+4*sin(v*1.41))+.074*sin(phi*314+v*8)+.072*sin(89*phi-4*v)
 c=blend(ink('0e3846'),ink('739e9d'),sat(.46+.36*b+f))
 c=blend(c,ink('e6bd77'),(.30+.24*sin(23*phi)) * ga((v-.495-.038*sin(42*phi))/.117))
 c=blend(c,ink('588475'),.16*(1+sin(11*phi)))
 c=blend(c,ink('102326'),max(smooth(.796,.999,v),.91*smooth(.57,-.44,b)))
 c=blend(c,ink('131718'),smooth(.402,.368,v))
 for X,Y,R0,K in [(-3.9,-6.84,2.32,.93),(.18,-6.42,.97,1),(8.2,8.4,.74,.36)]:
  c=blend(c,ink('fff4e5'),K*smooth(1.13,.84,sqrt((x*s-X)**2+(y-Y)**2)/R0))
 return (s*(91+x),326+y,131+d),c
for s in [1,-1]:
 suf=side(s)
 placard('Sclère','Tête',sclera,sclere,48,s)
 placard('Iris • couronne jade','Œil'+suf,cornea,iris,98,s)


def appendtube(vs,fs,path,width,N=5):
 meshv,meshf=tubegeom(path,width,N)
 k=len(vs);vs.extend(meshv);fs.extend([tuple(k+i for i in f) for f in meshf])
def browmotion(p,n):
 x,y,d=p;X=abs(x);s=1 if n.endswith('L') else -1
 t=ga((y-267)/34)*ga((X-85)/78)*smooth(65,174,d)*smooth(-6,29,s*x)
 return V((x-s*(6 if n.startswith('Froncer') else 1.4)*t,y+(13*ga((X-46)/47) if n.startswith('Froncer') else -17)*t,d+2.6*t))
def buildbrow(n,vs,fs,s,m,sub=0,paint=None):
 o=mesh(n+side(s),eyescol,[H(*q) for q in vs],fs,m,sub,bones='Tête',colors=paint)
 for name in ['Hausser'+side(s),'Froncer'+side(s)]:
  key(o,name,[H(*browmotion(q,name)) for q in vs],name)
 return o
def browline(t):
 return table([(0,289,1.8),(.052,287.3,21.8),(.155,283.1,26.8),(.32,275.8,27.75),(.52,264.5,22.4),(.667,258,18.6),(.765,257.8,16.9),(.876,261.3,9.3),(.95,267.8,4.35),(1,275,0.27)],t)
def browpoint(t,u,s,extra=0):
 y,w=browline(t)
 x=31+133*t+(u-.5)*t*2
 y+=w*(u-.5)
 d=frontray(x*s,y)
 return V((x*s,y,d+.56+1.23*sin(sat(u)*pi)*abs(sin(pi*t))**.42+extra))
browvelvet=mat('A03 | Sourcils • dégradé','412827',.69,paint=True)
for s in [-1,1]:
 vs=[];ps=[]
 for j in range(10):
  for i in range(53):
   t=i/52;u=j/9
   q=browpoint(.029+.938*t,.093+.818*u,s,-.135)
   c=blend(ink('492c23'),ink('21161a'),.22+.17*sin(t*16))
   c=blend(c,colorface(*q),min(.68,.33*abs(2*u-1)**5+.43*ga(t/.151)+.51*ga((1-t)/.16)))
   vs.append(q);ps.append(c)
 fs=faces(52,9)
 if s>0:fs=[f[::-1] for f in fs]
 buildbrow('Sourcil • fond',vs,fs,s,browvelvet,1,ps)
 for j in range(2):
  vs=[];fs=[]
  for i in range(191 if j==0 else 148):
   t0=rng.uniform(.001,.916)
   u0=rng.uniform(.37,.948) if j==0 else rng.uniform(.002,.58)
   inner=smooth(.187,0,t0)
   dt=(.181-inner*.14)*rng.uniform(.68,1.29)
   u1=mx(rng.uniform(.02,.46),rng.uniform(-.065,.23),inner) if j==0 else rng.uniform(.14,.78)
   t1=min(1.,t0+dt)
   pts=[];rr=[]
   thick=rng.uniform(.211,.393)*(1-inner*.1)
   for step in range(7):
    f=step/6;h=sin(pi*f)
    t=mx(t0,t1,f)-inner*.013*h
    u=mx(u0,u1,f)-(.121 if j==1 else .12)*h
    p=browpoint(t,u,s,1.05*h+.13*(1-f)+(.29 if j else .0))
    p.y-=inner*(f**1.5)*rng.uniform(1.2,2.4)
    pts.append(p);rr.append(thick*(.05+(1-f)**.66)*(.76+.24*h))
   appendtube(vs,fs,pts,rr,5)
  buildbrow('Sourcil • '+('ligne supérieure' if j else 'implantation'),vs,fs,s,brun if not j else kh)
# Finition des bords libres, ligne humide et mèches de cils raccordées au clignement.
def onlid(s,t,lower,bl,k):
 p=lid(t,lower,bl,k)
 return mrx(p,s)
def eyeobject(n,s,m,fn,sub=0):
 vs,fs=fn(0)
 ob=mesh(n+side(s),eyescol,[H(*q) for q in vs],fs,m,sub,bones='Tête')
 key(ob,'Cligner'+side(s),[H(*q) for q in fn(1)[0]],'Cligner'+side(s))
 return ob
for s in [-1,1]:
 for lo in [False,True]:
  def edge(bl):
   pts=[];rr=[]
   for i in range(55):
    t=.01+.98*i/54
    q=onlid(s,t,lo,bl,3 if not lo else 2)
    if lo:
     q.z+=.21;w=(.21+.46*t)*sin(pi*t)**.36;pts.append(q);rr.append((w,.46))
    else:
     q.y-=.24;q.z+=.2;w=(.56+2.21*t**1.45)*sin(pi*t*.91)**.43
     pts.append(q);rr.append((w,.34+.61*t))
   return tubegeom(pts,rr,7)
  eyeobject('Ligne humide' if lo else 'Ligne des cils',s,water if lo else kh,edge,1)
  hairs=[]
  count=39 if lo else 81
  for i in range(count):
   t=.116+(.87*(i+rng.random())/count)
   hairs.append((t,(7.9 if lo else 19.2)*(.37+t*.67)*rng.uniform(.62,1.22),(.258 if lo else .51)*rng.uniform(.69,1.25),rng.uniform(-.08,.14)))
  def lash(bl):
   v=[];f=[]
   for t,l,h,ang in hairs:
    b=onlid(s,t,lo,bl,3)
    if lo:b.z-=.36
    path=[];rr=[]
    for j in range(7):
     u=j/6.
     lift= (u*.66+.05*sin(pi*u)) if lo else (-.72*u+.24*sin(u*pi)+bl*(.82*u+.135*sin(pi*u)))
     path.append(b+V((s*(1.16*(t-.26)+ang)*l*u,l*lift,l*(1.093*u+(.39 if lo else .21)*sin(pi*u))+h*.42)))
     rr.append((.023+(1-u)**.67)*h)
    appendtube(v,f,path,rr)
   return v,f
  eyeobject('Cils • rang inférieur' if lo else 'Cils • rang supérieur',s,cil,lash)
 def wing(bl):
  p0=onlid(s,.875,False,bl,3)
  pts=[];rr=[]
  for j in range(23):
   t=j/22.;x=mx(abs(p0.x),166,t)
   y=mx(p0.y,307.6,t)+sin(t*pi)*(5.32-bl*3.3)
   d=frontray(s*x,y)
   q=V((s*x,y,mx(p0.z,d+.096,smooth(0,.29,t))))
   pts.append(q);rr.append((.042+2.11*sin(.62+t*(pi-.62))**1.76,.025+.7*(1-t)))
  return tubegeom(pts,rr,10)
 eyeobject('Pointe de khôl',s,kh,wing)

