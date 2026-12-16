# Patron des pièces de soie sur les sections du buste.
def shape(a,y,r=0):
 p=trunk(y,a);x=abs(p.x);q=cos(a)
 if q>0:
  extra=(4.8*ga((y-234)/29)*ga(x/17)+1.4*ga((y-290)/40)*ga(x/9))*q
  p.z+=extra
 return outward(p,a,r)
def blouse(a,v,r=0):
 t=abs(atan2(sin(a),cos(a)))
 y0=171+39*exp(-2.2*t)+4.2*ga((t-.58)/.4)
 y=mx(y0,357,v)
 extra=.93*ga((y-260)/47)*sin(.46*y+3*a)+.45*sin(15*a+y*.041)+.69*sin(20*a+y*.097)
 return shape(a,y,r+2.42+extra)
patch('Chemisier croisé',tunic,lambda u,v:blouse(T*u,v),112,54,ivory,torsoW,1.05,1,wrap=True)
cord('Rouleau de soie',tunic,lambda t:blouse(t*T,.003,1),.85,cream,torsoW,140)
for s in [-1,1]:
 def wrap(u,v):
  a=s*(u*1.14-.012);return blouse(a,.169*v*(1-u*.59),1.61+1.04*sin(pi*v)+.71*ga((v-.38)/.09))
 patch('Plastron drapé'+side(s),tunic,wrap,45,13,cream,torsoW,.83,1,flip=s==1)
 for v in [.021,.195,.95]:cord('Plis du col',tunic,lambda u:wrap(u,v),.53,ivory,torsoW,54)
 for j in [0,1,2]:
  cord('Smocks',tunic,lambda t:blouse(s*(.012+t*.69),.153+t*.056+.047*j,1.22),lambda t:.07+1.03*sin(t*pi)**.63,satin,torsoW)
 def basque(u,v,dd=0):
  a=s*(.555*u+.16*smooth(.691,1,v)*(1-u))
  y=mx(235-8.3*u,388-19.8*abs(u-.2)**1.11,v)
  p=shape(a,y,5.04+.75*sin(u*T)+.61*sin(y*.26-2*u)*ga((y-270)/31)+dd)
  p.z+=max(0,5.3*ga((y-382)/25))
  return p
 patch('Gilet à pointe'+side(s),tunic,basque,20,52,ivory,softm,1.14,1,.28,flip=s==1)
 for u in [.016,.973]:cord('Nervure du gilet',tunic,lambda t:basque(u,t,.79),.46,satin,softm,58)
 for v in [.985,.99]:cord('Galon du gilet',tunic,lambda t:basque(t,v,.85),.66,cream,softm,26)
 for j in range(3):
  for k in range(3):
   u=.21+j*.28;v=.81+k*.061
   cord('Damas   ·   pétale',tunic,lambda t:basque(u+.124*sin(T*t)**3,v-.033*cos(T*t),.82),.238,jacq,softm,18,5)
for y in [244,264,284]:
 a=.049;p=shape(a,y,8)
 ball('Bouton   ·   vieil or',tunic,p,(3.83,3.83,2.1),brass,softm)
 oval('Bouton cerclé',tunic,p+V((0,0,1.52)),(2.62,0,0),(0,2.62,0),.48,goldp,softm,23)
 ball('Cabochon',tunic,p+V((0,0,2.1)),(1.63,1.63,.69),leather,softm)
 cord('Bride de soie',tunic,lambda t:shape(mx(-.21,a,t),y+.63*sin(pi*t),7.09),.65,brown,softm,18)
def jacket(u,v,r=0):
 # Des deux pointes du col au pli de la taille.
 y=mx(130.6,351.5,v)
 cut=table([(130,.82),(153,.76),(170,.69),(199,.62),(220,.61),(253,.555),(277,.449),(300,.416),(328,.49),(351,.57)],y)[0]
 a=mx(cut,T-cut,u)
 f=smooth(183,139,y)
 y-=f*(5.2*max(cos(a),0)+3.36*sin(a)**2)
 p=shape(a,y,6.6+r+1.51*sin(13*a+.032*y)*ga((y-274)/52))
 b=V(((31.6+10.2*f+r)*sin(a),y,(34.9+5.33*f+r)*cos(a)+3))
 p=p.lerp(b,smooth(176,143,y))
 p.x+=sign(sin(a))*1.28*f*ga((abs(atan2(sin(a),cos(a)))-.84)/.18)
 return p
patch('Redingote   ·   col officier',tunic,jacket,104,75,vio,softm,1.64,1,.32)
for s in [0,1]:
 for off,w,m in [(0,.010,cream),(.010,.004,thread),(.017,.0028,mid)]:
  patch('Orfroi de col',tunic,lambda u,v:jacket(abs(s-(off+w*u)),v,1.28),3,73,m,softm,.46,1)
 cord('Liseré du revers',tunic,lambda t:jacket(s,t,1.03),.78,goldp,softm,71)
 for j in range(3):
  cord('Fuseau de brocart',tunic,lambda t:jacket(abs(s-.045-.015*sin(T*t)**3),.528+j*.092+.047*cos(t*T),1.34),.47,thread,softm,29)
cord('Tranche du col',tunic,lambda t:jacket(t,.001,.2),1.35,cream,softm,105)
patch('Lame du col',tunic,lambda u,v:jacket(u,.014*v,1.19),106,2,thread,softm,.48)
# Bijoux en appui sur la naissance du cou
def collier(a,j,r=0):
 y=141.9+9*j+(3.86+24.1*j)*max(0,cos(a))**4.3
 return outward(trunk(y,a),a,1.67+r)
for j in range(2):
 cord('Tour de cou' if not j else 'Chaîne',jewels,lambda t:collier(t*T,j),2.37 if not j else 1.07,leather,softm,105)
 for i in range(-9,10):
  a=i*.111
  if j:ball('Perle de chaîne',jewels,collier(a,j,1.01),(.99,1.02,1.01),brass if i%3==0 else glove,softm)
 p=collier(0,j,2)
 ball('Attache',jewels,p+V((0,2,1.6)),(1.79,1.86,1.42),gold,softm)
 p+=V((0,6.15+j*2.15,3.43+3.99*j))
 gem('Pendentif',jewels,p,3.22+j*1.85,5.03+1.45*j,2.7+j,softm)
for s in (-1,1):
 p=H(s*173,424,-31)
 oval('Dormeur'+side(s),jewels,p+V((0,3.22,1.4)),(s*2.61,0,1.68),(0,3.97,0),.66,gold,'Tête',32)
 ball('Clou de perle',jewels,p+V((s*1.6,.6,2.7)),(2.15,2.26,2),goldp,'Tête')
 gem('Pendeloque'+side(s),jewels,p+V((s*1.7,13.43,2.6)),4.36,8.35,3.22,'Tête',s*3,s*13)

# Bagues sur les trois brins
for j,(p,rx,ry,h,rota) in enumerate([((-34.2,158,39),16.7,14.4,4.2,35),((-31,192,56.5),14,12.2,4.6,38),((-30,222,86),8.83,7.34,6.32,22)]):
 rr=Matrix.Rotation(rad(rota),3,'X')@Matrix.Rotation(rad([-9,19,3][j]),3,'Z')
 def tp(u,v,r=0):
  return V(p)+rr@V((sin(T*u)*(rx+r),(v-.5)*h,cos(T*u)*(ry+r)))
 bone=['Tresse.03','Tresse.05','Tresse.06'][j]
 patch('Bague de tresse',jewels,tp,36,4,brass if j!=2 else seag,bone,1.21,1,.28,True)
 for v in (0,1):cord('Fil perlé',jewels,lambda t:tp(t,v,.39),.72,goldp,bone,46)
 if j==2:gem('Éclat de tresse',jewels,tp(0,.47,.74),1.85,2.52,1.52,bone)

