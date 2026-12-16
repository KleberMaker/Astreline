
# Le bord libre, le tarse et le pli palpébral sont des boucles indépendantes sur la même surface.
eyeX=91;eyeD=131;eyeY=326
def eyeball(x,y):
 r=sqrt((abs(x)-91)**2+(y-326)**2)
 z=131+sqrt(61**2-r*r) if r<46 else 171.06-1.148*(r-46)
 return z-.244*(abs(x)-91)*smooth(18,51,abs(abs(x)-91))
def arcEye(t,lo=False,blink=0):
 t=sat(t); x=46.5+90.3*t
 w=abs(sin(t*pi))
 a=341.75-17.65*t
 a-=17.3*w**.858*(1.205-.38*t)+1.3*ga((t-.19)/.153)
 b=341.75-17.65*t+11.33*w**.716*(.85+.22*t)-1.4*ga((t-.09)/.095)
 h=(1-.63)*a+.63*b+1.3*w
 y=mx(b if lo else a,h+(1 if lo else -1)*.59*w**.49,blink)
 return x,y
def lid(t,lo,blink,k):
 x,y=arcEye(t,lo,blink)
 u=2*t-1;v=(1 if lo else -1)*sin(pi*t)**.53
 w=sin(pi*t)
 # Épaisseur du bord, ligne des cils, pli du tarse
 offset,dx,extra=[(-.16,-.4,-2.4),(-.08,-.25,.84),(.15,.16,3.54),(1.6,1.15,5.6),(3.85,2.4,6.1),(6.28,3.82,5.9),(8.64,5.07,5.2),(10.1,6.12,3.3),(11.81,7.23,1.73),(13.7,8.3,3.48),(16.4,9.9,5.3)][k]
 if lo:offset*=.71;extra=mx(extra,4.7,smooth(4,8,k))
 if blink:offset*=mx(1,1.52 if not lo else .76,w*blink*smooth(0,7,k))
 x+=dx*u;y+=v*offset
 y+=smooth(1,9,k)*(-.86*u)
 d=eyeball(x,y)+extra
 # Passage doux de la cornée à la pommette et au relief du sourcil.
 e=smooth(.28,.99,t)
 if k>2:
  ds=surf(x,y)
  vol=smooth(2,12,k)*(.94 if lo else .68)
  vol*=1.-(1 if lo else .73)*w*ga((k-8)/2.3)
  vol+=.22*smooth(1,5,k)*(1-w)
  d=mx(d,ds,sat(vol))
  d=max(d,eyeball(x,y)+3.6)
  if not lo:
   d-=.86*w*ga((k-8)/.85)*(1-blink*.73)
  d+=.3*ga((k-3)/1.4)
 return V((x,y,d))
def lidcol(t,lo,p,k):
 c=colorface(*p)
 if k<=1:return ink('a45d54' if lo else '4e2525')
 dark=ink('32191a');um=ink('63362d')
 if not lo:
  if k==2:return blend(ink('712e28'),ink('241518'),smooth(0,.35,t))
  if k==3:return blend(ink('844539'),ink('271419'),smooth(.07,.46,t))
  c=blend(c,ink('d99375'),.39*ga((k-5)/2.1)*ga((t-.36)/.42))
  c=blend(c,dark,.75*ga((k-8)/1.14)*sin(pi*t)**.3+.19*t**2)
  c=blend(c,dark,.58*ga((k-3.85)/1.3)*smooth(.28,.88,t))
 else:
  if k==2:return blend(ink('c4806b'),ink('7c3c34'),t)
  c=blend(c,um,.69*ga((k-4.1)/2.1)*smooth(.03,.54,t))
  c=blend(c,sun,.18*ga((k-7)/2.0))
 return c
eyeloops={}
def lidT(j,n):
 t=1-abs(j/(n*.5)-1)
 return mx(t,(1-cos(pi*t))*.5,.34)
for s in [-1,1]:
 name='Orbites'+side(s);bd=contour(name,s);n=len(bd);pr=bd;ss={};lst=[];eyeloops[s]={}
 for k in range(16,-1,-1):
  ring=[]
  for j,vi in enumerate(bd):
   t=lidT(j,n);lo=j>n//2
   p=lid(t,lo,0,min(k,10));cl=lid(t,lo,1,min(k,10))
   c=lidcol(t,lo,p,min(k,10))
   if k>10:
    w=(k-10)/7.;b=mrx(P3[vi],s)
    q=p.lerp(b,w);cd=cl.lerp(b,w)
    if k<16:
     for e in [q,cd]:
      d=surf(e.x,e.y)
      e.z=mx(e.z,d,smooth(.0,.91,w))
    c=blend(colorface(*q),c,1-smooth(0,.61,w))
    p=q;cl=cd
   idx=add(mrx(p,s),c,name);ring.append(idx)
   closed[idx]=mrx(cl,s)
   if k>=9:ss[idx]=.47 if k>10 else .25 if k==10 else .08
   ss[vi]=.36
  lst.extend(ring);span(pr,ring,2 if k<=1 else 0);pr=ring
  eyeloops[s][k]=ring
 # Passe de relaxation identique au repos et en fermeture.
 old={i:P3[i] for i in ss}
 for i in ss:P3[i]=closed.get(i,old[i])
 recalc(ss,5)
 for i in ss:closed[i]=P3[i];P3[i]=old[i]
 recalc(ss,5)
 zones[name]=lst

