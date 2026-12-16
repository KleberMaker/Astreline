
# Lissage de flux hors des bordures mobiles, puis volumes sous-cutanés.
ws={}
for (j,k),ix in g.items():
 x,y,d=P3[ix];j=abs(j);z=zgrid[k]
 if k==len(zgrid)-1:continue
 if z>515:ws[ix]=.7*smooth(517,584,z)*smooth(780,705,z)
 if 190<z<277:ws[ix]=.61*smooth(196,245,z)*smooth(286,263,z)
 if j>=9 and 363<z<=515:ws[ix]=.55*smooth(9,14,j)*smooth(26,22,j)*smooth(364,401,z)*smooth(519,472,z)
 if j>27 and 262<z<504:ws[ix]=.5*smooth(26,32,j)*smooth(255,296,z)*smooth(500,449,z)
recalc(ws,15,False)
def skinshape(q,index):
 x,y,d=q;X=abs(x);s=1 if x>0 else -1
 if 348<y<541 and d>55:
  # Soutien continu de la joue sous l'orbiculaire.
  d+=4.4*ga((X-113)/39)*ga((y-413+.22*(X-101))/40)*smooth(356,387,y)*smooth(55,128,d)
  d-=2.38*ga((X-87)/25)*ga((y-489)/26)
  if X<72 and 387<y<467:
   # Modelé arrondi de l'aile, columelle, sillon en forme de C
   al=smooth(16,33,X)*ga((X-35)/10.4)
   x+=s*al*(2.5*ga((y-426)/10)-2.4*ga((y-442)/5)-2.7*ga((y-409)/10))
   y+=.97*al*ga((y-439)/5.5)-1.4*al*ga((y-418)/6)
   d-=2.7*ga((X-37)/10)*ga((y-430)/22)
   d-=1.46*ga((X-24.8)/6.7)*ga((y-426)/7)
   d+=1.22*ga((X-31)/8.5)*ga((y-431)/11.4)
   d-=1.1*ga((X-32)/9)*ga((y-443)/4.38)
   d+=4.1*ga(x/9)*ga((y-441)/8)
   y+=2.6*ga(x/13)*ga((y-438)/10)
   d-=1.75*ga((X-22)/6)*ga((y-437)/8.1)
   y+=1.31*ga((X-19)/8)*ga((y-434)/5)
   y+=1.1*ga((X-25)/9)*ga((y-435)/3.3)
   y+=1.5*ga((X-32)/11)*ga((y-437)/8)
 if y>475:
  # Courbe de la mâchoire entre le masséter et le menton.
  x-=s*(3.52*ga((y-521)/35)*smooth(86,138,X))
  y+=7.3*ga((y-565)/29)*ga((d-108)/98)*ga((X-96)/45)
  d+=6.2*ga((X-80)/44)*ga((y-559)/31)*smooth(22,128,d)
  d+=6.6*ga((X-12)/42)*ga((y-589)/15)*smooth(137,211,d)
  y+=7.42*ga((y-610)/28)*ga(x/56)*smooth(132,209,d)
 if 499<y<547 and d>193:
  y+=1.38*smooth(499,513,y)*smooth(547,533,y)*ga(X/45)
 if d<-87 and y>485:
  d+=12.2*ga((y-593)/44)*smooth(-94,-166,d)
 if 372<y<484 and X>130 and d<26:
  y+=2.75*ga((y-453)/17)*ga((X-156)/30)
  x-=s*6.92*ga((y-443)/19.4)*ga((X-163)/12)*ga((d+26)/24)
 if d<14 and X>137 and 263<y<483:
  x-=s*4.47*ga((y-332)/31.4)*ga((X-197)/21)
  # Rebond de l'hélix et fourche de l'anthélix
  x+=s*(4.7*ga((X-212)/14)*ga((y-359)/37)+3*ga((X-213)/11)*ga((y-324)/18))
 return V((x,y,d))
for i,p in enumerate(P3):
 P3[i]=skinshape(p,i)
 if i in closed:closed[i]=skinshape(closed[i],i)
ws={}
for (j,k),ix in g.items():
 x,y,d=P3[ix];j=abs(j);z=zgrid[k]
 if z>513 and z<743:ws[ix]=.57*smooth(513,558,z)*smooth(736,672,z)
 if 390<z<460 and j<12:ws[ix]=.25*smooth(4,8,j)*smooth(390,404,z)*smooth(460,445,z)
 if 364<z<481 and j>9:ws[ix]=.6*smooth(9,13,j)*smooth(26,22,j)*smooth(364,408,z)*smooth(481,444,z)
for i,t in enumerate(tag):
 if t.startswith('Pavillon'):ws[i]=.167
recalc(ws,6)


# Creux du sillon alaire, modelé du menton et attache du lobe.
for i,p in enumerate(P3):
 x,y,d=p;X=abs(x);s=1 if x>0 else -1
 if 395<y<455 and 13<X<59 and d>214:
  arc=math.sqrt(((y-423.7)/18.1)**2+((X-23.9)/18.9)**2)
  strength=smooth(16,26,X)*smooth(405,423,y)
  dd=ga((arc-1.09)/.132)*strength
  C3[i]=blend(C3[i],umber,min(.42,.28*dd+.14*ga((X-37)/10)*ga((y-440)/4)))
  p.z+=2.8*ga(arc/.85)*smooth(23,35,X)-1.8*dd
 if 383<y<493 and d<22 and X>130:
  p.x+=s*4.1*ga((X-158)/13)*ga((y-430)/22)*ga((d-4)/23)
 if 490<y<650 and d>10:
  p.z+=5.1*ga((X-35)/37)*ga((y-567)/23)*smooth(148,205,d)
  p.x-=s*3.2*ga((X-82)/35)*ga((y-572)/29)*smooth(26,104,d)


# Lissage local de la columelle et de la transition au-dessus de l'aile.
light_smooth={}
for i,p in enumerate(P3):
 if p.z>205 and 391<p.y<472 and abs(p.x)<60 and tag[i] in ('Peau','Fosses.L','Fosses.R'):
  light_smooth[i]=(.355 if tag[i]=='Peau' else .169)*smooth(394,412,p.y)*smooth(463,439,p.y)*smooth(61,44,abs(p.x))
recalc(light_smooth,4,True)


# Continuité de courbure entre la racine du pavillon, la joue et le masséter.
ws={}
for (j,k),ix in g.items():
 X=abs(P3[ix].x);y=P3[ix].y
 w=smooth(74,139,X)*smooth(362,398,y)*smooth(533,493,y)*smooth(4,52,P3[ix].z)
 if w>.0001:ws[ix]=.69*w
for s in [-1,1]:
 for j,ix in enumerate(zones['Pavillon'+side(s)][:4*78]):
  ws[ix]=.36*smooth(3.55,0,j//78)*smooth(1,34,P3[ix].z)
recalc(ws,15,False)

