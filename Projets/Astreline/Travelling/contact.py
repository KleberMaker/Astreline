# Ombres de contact sur le plateau à partir des emplacements des semelles
mt=floor.data.materials[0]
nt=mt.node_tree
p=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
L=nt.links.new
geo=nt.nodes.new('ShaderNodeNewGeometry');geo.location=(-1560,120)
factor=None
def socket(src,dest):
 if hasattr(src,'node'):L(src,dest)
 else:dest.default_value=src
def calc(op,x,y,col,row,vec=False):
 n=nt.nodes.new('ShaderNodeVectorMath' if vec else 'ShaderNodeMath');n.operation=op;n.location=(-1320+210*col,640-row*245)
 socket(x,n.inputs[0]);socket(y,n.inputs[1]);return n.outputs[1 if op=='DOT_PRODUCT' else 0]
feet=[(354,196,.083,.176,.50),(354,223,.052,.09,.75),(354,121,.041,.045,.58),(620,-127,.143,.078,.37),(654,-101,.068,.054,.78),(556,-158,.046,.039,.65),(293,88,.027,.026,.81),(482,8,.52,.33,.15)]
for i,(x,d,rx,ry,mul) in enumerate(feet):
 u=calc('SUBTRACT',geo.outputs['Position'],((x-512)*.001235,-d*.001235,0),0,i,True)
 a=calc('MULTIPLY',u,(1/rx,1/ry,10),1,i,True)
 r=calc('DOT_PRODUCT',a,a,2,i,True);fall=calc('POWER',.35,r,3,i)
 dark=calc('SUBTRACT',1.,calc('MULTIPLY',fall,mul,4,i),5,i)
 factor=dark if factor is None else calc('MULTIPLY',factor,dark,6+(i%2),i)
for j,inp in enumerate([p.inputs['Base Color'],p.inputs['Emission Color']]):
 n=nt.nodes.new('ShaderNodeVectorMath');n.operation='SCALE';n.location=(427,230-j*245)
 n.inputs[0].default_value=(.181,.175,.209) if j==0 else (.193,.179,.213)
 L(factor,n.inputs['Scale']);L(n.outputs[0],inp)
p.inputs['Emission Strength'].default_value=.69
p.location=(706,163)
next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL').location=(1030,93)
for lamp in bpy.data.lights:
 if lamp.name.startswith('Découpe'):lamp.energy*=.88
 if lamp.name.startswith('Contre'):lamp.energy*=.93

