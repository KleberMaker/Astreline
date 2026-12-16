# Manche bouffante doublée et brassard de cuir lacé.
for s in [-1,1]:
 def wraparm(x,a,r=0):
  return armp(s,x,a)+V((0,-r*cos(a),-r*sin(a)))
 def manche(u,v,r=0):
  a=u*T;x=mx(48,145.5,v)+1.34*sin(2*a+.13*v)*v**3
  y,d,Rx,h=table(bras,x)
  r0=table([(48,30),(63,35),(77,33),(92,31),(104,28),(118,25),(128,26),(137,28),(143,24),(148,21)],x)[0]
  r0+=1.46*cos(7*a+.069*x)+2*sin(5*a-.075*x)+2.3*ga((x-129)/16)*sin(.491*x+3*sin(a+.11*x))
  r0+=2*smooth(96,128,x)*cos(3*a+1.12)
  r0=mx(r0,18.43,smooth(136,144.1,x))
  return V((s*x,y-(r0+r)*cos(a)+3*v,d-(r0+r+1.2)*sin(a)))
 patch('Manche à godets',sleeves,manche,54,44,vio,handw,1.4,1,wrap=True,flip=s==1)
 cord('Sous-piqûre',sleeves,lambda t:manche(.717,t,.85),.48,mid,handw)
 def tour(n,x1,x2,m,r0,r1,delta=0,th=1.15):
  def fn(u,v,r=0):
   a=u*T;x=mx(x1,x2,v)+delta*sin(a+.64)
   return wraparm(x,a,mx(r0,r1,v)+r)
  patch(n,sleeves,fn,54,10,m,handw,th,1,.41,True,s==1)
  return fn
 tour('Chemisette',142,167,ivory,7.86,3.09,1.13,1.48)
 tour('Revers de manche',143,160,cream,9.86,6.54,1.28,1.41)
 tour('Liseré satin',160.12,162.8,jacq,6.09,5.25,1.69)
 tour('Mitaines',181,247,glove,1.63,1.32,1.23)
 def brace(u,v,r=0):
  a=T*u;x=mx(185-8*ga((u-.74)/.127)+1.2*sin(3*a),225+7*ga((u-.65)/.14),v)
  return wraparm(x,a,3.74+r+.32*sin(4*pi*v))
 patch('Canon en cuir',sleeves,brace,52,15,boot,handw,1.87,1,.31,True,s==1)
 for v in (0,1):
  cord('Orle damasquiné',sleeves,lambda t:brace(t,v,.85),1.68,gold,handw,64)
  cord('Grain',sleeves,lambda t:brace(t,.093+v*.824,1.14),.56,brass,handw,64)
 for j in [0,1]:
  tour('Bride croisée',192+j*13,199+j*13,brown,5.3,5.34,4.2*(1-2*j),1.36)
  ringbuckle('Boucle du canon',sleeves,wraparm(192+j*19,1.5*pi,6.6),7.8,8.8,-s*(j*2-1)*11,0,handw)
 for x,w,m in [(226,6,brass),(232,4,gold),(242,6,brass),(247,2,goldp)]:tour('Bracelet',x,x+w,m,3.15,3.28,.71,1.36)
 for j in range(5):path('Lacet',sleeves,[brace(.502+i*.057,.21+j*.136+.09*(i%2),1.5) for i in range(4)],.55,thread,handw)
 gem('Glyphe du poignet',sleeves,wraparm(215,1.68*pi,7.81),4.4,8.4,4,handw,81*s,0)
 # Sangles de cuisse
 def cuisse(u,v,r=0):
  a=u*T;y=(435-10*sin(a) if s<0 else 474-17*sin(a))+15*(v-.5)
  return outward(legp(s,y,a),s*a,2.4+r)
 def sideleg(p):return legwt(s,p.y,abs(p.x),p.z)
 patch('Baudrier de cuisse',boots,cuisse,62,7,ink,sideleg,2.19,1,.53,True,s==1)
 for v in (.062,.937):cord('Lisse',boots,lambda t:cuisse(t,v,1.37),.58,welt,sideleg,76)
 if s<0:ringbuckle('Boucle de cuisse',boots,cuisse(-.09,.5,2.96),12,16,12,30,sideleg)

