waist=group('14   Sellerie  •  ceinturons croisés')
def strap3(n,ps,w,th,m=brown):
 def pt(u,v,dh=0):
  a,b=axes(Vector(spl(ps,v+.001))-Vector(spl(ps,v-.001)))
  return Vector(spl(ps,v))+a*((u-.5)*w)+b*(dh+.86*sin(pi*u))
 grid(n,pt,7,36,m,th=th,bev=.91)
 for x in [.032,.968]:line('Tranche cirée',lambda t:pt(x,t,.39*th),1.2,welt,39)
 for x in [.114,.886]:line('Couture au point de selle',lambda t:pt(x,t,.51*th),.46,seam,46)
 return pt
def circbelt(i,a,v,add=0):
 y=[474+6*sin(a),495-18*sin(a)-6*cos(a),558-19*sin(a)+7*cos(a)][i]
 y+=(v-.5)*[26,29,33][i]
 p=trunk(a,y,[15,21,24][i]+add+1.62*sin(v*pi))
 if i==2:
  corr=14*smooth(.0,-.8,cos(a))
  p=outer(p,a,corr)
  p.z+=33*ga((atan2(sin(a+.52),cos(a+.52)))/.78)+11*ga((a-1)/.4)
  p.x-=4*ga((atan2(sin(a+.7),cos(a+.7)))/.7)
 return p
for i in [0,2,1]:
 def fi(u,v):return circbelt(i,T*u,v)
 grid(['Taille • dessous','Ceinture haute','Ceinturon des fioles'][i],fi,116,8,leather if i==0 else brown,True,th=4,bev=.88)
 for z in [.031,.97]:
  line('Ceinturon • tranche',lambda t:circbelt(i,T*t,z,1.87),1.22,welt,123,True)
 if i:
  for z in [.132,.868]:line('Ceinturon • piqûre',lambda t:circbelt(i,T*t,z,2.1),.43,seam,148,True)
  for a in [-2.4,-1.44,-.524,.679,1.57,2.52]:
   grid('Passant',lambda u,v:circbelt(i,a+(u-.5)*.136,1.26*v-.13,5.5),6,9,boot,th=4,bev=1)
   uv('Rivet de passant',circbelt(i,a,.73,8),(2.2,2.4,2.3),gold,nu=12,nv=10)
  for j in range(5):
   a=.132-.164*j;uv('Œillet',circbelt(i,a,.54,2.06),(2.66,2.66,2.81),welt,nu=14,nv=10)
strap3('Sangle en biais',[(606,490,85),(630,509,99),(650,523,98),(665,535,91),(672,554,78),(678,568,56)],22,4)
for i in [-1,1]:
 s=1 if i==1 else 2
 p=circbelt(s,.30,.5,7);p.z+=4
 if i==1:
  c=p
  for r,m in [(25,brass),(22,gold),(19.8,edge)]:
   circ('Ceinturon • anneau solaire',c,(r,0,-.17*r),(0,r,0),2.52 if r>21 else 1.12,m)
  for j in range(8):
   a=j*pi/4
   def ray(v):return c+Vector((cos(a)*v,sin(a)*v,2.1-.17*cos(a)*v))
   rod('Rayon de boucle',[ray(16),ray(22),ray(29 if j%2==0 else 26)],[.58,2.42,.3],edge)
  rod('Ardillon',[c+Vector((25,-2,0)),c+Vector((16,-1,4)),c+Vector((8,0,3))],1.61,gold)
 else:buckle('Ceinturon • carré',p,27,34,-13,15)
buckle('Boucle de hanche',(663,540,100),12,25,24,44)
# Baudrier relié à deux anneaux et à un soufflet doublé
strap3('Bélière large',[(478,502,39),(466,518,65),(450,544,85),(429,579,96),(414,613,110)],23,5,boot)
strap3('Bélière courte',[(506,498,79),(494,520,125),(484,544,135),(468,580,164),(455,612,168)],16,4)
for x,y,d in [(483,539,139),(447,554,89)]:
 for r,m in [(12,brass),(10.4,edge)]:
  circ('Anneau de baudrier',(x,y,d),(r*.86,3,2),(-6,r*1.35,0),2.28 if r==12 else 1.3,m)
buckle('Bouclerie du baudrier',(469,574,166),19,11,14,0)
pouch=group('15   Escarcelle  •  cuir repoussé')
rot=Matrix.Rotation(rad(14),3,'Z')@Matrix.Rotation(rad(-29),3,'Y')@Matrix.Rotation(rad(9),3,'X')
def pouchp(x,y,d):return Vector((430,640,153))+rot@Vector((x,y,d))
box('Sacoche • corps',pouchp(0,0,0),83,104,57,brown,rot,11.8)
box('Poche rapportée',pouchp(-2,9,24),75,81,20,boot,rot,8)
box('Poche • face',pouchp(-2,9,32),69,76,8,brown,rot,6)
for s in [-1,1]:
 box('Soufflet',pouchp(s*39,-1,-1),7,91,46,boot,rot,3.4)
 for z in [-22,18]:
  rod('Sacoche • couture de tranche',[pouchp(42*s,y,z) for y in [-39,-36,0,37,42]],1.24,welt)
 for z in [0,1]:
  rod('Sacoche • tour de poche',[pouchp(x,y,36.3) for x,y in [(s*(32-z*2),-25),(s*(32-z*2),35),(s*(29-z*2),43-z*2),(s*18,45-z*2),(0,45-z*2)]],1 if not z else .47,welt if not z else seam)
def cover(u,v):
 y,d=spl([(0,-32),(-47,-31),(-52,-22),(-51,16),(-39,38),(-16,41)],v)
 return pouchp((u-.5)*79,y+6.6*sin(pi*u)*v**4,d+2*sin(pi*u))
grid('Rabat à gorge',cover,26,38,brown,th=4.3,bev=1.72)
for v in [1,.974]:
 line('Piqûre de rabat',lambda t:cover(t,v)+rot@Vector((0,0,2.3)),1.12 if v==1 else .55,welt if v==1 else seam,44)
for j in [0,1]:
 line('Bord roulé',lambda t:cover(j,t),1.61,leather)
strap3('Patte du fermoir',[pouchp(0,-29,46),pouchp(0,-15,47),pouchp(0,-4,45),pouchp(0,19,40)],11,3,boot)
buckle('Boucle de poche',pouchp(0,-21,49),10,10,14,-20)
p=pouchp(0,12,43)
for s in [1,-1]:
 rod('Ferrure de poche',[pouchp(x*s,y,44) for x,y in [(0,-9),(6,2),(14,10),(6,16),(0,32)]],[1,2.31,1.07,2.31,.56],gold,lin=True)
 rod('Ciselure de poche',[pouchp(x*s,y,45) for x,y in [(0,3),(5,7),(4,14),(0,18)]],1.19,edge)
uv('Clou de fermoir',p,(4,4,3.6),brass,rot)
phial=group('16   Lanterne  •  cristal et bélière')
strap3('Attache de fiole',[(534,499,100),(529,532,131),(522,557,166),(512,583,193),(503,604,216)],17.8,3.3,boot)
for x,y,d in [(532,517,118),(500,614,221)]:
 circ('Maille de la fiole',(x,y,d),(7,1,1),(-1,9,0),1.88,gold)
 jewel('Plaquette en losange',(x-4,y-15 if y>590 else y+19,d+8),8,12,4,14,True)
for y in [628,704]:
 x=494-(y-628)*.149
 sweep('Fiole • bouchon',[(x+2,y-13,222,3),(x+1,y-6,222,7),(x-1,y+4,222,12),(x-1,y+9,222,12)],gold,32,1,bev=.88)
 circ('Fiole • couronne',(x-1,y+6,222),(12,1,0),(0,0,12),1.59,edge)
jewel('Cristal de voyage',(490,668,223),21,36,19,9,False,True)
for j in range(5):
 a=j*T/5+.31
 rod('Cage de la lanterne',[(495,633,223),(493+11*sin(a),643,223+10*cos(a)),(490+22*sin(a),671,223+19*cos(a)),(485+10*sin(a),694,223+10*cos(a)),(484,702,223)],[1.8,2,1.63,2.25,2.46],gold,lin=True)
circ('Cage • bague',(490,672,223),(22,3,0),(0,6,20),1.91,gold)
light('Reflet • fiole',(493,665,206),.055,(.04,1,.75),15)

C=waist
# Pattes cousues autour des anneaux du baudrier
strap3('Enchapure',[(490,515,125),(487,521,146),(482,528,150)],10,4,boot)
strap3('Enchapure',[(477,552,144),(473,557,158),(468,565,165)],11,4,boot)
strap3('Attache • col de fiole',[(506,590,216),(502,601,221),(500,611,225)],8,3,brown)
strap3('Attache • ceinture',[(527,495,102),(531,512,117),(529,526,131)],10,3,brown)
# Petite boucle et passant en haut de la sacoche
for x,y,d in [(489,519,150),(470,561,170),(532,506,123),(502,603,225)]:
 uv('Rivet en or',(x,y,d),(2.3,2.3,2.1),gold,nu=14,nv=9)
C=staff
# Liserés des spires sur la poignée
for y in [488,627,690,925,1080]:
 helical('Lacis de cuir',y,y+29,-1.14,1.2,13 if y>530 else 14,boot,-1 if y>900 else 1)

# Armure du tissage et jacquard sans image externe
def fabric(m,strength=.11):
 nt=m.node_tree;L=nt.links.new;bs=sh(m)
 norm=bs.inputs['Normal'].links[0].from_socket
 tc=nd(m,'TexCoord',-1660,-314);mp=nd(m,'Mapping',-1452,-333);mp.inputs['Rotation'].default_value[1]=.73
 L(tc.outputs['Object'],mp.inputs[0]);waves=[]
 for i,axis in enumerate(('X','Z')):
  a=nd(m,'TexWave',-1204,-295-438*i);a.bands_direction=axis;a.inputs['Scale'].default_value=212 if not i else 191;a.inputs['Distortion'].default_value=.69;a.inputs['Detail Scale'].default_value=3.7
  L(mp.outputs[0],a.inputs[0]);waves.append(a.outputs[0])
 mult=nd(m,'Math',-891,-457);mult.operation='MULTIPLY';L(waves[0],mult.inputs[0]);L(waves[1],mult.inputs[1])
 bump=nd(m,'Bump',-474,-447);bump.inputs['Distance'].default_value=.00021;bump.inputs['Strength'].default_value=strength;L(mult.outputs[0],bump.inputs['Height']);L(norm,bump.inputs['Normal']);L(bump.outputs[0],bs.inputs['Normal'])
 if m==ivory:
  a=nd(m,'TexWave',-1105,559);a.bands_direction='X';a.inputs['Scale'].default_value=8.3;a.inputs['Distortion'].default_value=6;a.inputs['Detail Scale'].default_value=1.6;a.inputs['Detail'].default_value=1.1;L(mp.outputs[0],a.inputs[0])
  r=nd(m,'ValToRGB',-843,562);L(a.outputs[0],r.inputs[0]);r.color_ramp.elements[0].position=.80;r.color_ramp.elements[0].color=(0,0,0,1);r.color_ramp.elements[1].position=.953;r.color_ramp.elements[1].color=(.19,.19,.19,1)
  mi=nd(m,'MixRGB',-270,513);L(r.outputs[0],mi.inputs[0]);L(bs.inputs[0].links[0].from_socket,mi.inputs[1]);mi.inputs[2].default_value=srgb('a87a57');L(mi.outputs[0],bs.inputs[0])
for m in [ivory,vio,viol,mid,cream,pants]:fabric(m,.24 if m in [vio,viol] else .13)
# Double rang de passementerie sur les pans de l’habit
C=tails
for idx,columns in enumerate([panL,panR]):
 def tone(u,v):
  p=field(columns,u,v);a=1.48*u*(1 if idx else -1)
  return outer(p,a,1.76+v*2.7*sin(u*26+v*3))
 for j in range(6):
  v=.327+.088*j;w=.029 if not idx else .048;u=.036 if not idx else .060
  tracer('Ton sur ton • amande',tone,[(u,v-.055),(u+w,v),(u,v+.060),(u-w,v),(u,v-.055)],.65,lace,0,33)
  tracer('Ton sur ton • trèfle',tone,[(u,v-.017),(u+w*.49,v),(u,v+.023),(u-w*.49,v),(u,v-.017)],.67,lace,0,18)
C=staff
# Une petite sertissure sous le bras de l’astrolabe
rod('Pont de bronze',[(171,312,258),(162,294,257),(151,282,260),(140,261,261)],[7,10,5,3],brass)

