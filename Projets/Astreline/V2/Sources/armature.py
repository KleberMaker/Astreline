# Squelette FK et cinématique inverse avec pôles dans le plan des chaînes au repos
adata=bpy.data.armatures.new('Astreline   /   Squelette 02')
rig=obj('ASTRELINE   ·   Rig',adata,controls);rig.show_in_front=True;adata.display_type='STICK';adata.show_names=False;adata.show_axes=False
bpy.context.view_layer.objects.active=rig;rig.select_set(True);bpy.ops.object.mode_set(mode='EDIT')
catalog={n:adata.collections.new(n) for n in ('01   Axe et buste','02   Bras · FK','03   Jambes · FK','04   Mains et doigts','05   Cibles · IK','06   Regard et visage','07   Tresse','08   Pivots internes')}
boneinfo={};iklist=[]
def bone(n,h,t,p='',group=0,deform=True,align=(0,0,1),conn=False):
 e=adata.edit_bones.new(n);e.head=W(h);e.tail=W(t)
 if p:
  e.parent=adata.edit_bones[p];e.use_connect=conn
 if align and abs(V(align).normalized().dot((e.tail-e.head).normalized()))<.99999:e.align_roll(V(align))
 e.use_deform=deform;boneinfo[n]=(group,V(h),V(t));return n
bone('Racine',(0,835,0),(0,835,72),'',0,False)
bone('Bassin',(0,377,11),(0,325,20),'Racine',align=(0,-1,0))
bone('Lombaires',(0,325,20),(0,277,23),'Bassin',align=(0,-1,0),conn=True)
bone('Colonne',(0,277,23),(0,231,12),'Lombaires',align=(0,-1,0),conn=True)
bone('Thorax',(0,231,12),(0,160,1),'Colonne',align=(0,-1,0),conn=True)
bone('Cou',(0,160,1),(0,108,4),'Thorax',align=(0,-1,0),conn=True)
bone('Tête',(0,108,4),(0,39,12),'Cou',align=(0,-1,0),conn=True)
bone('Mandibule',H(0,414,-26),H(0,552,211),'Tête',7)
bone('Regard',(0,79.6,248),(0,79.6,265),'Tête',5,False)
for j in range(len(segments)-1):bone(trbone(j),tressept(segments[j]),tressept(segments[j+1]),trbone(j-1) if j else 'Thorax',6,True,(0,-1,0),j>0)
for s in [-1,1]:
 su=side(s)
 ep=H(s*eyeX,eyeY,eyeD);bone('Œil'+su,ep,ep+V((0,0,12)),'Tête',7)
 bone('Cible œil'+su,(ep.x,ep.y,248),(ep.x,ep.y,256),'Regard',5,False)
 sh=(61*s,193,1);el=(154*s,199,-7);wr=(248*s,202.5,4);mp=(287*s,205,5)
 hip=(38*s,380,10);kn=(40.5*s,574,16);ank=(47.5*s,791,-5);ball=(47.5*s,827,55);end=(47.5*s,831,80)
 bone('Clavicule'+su,(11*s,176,3),sh,'Thorax',1)
 bone('Bras'+su,sh,el,'Clavicule'+su,1,conn=True)
 bone('Avant-bras'+su,el,wr,'Bras'+su,1,conn=True)
 bone('Main'+su,wr,mp,'Avant-bras'+su,1,conn=True)
 bone('Cuisse'+su,hip,kn,'Bassin',2,True,(0,-1,0))
 bone('Tibia'+su,kn,ank,'Cuisse'+su,2,True,(0,-1,0),True)
 bone('Pied'+su,ank,ball,'Tibia'+su,2,True,(0,0,1),True)
 bone('Orteils'+su,ball,end,'Pied'+su,2,True,(0,0,1),True)
 for j in range(5):
  for k in range(3):
   pts=digits[s,j];bone(digitbone(j,k,s),pts[k],pts[k+1],digitbone(j,k-1,s) if k else 'Main'+su,3,True,(0,-s*.55,1) if j==4 else (0,0,1),k>0)
 for limb,first,seg,last,po,h,j,k,l,polelen in [('Bras','Bras','Avant-bras','Main','Coude',sh,el,wr,mp,131),('Jambe','Cuisse','Tibia','Pied','Genou',hip,kn,ank,ball,171)]:
  target=bone('IK · '+last+su,k,l,'Racine',4,False)
  line_vec=V(k)-V(h);v=V(j)-V(h);pole=V(j)+polelen*(v-v.project(line_vec)).normalized()
  name=bone('Pôle · '+po+su,pole,pole+V((0,-25,0)),'Racine',4,False,(0,-1,0))
  iklist.append(('IK '+limb+su,first+su,seg+su,last+su,target,name))
bpy.ops.object.mode_set(mode='OBJECT')
pb=rig.pose.bones
for b in adata.bones:
 group=boneinfo[b.name][0]
 for c in list(b.collections):c.unassign(b)
 list(catalog.values())[group].assign(b);b.color.palette=['THEME09','THEME04','THEME03','THEME10','THEME02','THEME06','THEME08','THEME13'][group]
 p=pb[b.name];p.rotation_mode='XYZ'
 if group not in (4,5) and b.name not in ('Racine','Bassin'):p.lock_location=(True,True,True)
 if group==4:p.color.palette='THEME04' if b.name.endswith('.L') else 'THEME02'
 if group in (1,2,3):p.color.palette='THEME05' if b.name.endswith('.L') else 'THEME03'
 p.lock_scale=(True,True,True)
list(catalog.values())[-1].is_visible=False
def property1(key,label):
 rig[key]=0.;rig.id_properties_ui(key).update(default=0.,min=0.,max=1.,soft_min=0.,soft_max=1.,description=label)
def drive(thing,attr,prop,i=None,fac=None):
 dr=(thing.driver_add(attr,i) if i!=None else thing.driver_add(attr)).driver
 dr.type='SUM' if fac==None else 'SCRIPTED'
 v=dr.variables.new();v.name='a';v.type='SINGLE_PROP';v.targets[0].id=rig;v.targets[0].data_path='["'+prop+'"]'
 if fac!=None:dr.expression='a * '+str(fac)
for prop,first,seg,last,target,pole in iklist:
 property1(prop,'0 = rotations FK. 1 = cible IK et pôle du '+('bras' if 'Bras' in prop else 'membre inférieur'))
for prop in dict.fromkeys(name for sk,name in driven):
 property1(prop,'Visage   /   '+prop+'   ·   de 0 au repos à 1 en expression maximale')
for sk,prop in driven:drive(sk,'value',prop)
drive(pb['Mandibule'],'rotation_euler','Mâchoire',0,-.153)
for s in [-1,1]:
 co=pb['Œil'+side(s)].constraints.new('DAMPED_TRACK');co.name='Fixation';co.target=rig;co.subtarget='Cible œil'+side(s);co.track_axis='TRACK_Y'
def update():rig.update_tag();bpy.context.view_layer.update()
for prop,first,seg,last,target,pole in iklist:
 co=pb[seg].constraints.new('IK');co.name='Prise   /   '+prop;co.target=rig;co.subtarget=target;co.pole_target=rig;co.pole_subtarget=pole;co.chain_count=2;co.use_stretch=False;co.iterations=120
 pb[first].ik_stretch=0;pb[seg].ik_stretch=0
 # Déterminer le roulis du pôle à partir du mouvement réel, avec une seconde mesure de sens
 def err(a):
  co.pole_angle=((a+pi)%T)-pi;update()
  q0=adata.bones[first].matrix_local.to_quaternion();q1=pb[first].matrix.to_quaternion()
  q=q0.inverted()@q1;return ((2*atan2(q.y,q.w)+pi)%T)-pi
 a=0.;v0=err(0);v1=err(.1);sgn=1 if (v1-v0+pi)%T-pi>0 else -1
 for it in range(3):a-=err(a)*sgn
 d=err(a);print('IK',prop,'angle',round(co.pole_angle,5),'résidu',round(d,6),'écart',round((pb[seg].tail-adata.bones[seg].tail_local).length*1000,3),'mm',flush=True)
 drive(co,'influence',prop)
 rot=pb[last].constraints.new('COPY_ROTATION');rot.name='Orientation de la cible';rot.target=rig;rot.subtarget=target;rot.target_space='POSE';rot.owner_space='POSE'
 drive(rot,'influence',prop)
update()
# Le maillage souple utilise les quaternions doubles en amont de la subdivision.
for o,b in weights.items():
 if b:
  assert b in pb,(o.name,b)
  o.parent=rig;o.parent_type='BONE';o.parent_bone=b;o.matrix_parent_inverse=(pb[b].matrix@Matrix.Translation((0,pb[b].bone.length,0))).inverted()
 else:
  assert len(o.vertex_groups) and all(vg.name in pb for vg in o.vertex_groups),o.name
  o.parent=rig
  m=o.modifiers.new('Astreline   ·   déformation','ARMATURE');m.object=rig;m.use_deform_preserve_volume=True;o.modifiers.move(len(o.modifiers)-1,0)
update()
print('Rig',len(pb),'os |',len(driven),'canaux pilotés |',len(weights),'objets',flush=True)

