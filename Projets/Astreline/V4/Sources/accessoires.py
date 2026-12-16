# Les hautes bottes sont reconstruites sur les axes de la jambe de la V3.
mask=bod.vertex_groups.new(name="Sous les bottes")
mask.add([v.index for v in bod.data.vertices if inv(v.co).y>=632],1.,'REPLACE')
md=bod.modifiers.new('Sous les bottes','MASK');md.vertex_group=mask.name;md.invert_vertex_group=True
for s in [-1,1]:
 def conversion(p,s=s):
  x,y,d=p;ny=834.87-(1460+.119*d-y)*.548
  cx,dc=table([(1079,391,148),(1112,389,148),(1166,382,146),(1221,372,144),(1255,365,142),(1281,361,141),(1305,359,138),(1325,357,136),(1344,355,136),(1361,354,137),(1390,354,137)],y)
  return V((s*(47.5+(x-cx)*.612),ny,(d-dc)*.64-5+8*smooth(699,616,ny)))
 before=set(boots.objects)
 legacy.update(C=boots,world=lambda p:W(conversion(p)))
 exec("for i in [0]:\n"+part(lJ," X,Y,an=(354","tails=group"),legacy)
 update();deps=bpy.context.evaluated_depsgraph_get()
 for ob in set(boots.objects)-before:
  if ob.type=='CURVE':
   orig=ob;g=bpy.data.meshes.new_from_object(orig.evaluated_get(deps))
   name=orig.name;bpy.data.objects.remove(orig,do_unlink=True)
   ob=obj(name,g,boots)
   if s>0:g.flip_normals()
  if ob.type=='MESH':
   if s>0:ob.data.flip_normals()
   bind(ob,booty)
  else:weights[ob]='Tibia'+side(s)
# Les ceintures se superposent à l'origine des plis de la jupe.
def ceint(k,a,v,r=0):
 y=[288+4*sin(a-.35),304+17*sin(a)+7*cos(a),326-13*sin(a)+6*cos(a)][k]+(v-.5)*[14,15,17][k]
 return shape(a,y,[9.24,11.44,15.2][k]+r+.77*sin(pi*v)+2.4*smooth(320,340,y))
for k in range(3):
 def bb(u,v,r=0):return ceint(k,T*u,v,r)
 patch('Baudrier en vachette',belt,bb,112,7,[boot,ink,brown][k],softm,2.85,1,.48,True)
 for v in [.021,.979,.128,.874]:
  cord('Lisse' if v<.05 else 'Piqûre',belt,lambda u:bb(u,v,1.56),.62 if v<.05 or v>.94 else .205,welt if v<.05 or v>.94 else seam,softm,147)
 for j in range(18):
  a=j*T/18+.053
  if k==1 and min(j,18-j)<3:continue
  ball('Œillet',belt,ceint(k,a,.5,1.63),(1.54,1.52,1.54),welt,softm)
  ball('Grain',belt,ceint(k,a,.5,1.685),(.73,.73,.73),brass,softm)
 for a in ((-1.11,1.11,2.62,-2.62) if k!=1 else (-.65,2.1,-1.51)):
  patch('Passant',belt,lambda u,v:ceint(k,a+.113*(u-.5),1.2*v-.1,2.35),5,7,boot if k else brown,softm,1.81,1,.54)
  for v in (0,1):ball('Rivet',belt,ceint(k,a,v,3.83),(1.07,1.08,1.07),gold,softm)
ringbuckle('Boucle du bas',belt,ceint(2,.158,.5,3.5),17.9,19.5,-11,11,softm)
ringbuckle('Boucle de flanc',belt,ceint(1,1.21,.5,3.45),15,17,14,66,softm)
p=V((0,287,81.97))
for r,m,w,z in [(14,brass,2.47,0),(14.6,goldp,.67,2.11),(12.48,gold,1.15,1.02)]:
 oval('Anneau solaire',belt,p+V((0,0,z)),(r,0,0),(0,r,0),w,m,softm)
for i in range(8):
 a=i*pi/4
 def needle(t):return p+V((sin(a),cos(a),0))*(9.6+t*(10 if i%2==0 else 7))+V((0,0,1.83))
 cord('Pointe de boussole',belt,needle,lambda t:2.12*sin(pi*t)**.86+.12,gold,softm,10,5)
for s in [-1,1]:
 patch('Attache',belt,lambda u,v:ceint(0,s*(.168+.335*u),v,5.21),12,5,ink,softm,2,1,.56)
 ball('Rivet',belt,ceint(0,s*.422,.5,6.83),(1.62,1.6,1.65),gold,softm)
# Reprise de la maroquinerie de la première étude.
legacy.update(C=bag,world=lambda p:W((V(p)-V((430,640,153)))*.58+V((-87,378,54))))
exec(part(lP,'def strap3','def circbelt')+part(lP,'rot=Matrix.Rotation(rad(14)','phial=group'),legacy)
legacy.update(world=lambda p:W((V(p)-V((490,668,223)))*.58+V((-55,396,98))))
exec(part(lP,'for y in [628,704]','C=waist'),legacy)
for ob in bag.objects:weights[ob]='Bassin'
for j,(a,q,en) in enumerate([(-1.32,(-72,322,44),(-96,349,50)),(-.939,(-56,325,70),(-73,357,65)),(-.55,(-39,328,86),(-51.5,364,97))]):
 q=V(q);st=ceint(0,a,.13,2.45)
 def bracept(u,v,r=0):
  a,b=spl([(0,0),(1,1)],v)[:2]
  p=spl([st,ceint(1,[-1.32,-.939,-.55][j],.88,3.23),q-V((0,6,0)),q+V((0,6,0)),V(en)],v)
  return V(p)+V((1,.36,.25))*(u-.5)*9+V((-.35,0,1))*r
 patch('Suspente',bag,bracept,5,26,ink,'Bassin',2.24,1,.54)
 for u in (.09,.91):cord('Piqûre',bag,lambda t:bracept(u,t,1.2),.28,seam,'Bassin',32)
 oval('Maille de baudrier',bag,q+V((0,0,1.9)),(5.71,1.35,1.9),(-2.85,8.48,1),1.52,gold,'Bassin')
 gem('Rivet émaillé',bag,bracept(.5,.31,2.22),3.6,6.38,2.54,'Bassin',13,-22)
oval('Bélière',bag,(-51.5,365,98),(4,1,0),(-1,5,0),1.35,gold,'Bassin')
gem('Rochet',bag,(-50,357,99),3.9,5.5,3.12,'Bassin',10,-12)

