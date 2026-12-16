# Prise continue en deux plans. Les cibles des pieds conservent les appuis de la V4.
S.name='Astreline V5   /   Une étoile dans la paume'
S.frame_start=1;S.frame_end=N;S.frame_step=1
S.timeline_markers.clear()
S.frame_set(1);update()
beg={p.name:p.matrix_basis.copy() for p in pb}
rest={p.name:p.matrix.copy() for p in pb}
localrot={p.name:p.rotation_euler.copy() for p in pb}
def k3(ob,ch,f,value):
 setattr(ob,ch,value);ob.keyframe_insert(data_path=ch,frame=f)
def partpose(n,f,m,turn=True):
 p=pb[n]
 rel=p.bone.matrix_local.inverted()@p.parent.bone.matrix_local@rest[p.parent.name].inverted()@m
 k3(p,'location',f,rel.translation)
 if turn:k3(p,'rotation_euler',f,rel.to_euler('XYZ',p.rotation_euler))
def orient(n,f,p,d,up):
 y=V((d[0],-d[2],-d[1])).normalized();x=y.cross(V(up)).normalized();z=x.cross(y).normalized()
 m=Matrix([x,y,z]).transposed().to_4x4();m.translation=W(p);partpose(n,f,m)
def target(n,f,p):
 m=rest[n].copy();m.translation=W(p);partpose(n,f,m,False)
def offset(n,keys):
 for f,x,y,z in keys:k3(pb[n],'rotation_euler',f,[a+rad(b) for a,b in zip(localrot[n],(x,y,z))])
def prop(n,keys):
 for f,v in keys:
  rig[n]=v;rig.keyframe_insert(data_path='["'+n+'"]',frame=f,group='Expressions et costume')
def rot3(x,y,z):return Euler((rad(x),rad(y),rad(z)),'XYZ').to_matrix()
# La pointe se soulève avant de tracer un arc et de retrouver son appui.
# Écart vertical mesuré à la pointe, conversion en cible de poignet avec orientation.
origin=grip.matrix_world.translation.copy()
palm0=hand.matrix_world.translation.copy()
shaft=get(staff.objects,'Pointe dorée')
tip=min([shaft.matrix_world@v.co for v in shaft.data.vertices],key=lambda q:q.z)
tipvector=tip-origin
print('Hauteur de la pointe au repos (mm)',round(tip.z*1000,3))
for f,x,h,d,pitch,roll,yaw in [
 (1,-193.74,0,134.29,0,0,0),(8,-193.74,0,134.29,0,0,0),
 (16,-199.5,8,121,-.5,-1.7,-5),(24,-188,38,124,3.8,2.4,-3),
 (36,-162,87,134,6,5.25,6),(42,-156,95,137,6,6.55,9),
 (48,-159,84,139,6.5,6.8,8.5),(54,-172,46,145,4,4.35,4),
 (59,-189,0,141,1.8,1.55,0),(62,-190,1.9,140,1.55,1.4,-1),
 (66,-189.7,0,140,1.5,1.56,-1),(72,-189.7,0,140,1.5,1.56,-1),
 (93,-189.7,0,140,1.5,1.56,-1),(119,-189.7,0,140,1.5,1.56,-1),
 (144,-189.7,0,140,1.5,1.56,-1)]:
 rot=rot3(pitch,roll,yaw)
 g=V((U*x,-U*d,.000175+h*U-(rot@tipvector).z))
 m=Matrix.Translation(g)@rot.to_4x4()@Matrix.Translation(-origin)@rest['IK · Main.R']
 partpose('IK · Main.R',f,m)
for f,xyz in [(1,(-150,362,-130)),(15,(-167,360,-141)),(40,(-192,321,-94)),(47,(-196,324,-81)),(60,(-156,365,-128)),(78,(-148,360,-132)),(108,(-150,364,-138)),(144,(-150,360,-135))]:target('Pôle · Coude.R',f,xyz)
# La main libre s'enroule en remontant puis s'ouvre en geste de présentation.
for f,w,d,up in [
 (1,(162,316,52),(34,21,14),(.21,.91,-.77)),(10,(164,319,50),(35,20,13),(.23,.82,-.79)),
 (25,(158,327,53),(33,16,16),(.23,.76,-1)),(42,(149,309,68),(26,16,26),(.14,.41,-1)),
 (52,(155,304,76),(27,17,26),(.12,.34,-1)),(60,(163,320,63),(33,22,18),(.14,.64,-1)),
 (66,(158,307,76),(26,12,26),(.13,.41,-1)),(76,(139,272,99),(23,5,31),(.26,.41,-1)),
 (86,(105,249,114),(7,1,37),(.45,.32,-1)),(94,(102,245,119),(4,-4,36),(.5,.31,-1)),
 (99,(105,253,120),(9,6,35),(.47,.23,-1)),(108,(119,220,122),(26,-5,27),(.17,.53,-1)),
 (113,(123,216,119),(30,-4,23),(.13,.56,-1)),(122,(124,224,117),(32,6,23),(.14,.61,-1)),
 (135,(120,234,116),(28,6,25),(.19,.62,-1)),(144,(119,234,116),(29,5,25),(.23,.61,-1))]:
 orient('IK · Main.L',f,w,d,up)
for f,p in [(1,(193,354,-143)),(29,(179,366,-128)),(47,(177,361,-125)),(60,(190,364,-136)),(78,(194,352,-96)),(91,(181,367,-53)),(100,(176,370,-43)),(112,(210,340,-36)),(131,(201,359,-53)),(144,(200,358,-54))]:
 target('Pôle · Coude.L',f,p)
for j,n in enumerate(['Index','Majeur','Annulaire','Auriculaire']):
 for i in range(3):
  b=n+'.%02d.L'%(i+1)
  curl=[17,20,24,27][j]*[.78,1.21,.69][i]
  spr=[-4,-1,3,7][j] if i==0 else 0
  ff=j+i
  offset(b,[(1,-curl*.18,0,-.23*spr),(19+j,-curl*.42,0,-.72*spr),(40+ff,-curl*.115,0,0),(59+ff,-curl*.33,0,-.4*spr),
    (74+ff,-curl*.58,0,-.53*spr),(88+ff,-curl*.88,0,-.9*spr),(97+ff*.65,-curl,0,-.85*spr),
    (107+ff,([11,14,9][i]-.83*j),.4*spr,1.06*spr),(115+ff,8-.62*j,0,.24*spr),(130+ff,1-j,0,0),(144,2-j,0,0)])
for j in range(3):
 offset('Pouce.%02d.L'%(j+1),[(1,-3,0,2),(34,2,0,-4),(61,-4,0,3),(90,-9,3,9),(98,-10,3,10),(109+j,4,-3,-5),(127,0,0,0),(144,1,1,-1)])
# Rotations locales par rapport à la pose de la V4. Les changements de regard précèdent le cou.
offset('Bassin',[(1,0,0,0),(16,.6,-1,.3),(41,-.43,-2.4,1.23),(61,1.43,1.6,-.61),(78,0,2,-.8),(99,.45,2,-.67),(114,-.71,2.2,-1),(144,-.3,1.6,-.45)])
offset('Lombaires',[(1,0,0,0),(15,1,-.8,0),(40,-1,-3,.82),(61,1.25,1.72,-.74),(75,.3,2,-1),(97,1.1,3,-1),(111,-1.43,2.9,-.5),(144,0,1.43,-.5)])
offset('Colonne',[(1,0,0,0),(14,1.3,-1,0),(41,-1.2,-2.2,.9),(61,2.4,1.1,-.6),(72,-.14,1.6,-.9),(92,1.5,2,-.45),(112,-1.43,3.2,-.65),(139,.3,2,-.3),(144,.25,1.8,-.4)])
offset('Thorax',[(1,.25,0,0),(15,1.2,-1.5,-.35),(37,-2,-3.3,1.37),(48,-1.7,-2.7,.67),(61,2.31,.86,-1.04),(72,0,2,-.55),(90,1.5,2.6,.64),(99,2,2.2,.51),(112,-1.5,3.65,-.61),(128,-.76,3.2,0),(144,.23,2.15,.37)])
offset('Clavicule.R',[(1,0,0,0),(15,-2,-1,0),(35,4,0,3),(47,5,0,3),(60,-1,1,-1),(76,0,0,0),(144,-.6,0,0)])
offset('Clavicule.L',[(1,0,0,0),(52,-.7,0,0),(77,-.7,1,-1),(94,-1.4,0,-3),(111,3,0,-5),(126,1,0,-3),(144,1,0,-2)])
offset('Cou',[(1,0,0,0),(10,.6,-1,0),(22,1,-4,-1.8),(40,-1.9,-4.7,-1.65),(54,-1,-2,.2),(63,4,2,2),(82,6,4,1.8),(98,6.4,3.1,.4),(116,1.42,6,-.8),(129,-.7,5,-.51),(144,-.19,3.6,.6)])
offset('Tête',[(1,0,0,0),(8,1,0,-.5),(19,2.3,-6,-2.2),(38,-3,-8.4,-3.5),(48,-2.5,-6.7,-2.4),(58,2,2,2),(64,5.6,6.3,2.6),(78,7.8,9.8,2.43),(87,8.8,6,1.3),(97,9.8,4.4,.15),(111,5.7,8.71,-1.71),(126,2.1,10,-2.6),(133,-.3,9.8,-2.72),(144,-.5,4.51,-1.1)])
for f,x,down in [(1,0,0),(6,0,0),(11,-55,19),(21,-49,7),(36,-51,-20),(46,-45,-18),(50,-33,-9),(55,55,17),(62,62,20),(73,59,24),(87,52,24),(97,51,26),(109,64,16),(119,69,13),(130,67,10),(134,55,9),(138,37,5),(144,38,5)]:
 k3(pb['Regard'],'location',f,beg['Regard'].translation+U*V((-x,0,-down)))
for s in ('R','L'):
 shift=.35 if s=='L' else 0
 prop('Cligner.'+s,[(1,.028),(12,.065),(30,.019),(48,.016),(50,.08),(52+shift,1.),(53+shift,.93),(56+shift,.148),(63,.125),(80,.155),(94,.204),(110,.096),(126,.033),(129,.05),(131+shift,.96),(132+shift,.77),(135,.097),(140,.047),(144,.057)])
 prop('Hausser.'+s,[(1,.03),(17,.08),(37,.27 if s=='L' else .18),(51,.05),(76,.12),(96,.03),(111,.37 if s=='L' else .21),(133,.18),(144,.12)])
 prop('Froncer.'+s,[(1,0),(23,.19),(39,.023),(67,.097),(92,.26),(108,0),(144,0)])
prop('Sourire',[(1,.13),(26,.06),(44,.171),(57,.057),(86,.08),(102,.23),(120,.47),(139,.42),(144,.41)])
prop('Mâchoire',[(1,0),(36,.043),(59,0),(94,.02),(112,.077),(126,.025),(144,0)])
prop('Brise',[(1,.46),(16,.36),(29,.49),(48,.81),(60,.973),(70,.77),(84,.58),(104,.65),(118,.84),(143,.46),(144,.46)])
for j in (3,4,5,6):
 off=j-2;v=.49 if j==3 else .88 if j==4 else .61
 offset('Tresse.%02d'%j,[(1,0,0,0),(14+off,0,.5,-v),(34+off,-1.1*v,.7,1.73*v),(50+off,.25*v,.8,.42*v),(60+off,-1.4*v,-.45,-2.6*v),(71+off,.83*v,-1,.92*v),(93+off,.35*v,-1,-.47*v),(110+off,-.95*v,1.2,1.5*v),(126+off,.18*v,.65,-1.01*v),(144,-.13,0,.12)])
act=rig.animation_data.action
act.name='Astreline V5   ·   Éveil astral   ·   144 images'
act.asset_mark();act.asset_data.catalog_id='37aae1d7-3eeb-5141-9155-b7819204a0ef'
act.asset_data.description='Geste à deux mains, prise droite sur le sceptre, regard et expressions. Pour le rig Astreline V4 avec accessoires.'
S.frame_set(1);update()
