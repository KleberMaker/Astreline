mod('lumiere')
haircol.hide_render=True
if mode.startswith('oreille'):
 for j,a in enumerate((90,135,32,175)):capture(mode+str(j),a,244,545,7,(174,373,-64),w=565)
if mode.startswith('controle'):
 for j,a in enumerate((0,90,35,180)):
  capture(mode+str(j),a,805,825,8,(0,405,21),w=630)
if mode.startswith('face'):
 for j,a in enumerate((0,90,32)):
  capture(mode+str(j),a,683,847,8,(0,347,22),w=745)


if mode.startswith("bouche"):
 for j,a in enumerate((0,90,35,-14)):
  capture(mode+str(j),a,250,560,7,(0,467,246),elev=-21 if j==3 else 0,w=600)


def shapecheck():
 for k in head.data.shape_keys.key_blocks[1:]:
  tri=BVHTree.FromPolygons([loc(pt.co) for pt in k.data],G3)
  bad=[(i,j) for i,j in tri.overlap(tri) if i<j and not set(G3[i])&set(G3[j])]
  print('Clé',k.name,len(bad),[(tag[G3[i][0]],tuple(round(x) for x in P3[G3[i][0]])) for i,j in bad[:3]],flush=True)
if mode.startswith("expr"):
 shapecheck()
 rig.animation_data.action=None
 for j,(bl,m,sm,o) in enumerate([(0,0,0,0),(1,0,0,0),(.05,.52,.81,0),(0,.3,0,.98)]):
  for s in [-1,1]:rig['Cligner'+side(s)]=bl
  rig['Mâchoire']=m;rig['Sourire']=sm;rig['Arrondir']=o;update()
  print("Test",j,head.data.shape_keys.key_blocks['Cligner.R'].value)
  capture(mode+str(j),0 if j!=3 else 37,469,740,9,(0,406,198),w=776)
if mode.startswith('exact'):
 for j,a in enumerate((0,90,35,180)):
  capture(mode+str(j),a,887,887,10,(0,443.5,0 if j!=1 else 12),w=590)



if mode=='profils':
 for a in [0,.38,.76,1.04,1.25,1.43,1.54]:
  print(a,[tuple(round(v) for v in section(z,a)) for z in range(510,710,10)])

if mode.startswith(('trace','terre','filaire')):mod('trace')
if mode.startswith('portrait'):
 capture(mode+'0',0,671,1310,21,(0,344,18),w=1020)
 haircol.hide_render=False
 capture(mode+'1',25,853,1024,14,(0,376,30),w=865)

if mode.startswith("yeux"):
 for j,a in enumerate((90,58,0)):
  capture(mode+str(j),a,140,534,10,(98,324,169),w=732)

if mode=='export':mod('livrer')
if mode=='retouche':
 S.frame_set(32);update()
 co=loc(pb['Tête'].matrix@pb['Tête'].bone.matrix_local.inverted()@world((0,385,141)))
 capture('souriant',0,702,970,18,co,w=808)
 S.frame_set(1);update()
 capture('profilFin',90,715,875,14,(0,357,16),w=752)

