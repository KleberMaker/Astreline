"""C10 displacement field from the Astreline production pass.

Input is an N by 3 NumPy array of millimetre positions in the local
face frame, relative to the reference eye line. The result is a vector
offset in millimetres. This excerpt stops before rig and surface updates.
"""
import numpy as np
import math

def S(t,a,b):
 u=np.clip((t-a)/(b-a),0,1)
 return u*u*u*(10-15*u+6*u*u)

def field(p):
 x,y,z=p.T;w=abs(x);t=y+64.65-.19*(w-25)
 outer=S(w,11,19)*S(w,41,33)*S(y,-80,-74)*S(y,-48,-55)*S(z,65,81)
 def G(a,b,c,d):return np.exp(-((w-a)/b)**2-((t-c)/d)**2)
 dz=outer*(1.65*G(23.,8.15,.42,7.25)+1.83*G(22.1,5.1,.6,3.9)+.52*G(22.4,3.25,-.32,2.5))
 return np.stack((0*x,0*y,dz),1)
