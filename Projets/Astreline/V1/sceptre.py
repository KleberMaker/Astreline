staff=group('13   Sceptre  •  astrolabe')
def staffp(y):
 return Vector((190+.0935*(y-365),y,241-.138*(y-365)))
def staffpiece(n,sec,m,b=.55):
 return sweep(n,[(*staffp(y),w) for y,w in sec],m,48,1,bev=b)
staffpiece('Âme de la hampe',[(287,11),(320,13),(353,12),(389,13),(451,13.4),(556,13),(598,12.7),(819,11.9),(1124,11.6),(1235,12.1),(1354,10.6),(1390,11),(1468,.78)],leather)
def helical(n,v0,v1,turn,w,r,m,rot=1,shift=0):
 a,b=axes(staffp(800)-staffp(450))
 def hel(u,v):
  y=mix(v0,v1,u)+w*v;an=T*turn*u*rot+shift;return staffp(y)+(a*sin(an)+b*cos(an))*r
 grid(n,hel,max(35,int(turn*36)),3,m,th=1.02,bev=.27)
 for v in [0,1]:line('Filet de la spirale',lambda t:hel(t,v),.52,brass if m==leather else edge,int(turn*46)+16)
for a,b,r in [(366,530,13.66),(586,821,12.76),(814,1045,12.26),(1041,1237,12.18)]:
 helical('Lanière hélicoïdale',a,b-20,(b-a-20)/25,22.9,r,leather)
for a in [764,786,958]:
 helical('Or en spirale',a,a+22,1.08,9,13.85,gold,1,.6 if a==958 else -.3)
for y,r in [(368,20),(529,17),(1235,17),(1298,17)]:
 staffpiece('Virole biconique',[(y-12,r*.7),(y-7,r*.92),(y+5,r),(y+9,r*.71)],gold)
 staffpiece('Filet bruni',[(y+5,r*1.04),(y+8,r*.99)],brass)
 staffpiece('Anneau',[(y-8,r*.94),(y-6,r*.96)],edge)
def blade(n,controls,metal=brass,s=5):
 # Chaque coupe décrit les deux arêtes et la nervure, les revers et les chanfreins.
 k=(len(controls)-1)*s;vs=[];gg=[]
 for j in range(k+1):
  x,y,d,X,Y,Z,h=spl(controls,j/k);a=Vector((x,y,d));b=Vector((X,Y,Z));gg.append((a,b,h))
  for f,z in [(0,0),(.086,.46),(.27,.64),(.59,1),(.90,.59),(1,0),(.87,-.56),(.42,-.8),(.09,-.53)]:
   vs.append(a.lerp(b,f)+Vector((0,0,z*h)))
 fs=quads(9,k,True)+[tuple(range(9)),tuple(range(9*k,9*k+9))[::-1]]
 o=mesh(n,vs,fs,metal,False,bev=.69,orient=True)
 for m in [gold,patina,edge,brass]:o.data.materials.append(m)
 for j,pol in enumerate(o.data.polygons):pol.material_index=[1,4,0,0,1,4,4,0,1][j%9]
 def q(u,v):
  x,y,d,X,Y,Z,h=spl(controls,v)
  a=Vector((x,y,d));b=Vector((X,Y,Z));return a.lerp(b,u)+Vector((0,0,h*table([(0,0),(.086,.46),(.27,.64),(.59,1),(.9,.59),(1.,0)],u)[0]+.39))
 for r in [.083,.585,.931]:
  line('Ciselure saillante',lambda t:q(r,t),lambda t:.12+.79*sin(t*pi)**.42,edge if r!=.585 else gold,k+4)
 return q
# Sabot et agrafes
for y,l,w in [(1389,1,1),(587,.60,.70)]:
 p=staffp(y);x,d=p.x,p.z
 staffpiece('Socle de pierre',[(y-55*l,10.4),(y-23*l,w*19),(y,w*23),(y+17*l,w*17),(y+38*l,11.2)],brass)
 for i in [-1,1]:
  def pt(u,v,dd):return (x+i*w*u+l*v*.09,y+l*v,d+dd*w-l*v*.138)
  blade('Sabot • écaille',[(*pt(0,-48,11),*pt(1,-47,12),2),(*pt(18,-13,13),*pt(3,-27,17),6),(*pt(27,0,8),*pt(13,0,21),8),(*pt(17,31,9),*pt(4,17,18),6),(*pt(2,69,2),*pt(1,63,7),2)],gold)
 jewel('Sceau de la hampe',p+Vector((0,-2,19*w)),9*w,16*w,6,-6)
staffpiece('Pointe de bronze',[(1385,21),(1412,13),(1440,7.5),(1470.4,.85)],brass)
staffpiece('Pointe dorée',[(1442,7.1),(1471,.67)],gold)
for y in [552,1265]:
 for s in [-1,1]:
  p=staffp(y);x,d=p.x,p.z
  blade('Croc de bronze',[(x+14*s,y-9,d,x+13*s,y-7,d+2,1),(x+18*s,y+1,d+1,x+8*s,y+2,d+14,4),(x+3*s,y+17,d+12,x,y+12,d+13,5)],gold)
# Croissant creux
staffpiece('Fût de couronne',[(290,10),(313,18),(346,15),(362,18)],brass)
q=blade('Croissant • échine',[(213,103,263,211,98,266,2),(191,77,265,195,53,263,12),(148,97,262,142,66,261,14),(120,142,263,93,116,261,17),(114,194,259,82,185,254,19),(136,235,253,95,243,250,18),(179,248,255,140,263,249,13),(205,242,257,190,275,250,15),(236,230,256,216,253,249,9),(258,206,251,254,225,249,7),(260,191,251,264,205,252,4)])
for u,m in [(.33,patina),(.42,gold),(.67,patina)]:
 line('Gorge du croissant',lambda t:q(u,.07+.86*t),1.25 if u!=.42 else .89,m,68)
for j in range(10):
 p=q(.805,.16+j*.07);uv('Rivet lunaire',p,(1.89,2.24,2.24),gold,nu=14,nv=10)
q=blade('Croissant • diadème',[(68,186,276,70,185,281,1),(82,142,278,99,150,277,9),(111,93,276,126,133,280,14),(155,62,273,151,93,274,11),(177,55,273,185,77,278,9),(170,19,271,204,62,273,11),(156,49,268,168,53,270,5)],gold)
tracer('Diadème • volute',q,[(.18,.18),(.37,.28),(.26,.39),(.41,.44),(.45,.37),(.28,.413)],.93,brass,.55)
for j in range(3):uv('Poinçon',q(.54,.24+j*.15),(1.6,1.6,1.8),edge,nu=12,nv=8)
blade('Diadème • fleuron',[(190,52,254,184,80,254,9),(222,62,248,214,78,246,7),(240,73,246,239,74,247,1)])
blade('Barbillon interne',[(189,68,257,178,94,260,6),(153,89,255,166,111,254,6),(142,109,251,146,138,248,5),(145,139,249,146,138,249,1)],brass)
q=blade('Garde • volute principale',[(74,217,275,75,218,276,1),(116,228,275,118,270,278,12),(165,241,269,151,263,272,18),(199,263,265,175,281,269,17),(218,305,260,197,308,265,15),(201,334,263,190,329,264,11),(172,362,260,172,361,262,2)],gold)
tracer('Ligne de garde',q,[(.27,.14),(.32,.44),(.30,.58),(.49,.669),(.36,.75)],1.42,brass,.62)
blade('Garde • clavette',[(173,267,255,189,264,251,5),(152,289,254,177,294,256,9),(170,311,257,190,316,252,11),(188,343,251,209,325,254,11),(175,368,250,175,367,255,2)])
jewel('Scellement',(179,312,273),12.8,20.2,8.5,-10)
# Cristal suspendu et orbite de métal, une moitié devant, une moitié derrière.
jewel('Prisme céleste',(192,168,257),31.5,61.5,29,-1,False,True)
def orbit(u,v):
 a=T*u;x=75*cos(a);y=16*sin(a)+7.3*(v-.5)
 return (195+.868*x+.496*y,165-.496*x+.868*y,258+45*sin(a)+5*cos(a))
grid('Anneau équatorial',orbit,124,3,gold,True,th=2.6,bev=.65)
for v in [0,1]:line('Orbite • arête polie',lambda t:orbit(t,v),.81,edge,132,True)
blade('Anneau • retour',[(220,128,265,221,128,266,1),(246,117,270,241,128,267,5),(266,124,275,257,134,274,7),(267,148,279,259,147,280,5),(253,167,278,249,166,275,4),(236,179,270,237,178,273,1)],gold)
prism=bpy.data.objects['Prisme céleste']
for ii,sf in enumerate([1.51,1.15,1.29,1.03,1.18]):
 cm=prism.data.materials[ii].copy();cm.name='Prisme  •  '+('cœur','ombre','lumière','lagon','éclat')[ii];sh(cm).inputs['Emission Strength'].default_value*=sf;prism.data.materials[ii]=cm
for j in range(4):
 an=-pi/2+j*pi/2
 p=Vector((192,168,257))+Vector((31.5*cos(an),61.4*sin(an),0))
 q=Vector((192,168,257))+Vector((31.5*.49*cos(an),61.4*.46*sin(an),20.01))
 rod('Prisme • réfraction',[p,q,(192,165.5,286)],[.08,.44,.02],ice,lin=True)
for p,r in [((157,171,258),1.25),((169,217,248),.72),((173,233,254),1.43),((224,143,249),.9),((217,184,259),1.22),((200,117,248),.76)]:
 uv('Scintillement',p,(r,1.62*r,r),aqua,nu=12,nv=10)
light('Lueur du prisme',(190,180,254),.67,(.018,1,.79),31)
light('Caustique du cristal',(186,213,286),.245,(.08,1,.74),24)

