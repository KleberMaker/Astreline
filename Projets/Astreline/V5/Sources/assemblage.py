import bpy,sys,os,time
from pathlib import Path
src=Path(__file__).parent.resolve()
D=src.parent;mode=sys.argv[-1];N=144
here=D/'Images'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.name='Astreline   /   Éveil astral  ·  montage'
rd=sc.render;rd.resolution_percentage=100
rd.resolution_x=2160;rd.resolution_y=3840;rd.pixel_aspect_x=1;rd.pixel_aspect_y=1
rd.fps=24;rd.fps_base=1;rd.use_sequencer=True
rd.use_stamp=False;rd.use_compositing=False;rd.use_file_extension=True
sc.frame_start=1;sc.frame_end=N
sc.view_settings.view_transform='Standard'
sc.view_settings.look='None';sc.view_settings.exposure=0;sc.view_settings.gamma=1
sc.sequencer_colorspace_settings.name='sRGB'
rd.dither_intensity=0.
rd.image_settings.media_type='VIDEO'
rd.image_settings.file_format='FFMPEG'
rd.ffmpeg.format='MPEG4'
rd.ffmpeg.codec='H264'
rd.ffmpeg.constant_rate_factor='HIGH'
rd.ffmpeg.ffmpeg_preset='GOOD'
rd.ffmpeg.gopsize=24
rd.ffmpeg.audio_codec='NONE'
rd.threads_mode='FIXED';rd.threads=10
ed=sc.sequence_editor_create()
paths=[here/('A-%04d.jpg'%i) for i in range(1,N+1)]
for i,p in enumerate(paths):
 assert p.is_file() and p.stat().st_size>30000,p
 with p.open('rb') as f:
  f.seek(-2,2);assert f.read()==b'\xff\xd9',p
st=ed.strips.new_image('ASTRELINE   /   Invocation',str(paths[0]),1,1)
for p in paths[1:]:st.elements.append(p.name)
sc.frame_set(1)
print('ASSEMBLAGE',len(st.elements),st.elements[0].orig_width,st.elements[0].orig_height,flush=True)
target=D/'Rendus'/'Astreline-V5-Invocation-4K.mp4'
rd.filepath=str(target)
t=time.time()
def tick(*a):
 if sc.frame_current%12==0:print('MP4',sc.frame_current,round(time.time()-t,1),flush=True)
bpy.app.handlers.render_post.append(tick)
bpy.ops.render.render(animation=True)
assert target.exists(),[p.name for p in target.parent.glob('*.mp4')]
b=target.read_bytes()
print('ENCODED',str(target),len(b),b'avc1' in b,flush=True)
