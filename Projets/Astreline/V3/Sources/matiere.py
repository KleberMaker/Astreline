# Palette peinte sur le maillage. Le relief microscopique est calculé dans les coordonnées de repos.
def mtl(prefix):
 return next(m for m in bpy.data.materials if m.name.startswith(prefix))
kh=mat('A03 | Maquillage des cils','24151a',.59)
brun=mat('A03 | Sourcils et duvet','422a24',.58)
cil=mat('A03 | Cils','1c1012',.49)
water=mat('A03 | Ligne lacrymale','a85b50',.26,coat=.19)
glint=mat('A03 | Éclat cornéen','fff7ee',.15,e=1.27)
sclere=mat('A03 | Sclérotique','c7b1a6',.34,coat=.09,paint=True)
iris=mat('A03 | Iris jade','318682',.195,coat=.035,paint=True)
bs(iris).inputs['Specular IOR Level'].default_value=.10
bs(sclere).inputs['Specular IOR Level'].default_value=.15
muqueuse=mat('A03 | Muqueuse','512327',.48,paint=True)
derma=mat('A03 | Peau • sous-tons et pores','bf8768',.49,paint=True,skin=True)
rouge=mat('A03 | Lèvres • rose thé','b76157',.414,paint=True,skin=True)
def micro(m,lip=False):
 p=bs(m);g=m.node_tree;link=g.links.new
 p.inputs['Subsurface Weight'].default_value=.103 if not lip else .070
 p.inputs['Subsurface Scale'].default_value=.0016
 p.inputs['Specular IOR Level'].default_value=.389 if not lip else .404
 pos=nd(m,'TexCoord',-1850,-85)
 v=pos.outputs['Generated']
 xyz=nd(m,'VectorMath',-1590,-45);xyz.operation='MULTIPLY';xyz.inputs[1].default_value=(.196,.235,.32) if not lip else (.253,.149,.12);link(v,xyz.inputs[0])
 def cells(size,y):
  o=nd(m,'TexNoise',-1310,y);link(xyz.outputs[0],o.inputs[0]);o.inputs['Scale'].default_value=size;o.inputs['Detail'].default_value=2.6;o.inputs['Roughness'].default_value=.61
  return o.outputs[0]
 coarse=cells(370,387);grain=cells(1470 if not lip else 945,3)
 rr=nd(m,'MapRange',-667,141);rr.inputs[1].default_value=.18;rr.inputs[2].default_value=.87
 rr.inputs['To Min'].default_value=.25 if not lip else .212;rr.inputs['To Max'].default_value=.61 if not lip else .502;link(grain,rr.inputs[0]);link(rr.outputs[0],p.inputs['Roughness'])
 mt=nd(m,'MixRGB',-344,534);mt.blend_type='MULTIPLY';mt.inputs[0].default_value=.236
 link(p.inputs['Base Color'].links[0].from_socket,mt.inputs[1]);link(coarse,mt.inputs[2])
 mt2=nd(m,'MixRGB',-132,527);mt2.blend_type='MULTIPLY';mt2.inputs[0].default_value=.28
 link(mt.outputs[0],mt2.inputs[1]);link(grain,mt2.inputs[2]);link(mt2.outputs[0],p.inputs['Base Color'])
 pore=nd(m,'TexVoronoi',-1260,-429);pore.feature='F1';pore.voronoi_dimensions='3D';link(xyz.outputs[0],pore.inputs[0]);pore.inputs['Scale'].default_value=1640
 h=nd(m,'Math',-905,-361);h.operation='MULTIPLY_ADD';h.use_clamp=True;h.inputs[1].default_value=2.6;h.inputs[2].default_value=-.28;link(pore.outputs['Distance'],h.inputs[0])
 mix=nd(m,'MixRGB',-682,-281);mix.inputs[0].default_value=.23 if not lip else .07
 link(grain,mix.inputs[1]);link(h.outputs[0],mix.inputs[2])
 bump=nd(m,'Bump',-331,-200);bump.inputs['Strength'].default_value=.44 if not lip else .53;bump.inputs['Distance'].default_value=.000183
 link(mix.outputs[0],bump.inputs['Height']);link(bump.outputs[0],p.inputs['Normal'])
micro(derma);micro(rouge,True)
def ink(h):return sr(h)
tan=ink('ac7053');blush=ink('d97462');sun=ink('e4ac83');sienna=ink('8c493d');deep=ink('2d1317');base=ink('d09271');umber=ink('52302d')
def colorface(x,y,d):
 X=abs(x);c=blend(ink('ca8e6e'),base,.75*smooth(-120,225,d)*smooth(691,559,y))
 if d<30:return c
 f=smooth(38,164,d)
 for h,t in [
 (sienna,.32*ga((X-19)/6)*ga((y-465)/13)),
 (sun,.4*ga((X-9)/4.3)*ga((y-461)/12)),(umber,.21*ga((X-34)/8.5)*ga((y-441)/3.3)),
 (tan,.21*ga((X-167)/42)*ga((y-455)/96)),(sun,.43*ga(x/69)*ga((y-217)/74)),(sun,.19*ga(x/41)*ga((y-569)/27)),
 (blush,.49*ga((X-116)/56)*ga((y-395+.18*(X-112))/48)),(blush,.41*ga(x/42)*ga((y-416)/24)),(sienna,.36*ga((X-31)/12)*ga((y-368)/42)),
 (sienna,.28*ga((X-47-(y-451)*.50)/11)*ga((y-468)/34)),(sienna,.43*ga(x/48)*ga((y-538)/14)),
 (sienna,.33*ga((X-63)/18)*ga((y-501)/13)),(sienna,.58*ga((X-92)/69)*ga((y-322)/43)),
 (umber,.71*ga((X-125)/51)*ga((y-306)/23)),(deep,.35*ga((X-76)/48)*ga((y-306)/20)),
 (sun,.32*ga((X-108)/50)*ga((y-273)/16)),(sienna,.6*ga((X-97)/54)*ga((y-347)/16)),
 (sienna,.36*ga((X-41.3)/5.5)*ga((y-429.9)/12.1)),(umber,.15*ga((X-30)/12)*ga((y-443.7)/5.5)),
 (sun,.32*ga((X-31)/8)*ga((y-422)/7.4)),(sienna,.22*ga((X-29)/7)*ga((y-412)/10)),
 (tan,.29*ga((X-133)/32)*ga((y-454)/43)),(sun,.22*ga((X-99)/45)*ga((y-375)/14))]:
  if t>.001:c=blend(c,h,t*f)
 return c

