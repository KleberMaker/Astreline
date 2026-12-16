# Patron continu, des poignets aux chevilles. Repères de la planche en pied
tronc=[(140,22.4,26,-19.8),(142,22.6,26.1,-19.7),(148,23.3,26.8,-19.9),(155,26.7,28.4,-21.5),(161,32,31.7,-23),(166,41,34.2,-26.4),(170,53,36,-29),(177,60.9,38.2,-33.5),(186,65,41,-37.4),(196,66,45.9,-38.7),(205,64.7,52,-37.6),(213,62.3,58.4,-34.8),(223,58.6,64.2,-30.7),(235,56.9,65,-25.1),(248,54.1,64.3,-19.4),(262,50,67.1,-12),(278,45.1,68,-7),(294,43.2,66.1,-3.6),(305,44.1,65.6,-4.2),(320,50.2,66,-10),(334,56.5,65.9,-18),(351,63.4,64.3,-29.3),(368,69,61.2,-37.6),(381,73.4,58.8,-42.9),(391,76.4,57.3,-43.1),(399,78,56,-41)]
bras=[(61,193,2,26.6,29),(71,192,1,24.3,26.2),(82,192.4,0,21.9,24.9),(94,194,-1,19.5,22),(108,198,-2,18.3,20),(123,199,-3,17.4,18.7),(140,199.2,-4.8,16.3,16.9),(150,199,-6.5,15.9,15.8),(156,199,-7,15.74,16),(164,199.3,-6,16.9,17.7),(175,199.7,-4.9,18.43,18.2),(187,200,-4,18.4,17.9),(203,200.3,-2,16.3,16.3),(219,201,.1,13.4,14.4),(237,202,2,10.5,13.2),(248,202.5,4,9.43,13.1)]
jambes=[(394,40,38.7,57,-41),(410,41.8,40.5,59.7,-35.7),(425,42.6,40.3,62,-25),(444,42.5,40.3,62.4,-23.9),(468,42.3,37.7,60,-22.3),(495,41.4,33,54,-20.3),(522,40.85,27.7,47.5,-17.4),(544,40.4,24.9,43,-15),(559,40.1,23.95,41.4,-15.1),(575,40.4,23.1,40.1,-15.3),(589,41.3,21.9,36.3,-17.9),(602,42.7,22.8,30.5,-20.6),(622,46,26.1,24,-27.9),(645,48.6,28.05,19.9,-32.8),(661,49,27.5,18.7,-33.5),(682,48,24.4,16.4,-31.2),(701,47.7,20.36,14.9,-27.2),(724,47.5,16.2,12.7,-24.94),(747,47.5,13.5,11.44,-22.5),(756,47.5,13.4,11,-21.8),(763,47.5,12.7,11.1,-21.8),(777,47.45,12.1,10.7,-20.8)]
def spinewt(y):
 a=tween('Bassin','Lombaires',smooth(360,294,y))
 a=mixw(a,unit('Colonne'),smooth(303,253,y))
 a=mixw(a,unit('Thorax'),smooth(260,207,y))
 return mixw(a,unit('Cou'),.55*smooth(172,134,y))
def armwt(s,x,y=198,d=0):
 suf=side(s)
 shoulder=smooth(27,65,x)*(1-.83*smooth(198,229,y))
 a=mixw(spinewt(y),unit('Clavicule'+suf),shoulder)
 st=x+(.03*(y-195)) if y<194 else x-.20*(y-194)
 a=mixw(a,unit('Bras'+suf),smooth(46,83,st))
 a=mixw(a,unit('Avant-bras'+suf),smooth(134-1.6*max(0,d*.13),174-1.4*max(0,d*.13),x))
 return mixw(a,unit('Main'+suf),smooth(237,259,x))
def legwt(s,y,x=42,d=16):
 suf=side(s);shift=3.5*(1-sat(x/40))+3.1*sat((14-d)/42)
 a=mixw(spinewt(y),unit('Cuisse'+suf),smooth(328+shift,451+shift,y))
 a=mixw(a,unit('Tibia'+suf),smooth(546,598,y))
 return mixw(a,unit('Pied'+suf),smooth(764,803,y))
def trunk(y,a):
 w,f,b=table(tronc,y);x=w*sin(a);X=abs(x);u=cos(a);d=mx(b,f,(1+u)*.5)
 y1=y-2.65*(1-u)*smooth(164,140,y)
 if u>0:
  d+=17.75*ga((X-29)/24)*ga((y-234)/21)*u**.53+6.85*ga((X-38)/14)*ga((y-228)/25)*u
  d+=2.9*ga((X-32)/17)*ga((y-180)/8)*u-1.45*ga(x/8)*ga((y-202)/33)*u
  d-=2.2*ga((X-32)/17)*ga((y-258)/6)*u
  d-=.75*ga(x/4)*ga((y-308)/5)
  d+=2.19*ga((X-36)/22)*ga((y-371)/24)*u
 else:
  d+=(-u)*(2.94*ga(x/9)*ga((y-286)/97)-3.36*ga((X-32)/16)*ga((y-213)/19)-6*ga((X-35)/24)*ga((y-388)/32)+5.4*ga(x/6)*ga((y-389)/24))
 return V((x,y1,d))
def armp(s,x,a):
 y,d,r,h=table(bras,x)
 return V((s*x,y-r*cos(a)-.86*ga((x-210)/24)*sin(2*a),d-h*sin(a)+1.08*ga((x-156)/7)*cos(2*a)))
def legp(s,y,a):
 cx,r,f,b=table(jambes,y);u=cos(a);sn=sin(a)
 px=cx+r*sn+(.95*ga((y-498)/35)-.76*ga((y-622)/26))*sin(2*a)
 d=mx(b,f,.5+.5*u)
 d+=1.46*ga((y-434)/29)*ga((sn+.12)/.49)*max(u,0)
 d-=3.17*ga((y-414)/6)*max(0,-u)**1.4
 d+=1.66*ga((y-575)/13)*max(u,0)**5-1.47*ga((y-557)/5)*max(u,0)**2
 d+=1.39*ga((y-577)/5)*max(-u,0)**2+1.93*ga((y-661)/54)*ga((sn+.13)/.24)*max(u,0)
 return V((px*s,y,d))
Bv=[];Bf=[];Bw=[];Bm=[]
def ptadd(q,w):
 Bv.append(q);Bw.append(w);return len(Bv)-1
def faceadd(f,m=0):Bf.append(tuple(f));Bm.append(m)
def bridge(p,q,m=0):
 for j in range(len(p)):faceadd([p[j-1],p[j],q[j],q[j-1]],m(j) if callable(m) else m)
N=64;yd=[140,141,143,147,152,157,161,164,166,168,173,178,183,188,193,198,203,208,213,218,222,227,233,238,244,249,254,258,263,268,275,282,289,296,303,310,317,324,331,338,345,352,359,366,372,378,383,388,392]
k0=yd.index(168);k1=yd.index(218);hw=5
def hole(j):return min(abs(j%N-16),abs(j%N-48))
tr={}
for i,y in enumerate(yd):
 for j in range(N):
  if k0<i<k1 and hole(j)<hw:continue
  p=trunk(y,T*j/N);x=abs(p.x);s=1 if p.x>0 else -1
  if y<232:wt=mixw(spinewt(y),armwt(s,x,y,p.z),smooth(153,177,y)*smooth(232,209,y))
  elif y>345:wt=legwt(s,y,x,p.z) if j not in (0,32) else unit('Bassin')
  else:wt=spinewt(y)
  tr[i,j]=ptadd(p,wt)
for i in range(len(yd)-1):
 for j in range(N):
  if k0<=i<k1 and hole(j+.5)<hw:continue
  k=(j+1)%N
  faceadd((tr[i,j],tr[i,k],tr[i+1,k],tr[i+1,j]),1 if i<6 or (hole(j+.5)<7.2 and 226<yd[i]<350) else 0)
last=len(yd)-1
# Col, haut et bas munis d'un retour
p=[tr[0,j] for j in range(N)]
for h in [.22,1.1]:
 q=[ptadd(V((Bv[k].x*(1-h/21),Bv[k].y+(h-.2)*1.25,Bv[k].z*(1-h/23))),Bw[k]) for k in [tr[0,j] for j in range(N)]]
 bridge(p,q,1);p=q
# Arc médian partagé
arc=[tr[last,32]]
for i in range(1,13):
 t=i/12
 if i==12:arc.append(tr[last,0]);continue
 q=spl([Bv[tr[last,32]],(0,404,-26),(0,412,-5),(0,415,13),(0,412,31),(0,404,46),Bv[tr[last,0]]],t)
 arc.append(ptadd(V(q),mixw(unit('Bassin'),{'Cuisse.L':.5,'Cuisse.R':.5},.38*sin(pi*t))))
for s in (-1,1):
 # Raccord de l'emmanchure puis anneaux des bras
 o=16 if s>0 else 48
 p=[tr[k0,o+s*j] for j in range(-hw,hw)]+[tr[i,o+s*hw] for i in range(k0,k1)]+[tr[k1,o+s*j] for j in range(hw,-hw,-1)]+[tr[i,o-s*hw] for i in range(k1,k0,-1)]
 m=len(p)
 p0=p[:]
 for t in [.36,.7,1]:
  q=[]
  for j,k in enumerate(p0):
   a=(j-hw)*T/m
   pp=Bv[k]
   r=armp(s,70,a)
   v=pp.lerp(r,t)
   v.y-=2.84*max(cos(a),0)*sin(t*pi);v.z-=sin(a)*2.62*sin(t*pi)
   wt=mixw(Bw[k],armwt(s,70,r.y,r.z),t);q.append(ptadd(v,wt))
  bridge(p,q);p=q
 for x in [75,80,85,91,98,105,113,121,129,136,142,147,151,154,157,161,167,174,181,189,197,205,213,221,228,234,239,243,246,247.5,248]:
  q=[]
  for j in range(m):
   r=armp(s,x,(j-hw)*T/m);q.append(ptadd(r,armwt(s,x,r.y,r.z)))
  bridge(p,q,1 if x>237 else 0);p=q
 faceadd(p,1)
 # Fourche puis jambes
 p=[tr[last,j*s%N] for j in range(33)]+arc[1:-1]
 ml=len(p)
 def angle(j):return T*(j-5)/ml-.143
 p0=p[:]
 for t in [.17,.39,.61,.8,1]:
  q=[]
  for j,k in enumerate(p0):
   r=legp(s,426,angle(j));q0=Bv[k];v=q0.lerp(r,t)
   v.x+=s*sin(pi*t)*(.29+.92*sin(angle(j)));v.z+=sin(pi*t)*(-3.25*max(0,-cos(angle(j)))+1.1*max(0,cos(angle(j))))
   q.append(ptadd(v,mixw(Bw[k],legwt(s,426,abs(r.x),r.z),t)))
  bridge(p,q);p=q
 for y in [432,439,446,454,463,473,483,493,503,513,523,532,540,547,553,558,563,568,572,576,581,586,591,597,603,609,616,623,631,640,649,658,667,676,685,694,703,712,721,730,739,746,751,755,758,761,764,768,772,775,776.5,777]:
  q=[]
  for j in range(ml):
   v=legp(s,y,angle(j));q.append(ptadd(v,legwt(s,y,abs(v.x),v.z)))
  bridge(p,q,1 if y>764 else 0);p=q
 faceadd(p,1)
# Lisser les jonctions du bassin et de la ceinture scapulaire, en préservant les poignets
near=[set() for _ in Bv]
for f in Bf:
 for i,j in enumerate(f):
  near[j].add(f[i-1]);near[f[i-1]].add(j)
zone=[]
for i,p in enumerate(Bv):
 x,y,d=p;factor=max(smooth(349,390,y)*smooth(470,422,y),smooth(141,167,y)*smooth(251,218,y)*smooth(116,76,abs(x))*smooth(22,51,abs(x)))
 if factor>.01:zone.append((i,factor))
for k in range(10):
 vv=Bv[:];ww=Bw[:]
 for i,fac in zone:
  adj=near[i];a=V();w=0
  for j in adj:
   # Lisser autour de l'anneau avec une pondération par distance
   h=1/max((vv[j]-vv[i]).length,1.3)**.5;a+=h*vv[j];w+=h
  Bv[i]=vv[i].lerp(a/w,.48*fac)
  if k<5:
   tmp={}
   for j in adj:
    for keyb,val in ww[j].items():tmp[keyb]=tmp.get(keyb,0)+val/len(adj)
   Bw[i]=mixw(ww[i],tmp,fac*.5)
bod=mesh('Silhouette   ·   corps continu',body,Bv,Bf,fabric,2,Bw,orient=True)
bod.data.materials.append(panel);bod.data.polygons.foreach_set('material_index',np.array(Bm,'i'))

# Liserés cousus. Transmission des poids par barycentres sur la surface subdivisée.
from mathutils.bvhtree import BVHTree
bpy.context.view_layer.update()
ev=bod.evaluated_get(bpy.context.evaluated_depsgraph_get());em=ev.data;em.calc_loop_triangles()
surf=[V(inv(v.co)) for v in em.vertices]
sw=[{bod.vertex_groups[g.group].name:g.weight for g in v.groups} for v in em.vertices]
tris=[tuple(t.vertices) for t in em.loop_triangles];tree=BVHTree.FromPolygons(surf,tris,all_triangles=True)
def pick(q,n):
 p,norm,index,dist=tree.find_nearest(V(q))
 a,b,c=tris[index];ab=surf[b]-surf[a];ac=surf[c]-surf[a];ap=p-surf[a]
 normal=ab.cross(ac);l=normal.length_squared
 x=ap.cross(ac).dot(normal)/max(l,1e-9);y=ab.cross(ap).dot(normal)/max(l,1e-9)
 first=mixw(sw[a],sw[b],sat(x/max(1e-8,1-y)))
 return p+norm*n,mixw(first,sw[c],sat(y))
def seam(n,fn,count=70,r=.49):
 points=[pick(fn(i/count),.074) for i in range(count+1)]
 for name,m,radx,hoff in [(n,fold,r,0),(n+'   ·   fil',thread,r*.59,.212)]:
  ps=[q[0] for q in points]
  if hoff:ps=[pick(p,.074+hoff)[0] for p in ps]
  tube(name,seams,ps,radx,m,[q[1] for q in points for j in range(7)],7,1)
seam('Col montant',lambda u:trunk(141.5,T*u),96,.66)
seam('Bande d’encolure',lambda u:trunk(159,T*u),96,.46)
seam('Milieu dos',lambda u:trunk(mx(141,390,u),pi),95,.46)
for s in [-1,1]:
 su=side(s)
 for rear in [True,False]:
  sign=-1 if rear else 1
  def raglan(u):
   t,y=spl([(.72,159),(.82,165),(.92,175),(.99,192),(1.04,205),(1.085,217),(.99,229)],u)
   return trunk(y,s*(pi-t if rear else t))
  seam('Épaule'+su,raglan,40)
  def topstitch(u):
   t,y=spl([(.99,229),(.90,248),(.80,272),(.73,291),(.76,310),(.86,327),(.93,352),(.90,373),(.872,392)],u)
   return trunk(y,s*(pi-t if rear else t))
  seam('Flanc'+su,topstitch,76,.43)
  def legline(u):
   y=mx(392,764,u);a=mx(.43,.81,smooth(395,510,y))
   if y<427:return trunk(392,s*(pi-.872 if rear else .872)).lerp(legp(s,427,pi-a if rear else a),(y-392)/35)
   return legp(s,y,pi-a if rear else a)
  seam('Fuseau'+su,legline,140,.43)
 for i in [0,1]:
  seam('Genou'+su,lambda u:legp(s,563+38*i+(-16 if not i else 18)*cos(T*u),T*u),72,.465)
  seam('Coude'+su,lambda u:armp(s,150+7*i+11*cos(T*u+.52),T*u),68,.44)
 for y in [763.5,775.6]:seam('Cheville'+su,lambda u:legp(s,y,T*u),60,.48)
 for x in [237.8,246.6]:seam('Poignet'+su,lambda u:armp(s,x,T*u),60,.49)

