habit=group("04   Pourpoint  •  brocart et soie")
def outer(p,k,r=0):
 return Vector(p)+Vector((sin(k)*r,0,cos(k)*r))
def panel(n,cols,m,nx=24,ny=32,**kw):
 def fn(u,v):return Vector(spl([spl(c,v) for c in cols],u))
 grid(n,fn,nx,ny,m,**kw);return fn
def trim(n,fn,v0,v1,m,off=.9,hor=True,k=64,th=.7):
 def q(u,v):return Vector(fn(u,mix(v0,v1,v)) if hor else fn(mix(v0,v1,v),u))+Vector((0,0,off))
 return grid(n,q,k,3,m,th=th)
def tracer(n,f,ps,w,m=thread,d=1,k=40):
 def fn(t):
  u,v=spl(ps,t);return Vector(f(u,v))+Vector((0,0,d))
 line(n,fn,w,m,k)
bodyprof=[(510,153,16,29,30),(513,188,11,30,31),(516,215,7,30,32),(521,235,6,36,35),(527,252,4,73,55),(532,269,0,110,73),(541,302,0,104,90),(554,341,3,95,98),(560,374,4,84,86),(559,415,2,70,70),(561,453,1,69,67),(564,482,1,75,72),(568,512,0,89,80),(568,549,-1,102,88),(570,593,-2,111,91),(571,638,-4,106,82)]
def trunk(a,y,off=0):
 x,d,w,h=table([(p[1],p[0],*p[2:]) for p in bodyprof],y);aa=atan2(sin(a-.37),cos(a-.37));b=ga((y-335)/42)
 v=ga((y-332)/55)*12*ga(aa/.94)+b*(22*ga((aa+.48)/.42)+20*ga((aa-.42)/.38)-10*ga(aa/.12))
 return Vector((x+(w+off)*sin(a)+.49*v,y,d+(h+off)*cos(a)+.86*v))
grid('Cou et décolleté',lambda u,v:trunk(u*T,mix(150,393,v)),96,88,skin,True)
def linen(a,v,offset=0):
 b=a-.38;aa=atan2(sin(b),cos(b))
 y0=268+71*exp(-abs(aa)*2.36)+10*ga((aa+.78)/.6)
 y=mix(y0,558+42*smooth(.0,.37,abs(aa)),v)
 return trunk(a,y,offset+4+.6*sin(14*a+.019*y)+ga((y-428)/61)*(.9*sin(y*.26+a*3)+.5*sin(y*.37-a*7)))
grid('Blouse de soie',lambda u,v:linen(u*T,v),140,68,cream,True,th=1.6)
line('Ourlet double',lambda u:linen(u*T,.006,1.35),1.6,ivory,126,True)
for s in [-1,1]:
 def wrap(u,v):
  a=.38+s*(u*1.52-.021);return linen(a,.155*v*(1-u*.43),3+sin(pi*v)*1.2)
 grid('Croisé de poitrine',wrap,46,8,ivory,flip=s==1,th=1.3)
 for v in [0,.16,.98]:line('Plissé de soie',lambda u:wrap(u,v),.86,cream,44)
 for i in [1,2]:line('Nervure',lambda u:linen(.38+s*u*1.18,.13+u*.14*i,1.4),lambda u:.4+sin(pi*u)*1.42,ivory)
 def flap(u,v):
  a=.376+s*(.505*u+.035*v+.2*v**3*(1-u));y=mix(377+u*5,645-35*abs(u-.35)*1.6,v)
  return trunk(a,y,7.36+u+1.1*sin(6*u+v*6)+1.2*sin(y*.22+u*2)*ga((y-450)/66))
 grid('Gilet à basque',flap,18,56,ivory,flip=s==1,th=2,bev=.48)
 line('Pointe de gilet',lambda u:flap(u,.994),1.35,cream,32)
 line('Ourlet vertical',lambda v:flap(.012,v),1,cream)
 for i in range(5):
  for j in range(8):
   if j>=2 and j<6:continue
   u=.16+.18*i;v=.085+j*.111
   tracer('Jacquard • feuilles',flap,[(u,v-.035),(u+.078,v-.007),(u,v+.031),(u-.079,v),(u,v-.035)],.43,lace,.48,18)
for j in range(3):
 y=394+j*35;p=trunk(.432,y,13.4)
 uv('Bouton gravé',p,(6.4,6.6,3.8),brass);circ('Serti de bouton',p+Vector((0,0,2.1)),(4.5,0,0),(0,4.6,0),.7,edge)
 line('Bride',lambda u:trunk(.46-u*.26,y+1.2*sin(u*pi),13.1),1.08,brown,20)
for j in range(2):
 def coll(t):
  a=.36+(t-.5)*T
  return trunk(a,235+8*j+(7+42*j)*ga(atan2(sin(a-.38),cos(a-.38))/1.04),3.7+j*5.2)
 line('Collier de cuir',coll,3.45-j*.94,leather,140,True)
 for i in range(23):
  p=coll(.373+i*.0115);uv('Perle de collier',p,(2.3,2.2,2.7),brass if i%4==0 else leather,nu=12,nv=10)
 p=coll(.50);jewel('Pendentif',p+Vector((1,8,7 if j else 19)),5.4+j*2,9+j*2.7,4.4,-20-j*9)
coat=group('05   Veste  •  col et revers')
# Redingote cintrée, revenant en pointe sur le devant
limits=[(211,-.17,1.28),(244,-.10,1.21),(275,-.18,1.12),(320,-.09,1.05),(360,.02,.99),(429,.18,.98),(490,.14,.97),(517,.065,.981),(575,-.07,1.04),(626,-.23,1.16)]
def coatp(u,v,add=0):
 y=mix(211,596,v);l,r=table(limits,y);a=mix(l,r-T,u);f=smooth(272,210,y)
 y+=f*(6+4*sin(a)-6*cos(a))
 p=trunk(a,y,11+add+2*ga((y-426)/100)*sin(a*16+v*3)+2.6*sin(a*8+3*v)*ga((y-366)/58))
 if y<272:
  q=Vector((523+(83+add)*sin(a),y,6+(76+add)*cos(a)))
  p=p.lerp(q,smooth(272,232,y)*.92)
 return p
grid('Veste ouverte à col officier',coatp,96,98,vio,flip=False,th=3.4,bev=.78)
for s in [0,1]:
 for a,b,m in [(0,.012,thread),(.012,.017,mid)]:
  grid('Liseré vertical',lambda u,v:coatp(abs(s-mix(a,b,u)),v,2.5),3,86,m,th=.8)
 line('Passepoil de col',lambda t:coatp(s,t,.5),1.86,cream,90)
grid('Col debout • galon',lambda u,v:coatp(u,.016*v,2.1),90,3,thread,th=1)
line('Tranche de col',lambda u:coatp(u,0),2,ivory,100)
for s in (0,1):
 for j in range(3):
  v=.495+j*.103
  tracer('Motif de revers',lambda u,v:coatp(abs(s-u),v,2.65),[(.023,v-.04),(.036,v),(.024,v+.029),(.016,v),(.023,v-.04)],.81,thread,0,16)
# Petites ailes et capeline : doublure, bord festonné et parement
cape=group('06   Capeline  •  soleil et spallières')
def leftCape(u,v):
 a=mix(.14,-2.62,u);f=sin(v*pi)
 x=mix(421,409,v)+(72+28*v)*sin(a)-16*v+5*sin(2*a)*f
 y=mix(252+12*cos(a)-6*sin(a),399+10*cos(6*a+1.3)+13*sin(a+1.4)+39*u,v)
 d=44+(70+63*v)*cos(a)+v*(8*cos(a*7)+8*sin(9*a))
 return Vector((x,y,d))
# Passages sculptés contre l’épaule
lc=[[(492,261,87),(510,308,141),(547,362,157),(563,405,140),(572,429,121)],[(459,261,96),(471,310,145),(477,357,164),(470,377,173),(481,395,177)],[(402,253,99),(410,308,135),(406,357,161),(401,384,165),(399,407,171)],[(373,261,65),(370,303,103),(360,349,128),(350,374,134),(358,401,144)],[(375,251,29),(361,295,49),(342,346,64),(319,386,80),(309,407,98)],[(395,250,-9),(365,300,13),(341,355,26),(321,401,34),(342,431,21)],[(434,253,-33),(390,300,-51),(371,369,-64),(355,418,-62),(394,453,-53)]]
rc=[[(587,258,41),(616,305,85),(630,350,68),(644,409,69),(645,441,58)],[(617,269,21),(634,306,58),(656,354,44),(670,399,39),(684,425,42)],[(635,277,-13),(655,313,10),(669,366,6),(685,405,0),(701,435,-12)],[(631,270,-58),(648,316,-44),(665,381,-42),(681,418,-49),(692,452,-54)],[(607,265,-85),(629,327,-106),(640,383,-106),(659,436,-106),(654,458,-124)]]
def field(cols,u,v):return Vector(spl([spl(c,v) for c in cols],u))
for sideidx,cols in enumerate((lc,rc)):
 def cp(u,v,off=0):
  a=mix(.67,-2.1,u) if not sideidx else mix(-.5,2.2,u)
  p=field(cols,u,v);return outer(p,a,off+v*2.9*sin(u*8*pi))
 def hem(u):
  if sideidx:return .76+.117*ga((u-.34)/.13)+.03*cos(7*u)
  return .54+.13*ga((u-.33)/.10)+.155*ga((u-.505)/.064)+.24*ga((u-.685)/.18)+.12*sin(2.4*pi*u-.64)+.08
 def capelet(u,v,off=0):return cp(u,hem(u)*v,2.8+off)
 grid('Capeline • doublure',cp,60,28,ivory,th=2.2,bev=.7)
 grid('Capeline festonnée',capelet,72,25,viol,th=2)
 for a,b,m in [(0,.011,thread),(.011,.027,mid),(.027,.064,thread)]:
  grid('Ruban festonné',lambda u,v:capelet(u,1-mix(a,b,v),1.84),76,3,m,th=.6)
 grid('Ruban de doublure',lambda u,v:cp(u,1-.051*v,1.5),70,3,thread,th=.64)
 for s in [0,1]:
  line('Passepoil extérieur',lambda t:cp(s,t,1.6),2.5,thread)
 if not sideidx:
  # Médaillon du soleil à huit branches, posé sur le tissu
  def sun(a,r):
   u=.383+.068*r*cos(a);v=.315+.103*r*sin(a)
   return cp(u,v,5.45)
  grid('Soleil • couronne',lambda u,v:sun(u*T,.81+.24*v),72,3,thread,True,th=.67)
  for j in range(8):
   a=j*pi/4;L=[2.09,1.53,2.61,1.53,2,1.4,1.9,1.4][j]
   grid('Soleil • rayon',lambda u,v:sun(a+(u-.5)*(.18+.21*ga((v-.49)/.19))*(1-v**4),mix(1,L,v)),4,12,thread,th=.55)
  for ps in [[(.205,.51),(.284,.46),(.31,.38)],[(.36,.44),(.38,.57),(.46,.725),(.47,.55),(.41,.44)],[(.46,.56),(.51,.59),(.57,.53),(.59,.43)]]:
   tracer('Arabesque',lambda u,v:cp(u,v,5),ps,1.25,thread,0)
 else:
  tracer('Chevrons',lambda u,v:cp(u,v,5),[(.30,.16),(.27,.44),(.35,.76),(.44,.49),(.41,.22)],1.27,thread,0)
# Capeline dorsale
backcape=panel('Mantelet • dos',[lc[-1],[(482,248,-38),(444,317,-99),(440,370,-121),(438,415,-136),(423,470,-137)],[(533,235,-46),(521,316,-116),(506,381,-128),(497,444,-137),(493,506,-142)],[(578,255,-63),(590,308,-108),(587,372,-132),(580,434,-147),(584,487,-142)],rc[-1]],vio,52,30,th=3,bev=.8)
trim('Mantelet • rappel',backcape,.91,.99,ivory,-2.3)
trim('Mantelet • galon',backcape,.89,.92,thread,-3)
line('Liseré dorsal',lambda t:backcape(t,1),2.6,gold,48)
jewel('Agrafe du dos',(513,337,-131),18,34,10,0,True,False,180)
for s in [-1,1]:
 tracer('Orfroi de dos',backcape,[(.5,.51),(.5+.13*s,.37),(.5+.21*s,.31),(.5+.31*s,.32),(.5+.43*s,.27)],2.3,thread,-3)
# Coques d’épaules, avec une arête centrale et une pointe de métal
lspa=[[(471,263,83),(470,278,96),(468,295,117)],[(445,248,53),(450,269,102),(444,308,133)],[(414,244,36),(413,259,92),(411,276,114)],[(374,248,40),(381,257,81),(381,271,101)],[(381,249,28),(371,267,61),(366,292,79)],[(408,249,4),(386,267,1),(376,298,8)],[(454,256,-32),(413,270,-34),(389,303,-33)]]
rspa=[[(594,269,38),(611,293,62),(631,309,69)],[(615,269,16),(630,290,38),(647,332,50)],[(634,274,-24),(646,292,9),(660,309,9)],[(629,270,-59),(643,292,-42),(657,316,-30)],[(614,273,-80),(634,298,-73),(647,330,-61)]]
for i,columns in enumerate([lspa,rspa]):
 def armor(u,v,h=0):
  p=field(columns,u,v);a=mix(.16,2.85,u)*(1 if i else -1)
  return outer(p+Vector(((-2 if i else 5),-h*(1-v)*.68-5+v*8-5.8*smooth(.54,.92,u),(21-31*smooth(.52,.98,u)) if i else (24-33*smooth(.5,.96,u)))),a,h+11+4*sin(v*pi)+6*ga((u-.5)/.14))
 grid('Spallière • bronze',armor,50,16,brass,th=4,bev=1.2)
 grid('Spallière • émail',lambda u,v:armor(.07+u*.86,.11+v*.63,2.59),40,10,mid,th=1)
 for v in [.04,.77,.981]:
  line('Spallière • arête',lambda t:armor(t,v,3),1.62,edge,52)
 for u in [.04,.17,.385,.625,.87]:
  line('Spallière • ciselure',lambda t:armor(u,t,3.2),lambda t:1.75-.95*sin(pi*t),gold,18)
 p=armor(.16,.55,4);jewel('Éclat d’épaule',p,5.5,8,4,(-30 if i else -42),True,False,19 if i else -14)

