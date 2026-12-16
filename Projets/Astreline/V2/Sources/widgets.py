# Contrôleurs natifs. Les formes sont des datablocks locaux sans objet parasite dans la scène.
def wire(n,rings):
 m=bpy.data.meshes.new('Forme   ·   '+n);v=[];e=[]
 for ps in rings:
  k=len(v);v.extend(ps);e.extend((k+i,k+(i+1)%len(ps)) for i in range(len(ps)))
 m.from_pydata(v,e,[]);m.update()
 o=bpy.data.objects.new(m.name,m);o.hide_render=True;return o
def loop(ax=0,steps=40,rad=1):
 return [tuple(np.roll([rad*cos(T*i/steps),0.,rad*sin(T*i/steps)],ax)) for i in range(steps)]
cercle=wire('Anneau',[loop()])
cage=wire('Pôle',[loop(i,4) for i in range(3)])
gaze=wire('Regard',[loop(0),loop(0,32,.85)])
pivot=wire('Centre',[loop(i,20) for i in range(3)])
base=wire('Sol',[[(-.77,-.74,0),(.77,-.74,0),(.77,.54,0),(.38,.54,0),(0,1.08,0),(-.38,.54,0),(-.77,.54,0)],[(cos(i*T/36)*.38,sin(i*T/36)*.38,0) for i in range(36)]])
cube=wire('Cible',[[(-1,-.28,z),(1,-.28,z),(1,1.34,z),(-1,1.34,z)] for z in [-1,1]]+[[(-1,y,-1),(1,y,-1),(1,y,1),(-1,y,1)] for y in [-.28,1.34]])
def widget(n,shape,a,b=None,c=None,offset=0):
 p=pb[n];p.custom_shape=shape;p.use_custom_shape_bone_size=False;p.custom_shape_scale_xyz=(U*a,U*(b or a),U*(c or a));p.custom_shape_translation=(0,U*offset,0)
 if hasattr(p,'custom_shape_wire_width'):p.custom_shape_wire_width=1.5
widget('Racine',base,112)
widget('Bassin',cercle,79,79,59,13)
widget('Lombaires',cercle,54,54,47,19)
widget('Colonne',cercle,63,63,53,23)
widget('Thorax',cercle,79,79,61,23)
widget('Cou',cercle,28,28,32,14)
widget('Tête',cercle,56,56,68,93)
widget('Regard',gaze,35,13,16)
for s in [-1,1]:
 su=side(s)
 widget('Cible œil'+su,cercle,5)
 for lab in ['Coude','Genou']:widget('Pôle · '+lab+su,cage,12)
 widget('IK · Main'+su,cube,21,34,11)
 widget('IK · Pied'+su,cube,23,53,16)
 for n,r,z in [('Bras',26,28),('Avant-bras',21,31),('Cuisse',46,74),('Tibia',32,75)]:widget(n+su,cercle,r,offset=z)
for p in pb:
 if p.name.startswith('Tresse'):widget(p.name,cercle,12,offset=9)
for o in char.all_objects:
 if o!=rig:o.select_set(False)
for o in studio.objects:
 if o.type in ('LIGHT','CAMERA'):o.hide_set(True)
# Vue initiale propre. Les contrôleurs apparaissent dès le retour des surimpressions.
def configure():
 bpy.context.view_layer.objects.active=rig;rig.select_set(True)
 for sc in bpy.data.screens:
  for a in sc.areas:
   if a.type=='VIEW_3D':
    a1=a.spaces.active;rr=a1.region_3d
    rr.view_location=W((0,424,0));rr.view_distance=2.65;rr.view_perspective='ORTHO';rr.view_rotation=Quaternion((1,0,0),rad(90))
    a1.overlay.show_overlays=False;a1.overlay.show_floor=False;a1.overlay.show_axis_x=False;a1.overlay.show_axis_y=False;a1.clip_start=.003;a1.clip_end=150
    v=a1.shading;v.type='SOLID';v.color_type='MATERIAL';v.show_cavity=True;v.cavity_type='WORLD';v.curvature_ridge_factor=.6;v.curvature_valley_factor=.77
    v.background_type='WORLD';v.show_specular_highlight=True
   elif a.type=='PROPERTIES':
    try:a.spaces.active.context='OBJECT'
    except:pass
 S.world.color=(.118,.101,.12)
configure()

