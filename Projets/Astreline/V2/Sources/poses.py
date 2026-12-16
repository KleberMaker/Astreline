# Poses de contrôle en espace personnage. Les données persistent sans script.
def reset():
 for p in pb:p.matrix_basis=Matrix.Identity(4)
 for keyname in list(rig.keys()):
  if keyname in ('Sourire','Mâchoire','Moue','Arrondir') or keyname.startswith(('IK ','Cligner','Froncer','Hausser')):rig[keyname]=0.
 update()
def pointbone(n,q,direction=None,up=(0,0,1)):
 p=pb[n];matr=p.matrix.copy()
 if direction:
  y=(W(direction)-W((0,0,0))).normalized();x=y.cross(V(up)).normalized();z=x.cross(y).normalized()
  matr=Matrix([x,y,z]).transposed().to_4x4()
 matr.translation=W(q);p.matrix=matr;update()
def xyz(n,x,y,z):pb[n].rotation_euler=tuple(map(rad,(x,y,z)))
def gesto():
 reset()
 for pr,*_ in iklist:rig[pr]=1.
 pointbone('Bassin',(12,382,10))
 xyz('Bassin',0,-4,4);xyz('Lombaires',0,2,-3);xyz('Colonne',1,5,-2)
 xyz('Thorax',-1,4,0);xyz('Cou',-1,3,-3);xyz('Tête',3,6,6)
 xyz('Clavicule.R',-5,0,4);xyz('Clavicule.L',-2,0,-1)
 update()
 pointbone('IK · Main.L',(201,266,68),(35,-10,17),(.46,.79,-.67))
 pointbone('Pôle · Coude.L',(171,377,-135))
 pointbone('IK · Main.R',(-54,312,51),(18,31,4),(-.78,-1,.13))
 pointbone('Pôle · Coude.R',(-218,293,-87))
 pointbone('IK · Pied.L',(50,791,-5),(9,36,60))
 pointbone('Pôle · Genou.L',(67,561,190))
 pointbone('IK · Pied.R',(-58,781.9,37),(-23,46,53))
 pointbone('Pôle · Genou.R',(-90,576,195))
 for s in [-1,1]:
  for j in range(5):
   for k in range(3):
    off=[-9,-3,3,11,-11][j] if k==0 else 0
    strength=[10,18,16,24,7][j] if s>0 else [5,7,9,13,5][j]
    xyz(digitbone(j,k,s),-strength*[.16,.83,.62][k],0,s*off*(1 if s>0 else .44))
 xyz(trbone(1),0,-2,-4);xyz(trbone(3),0,1,6);xyz(trbone(5),-3,-2,4)
 rig['Sourire']=.68;rig['Hausser.L']=.28;rig['Cligner.R']=.073;rig['Cligner.L']=.061
 update()
def facepose():
 reset();rig['Sourire']=.77;rig['Mâchoire']=.62;rig['Hausser.L']=.5;rig['Cligner.R']=1.;rig['Cligner.L']=.1;update()
def closelids():
 reset();rig['Cligner.R']=1.;rig['Cligner.L']=1.;update()
def infoik():
 for prop,first,seg,last,target,pole in iklist:
  print(prop, 'cible', list(round(e,1) for e in inv(pb[target].head)), 'extrémité',list(round(e,1) for e in inv(pb[seg].tail)), 'coude / genou',list(round(e,1) for e in inv(pb[seg].head)), 'écart mm',round(1000*(pb[seg].tail-pb[target].head).length,3),flush=True)

