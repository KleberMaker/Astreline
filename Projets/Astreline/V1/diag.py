bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
from collections import Counter
cnt=Counter()
for y in range(182,207):
 ss=[]
 for x in range(483,554):
  v=Vector(world((x,y,500)));w=Vector(world((x,y,-100)))-v
  hit,p,n,idx,obj,matr=S.ray_cast(dg,v,w.normalized(),distance=w.length)
  key=obj.name if hit else 'empty'
  if not ss or key!=ss[-1][1]:ss.append((x,key,round(view(p)[2])))
  cnt[key]+=1
 print(y,ss)
print(cnt)
for o in model.all_objects:
 if o.type!='MESH':continue
 mn,mx=np.array([view(o.matrix_world@Vector(p)) for p in o.bound_box]).min(0),np.array([view(o.matrix_world@Vector(p)) for p in o.bound_box]).max(0)
 if (mx-mn).max()>1200:print(o.name,mn,mx)

