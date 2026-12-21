import bpy,numpy as np,json
from PIL import Image
def rd(f):
    i=bpy.data.images.load(f);i.colorspace_settings.name='Non-Color';w,h=i.size;return np.array(i.pixels[:],dtype=np.float32).reshape(h,w,4)[::-1,:,:3]
A=rd('A.exr');B=rd('B.exr')
for n,(x0,x1,y0,y1) in{1:(1404,1482,316,366),2:(408,498,614,668)}.items():
    A[y0:y1,x0:x1]=rd(f'A{n}.exr')[y0:y1,x0:x1];B[y0:y1,x0:x1]=rd(f'B{n}.exr')[y0:y1,x0:x1]
D=np.maximum(B-A,0)
rng=np.random.default_rng(1)
for n,x,M in(('room',A,1.5),('light',D,1.5)):
    e=np.clip(x/M,0,1)**(1/2.6)*255+rng.uniform(-.5,.5,x.shape);Image.fromarray(np.clip(np.round(e),0,255).astype('uint8')).save(f'{n}.webp',quality=93,method=6)
