
# L'aile et le septum sont reliés par le pourtour de chaque narine.
for s in [-1,1]:
 name='Fosses'+side(s);bd=contour(name,s);n=len(bd);pr=bd;ss={};lst=[]
 def ala(u,v,t):
  x=19.45+u*9.5
  z=435.05+v*(3.43-.12*u)-3.13*(1-u*u)-.8*u
  d=surf(x,z)-.35+1.05*v
  return V((x,z,d))
 for k in range(9):
  ring=[]
  for j,vi in enumerate(bd):
   u,v=polar(j,n);q0=ala(u,v,j/n)
   h=P3[vi];x,y,d=mrx(h,s)
   if k<4:
    a=[.236,.53,.78,.927][k]
    x=mx(x,q0.x,a);y=mx(y,q0.y,a)
    q=pos(x,y,(.8+.34*v)*a+1.22*ga((a-.77)/.22))
    c=blend(colorface(*q),sienna,.35*a)
   else:
    a=[0,.18,.39,.69,1.][k-4]
    q=q0.lerp(V((17.5+u*6,426+v*3,245.8+1.7*u)),a)
    q.z-=1.55*sin(a*pi);q.y-=1.71*a
    c=blend(ink('864339'),ink('481e1f'),smooth(-.02,.74,a))
   v0=add(mrx(q,s),c,name);ring.append(v0);ss[v0]=.33 if k<3 else .145
   ss[vi]=.12
  lst.extend(ring);span(pr,ring,2 if k>5 else 0);pr=ring
 def fcap(u,v):
  a,b=sqdisc(u*2-1,v*2-1)
  return add((s*(17.5+a*6),424.29+b*3,244+1.7*a+1.8*(a*a+b*b)),ink('270c0f'),name)
 caps=gridcap(pr,6,6,fcap)
 recalc(ss,3)
 zones[name]=lst+list(set(caps.values())-set(pr))

