
load(D/'Astreline-V3.blend');optix()
hcoll=bpy.context.view_layer.layer_collection.children[char.name].children[haircol.name]
print('Relu',S.name,head.name,len(head.data.vertices),'coiffure masquée',hcoll.exclude,flush=True)
if mode=='epreuves':
 for j,a in enumerate((0,90,180)):
  capture('final'+str(j),a,887,1774,36,(0,443.5,0 if j!=1 else 27),w=1180)
 capture('final3',38,784,1520,30,(0,370,13),w=1184)
 hcoll.exclude=False;update()
 capture('final4',18,897,1780,36,(0,396,25),w=1550)
if mode=='filaire':
 mod('trace')
 cu=wire()
 capture('fil0',27,693,1784,17,(0,351,26),w=1440)
 capture('fil1',75,241,889,15,(177,375,-56),w=898)
 capture('fil2',15,336,889,15,(0,405,238),w=898)
if mode=='poses':
 for j,f in enumerate((1,19,32)):
  S.frame_set(f);update()
  co=loc(pb['Tête'].matrix@pb['Tête'].bone.matrix_local.inverted()@world((0,385,141)))
  capture('essai'+str(j),0,745,970,18,co,w=808)

