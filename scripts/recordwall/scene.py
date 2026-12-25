import bpy,math,random,json,sys,os
from mathutils import Vector,Matrix
from bpy_extras.object_utils import world_to_camera_view
W=int(os.environ.get('W',960));H=W*9//16;SPP=int(os.environ.get('SPP',48));PASSES=os.environ.get('P','AB')
random.seed(7);bpy.ops.wm.read_factory_settings(use_empty=True);S=bpy.context.scene
def mat(name):
    m=bpy.data.materials.new(name);m.use_nodes=True;n=m.node_tree;return m,n.nodes,n.links,n.nodes['Principled BSDF']
def node(N,t,**k):
    x=N.new(t)
    for a,b in k.items():
        if a in x.inputs: x.inputs[a].default_value=b
        else: setattr(x,a,b)
    return x
def ramp(N,L,src,stops):
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(stops):e.new(.5)
    for q,(p,c) in zip(e,stops):q.position=p;q.color=(*c,1)
    L.new(src,r.inputs[0]);return r.outputs[0]
def wood(name,stops,axis=0,rough=(.38,.62),scale=1,bump=.12):
    m,N,L,B=mat(name);tc=N.new('ShaderNodeTexCoord');oi=N.new('ShaderNodeObjectInfo')
    mp=N.new('ShaderNodeMapping');sc=[26*scale]*3;sc[axis]=1.5*scale;mp.inputs['Scale'].default_value=sc
    ad=N.new('ShaderNodeVectorMath');ad.operation='ADD';mu=N.new('ShaderNodeVectorMath');mu.operation='SCALE';mu.inputs['Scale'].default_value=37
    cb=N.new('ShaderNodeCombineXYZ');[L.new(oi.outputs['Random'],cb.inputs[i]) for i in range(3)];L.new(cb.outputs[0],mu.inputs[0])
    L.new(tc.outputs['Object'],mp.inputs[0]);L.new(mp.outputs[0],ad.inputs[0]);L.new(mu.outputs[0],ad.inputs[1])
    n1=node(N,'ShaderNodeTexNoise',Scale=1.0,Detail=8,Roughness=.62,Distortion=1.2);L.new(ad.outputs[0],n1.inputs['Vector'])
    mp2=N.new('ShaderNodeMapping');s2=[9,9,9];s2[axis]=.35;mp2.inputs['Scale'].default_value=s2;L.new(ad.outputs[0],mp2.inputs[0])
    n2=node(N,'ShaderNodeTexNoise',Scale=1.0,Detail=5,Roughness=.7);L.new(mp2.outputs[0],n2.inputs['Vector'])
    mx=N.new('ShaderNodeMath');mx.operation='MULTIPLY_ADD';L.new(n2.outputs['Fac'],mx.inputs[0]);mx.inputs[1].default_value=.45;L.new(n1.outputs['Fac'],mx.inputs[2])
    sb=N.new('ShaderNodeMath');sb.operation='SUBTRACT';L.new(mx.outputs[0],sb.inputs[0]);sb.inputs[1].default_value=.22
    L.new(ramp(N,L,sb.outputs[0],stops),B.inputs['Base Color'])
    mr=N.new('ShaderNodeMapRange');L.new(n1.outputs['Fac'],mr.inputs[0]);mr.inputs[3].default_value=rough[1];mr.inputs[4].default_value=rough[0];L.new(mr.outputs[0],B.inputs['Roughness'])
    bp=node(N,'ShaderNodeBump',Strength=bump,Distance=.002);L.new(sb.outputs[0],bp.inputs['Height']);L.new(bp.outputs[0],B.inputs['Normal']);return m
oak=wood('oak',[(.22,(.045,.022,.010)),(.42,(.125,.066,.032)),(.58,(.205,.118,.062)),(.8,(.30,.185,.105))])
crate=wood('crate',[(.25,(.07,.032,.012)),(.5,(.19,.095,.04)),(.8,(.33,.18,.08))])
# painted boards: dark green paint, rubbed through a little, with grain showing in the bump
def paint():
    m,N,L,B=mat('paint');tc=N.new('ShaderNodeTexCoord');oi=N.new('ShaderNodeObjectInfo')
    mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(60,60,3);L.new(tc.outputs['Object'],mp.inputs[0])
    n1=node(N,'ShaderNodeTexNoise',Scale=1,Detail=7,Roughness=.65,Distortion=.6,noise_dimensions='4D');L.new(mp.outputs[0],n1.inputs['Vector'])
    ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=50;L.new(oi.outputs['Random'],ml.inputs[0]);L.new(ml.outputs[0],n1.inputs['W'])
    n2=node(N,'ShaderNodeTexNoise',Scale=4,Detail=6,Roughness=.7);L.new(tc.outputs['Object'],n2.inputs['Vector'])
    c=ramp(N,L,n2.outputs['Fac'],[(.3,(.020,.036,.033)),(.7,(.036,.058,.052))])
    worn=ramp(N,L,n1.outputs['Fac'],[(.70,(0,0,0)),(.78,(1,1,1))]);mx=N.new('ShaderNodeMix');mx.data_type='RGBA'
    L.new(worn,mx.inputs['Factor']);L.new(c,mx.inputs[6]);mx.inputs[7].default_value=(.10,.075,.05,1);L.new(mx.outputs[2],B.inputs['Base Color'])
    B.inputs['Roughness'].default_value=.48
    bp=node(N,'ShaderNodeBump',Strength=.22,Distance=.002);L.new(n1.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],B.inputs['Normal']);return m
pt=paint()
def simple(name,col,rough=.6,**k):
    m,N,L,B=mat(name);B.inputs['Base Color'].default_value=(*col,1);B.inputs['Roughness'].default_value=rough
    for a,b in k.items():B.inputs[a.replace('_',' ')].default_value=b
    return m
paper=simple('paper',(.62,.58,.50),.7);metal=simple('metal',(.03,.03,.03),.35,Metallic=.8)
front,N,L,FB=mat('front');FB.inputs['Roughness'].default_value=.42;FB.inputs['Specular IOR Level'].default_value=.35
FB.inputs['Coat Weight'].default_value=.55;FB.inputs['Coat Roughness'].default_value=.10
tc=N.new('ShaderNodeTexCoord');oi=N.new('ShaderNodeObjectInfo');nz=node(N,'ShaderNodeTexNoise',Scale=9,Detail=3,Roughness=.5,Distortion=1.5,noise_dimensions='4D')
ml=N.new('ShaderNodeMath');ml.operation='MULTIPLY';ml.inputs[1].default_value=90;L.new(oi.outputs['Random'],ml.inputs[0]);L.new(ml.outputs[0],nz.inputs['W']);L.new(tc.outputs['Object'],nz.inputs['Vector'])
bp=node(N,'ShaderNodeBump',Strength=.27,Distance=.004);L.new(nz.outputs['Fac'],bp.inputs['Height']);L.new(bp.outputs[0],FB.inputs['Coat Normal'])
def box(name,c,s,m,bev=.0015,rot=None):
    x,y,z=[a/2 for a in s];v=[(a*x,b*y,d*z) for a in(-1,1) for b in(-1,1) for d in(-1,1)]
    f=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.update();o=bpy.data.objects.new(name,me);S.collection.objects.link(o);o.location=c
    if rot:o.rotation_euler=rot
    for q in (m if isinstance(m,list) else [m]):me.materials.append(q)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=2
    return o
# wall boards
x=-2.6
while x<2.6:
    w=.118;box('board',(x+w/2,.008,1.1),(w-.0035,.016,2.6),pt,.003);x+=w
box('back',(0,.03,1.1),(5.4,.01,2.8),metal,0)
R=.315;PITCHX=.349;rows=[1.345,.925,.505];recs=[];sleeves=[]
for r,z in enumerate(rows):
    box('shelf',(0,-.052,z-.010),(5.0,.104,.020),oak,.002);box('lip',(0,-.107,z+.004),(5.0,.013,.046),oak,.0025)
    for k in range(-6,7):
        cx=k*PITCHX+random.uniform(-.006,.006)+(.012 if r==1 else 0)
        th=math.radians(9.3+random.uniform(-.7,.7));n=random.choice([1,1,2,3])
        for d in range(n-1,-1,-1):
            off=.0042*(n-1-d);jx=0 if d==0 else random.uniform(-.004,.004)
            base=Vector((cx+jx,-.090+.0043*d,z+.0005))
            o=box('sleeve',(0,0,0),(R,.0032,R),[paper,front] if d==0 else simple('s',[random.uniform(.05,.5) for _ in range(3)]),.0006)
            M=Matrix.Translation(base)@Matrix.Rotation(-th,4,'X')@Matrix.Rotation(math.radians(random.uniform(-.35,.35)),4,'Y')@Matrix.Translation((0,0,R/2));o.matrix_world=M
            if d==0:
                o.data.polygons[2 if False else 0].material_index=0
                for p in o.data.polygons:
                    p.material_index=1 if p.normal.y<-.9 else 0
                recs.append((r,k,o))
            sleeves.append(o)
# shelf-talker cards
def card(txt,x,z,w=.108,h=.062,rot=0,col=(.80,.74,.60)):
    c=box('card',(x,-.1155,z),(w,.0008,h),simple('c',col,.8),0,(math.radians(-4),math.radians(rot),0))
    for i,(t,sz) in enumerate(txt):
        cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.size=sz;cu.align_x='CENTER';cu.align_y='CENTER';cu.extrude=.00005
        o=bpy.data.objects.new('t',cu);S.collection.objects.link(o);cu.materials.append(simple('ink',(.02,.02,.05),.7))
        o.matrix_world=Matrix.Translation((x,-.1168-.0013*i,z+(.009-.022*i if len(txt)>1 else 0)))@Matrix.Rotation(math.radians(rot),4,'Y')@Matrix.Rotation(math.radians(90),4,'X')
card([('STAFF PICK',.0172),("Griff's favorite",.0125)],-.70,.925+.006,rot=1.5)
card([('NEW ARRIVALS',.0148),('this week',.0125)],.72,1.345+.006,rot=-1.2,col=(.78,.80,.72))
# bins of records in front, tops only
yb=-.95
GEN=['ROCK  A-F','COUNTRY','SOUL / R&B','HIP HOP','80s POP','YACHT ROCK','CLASSIC ROCK','NEW WAVE','SOUNDTRACKS','ROCK  G-M','BLUES','DANCE','COUNTRY  K-Z','ALTERNATIVE','JAZZ','USED','ROCK  N-Z','CHRISTMAS']*3;tabs=[]
for b in range(-4,5):
    bx=b*.36+.05
    box('div',(bx-.18,yb+.02,.40),(.014,.62,.44),crate,.002)
    y=yb-.24;nxt=y+random.uniform(.0,.12)
    while y<yb+.27:
        if len(tabs)<len(GEN) and y>nxt:
            nxt=y+random.uniform(.13,.2);g=GEN[len(tabs)%len(GEN)];tabs.append(g);col=random.choice([(.60,.56,.46),(.60,.56,.46),(.50,.46,.38),(.30,.07,.05),(.05,.12,.17)]);dark=col[0]>.4
            box('tab',(bx+random.uniform(-.004,.004),y,.50),(.318,.0015,.335),simple('tb',col,.6),.0004,(math.radians(-6),0,0))
            cu=bpy.data.curves.new('t','FONT');cu.body=g;cu.size=.022;cu.align_x='LEFT';cu.align_y='CENTER';cu.offset=.0004;cu.materials.append(simple('ink',(.02,.02,.02) if dark else (.7,.66,.56),.7))
            o=bpy.data.objects.new('t',cu);S.collection.objects.link(o);o.matrix_world=Matrix.Translation((bx,y,.50))@Matrix.Rotation(math.radians(-6),4,'X')@Matrix.Translation((-.145,-.0014,.1475))@Matrix.Rotation(math.radians(90),4,'X')
        else:
            v=random.random();g0=random.choice([.03,.08,.2,.4]);c=[max(.01,g0+random.uniform(-.06,.08)*(g0*4+.3)) for _ in range(3)] if v<.8 else [.55,.52,.45]
            box('br',(bx+random.uniform(-.006,.006),y,.468+random.uniform(-.004,.004)),(.315,.003,.315),simple('br',c,.35,Coat_Weight=.4),.0004,(math.radians(-6+random.uniform(-3,3)),0,math.radians(random.uniform(-.6,.6))))
        y+=random.uniform(.0042,.0068)
box('binfront',(0,yb-.31,.40),(4,.018,.40),crate,.003)
# lights
def spot(x,p,col=(1,.74,.48)):
    l=bpy.data.lights.new('sp','SPOT');l.energy=p;l.color=col;l.spot_size=math.radians(47);l.spot_blend=1.0;l.shadow_soft_size=.022
    o=bpy.data.objects.new('sp',l);S.collection.objects.link(o);o.location=(x,-1.05,2.42);t=Vector((x*1.02,0,1.12))-o.location;o.rotation_euler=t.to_track_quat('-Z','Y').to_euler()
for i,x in enumerate((-1.62,-.81,0,.81,1.62)):spot(x,[66,92,104,84,70][i])
def area(loc,to,sx,sy,p,col):
    l=bpy.data.lights.new('a','AREA');l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.energy=p;l.color=col;o=bpy.data.objects.new('a',l);S.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
area((-3.2,-4.2,2.2),(0,0,1),1.1,1.6,14,(.62,.76,1));area((1.5,-3.2,2.9),(0,0,.9),3,.6,17,(1,.82,.62))
for i in range(7):   # bulbs strung across the shop behind the viewer: small glints in the plastic
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.035,location=(-2.4+i*.8,-3.6,1.98-.10*math.sin(math.pi*((i%3)+.5)/3)));o=bpy.context.object;m=bpy.data.materials.new('b');m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF'];b.inputs['Emission Color'].default_value=(1,.62,.3,1);b.inputs['Emission Strength'].default_value=38;o.data.materials.append(m)
w=bpy.data.worlds.new('w');S.world=w;w.use_nodes=True;w.node_tree.nodes['Background'].inputs[0].default_value=(.012,.011,.012,1)
cd=bpy.data.cameras.new('c');cam=bpy.data.objects.new('c',cd);S.collection.objects.link(cam);S.camera=cam
cam.location=(-.46,-2.92,1.19);cam.rotation_euler=(Vector((.02,0,1.06))-cam.location).to_track_quat('-Z','Y').to_euler();cd.lens=37.6/1.1   # 10% wider than the screen, so the view can drift
cd.dof.use_dof=True;cd.dof.focus_distance=2.93;cd.dof.aperture_fstop=5.6
S.render.resolution_x=W;S.render.resolution_y=H;S.render.engine='CYCLES';C=S.cycles;C.samples=SPP;C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=6;C.sample_clamp_indirect=6;C.use_adaptive_sampling=True
S.render.image_settings.file_format='OPEN_EXR';S.render.image_settings.color_depth='16';S.render.threads_mode='AUTO'
bpy.context.view_layer.update();out=[]
for r,k,o in recs:
    q=[]
    for a,b in((-1,1),(1,1),(1,-1),(-1,-1)):
        p=world_to_camera_view(S,cam,o.matrix_world@Vector((a*R/2,-.0016,b*R/2)));q.append([round(p.x,6),round(1-p.y,6)])
    xs=[p[0] for p in q]
    if max(xs)>0 and min(xs)<1:out.append(dict(r=r,k=k,q=q,m=[[round(v,6) for v in row] for row in o.matrix_world][:3]))
json.dump(dict(cam=[[round(v,7) for v in row] for row in cam.matrix_world],lens=cd.lens/36,quads=out),open(os.environ.get('Q','quads.json'),'w'));print('quads',len(out))
CK=None
if os.environ.get('CLOCK'):
    sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)));import clock;CK=clock.add(S,box,wood,simple,mat,cam)
for p in PASSES:
    if p=='E':
        for o in sleeves:o.hide_render=True
    FB.inputs['Base Color'].default_value=(.8,.8,.8,1) if p=='B' else (0,0,0,1)
    if CK:CK.inputs['Base Color'].default_value=(.8,.8,.8,1) if p=='B' else (.012,.012,.013,1)
    S.render.filepath=f"/tmp/wall/{'c' if CK else 'w'}{p}.exr";bpy.ops.render.render(write_still=True)
