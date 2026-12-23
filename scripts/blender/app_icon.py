"""The app icon's two layers (Steve's pick, 2026-12-23): a quest scroll with the gold "!", and the blue-roofed village
behind it, built from the game's own buildings. scripts/make-icon.py puts them together with the sky.

    for f in t_home_a_blue t_home_b_blue t_windmill_blue t_church_blue t_well_blue un_oak_1 un_oak_3 un_pine_2; do
      npx @gltf-transform/cli copy public/models/props/$f.glb <props dir>/$f.glb; done
    python3.11 scripts/blender/app_icon.py -- <props dir> art [village] [scroll]

Writes art/icon-village.png and art/icon-scroll.png, 1024 px on transparent (the game's models are meshopt-compressed,
so they're unpacked for Blender first).
"""
import bpy, bmesh, math, os, random, re, sys
from mathutils import Vector
argv = sys.argv[sys.argv.index('--') + 1:]
PROPS, OUT, ONLY = argv[0], argv[1], argv[2:]
S = 1024
V = Vector
GOLD = dict(h='#ffb818', rough=.24, met=.75, scratch=.08)


def lin(h):
    h=h.lstrip('#');c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)


def start():
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; s.cycles.device='CPU'; s.cycles.samples=36; s.cycles.use_denoising=True
    s.render.resolution_x=s.render.resolution_y=S; s.render.film_transparent=True; s.view_settings.view_transform='Standard'
    s.world=bpy.data.worlds.new('W'); s.world.use_nodes=True; return s


def amb(h,k): b=bpy.context.scene.world.node_tree.nodes['Background']; b.inputs[0].default_value=(*lin(h),1); b.inputs[1].default_value=k


def load(name,clip=None,frame=0,keep=None,drop=None,sub=0):
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(PROPS,name+'.glb')); new=[o for o in bpy.data.objects if o not in before]
    ms=[]
    for o in new:
        if o.type!='MESH': continue
        if o.name.startswith('Icosphere') or (keep and not re.search(keep,o.name)) or (drop and re.search(drop,o.name)): o.hide_render=True; continue
        ms.append(o)
        if sub:
            import bmesh; bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-4); bm.to_mesh(o.data); bm.free()
            if o.data.has_custom_normals:
                bpy.context.view_layer.objects.active=o; bpy.ops.mesh.customdata_custom_splitnormals_clear()
            m=o.modifiers.new('s','SUBSURF'); m.levels=m.render_levels=sub
            for p in o.data.polygons: p.use_smooth=True
    rig=next((o for o in new if o.type=='ARMATURE'),None)
    if rig and clip:
        a=bpy.data.actions[clip]; rig.animation_data_create()
        for t in rig.animation_data.nla_tracks: t.mute=True
        rig.animation_data.action=a
        if a.slots: rig.animation_data.action_slot=a.slots[0]
        f0,f1=a.frame_range; bpy.context.scene.frame_set(int(f0+(f1-f0)*frame))
    bpy.context.view_layer.update(); return rig,ms


def cam(t,yaw,pitch,dist,lens=70,roll=0):
    s=bpy.context.scene; c=bpy.data.objects.new('C',bpy.data.cameras.new('C')); s.collection.objects.link(c); s.camera=c; c.data.lens=lens
    a,e=math.radians(yaw),math.radians(pitch); d=Vector((math.sin(a)*math.cos(e),-math.cos(a)*math.cos(e),math.sin(e)))
    c.location=t+d*dist; c.rotation_euler=((-d).to_track_quat('-Z','Y')@__import__('mathutils').Quaternion((0,0,1),math.radians(roll))).to_euler()
    bpy.context.view_layer.update(); return c


def lamp(c,t,right,up,toward,energy,col,size=1.):
    """right/up/toward are in the camera's own axes, metres from the target."""
    R=c.matrix_world.to_3x3(); l=bpy.data.lights.new('L','AREA'); l.energy=energy; l.color=lin(col); l.size=size
    o=bpy.data.objects.new('L',l); bpy.context.scene.collection.objects.link(o); o.location=t+R@Vector((right,up,toward)); o.rotation_euler=(t-o.location).to_track_quat('-Z','Y').to_euler(); return o


def metal(name,h,rough=.3,met=1.,scratch=.12):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*lin(h),1); b.inputs['Metallic'].default_value=met; b.inputs['Roughness'].default_value=rough
    n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=9; n.inputs['Detail'].default_value=8; u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=scratch; u.inputs['Distance'].default_value=.05
    nt.links.new(n.outputs[0],u.inputs['Height']); nt.links.new(u.outputs[0],b.inputs['Normal']); return m


def out(n): s=bpy.context.scene; s.render.filepath=os.path.abspath(os.path.join(OUT,f'icon-{n}.png')); bpy.ops.render.render(write_still=True)


def tube(pts,rad,mat,cyc=False,res=6,prof=None):
    cu=bpy.data.curves.new('t','CURVE'); cu.dimensions='3D'; cu.bevel_depth=1; cu.bevel_resolution=res; cu.resolution_u=10; sp=cu.splines.new('NURBS' if not cyc else 'POLY'); sp.points.add(len(pts)-1)
    for i,p in enumerate(pts): sp.points[i].co=(*p,1); sp.points[i].radius=rad[i] if isinstance(rad,(list,tuple)) else rad
    sp.use_cyclic_u=cyc
    if not cyc: sp.use_endpoint_u=True; sp.order_u=4
    o=bpy.data.objects.new('t',cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(mat); return o


def meshobj(name,vs,fs,mat):
    me=bpy.data.meshes.new(name); me.from_pydata(vs,[],fs); me.update(); o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); return o


def prism(poly,y0,y1,mat):
    n=len(poly); vs=[(x,y0,z) for x,z in poly]+[(x,y1,z) for x,z in poly]
    fs=[tuple(range(n)),tuple(range(2*n-1,n-1,-1))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)]
    o=meshobj('p',vs,fs,mat); bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm,faces=bm.faces); bm.to_mesh(o.data); bm.free(); return o


def group(fn):
    before=set(bpy.data.objects); fn(); e=bpy.data.objects.new('g',None); bpy.context.scene.collection.objects.link(e)
    for o in set(bpy.data.objects)-before-{e}:
        if o.parent is None: o.parent=e
    return e


def goldmat():
    m=metal('qg',**GOLD); b=m.node_tree.nodes['Principled BSDF']; b.inputs['Emission Color'].default_value=(*lin('#ff9a08'),1); b.inputs['Emission Strength'].default_value=.22; return m


def bang(mat=None,edge=None):
    """The quest mark: 0 at its foot, 3 tall."""
    mat=mat or goldmat(); edge=edge or metal('qe','#8a4a08',.35,.8,.1)
    def f():
        for k,(gr,y0,y1,mt) in enumerate([(.075,-.16,.24,edge),(0,-.30,.20,mat)]):
            P=[(-.47-gr,2.86),(-.30,3.0+gr),(.30,3.0+gr),(.47+gr,2.86),(.22+gr,.98-gr),(.12,.90-gr),(-.12,.90-gr),(-.22-gr,.98-gr)]
            o=prism(P,y0,y1,mt); b=o.modifiers.new('b','BEVEL'); b.width=.11 if k else .05; b.segments=5; b.limit_method='ANGLE'; b.angle_limit=.5
            for p in o.data.polygons: p.use_smooth=True
            bpy.ops.mesh.primitive_uv_sphere_add(radius=.34+gr,segments=64,ring_count=32,location=(0,.02 if k==0 else -.05,.36)); s=bpy.context.object; s.scale=(1,.62 if k==0 else .8,1); s.data.materials.append(mt); bpy.ops.object.shade_smooth()
    return group(f)


def put(e,loc=(0,0,0),rot=(0,0,0),s=1): e.location=loc; e.rotation_euler=[math.radians(a) for a in rot]; e.scale=(s,s,s); return e


def prop(n,loc,rz,s):
    before=set(bpy.data.objects); _,ms=load(n); e=bpy.data.objects.new('pr',None); bpy.context.scene.collection.objects.link(e)
    for o in set(bpy.data.objects)-before-{e}:
        if o.parent is None: o.parent=e
    for m in ms:
        b=m.modifiers.new('b','BEVEL'); b.width=.012; b.segments=2; b.limit_method='ANGLE'
    return put(e,loc,(0,0,rz),s)


def flat(n,h,r=.85): return metal(n,h,r,0,.25)


def ground(path=True):
    g=flat('grass','#5c9a30'); N=g.node_tree.nodes; L=g.node_tree.links; nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=30; ra=N.new('ShaderNodeValToRGB'); ra.color_ramp.elements[0].position=.35; ra.color_ramp.elements[1].position=.65
    ra.color_ramp.elements[0].color=(*lin('#3f7a22'),1); ra.color_ramp.elements[1].color=(*lin('#86b840'),1); L.new(nz.outputs[0],ra.inputs[0]); L.new(ra.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    bpy.ops.mesh.primitive_plane_add(size=60,location=(0,20,0)); bpy.context.object.data.materials.append(g)
    if path:
        P=[]; n=24
        for i in range(n+1): f=i/n; y=-6+f*26; x=1.0*math.sin(f*5); P.append((x,y,1.25-.5*f))
        meshobj('path',[(x+s*w,y,.012) for x,y,w in P for s in (-1,1)],[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],flat('dirt','#c79a5c'))
    return g


def sun(rot,e,col):
    l=bpy.data.lights.new('S','SUN'); l.energy=e; l.color=lin(col); l.angle=.05; o=bpy.data.objects.new('S',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=[math.radians(a) for a in rot]


def village():
    """The backdrop layer: cottages either side of a lane."""
    start(); amb('#a8c8f0',.75); ground()
    for n,x,y,rz,s in [('t_home_a_blue',-2.7,1.5,24,2.6),('t_home_b_blue',2.9,2.2,-24,2.5),('t_home_b_blue',-3.5,6.5,18,2.7),('t_home_a_blue',3.4,7.2,-15,2.7),('t_windmill_blue',.9,13,-8,3.8),('t_church_blue',-2.8,13,14,3.0),('un_oak_1',-5.4,4,0,1.3),('un_oak_1',5.6,5,90,1.4),('un_oak_3',5,11.5,0,1.2),('un_pine_2',-6,11,0,1.2),('un_pine_2',7,15,0,1.4),('un_oak_1',-7,17,0,1.6),('t_well_blue',-.95,4.6,20,1.5)]: prop(n,(x,y,0),rz,s)
    sun((52,0,-42),4.2,'#ffdca0'); t=V((0,4,1.75)); cam(t,0,7,11.5,42); out('village')


def three(c,t,k=1.):
    lamp(c,t,-3,3.2,4,560*k,'#fff2d6',2.5); lamp(c,t,3.4,1.6,-2,900*k,'#ffc468',1.6); lamp(c,t,-3.4,.6,-1.5,420*k,'#8ac0ff',1.6); lamp(c,t,1,-3,3.5,150*k,'#ffb870',2)


def sheet(W,H,curl,rag=.03,seed=2):
    """Parchment facing -Y, its corners lifting, edges a little ragged."""
    r=random.Random(seed); A=40; vs=[];fs=[]; ex=[r.uniform(-1,1)*rag for _ in range(4*A+4)]
    for i in range(A+1):
        for j in range(A+1):
            u,v=i/A*2-1,j/A*2-1; x=u*W/2+(ex[j]*u if abs(u)==1 else 0); z=v*H/2+(ex[A+1+i]*v if abs(v)==1 else 0)
            y=-curl*(max(0,abs(u*v)-.45)/.55)**1.7*(1 if v<0 else .5)-.03*math.sin(u*4+v*2); vs.append((x,y,z))
    for i in range(A):
        for j in range(A): k=i*(A+1)+j; fs.append((k,k+1,k+A+2,k+A+1))
    m=flat('parch','#f0d9a0',.75); N=m.node_tree.nodes; L=m.node_tree.links; nz=N.new('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value=3.5; nz.inputs['Detail'].default_value=9; ra=N.new('ShaderNodeValToRGB'); e=ra.color_ramp.elements
    e[0].position=.3; e[0].color=(*lin('#d0a860'),1); e[1].position=.6; e[1].color=(*lin('#f6e4b4'),1); L.new(nz.outputs[0],ra.inputs[0]); L.new(ra.outputs[0],N['Principled BSDF'].inputs['Base Color'])
    o=meshobj('sheet',vs,fs,m); o.modifiers.new('s','SOLIDIFY').thickness=.025
    for p in o.data.polygons: p.use_smooth=True
    return m


def scroll():
    start(); amb('#a0b8d8',.75)
    def f():
        m=sheet(2.3,2.7,.05,.02); 
        for z in (1.42,-1.42):
            tube([(-1.2,-.1,z),(-.4,-.1,z),(.4,-.1,z),(1.2,-.1,z)],[.23]*4,m).data.use_fill_caps=True
            for s in (-1,1):
                tube([(s*1.18,-.1,z),(s*1.3,-.1,z),(s*1.4,-.1,z),(s*1.5,-.1,z)],[.1]*4,flat('rod','#7a3a18',.5)); ball=bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(s*1.52,-.1,z)); bpy.context.object.data.materials.append(metal('kn','#e0a03a',.28,.95,.1)); bpy.ops.object.shade_smooth()
        g=bang(); g.location=(0,-.2,-1.08); g.scale=(.74,)*3
    put(group(f),(0,-.35,0),(0,6,-8),1.0)
    t=V((0,0,0)); c=cam(t,0,-1,10.2,85); three(c,t,.85); out('scroll')


for layer in ONLY or ['village', 'scroll']: globals()[layer]()
