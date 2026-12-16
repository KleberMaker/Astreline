
# Boucles péri-orales, ourlet cutané, vermillon et repli interne.
lipbd=contour('Bouche')
def oral(j,n,k):
 lower=j>n/2
 t=1-abs(j/(n*.5)-1)
 u=mx(t*2-1,-cos(t*pi),.64);v=abs(u)
 # rayons, proportion du demi-ourlet, profondeur haute et basse
 w,aa,ah,ab=[(68.7,1.05,267,255.7),(67.5,.985,271.5,258.2),(66.2,.891,275.4,262.8),
 (65.2,.711,275.3,266.84),(64.4,.51,273.7,268.9),(64,.307,271.4,268.1),
 (63.8,.14,268.5,265.2),(63.4,.056,265.2,262.7),(63,.018,261.8,259.25),
 (62.65,.016,258.5,256.2),(62.2,.046,254.5,253.3),(61.6,.151,250.1,249.6),(60.7,.32,246.6,246.6)][k]
 x=u*w;X=abs(x)
 r=max(0,1-v*v)
 mid=500.06+.7*ga(x/12.3)-1.51*ga((X-20)/13)+2.05*ga((X-53)/10)-1.45*v**10
 ax=mid-(25.5-2.63*ga(x/9)+3.1*ga((X-17)/15))*r**1.09
 bx=mid+(33.1-1.42*ga((X-54)/12))*r**.866
 c0=mx(ah,ab,smooth(.89,1,v)*.5) if not lower else mx(ab,ah,smooth(.89,1,v)*.5)
 y=mx(mid,bx if lower else ax,aa)
 if k>9:y+=(1 if lower else -1)*(k-9)*2.15*r
 y+=.42*sin(x*.103)*r
 d=mx([221.4,220,218.8,217.56,216.52,215.4,214.42,213.26,212.15,211.,209.4,207.5,205.6][k],c0,r**1.13)
 d+=2.85*smooth(.42,1,v)
 y-=(1 if lower else -1)*.36*ga((k-8.3)/1.9)*(r**2.5)
 d+=(1.2*ga(x/10)-1.65*ga((X-22)/12))*smooth(1,6,k)*r
 d+=.32*sin(x*1.41)*sin(k*.39)*r
 p=V((x,y,d))
 c=colorface(*p)
 scale=ga((X-56)/11)
 verm=blend(ink('914741'),ink('b0625c'),(.47 if not lower else .93)*r)
 if lower:verm=blend(verm,ink('c27970'),ga((k-4)/2.3)*.45*r)
 if k==0:c=blend(c,verm,.265)
 elif k==1:c=blend(c,verm,.59)
 else:c=verm
 c=blend(c,deep,.59*scale*ga((y-mid)/4.2))
 c=blend(c,ink('3b1217'),smooth(5,9,k)*.91)
 return p,c,lower
n=len(lipbd);pr=lipbd;lipix=[];mouthwt={};wgt={};liploops=[]
for k in range(-5,13):
 ring=[]
 for j,vi in enumerate(lipbd):
  p,c,l=oral(j,n,max(k,0));q=P3[vi]
  if k<0:
   a=[.196,.407,.62,.793,.931][k+5];u=q.lerp(p,a)
   x,y,d=u;sd=surf(x,y)
   fac=ga((abs(x)-66)/12)*ga((y-500)/10)
   u.z=mx(sd,p.z,smooth(.38,1,a)*.88)-4.5*sin(a*pi)*fac
   p=u;c=blend(colorface(*p),c,smooth(.64,1,a))
   c=blend(c,sienna,.5*ga((abs(x)-68)/8)*ga((y-500)/5))
  v0=add(p,c,'Bouche')
  factor=(1 if l else -1)*smooth(1,.74,abs(p.x)/68.7)
  if l:jawlo.add(v0)
  mouthwt[v0]=factor*smooth(-6,4,k)
  ring.append(v0);lipix.append(v0)
  wgt[vi]=.31;wgt[v0]=.55 if k<-1 else (.3 if k<2 else .11)
 span(pr,ring,0 if k<=1 else 1 if k<9 else 2);pr=ring;liploops.append(ring)
recalc(wgt,3)
zones['Lèvres']=lipix


# L'implantation des deux arcades épouse le retrait des commissures
for ob in mouthcol.objects:
 if ob.name.startswith('Dentition'):
  for vv in ob.data.vertices:
   p=loc(vv.co);p.z-=smooth(12,65,abs(p.x))*25.4
   vv.co=world(p)
  ob.data.update()

