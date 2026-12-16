# Occultation du tissu et des plis, contacts au sol.
for lamp in S.objects:
 if lamp.type!='LIGHT':continue
 data=lamp.data
 if lamp.name.startswith('Argent'):data.energy=18
 if lamp.name.startswith('Détour'):data.energy=33
 if lamp.name.startswith('Oeil'):data.energy=5
 if lamp.name.startswith('Grande'):data.energy=78
 if lamp.name.startswith('Liser'):data.energy=84
 if lamp.name.startswith('Sol'):data.energy=14
 if data.type=='AREA':data.shadow_filter_radius=1.48
S.eevee.use_fast_gi=True
S.eevee.fast_gi_method='AMBIENT_OCCLUSION_ONLY'
S.eevee.fast_gi_distance=.087
S.eevee.fast_gi_step_count=8;S.eevee.fast_gi_ray_count=2
S.eevee.taa_render_samples=12
S.eevee.shadow_step_count=6
S.eevee.shadow_ray_count=3
S.eevee.shadow_resolution_scale=.71
# Adoucir la réception des ombres des semelles sur le fond émissif de la V4.
mt=wall.data.materials[0]
nt=mt.node_tree;pbr=bs(mt)
geo=nt.nodes.new('ShaderNodeNewGeometry');geo.location=(-1560,120)
factor=None
def socket(src,dest):
 if hasattr(src,'node'):nt.links.new(src,dest)
 else:dest.default_value=src
def calc(op,x,y,col,row,vec=False):
 n=nt.nodes.new('ShaderNodeVectorMath' if vec else 'ShaderNodeMath');n.operation=op;n.location=(-1320+210*col,640-row*245)
 socket(x,n.inputs[0]);socket(y,n.inputs[1]);return n.outputs[1 if op=='DOT_PRODUCT' else 0]
feet=[(-78,72,31,77,.53),(-79,91,22,28,.76),(-77,27,19,23,.82),(72,14,32,63,.54),(82,41,23,29,.77),(56,-24,18,22,.86),(2,30,169,112,.17)]
for i,(x,d,rx,ry,mul) in enumerate(feet):
 u=calc('SUBTRACT',geo.outputs['Position'],(x*U,-d*U,0),0,i,True)
 a=calc('MULTIPLY',u,(1/(rx*U),1/(ry*U),10),1,i,True)
 r=calc('DOT_PRODUCT',a,a,2,i,True);fall=calc('POWER',.32,r,3,i)
 dark=calc('SUBTRACT',1.,calc('MULTIPLY',fall,mul,4,i),5,i)
 factor=dark if factor is None else calc('MULTIPLY',factor,dark,6+(i%2),i)
# Ombre portée par la pointe. Le repère disparaît avec la hauteur du sceptre.
foot=inside('Contact   /   pointe',staff,grip,tip-origin)
point=nt.nodes.new('ShaderNodeTexCoord');point.object=foot;point.location=(-1580,-1170)
a=calc('MULTIPLY',point.outputs['Object'],(43.,43.,36.),1,7,True)
r=calc('DOT_PRODUCT',a,a,2,7,True)
dark=calc('SUBTRACT',1.,calc('MULTIPLY',calc('POWER',.32,r,3,7),.76,4,7),5,7)
factor=calc('MULTIPLY',factor,dark,7,7)
for j,inp in enumerate([pbr.inputs['Base Color'],pbr.inputs['Emission Color']]):
 n=nt.nodes.new('ShaderNodeVectorMath');n.operation='SCALE';n.location=(427,230-j*245)
 n.inputs[0].default_value=(.181,.175,.209) if j==0 else (.193,.179,.213)
 nt.links.new(factor,n.inputs['Scale']);nt.links.new(n.outputs[0],inp)
pbr.inputs['Emission Strength'].default_value=1.05
pbr.location=(706,163)
next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL').location=(1030,93)

