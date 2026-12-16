
# L'attribut suit la déformation et exclut le défilement du grain dans les expressions.
me=head.data
attr=me.attributes.new('Repères de peau','FLOAT_VECTOR','POINT')
attr.data.foreach_set('vector',np.asarray([tuple(q) for q in P3],'f').ravel())
mask=me.attributes.new('Exposition','FLOAT','POINT')
mask.data.foreach_set('value',np.asarray([ga((abs(x)-92)/74)*ga((y-384)/39)*smooth(81,154,d) for x,y,d in P3],'f'))
pg=derma.node_tree;link=pg.links.new;p=bs(derma)
coord=nd(derma,'Attribute',-2030,1073);coord.attribute_name='Repères de peau'
expo=nd(derma,'Attribute',-1230,1647);expo.attribute_name='Exposition'
pnt=coord.outputs['Vector']
def matt(a,b,oper,x,y):
 n=nd(derma,'Math',x,y);n.operation=oper
 for idx,v0 in enumerate([a,b]):
  if isinstance(v0,(float,int)):n.inputs[idx].default_value=v0
  else:link(v0,n.inputs[idx])
 return n.outputs[0]
def fall(v,lo,hi,x,y,strength=1):
 t=nd(derma,'MapRange',x,y);link(v,t.inputs[0]);t.interpolation_type='SMOOTHSTEP';t.inputs[1].default_value=lo;t.inputs[2].default_value=hi
 t.inputs[3].default_value=strength;t.inputs[4].default_value=0.
 return t.outputs[0]
def color_mix(n,fac,col,x,y):
 o=nd(derma,'MixRGB',x,y);o.label=n
 link(fac,o.inputs[0]);link(p.inputs[0].links[0].from_socket,o.inputs[1]);o.inputs[2].default_value=ink(col);link(o.outputs[0],p.inputs[0])
f=nd(derma,'TexVoronoi',-1772,1530);f.feature='F1';f.voronoi_dimensions='3D';link(pnt,f.inputs[0]);f.inputs['Scale'].default_value=.096
s=matt(fall(f.outputs['Distance'],.014,.146,-1470,1440,.37),expo.outputs['Fac'],'MULTIPLY',-996,1496)
color_mix('Éphélides',s,'6e3728',69,940)
acc=0.
for j,(x,y,r,k) in enumerate([(136.1,403,2.52,.68),(-111.4,392,2,.52),(149,363,1.56,.52),(127,381,1.3,.47)]):
 d=frontray(x,y);yy=1132-j*298
 n=nd(derma,'VectorMath',-1777,yy);n.operation='DISTANCE';n.inputs[1].default_value=(x,y,d);link(pnt,n.inputs[0])
 w=fall(n.outputs['Value'],.24*r,r*1.35,-1543,yy,k)
 acc=matt(acc,w,'MAXIMUM',-1123+j*191,1138)
color_mix('Grains de beauté',acc,'53221c',282,918)
p.location=(563,303)
next(t for t in pg.nodes if t.type=='OUTPUT_MATERIAL').location=(915,303)
bs(muqueuse).inputs['Emission Color'].default_value=sr('742a22')
bs(muqueuse).inputs['Emission Strength'].default_value=.086

