"""Astreline V6 • Instrument lunaire. Unités Blender en mètres, patron du sculpteur en mm."""
import bpy as b
from math import sin, cos, pi, tau, sqrt
from mathutils import Vector

def build(scene):
    V=Vector
    X=V((1,0,0));Y=V((0,1,0));Z=V((0,0,1))
    family=b.data.collections.new('C24 • Sceptre de la marée')
    scene.collection.children.link(family)
    family.asset_mark()
    a=family.asset_data
    a.catalog_id='2937ec39-79b6-5e33-8640-5852518dc024'
    a.description='Astreline V6 • Sceptre de 1,88 m. Centre de prise à 1,04 m du sol, cristal et anneau libres.'
    for k in ('Astreline','Sceptre','Mage','C24'):a.tags.new(k)
    root=b.data.objects.new('C24 • Prise du sceptre',None); family.objects.link(root)
    root.empty_display_size=.024;root.empty_display_type='PLAIN_AXES'
    root['hauteur_de_prise']=1.04
    root['diametre_de_prise']=.028
    root['hauteur_sceptre']=1.88
    mats={}
    def mat(key,name,clr,metal=.8,rough=.30,patina=True,emission=0.):
        m=b.data.materials.new('C24 • '+name);m.use_nodes=True;m.diffuse_color=(*clr,1.)
        ns=m.node_tree.nodes;L=m.node_tree.links.new
        sh=next(n for n in ns if n.type=='BSDF_PRINCIPLED')
        sh.inputs['Base Color'].default_value=(*clr,1)
        sh.inputs['Metallic'].default_value=metal
        sh.inputs['Roughness'].default_value=rough
        if emission:
            sh.inputs['Emission Color'].default_value=(*clr,1)
            sh.inputs['Emission Strength'].default_value=emission
        if patina:
            tx=ns.new('ShaderNodeTexCoord');tx.location=(-1190,290)
            noise=ns.new('ShaderNodeTexNoise');noise.location=(-930,300)
            noise.inputs['Scale'].default_value=134. if metal>.7 else 62.
            noise.inputs['Detail'].default_value=3.7
            L(tx.outputs['Object'],noise.inputs['Vector'])
            ramp=ns.new('ShaderNodeValToRGB');ramp.location=(-585,310)
            for e,f in zip(ramp.color_ramp.elements,[.48,1.53]):e.color=(*[min(1.,v*f) for v in clr],1.)
            L(noise.outputs[0],ramp.inputs[0]);L(ramp.outputs[0],sh.inputs['Base Color'])
            grain=ns.new('ShaderNodeTexNoise');grain.location=(-890,-80)
            grain.inputs['Scale'].default_value=940.;grain.inputs['Detail'].default_value=3.
            L(tx.outputs['Object'],grain.inputs['Vector'])
            bump=ns.new('ShaderNodeBump');bump.location=(-530,-70)
            bump.inputs['Strength'].default_value=.21 if metal>.7 else .4
            bump.inputs['Distance'].default_value=.000094 if metal>.7 else .0003
            L(grain.outputs[0],bump.inputs['Height']);L(bump.outputs[0],sh.inputs['Normal'])
        mats[key]=m
        return m
    mat('G','Laiton lunaire',(.507,.242,.085),.86,.324)
    mat('B','Bronze à chaud',(.216,.084,.031),.8,.366)
    mat('H','Or avivé',(.935,.63,.327),.86,.24)
    mat('D','Gravure à l’oxyde',(.081,.036,.027),.63,.37)
    mat('K','Ébène',(.048,.019,.016),.37,.394)
    mat('L','Cuir d’aubergine',(.057,.023,.024),.08,.484)
    mat('I','Chagrin grenat',(.073,.033,.031),.09,.49)
    mat('V','Veine en chrysocolle',(.005,.45,.401),.4,.175,False,.45)
    mat('F','Éclat de l’aurore',(.145,.975,.874),.34,.138,False,1.65)
    m=mat('C','Cœur des marées',(.03,.784,.655),.34,.194,False,1.05)
    ns=m.node_tree.nodes;L=m.node_tree.links.new
    sh=next(n for n in ns if n.type=='BSDF_PRINCIPLED')
    sh.label='Intensité du cristal'; sh.name='Cœur des marées'
    geo=ns.new('ShaderNodeNewGeometry');geo.location=(-1370,160)
    dot=ns.new('ShaderNodeVectorMath');dot.operation='DOT_PRODUCT';dot.location=(-1110,220)
    dot.inputs[1].default_value=(.437,-.154,-1.035)
    L(geo.outputs['True Normal'],dot.inputs[0])
    strength=ns.new('ShaderNodeMath');strength.operation='MULTIPLY_ADD';strength.location=(-900,201)
    strength.inputs[1].default_value=.6;strength.inputs[2].default_value=.455
    L(dot.outputs['Value'],strength.inputs[0])
    ramp=ns.new('ShaderNodeValToRGB');ramp.location=(-640,201)
    cr=ramp.color_ramp
    cr.elements[0].color=(.0004,.018,.036,1)
    cr.elements[1].color=(.445,1.,.945,1)
    for t,clr in [(.29,(.001,.059,.084)),(.48,(.003,.348,.316)),(.69,(.004,.735,.653)),(.84,(.123,.999,.921))]:
        cr.elements.new(t).color=(*clr,1.)
    L(strength.outputs[0],ramp.inputs[0]);L(ramp.outputs[0],sh.inputs['Base Color']);L(ramp.outputs[0],sh.inputs['Emission Color'])
    # A thin band of caustics spans the central facets, leaving the points translucent.
    tex=ns.new('ShaderNodeTexCoord');tex.location=(-1360,-178)
    uv=ns.new('ShaderNodeSeparateXYZ');uv.location=(-1140,-208)
    L(tex.outputs['Generated'],uv.inputs[0])
    band=ns.new('ShaderNodeValToRGB');band.location=(-940,-160)
    cr=band.color_ramp
    cr.elements[0].color=(0.,.017,.026,1.);cr.elements[1].color=(0.,.014,.016,1.)
    for t,col in [(.23,(.002,.036,.055)),(.301,(.006,.156,.121)),(.379,(.03,.33,.31)),(.44,(.18,.67,.55)),(.46,(.012,.29,.232)),(.53,(.005,.074,.074)),(.636,(.003,.022,.035))]:
        cr.elements.new(t).color=(*col,1.)
    L(uv.outputs[2],band.inputs[0])
    mix=ns.new('ShaderNodeMixRGB');mix.blend_type='ADD';mix.location=(-311,29);mix.inputs[0].default_value=1.35
    L(ramp.outputs[0],mix.inputs[1]);L(band.outputs[0],mix.inputs[2]);L(mix.outputs[0],sh.inputs['Emission Color'])
    def mesh(name,vs,fs,ms,origin=(0,0,0),smooth=False):
        origin=V(origin)
        m=b.data.meshes.new('C24 • '+name)
        m.from_pydata([tuple((V(v)-origin)*.001) for v in vs],[],fs)
        slots=list(dict.fromkeys(ms))
        for key in slots:m.materials.append(mats[key])
        if len(slots)>1:m.polygons.foreach_set('material_index',[slots.index(key) for key in ms])
        if smooth:m.polygons.foreach_set('use_smooth',[True]*len(fs))
        m.update()
        ob=b.data.objects.new(m.name,m);family.objects.link(ob);ob.parent=root;ob.location=origin*.001
        return ob
    def shell(title,rings,colors,caps=True,rev=False,origin=(0,0,0),smooth=False):
        n=len(rings[0]);vs=[v for r in rings for v in r];fs=[];ms=[]
        for j in range(len(rings)-1):
            for i in range(n):
                q=n*j+i;k=n*j+(i+1)%n
                fs.append((q,k,k+n,q+n) if rev else (q,q+n,k+n,k))
                ms.append(colors(i,j) if callable(colors) else colors)
        if caps:
            bottom=tuple(range(n));top=tuple(range(len(vs)-n,len(vs)))
            fs.extend([bottom[::-1] if rev else bottom,top if rev else top[::-1]]);ms.extend([ms[0],ms[-1]])
        return mesh(title,vs,fs,ms,origin=origin,smooth=smooth)
    def radial(q):return X*sin(q)-Y*cos(q)
    def lathe(name,rows,keys,n=48,shift=None,smooth=True):
        rings=[[Z*(z+(shift(i*tau/n,j) if shift else 0))+r*radial(i*tau/n) for i in range(n)] for j,(z,r) in enumerate(rows)]
        return shell(name,rings,lambda i,j:keys[j%len(keys)],rev=True,smooth=smooth)
    def cord(name,pts,rs,key,n=8):
        pts=[V(p) for p in pts];r=[]
        u=Y
        for i,p in enumerate(pts):
            t=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized()
            if abs(u.dot(t))>.99:u=X if abs(t.x)<.8 else Z
            v=t.cross(u).normalized();u=v.cross(t).normalized()
            radius=rs[i] if isinstance(rs,list) else rs
            r.append([p+(u*cos(k*tau/n)+v*sin(k*tau/n))*radius for k in range(n)])
        return shell(name,r,key,rev=True,smooth=True)
    def spl(points,t):
        i=min(len(points)-2,int(t*(len(points)-1)))
        q=t*(len(points)-1)-i
        p0,p1,p2,p3=[points[max(0,min(i+j,len(points)-1))] for j in (-1,0,1,2)]
        return .5*(2*p1+(p2-p0)*q+(2*p0-5*p1+4*p2-p3)*q*q+(-p0+3*p1-3*p2+p3)*q*q*q)
    def stone(label,center,r,az=0,front=True):
        u=radial(az+pi/2);n=radial(az);c=V(center);rings=[]
        for width,h in [(1.26,-.45),(1.32,-.17),(1.27,.14),(1.,.28),(.9,.38),(.44,.9),(.028,1.)]:
            rings.append([c+n*(h*r*.556)+r*width*d for d in (u,Z*1.72,-u,-Z*1.72)])
        return shell(label,rings,lambda i,j:('B','G','H','D','V','V')[j],rev=True)
    # Embout ajouré, trépointe et cuir gainé de la hampe.
    lathe('Âme de la hampe',[(-918,11),(-870,11.1),(-522,11.9),(-220,12.15),(50,12.15),(258,12.07),(382,13.8),(388,14.)],'K')
    lathe('Sabot du sceptre',[(-1040,.62),(-1034,3.8),(-995,9.),(-976,13.),(-951,22.),(-943,19.),(-902,12.),(-884,13.),(-857,14.)],'HGBBGDDG',n=10,smooth=False)
    for j in range(4):
        a=j*pi/2
        stone('Serti de pied',Z*(-945)+radial(a)*21.,9.2,a)
    lathe('Feuilles du talon',[(-989,11.7),(-971,15.95),(-955,23.84),(-949,26.2),(-946,25.9),(-941,23.9),(-918,16.9),(-907,15.9)],'BGGHGBG',n=32,shift=lambda a,j:(-18,-7,4,9,10,12,16,19)[j]*cos(4*a),smooth=False)
    def ferrule(name,z,r=18,offset=0):
        lathe(name,[(z-11,r-5),(z-9,r-2),(z-7.5,r-1.6),(z-1,r+.65),(z+.75,r+.65),(z+6.6,r-1.),(z+8,r-2),(z+8.8,r-5.)],'DBBHGHB',shift=(lambda a,j:offset*cos(a*4)) if offset else None)
    for h in [-856,-788,-123,211,377]:ferrule('Virole de garde',h,20 if h>300 else 17.45)
    def wrap(name,z1,z2,pitch,r,k1,k2,step=0):
        n=max(19,int((z2-z1)/abs(pitch)*48))
        rr=[]
        for j in range(n+1):
            v=j/n;z=z1+v*(z2-z1)
            a=tau*(z-z1)/pitch
            t=radial(a)
            rr.append([Z*(z+e*abs(pitch))+t*(r+h) for e,h in [(-.492,-1.7),(-.492,-.42),(-.447,.05),(-.408,.17),(0,.31),(.414,.12),(.45,.03),(.492,-.42),(.492,-1.7)]])
        shell(name,rr,lambda i,j:k2 if i in (0,1,6,7,8) else k1,rev=pitch<0,smooth=True)
    wrap('Lanière inférieure',-840,-804,33.,12.8,'L','K')
    wrap('Gainage oblique',-776,-136,34.,13.4,'L','K')
    wrap('Poignée tressée',-111,195,-26.,13.76,'I','K')
    wrap('Poignée haute',225,365,31.,13.98,'L','K')
    for lo,hi,pp in [(-604,-564,-44.),(-406,-326,41.),(119,185,34.),(247,272,-26.)]:
        wrap('Spirale dorée',lo,hi,pp*.8,14.6,'B','H')
        for z0 in [lo,hi]:
            x=radial(tau*(z0-lo)/(pp*.8))
            cord('Rivet de spirale',[x*14.+z0*Z,x*15.3+z0*Z],1.21,'H')
    lathe('Écu sous la prise',[(-212,13.7),(-202,16.7),(-199,18.3),(-195,16.9),(-174,15.2),(-157,18.9),(-153,20.2),(-146,16.9),(-144,14.)],'GHGBBGHG',n=40,shift=lambda a,j:-12*cos(3*a))
    for j in range(3):
        q=j*tau/3;stone('Œil de la poignée',Z*(-185)+radial(q)*17.,8.17,q)

    # Sceptre gravé, lignes d’épure relevées dans la référence de trois quarts.
    def pixel(x,y,d=0):return V(((x-171-.064*(y-19))*1.3,d,840.-(y-19.)*1.3))
    def crescent(name,guide,colors='BGBGHGHGGGGHGB',wire=1.1,inlay=False):
        paths=[V([q[0],q[1],q[2],q[3]]) for q in guide]
        steps=12*(len(guide)-1)
        def sample(t):
            a=spl(paths,t)
            return pixel(a[0],a[1]),max(.24,a[2]*1.3),max(.3,a[3]*1.3)
        def coord(t):
            p,w,d=sample(t)
            diff=sample(min(1,t+.0025))[0]-sample(max(0,t-.0025))[0]
            N=diff.cross(Y).normalized()
            return p,w,d,N
        path=[coord(j/steps) for j in range(steps+1)]
        profile=[(-1.,-.53),(-.91,-.91),(-.77,-1.),(-.616,-.95),(.64,-.91),(.77,-1.),(.94,-.87),(1.,-.53),(1.,.53),(.94,.87),(.77,1.),(.64,.91),(-.616,.95),(-.77,1.),(-.91,.91),(-1.,.53)]
        rr=[[p+(w*i)*N+(d*j)*Y for i,j in profile] for p,w,d,N in path]
        shell(name,rr,lambda i,j:colors[i%len(colors)],smooth=False)
        if wire:
            for f in [-1,1]:
                for a,c,r in [(-.74,'H',1.),(.69,'H',1.),(-.066,'B',.48)]:
                    if a==-.066 and not inlay:continue
                    pts=[p+N*(w*a)+Y*(f*d*(.98 if a!=-.066 else .94)) for p,w,d,N in path]
                    widths=[max(.1,min(w*.15,wire*r)) for p,w,d,N in path]
                    cord('Filet de '+name,pts,widths,c)
        if inlay:
            for f in [-1,1]:
                def point(t,u):
                    p,w,d,N=coord(t)
                    return p+N*w*u+Y*(f*d*(.938-.029*u))
                for a,q,side in [(.157,.342,-1.),(.34,.565,1.),(.57,.804,-1.)]:
                    ps=[V(ij) for ij in [(a,.012),(a+(q-a)*.31,side*.16),(a+(q-a)*.59,side*.454),(a+(q-a)*.78,side*.486),(q,side*.32),(q-(q-a)*.26,side*.279)]]
                    pts=[point(*spl(ps,i/28)) for i in range(29)]
                    cord('Rinceau',pts,[.145+.68*sin(i*pi/28)**.5 for i in range(29)],'D')
                    pt=pts[-1];cord('Graine', [pt,pt+f*Y*1.25],[1.76,1.3],'H',10)
        return path
    crescent('Dos de la lune',[(139,249,8,7),(119,227,14,13),(103,203,16,14),(98,176,15,14),(102,144,14,13),(122,110,6,6)],'DGBDKGHBHDGBDKGB',1.45,True)
    crescent('Corne haute',[(69,186,.38,.38),(82,156,9.,8),(100,131,12,12),(118,103,14,14),(145,81,13.,14.),(175,68,12,12),(198,63,9.5,11),(219,65,6,7),(240,73,.3,.3)],'BGHGGGHBGBHGGGHB',1.38,True)
    crescent('Contrepointe',[(156.,48.,.45,.42),(165,39.,5.,4.7),(171,26.8,7.53,7.45),(181.,35.,9.,10.),(193.,55.,10.,12.8),(203.,78.,6.,8.5),(212.,104.,.49,.4)],'GBHDGHGBGBHDGHGB',.95)
    crescent('Engrenure céleste',[(145,138,.24,.43),(151,120,7.,6.),(166,103,6.,7.),(185,91,5.6,7.),(200,92,5.5,6.),(212,103,.35,.3)],'VHBGGHBGBHBGBGHG',.77)
    for k in [0,1,2]:
        crescent('Entretoise de lune',[[[142.,93.,7.,6.],[150.,104.,5.,6.],[154.,117.,4.,5.]],[[165.,79.,6.,6.],[171.,87.,5.,5.],[175.,99.,4.,5.]],[[187.,71.,6.,8.],[189.,81.,4.,5.],[190.,91.,5.,5.]]][k],'BBHDBHBG',.0)
    crescent('Arc du levant',[(196,244,1.3,1.8),(205,244,8,7),(222,241,7.2,6.4),(242,230,6.5,6.1),(254,214,5.5,5),(256,207,8.,7.),(261,191,.32,.5)],'GBHGGHGBBGHGGHGB',.72)
    crescent('Aile de l’attache',[(197,289,6.,7.),(203,270,9.,8.),(214,255,11.,9.),(203,247,6.,6.)],'BBHDBHGG',1.)
    crescent('Crosse porteuse',[(193,373,13.,13.),(191,352,12.4,11.8),(204,326,14.,13.),(204,301,15.,14.),(188,271,15.8,14.4),(155,252,16.,15.),(118,245,18.,14.),(94,235,11.6,10.6),(74,218,.26,.23)],'BGHGGGHBGGHGGGHB',1.54,True)
    crescent('Garde du châton',[(186,358,.24,.24),(176,334,8.,8.),(164,315,10.5,10.),(168,300,9.,8.),(179,285,8.5,9.),(158,287,.39,.39)],'BGHGGBHB',.91)
    for sign in [-1,1]:
        stone('Œil de la crosse',pixel(178,312,-sign*3.),12.1,0 if sign==1 else pi)
    lathe('Emmanchement',[(367,13.2),(372,18.3),(378,19.7),(386,17.1),(396,15.),(410,13.),(422,7.)],'BGHBDB')
    # Centre du diamant, anneau oblique et fer de comète.
    center=V((29.,0.,645.))
    rings=[(-80.,.72,0.),(-8,35.65,-.16),(1.,39.,.0),(14.,32.1,.15),(80.,.68,.0)]
    vs=[];fs=[];ms=[]
    n=8
    for j,(z,r,a) in enumerate(rings):
        for i in range(n):
            t=tau*i/n+a
            vs.append(center+Z*z+radial(t)*r)
            if j:
                k=n*(j-1)+i;l=n*(j-1)+(i+1)%n
                if j in [1,4]:
                    m0=(j-1)
                    e=40+i+(n if j==4 else 0)
                    fs.extend([(k,l,e),(l,l+n,e),(l+n,k+n,e),(k+n,k,e)]);ms.extend(['C']*4)
                else:
                    fs.extend([(k,l,k+n),(l,l+n,k+n)]);ms.extend(['C']*2)
    for j in [1,4]:
        z,r,a=rings[j]
        for i in range(n):
            vs.append(center+Z*((z+rings[j-1][0])*.5)+radial((i+.5)*tau/n)*((.539+.026*(i%2))*(r+rings[j-1][1])))
    fs.extend([tuple(range(n-1,-1,-1)),tuple(range(32,40))]);ms.extend(['C','C'])
    stone_main=mesh('Cristal flottant',vs,fs,ms,origin=center)
    stone_main['emission']="C24 • Cœur des marées / Cœur des marées / Emission Strength"
    # The interrupted ring hovers diagonally around the suspended stone.
    U=V((.9,0,.43589)).normalized();W=V((-.093,.977,.193)).normalized();N=U.cross(W).normalized()
    def orbit(a):
        return U*cos(a)+W*sin(a)
    # Each horn continues a free end of the oblique orbit.
    axis_pts=[]
    def tail(data):
        curve=[V(k) for k in data]
        for j in range(31):
            q=spl(curve,j/30)
            axis_pts.append((V((q.x,q.y,q.z)),q.w))
    p=center+orbit(.655)*94.5
    tail([(71,2,632,.034),(86,12,643,.51),(102,24,661,.77),(107,33,677,1.22),(101,43,687,1.22),(*p,1.)])
    for j in range(1,159):axis_pts.append((center+orbit(.655+j/159*(tau-1.159))*94.5,1.))
    p=center+orbit(-.504)*94.5
    tail([(*p,1.),(109,-38,681,1.09),(104,-28,693,1.27),(88,-19,702,1.4),(73,-13,702,1.62),(65,-10,699,1.91),(49,-8,696,.036)])
    rr=[]
    for j,(base,w) in enumerate(axis_pts):
        t=(axis_pts[min(len(axis_pts)-1,j+1)][0]-axis_pts[max(0,j-1)][0]).normalized()
        g=t.cross(N).normalized()
        e=g.cross(t).normalized()
        rr.append([base+g*w*i+e*w*l for i,l in [(-5.,-2.),(-4.,-4.),(4.,-4.),(5.,-2.),(5.,2.),(4.,4.),(-4.,4.),(-5.,2.)]])
    loop=shell('Anneau en suspension',rr,lambda i,j:'HGHBHGHB'[i],origin=center,smooth=False)
    root['centre_cristal_local_m']=tuple(stone_main.location)
    return family,root,stone_main
