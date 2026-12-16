if posed:
 def pivot(c,n,b,p):
  objs=list(c.objects)
  x=obj(n,None,c);x.empty_display_type='CIRCLE';x.empty_display_size=.035
  x.location=W(p)
  for ob in objs:
   ob.parent=x;ob.matrix_parent_inverse=Matrix.Translation(-W(p))
  parentrest(x,b)
  return x
 def baton(p):
  x,y,d=p
  return W(grip+V(((x-197)* .558-.169*(d-230)-.022*(y-440),(y-440)*((835.5-grip.y)/(1469-440) if y>440 else .518),(d-230)*.542+.16*(x-197))))
 legacy.update(C=staff,world=baton)
 exec(source('V1/sceptre').split('\n',1)[1],legacy)
 pivot(staff,'Prise  /  Astrolabe','Main.R',grip)
 legacy.update(C=spell,world=lambda p:W((V(p)-V((892,649,66)))*.68+lft+V((4,-9,9))))
 exec(part(source('V1/bras'),'magicpaths=','C=arms'),legacy)
 pivot(spell,'Point d’émission  /  Magie','Main.L',lft)
 for i,m in enumerate(legacy['prism'].data.materials):
  bs(m).inputs['Emission Strength'].default_value*=[1.49,1.14,1.82,1.,2.34][i]
 for lum in spell.objects:
  if lum.type=='LIGHT':lum.data.energy*=2.6
 for lum in staff.objects:
  if lum.type=='LIGHT':lum.data.energy*=1.24
 update()
 exec(part(source('V1/studio'),'comp=bpy.data.node_groups','S.render.image_settings').replace('default_value=.79','default_value=.76'))

