from pathlib import Path
src=Path(__file__).parent.resolve()
exec((src/'start.py').read_text(encoding="utf-8-sig"))
t0=time.time();D=src.parent;mode=sys.argv[-1];N=144;project=D/'Astreline-V5.blend'
base=D.parents[2]
load(project)
print('Animations dans la scène',len(bpy.data.actions))
print('Catalogue / action',rig.animation_data.action.asset_data.catalog_id)
def positions():
 rs=[]
 for f in [1,17,38,42,59,73,81,98,109,125,144]:
  S.frame_set(f)
  d=V((rig['Sourire'],rig['Brise'],rig['Cligner.L']))
  rs.append(np.array([tuple(pb[n].matrix.translation) for n in ('Pied.L','Pied.R','Main.R','Main.L','Index.03.L','Auriculaire.03.L','Pouce.03.R','Œil.L','Œil.R','Tête','Tresse.07')]+[tuple(d)]))
 return np.array(rs)
full=positions()
S.frame_set(82)
p=pb['IK · Main.L'];old=p.location.copy();pos=pb['Main.L'].head.copy()
p.location.x+=.014;update();e=(pb['Main.L'].head-pos).length;print('Essai édition du poignet',e,flush=True)
assert e>.011
p.location=old;update()
asset=base/'assets/Modeles/Personnages/Astreline/Revisions/V4/Astreline-V4-Asset.blend'
bpy.ops.wm.open_mainfile(filepath=str(asset),load_ui=False)
S=bpy.context.scene
rig=next(o for o in S.objects if o.type=='ARMATURE')
pb=rig.pose.bones;char=get(S.collection.children,'ASTRELINE')
S.frame_set(1);update()
path=base/'assets/Animations/Personnages/Astreline/Astreline-Invocation-Action.blend'
with bpy.data.libraries.load(str(path),assets_only=True,link=False) as (srcdata,dstdata):
 print('Actions de bibliothèque',srcdata.actions,flush=True);dstdata.actions=list(srcdata.actions)
action=dstdata.actions[0]
rig.animation_data_create();rig.animation_data.action=action;rig.animation_data.action_slot=action.slots[0]
pr=get(char.children,'10');pr.hide_render=False;pr.hide_viewport=False
test=positions()
print('Écart de l’action et du rig de la scène en mm',round(float(np.max(np.abs(full-test)))*1000,7), flush=True)
if np.max(np.abs(full-test))>.0005:
 print('Ecarts par composant',np.max(np.abs(full-test),axis=(0,2)))
assert np.max(np.abs(full-test))<.0005
print('ACTION VÉRIFIÉE',len(pb),action.frame_range[:],flush=True)
