
# Superposition calculée sur la cage réelle. Le relief du trait est volontairement submillimétrique.
eyescol.hide_render=True
mouthcol.hide_render=True
clay=mat('Contrôle | Argile','a99e98',.63);clay2=mat('Contrôle | Lèvre','9a847b',.57)
for i in range(len(head.data.materials)):head.data.materials[i]=clay2 if i==1 else clay
def wire():
 b=bmesh.new();b.from_mesh(head.data)
 b.verts.ensure_lookup_table();b.verts.index_update();b.normal_update()
 blu=mat('Contrôle | Trace','342c2b',.69)
 ed=mat('Contrôle | Boucles','872e1d',.54)
 # points de la surface limite de Catmull-Clark correspondant à chaque sommet
 pp=[]
 for v in b.verts:
  if v.is_boundary:
   q=(4*v.co+sum([e.other_vert(v).co for e in v.link_edges if e.is_boundary],V()))/6
  else:
   n=len(v.link_edges)
   sum1=sum((e.other_vert(v).co for e in v.link_edges),V())
   sum2=sum((l.link_loop_next.link_loop_next.vert.co for l in v.link_loops),V())
   q=(n*n*v.co+4.*sum1+sum2)/(n*(n+5))
  pp.append(q+v.normal*.000076)
 def branch(e,v):
  if len(v.link_edges)!=4 or v.is_boundary:return 
  for q in v.link_edges:
   if q!=e and not set(e.link_faces)&set(q.link_faces):return q
 seen=set();cu=bpy.data.curves.new('Cage','CURVE');cu.dimensions='3D';cu.bevel_depth=.000082;cu.bevel_resolution=1;cu.resolution_u=2
 cu.materials.append(blu);cu.materials.append(ed)
 for e in b.edges:
  if e in seen:continue
  seen.add(e);chain=[]
  for vt in e.verts:
   vv=vt;ee=e;pts=[]
   while True:
    pts.append(vv.index)
    ee=branch(ee,vv)
    if ee is None or ee in seen:break
    seen.add(ee);vv=ee.other_vert(vv)
   chain+=pts;chain.reverse()
  line0=cu.splines.new('POLY');line0.points.add((len(chain)-1)*2)
  if chain[0]==chain[-1] and chain[0]>10800:line0.material_index=1
  for i,ix in enumerate(chain):
   p=pp[ix];p0=line0.points[i*2];p0.co=(*p,1.)
   p0.radius=.84 if ix>=len(head.data.vertices)-10500 else 1.06
   if i<len(chain)-1:
    q=pp[chain[i+1]]
    prev=pp[chain[i-1]] if i>0 else p+p-q
    nxt=pp[chain[i+2]] if i<len(chain)-2 else q+q-p
    mid=(p+q)*.5625-(prev+nxt)*.0625
    p1=line0.points[i*2+1];p1.co=(*mid,1.);p1.radius=p0.radius
 b.free();o=obj('Maillage de contrôle',cu,studio);o.visible_shadow=False
 return cu
if mode.startswith('trace'):
 wire()
 capture(mode+'0',24,670,1200,7,(0,355,34),w=1030)
 capture(mode+'1',71,240,850,8,(177,372,-57),w=700)
if mode.startswith('terre'):
 for i,a in enumerate((0,48,90)):
  capture(mode+str(i),a,682,812,7,(0,337,14),w=720)

