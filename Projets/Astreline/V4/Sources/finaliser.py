from pathlib import Path
src=Path(__file__).parent
create=(src/'creation.py').read_text(encoding="utf-8-sig")
exec(create.split("load(D.parent/")[0])
util=source('V2/Sources/outils')
exec(util[:util.index('char=coll(')]+part(util,'def obj(','skin=mat(')+util[util.index('weights={}') :])
exec(part(create,'def draw(','costume=coll('))
def control(p):
 load(p);optix()
 print('Fichier',p,'Tête',len(head.data.polygons),'Rig',len(pb),'Brise',rig['Brise'],flush=True)
 assert len(head.data.polygons)==18564 and len(head.data.shape_keys.key_blocks)==11 and len(pb)==74
 assert len(bpy.data.libraries)==0
 assert not [im.name for im in bpy.data.images if im.source=='FILE' and im.packed_file==None and im.filepath and not Path(bpy.path.abspath(im.filepath)).is_file()]
 co=next(c for c in char.children if c.name.startswith('09'))
 pr=next(c for c in char.children if c.name.startswith('10'))
 loose=[o.name for o in co.all_objects if o.parent!=rig]
 assert not loose,loose
 print('Accessoires et vêtements',len(co.all_objects),'Éther',len(pr.all_objects),'Collection',char.asset_data.catalog_id,flush=True)
 assert len(co.all_objects)>670 and len(pr.all_objects)>45
 cloth=next(o for o in co.all_objects if o.name.startswith('Longue traîne'))
 assert not any(d for d in cloth.data.shape_keys.animation_data.drivers if not d.driver.is_valid)
 key=cloth.data.shape_keys.key_blocks[1]
 assert abs(key.value-rig['Brise'])<.001
 for o in co.all_objects:
  if o.parent_type=='BONE':assert o.parent_bone in pb
  else:assert any(m.type=='ARMATURE' and m.object==rig for m in o.modifiers),o.name
 print("Pied droit",inv(pb['Pied.R'].head),"Main droite",inv(pb['Main.R'].head),'Brise active',key.value,flush=True)
 return co,pr,cloth
if mode.startswith('final'):
 co,pr,cloth=control(file2)
 assert not pr.hide_render and not pr.hide_viewport and S.camera and S.compositing_node_group
 assert (inv(pb['Main.R'].head)-V((-188,252,93))).length<.1
 assert R.resolution_x==2560 and R.resolution_y==3840 and R.resolution_percentage==100
 print('Lancement portrait 4K',bpy.path.abspath(R.filepath),flush=True)
 if mode=='final4K':bpy.ops.render.render(write_still=True)
elif mode.startswith('vues'):
 co,pr,cloth=control(file1)
 assert pr.hide_viewport and pr.hide_render
 assert (inv(pb['Main.R'].head)-V((-248,202.5,4))).length<.01
 assert S.camera==None and studio==None
 # Vérifier la déformation réelle, y compris les bordures, sans enregistrer le test.
 # Comparer la cage à nombre de sommets identique, en amont du biseau adaptatif.
 for m in cloth.modifiers:
  if m.type!='ARMATURE':m.show_viewport=False
 update()
 def sample():
  dg=bpy.context.evaluated_depsgraph_get();obj=cloth.evaluated_get(dg)
  buf=np.empty(3*len(obj.data.vertices),'f');obj.data.vertices.foreach_get('co',buf)
  return buf.copy().reshape((-1,3))
 q=sample();rig['Brise']=.91;update();v=sample()
 print('Déplacement de la traîne en mm',1000*float(np.max(np.linalg.norm(q-v,axis=1))),flush=True)
 assert np.max(np.abs(q-v))>.035
 rig['Brise']=0.;update();assert np.max(np.abs(q-sample()))<1e-5
 action=next(a for a in bpy.data.actions if a.name.startswith('Astreline V4'))
 rig.animation_data_create();rig.animation_data.action=action
 if len(action.slots):rig.animation_data.action_slot=action.slots[0]
 S.frame_set(1);update()
 print('Pose rappelée sur le rig de l’asset',inv(pb['Main.R'].head),rig['Brise'],flush=True)
 assert (inv(pb['Main.R'].head)-V((-188,252,93))).length<.1
 if mode=='vues4K':
  load(file2);optix()
  exec(source('V2/Sources/poses').split('def gesto')[0])
  reset();rig['Brise']=0.;update()
  S.compositing_node_group=None
  pr=next(c for c in char.children if c.name.startswith('10'))
  pr.hide_render=True;pr.hide_viewport=True;update()
  assert (inv(pb['Main.R'].head)-V((-248,202.5,4))).length<.01
  print("Planche 4K",flush=True);mod('planche');presentation(True)
print('VALIDÉ',flush=True)
