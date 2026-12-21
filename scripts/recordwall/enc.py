import bpy,numpy as np,json,sys
from PIL import Image
pre=sys.argv[1];out='/home/claude/grifftunes/recordwall/'
def rd(f):
    i=bpy.data.images.load(f'/tmp/wall/{pre}{f}.exr');i.colorspace_settings.name='Non-Color';w,h=i.size;return np.array(i.pixels[:],dtype=np.float32).reshape(h,w,4)[::-1,:,:3]
A,B,E=rd('A'),rd('B'),rd('E');rng=np.random.default_rng(1)
for n,x in(('room2',A),('light2',np.maximum(B-A,0)),('empty2',E)):
    e=np.clip(x/1.5,0,1)**(1/2.6)*255+rng.uniform(-.5,.5,x.shape);Image.fromarray(np.clip(np.round(e),0,255).astype('uint8')).save(f'{out}{n}.webp',quality=93,method=6)
j=json.load(open('/tmp/wall/quads2.json'));json.dump(j,open(out+'wall.json','w'),separators=(',',':'));print(A.shape)
