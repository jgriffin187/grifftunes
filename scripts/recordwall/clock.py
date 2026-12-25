# The 1980s flip clock on the crates (1.82). scene.py runs this just before it renders when CLOCK=1 (after all its random
# choices, so the shop stays exactly the same) and only the corner with the clock is rendered. Clock space: x right, y back, z up, metres.
import bpy,math,json,os
from mathutils import Vector,Matrix
def add(S,box,wood,simple,mat,cam):
    W,H,D=.44,.124,.088;z0=.673
    M=Matrix.Translation((.352,-1.255,z0+.004))@Matrix.Rotation(math.radians(-13),4,'Z')
    wal=wood('walnut',[(.22,(.050,.020,.008)),(.42,(.150,.062,.024)),(.58,(.245,.112,.045)),(.8,(.36,.185,.08))],rough=(.24,.40),scale=1.6,bump=.05)
    plank=wood('plank',[(.25,(.055,.028,.013)),(.5,(.15,.082,.040)),(.8,(.26,.155,.082))])
    silver=simple('silver',(.62,.61,.59),.24,Metallic=1.0);black=simple('blk',(.012,.012,.013),.38);dark=simple('dark',(.004,.004,.004),.8);rub=simple('rub',(.01,.01,.01),.8)
    flap,_,_,FB=mat('flap');FB.inputs['Roughness'].default_value=.95;FB.inputs['Specular IOR Level'].default_value=.04
    def b(c,s,m,bev=.0008):
        o=box('ck',(0,0,0),s,m,bev);o.matrix_world=M@Matrix.Translation(c);return o
    def bb(x0,x1,z0,z1,y0,y1,m,bev=.0008):return b(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),(x1-x0,y1-y0,z1-z0),m,bev)
    box('plank',(.362,-1.205,z0-.007),(.54,.25,.013),plank,.002)
    w=W/2;t=.0095
    for x in(-.17,.17):
        for y in(.018,.072):b((x,y,-.002),(.022,.022,.004),rub)
    bb(-w,w,H-t,H,0,D,wal,.0022);bb(-w,w,0,t,0,D,wal,.0022);bb(-w,-w+t,t-.001,H-t+.001,0,D,wal,.0012);bb(w-t,w,t-.001,H-t+.001,0,D,wal,.0012)
    bb(-w+t,w-t,t,H-t,.045,D-.004,dark,0)
    a,c0,c1=w-t,t,H-t;s=.0024
    for q in((-a,a,c1-s,c1),(-a,a,c0,c0+s),(-a,-a+s,c0,c1),(a-s,a,c0,c1)):bb(*q,-.0022,.012,silver,.0006)
    # black front with a window for the cards
    a-=s;c0+=s;c1-=s;X0,X1,Z0,Z1=-.201,.066,.0155,.1085
    for q in((-a,a,Z1,c1),(-a,a,c0,Z0),(-a,X0,Z0,Z1),(X1,a,Z0,Z1)):bb(*q,.003,.010,black,.0005)
    for q in((X0,X1,Z1-.0011,Z1),(X0,X1,Z0,Z0+.0011),(X0,X0+.0011,Z0,Z1),(X1-.0011,X1,Z0,Z1)):bb(*q,.0015,.010,silver,.0003)
    # cards: hour, tens, ones; two halves each, with the axle's little clips
    cy,zc,h=.021,.062,.041;cards=[(-.195,-.087),(-.074,-.0085),(-.0045,.061)];g=.0006
    for x0,x1 in cards:
        bb(x0,x1,zc+g,zc+h,cy,cy+.0012,flap,.0004);bb(x0,x1,zc-h,zc-g,cy,cy+.0012,flap,.0004)
        for k in range(1,4):bb(x0+.001,x1-.001,zc-h-.0009*k,zc-g,cy+.0022*k,cy+.0022*k+.0008,black,0)
        for x in(x0,x1):b((x,cy-.001,zc),(.0022,.004,.009),silver,.0004)
    # the little lamp inside the window
    def lamp(x,z,to,p):
        l=bpy.data.lights.new('lamp','AREA');l.shape='RECTANGLE';l.size=.25;l.size_y=.006;l.energy=p;l.color=(1,.80,.56);o=bpy.data.objects.new('lamp',l);S.collection.objects.link(o)
        d=Vector(to)-Vector((x,.0065,z));o.matrix_world=M@Matrix.Translation((x,.0065,z))@d.to_track_quat('-Z','Y').to_matrix().to_4x4();o.visible_camera=False
    P=float(os.environ.get('LAMP','.06'));cx=(X0+X1)/2;lamp(cx,Z1-.002,(cx,.024,.045),P);lamp(cx,Z0+.002,(cx,.024,.080),P*.7)
    # the radio: a lit dial, two knobs, the name
    def glow(name,col,e):
        m=simple(name,(.02,.02,.02),.5);q=m.node_tree.nodes['Principled BSDF'];q.inputs['Emission Color'].default_value=(*col,1);q.inputs['Emission Strength'].default_value=e;return m
    dx0,dx1,dz0,dz1=.079,.199,.066,.1085
    bb(dx0,dx1,dz0,dz1,.0022,.0032,glow('dial',(1,.60,.22),.42),0)
    for q in((dx0-.0014,dx1+.0014,dz1,dz1+.0014),(dx0-.0014,dx1+.0014,dz0-.0014,dz0),(dx0-.0014,dx0,dz0,dz1),(dx1,dx1+.0014,dz0,dz1)):bb(*q,.0005,.004,silver,.0003)
    ink=simple('dink',(.012,.008,.005),.7);white=glow('wh',(1,.92,.8),.07)
    def text(t,x,z,size,m,y=.0020,al='CENTER',off=0):
        cu=bpy.data.curves.new('t','FONT');cu.body=t;cu.size=size;cu.align_x=al;cu.align_y='CENTER';cu.extrude=.00004;cu.offset=off;cu.materials.append(m)
        o=bpy.data.objects.new('t',cu);S.collection.objects.link(o);o.matrix_world=M@Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(90),4,'X')
    for z,n,L in((.0995,'FM',('88','92','96','100','104','108')),(.0752,'AM',('54','60','80','100','130','160'))):
        text(n,dx0+.0085,z,.0088,ink,off=.00022)
        for i,v in enumerate(L):text(v,dx0+.026+i*.0172,z,.0080,ink,off=.00012)
    bb(dx0+.004,dx1-.004,.0872,.0878,.0018,.0023,ink,0)
    for i in range(27):bb(dx0+.0215+i*.0036,dx0+.0220+i*.0036,.0848 if i%5 else .0830,.0902 if i%5 else .0920,.0018,.0023,ink,0)
    bb(dx0+.0705,dx0+.0719,dz0+.002,dz1-.002,.0008,.0017,glow('needle',(1,.05,.02),.55),0)
    def knob(x,z,r):
        for rr,y0,y1,m in((r*1.16,.001,.003,black),(r,-.013,.003,silver),(r*.80,-.0138,-.012,black),(r*.74,-.0144,-.012,silver)):
            bpy.ops.mesh.primitive_cylinder_add(radius=rr,depth=y1-y0,vertices=64);o=bpy.context.object;o.matrix_world=M@Matrix.Translation((x,(y0+y1)/2,z))@Matrix.Rotation(math.radians(90),4,'X');o.data.materials.append(m)
            v=o.modifiers.new('b','BEVEL');v.width=.0006;v.segments=2;v.limit_method='ANGLE'
        a=math.radians(35);b2=box('ck',(0,0,0),(.0014,.0006,r*.42),black,0);b2.matrix_world=M@Matrix.Translation((x+math.sin(a)*r*.45,-.0146,z+math.cos(a)*r*.45))@Matrix.Rotation(a,4,'Y')
    knob(.0965,.040,.0145);knob(.1815,.040,.0145)
    text('GriffTunes',.139,.0455,.0122,glow('badge',(1,.86,.66),.16),.0028,off=.0002);text('AM / FM  CLOCK RADIO',.139,.0345,.0052,white,.0028)
    text('VOLUME',.0965,.0195,.0050,white,.0028);text('TUNING',.1815,.0195,.0050,white,.0028)
    bpy.context.view_layer.update()
    json.dump(dict(case=[W,H,D],m=[[round(v,6) for v in r] for r in M][:3],y=cy-.0003,z=zc,h=h,gap=g,cards=cards,win=[X0,X1,Z0,Z1],dial=[dx0,dx1,dz0,dz1]),open('/tmp/wall/clock.json','w'))
    # only the corner with the clock
    r=S.render;r.use_border=True;r.use_crop_to_border=False;r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=.60,.96,0,.32
    return FB
