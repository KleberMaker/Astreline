# Oreille en continuité avec la peau. Les trois coordonnées des points dessinent
# l'attache, le sillon rétro-auriculaire, le rebord externe et la conque.
# Départ au tragus, passage par la racine de l'hélix, le sommet puis le lobe.
outline=[(178,376,-14),(181,346,-23),(189,321,-32),(202,301,-47),(211,293,-69),(216,298,-88),(219,313,-105),(218,332,-114),(213,355,-116),(206,380,-111),(198,399,-100),(189,414,-83),(184,429,-65),(181,448,-48),(166,453,-30),(164.8,446,-16),(172,426,-12),(174,402,-13)]
# Saillie du cartilage et hélix
crest=[(180,375,-20),(187,350,-29),(199,326,-37),(212,308,-52),(218,300,-70),(220,305,-87),(222,319,-103),(222,338,-108),(216,359,-110),(210,382,-103),(200,399,-91),(192,412,-76),(188,423,-61),(185,438,-45),(176,446,-28),(171,439,-18),(174,423,-16),(177,404,-16)]
scapha=[(181,374,-27),(184,354,-34),(195,331,-43),(199,320,-56),(207,309,-71),(208,315,-88),(208,324,-94),(209,344,-99),(204,363,-99),(201,380,-93),(195,392,-83),(186,404,-71),(177,414,-54),(171,423,-39),(169,426,-27),(168,420,-21),(168,413,-19),(173,397,-21)]
# La fourche supérieure, le pli de l'anthélix et l'antitragus sont sculptés dans les anneaux.
anti=[(185,376,-29),(183,354,-36),(194,343,-41),(200,334,-54),(201,327,-65),(209,322,-83),(208,332,-85),(207,347,-87),(205,365,-87),(199,380,-83),(193,391,-75),(188,400,-62),(181,404,-50),(178,409,-38),(174,415,-29),(171,414,-25),(172,406,-23),(176,389,-28)]
basin=[(175,376,-38),(175,366,-42),(182,354,-42),(186,351,-52),(191,350,-60),(193,352,-70),(193,356,-74),(192,363,-76),(189,371,-77),(187,381,-73),(185,387,-69),(181,392,-59),(177,394,-50),(175,399,-40),(172,404,-31),(171,403,-28),(171,398,-28),(174,389,-33)]
def xsk(y,d):
 z=mx(y,449+(y-434)*1.246,smooth(372,438,y))
 yf,f,w,ys,ds,yo,o=table(sk,z)
 return w*sqrt(max(.001,1-((d-ds)/(o-ds if d<ds else f-ds))**2))
def rootpoint(t):
 a=t*T;u=-cos(a);v=-sin(a)
 z=367+48*v-6*u
 d=-38-34*u+9*v
 return V((xsk(z,d)+.94,z,d))
def earpt(t,stage):
 rt=rootpoint(t);z=rt.y
 a=circ(outline,t);b=circ(crest,t);c=circ(scapha,t);e=circ(anti,t);f=circ(basin,t)
 post=smooth(.03,.24,t)*smooth(.9,.76,t);lob=ga((t-.817)/.12)
 if stage==0:return rt
 if stage in [1,2,3]:
  k=[0,.29,.63,.89][stage]
  q=rt.lerp(a,k)
  q.x-=post*(2.5+3.3*sin(pi*k))*sin(pi*k)
  q.x=max(xsk(q.y,q.z)+1.4*k,q.x)
  q.y+=3.2*ga((t-.805)/.053)*sin(pi*k)
  return q
 if stage==4:return a
 if stage==5:
  q=a.lerp(b,.55);q.x+=1.2*post;q.y+=2.02*sin(T*t)*(-1);q.z+=2.5*cos(T*t)
  return q
 if stage==6:return b
 if stage==7:
  q=b.lerp(c,.40);q.x+=2.9*post;q.z+=2.6*post
  return q
 if stage==8:return b.lerp(c,.78)
 if stage==9:return c
 if stage==10:return c.lerp(e,.46)
 if stage==11:return e
 if stage==12:
  q=e.lerp(f,.29);q.x+=.95
  return q
 if stage==13:return e.lerp(f,.76)
 if stage==14:return f
 if stage==15:
  q=f.lerp(V((170,380,-45)),.44);q.x-=3.17
  return q
def earfill(u,v):
 a,b=sqdisc(u*2-1,v*2-1);r=(a*a+b*b)**.5
 t=atan2(-b,-a)/T
 q=earpt(t,15)
 return V((156,380,-45)).lerp(q,r)
for s in [1,-1]:
 name='Pavillon'+side(s)
 bound=contour(name,s);n=len(bound);pr=bound
 smoothroot={};allEar=[]
 for k in [-2,-1]+list(range(16)):
  ring=[]
  for j,va in enumerate(bound):
   t=j/n;ao=mrx(P3[va],s);rt=rootpoint(t)
   q=ao.lerp(rt,.32 if k==-2 else .67) if k<0 else earpt(t,k)
   ec=blend(base,blush,.22+.18*ga((t-.39)/.14))
   if k<0:ec=blend(C3[va],ec,.21 if k==-2 else .55)
   if k in [1,2,3]:ec=blend(ec,sienna,.17)
   if k in [8,9,10]:ec=blend(ec,sienna,.23)
   if k in [13,14,15]:ec=blend(ec,sienna,.41+.18*ga((t-.96)/.18))
   if k in [5,6]:ec=blend(ec,sun,.18)
   ix=add(mrx(q,s),ec,name);ring.append(ix)
   if k<4:smoothroot[ix]=.41 if k<1 else .27
   smoothroot[va]=.37
  allEar.extend(ring);span(pr,ring);pr=ring
 # grille de fond de la conque. Elle termine la peau à l'entrée du conduit.
 a,b=15,24
 cap=gridcap(pr,a,b,lambda u,w:add(mrx(earfill(u,w),s),blend(umber,sienna,.32+.33*min(1,(2*u-1)**2+(2*w-1)**2)),name))
 for v0 in cap.values():smoothroot[v0]=.51
 recalc(smoothroot,5,True)
 # Modelage des crêtes internes, du tragus et de la branche transversale
 for ix in allEar+list(set(cap.values())-set(pr)):
  st=(ix-allEar[0])//n-2
  q=P3[ix];y=q.y;h=-q.z
  a=smooth(5,10,st)
  arch=ga((h-58)/18)*ga((y-(347+.56*(h-57)))/6.7)
  fold=ga((h-76)/10.2)*ga((y-366)/25)
  notch=ga((h-57)/19)*ga((y-(358+.54*(h-54)))/5.5)
  tri=ga((h-68)/13)*ga((y-325)/12)
  t=ga((h-34)/9.3)*ga((y-376)/11)
  b0=ga((h-34)/7.6)*ga((y-395)/8)
  grad=ga((h-54)/14)*ga((y-399)/5.7)
  q.x+=s*((12.5*arch+8.8*fold-6*notch-5*tri+4.3*grad)*a+smooth(0,7,st)*(11*t-4*b0))
  q.x-=s*(9.6*ga((y-295)/16)*ga((h-62)/31))
  q.y+=3.8*ga((y-295)/20)*ga((h-86)/25)
  q.x+=s*(-4.5*smooth(417,455,y)*ga((h-24)/15)+6.4*ga((h-58)/18)*ga((y-413)/30)+2.6*ga((y-372)/46)*ga((h-110)/17))
  q.z-=(6*t-1.6*b0)*smooth(1,7,st)
  C3[ix]=blend(C3[ix],sienna,a*.47*notch)
  C3[ix]=blend(C3[ix],sun,.18*arch*a)
 zones[name]=allEar+list(set(cap.values())-set(pr))

