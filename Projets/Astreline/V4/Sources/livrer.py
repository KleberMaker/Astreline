# Présentation et publication des deux variantes : le tableau et l'asset en T.
S.name='Astreline V4  /  L’appel de l’éther'
char.name='ASTRELINE   /   V4  —  Astronome'
if char.asset_data is None:char.asset_mark()
char.asset_data.catalog_id='7b5f2f96-db97-56f5-a12b-0df463250135'
char.asset_data.description='Astreline en costume. Squelette FK et IK, dix expressions, tresse articulée et contrôle Brise.'
for s in ('Magicienne','Costume','Animation','Fantaisie'):
 if not char.asset_data.tags.get(s):char.asset_data.tags.new(s)
def vignette(item):
 with bpy.context.temp_override(id=item):
  bpy.ops.ed.lib_id_load_custom_preview(filepath=str(D/'Etudes/artD0.png'))
vignette(char)
# Couleurs du costume dans la vue solide. Conserver les pigments du visage de la V3.
for ob in list(costume.all_objects)+list(props.all_objects)+list(hands.objects)+[bod]:
 if ob.type!='MESH' or not len(ob.data.materials):continue
 me=ob.data
 ca=me.color_attributes.get('Pigment')
 if ca is None:ca=me.color_attributes.new(name='Pigment',type='BYTE_COLOR',domain='CORNER' if len(me.materials)>1 else 'POINT')
 cols=np.array([tuple(m.diffuse_color) for m in me.materials],'f')
 if ca.domain=='CORNER':
  indices=np.empty(len(me.polygons),dtype='i');me.polygons.foreach_get('material_index',indices)
  count=np.empty(len(me.polygons),dtype='i');me.polygons.foreach_get('loop_total',count)
  arr=np.repeat(cols[indices],count,axis=0)
 elif len(cols)==1:arr=np.tile(cols[0],(len(me.vertices),1))
 else:
  arr=np.tile(cols[0],(len(me.vertices),1))
  for f in me.polygons:arr[list(f.vertices)]=cols[f.material_index]
 ca.data.foreach_set('color',arr.ravel());me.color_attributes.active_color_index=me.color_attributes.find('Pigment')
def view4(a):
 bpy.ops.object.select_all(action='DESELECT')
 bpy.context.view_layer.objects.active=rig;rig.hide_set(False);rig.select_set(True)
 for screen in bpy.data.screens:
  for ar in screen.areas:
   if ar.type!='VIEW_3D':continue
   sp=ar.spaces.active
   sp.shading.type='SOLID';sp.shading.color_type='VERTEX';sp.shading.light='STUDIO'
   sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD';sp.shading.curvature_ridge_factor=.45;sp.shading.curvature_valley_factor=.45
   sp.overlay.show_overlays=False;sp.overlay.show_floor=False;sp.overlay.show_axis_x=False;sp.overlay.show_axis_y=False;sp.overlay.show_extras=False;sp.overlay.show_relationship_lines=False
   sp.clip_start=.001;sp.clip_end=75
   r=sp.region_3d;r.view_location=W((0,421,13)) if a else W((-8,424,32))
   r.view_distance=2.25 if a else 2.13
   r.view_rotation=V((0,1,-.03)).to_track_quat('-Z','Y') if a else V((.269,1,-.03)).to_track_quat('-Z','Y')
   r.view_perspective='ORTHO'
def savefile(p):
 print('Sauvegarde',p,len(char.all_objects),len(head.data.polygons),'faces',flush=True)
 assert not any([o.library for o in char.all_objects])
 assert len(head.data.shape_keys.key_blocks)==11
 bpy.ops.wm.save_as_mainfile(filepath=str(p),compress=True,check_existing=False)
notes=next(t for t in bpy.data.texts if 'Astreline' in t.name)
notes.name='Astreline V4  |  Costume et commandes'
common="""ASTRELINE    /    L’APPEL DE L’ÉTHER

Le personnage conserve le visage, les paupières, les oreilles et les commandes de la V3. Les objets de la collection 09 sont classés par pièce de costume. Les matières de la tenue et des cristaux sont procédurales.
Sélectionner le rig et afficher les superpositions avec Maj + Alt + Z pour voir les contrôleurs. La propriété « Brise » soulève la traîne, de 0 au repos à 1 en plein mouvement. Pour une pose extrême, vérifier le passage des jambes et des bras sous le vêtement. Les pans suivent le squelette et leur clé de forme, sans simulation de tissu.
La collection 10 regroupe le sceptre et les volutes. Les pivots « Prise » et « Point d’émission » suivent les os des mains. Le halo utilise la passe d’émission dans le compositeur de la scène de rendu.
La pose « Astreline V4   ·   Appel de l’éther » est conservée comme action indépendante à une seule image. L’armature reste libre à l’ouverture.
 
"""+notes.as_string().split('SCÈNE DE TRAVAIL')[0]
# Conserver la pose hors de la timeline pour rendre les manipulations ultérieures libres.
for p in pb:
 if p.name.startswith(('Œil','Cible œil','Mandibule')):continue
 p.keyframe_insert(data_path='rotation_euler',frame=1,group=p.name)
 if not p.bone.use_connect:p.keyframe_insert(data_path='location',frame=1,group=p.name)
for prop in rig.keys():
 if prop.startswith(('IK ','Cligner','Hausser','Froncer')) or prop in ('Mâchoire','Moue','Arrondir','Sourire','Brise'):
  rig.keyframe_insert(data_path='["'+prop+'"]',frame=1,group='Contrôles')
act=rig.animation_data.action;act.name='Astreline V4   ·   Appel de l’éther';act.use_fake_user=True
act.asset_mark();act.asset_data.catalog_id='37aae1d7-3eeb-5141-9155-b7819204a0ef';act.asset_data.description='Pose de présentation avec le sceptre, les doigts repliés et la traîne soulevée.'
vignette(act)
rig.animation_data.action=None
S.frame_start=1;S.frame_end=250;S.frame_set(1);update()
assert abs(rig['Brise']-.91)<.001
assert (inv(pb['Main.R'].head)-V((-188,252,93))).length<.1
draw('préparer',-15,895,3840,80,(-10,428,37),1.6,2560,lens=104)
S.camera.name='01   Appel de l’éther  ·  2 sur 3'
R.filepath='//Rendus/Astreline-V4-4K.png';R.image_settings.color_depth='8';R.image_settings.compression=28
S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.012
S.cycles.adaptive_min_samples=9;R.use_persistent_data=False
notes.from_string(common+"""
SCÈNE DE RENDU
La caméra 01 cadre le personnage en pied au format de l’illustration d’origine. F12 lance le rendu Cycles en 2 560 × 3 840. Les autres caméras sont les repères hérités de la V3.
""")
view4(False)
bpy.data.orphans_purge(do_recursive=True)
savefile(file2)
# Fichier de personnage indépendant.
reset();rig['Brise']=0.;S.frame_set(1);update()
props.hide_viewport=True;props.hide_render=True
S.camera=None
S.compositing_node_group=None
for ob in list(studio.objects):bpy.data.objects.remove(ob,do_unlink=True)
bpy.data.collections.remove(studio)
S.name='Astreline V4   /   Bibliothèque';R.filepath='//'
S.world.name='Environnement neutre'
S.world.node_tree.nodes.get('Background').inputs[0].default_value=(.24,.24,.24,1)
notes.from_string(common+"""
PERSONNAGE EN T
La collection 10 est désactivée dans la vue et au rendu. Réactiver ses icônes écran et caméra pour utiliser le sceptre et la magie après la mise en pose. Dans l’éditeur d’actions, attribuer l’action de présentation au rig pour retrouver la prise du sceptre.
""")
view4(True)
bpy.data.orphans_purge(do_recursive=True)
savefile(file1)
print('EXPORT OK',flush=True)
