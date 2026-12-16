from pathlib import Path
src=Path(__file__).parent.resolve()
exec((src/'start.py').read_text(encoding="utf-8-sig"))
t0=time.time();D=src.parent;mode=sys.argv[-1];N=144;project=D/'Astreline-V5.blend'
load(project)
assert (R.resolution_x,R.resolution_y,R.resolution_percentage,S.frame_start,S.frame_end,R.fps)==(2160,3840,100,1,144,24)
assert not bpy.data.libraries and rig.animation_data.action.frame_range[1]==144
assert not [im.name for im in bpy.data.images if im.source=='FILE' and im.packed_file==None and im.filepath and not Path(bpy.path.abspath(im.filepath)).is_file()]
print('Animation',S.name,R.engine,rig.animation_data.action.name,S.eevee.taa_render_samples,flush=True)
for f in [42,72,73,109,144,1]:
 S.frame_set(f);u=inv(grip.matrix_world.translation);v=inv(hand.matrix_world.translation)
 print('CONTRÔLE',f,S.camera.name,unit(u),unit(v),flush=True)
 assert S.camera.name.startswith('A' if f<=72 else 'B')
 if f==42:assert (u-V((-156,u.y,137))).length<.1
S.frame_set(1)
R.use_persistent_data=True;R.compositor_device='GPU'
R.image_settings.media_type='IMAGE';R.image_settings.file_format='JPEG';R.image_settings.quality=98;R.image_settings.color_mode='RGB'
R.filepath=str(D/'Images'/'A-')
def good(f):
 p=D/'Images'/('A-%04d.jpg'%f)
 if not p.exists() or p.stat().st_size<30000:return False
 with p.open('rb') as h:
  h.seek(-2,2);return h.read()==b'\xff\xd9'
def tick(s,*args):
 f=s.frame_current
 print('IMAGE',f,s.camera.name[:1],'après',round(time.time()-t0,1),flush=True)
bpy.app.handlers.render_write.append(tick)
first=next((f for f in range(1,145) if not good(f)),145)
if first<=144:
 S.frame_start=first;S.frame_end=144;S.frame_step=1
 bpy.ops.render.render(animation=True)
for i in range(1,145):assert good(i),i
print('TERMINÉ',round(time.time()-t0),flush=True)
