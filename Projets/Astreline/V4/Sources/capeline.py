# Capelet ouvert, soleil et pointes de laiton sur le dessus des épaules.
def capew(p):
 x,y,d=p;X=abs(x);u=side(sign(x))
 clav=mixw(unit('Thorax'),unit('Clavicule'+u),smooth(22,76,X))
 alpha=smooth(39,131,X)*(.58+.27*smooth(250,174,y)+.19*smooth(67,36,abs(d)))
 return mixw(clav,unit('Bras'+u),min(alpha,1))
cols=[
 [(30,156,31),(35,174,52),(39,203,65),(36,224,83),(33,243,92)],
 [(32,155,28),(42,168,49),(53,192,60),(56,209,71),(57,231,84)],
 [(33,154,23),(52,161,39),(66,182,52),(77,210,63),(82,225,70)],
 [(34,154,20),(55,159,36),(79,172,46),(97,193,51),(106,209,54)],
 [(34,154,12),(62,152,26),(85,163,36),(107,177,42),(122,193,43)],
 [(34,154,5),(61,150,15),(87,153,23),(113,164,29),(133,180,28)],
 [(34,154,0),(63,147,0),(91,149,0),(118,156,0),(137,165,0)],
 [(34,154,-9),(63,149,-16),(91,154,-25),(117,167,-29),(133,181,-32)],
 [(33,154,-15),(59,152,-28),(85,165,-38),(109,183,-43),(121,198,-48)],
 [(32,154,-21),(52,158,-36),(75,177,-47),(94,200,-52),(104,215,-57)],
 [(30,154,-27),(45,164,-39),(61,187,-49),(74,213,-57),(75,229,-63)],
 [(22,154,-30),(32,169,-43),(43,193,-53),(49,219,-61),(49,241,-67)],
 [(11,154,-32),(17,172,-44),(23,194,-53),(24,223,-66),(24,248,-71)],
 [(0,154,-32),(0,173,-44),(0,199,-56),(0,224,-64),(0,254,-72)]]
def mantle(s,u,v,k=1,r=0):
 t=u*13
 dlt=[0,.13,.163,.143,.123,.062,.015,.062,.119,.149,.153,.143,.104,.032]
 shorten=spl([(f,0) for f in dlt],u)[0]+.055*abs(sin(t*pi*.6))
 v*=(1-k*shorten)
 p=V(spl([spl(c,v) for c in cols],u))
 a=pi*.5*min(2,max(0,t/6))
 p.x+=.66*sin(a)*k
 w=(2.25*k+r)+v**2*(1.45*sin(t*4.4)+.94*cos(6.7*t))
 p+=V((.15*sin(a),-.25-.74*sin(a)**2,cos(a))).normalized()*w
 p.x*=s
 return p
for s in [-1,1]:
 for k,m in enumerate([ivory,vio]):
  def f(u,v,r=0):return mantle(s,u,v,k,r)
  patch('Capeline  /  '+('drap d’azur' if k else 'pli de soie'),cape,f,130,39,m,capew,1.58,1,.41,flip=s==1)
  for v,w,m1 in ([(.993,1.29,thread),(.943,.44,brass)] if k else [(.99,1.03,satin),(.95,.56,jacq)]):
   cord('Galon',cape,lambda t:f(t,v,1.02),w,m1,capew,212,7)
  cord('Bord à la française',cape,lambda t:f(.001,t,1.02),1.01,thread if k else satin,capew,65)
  if k:
   patch('Liseré tissé',cape,lambda u,v:f(u,.977+.02*v,1.11),158,3,thread,capew,.43,1)
   for i in [3.98,8.1]:
    tracer4('Feston',cape,f,[(i/13,.192),(i/13,.57),((i-.63)/13,.772),(i/13,.969)],.84,thread,capew,1.23)
 # Cadran sur le devant
 def faceorn(u,v,r=0):return mantle(s,u,v,1,r)
 def motif(a,h=1,z=1.44):
  return faceorn((3.1+.707*cos(a)*h+.22*sin(a)*h)/13,.684+.164*sin(a)*h,z)
 cord('Soleil levant',cape,lambda t:motif(T*t),1.18,thread,capew,54)
 for j in range(8):
  a=j*pi/4+.15
  cord('Pointe de soleil',cape,lambda t:motif(a,1+t*(.81 if j%2==0 else .44)),lambda t:.24+1.23*sin(pi*t)**.84,thread,capew,10,5)
  if j%2==0:ball('Étoile',cape,motif(a,1.69),(1.54,1.42,1.54),goldp,capew)
 # Soleil de dos et broderie en ogive
 def rear(a,h=1):return faceorn(1-.053*cos(a)*h,.529+.156*sin(a)*h,1.47)
 cord('Soleil  /  dos',cape,lambda t:rear(pi*(t-.5)),1.54,thread,capew,46)
 for j in [-2,-1,0,1,2]:
  a=j*pi/4
  cord('Heures',cape,lambda t:rear(a,1+(1.25 if j==2 else .715 if not j%2 else .492)*t),lambda t:.45+1.21*sin(pi*t),thread,capew,13)
 tracer4('Broderie  /  dos',cape,faceorn,[(.99,.693),(.968,.813),(.991,.875),(1,.954)],1.55,thread,capew,1.45)
 # Épaulière nervurée en cuir et bronze
 def pl(u,v,r=0):
  a=pi*(.02+.961*v);X=2*u-1
  w=17+4*cos(2*pi*v)
  x=59+X*w+2*v
  y=153-3*sin(a)+24*cos(a)**2+12*ga(X/.251)*abs(cos(a))**6-6*X+3*X**2-2*abs(X)**4-5.3*ga((u-.98)/.213)-6*ga(u/.26)
  z=(59+1.5*X+2.6*sin(pi*u)+4*ga(u/.25))*cos(a)
  return V((s*x,y-r*sin(a)-3.4,z+r*cos(a)))
 def rembourrage(u,v,r=0):
  a=pi*(.02+.961*v)
  return pl(.023+.946*u,.028+.944*v,-3.36+r)+V((0,3.33*sin(a),0))
 patch('Gambison de cuir',cape,rembourrage,23,29,leather,capew,5.25,1,.71,flip=s<0)
 patch('Épaulette  /  laiton',cape,pl,27,42,brass,capew,3.8,1,.72,flip=s<0)
 def enamel(u,v,r=0):return pl(.091+.79*u,.047+.91*v,2.38+r)
 patch('Épaulette  /  cuir',cape,enamel,22,32,boot,capew,.98,1,.33,flip=s<0)
 for j in [0,1]:
  cord('Carène',cape,lambda t:pl(j,t,1.85),1.23,gold,capew,54)
  cord('Filets gravés',cape,lambda t:enamel(.077+.846*j,t,1),.59,thread,capew,53)
  for v in [j,abs(j-.069)]:
   cord('Arête de bronze',cape,lambda t:pl(t,v,2.21),1.28 if v==j else .52,edge if v==j else gold,capew,49)
  for u in [.204,.789]:
   ball('Rivet',cape,pl(u,abs(j-.132),3.7),(1.25,1.21,1.31),goldp,capew)
  p=pl(.5,.099 if j==0 else .902,3.4)
  gem('Péridot',cape,p,4.87,6.21,3.4,capew,-7*s,180*j)

