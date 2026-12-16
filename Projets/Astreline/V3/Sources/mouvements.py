def neckwt(q,tg):
 x,y,d=q;v=H(x,y,d)
 if tg.startswith('Pavillon'):return unit('Tête')
 w=smooth(-107,131,d)
 top=477+75*w;bottom=673+36*w
 f=smooth(top,bottom,y)*smooth(148,52,d)
 a=.55*smooth(172,134,v.y)
 wt=mixw(unit('Tête'),tween('Thorax','Cou',a),f)
 return wt
pts=[H(*q) for q in P3]
head=mesh('Tête • Astreline | peau continue',facecol,pts,G3,derma,2,[neckwt(q,tg) for q,tg in zip(P3,tag)],orient=True,colors=C3)
head.data.materials.append(rouge);head.data.materials.append(muqueuse)
head.data.polygons.foreach_set('material_index',np.array(kind,'i'))
def cleanmesh():
 components(head.data)
 me=head.data;vs=[loc(v.co) for v in me.vertices]
 tri=BVHTree.FromPolygons(vs,G3)
 cc=tri.overlap(tri);bad=[(i,j) for i,j in cc if i<j and not set(G3[i])&set(G3[j])]
 print('COLLISIONS',len(bad),flush=True)
 from collections import Counter
 print(Counter((tag[G3[i][0]],tag[G3[j][0]]) for i,j in bad),flush=True)
 for i,j in bad[::max(1,len(bad)//12)][:14]:print(i,j,[tuple(round(x,1) for x in vs[a[0]]) for a in [G3[i],G3[j]]])
 st=set()
 for e in me.edges:
  i,j=e.vertices
  if (vs[i]-vs[j]).length<.031:st.add((i,j))
 print('Doublons',len(st),'mesure',min((vs[e.vertices[0]]-vs[e.vertices[1]]).length for e in me.edges))
cleanmesh()
for name,indices in zones.items():
 vgroup=head.vertex_groups.new(name='Sélection • '+name)
 vgroup.add(indices,1,'REPLACE')
for o,b in weights.items():
 if b:
  o.parent=rig;o.parent_type='BONE';o.parent_bone=b;o.matrix_parent_inverse=(pb[b].matrix@Matrix.Translation((0,pb[b].bone.length,0))).inverted()
 else:
  o.parent=rig;mm=o.modifiers.new('Astreline   ·   déformation','ARMATURE');mm.object=rig;mm.use_deform_preserve_volume=True;o.modifiers.move(len(o.modifiers)-1,0)
update()


# Morphologies différentielles pour les commandes de la V2.
def expression(i,p,n):
 x,y,d=p;X=abs(x)
 if n.startswith('Cligner'):
  if (x>0)==n.endswith('L') and i in closed:return closed[i]
  return p
 if d<25 or tag[i].startswith('Pavillon'):return p
 if n.startswith(('Hausser','Froncer')):return browmotion(p,n)
 jaw=mouthwt.get(i,0)
 w=ga((X-61)/34)*ga((y-502)/37)*smooth(113,200,d)
 if n=='Sourire':
  c=ga((X-109)/36)*ga((y-392)/29)*smooth(92,163,d)
  corner=ga((x*x-61*61)/4300)*ga((y-502)/40)*smooth(98,198,d)
  return V((x+x*.126*w,y-15.15*corner-3.27*c,d-3.92*corner+3.1*c))
 if n=='Moue':return V((x-x*.126*w,y+12.7*w,d+4.4*w))
 if n=='Arrondir':
  r=ga(x/69)*ga((y-501)/45)*smooth(137,214,d)
  return V((x*(1-.46*r),y+r*(10.3*jaw+.12*(y-500)),d+14*r))
 if n=='Mâchoire':
  t=smooth(443,567,y)*smooth(34,191,d)
  r=ga(x/59)*ga((y-502)/42)*smooth(145,194,d)
  return V((x*(1-.026*t),y+31.7*t+r*(12.6*jaw+1.35),d-16.6*t+.6*jaw*r))
for prop in ['Cligner.R','Cligner.L','Hausser.R','Hausser.L','Froncer.R','Froncer.L','Sourire','Mâchoire','Moue','Arrondir']:
 key(head,prop,[H(*expression(i,p,prop)) for i,p in enumerate(P3)],prop)
for skey,prop in driven:
 dr=skey.driver_add('value').driver;dr.type='SUM'
 v=dr.variables.new();v.name='a';v.type='SINGLE_PROP';v.targets[0].id=rig;v.targets[0].data_path='["'+prop+'"]'
S.frame_set(1);update()
print('Rig',len(pb),'os, commandes',len(driven),'pilotes de forme')
print('Bouche repos',rig['Mâchoire'],'Clignement repos',rig['Cligner.L'])

mod('peau')
