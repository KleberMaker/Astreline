arms=group('10   Manches  •  gantelets')
def bn(n,ps,t,l,r,w,m,diff=0,be=1):
 a=Vector(spl(ps,t)[:3]);b=Vector(spl(ps,t+.003)[:3])-Vector(spl(ps,t-.003)[:3]);band(n,a,b,r,w,m,l,be,diff)
def frills(t,a):
 return 1+.058*sin(6*a+3*t)+sin(11*a-4*t)*.023+.026*sin(29*t+sin(4*a+11*t)*1.8)
sleeves=[[(428,290,38,26),(410,317,49,44),(400,365,58,50),(385,412,62,54),(365,442,61,55),(357,456,62,61),(351,469,69,59),(346,481,74,59),(337,494,81,53),(324,497,91,36)],[(608,301,-42,31),(627,345,-44,44),(642,396,-48,42),(652,439,-53,43),(664,472,-58,42),(668,492,-57,46),(676,506,-53,53),(686,518,-46,48),(695,530,-40,40),(703,541,-35,31)]]
cuffs=[[(352,489,76,30),(345,498,85,40),(337,500,91,45),(327,500,98,43),(315,497,106,38),(307,494,114,34)],[(687,523,-45,31),(695,535,-39,40),(704,543,-32,41),(711,550,-28,39),(719,556,-23,34),(724,561,-19,31)]]
forearms=[[(339,498,86,32),(315,497,107,34),(294,492,128,30),(271,482,152,26),(235,466,191,21),(221,459,202,22),(201,440,217,23)],[(702,538,-32,28),(721,555,-23,28),(747,580,-3,24),(772,604,18,20),(793,623,37,17),(813,643,53,20)]]
bracers=[[(304,494,121,37),(296,493,128,39),(285,488,141,37),(271,481,154,32),(253,475,173,29),(244,470,180,28),(226,462,199,24),(216,457,209,24)],[(728,566,-13,33),(741,578,-1,33),(753,589,5,30),(768,602,16,27),(780,615,27,24),(790,623,34,22),(801,631,42,22),(810,641,51,22)]]
for i in [0,1]:
 ps=sleeves[i];sweep('Manche bouffante',ps,vio,56,6,flute=frills)
 for a in range(6):
  aa=a*T/6
  def rw(t):
   p=spl(ps,t);tan=Vector(spl(ps,t+.002)[:3])-Vector(spl(ps,t-.002)[:3]);A,B=axes(tan);an=aa-.5*t;return Vector(p[:3])+(A*sin(an)+B*cos(an))*p[3]*frills(t,an)
  line('Côte de manche',rw,lambda t:.9*sin(pi*t),mid,45)
 sweep('Avant-bras',forearms[i],skin,44,5)
 sweep('Poignet • revers en soie',cuffs[i],cream,52,6,flute=lambda t,a:1+.025*sin(5*a+2*t)+.014*sin(15*a-4*t)+.025*sin(24*t+2*sin(3*a+t)))
 bn('Poignet • ganse',cuffs[i],.952,35 if not i else 32,35.8 if not i else 33,4,ivory)
 b=bracers[i];sweep('Gantelet de cuir',b,leather,42,5,flute=lambda t,a:1+.017*sin(38*t+2*sin(2*a+6*t))+.012*sin(6*a+2*t))
 for t,r,w,m in ([(.14,41,12,brown),(.084,41.5,4,gold),(.198,40.5,3,brass),(.65,32,12,brown),(.61,32.4,4,brass),(.70,31.7,3,gold),(.807,28,5,brass)] if i==0 else [(.06,34,6,leather),(.41,31,13,brown),(.37,31.5,4,brass),(.47,31,2,edge),(.85,25,11,brown),(.80,26,3,gold),(.92,25,3,brass)]):
  bn('Gantelet • sangle',b,t,r,r,w,m)
 def armplate(u,v):
  t=.08+.59*v;p=spl(b,t);tan=Vector(spl(b,t+.001)[:3])-Vector(spl(b,t-.001)[:3]);A,B=axes(tan);l=(u-.5)*1.21*(.95-.4*sin(v*pi))+.55*(-1 if not i else 1);return Vector(p[:3])+(A*sin(l)+B*cos(l))*(p[3]+3.6)
 grid('Brassard • plaque',armplate,16,19,boot,th=2.3,bev=.91)
 for z in [0,1]:line('Filigrane de brassard',lambda t:armplate(z,t),1.25,gold)
 p=armplate(.5,.42)
 jewel('Pierre du brassard',p+Vector((0,-1,2)),6.1,10.2,5,-45 if i else -62)
 if not i:
  box('Mordant • patte',(281,499,169),23,26,9,boot,Matrix.Rotation(rad(-22),3,'Y')@Matrix.Rotation(rad(-22),3,'Z'),2.4)
  buckle('Mordant',(281,499,175),16,18,-22,-22)
# Les doigts sont façonnés phalange par phalange autour de la hampe.
hands=group('11   Mains  •  mitaines')
nail=mat('Ongles • opale rose','dca28d',.35,coat=.19)
sweep('Main au sceptre • paume',[(225,456,193,23,23),(202,448,205,32,23),(193,430,209,34,22),(192,414,207,31,22),(199,404,206,25,20),(207,400,206,12,12)],leather,42,5)
for j in range(4):
 x=196+j*1.3;y=401+j*14.34;r=[8.5,8.2,7.76,6.99][j];l=[1,1.08,1.02,.92][j]
 sweep('Doigt de mitaine',[(x-18,y+6,211,8.7),(x-25*l,y+4,221,r*1.19),(x-23*l,y+3,235,r*1.19),(x-14*l,y+2,248,r*1.07),(x-9*l,y+1,251,r*.91)],leather,24,5)
 q=[(x-16*l,y+2,245,r*.87),(x-9*l,y,251,r),(x+3*l,y+.4,252,r*.94),(x+13*l,y+3,250,r*.88),(x+19*l,y+7,244,r*.74),(x+19.2*l,y+8.2,241,r*.45),(x+18*l,y+8,240,.12)]
 sweep('Prise • phalanges',q,skin,22,4)
 uv('Ongle', (x+16.7*l,y+5,249),(5.4,3.54,1.5),nail,Matrix.Rotation(.43,3,'Z')@Matrix.Rotation(.48,3,'Y'),18,12)
 for a in [0,.16]:
  line('Pli du gant',lambda u:(x-18-6*sin(pi*u),y-6+u*13+a*12,239-3*sin(pi*u)),.39,boot,12)
sweep('Éminence du pouce',[(218,434,204,17),(222,420,206,15),(220,407,216,12),(218,401,222,10)],leather,30,4)
sweep('Pouce replié',[(220,407,214,10),(218,396,224,10),(213,394,232,9.3),(206,399,239,8.2),(202,402,242,5),(201,403,242,.6)],skin,26,5)
uv('Ongle du pouce',(211,394,240),(5.9,4,1.87),nail,Matrix.Rotation(-.4,3,'Z'))
# Main en supination
sweep('Main ouverte • paume',[(801,632,43,20,19),(814,646,53,23,22),(829,655,61,27,26),(845,661,69,24,32),(857,668,74,19,32),(865,675,77,12,25),(866,676,77,4,19)],leather,42,5)
sweep('Pouce • mitaine',[(828,650,51,17),(837,639,50,16),(851,633,46,13),(864,631,44,9),(869,631,43,8)],leather,32,5)
sweep('Pouce tendu',[(862,631,44,7.1),(877,630,43,7.4),(890,626,43,5.6),(895,623,44,3.4),(896,622,44,.4)],skin,26,4)
uv('Ongle du pouce',(890,623,45),(5.1,2.1,4.2),nail,Matrix.Rotation(-.23,3,'Z'))
fingers=[[(851,658,47),(872,670,48),(884,678,49),(902,690,50),(919,688,46),(929,688,44)],[(850,666,63),(870,681,63),(887,691,68),(901,685,73),(910,674,74),(916,671,75)],[(844,674,82),(862,686,84),(877,693,88),(887,686,92),(890,677,95),(894,673,96)],[(839,680,94),(852,689,103),(865,690,109),(875,682,114),(881,669,113),(886,663,110)]]
for j,pts in enumerate(fingers):
 r=7.4-.54*j;p=[Vector(q) for q in pts];a=point(p[1],p[2],.27)
 sweep('Fourchette du gant',[(*p[0],r*1.49),(*p[1],r*1.25),(*a,r*1.12)],leather,24,5)
 sweep('Phalanges ouvertes',[(*p[1],r*.85),(*a,r),(*p[2],r*.92),(*p[3],r*.83),(*p[4],r*.70),(*point(p[4],p[5],.69),r*.57),(*p[5],.23)],skin,24,5)
 u=(p[5]-p[4]).normalized();q=point(p[4],p[5],.58)+Vector((.86,-1.15,r*.48));uv('Ongle',q,(4.36,r*.416,1.24),nail,Matrix.Rotation(atan2(u.y,u.x),3,'Z'),16,10)
for j in [0,1,2]:
 rod('Couture du gant',[(807+j*3,646-j*4,63),(821+j*3,664-j*5,80),(840+j*4,681-j*7,98-j*5)],[.45,.65,.31],boot)
# Sillage de l’enchantement, filaments en profondeur et poussière
fx=group('12   Enchantement  •  volutes')
magicpaths=[[(892,649,66),(901,635,65),(911,620,72),(910,606,88),(901,594,102),(881,582,101),(875,573,96),(883,564,86),(898,550,77)],[(902,633,67),(916,615,60),(915,601,66),(899,590,77),(879,584,80),(871,577,78),(873,567,74)],[(896,636,93),(905,620,101),(906,605,104),(899,596,105),(888,591,101)],[(886,591,105),(877,585,109),(874,578,111),(876,571,108),(887,561,102)]]
for j,p in enumerate(magicpaths):
 line('Souffle d’éther',lambda t:spl(p,t),lambda t:(1.33 if j==0 else .7)*sin(pi*t)**.64*(.56+.50*cos(3.9*pi*t)),glow if j in [0,3] else aqua,60)
for i in range(37):
 t=rng.random();p=Vector(spl(magicpaths[0],t))+Vector((rng.gauss(0,14),rng.gauss(-1,13),rng.gauss(0,16)));r=rng.uniform(.25,.97)
 uv('Poussière astrale',p,(r,r*1.43,r),glow if i%4 else ice,nu=8,nv=6)
uv('Feu follet',(897,550,77),(2.05,2.92,1.98),spark)
light('Reflet • paume',(884,625,94),.052,(.06,1,.75),22)
light('Reflet • feu follet',(894,574,95),.12,(.08,1,.81),23)

C=arms
sleeveTrain=panel('Manche • retombée',[
[(323,463,58),(310,518,19),(297,588,9),(285,665,14),(286,704,28)],
[(356,461,35),(338,526,-9),(325,573,-18),(321,630,-14),(314,658,-3)],
[(387,446,26),(381,493,-5),(376,544,-15),(374,589,-23),(372,609,-14)],
[(389,424,21),(386,477,-3),(375,549,-7),(355,621,1),(342,647,6)]],vio,44,31,th=2.6,bev=.8)
for a,b in [(.793,.842),(.968,1)]:trim('Retombée • galon',sleeveTrain,a,b,thread,2.4)
trim('Retombée • ruban',sleeveTrain,.003,.055,thread,2.19,False)
tracer('Retombée • feuille',sleeveTrain,[(.143,.754),(.09,.618),(.17,.48),(.225,.597),(.143,.754)],1,thread,2.5)

