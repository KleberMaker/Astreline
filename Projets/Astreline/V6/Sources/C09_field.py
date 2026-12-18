"""C09 displacement field from the Astreline production pass.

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
 stations=[
 #  z   lateral position, level of plane break, drop, lateral support
 [5,55,-69,0,0],[12,54,-73,0,0],[20,52,-77,.6,.18],
 [28,51,-79.2,2.4,.51],[37,49,-80.6,4.87,.83],
 [46,47,-81.9,7.02,1.32],[55,45,-83.3,8.75,1.66],
 [62,42,-85.7,8.5,1.52],[69,38,-89.2,6.16,1.12],
 [76,31,-94.5,3.45,.47],[82,24,-99.1,1.5,.13],
 [88,17,-103,0,0],[96,12,-105,0,0]]
 st=np.array(stations)
 xx,yy,D,T=cubic(z,st[:,0],st[:,1:]).T
 q=w-xx;v=y-yy
 # Spread weight on both sides of the break, with a tighter turn on the underside.
 support=S(z,12,23)*S(z,87,77)*S(w,14,28)*S(y,-116,-100)*S(y,-53,-69)
 keepMouth=1.-S(z,69,84)*S(w,37,26)*S(y,-88,-78)
 support*=keepMouth
 across=np.exp(-((q+2.55)/16.8)**2)
 roll=np.exp(-((v+2.1)/17.5)**2)
 drop=D*support*across*roll
 dy=-drop*(.91+.09*S(w,27,42))
 dx=T*support*across*(.29*np.exp(-((v-2.8)/10.)**2)-.81*np.exp(-((v+8.5)/10.5)**2))
 dz=-.235*drop*S(z,28,63)
 return np.stack((dx*np.sign(x),dy,dz),1)
