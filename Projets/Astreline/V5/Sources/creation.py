from pathlib import Path
src=Path(__file__).parent.resolve()
exec((src/'start.py').read_text(encoding='utf-8-sig'))
t0=time.time();D=src.parent;mode=sys.argv[-1];N=144;project=D/'Astreline-V5.blend'
load(D.parent/'V4/Astreline-V4.blend')
eevee()
if mode=='lumiere':
 display()
 master.location+=V((0,-.489,.022))
 screen(1,'lumiere',32,9)
else:
 for s in ('mouvement','magie','cameras','eclairage','validation','sauver'):
  if (src/(s+'.py')).exists():mod(s)

if mode=='bench':
 master.data.lens=92
 R.image_settings.media_type='IMAGE';R.image_settings.file_format='JPEG';R.image_settings.quality=98
 R.filepath=str(D/'Etudes'/'base-');S.frame_end=4
 bpy.ops.render.render(animation=True)

if mode=='mesure':mod('mesurer')
