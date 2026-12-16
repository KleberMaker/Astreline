mod('poses')
haircol.hide_render=True
render(closide,572,716,8,'Etudes/NuqueProfil3')
gesto();xyz('Tête',14,30,3);update()
render(cam('Torsion',(0,106,7),160,202,122),574,718,7,'Etudes/NuqueEssai3')
reset();rig['Mâchoire']=.89;rig['Sourire']=.25;update()
render(cam('Expression',(0,106,7),160,202,47),574,718,7,'Etudes/NuqueExpression3')

