# Rotation et pulsation indépendantes de la prise, puis naissance d'un second éclat.
rng=random.Random(277)
def kfloat(node,f,v):
 node.default_value=v;node.keyframe_insert(data_path='default_value',frame=f)
def emission(m,keylist):
 v=bs(m).inputs['Emission Strength'];gain=v.default_value
 for f,q in keylist:kfloat(v,f,gain*q)
def rt(o,keys):
 for f,x,y,z in keys:k3(o,'rotation_euler',f,(rad(x),rad(y),rad(z)))
def sz(o,keys):
 for f,s in keys:k3(o,'scale',f,(s,)*3)
def center(o):return sum((V(v) for v in o.bound_box),V())/8.
def inside(n,c,par,point=(0,0,0),kind=None):
 ob=bpy.data.objects.new(n,kind);c.objects.link(ob);ob.parent=par;ob.location=point
 if not kind:ob.empty_display_type='SPHERE';ob.empty_display_size=.016
 return ob
def rebase(o,root,pt):
 # Les sommets de l'étude V4 sont en coordonnées de la main au repos, pivot à l'origine.
 o.parent=root;o.matrix_parent_inverse=Matrix.Translation(-pt)
def rel(q):return V((q[0],-q[2],-q[1]))*U
c0=center(prism)
core=inside('Rotation du prisme',staff,grip,c0-origin)
wheel=inside('Oscillation de l’anneau',staff,grip,c0-origin)
for o in list(staff.objects):
 if o.name.startswith(('Prisme céleste','Prisme • réfraction')):rebase(o,core,c0)
 if o.name.startswith(('Anneau équatorial','Orbite • arête polie')):rebase(o,wheel,c0)
rt(core,[(1,0,0,0),(15,0,-1,12),(37,1,1,94),(56,0,0,201),(73,0,0,281),(144,0,0,410)])
rt(wheel,[(1,0,0,0),(17,-4,4,0),(41,8,14,7),(55,4,9,0),(63,-2,-6,-2),(78,0,0,0),(144,0,0,0)])
pulse=[(1,.54),(13,.55),(24,1.12),(36,1.95),(42,2.89),(48,1.69),(56,2.55),(59,5.15),(63,2.48),(72,1.13),(96,.88),(113,2.04),(144,1.)]
for m in prism.data.materials:emission(m,pulse)
for o in list(staff.objects):
 if o.type=='LIGHT':
  e=o.data.energy
  for f,q in pulse:k3(o.data,'energy',f,e*q**.86)
 if o.name.startswith('Scintillement'):
  a=center(o)
  for f in [1,20,45,63,82,110,144]:
   ph=.12*f+a.z*590
   k3(o,'location',f,rel((3.1*cos(ph),3.7*sin(ph),2*sin(.64*ph))))
# Allègement de la volute d'origine. Le repère suit le creux de la main, la gravité donne la verticale.
root=empty('Filigrane   /   main gauche',None,spell,hand.matrix_world.translation)
root.location=(0,0,0)
co=root.constraints.new('COPY_LOCATION');co.target=hand
vortex=inside('Souffle   /   amplitude',spell,root)
for o in list(spell.objects):
 if o.parent==hand:rebase(o,vortex,palm0)
for f,a,b,c,z,turn in [
 (1,.001,.001,.001,4,0),(49,.001,.001,.001,6,0),(56,.15,.15,.16,6,29),
 (63,.72,.72,.62,4,98),(71,.95,.95,.91,4,166),(83,.69,.69,.59,7,229),(94,.33,.33,.38,11,266),
 (99,.38,.38,.38,9,289),(108,1.08,1.08,.94,5,392),(115,.98,.98,1.12,8,446),
 (130,.79,.79,.94,12,543),(144,.64,.64,.93,12,619)]:
 k3(vortex,'scale',f,(a,b,c));k3(vortex,'location',f,(0,0,z*U));k3(vortex,'rotation_euler',f,(0,0,rad(turn)))
for o in spell.objects:
 if o.type=='LIGHT':
  power=o.data.energy
  for f,e in [(1,0),(52,0),(62,.36),(72,.6),(93,.16),(102,.83),(110,1.68),(122,.86),(144,.54)]:k3(o.data,'energy',f,power*e)
# Gemme et filigranes en vraie géométrie
star=inside('Étoile   /   élévation',spell,root)
for f,x,y,d in [(1,0,-12,1),(57,0,-14,2),(68,0,-43,3),(79,2,-44,0),(94,5,-25,-2),(99,6,-21,-1),(109,7,-46,1),(117,6,-73,0),(127,.5,-91,3),(136,3,-92,1),(144,2,-99,0)]:
 k3(star,'location',f,rel((x,y,d)))
sz(star,[(1,.0001),(57,.0001),(65,.059),(70,.19),(81,.256),(91,.45),(97,.398),(102,.72),(109,1.13),(117,.93),(127,1.),(136,.977),(144,.989)])
jewel=inside('Cristal   /   rotation',spell,star)
def lightmat(n,c,g):
 m=bpy.data.materials.new(n);m.use_nodes=True;m.diffuse_color=(*c,1)
 p=bs(m);p.inputs['Base Color'].default_value=(*c,1);p.inputs['Metallic'].default_value=.28;p.inputs['Roughness'].default_value=.207
 p.inputs['Emission Color'].default_value=(*c,1);p.inputs['Emission Strength'].default_value=g
 return m
cer=lightmat('V5   /   Azur profond',(.002,.128,.187),1.02)
glow=lightmat('V5   /   Éther',(.009,.8,.69),2.71)
white=lightmat('V5   /   Cœur',(.36,1.,.88),8.)
ciel=lightmat('V5   /   Halo',(.019,.71,.67),1.41)
ambre=lightmat('V5   /   Fil d’or',(1.,.604,.227),2.3)
for mat in (cer,glow,white,ciel):
 emission(mat,[(1,.72),(73,1.4),(94,.89),(102,2.2),(108,2.41),(115,1.25),(123,.82),(134,1.14),(144,.94)])
def facette(n,parent,pts,fs,ms,idx):
 me=bpy.data.meshes.new(n);me.from_pydata([V(v)*U for v in pts],[],fs);me.update()
 for m in ms:me.materials.append(m)
 for p,j in zip(me.polygons,idx):p.material_index=j
 return inside(n,spell,parent,kind=me)
q=[(0,0,16.9),(0,0,-16.9)]+[(7.35*cos(i*pi/2),7.35*sin(i*pi/2),0) for i in range(4)]
fs=[j for i in range(4) for j in [(0,i+2,(i+1)%4+2),(1,(i+1)%4+2,i+2)]]
facette('Gemme d’éther',jewel,q,fs,[cer,glow,white,ciel],[1,0,3,2,0,1,2,3])
rt(jewel,[(1,0,0,0),(60,0,0,0),(93,9,6,165),(113,-10,-15,323),(144,6,13,514)])
def filament(n,m,par,fn,r,k=76):
 cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=U;cu.bevel_resolution=2;cu.resolution_u=1
 cu.materials.append(m);sp=cu.splines.new('POLY');sp.points.add(k)
 for i,p in enumerate(sp.points):
  t=i/k;p.co=(*(V(fn(t))*U),1);p.radius=r*(.019+sin(pi*t)**.66)
 return inside(n,spell,par,kind=cu)
loops=inside('Orbite solaire',spell,star)
for i in [0,1]:
 def ribbon(t):
  a=t*T*.83+i*pi;rho=16.78+1.6*t+1.3*i
  return (rho*cos(a),rho*sin(a),6.53*sin(a+.88)+i*1.72)
 filament('Orbite de l’étoile',ambre if i==0 else ciel,loops,ribbon,.443 if not i else .24)
rt(loops,[(1,0,0,0),(69,0,5,0),(106,12,9,161),(125,-4,-8,298),(144,14,5,379)])
light=bpy.data.lights.new('Lueur de l’étoile','POINT');light.use_shadow=False;light.color=(.075,.963,.826);light.shadow_soft_size=.054
inside('Lueur de l’étoile',spell,star,kind=light)
for f,e in [(1,0),(57,0),(68,.067),(83,.12),(96,.17),(103,.45),(109,.93),(116,.35),(127,.25),(139,.27),(144,.23)]:k3(light,'energy',f,e)
# Étincelles montantes, avec une trajectoire et une extinction propres à chaque éclat.
for i in range(26):
 start=rng.uniform(96,111);dur=rng.uniform(17,34);angle=rng.random()*T
 r=rng.uniform(.39,1.09);rise=rng.uniform(6,63)
 p=facette('Escale   /   étincelle',root,[(x*.11,y*.11,z*.116) for x,y,z in q],fs,[white if i%4 else ambre],[0]*8)
 for j in range(7):
  u=j/6;rho=3+(22+14*sin(.7*i))*u**.64;alpha=angle+u*1.57
  k3(p,'location',start+u*dur,rel((rho*cos(alpha),-21-60*min(1,u*2)-rise*u**1.43,rho*sin(alpha))))
 sz(p,[(1,.0001),(start,.0001),(start+.21*dur,r),(start+.69*dur,r*.65),(start+dur,.0001)])
S.frame_set(1);update()
