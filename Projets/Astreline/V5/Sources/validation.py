def preview(keyframes,scale=24):
 R.use_motion_blur=False;S.eevee.shadow_ray_count=2
 for f in keyframes:
  S.frame_set(f)
  print('Plan',f,S.camera.name,'Griffes',unit(inv(grip.matrix_world.translation)), 'Paume',unit(inv(hand.matrix_world.translation)),flush=True)
  screen(f,mode+str(f),scale,7)
if mode=='jet':preview([1,42,59,73,93,111,125,144])

if mode=='jetB':
 R.use_motion_blur=False;S.eevee.shadow_ray_count=3;S.eevee.taa_render_samples=12
 R.resolution_percentage=29;R.filepath=str(D/'Etudes'/'visu')
 R.image_settings.media_type='IMAGE';R.image_settings.file_format='PNG';R.image_settings.color_mode='RGB'
 S.frame_start=9;S.frame_end=144;S.frame_step=11
 bpy.ops.render.render(animation=True)

