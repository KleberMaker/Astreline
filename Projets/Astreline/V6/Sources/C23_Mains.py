"""Astreline C23. Finger controls and staff grip, using the C17 and C19 loops."""
import bpy as b
from math import radians
from mathutils import Vector, Quaternion
import numpy as np
CENTER_R=Vector((-.581,.016,1.213))
AXIS_R=Vector((-.125,-1.,.04)).normalized()
CENTER_L=Vector((.581,.016,1.213))
AXIS_L=Vector((.125,-1.,.04)).normalized()
digits=('Auriculaire','Annulaire','Majeur','Index','Pouce')
coords=[
 [(579.,43.,1238.),(605.2,46.,1236.),(621.7,48.9,1234.4),(636.6,51.4,1232.2)],
 [(587.,27.,1239.),(622.8,29.,1237.),(645.1,30.7,1235.3),(665.4,32.2,1233.1)],
 [(591.,9.,1240.5),(630.3,9.3,1238.6),(655.3,9.3,1236.9),(678.,9.4,1234.7)],
 [(589.,-9.5,1241.),(625.9,-11.6,1239.2),(649.,-13.3,1237.5),(670.1,-14.8,1235.4)],
 [(543.,-11.,1244.),(564.,-34.,1243.),(592.,-43.,1238.),(619.,-46.7,1235.8)]]
angles=[(28.,81.,143.),(40.,117.,168.),(45.,128.,177.),(37.,113.,168.)]
def suffix(side):return '.'+side[-1].upper()
def names(side):
 return [f'{d} {n+1:02d}'+suffix(side) for d in digits for n in range(3)]
def arm(scene):
 return next(o for o in scene.objects if o.type=='ARMATURE' and o.data.bones.get('Main.R') and o.data.bones.get('Pied.L'))
def grip(scene,side,fraction):
 rig=arm(scene)
 side=suffix(side);s=1. if side=='.L' else -1.
 f=min(1.,max(0.,float(fraction)))
 chain=names(side)
 for i in range(5):
  prior=Quaternion()
  for j in range(3):
   pb=rig.pose.bones[chain[i*3+j]]
   if i<4:
    turn=Quaternion((0,s,0),radians(angles[i][j]))
   else:
    # First metacarpal traverses the palm. The distal pad then closes below the haft.
    p,q=coords[4][j:j+2]
    initial=Vector((s*(q[0]-p[0]),q[1]-p[1],q[2]-p[2])).normalized()
    x,y,z=[(4.,-16.,-27.),(14.,-9.,-21.),(26.,3.,1.)][j]
    target=Vector((x*s,y,z)).normalized()
    turn=Quaternion(target,s*radians([12.,43.,86.][j])) @ initial.rotation_difference(target)
   R=pb.bone.matrix_local.to_quaternion()
   local=R.inverted() @ prior.inverted() @ turn @ R
   pb.rotation_mode='QUATERNION'
   pb.rotation_quaternion=Quaternion().slerp(local,f)
   prior=turn
 return chain
def apply(scene):
 rig=arm(scene)
 body=scene.objects['Astreline • Morphologie C17']
 nails=scene.objects['Astreline • Ongles']
 if rig.data.bones.get(names('R')[0]):return
 def attach(ob):
  if any(m.type=='ARMATURE' and m.object==rig for m in ob.modifiers):return
  m=ob.modifiers.new('C23 • Articulations','ARMATURE');m.object=rig;m.use_deform_preserve_volume=True
  ob.modifiers.move(len(ob.modifiers)-1,0)
 attach(body);attach(nails)
 # The small separate nail surfaces follow the same removable heel key as the feet.
 title='C20 • Cambrure de botte'
 if body.data.shape_keys and body.data.shape_keys.key_blocks.get(title) and not nails.data.shape_keys and any(v.co.z<.4 for v in nails.data.vertices):
  nails.shape_key_add(name='Basis',from_mix=False)
  nk=nails.shape_key_add(name=title,from_mix=False)
  def cubic(t):
   t=max(0.,min(1.,t));return t*t*(3.-2.*t)
  for v in nk.data:
   if v.co.z>.4:continue
   x,y,z=v.co*1000
   c=94. if x>0 else -94.
   a=cubic((y+85.)/91.);t=cubic((-y-132.)/40.)
   v.co=Vector((x+(c-x)*(.143*a+.026*t+.031),y+8.*(1-a)-2.5*a-5.*cubic((z-20.)/46.)*(1-a),z+51.5*a+2.7*t+3.33*(1-cubic((z-3.)/22.))))*.001
  nk.value=body.data.shape_keys.key_blocks[title].value
 b.context.view_layer.objects.active=rig
 rig.hide_set(False);rig.select_set(True)
 if b.context.mode!='OBJECT':b.ops.object.mode_set(mode='OBJECT')
 b.ops.object.mode_set(mode='EDIT')
 fc=rig.data.collections.new('Doigts')
 for side,s in [('.R',-1),('.L',1)]:
  for i in range(5):
   par=rig.data.edit_bones['Main'+side]
   for j in range(3):
    bone=rig.data.edit_bones.new(names(side)[i*3+j])
    p,q=coords[i][j:j+2]
    bone.head=Vector((s*p[0],p[1],p[2]))*.001;bone.tail=Vector((s*q[0],q[1],q[2]))*.001
    bone.align_roll(Vector((0,0,1.)))
    bone.parent=par;bone.use_connect=j>0
    bone.use_deform=True;fc.assign(bone);par=bone
 b.ops.object.mode_set(mode='OBJECT')
 def ease(t):
  t=min(1.,max(0.,t));return t*t*(3.-2.*t)
 def group(ob,n):return ob.vertex_groups.get(n) or ob.vertex_groups.new(name=n)
 def weights_for(p,k=None):
  x=abs(p.x)*1000;y=p.y*1000
  if k is None:
   if x<530:return None
   if y<-16. and x<587:
    k=4
    a=ease((-y-15.)/13.)*ease((x-529.)/14.)
    return (k,a,0.,0.)
   if x<565:return None
   k=min(range(4),key=lambda j:abs(y-coords[j][0][1]))
  chart=coords[k]
  if k==4:
   a=ease((-y-15.)/13.)*ease((x-529.)/14.)
   if y<-27.:a=1.
   d=ease((x-554.)/20.);e=ease((x-583.)/18.)
  else:
   a=ease((x-chart[0][0]+11.)/22.)
   d=ease((x-chart[1][0]+10.)/20.);e=ease((x-chart[2][0]+8.)/16.)
  return (k,a,d,e)
 for side,s,root in [('.R',-1,7231),('.L',1,2581)]:
  mitt=scene.objects['C19 • Mitaine'+side]
  thread=scene.objects['C20 • Piqûres et empreinte solaire'+side]
  paume=scene.objects['C20 • Paumelle du dos de main'+side]
  chain=names(side)
  for n in chain:
   pb=rig.pose.bones[n];pb.rotation_mode='QUATERNION'
  def assign(ob,vid,wt):
   if wt is None:return
   k,a,d,e=wt
   hand=group(ob,'Main'+side)
   val=next((it.weight for it in ob.data.vertices[vid].groups if it.group==hand.index),0.)
   if a<.00005 or val<.00001:return
   if a>.99999:hand.remove([vid])
   else:hand.add([vid],val*(1.-a),'REPLACE')
   for j,w in enumerate((a*(1.-d),a*(d-e),a*e)):
    if w>.000001:group(ob,chain[k*3+j]).add([vid],val*w,'REPLACE')
  assert len(mitt.data.vertices)==390
  for j in range(969):
   i=root+j
   p=body.data.vertices[i].co
   assert s*p.x>.515
   k=(j-174)//159 if j>=174 else None
   wt=weights_for(p,k)
   assign(body,i,wt)
   if k is None:mi=24+j
   else:
    m=(j-174)%159
    if m>= (48 if k==4 else 36):continue
    mi=198+36*k+m
   assert (mitt.data.vertices[mi].co-p).length<.003
   assign(mitt,mi,wt)
  for v in paume.data.vertices:assign(paume,v.index,weights_for(v.co))
  for v in thread.data.vertices:
   p=v.co
   x,y,z=abs(p.x)*1000,p.y*1000,p.z*1000
   k=None
   if x>589. or (y<-24. and x>556.):
    k=min(range(5),key=lambda j:(x-[596.,611.,618.,615.,572.][j])**2+(y-[45.,27.,9.,-10.,-40.][j])**2)
   assign(thread,v.index,weights_for(p,k))
  for v in nails.data.vertices:
   if v.co.x*s<0:continue
   if v.co.z<.4:
    group(nails,'Pied'+side).add([v.index],1.,'REPLACE')
   else:
    k=v.index//60
    assert k<5
    group(nails,chain[k*3+2]).add([v.index],1.,'REPLACE')
  grip(scene,side,0.)
 rig['C23 • Doigts']='Trois segments par doigt. Main.R reçoit le sceptre.'
 b.context.view_layer.update()
