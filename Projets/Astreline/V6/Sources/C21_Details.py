"""Astreline V6 C21. Finitions de coupe et de surface sur le patron C20."""
import bpy
import numpy as np
from math import pi

def _node(nt,typ,label,x,y):
    n=nt.nodes.new("ShaderNode"+typ)
    n.label=label
    n.location=(x,y)
    return n

def _wire(nt,n,values):
    for k,v in values.items():
        if isinstance(v,bpy.types.NodeSocket):nt.links.new(v,n.inputs[k])
        else:n.inputs[k].default_value=v
    return n

def _primary(nt):
    return next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')

def _textile(m,dam,depth):
    nt=m.node_tree
    p=_primary(nt)
    find=lambda label,typ:next(n for n in nt.nodes if n.label==label and n.type==typ)
    old=find('Fils satinés','MATH')
    pat=old.inputs[1].links[0].from_node
    pat.inputs[1].default_value=dam
    find('Jacquard','VECT_MATH').inputs['Scale'].default_value=1/.062
    c=find('Bain de couleur','VALTORGB').color_ramp
    for elm,v in zip(c.elements,(.77,1.035)):
        elm.color=(*[x*v for x in elm.color[:3]],1)
    # Longitudinal lustre in the raised satin fields contrasts with matte twill.
    a=find('Jacquard','TEX_IMAGE').outputs[0]
    b=find('Relief des fils','BUMP')
    b.inputs['Strength'].default_value=.445
    b.inputs['Distance'].default_value=.00037
    jac=_node(nt,'Bump','Épaisseur des motifs',20,-445)
    _wire(nt,jac,{'Height':a,'Distance':depth,'Strength':.31})
    nt.links.new(jac.outputs['Normal'],b.inputs['Normal'])
    sh=p.inputs['Sheen Weight'].default_value
    gain=_node(nt,'MapRange','Reflet des fleurs de satin',-340,-395)
    _wire(nt,gain,{0:a,3:sh*.74,4:sh+.061})
    nt.links.new(gain.outputs[0],p.inputs['Sheen Weight'])
    if m.name.endswith('ivoire'):
        p.inputs['Specular IOR Level'].default_value=.32

def _couch(m):
    # Each ribbon has a metre-based uv along its grain. A twisted gold thread is
    # laid from one edge to the other, at right angles to the length of the braid.
    nt=m.node_tree
    p=_primary(nt)
    p.location=(500,180)
    next(n for n in nt.nodes if n.type=='OUTPUT_MATERIAL').location=(812,180)
    uv=_node(nt,'TexCoord','Patron de broderie',-1540,275)
    vec=_node(nt,'VectorMath','Fil de cannetille · pas de 1,45 mm',-1310,275)
    vec.operation='DOT_PRODUCT'
    _wire(nt,vec,{0:uv.outputs['UV'],1:(667,4325,0)})
    wave=_node(nt,'Math','Spires',-1080,275)
    wave.operation='SINE'
    _wire(nt,wave,{0:vec.outputs['Value']})
    grain=_node(nt,'TexNoise','Brins de soie',-1080,-145)
    _wire(nt,grain,{0:uv.outputs['Object'],'Scale':1530,'Detail':2.})
    mix=_node(nt,'Math','Aplats satinés',-800,225);mix.operation='MULTIPLY_ADD'
    _wire(nt,mix,{0:wave.outputs[0],1:.36,2:grain.outputs[0]})
    col=_node(nt,'ValToRGB','Soie et or mat',-500,360)
    for e,c in zip(col.color_ramp.elements,[(.335,.119,.024,1.),(.961,.651,.30,1.)]):e.color=c
    col.color_ramp.elements.new(.57).color=(.785,.402,.125,1.)
    nt.links.new(mix.outputs[0],col.inputs[0])
    bump=_node(nt,'Bump','Relief du fil',140,-95)
    _wire(nt,bump,{'Height':mix.outputs[0],'Distance':.00034,'Strength':.44})
    gloss=_node(nt,'MapRange','Lustre',-340,-55)
    _wire(nt,gloss,{0:mix.outputs[0],3:.57,4:.34})
    _wire(nt,p,{'Base Color':col.outputs[0],'Roughness':gloss.outputs[0],'Normal':bump.outputs[0],
                'Metallic':.46,'Sheen Weight':.174})

def _patina(m,leather):
    nt=m.node_tree
    p=_primary(nt)
    # Small changes to the old patina. Polished ridges and exposed grain.
    old=next((n for n in nt.nodes if n.label=='Microrelief'),None)
    if old is None:return
    old.inputs['Strength'].default_value=.37 if leather else .201
    old.inputs['Distance'].default_value=.000343 if leather else .000084
    paint=next(n for n in nt.nodes if n.label=='Patine')
    pt=_node(nt,'NewGeometry','Arêtes et creux',-935,850)
    gain=_node(nt,'MapRange','Usure des reliefs',-663,850)
    _wire(nt,gain,{0:pt.outputs['Pointiness'],1:.44,2:.557,3:.0,4:.31 if leather else .222})
    shade=_node(nt,'MixRGB','Cire des arêtes' if leather else 'Polissage des arêtes',-150,729)
    shade.blend_type='MULTIPLY'
    _wire(nt,shade,{0:gain.outputs[0],1:paint.outputs[0],2:(2.08,1.75,1.48,1.) if leather else (1.36,1.45,1.68,1.)})
    nt.links.new(shade.outputs[0],p.inputs['Base Color'])
    if leather:
        p.inputs['Coat Weight'].default_value=.082
        p.inputs['Coat Roughness'].default_value=.418
        paint.color_ramp.elements[0].position=.234
        paint.color_ramp.elements[1].position=.750

def _corduv(me,coords):
    # The former narrow roll hems had no unwrap. Give them a longitudinal axis
    # without changing vertices, materials or the existing UVs on other objects.
    if len(me.uv_layers) or len(coords)%7:return
    P=coords.reshape(-1,7,3)
    if len(P)<3:return
    pos=P.mean(axis=1)
    length=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pos,axis=0),axis=-1))]
    circ=np.linalg.norm(P-pos[:,None,:],axis=-1).mean()*pi*2
    if circ>.025:return
    a=np.empty(len(me.loops),'i')
    me.loops.foreach_get('vertex_index',a)
    uv=np.column_stack(((a%7)*circ/7,length[a//7]))
    layer=me.uv_layers.new(name='C21 • Fil couché')
    layer.data.foreach_set('uv',uv.astype('f').ravel())

def _pleat(coords,mode):
    # A common displacement field for backing, gilded appliqués and outer cloth.
    a=coords.astype('float64')*1000
    x,y,z=a.T
    sin=np.sin;cos=np.cos
    def G(x,width):return np.exp(-np.square(x/width))
    def S(q):
        q=np.clip(q,0.,1.)
        return q*q*(3.-2*q)
    if mode=='robe':
        ang=np.arctan2(1.05*x,-y-10)
        h=S((897.-z)/116.)
        p=ang*17+z*.0033+sin(5*ang)*.5
        # Folds lengthen down to the hem, with small diagonal pulls at the hip.
        r=h*(2.45*sin(p)+1.4*cos(25*ang-.0043*z)+2.05*sin(6*ang+.008*z))
        q=z-735-38*cos(ang*3+.4)-19*sin(ang*5.0)
        r+=h*G(q,87)*(3.1*G(q,19)-1.9*G(q+23,12)+1.75*G(q+55,15))
        x+=r*sin(ang)
        y-=r*cos(ang)
        z+=h*(.9*sin(ang*14+z*.005)+1.9*sin(6*ang+z*.003))
    elif mode=='cape':
        ang=np.arctan2(x,-y+4)
        dr=S((1330.-z)/106.)*S((np.hypot(x,y)-85)/79.)
        r=dr*(1.9*sin(14*ang+z*.005)+1.1*cos(19*ang-.009*z))
        x+=r*sin(ang)
        y-=r*cos(ang)
        z+=dr*(1.65*sin(14*ang+z*.004))
    elif mode=='sleeve':
        a0=np.arctan2(z-1258,19-y)
        u=abs(x)
        mask=S((u-193)/43)*S((315-u)/14.)
        q=u-261-9*cos(a0*2.0)-3.6*sin(a0*5)
        r=mask*(2.92*G(q,8)-2.03*G(q+10,7)+2.5*G(q+23,8)+1.13*sin(8*a0+u*.021))
        z+=sin(a0)*r
        y-=cos(a0)*r
    return (a*.001).astype('f')

def apply(scene):
    gar=bpy.data.collections['20 • Tenue de la mage']
    if gar.get('C21 • Finitions'):return
    piping=bpy.data.materials['C19 • Galon de fil doré']
    _couch(piping)
    for name,q,d in [('Sergé de minuit',.248,.000227),('Sergé améthyste',.237,.000211),
                     ('Soie écrue',.114,.000194),('Damas ivoire',.344,.000296),
                     ('Velours encre',.13,.00013),('Satin de doublure',.136,.00016)]:
        _textile(bpy.data.materials['C19 • '+name],q,d)
    for name in ['Cuir noisette','Cuir sombre','Cuir de Cordoue','Laiton patiné','Or de lune','Or poli','Or vieilli','Acier bruni']:
        _patina(bpy.data.materials['C20 • '+name],name.startswith('Cuir'))
    for ob in gar.all_objects:
        if ob.type!='MESH':continue
        me=ob.data
        mode='robe' if ob.users_collection[0].name.startswith('01 •') else (
             'cape' if ob.users_collection[0].name.startswith('03 •') else (
             'sleeve' if 'Manche froncée' in ob.name or 'Bord roulé' in ob.name else ''))
        iscord=len(me.materials)==1 and me.materials[0]==piping and not me.uv_layers
        if not (mode or iscord):continue
        xyz=np.empty(3*len(me.vertices),'f')
        me.vertices.foreach_get('co',xyz)
        xyz=xyz.reshape(-1,3)
        if iscord:_corduv(me,xyz)
        if mode and not me.shape_keys:
            assert max(abs(c) for c in ob.location)<1e-5,ob.name
            me.vertices.foreach_set('co',_pleat(xyz,mode).ravel())
        me.update()
    gar['C21 • Finitions']='Cannetille • sergé damassé • plis de taille • arêtes cirées'
    bpy.context.view_layer.update()
