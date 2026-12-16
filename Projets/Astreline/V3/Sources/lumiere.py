
S.view_settings.exposure=-1.36
wall=next(o for o in studio.objects if o.type=='MESH' and o.name.startswith('Fond'))
wall.visible_diffuse=False;wall.visible_glossy=False
S.world.node_tree.nodes.get('Background').inputs[1].default_value=.19
for ob in studio.objects:
 if ob.type=='LIGHT':
  m=ob.data
  if ob.name.startswith('Liser'):
   m.energy=40;ob.location=W((-390,-150,-361))
  if ob.name.startswith('Détour'):m.energy=37
  if ob.name.startswith('Grande'):
   m.energy=51;m.size=344*U;ob.location=W((-125,-251,544))
  if ob.name.startswith('Argent'):
   m.energy=24;m.size=477*U;ob.location=W((496,108,311))
  if ob.name.startswith('Oeil'):
   m.energy=5
  if ob.name.startswith('Sol'):m.energy=6
  ob.rotation_euler=(world((0,331,100))-ob.location).to_track_quat('-Z','Y').to_euler()


bs(wall.data.materials[0]).inputs['Emission Strength'].default_value=1.68

