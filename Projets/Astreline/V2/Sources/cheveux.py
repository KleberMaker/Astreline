# Implantation, mèches et torsades. Relevés sur la planche coiffure.
haircols=['311d1c','412522','392120','482a25','35201f','2b1919']
strand=mat('Chevelure   ·   reflets tabac','372020',.46,bump=(598,.092,.000137),sheen=.115,paint=True)
bs(strand).inputs['Specular IOR Level'].default_value=.214
# Champ cylindrique de stries, solidaire des mèches même en flexion
ht=nd(strand,'Attribute',-1530,949);ht.attribute_name='Fibres'
hnoise=nd(strand,'TexNoise',-1150,990);hnoise.inputs['Scale'].default_value=38;hnoise.inputs['Detail'].default_value=2.3;hnoise.inputs['Roughness'].default_value=.64
hl=strand.node_tree.links.new;hl(ht.outputs['Vector'],hnoise.inputs[0])
hr=nd(strand,'MapRange',-884,825);hl(hnoise.outputs[0],hr.inputs[0]);hr.inputs['From Min'].default_value=.21;hr.inputs['From Max'].default_value=.82;hr.inputs['To Min'].default_value=.27;hr.inputs['To Max'].default_value=1.89
hm=nd(strand,'MixRGB',-268,701);hm.blend_type='MULTIPLY';hm.inputs[0].default_value=.91
bp=bs(strand);hl(bp.inputs[0].links[0].from_socket,hm.inputs[1]);hl(hr.outputs[0],hm.inputs[2]);hl(hm.outputs[0],bp.inputs[0])
hb=nd(strand,'Bump',-151,-371);hb.inputs['Distance'].default_value=.000215;hb.inputs['Strength'].default_value=.30;hl(hnoise.outputs[0],hb.inputs['Height']);hl(bp.inputs['Normal'].links[0].from_socket,hb.inputs['Normal']);hl(hb.outputs[0],bp.inputs['Normal'])
sous=mat('Sous-couche   ·   racines','241718',.52,bump=(457,.11,.0003))
fibres=[mat('Fibre   ·   '+k,c,.43,sheen=.08) for k,c in zip(['brune','acajou','satin','cuivre'],['1d1112','492f2b','644032','764632'])]
HF=1.285*F
def hp(x,y,d):return H(1.285*(x-326),326+1.285*(y-297),1.285*d)
def capfn(u,v):
 a=T*u;ay=abs(atan2(sin(a),cos(a)))
 bot=table([(0,180),(.28,163),(.74,170),(1.,208),(1.21,239),(1.53,296),(1.78,329),(2.07,508),(2.67,536),(pi,538)],ay)[0]
 z=mx(38,bot,v)
 w,f,b=table(skull,z);ct=mx((f+b)*.5,-11,smooth(114,256,z)*smooth(568,454,z))
 return H((w+7.5)*sin(a),z-4,ct+((f-ct+7.5)*cos(a)**.784 if cos(a)>0 else (ct-b+11)*cos(a)))
grid('Implantation',hairmain,capfn,100,35,sous,True,bones='Tête',th=1.2)
hpaths=[[] for _ in fibres];hrs=[[] for _ in fibres]
def ribbon(n,pts,ix=0,front=(0,0,1),c=hairmain,bone='Tête',br=False,detail=1):
 nn=(len(pts)-1)*(3 if len(pts)>24 else 7);N=44 if detail else 24
 rows=cat(pts,nn);ps=[V(p[:3]) for p in rows];rs=[(max(.012,p[3]),max(.013,p[4])) for p in rows]
 def ridge(t,a):
  a+=.21*sin(t*4.4)
  return 1+.023*sin(7*a+.5)+.018*cos(14*a+.57)+.007*cos(19*a+.76)+.016*sin(3*a+1)
 vs,fs=tubegeom(ps,rs,N,front,ridge)
 col=sr(haircols[ix]);cl=[]
 for i,pt in enumerate(ps):
  t=i/nn;scale=.73+.38*sin(pi*t)**.53
  for j in range(N):
   a=T*j/N+.21*sin(t*4.4);r=scale*(.95+.13*sin(7*a+.5)+.14*cos(14*a+.57)+.12*sin(19*a)+.14*sin(3*a+1))
   cl.append((col[0]*r,col[1]*r,col[2]*r,1))
 def wt(i):return bone(i/nn,ps[i]) if callable(bone) else unit(bone)
 wg=[wt(i) for i in range(nn+1) for j in range(N)] if callable(bone) else bone
 o=mesh(n,c,vs,fs,strand,bones=wg,colors=cl,sub=1 if detail else 0)
 cv=o.data.attributes.new('Fibres','FLOAT_VECTOR','POINT')
 ratio=min(2.4,max(.5,max(x[0] for x in rs)/4.3))
 axis=np.arange(N)*T/N
 tpar=np.arange(nn+1)/nn
 arg=axis[None,:]+.11*np.sin(tpar[:,None]*4.4)
 cv.data.foreach_set('vector',np.stack([ratio*np.cos(arg),ratio*np.sin(arg),np.repeat(tpar[:,None]*.16,N,axis=1)],-1).astype('f').ravel())
 # Fibres sculptées suivant le repère transporté de la mèche
 tiny=[];tf=[];tw=[];fc=[]
 for l in range(54 if detail else 15):
  a0=N*(l+rng.random())/(54 if detail else 15);sway=rng.uniform(-1.3,1.3);phase=rng.uniform(0,T)
  j0=rng.randint(0,int(nn*.14));j1=nn-rng.randint(0,int(nn*.22))
  idx=rng.choices([0,1,2,3],weights=[38,31,26,5])[0]
  fac=rng.uniform(1.002,1.022) if l%15 else rng.uniform(1.018,1.065)
  size=rng.uniform(.036,.082) if detail else rng.uniform(.018,.034)
  path=[];rr=[]
  for i in range(j0,j1+1):
   t=i/nn;at=a0+sway*(t-.5)-.21*N/T*sin(t*4.4)+.158*sin(10*t+phase);j=math.floor(at)
   q=vs[i*N+j%N].lerp(vs[i*N+(j+1)%N],at-j)
   path.append(ps[i]+(q-ps[i])*fac)
   rr.append(size*(.06+.94*abs(sin(pi*(i-j0)/(j1-j0)))**.45))
  if not callable(bone):
   hpaths[idx].append(path);hrs[idx].append(rr)
  elif l%2==0:
   a,b=tubegeom(path,rr,4);tf.extend(tuple(len(tiny)+k for k in f) for f in b);tiny.extend(a);tw.extend(wt(i) for i in range(j0,j1+1) for j in range(4));fc.extend([idx]*len(b))
 if tiny:
  fobj=mesh(n+'   ·   éclats',c,tiny,tf,fibres[0],bones=tw)
  for m in fibres[1:]:fobj.data.materials.append(m)
  fobj.data.polygons.foreach_set('material_index',np.array(fc,'i'))
 return o
def lock(pts,ix=0,name='Volume',front=(0,0,1),fine=0):
 return ribbon(name,[(*hp(*p[:3]),p[3]*HF,(p[4] if len(p)>4 else p[3]*.81)*HF) for p in pts],ix,front,detail=not fine)
# Couronne et grandes coques
for i in range(5):
 lock([(338+11*i,170-6*i,164-6*i,11),(339+17*i,117,185-7*i,36),(314+26*i,71+i*4,134,40),(295+36*i,59+9*i,30,39),(289+32*i,81+12*i,-110,40),(276+37*i,142+11*i,-199,41),(310,251,-215,28)],i%3,'Couronne',front=(0,-1,.3))
lock([(349,181,183,12),(375,124,201,31),(361,70,169,34),(301,46,99,21),(250,63,69,14),(204,118,52,4)],1,'Bouffant')
lock([(349,179,187,8),(380,138,205,20),(374,97,209,24),(339,57,195,26),(291,51,168,22),(242,68,124,26),(217,106,108,14)],2,'Raie')
lock([(346,168,178,15),(392,119,164,29),(403,73,125,24),(368,39,77,18),(302,36,64,12),(268,64,44,5)],1,'Raie')
lock([(359,171,170,11),(403,135,152,28),(422,83,96,26),(392,58,18,26),(363,52,-63,22),(381,78,-110,16)],0,'Tempe')
lock([(361,175,178,14),(425,129,114,27),(425,101,44,29),(421,100,-64,28),(387,131,-162,39),(328,191,-206,9)],2,'Tempe')
lock([(350,62,120,3),(307,22,116,7),(270,32,123,6),(237,70,109,3),(227,98,90,.5)],3,'Arceau')
lock([(380,104,181,4),(348,39,190,10),(287,26,165,11),(218,54,112,12),(182,112,77,3)],1,'Arceau')
# Côté de la tresse
lock([(333,158,179,15),(304,98,189,37),(235,100,177,39),(165,138,101,33),(134,206,49,26),(179,294,-95,30),(245,364,-131,37)],0,'Frange')
lock([(322,148,185,12),(284,111,203,32),(234,136,208,37),(166,190,172,40),(118,243,76,28),(142,298,-21,23),(200,335,-103,10)],1,'Frange')
lock([(340,175,189,7),(326,137,208,28),(283,150,214,31),(239,210,215,35),(182,253,176,32),(118,238,122,21),(120,181,98,10),(145,157,87,1)],0,'Bandeau')
lock([(335,169,194,10),(306,130,220,19),(268,167,229,22),(222,231,229,29),(172,266,206,28),(118,264,163,22),(81,239,130,10),(98,204,121,.3)],3,'Bandeau')
lock([(328,147,213,6),(287,145,226,14),(258,189,248,14),(228,231,250,10),(161,268,230,8),(94,252,159,3),(81,222,128,.3)],1,'Bandeau')
lock([(338,184,184,7),(349,136,218,23),(312,106,240,26),(253,126,244,27),(192,156,214,23),(147,149,162,20),(131,107,117,7),(179,76,97,.4)],0,'Volute frontale')
lock([(355,155,192,6),(352,110,211,15),(311,98,238,20),(236,116,256,22),(183,128,237,17),(151,109,211,.4)],3,'Volute frontale')
lock([(326,109,219,7),(270,83,193,23),(212,87,157,21),(170,128,121,15),(185,158,94,5)],1,'Volute frontale')
lock([(307,83,189,4),(238,54,181,8),(195,67,156,10),(163,140,120,6),(197,165,107,.2)],2,'Volute frontale')
lock([(278,152,209,4),(262,200,223,6),(252,244,229,4),(229,269,225,2),(211,273,213,.2)],0,'Accroche-cœur',fine=1)
# Côté dégagé
for i in range(4):
 lock([(365,169,163,11),(411+i*4,145+i*13,145,19),(451+i*7,145+i*26,95,24),(469+i*6,151+i*34,1,32),(466,192+i*42,-96,37),(398,227+i*49,-179,36),(340,250+i*50,-195,12)],(i+1)%3,'Pli latéral')
lock([(363,177,170,5),(414,175,159,17),(464,202,120,18),(518,236,99,13),(534,270,57,8),(501,316,24,.4)],1,'Arceau')
lock([(379,177,155,5),(427,169,172,14),(469,195,172,14),(512,222,122,10),(531,251,45,.4)],3,'Arceau')
lock([(379,179,167,7),(418,190,159,16),(450,234,138,22),(491,271,94,18),(492,313,28,12),(462,346,0,2)],0,'Tempe')
lock([(410,183,151,6),(452,219,149,13),(485,281,136,9),(495,325,124,4),(521,339,110,.25)],2,'Tempe')

# Mèches libres et vrilles
for pts,i in [
 ([(199,224,124,11),(194,287,145,15),(199,340,141,12),(180,378,126,11),(150,410,111,10),(153,452,84,6),(183,473,61,.12)],1),
 ([(205,229,148,5),(201,281,159,9),(210,345,164,5),(200,368,147,3),(182,389,142,.15)],2),
 ([(194,286,136,2),(188,341,151,3),(171,383,124,3),(147,429,122,4),(162,458,101,.15)],3),
 ([(432,206,125,7),(456,259,130,13),(465,318,114,13),(491,353,94,11),(524,405,53,10),(514,455,65,7),(474,503,98,3),(482,543,81,.14)],1),
 ([(442,211,148,2),(463,295,136,4),(479,340,109,4),(529,396,73,4),(535,430,66,2),(506,468,80,.12)],3),
 ([(473,281,67,10),(491,338,62,11),(478,388,69,6),(450,430,92,3),(444,463,84,1.8),(462,478,61,.15)],2),
 ([(133,186,37,11),(99,219,23,11),(114,268,18,19),(76,299,28,12),(66,336,28,9),(96,365,20,2)],1),
 ([(183,242,104,17),(132,274,113,22),(108,319,105,19),(97,361,87,9),(110,390,64,3)],0),
 ([(176,267,125,11),(144,312,147,15),(90,346,110,7),(85,362,105,1)],3),
 ([(142,294,69,15),(104,344,61,17),(107,376,54,10),(71,419,50,9),(70,461,64,6),(119,488,83,.2)],1),
 ([(152,317,71,6),(108,364,55,7),(64,408,82,3),(61,450,98,1.3),(87,478,102,.12)],3)]:
 lock(pts,i,'Mèche libre',fine=max(q[3] for q in pts)<8)
# Coques repliées sur la nuque
for sign in [-1,1]:
 for j in range(3):
  def mir(x,y,d,w,h):return (326+sign*x,y,d,w,h)
  lock([mir(115,142+53*j,-45,17,14),mir(150,160+65*j,-106,32,28),mir(156,216+76*j,-140,40,33),mir(143,288+65*j,-125,45,38),mir(114,358+38*j,-102,38,38),mir(55,389+29*j,-74,31,26),mir(-64,420+18*j,-38,17,18)],(j+1)%3,'Nuque')
 lock([mir(95,65,-42,5,4),mir(147,114,-91,15,12),mir(193,219,-77,19,14),mir(188,289,-113,16,14),mir(135,342,-151,10,7),mir(83,343,-133,2,2)],2,'Torsade')
 lock([mir(92,173,-116,8,7),mir(159,216,-139,19,13),mir(195,275,-107,17,15),mir(179,329,-98,15,11),mir(125,360,-95,15,12),mir(76,372,-96,3,3)],1,'Torsade')
# Assemblage en chevrons, vu de dos
for j in range(6):
 sign=1 if j%2==0 else -1;z=60+55*j
 off=-max(0,j-3)*34
 lock([(326-55*sign,z+40,-81,5),(326-30*sign,z-1,-121,21),(326+42*sign,z+12,-172,34),(326+90*sign,z+40,-199,47),(326+62*sign+off,z+83,-221,48),(326-20*sign+off,z+116,-217+4*j,45),(326-72*sign+off,z+136,-163+4*j,24),(326-59*sign+off,z+161,-110,6)],(j+2)%4,'Entrelacs')
lock([(410,336,-113,12),(412,400,-146,28),(377,457,-133,43),(303,476,-112,41),(216,458,-85,42),(160,432,-3,25)],1,'Chignon')
for i,c in enumerate(fibres):curves('Filaments  /  '+str(i+1),hairmain,hpaths[i],hrs[i],c,'Tête')
# Tresse en trois brins continus
guide=[(-9,100,-29,14),(-23,113,-22,14),(-34,122,-6,15),(-37,133,11,16),(-36,146,29,17),(-34,161,40,17),(-33,176,47,16),(-32,191,55,15),(-31,204,66,13),(-31,215,77,10),(-30,224,85,6.6)]
segments=[101,123,145,166,187,209,224,244]
def tressept(y):
 if y>=224:return V((-30+(y-224)*.20,y,87-.08*(y-224)))
 x,d,r=table([(p[1],p[0],p[2],p[3]) for p in guide],y)
 return V((x,y,d))
def trbone(i):return 'Tresse.%02d'%(i+1)
def hairwt(t,q):
 y=q[1]
 a=unit('Tête')
 for i,z in enumerate(segments[:-1]):
  a=mixw(a,unit(trbone(i)),smooth(z-9,z+8,y))
 return a
for i in range(3):
 ps=[]
 for j in range(48):
  u=j/47;x,y,d,r=spl(guide,u);ph=u*2.18*T+i*T/3
  q=V((x,y,d));dr=V(spl(guide,min(u+.002,1))[:3])-V(spl(guide,max(0,u-.002))[:3]);ax,az=axes(dr,(0,-.3,1))
  y1=q+ax*(.585*r*sin(ph))+az*(.32*r*sin(2*ph))
  ps.append((*y1,r*.484,r*.506))
 ribbon('Tresse   /   brin '+str(i+1),ps,[0,3,2][i],c=braidcol,bone=hairwt)
for i,path in enumerate([
 [(-33,216,83,2),(-34,226,91,7),(-28,233,94,5),(-27,239,94,3),(-32,244,91,.18)],
 [(-31,214,82,1),(-26,223,88,5.1),(-23,232,90,3.8),(-25,242,92,1.5),(-29,246,92,.1)],
 [(-34,215,83,1),(-37,223,88,4),(-32,229,94,3.5),(-29,236,96,2.4),(-36,240,94,.12)],
 [(-31,220,88,2),(-36,227,92,2.1),(-34,234,91,1.2),(-31,240,91,.4),(-33,248,90,.08)]]):
 ribbon('Pointe   /   '+str(i+1),[(p[0],p[1],p[2]-3,p[3],p[3]*.87) for p in path],[1,0,3,2][i],c=braidcol,bone=hairwt)

