def parentrest(o,b):
 o.parent=rig;o.parent_type='BONE';o.parent_bone=b;o.matrix_parent_inverse=(pb[b].matrix@Matrix.Translation((0,pb[b].bone.length,0))).inverted()
for o,b in weights.items():
 if b:parentrest(o,b)
 else:
  assert len(o.vertex_groups) and all(vg.name in pb for vg in o.vertex_groups),o.name
  o.parent=rig;mm=o.modifiers.new('Astreline   ·   déformation','ARMATURE');mm.object=rig;mm.use_deform_preserve_volume=True;o.modifiers.move(len(o.modifiers)-1,0)
update()
print('Pièces liées',len(weights), 'objets',len(char.all_objects),flush=True)

