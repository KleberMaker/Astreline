
scenefile=D/'Astreline-V3.blend'
assetfile=ROOT/'assets'/'Modeles'/'Personnages'/'Astreline'/'Revisions'/'V3'/'Astreline-V3-Asset.blend'
S.name='Astreline V3  /  Étude du visage'
char.name='ASTRELINE   /   V3  —  Personnage'
if char.asset_data is None:char.asset_mark()
char.asset_data.catalog_id='7b5f2f96-db97-56f5-a12b-0df463250135'
char.asset_data.description='Astreline en T. Tête en quadrilatères, oreilles intégrées, dix commandes faciales et tresse articulée.'
for s in ('Visage','Expressions','Quads'):
 if not char.asset_data.tags.get(s):char.asset_data.tags.new(s)
with bpy.context.temp_override(id=char):
 bpy.ops.ed.lib_id_load_custom_preview(filepath=str(D/'Etudes'/'portraitI1.png'))
for ob in list(eyescol.objects)+list(facecol.objects):
 if ob.type!='MESH':continue
 data=ob.data
 if 'Pigment' not in data.color_attributes:
  ca=data.color_attributes.new(name='Pigment',type='FLOAT_COLOR',domain='POINT')
  col=data.materials[0].diffuse_color
  ca.data.foreach_set('color',np.tile(np.array(tuple(col),'f'),len(data.vertices)))
 data.color_attributes.active_color_index=0
# Les lignes de repère du dossier technique sont accessibles comme sélections de sommets.
head['Maillage']='Une seule surface pour le visage, les paupières, les narines, les lèvres, les oreilles et le cou.'
head['Cage']='18 564 quadrilatères, subdivision modifiable.'
head['Expressions']='Armature > Propriétés personnalisées'
def grp(name,indices):
 vgr=head.vertex_groups.new(name='Sélection • '+name)
 vgr.add(list(indices),1,'REPLACE')
grp('Nez',[i for i,p in enumerate(P3) if p.z>205 and 320<p.y<451 and abs(p.x)<46])
grp('Ligne des lèvres',liploops[13])
for s in [-1,1]:
 grp('Bord palpébral'+side(s),eyeloops[s][3])
 grp('Attache oreille'+side(s),contour('Pavillon'+side(s),s))
hcoll=bpy.context.view_layer.layer_collection.children[char.name].children[haircol.name]
haircol.hide_render=False;haircol.hide_viewport=False
hcoll.exclude=True
S.frame_set(1);update()
bpy.ops.object.select_all(action='DESELECT')
head.select_set(True);bpy.context.view_layer.objects.active=head
for i,ang in [(4,0),(5,90),(6,32),(7,180)]:
 ca=next(o for o in studio.objects if o.type=='CAMERA' and o.name.startswith('%02d'%i))
 a=rad(ang);aim=V((sin(a),-cos(a),0))
 ca.location=world((0,374,19))+aim*1.72;ca.rotation_euler=(-aim).to_track_quat('-Z','Y').to_euler()
 ca.data.ortho_scale=795*F*U
 if i==4:S.camera=ca
R.filepath='//Rendus/Astreline-V3-'
R.resolution_x=1728;R.resolution_y=2160;R.resolution_percentage=100
S.cycles.samples=64;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.016
R.use_persistent_data=False
def view(ha):
 for screen in bpy.data.screens:
  for a in screen.areas:
   if a.type!='VIEW_3D':continue
   sp=a.spaces.active
   sp.shading.type='SOLID';sp.shading.color_type='VERTEX';sp.shading.light='STUDIO'
   sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD';sp.shading.curvature_ridge_factor=.45;sp.shading.curvature_valley_factor=.45
   sp.overlay.show_overlays=False;sp.overlay.show_floor=False;sp.overlay.show_axis_x=False;sp.overlay.show_axis_y=False;sp.overlay.show_extras=False;sp.overlay.show_relationship_lines=False
   sp.clip_start=.001;sp.clip_end=75
   r=sp.region_3d;r.view_location=world((0,370,19)) if not ha else world((0,368,8))
   r.view_distance=.51 if not ha else .65
   r.view_rotation=V((-.24,1,-.006)).to_track_quat('-Z','Y')
   r.view_perspective='ORTHO'
view(False)
notes=next(t for t in bpy.data.texts if 'Astreline' in t.name)
notes.name='Astreline V3  |  Visage et commandes'
orig_note=notes.as_string()
common="""ASTRELINE    /    VISAGE V3

La tête de la V3 utilise une surface continue en quadrilatères. Les pavillons, les lobes et les plis de l'oreille font partie du maillage de la tête. La dentition, la langue, les yeux, les cils et les sourcils restent indépendants pour l'animation.
Les quatre bords ouverts se trouvent à la base du cou, à l'intérieur de la bouche et sous les paupières. La surface est conçue pour la déformation et le rendu.
La subdivision reste modifiable. En mode Édition, utiliser les groupes « Sélection » pour isoler les pavillons, leurs attaches, les lèvres, le nez et les orbites.
Dans la vue 3D, Maj + Alt + Z affiche les superpositions. Pour voir la peau et les yeux sous leur éclairage de studio, choisir la vue rendue ou F12 dans la scène de travail.

"""+orig_note.split('COMMANDES')[-1].split('SCÈNE DE TRAVAIL')[0].strip()
notes.from_string(common+"""

SCÈNE DE TRAVAIL
Le personnage est présenté sans les cheveux pour faciliter le travail sur les oreilles. Dans la collection ASTRELINE, cocher « 04   Coiffure » pour les réafficher. Le rendu suit ce réglage.
Les caméras 04 à 07 cadrent le visage de face, de profil, de trois quarts et de dos.
L'animation de la V2 reste disponible. L'image 1 est la pose de repos, le personnage cligne des yeux à 19 et sourit à 32 et 44. Pour des expressions libres sans images clés, ouvrir le fichier d'asset.
""")
def savefile(p):
 print('Sauvegarde',p,len(char.all_objects),len(head.data.polygons),'faces',flush=True)
 assert not any([o.library for o in char.all_objects])
 assert len(head.data.shape_keys.key_blocks)==11
 bpy.ops.wm.save_as_mainfile(filepath=str(p),compress=True,check_existing=False)
savefile(scenefile)
# Copie de bibliothèque. Le studio, les repères et la prise de démonstration restent dans la scène.
hcoll.exclude=False
S.frame_set(1);update()
ac=rig.animation_data.action;rig.animation_data.action=None
bpy.data.actions.remove(ac)
for p in pb:p.matrix_basis=Matrix.Identity(4)
for name in list(rig.keys()):
 if name in ('Sourire','Mâchoire','Moue','Arrondir') or name.startswith(('IK ','Cligner','Froncer','Hausser')):rig[name]=0.
S.timeline_markers.clear()
S.frame_end=250;S.frame_set(1);update()
S.camera=None
for ob in list(studio.objects):bpy.data.objects.remove(ob,do_unlink=True)
bpy.data.collections.remove(studio)
S.name='Astreline V3   /   Bibliothèque';R.filepath='//'
S.world.name='Environnement neutre'
S.world.node_tree.nodes.get('Background').inputs[0].default_value=(.24,.24,.24,1)
notes.from_string(common+'\n\nBIBLIOTHÈQUE\nPersonnage au repos en FK. La collection inclut la coiffure et les commandes de la V2. La scène de travail séparée contient le studio et une prise animée.\n')
view(True)
bpy.data.orphans_purge(do_recursive=True)
savefile(assetfile)
print('EXPORT OK',flush=True)

