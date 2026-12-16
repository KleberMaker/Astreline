jambes=group('07   Jambières  •  sergé')
def band(n,p,tan,r,w,m,h=None,be=1.1,taper=0):
 t=Vector(tan).normalized();a,b=axes(t);h=r if h==None else h
 sweep(n,[(*(Vector(p)-t*w/2),r-taper,h-taper),(*(Vector(p)+t*w/2),r+taper,h+taper)],m,48,1,bev=be)
def box(n,c,w,h,d,m,rot=None,bev=2.2):
 vs=[]
 for i in [-1,1]:
  for x,y in [(-1,-1),(1,-1),(1,1),(-1,1)]:
   v=Vector((x*w/2,y*h/2,i*d/2));vs.append(Vector(c)+(rot@v if rot!=None else v))
 return mesh(n,vs,quads(4,1,True)+[(0,1,2,3),(7,6,5,4)],m,False,bev=bev,orient=True)
def buckle(n,c,w,h,r=0,o=0):
 rot=Matrix.Rotation(rad(o),3,'Y')@Matrix.Rotation(rad(r),3,'Z')
 def q(x,y,d=0):return Vector(c)+rot@Vector((x,y,d))
 for i in (-1,1):
  box(n,q(i*w/2,0),4.4,h+4,5,gold,rot,1.3);box(n,q(0,i*h/2),w+3,4,5,gold,rot,1.3)
 rod(n+' • ardillon',[q(-w*.54,0,2),q(-w*.21,0,3.8),q(.17,0,2)],1.8,edge)
 uv(n+' • œillet',q(.14,0,.2),(3.4,3.4,1.7),welt,rot,nu=12,nv=10)
lp=[(520,536,26,57,58),(515,593,39,73,74),(509,656,55,72,78),(492,720,75,66,71),(468,794,98,61,65),(435,888,124,54,59),(420,938,136,51,54),(411,968,144,46,49),(407,989,149,48,49),(402,1004,150,45,47),(399,1035,152,42,45),(393,1065,150,46,46),(389,1104,149,44,45),(389,1139,148,38,38)]
rp=[(610,530,-26,51,56),(611,594,-31,68,76),(614,659,-40,72,84),(615,724,-49,68,77),(610,804,-67,62,70),(601,885,-85,54,62),(596,923,-92,51,54),(597,958,-97,44,51),(592,976,-101,45,48),(589,993,-106,42,46),(585,1019,-111,44,46),(579,1054,-118,46,49),(575,1092,-126,43,44),(574,1137,-132,38,39)]
def folds(a,v):
 return .62*sin(a*7+v*5)+ga((v-.67)/.16)*(3.76*sin(v*64+sin(2*a+v*21)*1.8)+2*sin(v*105+2*a))
loft('Fourche • pantalon',[(568,536,0,91,69),(564,587,4,109,88),(570,621,1,107,86),(569,645,5,91,76),(565,667,9,65,58),(562,688,15,12,16)],pants)
for i,prof in enumerate((lp,rp)):
 f=loft('Pantalon ajusté',prof,pants,folds,72,7)
 for a in [-1.6,-.21,.64,1.5,2.77]:
  line('Surpiqûre du pantalon',lambda t:outer(f(a+.2*t,t),a,.54),.63,leather,94)
 def strap(u,v):
  a=u*T;return outer(f(a,(.235 if not i else .306)+(.028 if not i else -.046)*sin(a)+.034*(v-.5)),a,3.3)
 grid('Sangle de cuisse',strap,68,7,brown if not i else leather,True,th=3,bev=.71)
 for t in [.04,.96]:
  line('Lisière de sangle',lambda u:outer(strap(u,t),u*T,1),1.25,welt,66,True)
 if not i:
  p=strap(.102,.5);buckle('Boucle de cuisse',p+Vector((2,0,4)),24,32,17,28)
boots=group('08   Bottes  •  cuir et grèves')
for i in [0,1]:
 X,Y,an=(354,137,.01) if i==0 else (569,-152,1.046)
 def shoe(x,l,h):
  d=Y+l*cos(an)-x*sin(an);return Vector((X+x*cos(an)+l*sin(an),1460+sl*d-cs*h,d))
 # Forme du pied et semelle cambrée
 def shape(a):
  t=cos(a);l=39+80*t;w=34+5.9*t+2.2*sin(4*t)
  return w*math.copysign(abs(sin(a))**.72,sin(a)),l
 def arch(l):return 43*(1-smooth(5,69,l))+1.9*smooth(102,120,l)
 def sole(u,v):
  x,l=shape(T*u);return shoe(x*1.065,l*1.03,arch(l)+v*14)
 grid('Semelle • cuir empilé',sole,80,5,boot,True,th=2,bev=.95)
 grid('Semelle • patin',lambda u,v:shoe(shape(T*u)[0]*v*1.07,42+v*(shape(T*u)[1]*1.03-42),arch(42+v*(shape(T*u)[1]-42))),80,9,welt,True,th=2)
 for v,m in [(.05,welt),(.87,brass)]:line('Débordant de semelle',lambda u:sole(u,v),1.84,m,80,True)
 def heel(u,v):
  a=u*T;x=math.copysign(abs(sin(a))**.56,sin(a));l=math.copysign(abs(cos(a))**.53,cos(a))
  return shoe(x*(22+v*4.9),-15+l*(19+v*4),v*51)
 grid('Talon bottier',heel,56,8,boot,True,th=3,bev=1)
 for v in [.034,.25,.29,.94]:line('Tranches de talon',lambda u:heel(u,v),.95,welt,54,True)
 grid('Base du talon',lambda u,v:shoe(22*sin(T*u)*v,-15+19*cos(T*u)*v,1),42,4,welt,True,th=1)
 prof=[(0,1.034,1.01,0,13),(0.14,1.014,.995,1,26),(.27,.98,.95,0,35),(.37,.95,.79,1,41),(.49,.906,.65,1,53),(.66,.93,.53,1,76),(.8,.96,.46,1,101),(1,1,.43,3,121)]
 def shfn(u,v):
  a=u*T;x,l=shape(a);sx,sy,ofs,h=table(prof,v);L=(l-39)*sy+39*(1-v)**1.27+ofs
  return shoe(x*sx,L,h+(1-v)**2*arch(l)+8*v*(1-v)*sin(a)**2)
 grid('Empeigne montée',shfn,72,48,boot,True,th=1.4)
 for v in [.29,.50,.66]:
  line('Découpe de l’empeigne',lambda u:shfn(u,v-.03*abs(sin(T*u))),1.16,welt,76,True)
 grid('Bout de pied • laiton',lambda u,v:shfn(.40*(u-.5),.017+.334*v-.053*abs(2*u-1)),36,8,brass,th=2.9,bev=.72)
 line('Arête du bout',lambda u:shfn(.4*(u-.5),.348-.054*abs(2*u-1)),1.75,edge,43)
 line('Couture axiale',lambda v:shfn(0,v),.9,brass,48)
 # Quartiers de botte et plis de cheville
 if not i:
  pp=[(391,1079,148,49,51),(389,1112,148,52,54),(382,1166,146,47,51),(372,1221,144,34,41),(365,1255,142,29,34),(361,1281,141,28,32),(359,1305,138,33,38),(357,1325,136,30,34),(355,1344,136,34,37),(354,1361,137,32,34),(354,1390,137,29,33)]
 else:
  pp=[(576,1057,-120,48,51),(574,1106,-129,51,54),(569,1151,-141,44,49),(569,1192,-148,34,42),(572,1224,-151,30,35),(574,1248,-151,29,34),(575,1268,-152,29,35),(573,1294,-152,31,34),(571,1309,-152,33,36),(570,1331,-152,31,35),(569,1350,-152,29,33)]
 def bootfold(a,t):return ga((t-.725)/.166)*(3.48*sin(t*45+2.8*sin(a*2+10*t))+2*sin(t*74+3*a))+.61*sin(8*a+t*7)
 bootfn=loft('Tige de botte à soufflet',pp,boot,bootfold,72,8,th=2.25)
 for a in [-1.1+an,an,1.23+an,pi+an]:
  for da in [-.045,.045]:
   line('Nervure',lambda t:outer(bootfn(a+da,t),a,1),.87,welt if da<0 else brass,85)
 def diag(u,v):
  a=T*u;return outer(bootfn(a,.37+.046*sin(a)+.059*(v-.5)),a,3.36)
 grid('Bride de mollet',diag,62,6,brown,True,th=3.1)
 for v in [.05,.91]:line('Tranche de bride',lambda u:outer(diag(u,v),T*u,1.4),1.07,welt,62,True)
 buckle('Boucle de mollet',diag((an+.26)/T,.5)+Vector((1,0,3)),9,21,24,an*47)
 def cuff(u,v):
  a=u*T;d=atan2(sin(a-an-.14),cos(a-an-.14));w=ga(d/.48)
  p=outer(bootfn(a,.018+.16*v),a,6+v*1.8)
  p.y+=-27*w+13*sin(d+.4)-5*cos(3*d)+22*ga((d-1.6)/.7)*v
  return p
 grid('Revers de botte',cuff,90,10,leather,True,th=5,bev=.88)
 for v in [0,.28,.98]:
  grid('Ruban du revers',lambda u,t:outer(cuff(u,v+.075*t),T*u,3),88,2,brass if v else gold,True,th=.95)
 def shield(u,v):
  a=an*.63+.065+(2*u-1)*(.57-.35*v**2)
  p=outer(bootfn(a,.206*v),a,18+6*sin(u*pi));p.y+=-22+42*v+abs(2*u-1)*(23-59*v);return p
 grid('Grève lancéolée',shield,28,16,brass,th=2.65,bev=1.1)
 def faceguard(u,v):
  a=an*.63+.065+(2*u-1)*(.57-.35*v**2)
  return outer(shield(u,v),a,2.1)
 grid('Grève • émail',lambda u,v:faceguard(.10+.80*u,.08+.83*v),22,14,boot,th=.83)
 for s in [-1,1]:
  tracer('Grève • feuille',faceguard,[(.5,.84),(.5+.25*s,.65),(.5+.29*s,.39),(.5+.17*s,.25),(.5+.063*s,.31),(.5+.14*s,.39)],1.42,gold,0,31)
  tracer('Grève • lance',faceguard,[(.5,.96),(.5+.19*s,.74),(.5+.36*s,.65),(.5+.46*s,.56)],1.96,gold,0,22)
  tracer('Grève • liseré',faceguard,[(.5,.96),(.5+.36*s,.77),(.5+.43*s,.41),(.5+.43*s,.07),(.5,0)],1.35,gold,0,40)
 line('Grève • milieu',lambda v:faceguard(.5,v),1.27,gold)
 p=faceguard(.5,.304);uv('Grève • rivet',p,(3.4,3.8,3.4),brass,nu=14,nv=10)
 for j in [0,1]:
  line('Grève • fil',lambda v:shield(j,v),2.13,gold)
  line('Grève • gravure',lambda v:shield(.5+(j-.5)*.8,v)+Vector((0,0,1)),.92,patina)
  line('Grève • pointe',lambda t:shield(t,j),1.71,gold)
 line('Grève • pli',lambda t:shield(.5,t),1.27,gold)
 p=faceguard(.50,.63);jewel('Sceau des bottes',outer(p,an,2),10.4,17,6.7,6,True,False,an*38)
 def archplate(u,v):
  a=an*.79+(u*2-1)*1.27;return outer(bootfn(a,.786+v*.148),a,6.6+3*sin(pi*u))+Vector((0,21*abs(sin((u-.5)*T))*(1-v)+15*v*ga((u-.5)/.14),0))
 grid('Plaque de cou-de-pied',archplate,36,9,brass,th=2.5,bev=1)
 for j in [0,.27,.87,1]:line('Filet de cheville',lambda u:archplate(u,j),1.5,gold if j in [0,1] else patina)
 p=archplate(.50,.49);jewel('Larme sertie',outer(p,an,2),10.1,14,6,-5,True,False,an*52)

tails=group('09   Basques  •  pans et doublure')
# La doublure commune descend sur toute la circonférence du dos
def mantle(u,v,add=0):
 a=mix(-.69,-T+1.44,u);y=550+v*(537+45*cos(4*pi*u+.24)+47*u+29*sin(9*pi*u))
 R=111+v*123+v**.61*15+11*ga((v-.155)/.14);h=96+v*145+5*ga((v-.18)/.12)
 r=(4+23*v)*sin(11*a+2.7*v)+15*v*sin(5*a+3.1)
 return Vector((568-66*v+(R+r+add)*sin(a),y,-21-63*v+(h+r+add)*cos(a)))
def lining(u,v):
 p=mantle(u,v)
 p.x+=(-1 if u<.4 else 1)*46*v*ga(min(u,1-u)/.15)
 if u<.195:p.z+=53*v*ga(u/.14)
 return p
coatback=grid('Grande doublure',lining,144,74,ivory,th=2.25)
def cloak(u,v):
 p=lining(.016+u*.955,v*.934)
 a=mix(-.69,-T+1.44,.016+u*.955)
 return outer(p,a,5+1.71*sin(5*T*u))
grid('Grand manteau • dos',cloak,164,72,vio,th=2.6)
for i in [0,.015,.045]:
 grid('Broderie de dos',lambda u,t:outer(cloak(u,.986-i+.011*t),mix(-.69,-T+1.44,.016+u*.955),1.9),164,2,thread,th=.7)
for j in range(10):
 def backs(u,v):return outer(cloak(u,v),mix(-.69,-T+1.44,.016+u*.955),2.18)
 x=.05+.099*j
 tracer('Dos • ogive',backs,[(x-.051,.94),(x-.032,.84),(x,.634),(x+.032,.84),(x+.051,.94)],2.4,thread,0,40)
 tracer('Dos • losange',backs,[(x,.935),(x-.017,.89),(x,.831),(x+.017,.89),(x,.935)],1.56,thread,0,24)
# Deux retombées distinctes de part et d’autre de l’ouverture
panL=[[(569,531,106),(557,624,134),(523,739,173),(476,864,198),(462,1018,235),(456,1164,207)],[(542,527,105),(511,618,136),(457,737,182),(396,852,204),(368,912,212),(324,970,194)],[(514,524,96),(463,620,128),(417,718,173),(365,821,180),(345,885,174),(353,902,172)],[(487,522,78),(443,611,103),(392,711,148),(334,802,143),(302,847,149),(290,864,155)],[(473,524,52),(425,618,78),(370,704,95),(333,765,79),(347,779,61),(352,811,63)],[(464,527,25),(432,612,47),(367,725,52),(318,850,31),(239,1002,12),(196,1058,12)],[(464,531,-10),(430,610,-2),(365,736,13),(330,863,-13),(274,1013,-49),(313,1112,-46)],[(475,531,-39),(435,620,-44),(382,744,-66),(349,879,-101),(309,1013,-79),(316,1198,-12)]]
panR=[[(654,533,58),(666,625,87),(677,747,69),(660,858,53),(666,1049,9),(669,1262,-24)],[(670,541,40),(685,630,65),(696,732,53),(721,859,44),(736,978,27),(719,1190,-7)],[(680,541,18),(691,623,27),(708,733,15),(737,838,9),(746,972,-20),(774,1091,-46)],[(674,536,-4),(691,638,2),(710,742,1),(743,839,-2),(758,865,-2),(751,880,-15)],[(675,536,-20),(693,651,-23),(715,764,-48),(739,861,-63),(746,980,-71),(751,1063,-88)],[(670,532,-51),(693,634,-54),(708,738,-78),(742,860,-97),(756,1030,-113),(742,1124,-95)]]
for idx,columns in enumerate([panL,panR]):
 def tail(u,v,dd=0):
  p=field(columns,u,v);a=1.48*u*(1 if idx else -1)
  return outer(p,a,dd+2.7*sin(u*26+v*3)*v)
 grid('Pan • soie de revers',tail,86,54,ivory,th=2.6,bev=.75)
 def outercoat(u,v,h=0):
  t=mix(.071 if not idx else .13,.975,u);return tail(t,v*(.985-.044*ga(u/.123)),4.36+h)
 grid('Pan • velours',outercoat,90,54,vio,th=2,bev=.8)
 for k,b,m in [(.0,.015,thread),(.026,.036,thread)]:
  grid('Galon au bas',lambda u,v:outercoat(u,1-mix(k,b,v),1.7),102,3,m,th=.8)
 grid('Galon au bord',lambda u,v:outercoat(.011*u,v,1.8),3,64,thread,th=.84)
 grid('Ourlet clair',lambda u,v:tail(u,1-v*.019,1.85),92,3,cream,th=.72)
 line('Ourlet à cheval',lambda v:tail(.001,v,1),2,cream,56)
 for u,v in [[.017,.935],[.039,.943]]:
  tracer('Motif de doublure',lambda a,b:tail(a,b,1.8),[(.002,v-.14),(.031,v-.094),(.04,v-.023),(.014,v+.017),(.036,v+.046)],2.8,thread,0)
 def goldp(u,v):return outercoat(u,v,2.1)
 for pts in [[(.0,.916),(.042,.806),(.058,.743),(.015,.636),(.0,.623)],[(.0,.785),(.067,.864),(.127,.934)],[(.01,.954),(.07,.848),(.105,.788),(.14,.735),(.193,.67)],[(.007,.60),(.067,.487),(.11,.42),(.136,.31)],[(.285,.94),(.32,.844),(.36,.72),(.39,.807),(.415,.95)]]:
  tracer('Feuillage de basque',goldp,pts,lambda t:1.04+2.2*sin(t*pi),thread,0,50)
 # Galon de couture long
 for j in [.2,.52,.73]:
  line('Couture de basque',lambda v:outercoat(j,v,1.15),.75,mid,50)
# Pans flottants courts, repliés sur les pointes longues
for s,columns in enumerate([[
 [(551,572,129),(519,666,167),(457,733,202),(402,822,212),(362,904,194)],[(488,568,117),(456,657,153),(397,737,184),(328,823,184),(289,865,163)],[(475,561,102),(443,649,133),(391,735,154),(345,829,140),(322,893,137)]],[
 [(663,557,78),(681,667,83),(693,735,69),(710,824,54),(722,887,44)],[(670,553,58),(694,652,64),(724,762,54),(747,827,31),(758,868,21)],[(678,553,34),(699,665,49),(712,768,9),(738,839,4),(732,900,-8)]]]):
 def flapc(u,v):
  p=field(columns,u,v);p.z+=13+17*v+5*sin(6*u+v*1.1);return p
 grid('Basque • pli retourné',flapc,34,41,viol,th=3)
 trim('Lame d’or',flapc,.969,.999,thread,2.1)
 trim('Ornement de basque',flapc,.936,.948,thread,2.1)
 line('Lisière en biais',lambda v:flapc(.008,v),2.6,thread)

