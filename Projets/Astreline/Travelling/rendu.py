import bpy,sys,time
from pathlib import Path
D=Path(__file__).parent.resolve()
S=bpy.context.scene
R=S.render
args=sys.argv[sys.argv.index('--')+1:]
R.filepath=str(D/'Etudes'/'Sequence'/'a-')
R.image_settings.media_type='IMAGE';R.image_settings.file_format='JPEG';R.image_settings.quality=98;R.image_settings.color_mode='RGB'
R.use_overwrite=True;R.use_placeholder=False
if args:S.frame_start=int(args[0]);S.frame_end=int(args[1])
ts=time.time()
def start(*a):
 global ts
 ts=time.time()
def end(*a):
 print('FRAME',S.frame_current,'TIMED',round(time.time()-ts,2),flush=True)
bpy.app.handlers.render_pre.append(start);bpy.app.handlers.render_write.append(end)
print('COMP',bpy.app.version_string,S.name,S.camera.name,S.render.resolution_x,S.render.resolution_y,S.render.fps,S.frame_end,flush=True)
bpy.ops.render.render(animation=True)
for f in range(S.frame_start,S.frame_end+1):
 p=D/'Etudes'/'Sequence'/('a-%04d.jpg'%f)
 assert p.is_file() and p.stat().st_size>10000 and p.read_bytes()[-2:]==b'\xff\xd9'
print('COMPLET',S.frame_end-S.frame_start+1)

