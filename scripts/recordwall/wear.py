import numpy as np
from PIL import Image
rng=np.random.default_rng(5);n=1024;out=np.zeros((2*n,2*n,3),'uint8')
def noise(b,octs,p=.55):
    f=0;a=1;t=0
    for o in range(octs):
        z=rng.random((b*2**o+1,)*2);f=f+a*np.asarray(Image.fromarray((z*65535).astype('uint16').astype('int32'),'I').resize((n,n),Image.BICUBIC),float)/65535;t+=a;a*=p
    return f/t
ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
y,x=np.mgrid[0:n,0:n]/(n-1)
for k in range(4):
    amt=[.6,1.0,.45,.8][k];d=np.minimum.reduce([x,1-x,y,1-y]);cx=np.minimum(x,1-x);cy=np.minimum(y,1-y);c=np.hypot(cx,cy)
    nf=noise(24,5);nl=noise(4,3)
    w=(.0035+.016*np.clip(nl-.42,0,1)*2.2+.022*np.exp(-c/.03))*amt
    edge=1-ss(w*.45,w*1.25,d+(nf-.5)*.012);edge*=ss(.36,.55,nf)*.85+.15
    r=np.hypot(x-.5,y-.5);ring=(np.exp(-((r-.465)/.006)**2)+.45*np.exp(-((r-.452)/.012)**2))*ss(.47,.66,noise(10,5))*ss(.4,.6,noise(3,2))*amt
    scr=np.zeros((n,n))
    for _ in range(int(5*amt)):
        x0,y0,a=rng.random(),rng.random(),rng.normal(.4,.7);L=rng.uniform(.08,.3);u=(x-x0)*np.cos(a)+(y-y0)*np.sin(a);v=-(x-x0)*np.sin(a)+(y-y0)*np.cos(a)+.02*(u**2)/L
        scr=np.maximum(scr,np.exp(-(v/.0011)**2)*(abs(u)<L/2)*rng.uniform(.15,.4)*ss(.35,.6,nf))
    crease=np.exp(-((x-.014)/.0022)**2)*.55
    t=np.dstack([edge,np.clip(ring*.55+scr,0,1),crease*(.6+.4*nl)]);out[(k//2)*n:(k//2+1)*n,(k%2)*n:(k%2+1)*n]=(np.clip(t,0,1)*255).astype('uint8')
Image.fromarray(out).save('wear.webp',quality=88);print('ok')
