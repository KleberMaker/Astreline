"""Astreline V6 · C22. Existing hair, jewelry and highlights in millimetres."""
import bpy as b, numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from math import pi,cos,sin
def apply(scene):
    V=lambda q:np.asarray(q,float)
    U=lambda q:q/max(1e-10,np.linalg.norm(q))
    h=b.data.collections['12 • Chevelure sculptée']
    assert '22 • Bijoux et rubans' not in b.data.collections
    jewelry=b.data.collections.new('22 • Bijoux et rubans');h.children.link(jewelry)
    silk=b.data.collections.new('22 • Mèches de soie');h.children.link(silk)
    if h.asset_data:
        h.asset_data.description='Astreline V6 • Tresse acajou, mèches de soie et parure assortie au costume.'
        if not h.asset_data.tags.get('C22'):h.asset_data.tags.new('C22')
    mt=[b.data.materials['C20 • '+n] for n in ('Or vieilli','Or poli','Laiton patiné','Saphir lagon','Acier bruni')]
    hairs=[b.data.materials['C12 • '+n] for n in ('Ombre','Acajou','Noisette')]
    for j,m in enumerate(hairs):
        nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
        bs.inputs['Specular IOR Level'].default_value=.215
        bs.inputs['Anisotropic'].default_value=.59
        bs.inputs['Sheen Weight'].default_value=.032
        bs.inputs['Roughness'].default_value=.408-j*.019
        ramp=next(n for n in nt.nodes if n.type=='VALTORGB').color_ramp
        for e,sc in zip(ramp.elements,[(.88,.83,.94),(.85,.89,.98)]):
            e.color=(*[x*w for x,w in zip(e.color[:3],sc)],1.)
        high=next(n for n in nt.nodes if n.label=='Fibrage discret')
        high.inputs['Distance'].default_value=.00036
        next(n for n in nt.nodes if n.label=='Soie' and n.type=='VECT_MATH').inputs[1].default_value=(4.3,136,1)
    def mesh(name,verts,faces,ids,smooth=True,mat=None):
        label='C22 • '+name
        me=b.data.meshes.new(label);me.from_pydata((V(verts)*.001).tolist(),[],faces);me.update()
        for m in mt if mat is None else [mat]:me.materials.append(m)
        if ids is not None:me.polygons.foreach_set('material_index',np.asarray(ids,dtype='i'))
        if smooth:me.polygons.foreach_set('use_smooth',np.ones(len(faces),'?'))
        o=b.data.objects.new(label,me)
        (jewelry if mat is None else silk).objects.link(o)
        return o
    def tube(name,rows,indices,wrap=False,smooth=True,mat=None):
        q=V(rows);nj,n=q.shape[:2];f=[];ix=[]
        for j in range(nj if wrap else nj-1):
            a=j*n;c=(j+1)%nj*n
            for i in range(n):
                y=(i+1)%n;f.append((a+i,a+y,c+y,c+i));ix.append(indices[j%len(indices)])
        return mesh(name,q.reshape(-1,3),f,ix if mat is None else None,smooth,mat)
    def ring(name,c,x,z,r,w,idx=0):
        y=np.cross(x,z)
        rows=[[c+(r+w*cos(u))*(x*cos(v)+z*sin(v))+w*sin(u)*y for v in np.arange(36)*2*pi/36] for u in np.arange(10)*2*pi/10]
        return tube(name,rows,[idx],True)
    def jewel(name,c,x,z,rx,rz,depth):
        y=np.cross(x,z)
        shape=[(.07,1),(-.07,1),(-1,.03),(-1,-.03),(-.07,-1),(.07,-1),(1,-.03),(1,.03)]
        rows=[]
        for k,r in [(-.72,.54),(-.26,.98),(-.12,1.18),(.05,1.18),(.2,1.03),(.17,.95),(.33,.9),(.93,.43)]:
            rows.append([c+y*k*depth+(a*x*rx+t*z*rz)*r for a,t in shape])
        o=tube(name,rows,[3,2,0,1,2,1,3,3],True,False)
        # Close front and back tables individually.
        import bmesh
        bm=bmesh.new();bm.from_mesh(o.data);bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm,geom=list(bm.faces)[-8:],context='FACES_ONLY')
        bm.verts.ensure_lookup_table()
        for ii in [list(range(7,-1,-1)),list(range(56,64))]:
            f=bm.faces.new([bm.verts[i] for i in ii]);f.material_index=3
        bm.to_mesh(o.data);bm.free()
        be=o.modifiers.new('Biseau du serti','BEVEL');be.width=.00012;be.segments=2
        return o
    # Ear anchors are projected onto the actual lobe on both sides.
    dg=b.context.evaluated_depsgraph_get();head=b.data.objects['head_lod0_mesh']
    bh=BVHTree.FromObject(head,dg)
    z=V([0,0,1])
    for sign,sd in [(1,' G'),(-1,' D')]:
        x=U(V([.80,.60*sign,0]));y=np.cross(x,z)
        at=Vector([.068*sign,.005,1.45]);wm=head.matrix_world;iv=wm.inverted()
        hit=bh.ray_cast(iv@(at+Vector(y)*.045),iv.to_3x3()@Vector(-y))[0]
        anchor=V(wm@hit)*1000 if hit else V(at)*1000
        print('Lobe',sd,anchor,flush=True)
        a=anchor+y*1.1
        jewel('Clou'+sd,a,x,z,3.54,4.78,2.77)
        ring('Attache'+sd,a-6.57*z+y*.21,y,z,2.86,.84,0)
        ring('Bélière'+sd,a-10.54*z,x,z,2.76,.70,1)
        p=a-24.65*z
        jewel('Pampille'+sd,p,x,z,7.44,11.86,5.67)
        ring('Pointe'+sd,p-14.48*z,x,z,1.19,.66,1)
    # Terminal cuff fitted around the gathered ends.
    def cuff(t,dh,offset):
        x=-82.8+(.8*dh)/8
        y=-195.+.45*dh
        return [x+(22.48+offset)*sin(t),y-(21.47+offset)*cos(t),1264.8+dh+2*sin(t)]
    rr=[(-8.1,-.58),(-8.2,.9),(-7.35,1.95),(-5.89,1.98),(-5.3,.83),(-4.4,.74),(0,.91),(4.5,.78),(5.4,.86),(6.1,1.88),(7.3,1.96),(8.2,1.05),(8.2,-.55)]
    tube('Manchon de tresse',[[cuff(t,a,q) for t in np.arange(64)*pi/32] for a,q in rr],[0,0,1,0,2,4,4,2,0,1,0,0,2],True)
    jewel('Sceau de tresse',V(cuff(0,0,1.4)),V([1,0,0]),U(V([0,.42,1])),6.34,9.25,4.91)
    for way in [-1,1]:
        a=way*.66
        jewel('Flanc du sceau',V(cuff(a,0,1.09)),V([cos(a),sin(a),0]),z,2.67,4.28,1.94)
    # Interpolate braid profiles to follow individual strands.
    paths=[]
    for o in [b.data.objects['Tresse | '+str(i)] for i in [1,2,3]]:
        ob=o.evaluated_get(dg);mesh0=ob.data
        xyz=np.empty(len(mesh0.vertices)*3,'f');mesh0.vertices.foreach_get('co',xyz)
        wm=np.array(ob.matrix_world);q=(xyz.reshape((-1,3))@wm[:3,:3].T+wm[:3,3])*1000
        rows=q.reshape((-1,64,3));centers=rows.mean(axis=1)
        lengths=np.r_[0,np.cumsum(np.linalg.norm(np.diff(centers,axis=0),axis=1))]
        paths.append((rows,centers,lengths))
    for j,elev in enumerate([1386.,1328.]):
        choices=[]
        for k,(rows,centers,lengths) in enumerate(paths):
            i=np.argmin(abs(centers[:,2]-elev))
            choices.append((centers[i,1],i,k))
        _,i,k=min(choices);rows,centers,lengths=paths[k]
        print('Bague',k,i,centers[i],flush=True)
        def band(a,r):
            u=np.clip(lengths[i]+a,lengths[1],lengths[-2])
            i0=np.searchsorted(lengths,u)-1
            q=(u-lengths[i0])/(lengths[i0+1]-lengths[i0])
            P=rows[i0]*(1-q)+rows[i0+1]*q;c=P.mean(0)
            vec=P-c
            return P+vec/np.linalg.norm(vec,axis=1)[:,None]*r
        prof=[(-5.,-.6),(-5.,1.),(-4.35,1.74),(-3.2,1.76),(-2.6,.96),(-1.85,1.14),(1.85,1.14),(2.6,.96),(3.2,1.76),(4.35,1.74),(5.,1.),(5.,-.6)]
        tube('Bague de mèche '+str(j+1),[band(a,r) for a,r in prof],[2,0,1,0,2,0,2,0,1,0,2,2],True)
    # Fine accents. Guide sections are aligned by parallel transport and weighted to clean tips.
    def strand(name,guide,shade):
        q=V(guide);q=np.vstack([q[0]*2-q[1],q,q[-1]*2-q[-2]])
        t=np.arange(9)[:,None]/9
        path=np.vstack([.5*(2*a+(c-v)*t+(2*v-5*a+4*c-r)*t**2+(-v+3*a-3*c+r)*t**3) for v,a,c,r in zip(q,q[1:],q[2:],q[3:])]+[q[-2:-1]])
        n=16;rows=[];X=V([0,-1.,0])
        for i,(p,d) in enumerate(zip(path,np.gradient(path[:,:3],axis=0))):
            a=U(d);X=U(X-np.dot(a,X)*a);Y=np.cross(a,X)
            rows.append([p[:3]+max(.007,p[3])*(.67*X*cos(t+i*.023)+Y*sin(t+i*.023)) for t in np.arange(n)*2*pi/n])
        o=tube(name,rows,[0],mat=hairs[shade]);me=o.data
        uv=me.uv_layers.new(name='Fil')
        d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path[:,:3],axis=0),axis=1))]
        data=[]
        for i in range(len(rows)-1):
            for j in range(n):
                data.extend([(d[u]/185.,v/n) for u,v in [(i,j),(i,j+1),(i+1,j+1),(i+1,j)]])
        uv.data.foreach_set('uv',np.asarray(data,'f').ravel())
        me.attributes.new('Finesse','FLOAT','POINT').data.foreach_set('value',np.repeat(.32*np.clip(path[:,3]/4,0,1),n).astype('f'))
    strand('Revers de la frange',[(6,-85,1569,.05),(-14,-111,1574,2.1),(-40,-122,1547,3.8),(-71,-122,1524,2.7),(-93,-111,1531,1.43),(-101,-92,1548,.4),(-92,-74,1556,.01)],1)
    strand('Ourlet de la vague',[(10,-99,1577,.05),(-8,-114,1593,2.1),(-39,-117,1596,3.2),(-71,-106,1584,2.5),(-92,-87,1587,1.1),(-87,-70,1605,.37),(-71,-64,1609,.01)],2)
    strand('Contrejour',[(17,-86,1558,.018),(43,-97,1567,2.9),(73,-89,1557,3.71),(95,-77,1538,2.9),(111,-59,1516,1.3),(110,-46,1497,.32),(104,-49,1489,.006)],2)
    strand('Échappée',[(48,-78,1541,.03),(60,-82,1519,1.71),(68,-68,1484,1.78),(85,-60,1460,1.31),(102,-52,1441,.84),(111,-47,1422,.5),(109,-46,1407,.18),(99,-50,1393,.01)],1)
    strand('Tempe en lumière',[(-90,-44,1519,.02),(-103,-51,1480,1.9),(-120,-65,1457,2.41),(-129,-69,1430,1.56),(-112,-81,1400,.83),(-98,-97,1395,.31),(-84,-107,1401,.012)],1)
    strand('Boucle du ruban',[(-91,-204,1259,.01),(-98,-209,1243,2.64),(-93,-213,1226,3.),(-93,-208,1209,2.2),(-108,-201,1192,.93),(-108,-203,1181,.27),(-103,-204,1176,.01)],1)
    strand('Retombée de soie',[(-79,-209,1259,.01),(-69,-217,1238,2.4),(-65,-215,1225,3.),(-74,-216,1202,1.52),(-87,-213,1192,.91),(-87,-204,1184,.01)],2)
    strand('Éclat de pointe',[(-86,-211,1259,.01),(-84,-215,1240,1.8),(-80,-218,1232,1.57),(-83,-219,1216,1.53),(-92,-214,1200,.71),(-102,-211,1193,.01)],1)
    strand('Vague arrière',[(20,-36,1621,.08),(5,-1,1629,3.7),(-19,33,1617,5.1),(-44,67,1591,4.8),(-53,91,1571,1.38),(-55,96,1563,.01)],1)
    scene['C22 • Parure']='Deux attaches sur les lobes, tresse à trois bagues, mèches et reflets. Éléments dans 12 • Chevelure sculptée.'
    b.context.view_layer.update()
