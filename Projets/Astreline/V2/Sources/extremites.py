# Paume, pouce opposable et quatre doigts à trois segments. T-pose, paumes vers le sol.
digits={}
noms=['Index','Majeur','Annulaire','Auriculaire','Pouce']
def digitbone(j,k,s):return noms[j]+'.%02d'%(k+1)+side(s)
def footwt(y,d,s):return mixw(legwt(s,y),unit('Orteils'+side(s)),smooth(39,70,d))
def squircle(a,pow):return math.copysign(abs(a)**pow,a)
for s in [-1,1]:
 suf=side(s)
 def paume(u,v):
  a=T*u;x=mx(239,296,v)
  cy,d,h,w=table([(239,202,3,7.71,10.6),(247,202.55,4,8.25,11.48),(253,203,4.2,8.9,13.3),(265,204.75,4.45,9.17,16.3),(277,205.6,4.86,8.79,18.3),(287,205.17,4.36,6.6,18.5),(292,205.53,4.5,5.21,17.92),(295,205.6,4.5,3.8,16.95),(296,205.93,4.5,.87,13.3)],x)
  sf=squircle(sin(a),mx(.98,.77,smooth(247,260,x)));cf=squircle(cos(a),mx(.98,.74,smooth(247,260,x)))
  z=d+w*sf;y=cy-h*cf+1.6*sf**2*smooth(247,260,x)
  y+=ga((x-266)/15)*(2.74*ga((sf-.46)/.37)-2.08*ga(sf/.34))*max(-cf,0)
  y-=max(cf,0)**2*ga((x-284)/15)*(.73+.53*cos((z-.4)*.69))
  return V(((x-6*max(-sf,0)**1.7*smooth(273,293,x))*s,y,z))
 palm=grid('Paume'+suf,hands,paume,36,29,skin,True,sub=2,flip=s<0)
 def handwt(p):return armwt(s,abs(p.x),p.y,p.z)
 weightmap(palm,[handwt(inv(v.co)) for v in palm.data.vertices])
 # Repères de chaque articulation
 guides=[
 [(286,205,17.5),(305.2,206.3,18.7),(318,207.9,19.65),(329,210.2,20.45)],
 [(288,205,8.48),(309.6,206.4,8.7),(323.7,208.3,8.94),(335,210.2,9.06)],
 [(286,205,-.7),(305.4,206.7,-1.47),(318.6,208.45,-1.8),(329.2,210.14,-2.62)],
 [(281.5,206.4,-9.6),(297.8,207.35,-11.87),(308.5,209,-13.18),(317.2,210.28,-14.5)],
 [(258,207.1,10.65),(273.5,209.6,19.65),(288,210.3,25.9),(301,210.2,30.2)]]
 for j,ps in enumerate(guides):
  thumb=j==4;name=noms[j];pts=[V((s*x,y,d)) for x,y,d in ps]
  digits[s,j]=pts
  def dwt(t):
   return mixw(mixw(tween('Main'+suf,digitbone(j,0,s),smooth(-.2,.39,t)),unit(digitbone(j,1,s)),smooth(.73,1.26,t)),unit(digitbone(j,2,s)),smooth(1.69,2.29,t))
  base=[4.35,4.44,4.18,3.73,5.21][j]
  knots=[(-.25,1.06,1.16),(0,1.11,1.19),(.17,1.06,1.056),(.44,.983,.976),(.72,.93,.91),(.87,.982,.997),(.99,.994,1.03),(1.13,.955,.954),(1.38,.879,.879),(1.67,.81,.82),(1.89,.864,.87),(2,.884,.92),(2.14,.819,.819),(2.34,.775,.784),(2.57,.79,.811),(2.71,.737,.76),(2.85,.615,.615),(2.95,.392,.38),(3,.044,.051)]
  tp=[p[0] for p in knots];m=len(tp)
  def center(t):return V(spl(pts,t/3)) if t>=0 else pts[0]+t*(pts[1]-pts[0])
  ps1=[center(t) for t in tp];widths=[(a*base*(1+(.67*smooth(1.28,0,t)*smooth(-.32,.19,t) if thumb else 0)),b*base*(1+(.29*smooth(1.16,0,t) if thumb else 0))) for t,a,b in knots]
  fz=V((0,-1,.58 if thumb else 0)).normalized()
  tube(name+suf,hands,ps1,widths,skin,[dwt(t) for t in tp for k in range(16)],16,2,fz)
  along=(pts[-1]-pts[-2]).normalized();across,up=axes(along,fz)
  def plate(u,v):
   a=2*u-1;t=mx(2.225+.128*a*a,2.916-.055*a**4,v)
   cen=center(t);wr,hr=table(knots,t)
   return cen+across*(a*base*.588*(.93+.09*v))+up*base*(hr*(1-.315*a*a)+.059+.036*sin(v*pi))
  grid('Ongle   ·   '+name+suf,hands,plate,10,9,nail,bones=digitbone(j,2,s),sub=1,th=.178)
 # Cheville, voûte, talon et avant-pied dans une seule nappe de sections
 sections=[
 # centre vertical, profondeur, demi-largeur, hauteur, angle du plan de coupe
 (767,-5,10.6,14.2,0),(773,-5,10.79,14.28,0),(779,-5.24,11.5,14.65,0),(785,-5.49,13.29,16.58,0),(791,-5.4,14.57,17.7,0),
 (796.5,-5.69,14.9,18.8,8),(803,-5.7,14.55,21.2,18),(809,-4.7,14.6,25.9,33),(815,-2.5,14.39,29,50),(819,3,14.11,26.8,65),(820,8.4,14.03,20.83,75),
 (820.25,16.5,14,16.3,85),(821.9,24,14.3,13.98,90),(823,33,16.9,12.39,90),(824.8,41,18.24,11.56,90),(826.3,50.43,20.4,10.03,90),(827.5,56.9,20.57,8.45,90),(828.2,61.75,19.6,7.88,90),(828.8,65.6,17.65,5.6,90),(830,67,13.44,.87,90)]
 def footp(i,j):
  y,d,w,h,b=sections[i];a=j*T/40;b=rad(b);u=squircle(sin(a),.98-.08*smooth(777,794,y));v=squircle(cos(a),.98-.14*smooth(777,794,y))
  x=47.45+u*w+1.6*smooth(5,35,d)-1.96*smooth(41,63,d)
  dz=d+h*v*cos(b);yy=y-h*v*sin(b)
  if i>=4:
   top=[(790.9,12.3),(793.2,12.9),(795.2,13.86),(797.4,15.42),(799.7,17.92),(802.2,20.86),(804,23.5),(806.7,27.5),(810.3,32.71),(812.2,37.7),(814.8,43.6),(817.1,51.25),(819.56,57.4),(821.5,61.75),(823.5,64.9),(828.4,67)][i-4]
   yy+=(top[0]-(y-h*sin(b)))*max(v,0)**1.39;dz+=(top[1]-(d+h*cos(b)))*max(v,0)**1.39
  x+=math.copysign(1.95*ga((dz+3)/6.7)*ga((yy-792)/6)*abs(u)**3,u)
  yy+=1.3*u*ga((d-40)/18)-max(-u,0)**1.5*ga((d-17)/17)*4
  yy+=2.87*u*u*ga((d-28)/21)*max(v,0)
  yy-=ga((dz+3)/5)*ga((yy-792)/6)*1.5
  dz-=max(u,0)**2*4.6*smooth(35,63,d)
  if yy>831:yy=831+5*math.tanh((yy-831)/5)
  return V((x*s,yy,dz))
 footv=[footp(i,j) for i in range(len(sections)) for j in range(40)]
 mesh('Pied'+suf,feet,footv,faces(40,len(sections)-1,True)+[tuple(range(40)),tuple(range(len(footv)-40,len(footv)))],skin,2,[footwt(y,d,s) for x,y,d in footv],orient=True)
 # Malléoles
 for i in [-1,1]:
  pass
 for j,(x,dx,td,r,h) in enumerate([(34.18,-.83,81.4,6.78,6.1),(44.89,.22,80,4.35,4.33),(52.8,.64,77.53,3.9,3.93),(59.88,1.76,74.18,3.46,3.58),(65.7,1.39,69.5,3.11,3.18)]):
  knots=[(0,1.01,1.02),(.17,1.13,1.16),(.3,.99,1.01),(.49,.87,.91),(.62,.95,1.02),(.78,.97,.99),(.91,.814,.87),(.98,.49,.5),(1,.06,.07)]
  def toe(t):
   return V(((x+dx*t)*s,835.82-h-.55-1.11*ga((t-.58)/.24),mx(54.5-2*j,td,t)))
  qs=[toe(t) for t,_,_ in knots]
  tube('Orteil '+str(j+1)+suf,feet,qs,[(r*w,h*k) for t,w,k in knots],skin,lambda t,q:footwt(q.y,q.z,s),16,2,front=(0,-1,0))
  def nailp(u,v):
   a=2*u-1;t=mx(.608+.079*a*a,.921-.064*a**4,v);q=toe(t);q.x+=s*a*r*.635;q.y-=h*(table(knots,t)[1]+.017-.254*a*a);return q
  grid('Ongle de pied '+str(j+1)+suf,feet,nailp,10,8,nail,bones='Orteils'+suf,th=.15,sub=1)

