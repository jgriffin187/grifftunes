# The clock's corner of the three pictures, stacked in one file (room, light, empty), feathered into the shop's own pictures.
import bpy,numpy as np,json
from PIL import Image,ImageDraw
out='/home/claude/grifftunes/recordwall/'
def rd(f):
    i=bpy.data.images.load(f'/tmp/wall/c{f}.exr');i.colorspace_settings.name='Non-Color';w,h=i.size;return np.array(i.pixels[:],dtype=np.float32).reshape(h,w,4)[::-1,:,:3]
A,B,E=rd('A'),rd('B'),rd('E');H,W=A.shape[:2];x0,x1,y0,y1=1272,2020,816,1188;rng=np.random.default_rng(1);T=[]
j=json.load(open('/tmp/wall/clock.json'));wj=json.load(open(out+'wall.json'));cam=np.array(wj['cam']);M=np.array(j['m'])
def pr(x,y,z):
    d=M@np.array([x,y,z,1])-cam[:3,3];q=d@cam[:3,:3];return(.5-q[0]*wj['lens']/q[2])*W,(.5+q[1]*wj['lens']*16/9/q[2])*H
# the case's outline: no sleeve light on it (its cards excepted), so the covers behind it can't show through
w,h,d=j['case'];P=sorted({pr(a*w/2,b,c) for a in(-1,1) for b in(0,d) for c in(0,h)})
def half(P):
    r=[]
    for p in P:
        while len(r)>1 and (r[-1][0]-r[-2][0])*(p[1]-r[-2][1])-(r[-1][1]-r[-2][1])*(p[0]-r[-2][0])<=0:r.pop()
        r.append(p)
    return r[:-1]
hull=half(P)+half(P[::-1]);X0,X1,Z0,Z1=j['win']
m=Image.new('L',(W,H),255);dr=ImageDraw.Draw(m);dr.polygon(hull,fill=0);dr.polygon([pr(*q) for q in((X0,j['y'],Z0),(X1,j['y'],Z0),(X1,j['y'],Z1),(X0,j['y'],Z1))],fill=255);m=np.asarray(m,np.float32)[y0:y1,x0:x1]/255
f=np.ones((y1-y0,x1-x0),np.float32);X=np.arange(x1-x0);Y=np.arange(y1-y0)
f*=np.clip(np.minimum(X,X[::-1])/20,0,1)[None]*np.clip(Y/20,0,1)[:,None]
for n,x in(('room2',A),('light2',np.maximum(B-A,0)),('empty2',E)):
    e=np.clip(x/1.5,0,1)**(1/2.6)*255;o=np.asarray(Image.open(f'{out}{n}.webp').convert('RGB'),np.float32);e,o=[q[y0:y1,x0:x1] for q in(e,o)]
    print(n,'difference at the edge',np.abs(e-o)[:20].mean(),np.abs(e-o)[:,:20].mean(),np.abs(e-o)[:,-20:].mean())
    if n=='light2':e=e*m[...,None]
    T.append(o+(e-o)*f[...,None]+rng.uniform(-.5,.5,e.shape)*f[...,None]*(e>0))
Image.fromarray(np.clip(np.round(np.concatenate(T)),0,255).astype('uint8')).save(out+'clock1.webp',quality=94,method=6)
j['hull']=[[round(x/W,5),round(y/H,5)] for x,y in hull];j['at']=[x0,y0,x1-x0,y1-y0];json.dump(j,open(out+'clock1.json','w'),separators=(',',':'))
