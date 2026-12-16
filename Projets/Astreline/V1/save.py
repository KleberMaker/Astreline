# Édition au moyen de groupes et de propriétés animables. Aucun accès à une ressource externe.
bpy.context.preferences.filepaths.save_version=0
bpy.context.view_layer.update()
def ctrl(n,c,p,typ='PLAIN_AXES',sz=.045):
 z=bpy.data.objects.new(n,None);c.objects.link(z);z.location=world(p);z.empty_display_type=typ;z.empty_display_size=sz;return z
def parent(o,p):
 o.parent=p;o.matrix_parent_inverse=p.matrix_world.inverted()
master=ctrl('ASTRELINE | Lumières',model,(512,1460,0),'CIRCLE',.21);master.rotation_euler.x=0.
ctrls=[]
for c,pt,n in [(staff,(197,421,232),'Prise du sceptre'),(pouch,(434,583,123),'Sacoche'),(phial,(530,516,114),'Flacon'),(fx,(893,648,72),'Volutes')]:
 old=list(c.objects);p=ctrl(n+' | Pivot',c,pt)
 bpy.context.view_layer.update()
 for o in old:parent(o,p)
 ctrls.append(p)
bpy.context.view_layer.update()
for c in model.children:
 for o in c.objects:
  if not o.parent:parent(o,master)
for k,desc in [('Prisme','Cristal du sceptre et lumière réfléchie'),('Bijoux','Gemmes serties, lanterne, pendants et reflets'),('Sort','Volutes, étincelles et lumière de la main')]:
 master[k]=1.;master.id_properties_ui(k).update(min=0.,max=8.,soft_max=3.,default=1.,description=desc,precision=2)
def control(block,field,k):
 value=getattr(block,field);fc=block.driver_add(field);dr=fc.driver;dr.type='SCRIPTED';q=dr.variables.new();q.name='lueur';q.type='SINGLE_PROP';q.targets[0].id=master;q.targets[0].data_path='["'+k+'"]';dr.expression='lueur * '+str(round(value,7))
for m in prism.data.materials:control(sh(m).inputs['Emission Strength'],'default_value','Prisme')
for o in model.all_objects:
 if o.type=='LIGHT':control(o.data,'energy',('Sort' if o in list(fx.objects) else ('Prisme' if o in list(staff.objects) else 'Bijoux')))
# Les étincelles de la main et les pierres du costume se règlent indépendamment
sourcefx={}
for o in fx.objects:
 if o.type not in {'MESH','CURVE'}:continue
 for j,m in enumerate(o.data.materials):
  if m not in sourcefx:
   cm=m.copy();cm.name='Sort  •  '+m.name.split('•')[-1].strip();sourcefx[m]=cm;control(sh(cm).inputs['Emission Strength'],'default_value','Sort')
  o.data.materials[j]=sourcefx[m]
for m in [aqua,seag,ice,deep,glow]:control(sh(m).inputs['Emission Strength'],'default_value','Bijoux')
# Origines locales des pièces sans déplacer la sculpture
for ob in list(model.all_objects):
 if ob.type not in ('MESH','CURVE') or ob.data.users>1:continue
 c=sum((Vector(x) for x in ob.bound_box),Vector())/8
 if c.length>0 and c.length<4:
  ob.data.transform(Matrix.Translation(-c));ob.location+=c
S.render.resolution_x=2560;S.render.resolution_y=3840;S.render.resolution_percentage=100;S.render.filepath='//Rendus/Astreline.png'
S.render.image_settings.color_depth='8';S.cycles.samples=48;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.016
S.unit_settings.system='METRIC';S.unit_settings.length_unit='METERS';S.camera=hero
model.asset_mark();model.asset_data.catalog_id='7b5f2f96-db97-56f5-a12b-0df463250135'
model.asset_data.description='Astreline en pied, pose fixe. Sceptre, bijoux en cristal et magie réglables sur l’objet ASTRELINE | Lumières.'
for tag in ['Magicienne','Fantasy','Personnage','Cristal','Pose fixe']:model.asset_data.tags.new(tag)
with bpy.context.temp_override(id=model):
 try:bpy.ops.ed.lib_id_load_custom_preview(filepath=str(D/'Etudes/eclat2.png'))
 except Exception as err:print('Aperçu',err)
helptext=bpy.data.texts.new('Astreline  |  Guide')
helptext.write("""ASTRELINE    /    La clef d’azur

Sélectionner « ASTRELINE | Lumières » puis ouvrir Propriétés de l’objet > Propriétés personnalisées.
Prisme module le cristal flottant et sa lumière sur le bronze.
Bijoux agit sur les pierres, les boucles et la lanterne.
Sort règle les rubans de lumière et le reflet sur la paume.
Les trois valeurs valent 1 par défaut. Elles acceptent des images clés.

F12 lance le rendu Cycles, avec la diffusion de la passe Émission dans le compositeur. La vue solide sert à éditer les volumes.
Le personnage est en pose fixe. Le sceptre, la sacoche, la fiole et les volutes ont chacun un pivot. La scène ne contient pas de squelette.
Pour réutiliser le personnage, ajouter la collection ASTRELINE dans un fichier vierge. Le studio est séparé. La diffusion dans le compositeur appartient à la scène de présentation.
""")
helptext.use_fake_user=True
for o in bpy.context.selected_objects:o.select_set(False)
bpy.context.view_layer.objects.active=master;master.select_set(True)
bpy.context.view_layer.update()
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':
  vs=a.spaces.active;vs.overlay.show_overlays=False;vs.shading.type='SOLID';vs.shading.light='STUDIO';vs.shading.color_type='MATERIAL';vs.shading.show_cavity=True;vs.shading.cavity_type='WORLD';vs.shading.curvature_ridge_factor=1.2;vs.clip_start=.004;vs.clip_end=160
  reg=vs.region_3d;reg.view_rotation=hero.rotation_euler.to_quaternion();reg.view_distance=2.16;reg.view_location=Vector(world((512,765,0)));reg.view_perspective='CAMERA';reg.view_camera_zoom=5
 if a.type=='PROPERTIES':a.spaces.active.context='OBJECT'
floor.hide_set(True);floor.hide_select=True
# Une collection indépendante, puis la scène complète
ad=ROOT/'assets/Modeles/Personnages/Astreline/Astreline-Asset.blend'
print('CHECK',ROOT,ad,len(model.all_objects),'OBJ',len(bpy.data.materials),'MAT',sum(len(o.data.vertices) for o in model.all_objects if o.type=='MESH'),'VERT',flush=True)
bpy.ops.wm.save_as_mainfile(filepath=str(D/'Astreline.blend'),compress=True)
for o in list(studio.objects):bpy.data.objects.remove(o,do_unlink=True)
bpy.data.collections.remove(studio)
S.camera=None;S.compositing_node_group=None
S.name='Astreline   /   Personnage'
S.render.filepath='//'
for a in bpy.context.screen.areas:
 if a.type=='VIEW_3D':a.spaces.active.region_3d.view_perspective='ORTHO'
bpy.ops.wm.save_as_mainfile(filepath=str(ad),compress=True)

