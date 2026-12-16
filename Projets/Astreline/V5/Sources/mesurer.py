def mesure():
 # Test d'appuis et de projection écran, après résolution des contraintes IK.
 ref={};paume=get(spell.objects,'Étoile   /');fo=get(staff.objects,'Contact   /');source=get(staff.objects,'Prise')
 p0=pb['Main.R'].matrix.inverted()@source.matrix_world
 final=[];a=[];b=[];clamps=[];focus=[]
 objs=[o for o in staff.objects if o.type=='MESH' and o.parent==grip]
 bounds=[source.matrix_world.inverted()@o.matrix_world@v.co for o in objs for v in list(o.data.vertices)[::5]]
 bounds=np.array([tuple(v)+(1.,) for v in bounds])
 for f in range(1,N+1):
  S.frame_set(f)
  cam=S.camera
  assert cam.name.startswith('A' if f<=72 else 'B'),(cam.name,f)
  v1=inv(fo.matrix_world.translation)
  dg=bpy.context.evaluated_depsgraph_get()
  proj=cam.calc_matrix_camera(dg,x=2160,y=3840)@cam.matrix_world.inverted()
  def screenpos(v):
   p=proj@v.to_4d()
   return np.array([.5+.5*p.x/p.w,.5+.5*p.y/p.w])
  def edge(area):return float(min(np.min(area),1-np.max(area)))
  if f<=72:
   pts=bounds@np.array(proj@source.matrix_world).T
   pts=.5+.5*pts[:,:2]/pts[:,3,None];a.append((edge(pts),f))
  else:
   x=paume.matrix_world.translation
   b.append((edge(screenpos(x)),f))
  fixes=0;miss=0
  for s in ['.L','.R']:
   p=pb['Pied'+s];ref.setdefault(s,p.matrix.copy())
   fixes=max(fixes,(p.head-ref[s].translation).length)
   for key in ('Main','Pied'):
    miss=max(miss,(pb[key+s].head-pb['IK · '+key+s].head).length)
  m=pb['Main.R'].matrix.inverted()@source.matrix_world
  dist=(p0.translation-m.translation).length
  delta=max((screenpos(pb[n+'.03.L'].tail)[0],n) for n in ('Index','Majeur','Annulaire','Auriculaire','Pouce'))
  if f in (1,9,16,30,42,49,58,59,61,72,73,86,96,109,113,123,136,144):
   print(f,'pointe',unit(inv(fo.matrix_world.translation)),'effet',unit(screenpos(paume.matrix_world.translation)), 'bord D',round(delta[0],3),'poignet',round(1000*miss,4),flush=True)
  clamps.append((delta[0],f,delta[1]))
  final.append((f,fo.matrix_world.translation.z*1000,fixes*1000,miss*1000,dist*1000))
 q=np.array(final)
 print('Plages en mm',q.min(axis=0),q.max(axis=0),'Marges sur le sceptre',min(a),'Gemme',min(b),'Doigts',max(clamps),flush=True)
 np.savetxt(D/'Etudes'/'mesure.csv',q,delimiter=',',header='Image,Pointe_mm,Pied_mm,IK_mm,Prise_mm')
 return q,min(a),min(b),max(clamps)
if mode=='mesure':mesure()
