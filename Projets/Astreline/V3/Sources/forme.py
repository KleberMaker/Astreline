# Tables en pixels de la planche tête. x latéral, z vers le bas, d en avant.
# z de contrôle, hauteur du masque, profondeur axiale, largeur, niveau latéral, profondeur latérale, hauteur occipitale, recul
sk=[
(37,37,8,.01,37,8,37,8),(63,63,131,102,63,-7,63,-132),(91,91,174,144,91,-8,91,-179),
(129,129,203,169,129,-7,129,-211),(176,176,224,186,176,-7,176,-235),
(220,220,237,192,220,-6,220,-247),(243,243,243,193,243,-7,243,-251),(269,269,249,191,269,-7,269,-249),
(291,291,243,188,291,-6,291,-246),(321,321,238,182,321,-5,321,-238),
(351,351,231,179,351,-5,351,-224),(378,378,233.5,176,378,-5,378,-211),
(400,400,241.5,172.5,398,-4,396,-198),(420,420,245,166,414,-4,409,-187),
(435,435,249,164.5,425,-4,419,-179),(448,448,254,162,435,-3,428,-171),
(463,463,259.4,158.5,448,-1,438,-164),(487,487,259.8,152,470,1,457,-154),
(507,507,258.7,148,487,3,471,-148.5),(527,527,255.7,145.5,504,4,486,-144),
(540,540,250.2,141.9,517,7,497,-142),(550,550,248.9,137.5,526,9,506,-141),
(561,561,253.7,132.7,535,9,515,-141.5),(574,574,255.4,124.4,543,9,524,-143),
(586,586,251.2,116.8,551,6,533,-145),(595,595,245.5,111.4,558,1,542,-147),
(604,604,235,111,564,-5,550,-151),(611,611,221,108,568,-11,557,-154),
(618,613,204,107,572,-17,564,-158),(626,611,183,106,576,-22,571,-161.5),
(634,607,161,106,580,-27,578,-164.2),(642,602,141,107,584,-32,585,-167),
(650,597,121,107,589,-37,592,-168.5),(658,594,103,108,595,-42,599,-169),
(666,595,91,109,601,-46,606,-169.8),(674,600,82,110,607,-48,613,-171),
(682,609,75,111,615,-51,620,-172.7),(694,622,69.5,112,627,-53,631,-174),
(710,642,62,116,645,-56,645,-175),(730,665,57,116,665,-59,665,-174),
(755,700,54,115,700,-63,700,-177),(778,735,59,114,735,-62,735,-182),(798,772,70,122,772,-60,772,-191),(820,809,90,148,809,-55,809,-207)]
# Axe du nez, largeur de l'arête puis modelé de l'aile
ndat=[(258,0,31),(285,2.4,30),(304,4,22),(322,3.8,19),(338,8,19.5),(352,17,20.2),(367,27.8,21.5),(380,37,22.4),(390,48,23),(399,57.5,25),(406,60.4,25.8),(413,60.6,25.7),(419,57.3,24.3),(425,50,21.7),(429,41.4,20),(433,34.4,15),(438,25.4,12.2),(442,17,10.8),(447,8.35,9.3),(452,3,8.3),(461,0,7)]
def nasal(x,z):
 X=abs(x)
 if not 258<z<461 or X>88:return 0.
 amount,width=table(ndat,z)
 a=amount*ga((X/width)**1.11)
 # soutien de l'aile, bord externe et sillon alaire
 a+=20.2*ga((X-30.7)/12.53)*ga((z-426.3)/17.2)
 a+=4.5*ga((X-34.8)/7.1)*ga((z-418)/11)
 a-=3.9*ga((X-24.8)/7.4)*ga((z-412)/11)
 a-=6.7*ga((X-42.6)/4.2)*ga((z-427)/17)
 a-=4.9*ga((X-26)/15)*ga((z-443)/4.6)
 a+=3.4*ga((X-17)/12)*ga((z-378)/54)
 return a
def delta(x,z):
 X=abs(x);a=nasal(x,z)
 a+=10.8*ga((X-90)/55)*ga((z-274)/26)
 a-=10.1*ga((X-146)/24)*ga((z-302)/38)
 a-=20.8*ga((X-86)/58)*ga((z-325)/35)
 a+=8.7*ga((X-112)/53)*ga((z-383+.19*(X-112))/51)
 a+=5.1*ga((X-63)/48)*ga((z-381)/58)
 a-=1.95*ga((X-132)/42)*ga((z-465)/53)
 a+=2.9*ga((X-10.4)/4.5)*ga((z-462)/15)-1.0*ga(x/5.6)*ga((z-463)/14)
 a-=2.2*ga((X-49-(z-453)*.51)/11)*ga((z-472)/31)
 a-=2.44*ga(x/37)*ga((z-538)/10)
 a+=1.3*ga(x/27)*ga((z-580)/26)
 return a
# Maillage global. Densité augmentée au centre du visage, puis décroissante vers le crâne.
nring=128;nside=32
ak=[(0,0),(1,.028),(3,.091),(6,.192),(8,.277),(12,.46),(14,.552),(17,.71),(20,.884),(22,1.015),(24,1.14),(28,1.358),(32,pi/2),(36,1.78),(46,2.282),(64,pi)]
def theta(z,j):
 t=smooth(100,300,z)*smooth(753,515,z)
 if j>nside:t*=.56
 return mx(pi*j/64,table(ak,j)[0],t)
def section(z,a):
 y,f,w,ys,ds,yo,o=table(sk,z)
 u=cos(a);v=sin(a);x=w*v
 if u>=0:
  alpha=mx(1,.795,smooth(102,247,z)*smooth(637,460,z))
  d=ds+(f-ds)*u**alpha
  # Lignes de la mandibule, du menton et de la gorge
  yy=mx(ys,y,u**mx(1.38,1.86,smooth(515,606,z)*smooth(663,616,z)))
  yy+=1.3*ga((z-484)/34)*sin(a*2)**2
  d+=delta(x,yy)*smooth(.0,.44,u)*smooth(642,598,z)
  d-=6.45*ga((z-573)/42)*ga((v-.67)/.34)
  d-=16.5*ga((z-624)/42)*ga((v-.71)/.32)
  # modelé sous-mandibulaire
  yy-=14.58*ga((z-633)/53)*ga((v-.797)/.341)
  x-=4.6*ga((z-633)/34)*ga((v-.795)/.21)
 else:
  d=ds-(o-ds)*u;yy=mx(ys,yo,-u)
 x+=v**3*(8.1*ga((z-618)/57)+5.2*ga((z-693)/48))
 if 500<z<743:
  d+=2.55*ga((a-mx(1.76,.36,sat((z-531)/230)))/.153)*ga((z-636)/112)
 return V((x,yy,d))
def surf(x,y):
 w=table(sk,y)[2];a=asin(sat(abs(x)/w))
 z=y
 for _ in range(3):
  v=section(z,a);z+=y-v.y;w=table(sk,z)[2];a=asin(sat(abs(x)/w))
 return section(z,a).z
def pos(x,y,diff=0):return V((x,y,surf(x,y)+diff))
P3=[];G3=[];C3=[];kind=[];tag=[];closed={};jawlo=set();edgesets={};zones={}
def add(q,c=None,k='Peau'):
 i=len(P3);P3.append(V(q));C3.append(c if c!=None else colorface(*q));tag.append(k);return i
def quad(f,m=0):
 assert len(f)==len(set(f))==4
 G3.append(tuple(f));kind.append(m)
def span(a,b,m=0):
 assert len(a)==len(b)
 for i in range(len(a)):quad((a[i-1],a[i],b[i],b[i-1]),m)
def loop2(x,y,w,h,ind):
 assert h%2==0
 return [ind(x,y+j) for j in range(h//2,0,-1)]+[ind(x+i,y) for i in range(w)]+[ind(x+w,y+j) for j in range(h)]+[ind(x+i,y+h) for i in range(w,0,-1)]+[ind(x,y+j) for j in range(h,h//2,-1)]
def gridcap(r,n,m,fn):
 # Intérieur d'un disque par carreaux, exactement soudé au contour.
 assert len(r)==2*(n+m)
 ind=loop2(0,0,n,m,lambda i,j:(i,j))
 g={ij:ix for ij,ix in zip(ind,r)}
 for i in range(1,n):
  for j in range(1,m):
   g[i,j]=fn(i/n,j/m)
 for j in range(m):
  for i in range(n):quad((g[i,j],g[i+1,j],g[i+1,j+1],g[i,j+1]))
 return g
def recalc(wgt,steps=4,color=False,axis=(1.,1.,1.)):
 adj={i:set() for i in wgt}
 for f in G3:
  for j,k in enumerate(f):
   if k in adj:adj[k].update((f[j-1],f[(j+1)%4]))
 for _ in range(steps):
  p=P3[:];c=C3[:]
  for i,t in wgt.items():
   if not adj[i] or t<=0:continue
   av=sum((p[j] for j in adj[i]),V())/len(adj[i]);q=p[i].lerp(av,t)
   P3[i]=V([mx(p[i][a],q[a],axis[a]) for a in range(3)])
   if color:C3[i]=blend(c[i],tuple(sum(c[j][k] for j in adj[i])/len(adj[i]) for k in range(4)),t)
def sqdisc(x,y):
 if x==0 and y==0:return 0,0
 if abs(x)>abs(y):
  r=x;a=pi*.25*y/x
 else:
  r=y;a=pi*.5-pi*.25*x/y
 return r*cos(a),r*sin(a)
def mrx(q,s):return V((q[0]*s,q[1],q[2]))
def circ(ps,t):
 tt=(t%1)*len(ps);i=int(tt);u=tt-i
 a,b,c,d=[ps[(i+k)%len(ps)] for k in [-1,0,1,2]]
 return V([y+.5*u*(z-x+u*(2*x-5*y+4*z-w+u*(3*(y-z)+w-x))) for x,y,z,w in zip(a,b,c,d)])
def polar(i,num):
 t=i/num;a=T*t
 return -cos(a),-sin(a)
zgrid=[91,102,114,127,140,154,168,181,194,206,218,229,239,249,258,267,276,285,294,303,311,318,325,332,340,348,356,366,376,385,393,400,406,412,417,421,425,429,433,437,441,445,450,455,461,468,475,483,491,499,507,515,523,531,539,547,554,561,568,575,582,589,595,601,606,611,616,622,629,636,643,650,657,664,671,678,686,694,702,710,719,730,741,752,762,773,784,795,806,819]
# Chambres à reconstruire par anneaux. Les arêtes périmétriques sont partagées.
holes={}
def zone(name,x0,z0,x1,z1):
 a=zgrid.index(z0);b=zgrid.index(z1)
 assert not (b-a)%2,(name,b-a)
 holes[name]=(x0,a,x1,b)
for s in [-1,1]:
 def both(n,a,b,c,d):zone(n+side(s),min(a*s,c*s),b,max(a*s,c*s),d)
 both('Orbites',4,276,23,376)
 both('Fosses',1,417,7,441)
 both('Pavillon',30,303,41,483)
zone('Bouche',-15,455,15,547)
g={}
def miss(i,j,f=False):
 return any(a<i<c and b<j<d for a,b,c,d in holes.values())
for k,z in enumerate(zgrid):
 for j in range(-64,64):
  if miss(j,k):continue
  q=section(z,theta(z,abs(j)));q.x*=1 if j>=0 else -1
  if j in (-64,0):q.x=0.
  if abs(j)<=10 and 390<=z<=455:
   q.y=z; q.z=surf(q.x,z)
  if z>=547 and abs(j)<15:
   q.y+=min(z-q.y,5)*smooth(597,547,z)
  g[j,k]=add(q)
for k,z in enumerate(zgrid[:-1]):
 for j in range(-64,64):
  if miss(j+.5,k+.5):continue
  j1=j+1 if j<63 else -64
  quad((g[j,k],g[j1,k],g[j1,k+1],g[j,k+1]))
def contour(name,s=1):
 a,b,c,d=holes[name]
 ring=loop2(a,b,c-a,d-b,lambda i,j:g[(i if s>0 else c-(i-a)),j])
 return ring
# Calotte en quads. Les quatre sommets de redirection sont hors du masque.
cap=[g[((i+64)%128)-64,0] for i in range(128)]
def skullcap(u,v):
 x,y=sqdisc(u*2-1,v*2-1)
 r=(x*x+y*y)**.5
 return add((-144*y,37+48*r*r+6*r**4,-2.5*r*r-176.5*x))
# Bord gauche du carré = milieu du front
top=gridcap(cap,32,32,skullcap)
wgt={i:.38*smooth(131,89,P3[i].y) for i in set(top.values())|{v for (j,k),v in g.items() if k<5}}
recalc(wgt,7)
# Répartir les intervalles des tempes et de l'occiput, limiter les tensions sous la mâchoire
weightshell={}
for (j,k),i in g.items():
 z=zgrid[k]
 if k>=len(zgrid)-1:continue
 p=P3[i]
 if 342<z<548 and 8<=abs(j)<=28:weightshell[i]=.56*smooth(8,15,abs(j))*smooth(350,392,z)
 if z>548:weightshell[i]=(.42+.15*smooth(8,28,abs(j)))*smooth(548,610,z)*smooth(781,709,z)
 elif abs(j)>27:weightshell[i]=.46*smooth(27,38,abs(j))
recalc(weightshell,10)
mod('oreilles');mod('nez');mod('bouche');mod('paupiere')

