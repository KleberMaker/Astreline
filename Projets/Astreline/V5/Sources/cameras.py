def placecam(c,f,a,h,center,e=0,lens=95):
 ca=c.data
 ca.lens=lens;ca.sensor_fit='AUTO';ca.sensor_width=36;ca.type='PERSP'
 a=rad(a);e=rad(e);aim=V((sin(a)*cos(e),-cos(a)*cos(e),sin(e)))
 k3(c,'location',f,W(center)+aim*(lens*h*U/36))
 k3(c,'rotation_euler',f,(-aim).to_track_quat('-Z','Y').to_euler('XYZ',c.rotation_euler))
master.name='A   /   Appel   ·   en pied'
detail=bpy.data.objects.new('B   /   Éveil   ·   paume',master.data.copy());studio.objects.link(detail)
for f,ang,h,p,inc in [(1,-16,971,(-9,411,44),1.6),(14,-15,978,(-8,403,45),1.6),(39,-10.9,1005,(-5,380,47),1.8),(49,-10.25,996,(-5,380,48),1.7),(68,-10.9,975,(-11,418,49),1.5),(75,-11.2,959,(-13,417,49),1.4)]:placecam(master,f,ang,h,p,inc,97)
for f,ang,h,p,inc in [(69,17,549,(66,224,76),4),(88,18,501,(59,214,80),4.6),(102,18.75,489,(60,210,82),4.8),(118,19.5,486,(68,208,78),4.25),(134,20,476,(69,202,77),3.7),(146,20.2,470,(68,199,77),3.5)]:placecam(detail,f,ang,h,p,inc,85)
S.timeline_markers.new('01    Le sceptre',frame=1).camera=master
S.timeline_markers.new('02    Dans la paume',frame=73).camera=detail
for f,n in [(16,'Anticipation'),(42,'Sommet'),(59,'Appui'),(96,'Concentration'),(111,'Ouverture'),(127,'Suspension')]:S.timeline_markers.new(n,frame=f)
S.frame_set(1);update()
