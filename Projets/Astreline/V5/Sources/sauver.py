if mode.startswith('export'):
 S.frame_set(1);update()
 # Conserver aussi les données statiques pour rejouer l'action sur le rig en T.
 controlled={fc.data_path for layer in act.layers for strip in layer.strips for slot in act.slots if strip.channelbag(slot) for fc in strip.channelbag(slot).fcurves}
 for p in pb:
  if p.name.startswith(('Œil','Cible œil','Mandibule')):continue
  for ch in ('rotation_euler','location'):
   if ch=='location' and p.bone.use_connect:continue
   if p.path_from_id(ch) not in controlled:p.keyframe_insert(data_path=ch,frame=1,group=p.name)
 for k in rig.keys():
  if k.startswith('IK ') or k in ('Moue','Arrondir'):
   rig.keyframe_insert(data_path='["'+k+'"]',frame=1,group='Contrôles')
 act.use_fake_user=True
 act.asset_data.tags.new('Astreline');act.asset_data.tags.new('Invocation')
 with bpy.context.temp_override(id=act):
  bpy.ops.ed.lib_id_load_custom_preview(filepath=str(D/'Etudes'/'visu0119.png'))
 char.name='ASTRELINE   /   V5  —  Invocation'
 char.asset_data.description='Astreline, éveil astral. Costume, accessoires et geste animé sur deux plans.'
 with bpy.context.temp_override(id=char):
  bpy.ops.ed.lib_id_load_custom_preview(filepath=str(D/'Etudes'/'visu0042.png'))
 S.frame_set(1);S.camera=master;update()
 R.image_settings.media_type='VIDEO';R.image_settings.file_format='FFMPEG';R.ffmpeg.format='MPEG4';R.ffmpeg.codec='H264'
 R.ffmpeg.constant_rate_factor='PERC_LOSSLESS';R.ffmpeg.ffmpeg_preset='GOOD';R.ffmpeg.gopsize=24;R.ffmpeg.audio_codec='NONE'
 R.filepath='//Rendus/Astreline-V5-Invocation-4K.mp4';R.use_file_extension=True;R.use_sequencer=False
 S.sync_mode='FRAME_DROP';S.render.use_lock_interface=True
 S.eevee.taa_render_samples=16
 # Le lancement sur machine locale ne requiert ni addon, ni script externe.
 notes=get(bpy.data.texts,'Astreline')
 notes.name='Astreline V5  |  Lecture et animation'
 notes.from_string("""ASTRELINE   /   ÉVEIL ASTRAL

6 secondes, 24 images par seconde, 2 160 × 3 840. Les marqueurs de caméra A et B coupent entre 72 et 73.
Images 1 à 72    |   Astreline prend appui, soulève le sceptre, puis le repose.
Images 73 à 144  |   Le cristal se forme pendant qu’elle ouvre la main. Le regard quitte la gemme sur le dernier temps.

Utiliser Espace pour lire la prise et le pavé numérique 0 pour basculer en vue caméra. Les deux caméras sont animées dans la collection STUDIO.
La vue solide sert au travail du geste. Utiliser le rendu EEVEE pour voir l’éclairage, les matières et les filaments. Le halo utilise la passe Émission du compositeur.
Le rig comporte les deux cibles « IK · Main », les pôles de coude, le regard, les doigts, la tresse, les expressions et le réglage de la brise sur la traîne. Les pieds restent sur leurs cibles. Les pans ne dépendent pas d’un cache de simulation.
Dans la collection 10, le pivot de prise maintient l’astrolabe dans la main droite. « Étoile / élévation » suit la paume gauche. Le cristal, la couronne et les étincelles ont des courbes indépendantes. Les intensités lumineuses sont animées dans les matériaux et dans les données des lampes.
L’action du rig peut être utilisée sur Astreline V4 avec ses accessoires. Les animations de lumière, de particules et de caméra restent dans la scène V5.
Aucune piste sonore.
""")
 bpy.ops.object.select_all(action='DESELECT');rig.select_set(True);bpy.context.view_layer.objects.active=rig
 for sc in bpy.data.screens:
  for a in sc.areas:
   if a.type=='VIEW_3D':
    sp=a.spaces.active;sp.camera=master;sp.use_local_camera=False
    sp.region_3d.view_perspective='CAMERA';sp.region_3d.view_camera_zoom=9
    sp.region_3d.view_camera_offset=(0,0)
    sp.overlay.show_overlays=False;sp.shading.color_type='VERTEX';sp.shading.type='SOLID'
    sp.shading.show_cavity=False
   if a.type=='DOPESHEET_EDITOR':a.spaces.active.show_markers=True
 for o in spell.objects:
  if o.type=='MESH' and o.data.materials and 'Pigment' not in o.data.color_attributes:
   me=o.data;att=me.color_attributes.new(name='Pigment',type='BYTE_COLOR',domain='CORNER')
   att.data.foreach_set('color',np.array([tuple(me.materials[f.material_index].diffuse_color) for f in me.polygons for i in f.vertices],'f').ravel())
   me.color_attributes.active_color_index=0
 bpy.ops.wm.save_as_mainfile(filepath=str(project),compress=True,check_existing=False)
 path=D.parents[2]/'assets/Animations/Personnages/Astreline'
 path.mkdir(exist_ok=True,parents=True)
 bpy.data.libraries.write(str(path/'Astreline-Invocation-Action.blend'),{act},fake_user=True,compress=True)
 print('SCÈNE',project,'action',act.name,act.frame_range[:],flush=True)
