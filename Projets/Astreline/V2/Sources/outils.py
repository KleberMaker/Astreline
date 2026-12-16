T=2*pi;U=1.75/810.;F=107./577.
def W(p):
 x,y,d=p;return V((x*U,-d*U,(836-y)*U))
def inv(q):return V((q.x/U,836-q.z/U,-q.y/U))
def H(x,z,d):return V((x*F,26+(z-37)*F,14+d*F))
def sat(t):return min(1.,max(0.,t))
def mx(a,b,t):return a+(b-a)*t
def smooth(a,b,t):t=sat((t-a)/(b-a));return t*t*(3.-2*t)
def ga(t):return exp(-t*t)
def blend(a,b,t):return tuple(mx(x,y,t) for x,y in zip(a,b))
def spl(p,t):
 n=len(p)-1;u=sat(t)*n;i=max(0,min(n-1,int(u)));t=u-i
 a,b,c,d=p[max(0,i-1)],p[i],p[i+1],p[min(n,i+2)]
 return tuple(y+.5*t*(z-x+t*(2*x-5*y+4*z-w+t*(3*(y-z)+w-x))) for x,y,z,w in zip(a,b,c,d))
def table(tab,v):
 if v<=tab[0][0]:return tab[0][1:]
 if v>=tab[-1][0]:return tab[-1][1:]
 i=0
 while tab[i+1][0]<v:i+=1
 a,b,c,d=tab[max(0,i-1)],tab[i],tab[i+1],tab[min(i+2,len(tab)-1)]
 l=c[0]-b[0];t=(v-b[0])/l
 return tuple(y+(z-y)*t*t*(3-2*t)+t*(1-t)*l*((z-x)*(1-t)/(c[0]-a[0])-(w-y)*t/(d[0]-b[0])) for x,y,z,w in zip(a[1:],b[1:],c[1:],d[1:]))
def sr(h):return tuple(((int(h[i:i+2],16)/255+.055)/1.055)**2.4 for i in [0,2,4])+(1.,)
def coll(n,par=None):
 c=bpy.data.collections.new(n);(par if par!=None else S.collection).children.link(c);return c
char=coll('ASTRELINE   /   V2  ·  Personnage')
controls=coll('00   Animation',char)
facecol=coll('01   Visage et cou',char)
eyescol=coll('02   Regard et sourcils',char)
mouthcol=coll('03   Dentition et bouche',char)
haircol=coll('04   Coiffure   ·   masquer ici',char)
hairmain=coll('04a   Mèches et chignon',haircol)
braidcol=coll('04b   Tresse',haircol)
body=coll('05   Corps   ·   base graphite',char)
hands=coll('06   Mains',char);feet=coll('07   Pieds',char)
seams=coll('08   Coutures',char)
studio=coll('STUDIO   /   Présentation')
def obj(n,data,c):
 o=bpy.data.objects.new(n,data);c.objects.link(o);return o
def bs(m):return next(n for n in m.node_tree.nodes if n.type=='BSDF_PRINCIPLED')
def nd(m,ty,x,y):
 n=m.node_tree.nodes.new('ShaderNode'+ty);n.location=(x,y);return n
def mat(n,h,r=.45,met=0,e=0,bump=None,sheen=0,coat=0,paint=False,skin=False):
 m=bpy.data.materials.new(n);m.use_nodes=True;m.diffuse_color=sr(h);p=bs(m);p.location=(50,180);L=m.node_tree.links.new
 for k,v in [('Base Color',sr(h)),('Roughness',r),('Metallic',met),('Coat Weight',coat),('Sheen Weight',sheen),('Specular IOR Level',.31)]:p.inputs[k].default_value=v
 if skin:
  p.inputs['Subsurface Weight'].default_value=.092;p.inputs['Subsurface Scale'].default_value=.0028;p.inputs['Subsurface Radius'].default_value=(1,.39,.2)
 if e:p.inputs['Emission Color'].default_value=sr(h);p.inputs['Emission Strength'].default_value=e
 col=None
 if paint:
  t=nd(m,'VertexColor',-950,485);t.layer_name='Pigment';col=t.outputs[0]
 if bump:
  rate,st,depth=bump
  tex=nd(m,'TexCoord',-1500,125)
  no=nd(m,'TexNoise',-1150,30);L(tex.outputs['Object'],no.inputs[0]);no.inputs['Scale'].default_value=rate;no.inputs['Detail'].default_value=2.7;no.inputs['Roughness'].default_value=.6
  nn=nd(m,'Bump',-315,-165);nn.inputs['Strength'].default_value=st;nn.inputs['Distance'].default_value=depth
  L(no.outputs[0],nn.inputs['Height']);L(nn.outputs[0],p.inputs['Normal'])
  rr=nd(m,'MapRange',-650,-3);L(no.outputs[0],rr.inputs[0]);rr.inputs['To Min'].default_value=r-.116;rr.inputs['To Max'].default_value=r+.116;L(rr.outputs[0],p.inputs['Roughness'])
  f=nd(m,'TexNoise',-1190,-394);f.inputs['Scale'].default_value=120;f.inputs['Detail'].default_value=4.2;L(tex.outputs['Object'],f.inputs[0])
  mix=nd(m,'MixRGB',-510,371);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=.20 if skin else .29;L(f.outputs[0],mix.inputs[2])
  if col:L(col,mix.inputs[1])
  else:mix.inputs[1].default_value=sr(h)
  col=mix.outputs[0]
 if col:L(col,p.inputs[0])
 return m
skin=mat('Carnation   ·   pêche','ca8a70',.48,bump=(1950,.148,.00019),skin=True)
derma=mat('Teint   ·   pommettes et fard','cb8b70',.47,bump=(1770,.227,.000245),skin=True,paint=True)
fard=mat('Rouge à lèvres   ·   bois de rose','bd7267',.38,coat=.11,bump=(1580,.116,.00021),paint=True,skin=True)
brow=mat('Sourcils   ·   moka','392322',.58,bump=(685,.14,.00017))
kh=mat('Khôl','1c1015',.54)
cils=mat('Cils   ·   brun noir','1b0e13',.42)
corn=mat('Iris   ·   aigue-marine','409d98',.21,paint=True,coat=.03)
bs(corn).inputs['Specular IOR Level'].default_value=.06
white=mat('Sclérotique   ·   craie','c4afaa',.38,coat=.05)
wet=mat('Ligne humide','b86f60',.26,coat=.3)
rim=mat('Pli cutané','814e40',.64)
black=mat('Occlusion   ·   bouche','32161a',.77)
gum=mat('Gencive','8e4143',.57)
enamel=mat('Émail','eee3cd',.34,coat=.24)
nail=mat('Ongles   ·   naturel','d99b88',.36,skin=True,coat=.22)
spec=mat('Reflet   ·   blanc chaud','fff3df',.13,e=1.25)
fabric=mat('Graphite   ·   maille seconde peau','332d38',.63,bump=(840,.261,.00029),sheen=.13)
panel=mat('Graphite   ·   empiècements','2d2832',.58,bump=(769,.227,.00033),sheen=.13)
thread=mat('Graphite   ·   satin de couture','423845',.47,bump=(985,.15,.00022),sheen=.12)
fold=mat('Graphite   ·   bord creux','19151d',.59)
weights={};driven=[];anchors={}
def unit(name):return {name:1.}
def tween(a,b,t):
 if t<=0:return unit(a)
 if t>=1:return unit(b)
 return {a:1.-t,b:t}
def mixw(a,b,t):
 return {g:(1-t)*a.get(g,0)+t*b.get(g,0) for g in set(a)|set(b)}
def weightmap(o,bones):
 if bones==None:return
 if isinstance(bones,str):weights[o]=bones;return
 groups={}
 for i,row in enumerate(bones):
  for g,w in row.items():
   if w>1e-6:groups.setdefault(g,{}).setdefault(round(w,5),[]).append(i)
 for g,d in groups.items():
  vg=o.vertex_groups.new(name=g)
  for w,ix in d.items():vg.add(ix,w,'REPLACE')
 weights[o]=''
def mesh(n,c,v,f,m,sub=0,bones=None,flip=False,orient=False,colors=None,th=0,ws=False,sm=True):
 me=bpy.data.meshes.new(n);me.from_pydata([tuple(q) for q in v] if ws else [W(q) for q in v],[],[k[::-1] for k in f] if flip else f);me.update()
 if orient:
  bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(me);bm.free()
 o=obj(n,me,c)
 if m:me.materials.append(m)
 if sm:me.polygons.foreach_set('use_smooth',np.ones(len(me.polygons),bool))
 if colors is not None:
  ca=me.color_attributes.new(name='Pigment',type='FLOAT_COLOR',domain='POINT');ca.data.foreach_set('color',np.asarray(colors,'f').ravel())
 weightmap(o,bones)
 if sub:
  mo=o.modifiers.new('Surface de subdivision','SUBSURF');mo.levels=min(1,sub);mo.render_levels=sub;mo.show_only_control_edges=True
 if th:
  mo=o.modifiers.new('Épaisseur','SOLIDIFY');mo.thickness=th*U;mo.offset=0
 return o
def faces(nx,ny,wrap=False):
 k=nx if wrap else nx+1
 return [(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for j in range(ny) for i in range(nx)]
def grid(n,c,fn,nx,ny,m,wrap=False,flip=True,**kw):
 pts=[fn(i/nx,j/ny) for j in range(ny+1) for i in range(nx if wrap else nx+1)]
 return mesh(n,c,pts,faces(nx,ny,wrap),m,flip=flip,**kw)
def uv(n,c,q,r,m,bone,rot=None,nu=28,nv=18,sub=0):
 def fn(u,v):
  a=u*T;b=(v-.5)*pi;l=V((cos(b)*sin(a)*r[0],sin(b)*r[1],cos(b)*cos(a)*r[2]))
  return V(q)+(rot@l if rot!=None else l)
 return grid(n,c,fn,nu,nv,m,True,bones=bone,sub=sub)
def axes(t,front=(0,0,1)):
 t=t.normalized();a=t.cross(V(front))
 if a.length<.00001:a=t.cross(V((0,1,0)))
 if a.length<.00001:a=t.cross(V((1,0,0)))
 a.normalize();return a,a.cross(t).normalized()
def tubegeom(ps,r,N=8,front=(0,0,1),flute=None,cap=True):
 pts=[V(x) for x in ps];vs=[];cnt=len(ps);b=V(front)
 for i,p in enumerate(pts):
  t=pts[min(i+1,cnt-1)]-pts[max(i-1,0)];a,b=axes(t,b)
  x=r[i] if isinstance(r,list) else r
  w,h=x if isinstance(x,tuple) else (x,x)
  for j in range(N):
   an=T*j/N;f=flute(i/(cnt-1),an) if flute else 1
   vs.append(p+(a*w*sin(an)+b*h*cos(an))*f)
 fs=faces(N,cnt-1,True)
 if cap:fs.extend([tuple(range(N)),tuple(range((cnt-1)*N,cnt*N))[::-1]])
 return vs,[f[::-1] for f in fs]
def tube(n,c,pts,r,m,bone,N=8,sub=0,front=(0,0,1),flute=None,cap=True):
 vs,fs=tubegeom(pts,r,N,front,flute,cap)
 if callable(bone):bone=[bone(i/(len(pts)-1),q) for i,q in enumerate(pts) for _ in range(N)]
 return mesh(n,c,vs,fs,m,sub=sub,bones=bone)
def line(n,c,fn,w,m,bone,k=38,N=8,sub=0,front=(0,0,1)):
 return tube(n,c,[fn(i/k) for i in range(k+1)],[w(i/k) for i in range(k+1)] if callable(w) else w,m,bone,N,sub,front)
def curves(n,c,paths,rs,m,bone):
 cu=bpy.data.curves.new(n,'CURVE');cu.dimensions='3D';cu.bevel_depth=U;cu.bevel_resolution=1;cu.resolution_u=2
 for ps,r in zip(paths,rs):
  q=cu.splines.new('POLY');q.points.add(len(ps)-1)
  for i,p in enumerate(ps):q.points[i].co=(*W(p),1.);q.points[i].radius=r[i] if isinstance(r,list) else r
 cu.materials.append(m);o=obj(n,cu,c);weights[o]=bone;return o
def side(s):return '.L' if s>0 else '.R'
def key(o,name,coords,prop=None,neg=0.):
 if not o.data.shape_keys:o.shape_key_add(name='Repos')
 sk=o.shape_key_add(name=name,from_mix=False)
 a=np.array(coords,'f')*np.array([U,-U,-U],'f');a=a[:,[0,2,1]];a[:,2]+=836*U
 sk.data.foreach_set('co',a.ravel())
 sk.slider_min=neg;sk.value=0.
 if prop:driven.append((sk,prop))
 return sk
def cat(ps,k):return [spl(ps,i/k) for i in range(k+1)]
def ormesh(ps,pars,m,n,c,bone,turns=16):
 return tube(n,c,[V(q[:3]) for q in ps],[(q[3],q[4]) for q in ps],m,bone,turns,1)

