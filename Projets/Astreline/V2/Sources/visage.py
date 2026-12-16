# Mesures locales rapportées à la planche tête, section frontale et profil.
skull=[(37,.5,6,6),(37.8,21,30,-21),(44,58,77,-73),(62,103,127,-119),(96,146,176,-175),(141,174,208,-216),(192,190,228,-240),(239,193,245,-250),(273,190,250,-248),(299,185,244,-245),(326,180,236,-238),(354,177,232,-227),(387,174,237,-207),(419,166,247,-185),(448,159,257,-166),(470,153,264,-150),(501,146,262,-137),(529,136,256,-107),(545,125,252,-64),(562,107,254,1),(580,83,253,84),(598,57,244,154),(609,32,231,184),(614,.5,213,213)]
nose=[(262,.4,30),(296,3,28),(316,5,21),(330,8,20),(344,13,19),(361,24,20.5),(379,33,22.4),(395,48,23),(405,57,24),(413,57,25),(421,52,24),(428,44,21),(436,30,17),(443,14,12),(450,4,10),(460,0,9)]
eyeR=61.;eyeX=91.;eyeY=326;eyeD=131.
def bounds(x):
 t=sat((abs(x)-47)/90)
 y=339-18.2*t-2.85*sin(pi*t)
 return y-14.35*sin(t*pi)**.77*(.9+.20*t),y+16.45*sin(t*pi)**.76*(.92+.19*t)
def E(x,z):
 return eyeD+sqrt(max(0.,eyeR**2-(abs(x)-eyeX)**2-(z-eyeY)**2))
def lips(x):
 u=x/70;s=max(0,1-u*u)
 mid=499.4+.84*ga(x/14)-1.52*ga((abs(x)-24)/17)+1.1*ga((abs(x)-56)/12)
 up=mid-(24+2.6*ga((abs(x)-17)/12)-1.5*ga(x/10))*s**1.02
 low=499.8+30*s**1.19-1.6*ga((abs(x)-60)/13)
 return up,mid,low
def relief(x,z):
 X=abs(x);y=z;h=0.
 if 262<z<461 and X<92:
  n,w=table(nose,z);h+=n*ga(x/w)
  h+=21.85*ga((X-27.5)/13.7)*ga((z-427.9)/15.4)
  h-=11.5*ga((X-19.2)/8.3)*ga((z-431)/5.1)
  h-=3.9*ga((X-41.9)/5.4)*ga((z-429)/16)
  h+=5.1*ga((X-15)/10)*ga((z-381)/60)
 h+=13.1*ga((X-91)/58)*ga((z-274)/27)-15.3*ga((X-147)/29)*ga((z-304)/42)
 h-=27.5*ga((X-89)/72)*ga((z-329)/33)
 h+=10.5*ga((X-112)/49)*ga((z-377)/34)-6.3*ga((X-130)/37)*ga((z-450)/50)
 h+=2.85*ga((X-10)/4.3)*ga((z-460)/14)-2.1*ga(x/6)*ga((z-460)/16)
 h-=6*ga((X-66)/7)*ga((z-501)/9)
 h-=4.2*ga((X-59-(y-475)*.42)/10)*ga((z-472)/30)
 h+=5.6*ga(x/47)*ga((z-571)/24)-3.4*ga(x/34)*ga((z-542)/11)
 if 458<y<540 and X<71:
  a,b,c=lips(x);r=max(0,1-(x/70)**2)
  if a<y<b:
   t=(y-a)/max(.001,b-a);h+=r**1.07*(14.2*sin(pi*t)**.75+2.35*sin(t*pi*2)-4.5*t**5)
  elif b<=y<c:
   t=(y-b)/max(.001,c-b);h+=r**1.04*(13.9*sin(pi*t)**.71-4.5*(1-t)**5+2.85*sin(2*t*pi))
 return h
def headbase(x,y):
 w,front,back=table(skull,y);c=sqrt(max(0,1-(x/w)**2))
 center=mx((front+back)*.5,-11,smooth(114,256,y)*smooth(592,440,y))
 return center+(front-center)*c**(.784+.20*smooth(480,610,y)) +relief(x,y)*smooth(0,.35,c)
def faceD(x,y,dist=None,lower=False):
 d=headbase(x,y);X=abs(x)
 if 18<X<167 and 254<y<399:
  a,b=bounds(x)
  if dist==None:dist=max(0,a-y,y-b)
  sidegap=max(0,47-X,X-137)
  radius=sqrt((X-eyeX)**2+(y-eyeY)**2)
  e=E(x,y) if radius<=46 else 171.06-1.148*(radius-46)
  dd=sqrt(dist*dist+sidegap*sidegap)
  rimheight=(3+3.3*ga((dd-5)/4.2)-(0 if lower else 2.25*ga((dd-11)/3.2)))
  t=smooth(1.5,32 if not lower else 25,dd);t=mx(t,1,smooth(0,19,sidegap))
  d=mx(e+rimheight,d,t)
  d=mx(d,max(e+3.32,d),smooth(59,50,radius))
 return d
def P(x,y,extra=0):return H(x,y,faceD(x,y)+extra)
def pigment(x,y,mask=1):
 X=abs(x);c=sr('c8876e')
 for color,t in [(blush,.44*ga((X-119)/52)*ga((y-395)/28)),(tan,.46*ga((X-155)/42)*ga((y-429)/90)),(sun,.43*ga(x/58)*ga((y-198)/82)),(sun,.32*ga(x/40)*ga((y-565)/34)),(blush,.37*ga(x/43)*ga((y-414)/22)),(sienna,.37*ga((X-33)/12)*ga((y-387)/48)),(sienna,.36*ga((X-53-(y-471)*.42)/12)*ga((y-468)/34)),(sienna,.44*ga(x/47)*ga((y-540)/12)),(depth,.84*ga((X-20)/11)*ga((y-432)/5)),(depth,.54*ga((X-39)/6)*ga((y-436)/11)),(sienna,.42*ga((X-66)/13)*ga((y-501)/11)),(sienna,.73*ga((X-93)/60)*ga((y-330)/37)),(eyeshadow,.8*ga((X-122)/41)*ga((y-308)/24)),(depth,.54*ga((X-90)/51)*ga((y-310)/18)),(sienna,.62*ga((X-96)/45)*ga((y-348)/13)),(sun,.29*ga((X-96)/48)*ga((y-263)/23))]:
  if t>.001:c=blend(c,color,t*mask)
 if 46<X<142 and 289<y<368:
  a,b=bounds(x);c=blend(c,depth,.89*ga((y-a)/5.1)+.46*ga((y-b)/3))
 if abs(x)<71 and 470<y<534:
  a,b,d=lips(x)
  if a<=y<=d:
   t=(y-a)/max(.01,d-a);c=blend(sr('99433e'),sr('cd776d'),(.28+.7*smooth(.28,.65,t))*(1-(x/71)**2))
   c=blend(c,depth,.69*ga((y-b)/3.42))
 return c
blush,tan,sun,sienna,depth,eyeshadow=[sr(c) for c in ('d67060','a76956','e3ac8b','914b42','361719','543030')]
# L’ouverture des paupières suit le relief de l’œil. Les points des bords se rejoignent au clignement.
def lidY(x,z,lower,closed=0):
 a,b=bounds(x);edge=mx(b if lower else a,a+.65*(b-a),closed)
 z2=z+(edge-326)*smooth(62,0,abs(z-326));return z2,abs(z2-edge)
def expFace(x,y,d,name,lower=False):
 X=abs(x);b=1 if lower else -1
 if name=='Sourire':
  t=ga((X-61)/31)*ga((y-502)/33)
  return (x+x*.131*t,y-13.9*t-4*ga((X-110)/30)*ga((y-391)/27),d-4*t+4.1*ga((X-110)/32)*ga((y-391)/32))
 if name=='Mâchoire':
  t=smooth(455,558,y)*smooth(43,213,d);h=ga(x/53)*ga((y-499)/42)*smooth(173,209,d)
  return (x*(1-.032*t),y+30*t+(15 if lower else -8)*h,d-14*t-1.6*h)
 if name=='Arrondir':
  r=ga(x/74)*ga((y-501)/46)*smooth(130,210,d)
  return (x*(1-.56*r),y+r*(10*b+.18*(y-500)),d+14*r)
 if name=='Moue':
  a=ga((X-61)/30)*ga((y-501)/30);return (x-.114*x*a,y+12*a,d+4*a)
 if name.startswith(('Hausser','Froncer')):
  t=ga((y-271)/31)*ga((X-85)/75)*smooth(145,211,d)*(1 if (x>0)==name.endswith('L') else 0)
  return (x*(1-.033*t),y+((12*ga((X-46)/47)) if name.startswith('Froncer') else -17)*t,d+2*t)
 return (x,y,d)
# Coordonnées des anneaux. Deux rangées séparées forment la fente des yeux et celle des lèvres.
v=[];fs=[];colors=[];faceparams=[];lc=[];N=208
zs=[37,37.5,39,42,46,52,60,70,83,98,114,132,150,168,185,198,210,222,234,244,251,258,264,270,276,281,286,290,294,298,301,304,307,310,313,316,318,320,322,324,326,326,328,330,332,334,336,339,342,345,348,351,355,359,363,368,373,378,383,388,393,397,401,404,407,410,413,416,418,420,422,424,426,428,430,432,434,436,438,440,442,444,446,448,451,454,457,460,463,466,469,471,473,475,477,479,481,483,485,487,489,491,493,495,497,498.3,499.4,499.4,500.3,502,504,506,508,510,512,514,516,518,520,522,524,526,528,531,534,538,542,547,553,559,565,571,577,583,589,595,600,604,608,611,613,614]
# Concentration de la topologie sur le masque facial
angles=[(j-72)*pi/144 if j<144 else pi*.5+(j-144)*pi/64 for j in range(N)]
idxE=zs.index(326);idxM=zs.index(499.4);lookup={}
na,nb,nl,nr=zs.index(424),zs.index(559),153,199
for k,z in enumerate(zs):
 w,fr,back=table(skull,z)
 for j,a in enumerate(angles):
  if na<k<nb and nl<j<nr:continue
  x=w*sin(a);X=abs(x);y=z;d=0;front=j<=144
  eye=front and 19<X<167 and 264<z<388
  lipside=front and X<72 and 456<z<545
  if z in (326,499.4) and zs[k-1]==z and not ((z==326 and front and 47<X<137) or (z==499.4 and front and X<69)):
   lookup[k,j]=lookup[k-1,j];continue
  if front:
   if eye:
    lo=k>idxE
    y,dt=lidY(x,z,lo);f=smooth(30,46,X)*smooth(158,138,X)
    y=mx(z,y,f);d=faceD(x,y,dt if 47<X<137 else abs(y-bounds(x)[0]),lo if 47<X<137 else y>bounds(x)[0])
   else:
    if lipside:
     top,md,bot=lips(x)
     y=z+(md-499.4)*smooth(40,0,abs(z-499.4))+(1 if k>idxM else -1)*.52*ga(x/52)*smooth(15,0,abs(z-499.4))
    d=headbase(x,y)
   color=pigment(x,y)
  else:
   center=mx((fr+back)*.5,-11,smooth(114,256,z)*smooth(592,440,z))
   d=center+(center-back)*cos(a);color=sr('c8876e')
  if z>=559 and not front:
   t=smooth(605,559,z)*smooth(123,0,X)*smooth(.0,.68,-cos(a))
   y+=t*29
   d+=t*108
  if z in (37,614) and j>0:lookup[k,j]=lookup[k,0];continue
  lookup[k,j]=len(v);v.append(H(x,y,d));colors.append(color);faceparams.append((x,y,d,z,k,eye,front))
for k in range(len(zs)-1):
 if k in [idxE,idxM]:continue
 for j in range(N):
  if na<=k<nb and nl<=j<nr:continue
  jj=(j+1)%N;f=list(dict.fromkeys([lookup[k,j],lookup[k+1,j],lookup[k+1,jj],lookup[k,jj]]))
  if len(f)>2:
   if 460<zs[k]<532:
    x,y,*_=faceparams[f[0]];a,b,c=lips(x)
    if a<y<c and j<144:lc.append(len(fs))
   fs.append(tuple(f))
# Continuité occiput / nuque. Le trou rectangulaire de la grille de départ
# se prolonge en anneaux de cou sans doublons, avec une sous-face sous le menton.
border=[(na,j) for j in range(nl,nr)]+[(k,nr) for k in range(na,nb)]+[(nb,j) for j in range(nr,nl,-1)]+[(k,nl) for k in range(nb,na,-1)]
bp0=[lookup[t] for t in border]
bnk=len(bp0);lastbp=bp0;countV=len(v)
def collum(z,a):
 r,d,b=table([(424,125,-45,129),(471,122,-47,126),(536,118,-48,118),(591,113,-54,122),(658,114,-59,117),(711,115,-64,118),(764,122,-59,127),(822,159,-57,158)],z)
 h=4.2*ga((abs(atan2(sin(a),cos(a)))-mx(1.7,.3,sat((z-401)/421)))/.21)*sin(pi*sat((z-401)/421))
 return (r+h-3*smooth(590,634,z))*sin(a),z,d+(b+h-3*smooth(576,630,z))*cos(a)
def collarAngle(k,j):
 a=2.0;b=.91;u=(j-nl)/(nr-nl)
 if k==na:return a+(T-2*a)*u
 if k==nb:return b-2*b*u
 return (1 if j==nl else -1)*mx(a,b,(zs[k]-zs[na])/(zs[nb]-zs[na]))
for layer in range(1,28):
 bp=[]
 for i,(k,j) in enumerate(border):
  x,y,d=faceparams[bp0[i]][:3];a=collarAngle(k,j)
  if layer<=15:
   t=layer/15
   yy=mx(y,629,t)
   px,_,pd=collum(yy,a)
   x0,y0,d0=collum(y,a)
   f=1-(1-t)**2.4
   nx=px+(x-x0)*(1-f);ndep=pd+(d-d0)*(1-f)
   if k==na:
    ndep+=12.74*sin(pi*t)**.94*(1-t)*max(-cos(a),0)
   if k==nb:
    ndep+=sin(pi*t)*1.3*(1-sat(abs(x)/111))
  else:
   yy=mx(629,822,(layer-15)/12);nx,_,ndep=collum(yy,a)
  bp.append(len(v));v.append(H(nx,yy,ndep))
  colors.append(blend(sr('c8876e'),sr('ca8a70'),smooth(500,681,yy)))
  faceparams.append((nx,yy,ndep,yy,-1,False,False))
 for i,k in enumerate(lastbp):
  ii=(i+1)%bnk;fs.append((k,bp[i],bp[ii],lastbp[ii]))
 lastbp=bp
# Répartition sur les bords de l'ouverture, lissage local du raccord et des angles
adjH=[set() for _ in v]
for f in fs:
 for ii,vx in enumerate(f):
  adjH[vx].add(f[ii-1]);adjH[f[ii-1]].add(vx)
ring=set(bp0);done=set();factors={}
for dist in range(14):
 for ix in ring:
  done.add(ix)
  xx,yy,dd=faceparams[ix][:3]
  factors[ix]=.69*smooth(14,3,dist)*smooth(153,101,dd)
 ring={a for ix in ring for a in adjH[ix]}-done
for ix,(xx,yy,dd,zz,k,ey,fr) in enumerate(faceparams):
 if ix>=countV or zz<530 or zz>611:continue
 fc=.51*smooth(530,564,zz)*smooth(610,586,zz)*smooth(195,124,dd)
 if fc>.005:factors[ix]=max(fc,factors.get(ix,0))
for it in range(32):
 prior=v[:]
 for ix,fc in factors.items():
  if fc<.00001:continue
  ar=adjH[ix];av=sum((prior[j] for j in ar),V())/len(ar)
  v[ix]=prior[ix].lerp(av,fc)
for ix in factors:
 xx,yy,dd,z,k,e,fr=faceparams[ix];q=v[ix]
 faceparams[ix]=(q.x/F,(q.y-26)/F+37,(q.z-14)/F,z,k,e,fr)
def neckweights(row,i):
 x,y,d=row[:3];t=mx(smooth(695,500,y),1,smooth(26,121,d))
 a=tween('Cou','Tête',t)
 if i>=countV:
  t1=smooth(548,617,y)*smooth(95,65,d)
  collarweight=.55*smooth(172,134,H(x,y,d)[1])
  a=mixw(a,tween('Thorax','Cou',collarweight),t1)
 return a
head=mesh('Tête   ·   boucles de paupières et de bouche',facecol,v,fs,derma,2,[neckweights(r,i) for i,r in enumerate(faceparams)],colors=colors)
head.data.materials.append(fard)
for i in lc:head.data.polygons[i].material_index=1
for s in [-1,1]:
 closed=[]
 for i,(x,y,d,z,k,eye,front) in enumerate(faceparams):
  if not eye or x*s<0:closed.append(v[i]);continue
  y2,dt=lidY(x,z,k>idxE,1.);y2=mx(z,y2,smooth(30,46,abs(x))*smooth(158,138,abs(x)))
  closed.append(H(x,y2,faceD(x,y2,dt,k>idxE)) if 47<abs(x)<137 else v[i])
 key(head,'Cligner'+side(s),closed,'Cligner'+side(s))
for name in ['Sourire','Mâchoire','Moue','Arrondir','Hausser.L','Hausser.R','Froncer.L','Froncer.R']:
 coords=[]
 for i,(x,y,d,z,k,eye,front) in enumerate(faceparams):
  if name=='Mâchoire' and y>535:
   x2,y2,d2=expFace(x,y,d,name,True)
   coords.append(H(x2,y2,d2));continue
  if not front or d<60:coords.append(v[i]);continue
  coords.append(H(*expFace(x,y,d,name,k>idxM)))
 key(head,name,coords,name)
# Cou, sternocléidomastoïdiens et implantation sous la mâchoire
def neckfn(u,v):
 a=T*u;z=mx(401,822,v);r,d,b=table([(401,105,-32,122),(471,118,-44,124),(536,118,-48,118),(591,113,-54,122),(658,114,-59,117),(711,115,-64,118),(764,122,-59,127),(822,159,-57,158)],z)
 h=4.2*ga((abs(atan2(sin(a),cos(a)))-mx(1.7,.3,v))/.21)*sin(pi*v)
 return H((r+h)*sin(a),z,d+(b+h)*cos(a))
def neckwt(p):return tween('Cou','Tête',smooth(138,113,p[1]))
# La nuque est intégrée à la grille du masque.
# Détails de surface
for s in [-1,1]:
 sideN=side(s)
 line('Narine'+sideN,facecol,lambda t:P(s*(9+22*t),434-6.1*sin(pi*t)+1.3*t,.72),lambda t:F*(.07+2.55*sin(pi*t)**.58),black,'Tête',24)
 line('Pli alaire'+sideN,facecol,lambda t:P(s*(36+5*sin(pi*t)),419+20*t,.26),lambda t:F*.91*sin(pi*t),rim,'Tête',19)
 for i in range(20):
  x=rng.uniform(58,145);y=rng.uniform(364,414);r=rng.uniform(.31,.96)*F
  uv('Éphélide',facecol,P(s*x,y,.2),(r,r*.87,r*.68),rim,'Tête',nu=8,nv=5)
 uv('Grain de beauté',facecol,P(s*(138 if s>0 else 109),403 if s>0 else 391,.23),(1.38*F,1.78*F,1.43*F),rim,'Tête',nu=12,nv=8)
 # Oreille modelée selon les deux profils
 def ear(u,v):
  a=T*u;z=373-78*cos(a)*v;h=sin(a)*v
  x=182+16*cos(a)*v+26*h+4*sin(2*a)*v
  d=-51-48*h-12*v*cos(a)+17*ga((v-.86)/.152)-8*ga((v-.4)/.3)
  return H(s*x,z,d)
 grid('Oreille • pavillon'+sideN,facecol,ear,52,13,skin,True,sub=1,th=1.6)
 uv('Oreille • lobe'+sideN,facecol,H(s*167,423,-55),(20*F,29*F,18*F),skin,'Tête')
 weightmap(next(o for o in facecol.objects if o.name=='Oreille • pavillon'+sideN),'Tête')
 line('Hélix'+sideN,facecol,lambda u:ear(.68*u-.149,.929),lambda u:F*(4+6.6*sin(pi*u)**.47),skin,'Tête',50,12,1,front=(s,0,.7))
 def ea(x,z,d):return H(s*x,z,d)
 for path in [[(173,410,-26,4),(189,390,-53,8),(202,363,-69,8),(197,345,-55,6),(187,341,-38,3)],[(201,363,-69,6),(201,341,-76,4),(198,323,-77,1.5)],[(169,383,-18,4),(177,391,-27,8),(170,401,-22,4)]]:
  qs=cat(path,22);tube('Anthélix'+sideN,facecol,[ea(*q[:3]) for q in qs],[q[3]*F for q in qs],skin,'Tête',10,1)
 uv('Conque'+sideN,facecol,ea(183,377,-37),(7*F,10*F,7*F),rim,'Tête')

# Globes sur pivots indépendants. Peinture de l’iris dans les coordonnées locales du globe.
for s in [-1,1]:
 suf=side(s);bn='Œil'+suf
 grid('Globe'+suf,eyescol,lambda u,v:H(s*eyeX+52*v*sin(T*u),eyeY+52*v*cos(T*u),eyeD+sqrt(eyeR**2-(52*v)**2)-5*smooth(.90,1,v)),84,25,white,True,bones='Tête',sub=1,flip=False)
 rgb=[]
 def ir(u,v):
  a=u*T;r=20.1*v;x=sin(a)*r;y=cos(a)*r
  d=sqrt(eyeR**2-r**2)+.55+1.08*(1-v*v)
  rng1=.17*sin(56*a+v*5)+.095*cos(a*138+5*sin(v*1.41))+.074*sin(a*268+v*8)
  c=blend(sr('0e3741'),sr('83d7ca'),sat(.54+.29*y/20+rng1))
  c=blend(c,sr('d6ae6b'),.57*ga((v-.51-.038*sin(42*a))/.105))
  c=blend(c,sr('11191f'),max(smooth(.824,.99,v),.91*smooth(4,-13,y),smooth(.47,.37,v)))
  rgb.append(c);return H(s*eyeX+x,eyeY+y,eyeD+d)
 grid('Iris • fibres radiales'+suf,eyescol,ir,180,52,corn,True,bones=bn,colors=rgb,flip=False)
 for x,y,r in [(-4.2,-6.7,2.38),(.4,-6.6,1.1),(8,7,.6)]:
  uv('Reflet'+suf,eyescol,H(s*eyeX+x,eyeY+y,eyeD+sqrt(eyeR**2-x*x-y*y)+1.74),(r*F,r*F,.65*F),spec,bn,nu=12,nv=8)
 def pt(t,lo=False,blink=0,zadd=0,push=0):
  x=47+90*t;a,b=bounds(x);y=mx(b if lo else a,a+.65*(b-a),blink)
  return H(x*s,y+zadd,E(x,y)+3.12+push)
 def trimline(n,lo,fn,m):
  def tr(bl):
   radx,offset=fn
   vs,fs=tubegeom([pt(i/48,lo,bl,zadd=offset,push=.86) for i in range(49)],[F*radx(i/48) for i in range(49)],10)
   return vs,fs
  v,f=tr(0);o=mesh(n+suf,eyescol,v,f,m,1,'Tête');key(o,'Cligner'+suf,tr(1)[0],'Cligner'+suf)
 trimline('Trait supérieur',False,(lambda t:.42+(2+2*t)*sin(pi*t)**.48,-1.2),kh)
 trimline('Liseré inférieur',True,(lambda t:.27+1.32*sin(pi*t)**.62,.45),wet)
 trimline('Racine des cils',True,(lambda t:.14+1.14*t,.81),kh)
 def allcil(bl):
  vs=[];fs=[]
  for t,l,h,sign,r in lashes:
   a=pt(t,sign>0,bl,sign,1.31);dx=s*l*(.16+.61*t+.09*sin(t*53))
   pts=[a+V((dx*v,sign*l*(v*v*.62+v*(.18-bl*.28 if sign<0 else .09))*h,l*(.89*v-.14*v*v)))*F for v in [0,.28,.52,.78,1]]
   v,f=tubegeom(pts,[r*F*k for k in [1,.88,.66,.42,.04]],5)
   fs.extend(tuple(len(vs)+x for x in fc) for fc in f);vs.extend(v)
  return vs,fs
 lashes=[]
 for sign,count,l in [(-1,103,17),(1,58,8)]:
  for i in range(count):
   t=.056+.928*(i+rng.random())/count;lashes.append((t,l*(.43+.75*t)*rng.uniform(.7,1.28),rng.uniform(.78,1.25),sign,rng.uniform(.31,.77)*(1 if sign<0 else .63)))
 vs,fs=allcil(0);o=mesh('Cils'+suf,eyescol,vs,fs,cils,bones='Tête');key(o,'Cligner'+suf,allcil(1)[0],'Cligner'+suf)
 def wing(t,bl):
  a=pt(.977,False,bl,-1,1.4);b=P(s*162,301,.29)
  q=a.lerp(b,t);q.y+=sin(pi*t)*F*4;return q
 v,f=tubegeom([wing(t,0) for t in np.linspace(0,1,16)],[F*3.1*(1-t)**1.11 for t in np.linspace(0,1,16)],8)
 o=mesh('Pointe de khôl'+suf,eyescol,v,f,kh,bones='Tête')
 key(o,'Cligner'+suf,tubegeom([wing(t,1) for t in np.linspace(0,1,16)],[F*3.1*(1-t)**1.11 for t in np.linspace(0,1,16)],8)[0],'Cligner'+suf)
 def browP(t,u,disp=None):
  t=sat(t);x=31+133*t;y=286-30.5*sin(t*pi*.684)-4.5*t+13.3*smooth(.665,1,t)
  w=(23.8-7*t)*smooth(0,.086,t)**.35*(1-t**4)**.58
  y+=(u-.5)*w
  return H(*expFace(x*s,y,faceD(x*s,y)+1.6+3.45*sin(pi*u),disp or ''))
 ob=grid('Sourcil'+suf,eyescol,lambda t,u:browP(t,u),43,7,brow,flip=s==1,bones='Tête',th=.38)
 for name in ['Hausser'+suf,'Froncer'+suf]:key(ob,name,[browP(i/43,j/7,name) for j in range(8) for i in range(44)],name)
 hairrows=[(rng.uniform(.012,.89),rng.uniform(.58,1.11),rng.uniform(.04,.31),rng.uniform(.05,.106),rng.uniform(.32,.68)) for i in range(165)]
 def hairbrow(name):
  vs=[];fs=[]
  for x,y,e,delta,r in hairrows:
   pts=[browP(mx(x,x+delta,k),mx(y,e,k)-.11*sin(k*pi),name)+V((0,0,F*(.35+1.64*sin(k*pi)))) for k in [0,.25,.5,.75,1]]
   v,f=tubegeom(pts,[F*r*t for t in [1,.82,.59,.39,.015]],5)
   fs.extend(tuple(len(vs)+x for x in fc) for fc in f);vs.extend(v)
  return vs,fs
 vs,fs=hairbrow('');o=mesh('Sourcil • poils'+suf,eyescol,vs,fs,kh,bones='Tête')
 for name in ['Hausser'+suf,'Froncer'+suf]:key(o,name,hairbrow(name)[0],name)
# Volume oral, deux arcades et langue pour l’ouverture de la bouche
uv('Cavité buccale',mouthcol,H(0,510,190),(81*F,51*F,29*F),black,'Tête')
for j in range(2):
 bone='Mandibule' if j else 'Tête'
 for s in [-1,1]:
  for i in range(5):
   x=7.92+i*15.55;z=503+(22.2 if j else -10.9)+.012*x;d=237-.006*x*x-3*j
   def tooth(u,v):
    a=T*u;b=pi*(v-.5)
    def sq0(e):return math.copysign(abs(e)**.37,e)
    dx=8.085*sq0(cos(b)*sin(a))
    return H(x*s+dx,z+(11 if j else 15.1)*sq0(sin(b)),d+6.6*sq0(cos(b)*cos(a))-.016*x*s*dx)
   grid('Dentition '+('basse' if j else 'haute'),mouthcol,tooth,20,16,enamel,True,bones=bone,sub=1)
uv('Langue',mouthcol,H(0,526,216),(47*F,10*F,23*F),gum,'Mandibule')

