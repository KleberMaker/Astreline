def presentation(finish):
 # Trois instances du même personnage, un seul plateau.
 S.collection.children.unlink(char)
 for j,(xx,ang) in enumerate([(-538,0),(-13,-90),(538,180)]):
  inst=obj('Planche '+str(j),None,studio)
  inst.empty_display_type='PLAIN_AXES';inst.instance_type='COLLECTION';inst.instance_collection=char
  inst.location=W((xx,836,0));inst.rotation_euler.z=rad(ang)
 for o in studio.objects:
  if o.type!='LIGHT':continue
  o.location.x*=1.53
  o.location.y*=1.58
  o.data.size*=1.5
  o.data.energy*=2.38
  o.rotation_euler=(W((0,370,0))-o.location).to_track_quat('-Z','Y').to_euler()
 R.use_persistent_data=False
 S.cycles.adaptive_threshold=.015
 draw('Astreline-V4-Trois-Vues' if finish else 'planche0',0,904,1920 if finish else 814,42 if finish else 6,(0,420,0),1.85,3840 if finish else 1628,'Rendus' if finish else 'Etudes')
if mode.startswith('planche'):presentation(mode=="planche4K")

