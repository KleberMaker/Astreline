studio=group('STUDIO   /   Cyclorama & lumière',None)
def cam(n,target,w,h,ang=0,pitch=0):
 t=Vector(world(target));a=rad(ang);b=math.asin(sl)+rad(pitch)
 v=Vector((sin(a)*cos(b),-cos(a)*cos(b),sin(b)))
 ca=bpy.data.cameras.new(n);ca.type='ORTHO';ca.ortho_scale=max(w,h)*scale;ca.clip_start=.01;ca.clip_end=30;ca.passepartout_alpha=1
 o=link(bpy.data.objects.new(n,ca));o.location=t+v*2.15;o.rotation_euler=(-v).to_track_quat('-Z','Y').to_euler();return o
hero=cam('01   Référence  /  plein pied',(512,768,0),1024,1536)
close=cam('02   Portrait  /  tresse',(513,229,35),326,456)
rear=cam('03   Trois quarts dos',(524,761,4),1132,1650,194,-4)
side=cam('04   Profil',(524,761,4),1024,1630,-68,-5)
angle3=cam('05   Trois quarts',(514,754,0),1100,1640,53,-5)
S.camera=hero
W=bpy.data.worlds.new('Ambiance perle');W.use_nodes=True;S.world=W;bg=W.node_tree.nodes.get('Background');bg.inputs[0].default_value=(.46,.43,.49,1);bg.inputs[1].default_value=.22
floormat=mat('Fond  •  cyclorama taupe','827b82',.81)
sh(floormat).inputs['Emission Color'].default_value=srgb('827780');sh(floormat).inputs['Emission Strength'].default_value=.81
cross=[(-4,0),(0,0),(.72,0)]+[(.72+1.55*sin(i*pi/42),1.55*(1-cos(i*pi/42))) for i in range(1,22)]+[(2.27,8)]
cross=[(.0001,0),(1.2,0),(2.3,0)]+[(2.3+1.48*sin(i*pi/42),1.48*(1-cos(i*pi/42))) for i in range(1,22)]+[(3.78,8)]
floor=mesh('Fond de studio',[view((r*sin(T*j/128),r*cos(T*j/128),z)) for r,z in cross for j in range(128)],quads(128,len(cross)-1,True),floormat)
floor.display_type='WIRE'
light('Grande boîte  •  champagne',(-340,-345,1010),47,(1,.82,.70),830,(515,470,0))
light('Réflecteur  •  argent',(1490,275,960),24,(.75,.84,1),1010,(567,655,0))
light('Découpe  •  cheveux',(-155,255,-530),58,(1,.66,.53),375,(485,500,40),1460)
light('Contre  •  soie',(1220,-225,-450),32,(.9,.92,1),580,(574,358,0),1120)
light('Reflet vertical',(425,740,1510),14,(1,.92,.87),305,(500,710,0),1300)
light('Sol  •  rebond',(-210,1200,520),14,(1,.85,.82),650,(360,1230,0))
S.render.engine='CYCLES';S.cycles.samples=36;S.cycles.use_denoising=True;S.cycles.max_bounces=5;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=3;S.cycles.sample_clamp_indirect=4
try:
 pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.get_devices()
 for dev in pref.devices:dev.use=(dev.type=='OPTIX')
 if any(d.use for d in pref.devices):S.cycles.device='GPU'
except:pass
S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=-.72
comp=bpy.data.node_groups.new('Astreline   /   diffusion de l’éther','CompositorNodeTree');S.compositing_node_group=comp;comp.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
bpy.context.view_layer.use_pass_emit=True
rl=comp.nodes.new('CompositorNodeRLayers');rl.location=(-590,230)
def glare(x,k,v,sz):
 g=comp.nodes.new('CompositorNodeGlare');g.location=(x,20);g.inputs['Type'].default_value='Fog Glow';g.inputs['Quality'].default_value='High';g.inputs['Threshold'].default_value=k;g.inputs['Size'].default_value=sz;g.inputs['Strength'].default_value=v
 return g
g1=glare(-310,.32,1.7,.231);g1.label='Éther • diffusion proche';g1.location.y=-75
g2=glare(-82,.34,2.2,.62);g2.label='Éther • halo';g2.location.y=-236
out=comp.nodes.new('NodeGroupOutput');out.location=(785,280)
original=rl.outputs['Image']
for j,g in enumerate([g1,g2]):
 comp.links.new(rl.outputs['Emission'],g.inputs['Image'])
 sm=comp.nodes.new('ShaderNodeMix');sm.data_type='RGBA';sm.blend_type='ADD';sm.clamp_result=False;sm.inputs[0].default_value=.79;sm.location=(173+248*j,287)
 comp.links.new(original,sm.inputs[6]);comp.links.new(g.outputs['Glare'],sm.inputs[7]);original=sm.outputs[2]
comp.links.new(original,out.inputs[0])
S.render.image_settings.file_format='PNG';S.render.image_settings.color_mode='RGB';S.render.resolution_percentage=100
def render(cam,w,h,samp,path):
 S.camera=cam;S.render.resolution_x=w;S.render.resolution_y=h;S.cycles.samples=samp;S.render.filepath=str(D/(path+'.png'));bpy.ops.render.render(write_still=True)

