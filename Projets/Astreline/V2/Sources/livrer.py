mod('poses')
mod('widgets')
assetfile=ROOT/'assets'/'Modeles'/'Personnages'/'Astreline'/'Revisions'/'V2'/'Astreline-V2-Asset.blend'
scenefile=D/'Astreline-V2.blend'
desc='Astreline en T, visage original et tresse articulée. Base de costume graphite.'
char.asset_mark();char.asset_data.catalog_id='7b5f2f96-db97-56f5-a12b-0df463250135';char.asset_data.description=desc
for tag in ['Astreline','Personnage','Rig','FK','IK','Fantasy','T-pose']:char.asset_data.tags.new(tag)
with bpy.context.temp_override(id=char):
 bpy.ops.ed.lib_id_load_custom_preview(filepath=str(D/'Etudes'/'face2.png'))
S.unit_settings.system='METRIC';S.unit_settings.scale_length=1
# Conserver les couleurs peintes du visage et des iris en affichage solide.
for o in char.all_objects:
 if o.type!='MESH':continue
 me=o.data
 if 'Pigment' not in me.color_attributes:
  ca=me.color_attributes.new(name='Pigment',type='FLOAT_COLOR',domain='POINT')
  col=me.materials[0].diffuse_color
  ca.data.foreach_set('color',np.tile(np.array(tuple(col),'f'),len(me.vertices)))
 me.color_attributes.active_color_index=0
for sc in bpy.data.screens:
 for a in sc.areas:
  if a.type=='VIEW_3D':a.spaces.active.shading.color_type='VERTEX'
# Les fils de couleur suivent les courbes même dans la vue de travail.
notes=bpy.data.texts.new('Astreline  |  Prise en main');notes.use_fake_user=True
notes.write("""ASTRELINE    /    PERSONNAGE V2
Modèle conçu pour Blender. Taille de référence du sol au crâne de 1,75 m.
Les dessins de référence ont servi à mesurer les proportions. Aucun modèle importé.

UTILISATION
Le personnage complet est dans la collection ASTRELINE / V2.
La collection 04 masque la coiffure et les contrôles de tresse sont séparés.
La combinaison graphite est la surface de travail de la silhouette, sans costume final.
Pour découvrir le rig, réactiver les superpositions avec Maj + Alt + Z.
L'armature est présélectionnée. Ctrl + Tab passe en mode Pose.
Les vues de rendu montrent les textures, le teint et les reflets définitifs.

COMMANDES
Sur l'objet ASTRELINE · Rig, ouvrir Propriétés de l'objet > Propriétés personnalisées.
Chaque membre dispose d'un réglage IK entre 0 et 1.
À 0, utiliser les rotations des os du membre. À 1, déplacer et orienter sa cible IK.
Déplacer le pôle du coude ou du genou donne la direction de flexion.
Pour changer de mode au milieu d'une animation, positionner les cibles au préalable.
Les os des doigts se plient autour de leur axe X local. Le pouce a sa propre orientation.
L'os Regard déplace les deux yeux, les deux cibles fines règlent la convergence.
Les propriétés Cligner, Hausser et Froncer agissent séparément de chaque côté.
Sourire, Moue, Mâchoire et Arrondir pilotent la bouche. Les amplitudes peuvent se combiner.
Les sept os de la tresse suivent le buste. Ajuster les rotations pour dégager le cou et les épaules.
La coiffure n'a pas de simulation de collision. Les poses extrêmes demandent une retouche.
Les textures et nuances de peau sont procédurales et les pigments sont peints sur les sommets.
Aucun fichier externe ni script de démarrage n'est nécessaire.
""")
def cleanrig():
 reset();S.frame_set(1);update()
def save(pth):
 assert all(o in weights or o==rig for o in char.all_objects)
 assert all(len(o.vertex_groups) or b for o,b in weights.items())
 assert all(min(sum(g.weight for g in v.groups) for v in o.data.vertices)>.998 for o,b in weights.items() if not b)
 print('Maillages',sum(o.type=='MESH' for o in char.all_objects),'Points hors subdivision',sum(len(o.data.vertices) for o in char.all_objects if o.type=='MESH'),flush=True)
 bpy.ops.wm.save_as_mainfile(filepath=str(pth),compress=True,check_existing=False)
cleanrig()
R.filepath='//Rendus/Astreline-';R.resolution_x=2160;R.resolution_y=2160;R.resolution_percentage=100
S.cycles.samples=48;S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.027
S.camera=front
# Démonstration en scène de travail, autonome
mod('animation')
notes.write("""
SCÈNE DE TRAVAIL
Images 1 et 72 en T. Clignement à 19. Pose fléchie à 32 puis 44.
La scène utilise les quatre cibles IK pour la démonstration.
Le fichier d'asset s'ouvre en FK avec la même position de repos et sans animation.
Caméras de contrôle disponibles dans STUDIO. Vue de face initiale au format carré.
""")
for f in (1,18,32,44,72):
 S.frame_set(f);update();infoik()
S.frame_set(1);update()
save(scenefile)
# Version bibliothèque autonome, sans action ni studio
rig.animation_data.action=None;act.use_fake_user=False
bpy.data.actions.remove(act)
S.timeline_markers.clear()
S.frame_end=250;S.frame_set(1);reset();update()
notes.from_string(notes.as_string().split('SCÈNE DE TRAVAIL')[0])
S.camera=None
for o in list(studio.objects):bpy.data.objects.remove(o,do_unlink=True)
bpy.data.collections.remove(studio)
S.name='Astreline V2   /   Bibliothèque';R.filepath='//'
S.world.name='Environnement neutre'
S.world.node_tree.nodes.get('Background').inputs[0].default_value=(.24,.24,.24,1)
save(assetfile)
print('EXPORT OK',flush=True)
