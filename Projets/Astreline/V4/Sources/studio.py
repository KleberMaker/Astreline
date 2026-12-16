S.view_settings.exposure=-1.05
wall=next(o for o in studio.objects if o.type=='MESH' and o.name.startswith('Fond'))
bs(wall.data.materials[0]).inputs['Emission Strength'].default_value=1.23
def keylight(ob,p,watts,sz,target=(0,340,15)):
 ob.location=W(p);ob.data.energy=watts;ob.data.size=sz*U
 ob.rotation_euler=(W(target)-ob.location).to_track_quat('-Z','Y').to_euler()
for o0 in studio.objects:
 if o0.type!='LIGHT':continue
 if o0.name.startswith('Grande'):keylight(o0,(-406,-303,672),83,415,(0,246,11))
 if o0.name.startswith('Liser'):keylight(o0,(-390,182,-372),102,260)
 if o0.name.startswith('Argent'):keylight(o0,(539,137,436),28,530)
 if o0.name.startswith('Détour'):keylight(o0,(477,-100,-297),49,532)
 if o0.name.startswith('Oeil'):keylight(o0,(-60,105,562),7,258,(0,120,0))
 if o0.name.startswith('Sol'):keylight(o0,(-322,643,357),17,477,(0,634,41))

wall.scale=(2.65,2.65,1)

