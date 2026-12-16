def hero():
 reset()
 for pr in rig.keys():
  if pr.startswith('IK '):rig[pr]=1.
 pointbone('Bassin',(2,381,9));xyz('Bassin',0,-3,3);xyz('Lombaires',0,2,-3)
 xyz('Colonne',1,5,0);xyz('Thorax',-.8,1,1.3);xyz('Cou',-1,-3,-1.7);xyz('Tête',-2,-6.8,2.3)
 pointbone("Regard",(-25,93,247))
 xyz('Clavicule.R',-3,0,2);xyz('Clavicule.L',-2,0,-1)
 update()
 pointbone('IK · Main.R',(-188,252,93),(-20,-4,36),(-.81,.59,-.02))
 pointbone('Pôle · Coude.R',(-150,362,-130))
 pointbone('IK · Main.L',(161,319,56),(32,18,21),(.14,.6,-1))
 pointbone('Pôle · Coude.L',(193,354,-143))
 pointbone('IK · Pied.R',(-77,791,32),(-2,36,59.97))
 pointbone('Pôle · Genou.R',(-82,575,179))
 pointbone('IK · Pied.L',(59,791,-19),(22,36,55.82))
 pointbone('Pôle · Genou.L',(84,575,161))
 for j in range(5):
  for k in range(3):
   xyz(digitbone(j,k,-1),-[[31,74,55],[33,72,61],[37,75,60],[42,72,54],[18,10,14]][j][k],0,([1,0,-2,-4,18][j] if k==0 else (21 if j==4 else 0)))
   xyz(digitbone(j,k,1),-[[12,34,14],[16,27,12],[18,26,17],[13,37,22],[8,14,9]][j][k],0,[-13,-4,5,16,-16][j] if not k else 0)
 rig["Brise"]=.91;rig['Sourire']=.13;rig['Cligner.R']=.034;rig['Cligner.L']=.029
 update()
 # Opposition des pouces dans le référentiel de chaque paume
 for s in (-1,1):
  hand=pb['Main'+side(s)]
  mp=hand.matrix@hand.bone.matrix_local.inverted()
  dest=[(258,207.1,10.65),(267,218,21),(279,228,22),(292,229,17)] if s<0 else [(258,207.1,10.65),(267,214,24),(279,223,31),(290,230,35)]
  for i in range(3):
   thumb=pb[digitbone(4,i,s)]
   thumb.matrix_basis=Matrix.Identity(4);update()
   pos=lambda p:mp@W((s*p[0],p[1],p[2]))
   yaw=(thumb.tail-thumb.head).rotation_difference(pos(dest[i+1])-pos(dest[i]))
   q=(yaw@thumb.matrix.to_quaternion()).to_matrix().to_4x4()
   q.translation=thumb.head;thumb.matrix=q;update()
def inhand(s,q):
 p=pb['Main'+side(s)]
 return inv(p.matrix@p.bone.matrix_local.inverted()@W(q))
posed=mode.startswith(('art','hero','export','main','port'))
if posed:
 hero();grip=inhand(-1,(-286,220,4.7));lft=inhand(1,(290,225,6))
 print('Mains',grip,lft,flush=True)
 for s in [-1,1]:
  print('Appui',s,inv(pb['Pied'+side(s)].head),inv(pb['Main'+side(s)].head))
  for j in (0,4):print([tuple(round(f,1) for f in inv(pb[digitbone(j,k,s)].tail)) for k in (0,1,2)])

