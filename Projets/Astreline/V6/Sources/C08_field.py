"""C08 displacement field from the Astreline production pass.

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
 def G(a,b,c,d):return np.exp(-((w-a)/b)**2-((y-c)/d)**2)
 # A shared deformation for both vermilion rims. The measured contact is protected.
 xs=[-5,0,4,8,12,16,19,21,23,25,26.5,29,33,38]
 seam=cubic(w,xs,[-65.25,-66.1,-65.55,-64.4,-63.5,-62.95,-62.7,-62.95,-63.44,-63.65,-64,-64,-64,-64])
 up=cubic(w,xs,[1.0,1.06,1.11,.55,-.77,-2.56,-3.16,-3.16,-2.53,-1.37,-.43,.04,0,0])
 v=y-seam
 lip=S(z,68,85)*S(y,-88,-78)*S(y,-38,-49)*S(w,38,31)
 # Elevation towards the corners, lower roll and anatomically rounded upper border
 dy=lip*(up*np.exp(-(v/8.1)**2)-.57*G(4,10,-55,4.1)-.32*G(8,14,-75,5.3))
 dx=-1.60*lip*S(w,3,26)*np.exp(-(v/10.)**2)
 dz=lip*(1.11*G(0,13,-70.2,6.1)+1.03*G(11.5,8,-70.6,4.35)-1.38*G(6,14,-54.3,4.4)+.48*G(5,11,-59.6,3.4))
 # Give the lip a rim right up to a short recessed commissural fold
 dz+=lip*(.54*np.exp(-((w-19)/6.7)**2-((v+3.1)/3.7)**2)+.18*np.exp(-((w-19)/7.)**2-((v-2.2)/2.8)**2))
 dz+=lip*(-.78*np.exp(-((w-26.1)/3.45)**2-((v-.42)/2.16)**2)+.63*G(28,5,-69.4,4.5)+.68*G(30,5,-63.4,3.9))
 dz+=lip*(.97*G(16,12,-63.7,3.15)+.85*G(3,10,-65,3.)+.66*G(19,12,-55.4,4.7)+.88*G(13,11,-77,5.1))
 # Flatten the central dark fold, wrap the corners further around the dental arc.
 dz+=lip*(.76*G(1,11,-68.5,2.95)-.73*G(2,12,-75.1,4.4)-1.5*G(25,6.6,-63.9,5.2)+.55*G(20,7,-72,5.2))
 dz+=lip*(.96*G(4,17,-79.2,4.6)-.48*G(4,14,-58,3.7)+.51*G(13,10,-70,5.8))
 # Reroute the bony angle into a continuous line. Keep the chin, ramus maximum and throat fixed.
 # Curve in side view. d is positive immediately above the intended plane break.
 zz=[-18,-9,0,8,15,24,35,45,55,65,75,84,95]
 c=cubic(z,zz,[-27,-43,-55,-66,-73,-78.5,-83,-86.5,-88.9,-91.3,-96.8,-102.3,-105.])
 cx=cubic(z,zz,[57,57,56,55,54,53,50,47,45,40,31,20,10])
 d=y-c
 radius=w-cx
 mask=S(z,-20,4)*S(z,91,74)*S(w,14,34)*S(y,-112,-97)*S(y,-46,-65)
 fx=mask*np.exp(-((radius-1)/15)**2)
 # Taper lift from the corner to the chin and sharpen the transition underneath with a continuous roll
 lift=5.3*G(49,22,-82,22)*S(z,85,47)+1.42*G(37,13,-91,17)*S(z,42,64)
 dy+=mask*lift
 fall=np.exp(-((d+3.1)/7.51)**2)
 inner=np.exp(-((d+12.6)/8.65)**2)
 dx+=fx*(1.14*fall-1.56*inner-.29*np.exp(-((d-11)/13)**2))
 dy+=fx*(-.58*fall+.83*inner)
 dz+=fx*S(z,38,76)*(.85*fall-.88*inner)
 # The back edge of the ramus in front of the ear
 trim=S(y,-92,-73)*S(y,-48,-61)*S(w,30,51)
 dx+=trim*(1.03*np.exp(-((z-12+.28*(y+69))/11.)**2)-1.44*np.exp(-((z+3+.32*(y+69))/11.5)**2))
 dy+=mask*(.81*G(53,10,-74,15)+.34*G(34,12,-96,11))
 dx-=mask*(.43*G(49,14,-80,14)+.49*G(54,8,-73,17))*S(z,69,32)
 # Carry the line back toward the earlobe while maintaining the front-view span
 side=S(w,27,51)*S(z,-22,0)*S(z,66,21)*S(y,-106,-84)*S(y,-48,-64)
 dz-=side*4.68*np.exp(-((y+76)/18.5)**2)
 dy-=side*(1.55*G(50,13,-78,16)+.45*G(52,12,-62,21))
 dx+=side*(.35*G(53,9,-75,9)-.77*G(44,11,-84,11))
 dx+=fx*(.72*np.exp(-((d+4.3)/6.7)**2)-.43*np.exp(-((d-6)/9.3)**2))*S(z,63,38)
 # Smooth tangent from the lower cheek towards the jaw. Exact lock of the widest section.
 dx*=1.-S(w,38,53)*S(y,-60,-49)
 dy*=1.-S(w,38,53)*S(y,-60,-49)
 dz*=1.-S(w,38,53)*S(y,-60,-49)
 return np.stack((dx*np.sign(x),dy,dz),1)
