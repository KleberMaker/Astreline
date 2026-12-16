# Démonstration du rig, réservée à la scène de travail.
S.frame_start=1;S.frame_end=72;R.fps=24
for f,n in [(1,'REPOS   •   T'),(19,'CLIGNEMENT'),(32,'GESTE'),(44,'APPUI'),(72,'REPOS   •   T')]:
 S.timeline_markers.new(n,frame=f)
def animframe(f):
 for p in pb:
  if p.name=='Mandibule':continue
  if p.name.startswith(('Œil','Cible œil')):continue
  if not p.lock_location[0]:p.keyframe_insert(data_path='location',frame=f,group=p.name)
  if p.bone.use_deform or p.name.startswith(('Racine','IK ·')):p.keyframe_insert(data_path='rotation_euler',frame=f,group=p.name)
 for k in ('Sourire','Hausser.L','Cligner.R','Cligner.L'):
  rig.keyframe_insert(data_path='["'+k+'"]',frame=f,group='Expressions')
reset()
for pr,*_ in iklist:rig[pr]=1.
update()
animframe(1);animframe(72)
gesto();animframe(32)
xyz('Tête',2,9,5);xyz(trbone(5),-1,-1,2);rig['Sourire']=.86;animframe(44)
for s in [-1,1]:
 for f,bl in [(15,.045),(18,.97),(19,1.),(23,.06)]:
  k='Cligner'+side(s);rig[k]=bl;rig.keyframe_insert(data_path='["'+k+'"]',frame=f,group='Expressions')
act=rig.animation_data.action;act.name='Astreline   ·   De la pose en T au geste'
S.frame_set(1);update()

