"""C07 displacement field from the Astreline production pass.

Input is an N by 3 NumPy array of millimetre positions in the local
face frame, relative to the reference eye line. The result is a vector
offset in millimetres. This excerpt stops before rig and surface updates.
"""
import numpy as np
import math

def S(t,a,b):
 u=np.clip((t-a)/(b-a),0,1)
 return u*u*u*(10-15*u+6*u*u)

def cubic(t,knots,V):
 # Nonuniform cubic Hermite interpolation with shared tangents
 k=np.array(knots,float);v=np.array(V,float)
 d=np.gradient(v,k,axis=0)
 ix=np.clip(np.searchsorted(k,t)-1,0,len(k)-2)
 l=k[ix+1]-k[ix];a=np.clip((t-k[ix])/l,0,1)
 if v.ndim>1:l=l[:,None];a=a[:,None]
 return (1-3*a*a+2*a**3)*v[ix]+(3*a*a-2*a**3)*v[ix+1]+a*(1-a)*l*((1-a)*d[ix]-a*d[ix+1])

def field(p):
 x,y,z=p.T;w=abs(x)
 # Stations: vertical position, lateral silhouette, cheek width, side height,
 # lateral depth, front depth, vertical front shift
 stations=[
 [-132,0,0,0,0,0,0],[-115,.2,.1,.1,0,-1,.6],
 [-103,0,.2,.8,.2,-1.7,1.35],[-93,0,.6,.75,1,-1.65,1.05],
 [-84,-.25,.25,.3,1.65,1.65,1.6],[-76,-1.25,-.6,.6,1.9,-1.4,2.4],
 [-68,-.65,-.2,.95,1.8,-1.1,1.0],[-57,.45,.65,1.2,2.0,.3,.2],
 [-48,.5,.75,1.0,1.6,1,-.38],[-38,.35,.4,.25,.35,1.7,-2.0],
 [-30,0,-.55,-.25,-.95,-.35,-1.15],[-21,-.35,-1.5,-.35,-1.3,-1.5,-.25],
 [-10,-.1,-1.8,-.25,-1.4,-1.8,0],[0,.4,-1.35,-.35,-1.75,-2.45,0],
 [10,.9,-1.5,-.85,-2.95,-3.3,-.4],[19,1,-1.2,-1.2,-3.25,-1.55,-.35],
 [30,1.2,.1,-.65,-.75,-1.35,0],[45,1.55,.8,0,1,-2.1,0],
 [64,1.5,.9,0,1,-1.65,0],[86,.6,.55,0,.85,0,0],[109,0,0,0,0,0,0]]
 V=np.array(stations)
 outer,inner,lift,edge,mid,up=cubic(y,V[:,0],V[:,1:]).T
 q=S(w,8,50)
 depth=S(z,-2,62)
 shell=S(z,-26,20)*S(y,-128,-85)*S(w,83,69)
 orbit=np.sqrt(((w-34)/21)**2+((y-.4)/9.6)**2)
 hold=S(orbit,.91,2.01)
 # Protect globes, canthi and closing rims as one unit
 side=S(w,30,58)*S(z,98,49)
 dx=((1-side)*inner+side*outer)*S(w,2,43)*shell
 dy=(q*lift+(1-q)*up)*depth
 dz=((1-q)*mid+q*edge)*S(z,9,72)
 dx*=.18+.82*hold
 dy*=hold
 dz*=.14+.86*hold
 # Narrow the base of the nose, support the philtrum and bring mouth corners forward
 def G(a,b,c,d):return np.exp(-((w-a)/b)**2-((y-c)/d)**2)
 front=S(z,78,100)
 dx+=front*S(w,0,12)*(-2.05*G(14,8,-36,12)+2.05*G(22,14,-64,12))
 dz+=front*(-1.6*G(23,14,-64,15)+1.25*G(14,10,-49,19)-1.9*G(0,8,-56,6)+1.4*G(0,11,-36,5))
 dy+=front*(.08*G(0,5,-65,4)+.52*G(11,7,-63,5)-.55*G(21,8,-67,7))
 # The whole socket sits further back; the eye lid and globe move together
 eye=S(orbit,2.15,1)*S(z,51,70)
 dx+=.60*eye;dz-=3.9*eye;dy+=.64*eye
 # lower lid support, brow-to-temple roll, and a continuous concave orbital wall
 dz-=S(z,35,72)*(3.1*G(35,25,0,15)+3.6*G(52,15,0,20)+.9*G(27,20,19,17))
 dz+=S(z,42,82)*(1.2*G(32,26,-18,11)+1.55*G(48,24,38,19))
 dy+=S(z,38,82)*(.8*G(33,22,-23,14)-.75*G(34,24,15,10))
 # alar dome, tip, groove and lip-to-chin
 dz+=front*(1.9*G(13,6,-36,8)-2.5*G(0,10,-29,6)+1.25*G(0,9,-38,5)-.8*G(0,7,-46,6))
 dy-=front*(.5*G(0,11,-37,6)+1.08*G(0,19,-68,12))
 # The curve from temple through zygoma to the cheek
 dz-=S(z,19,64)*(3.1*G(44,23,1.5,15)+3.6*G(55,15,2,23)+1.5*G(21,17,14,18))
 dz+=S(z,45,75)*(.9*G(25,27,32,14)+1.2*G(46,23,-22,14))
 dy+=S(z,35,68)*(-1.06*G(52,13,2,12)+.78*G(31,13,-1,11))
 dx+=S(w,0,20)*S(z,52,84)*(.71*G(20,14,-4,12)-.52*G(50,14,2,15))
 # Soften the alar sidewalls, shorten the bridge and round the columella
 dz+=front*(-1.16*G(0,10,-22,10)+1.8*G(0,11,-31,5)-1.9*G(0,10,-39,5)+1.8*G(12,9,-38,6))
 dx+=front*S(w,0,12)*(.86*G(12,7,-39,6)-.9*G(12,11,-29,7))
 dy+=front*(1.7*G(24,7,-67,7)-.9*G(7,8,-70,8))
 dz+=S(z,59,95)*(-2.2*G(25,11,-65,11)+1.3*G(13,10,-60,11)-.55*G(3,10,-69,10))
 # Sculpt the plane below the mandible from the ear to the chin
 jline=S(w,14,43)*S(z,-22,13)*S(z,83,56)
 dy-=jline*5.7*G(46,22,-71,21)
 dx+=S(w,0,37)*(jline*2.35*G(50,19,-68,20)-3.4*G(48,18,-99,16)*S(z,63,23))
 dz+=S(z,-72,-23)*S(z,83,46)*S(-y,75,126)*S(-y,190,145)*4.3
 dy-=S(z,36,82)*S(-y,80,103)*S(-y,124,111)*1.5
 dx-=S(w,0,8)*front*.85*G(12,9,-37,12)
 # Tune the mandibular turn into the neck, and support the lower cheek
 dx+=S(w,0,32)*(1.9*G(46,17,-83,20)*S(z,18,44)+1.15*G(54,12,-65,16)*S(z,0,30)-1.4*G(48,19,-102,11)*S(z,62,20))
 dy+=S(w,12,42)*S(z,-19,20)*(-2.1*G(53,19,-71,16)+1.0*G(45,17,-48,19))
 dz+=S(z,5,45)*(1.4*G(50,14,-69,20)-.8*G(34,12,-50,20))
 # A gentle outward rise at the outer corner and reduced doming at the top
 dy+=S(z,79,91)*(.025*(w-33)-.69*S(y,-3,6))*G(34,22,1,11)
 ear=S(w,41,73)*S(z,52,1)*S(z,-99,-42)*S(y,-93,-40)*S(y,86,17)
 dz-=10*ear
 dy+=5.8*ear*S(y,-47,4)
 # Shape the whole cervical envelope and roll the jaw into it
 dx+=S(w,0,39)*(S(z,-42,-5)*S(z,45,19)*3.95*G(43,31,-106,16)-S(z,-41,6)*S(z,85,54)*2.65*G(48,18,-79,19))
 dx-=S(w,0,36)*S(z,-54,-20)*S(z,45,20)*2.3*G(43,21,-135,12)
 dz+=S(z,14,42)*S(z,85,58)*(1.55*G(0,39,-98,10)-4.5*G(0,37,-135,22))
 dy+=S(w,21,46)*S(z,-21,8)*(-1.85*G(43,14,-91,12)+.75*G(50,13,-73,13))
 # Round the nose, roll the lower eye rim, and improve the transition from cheek to nose
 dz+=front*(1.9*G(0,11,-29,6)-1.4*G(1,11,-37,6)+1.55*G(16,6,-34,11)-.93*G(12,9,-27,8))
 dx+=S(w,0,8)*front*(.9*G(10,9,-34,8)+.94*G(22,10,-64,10))
 dy+=front*(2.5*G(0,9,-32,7)-1.1*G(11,7,-38,7)+.63*G(23,9,-65,8))
 dz+=S(z,61,83)*(-1.65*G(29,20,-13,12)+.8*G(36,18,-24,14)+.82*G(33,17,-6,4))
 dy+=S(z,61,83)*(.12*y*G(34,17,0,12)-.72*G(34,14,-6,6))
 dz+=S(z,53,79)*(-1.66*G(25,14,-66,12)+.95*G(12,8,-70,9)+.84*G(0,16,-87,9))
 dy+=S(z,61,86)*(-.8*G(6,7,-66,5)+.73*G(8,10,-57,8))
 # Round the tip in profile and carry the alar wings back into the mid face.
 dz+=S(z,92,111)*(-3.43*G(0,10,-29,6)-1.0*G(0,9,-33,9)-3.45*G(12,6,-36,10)+.9*G(0,8,-36,4))
 dx+=S(w,0,9)*front*(.58*G(8,7,-33,7)+.42*G(12,6,-30,4))
 dy+=front*(1.56*G(12,8,-36,7)-1.05*G(0,7,-33,9))
 dz+=S(z,74,98)*(-1.25*G(15,9,-33,10)+.6*G(22,17,-22,14)-1.4*G(34,24,-14,10))
 # Keep the contour of the jaw tangent to the neck and the lips soft at rest
 dx+=S(w,17,38)*(-1.03*G(43,15,-117,9)+.82*G(43,18,-100,9))*S(z,-33,-7)*S(z,39,20)
 dy+=front*(.72*G(22,9,-66,10)-.52*G(24,7,-58,7))
 dz+=S(z,72,97)*(1.27*G(11,10,-61,8)+1.55*G(25,11,-68,12)-.75*G(4,8,-70,7))
 return np.stack((dx*np.sign(x),dy,dz),1)
