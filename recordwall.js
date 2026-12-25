/* Record wall (1.67): a screensaver of a record store wall hung with Josh's own albums.
   The shop is a Blender render (scripts/recordwall) saved as light, not as a photo:
     room.webp  the shop with black sleeves (wood, wall, plastic glare)      light.webp  the light falling on the sleeves
     empty.webp the shop with empty shelves (seen where a record has been pulled)
   so a cover drawn as  room + cover × light  gets the shop's own shadows and glare. The wall is put together off screen only
   when a record changes; each frame then draws that one picture (slow drift, spotlights, film look) plus the moving record,
   which is real 3D using the render's own camera.
   GTWall.create({box, base, albums(), extra(), current(), onPull(rec, manual), onBack(), fps}) → {start, stop, tap, back, next} */
(function(){
'use strict';
const R=.315,HR=R/2,TH=.0032,WIDE=1.1,PI=Math.PI,VR=.1505;
const big=u=>String(u||'').replace(/ab67616d0000(1e02|4851)/,'ab67616d0000b273');
const key=u=>{const m=String(u||'').match(/ab67616d[0-9a-f]{8}([0-9a-f]{24})/);return m?m[1]:String(u||'')};
const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x,mix=(a,b,t)=>a+(b-a)*t,ease=t=>{t=clamp(t);return t*t*t*(t*(t*6-15)+10)},seg=(t,a,b)=>ease((t-a)/(b-a));
const shuffle=a=>{for(let i=a.length-1;i>0;i--){const k=Math.random()*(i+1)|0;[a[i],a[k]]=[a[k],a[i]]}return a};
// small vector and quaternion helpers
const V={add:(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]],mul:(a,s)=>[a[0]*s,a[1]*s,a[2]*s],lerp:(a,b,t)=>[mix(a[0],b[0],t),mix(a[1],b[1],t),mix(a[2],b[2],t)]};
const qMul=(a,b)=>[a[3]*b[0]+a[0]*b[3]+a[1]*b[2]-a[2]*b[1],a[3]*b[1]-a[0]*b[2]+a[1]*b[3]+a[2]*b[0],a[3]*b[2]+a[0]*b[1]-a[1]*b[0]+a[2]*b[3],a[3]*b[3]-a[0]*b[0]-a[1]*b[1]-a[2]*b[2]];
const qAx=(x,y,z,a)=>{const s=Math.sin(a/2);return[x*s,y*s,z*s,Math.cos(a/2)]};
const qRot=(q,v)=>{const[x,y,z,w]=q,tx=2*(y*v[2]-z*v[1]),ty=2*(z*v[0]-x*v[2]),tz=2*(x*v[1]-y*v[0]);return[v[0]+w*tx+y*tz-z*ty,v[1]+w*ty+z*tx-x*tz,v[2]+w*tz+x*ty-y*tx]};
function qSlerp(a,b,t){let d=a[0]*b[0]+a[1]*b[1]+a[2]*b[2]+a[3]*b[3];if(d<0){b=b.map(x=>-x);d=-d}let p=1-t,q=t;if(d<.9995){const o=Math.acos(d),s=Math.sin(o);p=Math.sin((1-t)*o)/s;q=Math.sin(t*o)/s}const r=a.map((x,i)=>x*p+b[i]*q),l=Math.hypot(...r);return r.map(x=>x/l)}
function qMat(m){const t=m[0][0]+m[1][1]+m[2][2];let q;
 if(t>0){const s=Math.sqrt(t+1)*2;q=[(m[2][1]-m[1][2])/s,(m[0][2]-m[2][0])/s,(m[1][0]-m[0][1])/s,s/4]}
 else if(m[0][0]>m[1][1]&&m[0][0]>m[2][2]){const s=Math.sqrt(1+m[0][0]-m[1][1]-m[2][2])*2;q=[s/4,(m[0][1]+m[1][0])/s,(m[0][2]+m[2][0])/s,(m[2][1]-m[1][2])/s]}
 else if(m[1][1]>m[2][2]){const s=Math.sqrt(1+m[1][1]-m[0][0]-m[2][2])*2;q=[(m[0][1]+m[1][0])/s,s/4,(m[1][2]+m[2][1])/s,(m[0][2]-m[2][0])/s]}
 else{const s=Math.sqrt(1+m[2][2]-m[0][0]-m[1][1])*2;q=[(m[0][2]+m[2][0])/s,(m[1][2]+m[2][1])/s,s/4,(m[1][0]-m[0][1])/s]}return q}

/* ---------- shaders ---------- */
const HEAD='#version 300 es\nprecision highp float;\n';
const LIB=`
vec3 film(vec3 c,vec2 s){                       // vignette, film curve, sRGB
 vec2 z=s-.5;c*=1.12*(1.-.42*smoothstep(.32,.80,length(z*vec2(1.,.82))));
 c=clamp((c*(2.51*c+.03))/(c*(2.43*c+.59)+.14),0.,1.);
 return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));}
float h1(vec2 p){vec3 a=fract(vec3(p.xyx)*.1031);a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float vn(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+vec2(1,1)),f.x),f.y);}
vec3 unL(vec3 c){return pow(c,vec3(2.6))*1.5;}
vec3 ink(vec3 k){k=mix(k/12.92,pow((k+.055)/1.055,vec3(2.4)),step(.04045,k));float g=dot(k,vec3(.2126,.7152,.0722));return .022+.80*mix(vec3(g),k,.93)*vec3(1.,.985,.95);}
vec3 worn(sampler2D wear,vec3 k,vec2 u,vec4 w){vec2 q=u;if(w.z>.5)q.y=1.-q.y;if(w.w>.5)q=q.yx;
 vec3 e=texture(wear,(q*.996+.002)*.5+w.xy*.5).rgb;k=mix(k,vec3(.60,.55,.46),e.r*.8);k=mix(k,k*.8+.11,e.g*.8);return k*(1.-e.b*.30);}
`;
const VS2=HEAD+'in vec2 p;out vec2 s;void main(){s=p;gl_Position=vec4(p.x*2.-1.,p.y*2.-1.,0,1);}';   // s: 0..1, bottom up
// put the wall together (linear light, stored as light^(1/2.6))
const F_BASE=HEAD+LIB+'in vec2 s;out vec4 o;uniform sampler2D room,light;void main(){vec2 u=s;vec3 c=unL(texture(room,u).rgb)+unL(texture(light,u).rgb)*.275;o=vec4(pow(c/1.5,vec3(1./2.6)),1);}';
const V_SLOT=HEAD+'in vec4 p;in vec2 t;out vec2 v;out vec2 s;void main(){v=t;s=p.xy/p.w;gl_Position=vec4((p.x*2.-p.w),(p.w-p.y*2.)*-1.,0,p.w);}';
const F_SLOT=HEAD+LIB+`in vec2 v;in vec2 s;out vec4 o;uniform sampler2D room,light,empty,cover,wear;uniform vec4 w;uniform int mode;
void main(){vec2 u=vec2(gl_FragCoord.xy)/vec2(textureSize(room,0));u.y=u.y;vec3 c;float a=1.;
 if(mode==0){vec2 q=clamp(v,0.,1.);vec3 k=worn(wear,ink(texture(cover,q,-.6).rgb),q,w);c=unL(texture(room,u).rgb)*.9+unL(texture(light,u).rgb)/.8*k;}
 else{c=unL(texture(empty,u).rgb);vec2 d=smoothstep(vec2(0),vec2(.045,.10),v)*smoothstep(vec2(0),vec2(.045,.03),1.-v);a=d.x*d.y;}
 o=vec4(pow(c/1.5,vec3(1./2.6)),a);}`;
// the flip clock (1.82): its cards, and the glow of its own lamp, kept in the wall picture's alpha (1 = lit by the shop)
const F_CARD=HEAD+LIB+`in vec2 v;in vec2 s;out vec4 o;uniform sampler2D room,light,card;uniform vec3 sh;
void main(){vec2 u=gl_FragCoord.xy/vec2(textureSize(room,0));vec3 k=texture(card,v,-.7).rgb;k=pow(k,vec3(2.2));
 float f=mix(1.,sh.y,smoothstep(.5,1.,v.y)*step(.5,v.y)*.6+.4*step(.5,v.y));
 vec3 c=(unL(texture(room,u).rgb)+unL(texture(light,u).rgb)/.8*k*1.15)*sh.x*f+sh.z*.02;o=vec4(pow(c/1.5,vec3(1./2.6)),1);}`;
const F_GLOW=HEAD+'in vec2 v;in vec2 s;out vec4 o;uniform float a;void main(){vec2 e=min(v,1.-v)/vec2(.02,.05);float k=smoothstep(0.,1.,min(e.x,e.y));o=vec4(0,0,0,1.-a*k);}';
const F_BLUR=HEAD+'in vec2 s;out vec4 o;uniform sampler2D t;uniform vec2 d;void main(){vec4 c=texture(t,s)*.1964;c+=(texture(t,s+d*1.411)+texture(t,s-d*1.411))*.2969;c+=(texture(t,s+d*3.294)+texture(t,s-d*3.294))*.0945;c+=(texture(t,s+d*5.176)+texture(t,s-d*5.176))*.0104;o=c;}';
// the screen: drift, spotlights, focus, film look and grain
const F_VIEW=HEAD+LIB+`in vec2 s;out vec4 o;uniform sampler2D wall,b1,b2;uniform vec2 off;uniform float zoom,dim,focus,seed;uniform float L[5],LX[5];uniform vec3 LC[5];uniform vec4 spot;
vec3 cub(vec2 u){vec2 S=vec2(textureSize(wall,0)),p=u*S,c=floor(p-.5)+.5,f=p-c;      // sharp at any sub-pixel position, so the drift doesn't shimmer
 vec2 w0=f*(-.5+f*(1.-.5*f)),w1=1.+f*f*(-2.5+1.5*f),w2=f*(.5+f*(2.-1.5*f)),w3=f*f*(-.5+.5*f),w=w1+w2,t0=(c-1.)/S,t3=(c+2.)/S,t=(c+w2/w)/S;
 vec3 r=texture(wall,vec2(t.x,t.y)).rgb*w.x*w.y;float k=w.x*w.y;
 r+=texture(wall,vec2(t.x,t0.y)).rgb*w.x*w0.y+texture(wall,vec2(t.x,t3.y)).rgb*w.x*w3.y+texture(wall,vec2(t0.x,t.y)).rgb*w0.x*w.y+texture(wall,vec2(t3.x,t.y)).rgb*w3.x*w.y;
 k+=w.x*(w0.y+w3.y)+w.y*(w0.x+w3.x);return max(r/k,0.);}
void main(){vec2 u=off+vec2(s.x,1.-s.y)*zoom;vec3 c=cub(vec2(u.x,u.y));
 if(focus>.003){vec3 x=texture(b1,u).rgb,y=texture(b2,u).rgb;float f=focus*2.;c=f<1.?mix(c,x,f):mix(x,y,f-1.);}
 float em=1.-mix(texture(wall,u).a,texture(b2,u).a,min(focus*1.5,1.));c=unL(c);vec3 g=vec3(0);float n=0.;for(int i=0;i<5;i++){float e=(u.x-LX[i])/.125,q=exp(-e*e);g+=q*L[i]*LC[i];n+=q;}g=.035+.965*g/max(n,1e-4);
 vec2 z=(u-spot.xy)*vec2(1.,.5625)/.095;float sp=exp(-dot(z,z));g*=mix(1.,.80+.75*sp,spot.z);g=mix(g,vec3(1.),em);
 c=film(c*g*dim,s);float r=h1(gl_FragCoord.xy+seed)+h1(gl_FragCoord.xy+seed+71.7)-1.;c+=r*(.006+.012*(1.-c.g));o=vec4(c,1);}`;
// moving things, in 3D: x,y,z are shop metres
const V_3D=HEAD+'in vec4 c;in vec3 w;in vec3 l;out vec3 W;out vec3 P;out vec2 s;void main(){W=w;P=l;gl_Position=c;s=c.xy/c.w*.5+.5;}';
const F_SHADOW=HEAD+'in vec3 W;in vec3 P;in vec2 s;out vec4 o;uniform vec3 k;uniform float a;void main(){vec2 d=abs(P.xy)-vec2(k.x-k.y);float r=length(max(d,0.))+min(max(d.x,d.y),0.)-k.y;o=vec4(0,0,0,a*(1.-smoothstep(-k.z,k.z,r)));}';
const F_REC=HEAD+LIB+`in vec3 W;in vec3 P;in vec2 s;out vec4 o;
uniform sampler2D room,light,cover,wear,label;uniform int part;uniform vec4 w;uniform vec3 N,TX,TZ,eye,key;uniform float hero,moved,gain,rot,seed,lipZ,ratio;uniform mat4 slot;uniform vec3 fillC;
float crk(vec2 u){                                           // shrink-wrap: soft waves and a few sharp creases
 vec2 q=u+.35*vec2(vn(u*1.3+3.),vn(u*1.3+9.));float a=1.-abs(2.*vn(mat2(.8,.6,-.6,.8)*q*vec2(1.1,3.4))-1.),b=1.-abs(2.*vn(mat2(.5,-.87,.87,.5)*q*vec2(1.4,5.2)+40.)-1.);
 return .30*vn(q*1.6)+.17*pow(a,5.)+.10*pow(b,6.)+.035*vn(q*9.);}
vec3 soft(vec3 r,float ro){                                   // what the plastic and the vinyl can see: a warm softbox, a cool window, bulbs
 float az=atan(r.x,-r.y),el=asin(clamp(r.z,-1.,1.));vec3 c=vec3(0);
 c+=vec3(1.,.80,.58)*1.15*smoothstep(.11+ro,.05,abs(az+.42))*smoothstep(.62+ro,.30,abs(el-.30));
 c+=vec3(.62,.78,1.)*.50*smoothstep(.20+ro,.08,abs(az-.95))*smoothstep(.60+ro,.35,abs(el-.15));
 for(int i=0;i<5;i++){vec2 b=vec2(az-(-.95+float(i)*.46),el-(.52-.04*float(i*i%3)));c+=vec3(1.,.62,.32)*2.2*exp(-dot(b,b)/(.0009+ro*ro*.5));}
 return c;}
void main(){
 if(lipZ>-9.){float t=(-.1135-eye.y)/(W.y-eye.y);float z=eye.z+(W.z-eye.z)*t;if(W.y>-.107&&z<lipZ&&z>lipZ-.06)discard;}   // behind the ledge
 vec3 v=normalize(eye-W),n=N,col;float al=1.;vec3 kl=key-W;float kd=dot(kl,kl);kl*=inversesqrt(kd);
 float key1=2.35/kd;
 if(part==0){
  vec2 u=vec2(P.x,-P.z)/${R}+.5;vec2 e=min(u,1.-u)/fwidth(u);al=clamp(min(e.x,e.y)+.5,0.,1.);
  vec3 k=worn(wear,ink(texture(cover,clamp(u,0.,1.),-.7).rgb),clamp(u,0.,1.),w);
  vec4 q=slot*vec4(P.x,P.y,max(P.z,-.127),1.);vec2 su=q.xy/q.w;vec3 A=unL(texture(room,su).rgb)*.9,D=unL(texture(light,su).rgb)/.8*ratio;
  // crinkled plastic: tilt the normal a little by a slow noise
  vec2 c=u*3.2+seed*17.;float f0=crk(c),fx=crk(c+vec2(.02,0)),fy=crk(c+vec2(0,.02));
  vec3 m=normalize(N-(TX*(fx-f0)-TZ*(fy-f0))*mix(.35,1.,hero)*(1.3+4.2*smoothstep(.30,.02,min(min(u.x,1.-u.x),min(u.y,1.-u.y))+.16*vn(c*.8))));
  float nl=max(dot(N,kl),0.);vec3 E=vec3(1.,.87,.70)*key1*nl+fillC*(.55+.45*N.z)+vec3(.05,.045,.04);
  float fr=.045+.75*pow(1.-max(dot(m,v),0.),5.);vec3 hv=normalize(kl+v);
  vec3 S=soft(reflect(-v,m),.07)*fr*mix(.22,.95,hero*hero)+vec3(1.,.85,.66)*key1*pow(max(dot(m,hv),0.),160.)*.42*mix(.15,1.,hero);
  col=mix(A,S,smoothstep(0.,.35,moved))+k*mix(D,E,hero);
 }else if(part==1){                                           // the card edges of the sleeve
  float nl=max(dot(N,kl),0.);vec4 q=slot*vec4(P.xyz*vec3(.9,1.,.0)+vec3(0,0,.05),1.);vec3 D=unL(texture(light,q.xy/q.w).rgb)/.8*ratio;
  col=vec3(.55,.51,.43)*mix(D*.7,vec3(1.,.87,.70)*key1*nl+.14,hero);
 }else{                                                       // the record: P.x,P.z on the disc, metres
  float r=length(P.xz),px=fwidth(r);al=clamp((${VR}-r)/px+.5,0.,1.)*clamp((r-.0036)/px+.5,0.,1.);
  vec3 rd=(TX*P.x+TZ*P.z)/max(r,1e-4),tg=(TZ*P.x-TX*P.z)/max(r,1e-4);
  float ang=atan(P.z,P.x)-rot;
  if(r<.0502){vec2 q=mat2(cos(rot),sin(rot),-sin(rot),cos(rot))*P.xz/.1004+.5;q.y=1.-q.y;vec3 k=texture(label,q,-.5).rgb;k=pow(k,vec3(2.2))*.85;
   col=k*(vec3(1.,.87,.70)*key1*max(dot(N,kl),0.)+.10)+soft(reflect(-v,N),.25)*.03;
   col*=.55+.45*smoothstep(0.,.0012,abs(r-.0170));col*=mix(.4,1.,smoothstep(.0036,.0052,r));}
  else{
   float x=(r-.061)/(.1462-.061),gr=step(0.,x)*step(x,1.);                // grooves, with the smooth gaps between songs
   float gap=0.;for(int i=1;i<6;i++){float c=float(i)/6.+.035*sin(float(i)*4.7+seed*9.);gap=max(gap,1.-smoothstep(.0035,.0075,abs(x-c)));}
   gr*=1.-.85*gap;float fine=.75+.5*vn(vec2(r*5200.,seed*40.))*smoothstep(.0009,.0002,px)+.45*(vn(vec2(r*620.,3.))-.5);
   col=vec3(.0055,.0056,.0062);
   vec3 li[3];li[0]=kl;li[1]=normalize(vec3(-.55,-.72,.42));li[2]=normalize(vec3(.75,-.62,.22));vec3 lc[3];lc[0]=vec3(1.,.85,.66)*key1*.30;lc[1]=vec3(1.,.80,.58)*.15;lc[2]=vec3(.60,.78,1.)*.09;
   float wob=1.+.22*(vn(vec2(ang*5.+30.,r*70.))-.5)+.10*sin(ang*2.);
   for(int i=0;i<3;i++){vec3 hv=normalize(li[i]+v);float t=dot(tg,hv);float a=pow(max(1.-t*t,0.),130.),b=pow(max(1.-t*t,0.),18.);
    col+=lc[i]*max(dot(N,li[i]),0.)*mix(pow(max(dot(N,hv),0.),160.)*1.6,(a*1.15+b*.16)*fine*wob,gr);}
   col+=soft(reflect(-v,N),.05)*(.03+.5*pow(1.-max(dot(N,v),0.),5.))*mix(1.,.30,gr);
   col*=.75+.25*smoothstep(.0015,.0030,${VR}-r)+.6*smoothstep(.0011,.0004,abs(${VR}-.0011-r));
  }
  col*=mix(.16,1.,smoothstep(-.002,.030,w.x+P.x-w.y));              // shade from the sleeve it slides out of
 }
 o=vec4(film(col*gain,s),al);}`;

function create(opt){
 const cv=document.createElement('canvas');cv.width=1920;cv.height=1080;cv.className='rwCanvas';opt.box.appendChild(cv);
 const gl=cv.getContext('webgl2',{antialias:false,alpha:false,powerPreference:'high-performance'});if(!gl)throw new Error('no WebGL 2');
 const aniso=gl.getExtension('EXT_texture_filter_anisotropic');
 function prog(vs,fs){const P=gl.createProgram();[[gl.VERTEX_SHADER,vs],[gl.FRAGMENT_SHADER,fs]].forEach(([t,s])=>{const x=gl.createShader(t);gl.shaderSource(x,s);gl.compileShader(x);if(!gl.getShaderParameter(x,gl.COMPILE_STATUS))throw new Error('shader: '+gl.getShaderInfoLog(x));gl.attachShader(P,x)});
  ['p','t','c','w','l'].forEach((n,i)=>gl.bindAttribLocation(P,i,n));gl.linkProgram(P);if(!gl.getProgramParameter(P,gl.LINK_STATUS))throw new Error('link: '+gl.getProgramInfoLog(P));const U={};return{P,u:n=>n in U?U[n]:(U[n]=gl.getUniformLocation(P,n))}}
 const G={base:prog(VS2,F_BASE),slot:prog(V_SLOT,F_SLOT),blur:prog(VS2,F_BLUR),view:prog(VS2,F_VIEW),shadow:prog(V_3D,F_SHADOW),rec:prog(V_3D,F_REC),card:prog(V_SLOT,F_CARD),glow:prog(V_SLOT,F_GLOW)};
 const buf=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,buf);
 function attrs(list,stride){for(let i=0;i<5;i++)gl.disableVertexAttribArray(i);let o=0;for(const[loc,n]of list){gl.enableVertexAttribArray(loc);gl.vertexAttribPointer(loc,n,gl.FLOAT,false,stride*4,o);o+=n*4}}
 const put=(v,n)=>{gl.bufferData(gl.ARRAY_BUFFER,new Float32Array(v),gl.STREAM_DRAW);gl.drawArrays(gl.TRIANGLES,0,v.length/n)};
 const full=()=>{attrs([[0,2]],2);put([0,0,1,0,1,1,0,0,1,1,0,1],2)};
 const bind=(g,n,i,t)=>{gl.activeTexture(gl.TEXTURE0+i);gl.bindTexture(gl.TEXTURE_2D,t);gl.uniform1i(g.u(n),i)};
 function tex(img,mip,w,h){const t=gl.createTexture();gl.activeTexture(gl.TEXTURE7);gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL,gl.NONE);
  if(img)gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,img);else gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,w,h,0,gl.RGBA,gl.UNSIGNED_BYTE,null);
  gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE);
  if(mip){gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);if(aniso)gl.texParameterf(gl.TEXTURE_2D,aniso.TEXTURE_MAX_ANISOTROPY_EXT,4)}else gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);return t}
 function target(w,h){const t=tex(null,false,w,h),f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,t,0);return{t,f,w,h}}
 const load=(u,x)=>new Promise((res,rej)=>{const i=new Image();if(x)i.crossOrigin='anonymous';i.onload=()=>res(i);i.onerror=()=>rej(new Error('no picture '+u));i.src=u});

 let Q=null,cam=null,T={},FB={},slots=[],running=false,raf=0,ready=null,pool=[],dirty=true,out=-1,job=null,wants=[],lastSong='',mine=0,spotOn=null,t0=0,phase=Math.random()*400,lights=null,nextSwap=0,nextRest=0,nextIdle=0,last=0,busyLoad=false,fp={n:0,at:0,v:0},rotV=0,slow=0,drift=[0,0],ck=null;
 // the render's camera: a shop point → its place in the wide picture (0..1, top down) times depth
 const wide=p=>{const d=[p[0]-cam.o[0],p[1]-cam.o[1],p[2]-cam.o[2]],x=d[0]*cam.x[0]+d[1]*cam.x[1]+d[2]*cam.x[2],y=d[0]*cam.y[0]+d[1]*cam.y[1]+d[2]*cam.y[2],z=-(d[0]*cam.z[0]+d[1]*cam.z[1]+d[2]*cam.z[2]);return[.5*z+x*cam.L,.5*z-y*cam.L*16/9,z]};
 // …and → the screen, given the drift
 const clip=p=>{const a=wide(p);return[((a[0]-drift[0]*a[2])*WIDE*2-a[2]),-((a[1]-drift[1]*a[2])*WIDE*2-a[2]),0,a[2]]};
 const at=(sx,sy,d)=>{const x=((drift[0]+sx/WIDE)-.5)/cam.L*d,y=(.5-(drift[1]+sy/WIDE))/(cam.L*16/9)*d;return[0,1,2].map(i=>cam.o[i]+cam.x[i]*x+cam.y[i]*y-cam.z[i]*d)};
 const place=(s,l)=>V.add(s.pos,qRot(s.q,l));

 async function init(){
  const b=opt.base||'recordwall/',[j,room,light,empty,wear]=await Promise.all([fetch(b+'wall.json?v=2').then(r=>r.json()),load(b+'room2.webp?v=2'),load(b+'light2.webp?v=2'),load(b+'empty2.webp?v=2'),load(b+'wear.webp?v=1')]);
  const m=j.cam,c=i=>[m[0][i],m[1][i],m[2][i]];cam={x:c(0),y:c(1),z:c(2),o:c(3),L:j.lens};
  T={room:tex(room),light:tex(light),empty:tex(empty),wear:tex(wear,true)};const W=room.naturalWidth,H=room.naturalHeight;
  FB={wall:target(W,H),a1:target(W>>1,H>>1),b1:target(W>>1,H>>1),a2:target(W>>2,H>>2),b2:target(W>>2,H>>2)};
  slots=j.quads.map((q,i)=>{const M=q.m,s={i,r:q.r,k:q.k,q:q.q,pos:[M[0][3],M[1][3],M[2][3]],rot:qMat(M),w:(i*7+3)%16,rec:null,tex:null};const xs=q.q.map(p=>p[0]),ys=q.q.map(p=>p[1]);s.c=[(Math.min(...xs)+Math.max(...xs))/2,(Math.min(...ys)+Math.max(...ys))/2];s.full=Math.min(...xs)>.05&&Math.max(...xs)<.95;return s});
  Q=j;
  // the flip clock's corner goes over the shop pictures; without it the wall is as it was
  try{const[k,im]=await Promise.all([fetch(b+'clock1.json?v=1').then(r=>r.json()),load(b+'clock1.webp?v=1')]),[x,y,w,h]=k.at,c=document.createElement('canvas');c.width=w;c.height=h;const X=c.getContext('2d');
   ['room','light','empty'].forEach((n,i)=>{X.drawImage(im,0,-i*h);gl.activeTexture(gl.TEXTURE7);gl.bindTexture(gl.TEXTURE_2D,T[n]);gl.texSubImage2D(gl.TEXTURE_2D,0,x,y,gl.RGBA,gl.UNSIGNED_BYTE,c)});
   ck=Object.assign(k,{now:null,tx:[],old:null,at:0})}catch(e){console.warn('[Record wall] no clock',e)}
  pool=shuffle((await opt.albums()).map(a=>Object.assign({},a,{img:big(a.img)})));
  // fill the wall; a cover that won't load is skipped
  let i=0;while(i<slots.length&&pool.length){const g=await Promise.all(pool.splice(0,slots.length-i).map(a=>load(a.img,true).then(im=>[a,im]).catch(()=>null)));for(const x of g)if(x&&i<slots.length){slots[i].rec=x[0];slots[i].tex=tex(x[1],true);i++}}
  if(i<slots.length&&!i)throw new Error('no album covers could be loaded');
  const n=i;for(;i<slots.length;i++){const im=await load(slots[i%n].rec.img,true);slots[i].rec=slots[i%n].rec;slots[i].tex=tex(im,true)}
  G.view;return true;
 }
 const vec4w=s=>[s.w&1,s.w>>1&1,s.w>>2&1,s.w>>3&1];
 function compose(){
  dirty=false;gl.disable(gl.BLEND);gl.bindFramebuffer(gl.FRAMEBUFFER,FB.wall.f);gl.viewport(0,0,FB.wall.w,FB.wall.h);
  // the wall texture is kept top-down (row 0 is the top of the shop), like the pictures it's made from
  let g=G.base;gl.useProgram(g.P);bind(g,'room',0,T.room);bind(g,'light',1,T.light);
  attrs([[0,2]],2);put([0,0,1,0,1,1,0,0,1,1,0,1],2);
  return g;
 }
 function slotQuads(){
  const g=G.slot;gl.useProgram(g.P);bind(g,'room',0,T.room);bind(g,'light',1,T.light);bind(g,'wear',2,T.wear);bind(g,'empty',4,T.empty);attrs([[0,4],[1,2]],6);
  const quad=(s,x0,x1,z0,z1,u)=>{const P=[[x0,z1,0,0],[x1,z1,1,0],[x1,z0,1,1],[x0,z0,0,1]].map(([x,z,a,b])=>{const p=wide(place({pos:s.pos,q:s.rot},[x,-TH/2,z]));return[p[0],p[1],0,p[2],a,b]});return[0,1,2,0,2,3].flatMap(i=>P[i])};
  slots.forEach(s=>{if(s.i===out||!s.tex)return;gl.uniform1i(g.u('mode'),0);gl.uniform4f(g.u('w'),...vec4w(s));bind(g,'cover',3,s.tex);const e=.0011,q=quad(s,-HR-e,HR+e,-HR-e,HR+e);
   // stretch the cover coordinates by the same sliver
   for(let i=0;i<q.length;i+=6){q[i+4]+=(q[i+4]-.5)*2*e/R;q[i+5]+=(q[i+5]-.5)*2*e/R}put(q,6)});
  if(out>=0){const s=slots[out];gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ZERO,gl.ONE);gl.uniform1i(g.u('mode'),1);put(quad(s,-HR-.030,HR+.030,-HR+.004,HR+.05),6);gl.disable(gl.BLEND)}
 }
 /* ---------- the flip clock on the crates: the real time, 12-hour with AM/PM ----------
    The case is part of the shop picture (scripts/recordwall/clock.py). The cards are drawn into the wall picture, only when the
    minute changes, so the drift, the focus and the film look treat the clock like everything else in the shop. */
 const FALL=400,LAG=[150,75,0];              // ms a card takes to fall; the ones go first, then the tens, then the hour
 const ckNow=()=>{const d=new Date(),h=d.getHours(),m=d.getMinutes();return[(h%12||12)+(h<12?'AM':'PM'),String(m/10|0),String(m%10)]};
 function ckCard(t,i){
  const w=(ck.cards[i][1]-ck.cards[i][0])/(2*ck.h),c=document.createElement('canvas');c.height=384;c.width=Math.round(384*w);const x=c.getContext('2d'),W=c.width,F='"Helvetica Neue",Helvetica,Arimo,Arial,"Liberation Sans",sans-serif';
  x.fillStyle='#000';x.fillRect(0,0,W,384);x.fillStyle='#fbf7ee';x.textBaseline='alphabetic';
  const n=t.replace(/[AP]M/,''),put=(ch,cx,wd)=>{x.save();x.font='700 100px '+F;const m=x.measureText(ch),a=m.actualBoundingBoxAscent,b=m.actualBoundingBoxDescent,k=300/(x.measureText('0').actualBoundingBoxAscent+x.measureText('0').actualBoundingBoxDescent),l=m.actualBoundingBoxLeft,r=m.actualBoundingBoxRight,kx=Math.min(k,wd/(l+r));x.translate(cx-(r-l)/2*kx,192+(a-b)/2*k);x.scale(kx,k);x.fillText(ch,0,0);x.restore()};
  if(i)put(n,W/2,W*.76);else{x.font='700 58px '+F;x.textAlign='left';x.fillText(t.slice(-2),W*.045,342);x.textAlign='start';if(n.length>1){put(n[0],W*.375,W*.30);put(n[1],W*.765,W*.37)}else put(n,W*.70,W*.44)}
  return tex(c,true)}
 function ckTick(now){                         // true while cards are falling
  if(!ck)return false;const t=ckNow(),k=t.join(':');
  if(ck.key!==k){const first=!ck.now||now-ck.seen>5000||ck.at;if(ck.old)ck.old.forEach(x=>x&&gl.deleteTexture(x));ck.old=null;
   const o=ck.tx;ck.tx=t.map((v,i)=>ck.now&&ck.now[i]===v?o[i]:ckCard(v,i));const gone=o.map((x,i)=>x!==ck.tx[i]?x:null);
   if(first){gone.forEach(x=>x&&gl.deleteTexture(x));ck.at=0}else{ck.old=gone;ck.at=now}
   ck.now=t;ck.key=k;ck.seen=now;if(first){dirty=true;return false}}
  ck.seen=now;return!!ck.at}
 const ckP=(x,y,z)=>{const m=ck.m;return wide([0,1,2].map(i=>m[i][0]*x+m[i][1]*y+m[i][2]*z+m[i][3]))};
 const ckQuad=(P)=>[0,1,2,0,2,3].flatMap(i=>{const[x,y,z,u,v]=P[i],p=ckP(x,y,z);return[p[0],p[1],0,p[2],u,v]});
 function ckDraw(now,alone){
  if(!ck||!ck.tx.length)return;const[X0,X1,Z0,Z1]=ck.win,W=FB.wall.w,H=FB.wall.h;
  gl.bindFramebuffer(gl.FRAMEBUFFER,FB.wall.f);gl.viewport(0,0,W,H);gl.disable(gl.BLEND);
  if(alone){const c=[[X0,Z0],[X1,Z0],[X0,Z1],[X1,Z1]].map(([x,z])=>{const p=ckP(x,ck.y,z);return[p[0]/p[2]*W,p[1]/p[2]*H]}),xs=c.map(p=>p[0]),ys=c.map(p=>p[1]),x=Math.floor(Math.min(...xs))-6,y=Math.floor(Math.min(...ys))-6;
   gl.enable(gl.SCISSOR_TEST);gl.scissor(x,y,Math.ceil(Math.max(...xs))+6-x,Math.ceil(Math.max(...ys))+6-y);compose()}
  let g=G.card;gl.useProgram(g.P);attrs([[0,4],[1,2]],6);bind(g,'room',0,T.room);bind(g,'light',1,T.light);bind(g,'card',2,ck.tx[0]);gl.uniform3f(g.u('sh'),1,1,0);
  if(!alone)put(ck.hull.slice(2).flatMap((p,i)=>[ck.hull[0],ck.hull[i+1],p]).flatMap(p=>[p[0],p[1],0,1,0,0]),6);   // the case stands in front of the sleeves behind it
  g=G.glow;gl.useProgram(g.P);gl.colorMask(false,false,false,true);
  [[ck.win,.92],[ck.dial,.85]].forEach(([q,a])=>{gl.uniform1f(g.u('a'),a);put(ckQuad([[q[0],ck.y,q[3],0,0],[q[1],ck.y,q[3],1,0],[q[1],ck.y,q[2],1,1],[q[0],ck.y,q[2],0,1]]),6)});
  gl.colorMask(true,true,true,false);g=G.card;gl.useProgram(g.P);bind(g,'room',0,T.room);bind(g,'light',1,T.light);
  // half a card from r0 to r1 above the axle, turned forward by a; v runs down the card
  const half=(i,t,a,low,sh)=>{const[x0,x1]=ck.cards[i],s=Math.sin(a),c=Math.cos(a),q=(x,r)=>[x,ck.y-r*s,ck.z+r*c,x===x0?0:1,.5+(low?1:-1)*r/ck.h/2];bind(g,'card',2,t);gl.uniform3f(g.u('sh'),...sh);put(ckQuad([q(x0,ck.h),q(x1,ck.h),q(x1,ck.gap),q(x0,ck.gap)]),6)};
  let busy=false;
  ck.tx.forEach((t,i)=>{const o=ck.at&&ck.old&&ck.old[i];let p=1;if(o)p=clamp((now-ck.at-LAG[i])/FALL);if(p<1)busy=true;
   if(!o||p>=1){half(i,t,0,false,[1,1,0]);half(i,t,PI,true,[1,1,0]);return}
   const a=PI*(p<.82?Math.pow(p/.82,1.9):1-.045*Math.sin((p-.82)/.18*PI)),k=.38+.62*Math.abs(Math.cos(a));   // it falls, and bounces a hair
   half(i,t,0,false,[mix(.45,1,clamp(a/1.2)),1,0]);half(i,o,PI,true,[1,1-.55*Math.sin(Math.min(a,PI/2))*clamp(a),0]);half(i,a<PI/2?o:t,a,a>=PI/2,[k,1,.25*Math.sin(a)])});
  gl.colorMask(true,true,true,true);gl.disable(gl.SCISSOR_TEST);
  if(ck.at&&!busy){ck.at=0;if(ck.old)ck.old.forEach(x=>x&&gl.deleteTexture(x));ck.old=null;if(alone)blurs()}}
 const paint=now=>{compose();slotQuads();ckDraw(now,false);blurs()};
 function blurs(){const g=G.blur;gl.useProgram(g.P);attrs([[0,2]],2);const one=(src,dst,x,y)=>{gl.bindFramebuffer(gl.FRAMEBUFFER,dst.f);gl.viewport(0,0,dst.w,dst.h);bind(g,'t',0,src.t);gl.uniform2f(g.u('d'),x/dst.w,y/dst.h);put([0,0,1,0,1,1,0,0,1,1,0,1],2)};
  one(FB.wall,FB.a1,1,0);one(FB.a1,FB.b1,0,1);one(FB.b1,FB.a1,1.6,0);one(FB.a1,FB.b1,0,1.6);one(FB.b1,FB.a2,1.2,0);one(FB.a2,FB.b2,0,1.2);one(FB.b2,FB.a2,2.2,0);one(FB.a2,FB.b2,0,2.2)}

 /* ---------- lights: five spotlights that come on one after another, and rest the screen now and then ---------- */
 const LW=[-1.62,-.81,0,.81,1.62];
 function lightsAt(now){
  const L=[1,1,1,1,1];if(!lights)return L;const t=(now-lights.at)/1000;
  if(lights.off){const o=lights.order;for(let i=0;i<5;i++)L[o[i]]=1-seg(t,i*.28,i*.28+.9);
   if(t>5){drift=[0,0];phase=Math.random()*2000;lights={at:now,order:shuffle([0,1,2,3,4])};return[0,0,0,0,0]}return L}
  lights.order.forEach((k,i)=>{const a=t-.7-i*.55;L[k]=a<0?0:a<.07?.55:a<.13?.12:clamp(.35+.65*(1-Math.exp(-(a-.13)*3.2)))});   // a click, a flicker, then warm-up
  if(t>5)lights=null;return L}

 // the album's colors on the five spotlights, like the Hue lights in the room: cols = five [r,g,b] (0–255), or null for warm white
 const LC=[0,1,2,3,4].map(()=>[1,1,1]),LT=LC.map(()=>({to:[1,1,1],wait:0}));
 function tint(cols){
  const ord=[2,1,3,0,4];
  LT.forEach((l,i)=>{const c=cols&&cols[i];l.wait=ord.indexOf(i)*.28;if(!c){l.to=[1,1,1];return}
   const v=c.map(x=>Math.pow(x/255,2.2)),m=Math.max(...v,.001),dw=[.92,1.12,1.55];       // the shop's own light is warm: take that out of the colored part
   const t=v.map((x,k)=>.30+.95*x/m*dw[k]),y=t[0]*.35+t[1]*.5+t[2]*.15,b=Math.pow(.95/y,.55);l.to=t.map(x=>x*b)})}
 function fadeTint(dt){LT.forEach((l,i)=>{if(l.wait>0){l.wait-=dt;return}const k=1-Math.exp(-dt*1.5);LC[i]=LC[i].map((x,j)=>x+(l.to[j]-x)*k)})}

 /* ---------- a record's trips ---------- */
 const free=()=>!job;
 const onWall=r=>slots.find(s=>s.rec&&(key(s.rec.img)===key(r.img)||(r.album&&s.rec.name===r.album&&String(r.artist||'').startsWith(String(s.rec.artist||'\u0000').split(',')[0]))));
 async function flip(s,rec){           // turn a sleeve around: the new album is on its back
  let im;try{im=await load(big(rec.img),true)}catch(e){return false}
  if(!running||job)return false;
  job={kind:'flip',s,rec:Object.assign({},rec,{img:big(rec.img)}),tex2:tex(im,true),at:performance.now(),dur:2100,dir:Math.random()<.5?1:-1};out=s.i;dirty=true;return true}
 function label(rec,im){
  const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');let col=[140,40,40];
  try{const k=document.createElement('canvas');k.width=k.height=12;const y=k.getContext('2d');y.drawImage(im,0,0,12,12);const d=y.getImageData(0,0,12,12).data;let b=-1;for(let i=0;i<d.length;i+=4){const mx=Math.max(d[i],d[i+1],d[i+2]),mn=Math.min(d[i],d[i+1],d[i+2]),s=(mx-mn)*(mx>50?1:.3);if(s>b){b=s;col=[d[i],d[i+1],d[i+2]]}}if(b<28)col=[176,150,96]}catch(e){}
  const m=Math.max(...col,1),f=Math.min(1,190/m);col=col.map(v=>Math.round(v*f));const lum=(col[0]*.3+col[1]*.59+col[2]*.11),fg=lum>115?'#17120e':'#f4ead6';
  x.fillStyle=`rgb(${col})`;x.fillRect(0,0,512,512);x.strokeStyle=fg;x.globalAlpha=.55;x.lineWidth=3;x.beginPath();x.arc(256,256,238,0,7);x.stroke();x.globalAlpha=1;x.fillStyle=fg;x.textAlign='center';
  const fit=(t,y,px,w,font)=>{t=String(t||'');do{x.font=`${font} ${px}px Outfit,Arial,sans-serif`;px-=2}while(px>15&&x.measureText(t).width>w);while(t.length>4&&x.measureText(t).width>w)t=t.slice(0,-2).trim()+'…';x.fillText(t,256,y)};
  fit('GriffTunes',118,54,300,'800');x.fillRect(150,136,212,3);fit('33⅓ RPM',206,20,120,'600');x.font='600 20px Outfit,Arial';x.fillText('SIDE A',118,262);x.fillText('STEREO',394,262);
  fit(rec.song||rec.name,352,34,360,'700');fit(rec.artist,392,26,320,'500');if(rec.song&&rec.name&&rec.name!==rec.song)fit(rec.name,424,20,260,'400');return tex(c,true)}
 async function pull(s,rec,manual){
  let im=null;try{im=await load(s.rec.img,true)}catch(e){}
  if(!running||job)return false;
  job={kind:'pull',s,rec:rec||s.rec,manual,label:label(rec||s.rec,im||document.createElement('canvas')),at:performance.now(),hold:manual?45000:15000,seed:Math.random(),sd:0};out=s.i;dirty=true;spotOn=null;
  if(opt.onPull)opt.onPull(job.rec,!!manual);return true}
 function back(){if(job&&job.kind==='pull'&&!job.ret){const n=performance.now();job.ret=Math.max(n,job.at+3900);if(opt.onBack)opt.onBack()}}
 function finish(){const j=job;job=null;out=-1;dirty=true;
  if(j.kind==='flip'){gl.deleteTexture(j.s.tex);j.s.tex=j.tex2;j.s.rec=j.rec;j.s.w=(j.s.w+5)%16}
  else{gl.deleteTexture(j.label);if(!j.manual)spotOn={s:j.s,at:performance.now()}}
  nextSwap=Math.max(nextSwap,performance.now()+9000)}
 // a song started: hang its album if it isn't up, then pull it
 async function song(c){
  if(busyLoad)return;busyLoad=true;
  try{const rec={img:big(c.img),name:c.album||c.name,artist:c.artist,song:c.name,track:c.id};let s=onWall({img:rec.img,album:c.album,artist:c.artist});
   if(s&&!s.full){s=null}
   if(!s){const mid=slots.filter(x=>x.full&&x.r<2);s=mid[Math.random()*mid.length|0];if(!await flip(s,rec)){wants=[];return}while(job)await new Promise(r=>setTimeout(r,120));await new Promise(r=>setTimeout(r,700))}
   await pull(s,Object.assign({},s.rec,{song:c.name,artist:c.artist,track:c.id}),false);
  }finally{busyLoad=false}}
 async function swap(){
  if(busyLoad||job)return;busyLoad=true;
  try{const up=new Set(slots.map(s=>s.rec&&key(s.rec.img)));let rec=null;
   if(Math.random()<.35)rec=shuffle(((opt.extra&&opt.extra())||[]).filter(r=>r&&r.img&&/i\.scdn\.co/.test(big(r.img))&&!up.has(key(r.img))))[0];
   if(!rec){if(!pool.length)pool=shuffle((await opt.albums()).map(a=>Object.assign({},a,{img:big(a.img)})));while(pool.length&&!rec){const x=pool.pop();if(!up.has(key(x.img)))rec=x}}
   if(!rec)return;const c=slots.filter(s=>!(spotOn&&spotOn.s===s)&&s.full);await flip(c[Math.random()*c.length|0],rec);
  }finally{busyLoad=false}}

 /* ---------- drawing the moving record ---------- */
 const FACES=[[0,[0,-1,0],[1,0,0],[0,0,1]],[0,[0,1,0],[-1,0,0],[0,0,1]],[1,[1,0,0]],[1,[-1,0,0]],[1,[0,0,1]],[1,[0,0,-1]]];
 function verts(o,pts){return pts.flatMap(l=>{const w=place(o,l);return[...clip(w),...w,...l]})}
 const tri=a=>[a[0],a[1],a[2],a[0],a[2],a[3]];
 function common(g,o){gl.uniform3fv(g.u('eye'),cam.o)}
 function drawSleeve(g,o,s,texF,texB,wF,wB,U){
  const eye=cam.o,e=.0006;
  for(const[part,n,tx]of FACES){
   const N=qRot(o.q,n),c=place(o,V.mul(n,n[1]?TH/2:HR));if((eye[0]-c[0])*N[0]+(eye[1]-c[1])*N[1]+(eye[2]-c[2])*N[2]<=0)continue;
   const h=HR+(part?0:e),y=TH/2;let p;
   if(n[1])p=[[-h,n[1]*y,h],[h,n[1]*y,h],[h,n[1]*y,-h],[-h,n[1]*y,-h]];else if(n[0])p=[[n[0]*HR,-y,HR],[n[0]*HR,y,HR],[n[0]*HR,y,-HR],[n[0]*HR,-y,-HR]];else p=[[-HR,-y,n[2]*HR],[HR,-y,n[2]*HR],[HR,y,n[2]*HR],[-HR,y,n[2]*HR]];
   const rear=n[1]===1;let v=tri(p.map(l=>{const w=place(o,l),q=rear?[-l[0],l[1],l[2]]:l;return[...clip(w),...w,...q]})).flat();
   gl.uniform1i(g.u('part'),part);gl.uniform3fv(g.u('N'),N);gl.uniform3fv(g.u('TX'),qRot(o.q,rear?[-1,0,0]:[1,0,0]));gl.uniform3fv(g.u('TZ'),qRot(o.q,[0,0,1]));
   if(!part){bind(g,'cover',3,rear?texB:texF);gl.uniform4f(g.u('w'),...(rear?wB:wF))}
   // how square to the spotlight it is now, against how it stood on the shelf
   const l=[.0,-.63,.78],a=Math.abs(N[1]*l[1]+N[2]*l[2]),n0=qRot(s.rot,[0,-1,0]),b=n0[1]*l[1]+n0[2]*l[2];gl.uniform1f(g.u('ratio'),part?1:clamp(a/b,.12,1.2));
   put(v,10);
  }
 }
 function setup(o,s,st){
  const g=G.rec;gl.useProgram(g.P);attrs([[2,4],[3,3],[4,3]],10);bind(g,'room',0,T.room);bind(g,'light',1,T.light);bind(g,'wear',2,T.wear);bind(g,'cover',3,s.tex);bind(g,'label',4,(job&&job.label)||s.tex);
  common(g,o);gl.uniform1f(g.u('hero'),st.hero);gl.uniform1f(g.u('moved'),st.moved);gl.uniform1f(g.u('gain'),st.gain);gl.uniform1f(g.u('seed'),st.seed||0);gl.uniform1f(g.u('rot'),st.rot||0);
  gl.uniform1f(g.u('lipZ'),st.lip?[1.345,.925,.505][s.r]+.0265:-99);const h=st.key;gl.uniform3fv(g.u('key'),h);{const a=[0,1,2].map(k=>(LC[0][k]+LC[2][k]+LC[4][k])/3);gl.uniform3f(g.u('fillC'),.085*mix(1,a[0],.9),.095*mix(1,a[1],.9),.115*mix(1,a[2],.9))}
  // the shelf spot of every point of the sleeve, for the light it had there (column-major)
  const A=wide(s.pos),ax=[[1,0,0],[0,1,0],[0,0,1]].map(e=>{const p=wide(V.add(s.pos,qRot(s.rot,e)));return[p[0]-A[0],p[1]-A[1],p[2]-A[2]]});
  gl.uniformMatrix4fv(g.u('slot'),false,[...ax.flatMap(a=>[a[0],a[1],0,a[2]]),A[0],A[1],0,A[2]]);return g}
 function shadow(o,d,a){          // the sleeve's shadow on the wall behind it
  if(a<.01)return;const g=G.shadow;gl.useProgram(g.P);attrs([[2,4],[3,3],[4,3]],10);const x=o.pos[0],z=o.pos[2]-d*.75,sof=.012+.16*d,h=HR+sof*1.2,y=-.030;
  gl.uniform3f(g.u('k'),HR*(1+d*.12),.01+sof*.6,sof);gl.uniform1f(g.u('a'),a);put(tri([[-h,h],[h,h],[h,-h],[-h,-h]].map(([a,b])=>{const w=[x+a,y,z+b];return[...clip(w),...w,a,b,0]})).flat(),10)}

 function frame(now){
  if(!running)return;raf=requestAnimationFrame(frame);
  // nothing but the drift going on: 30 frames a second is plenty, and leaves the Chromebox cool
  if(!job&&!lights&&!(ck&&ck.at)&&now-last<30)return;const dt=Math.min(.1,(now-last)/1000);last=now;fp.n++;if(now-fp.at>1000){fp.v=Math.round(fp.n*1000/(now-fp.at));fp.n=0;fp.at=now;
   // too slow while a record moves, two seconds running: draw a little smaller (1920 → 1600 → 1280)
   if(job&&now-job.at>1500&&fp.v<40){if(++slow>1&&cv.width>1280){cv.width-=320;cv.height=cv.width*9/16;slow=0}}else slow=0;
   if(opt.fps)opt.fps(fp.v,!!job,cv.width)}
  const t=(now-t0)/1000+phase,m=(1-1/WIDE)/2;drift=[m*(1+.86*Math.sin(t*2*PI/190)),m*(1+.86*Math.sin(t*2*PI/137+1.1))];
  tick(now);
  const flap=ckTick(now);if(dirty)paint(now);else if(flap)ckDraw(now,true);
  let focus=0,st=null,o=null;
  if(job){const T=(now-job.at)/1000,s=job.s,n0=qRot(s.rot,[0,-1,0]);
   if(job.kind==='flip'){const p=T*1000/job.dur;if(p>=1){finish();paint(now)}
    else{const up=seg(p,0,.2)*(1-seg(p,.8,1)),f=seg(p,.13,.4)*(1-seg(p,.6,.88)),r=seg(p,.2,.8);
     o={pos:V.add(s.pos,[0,-.21*f,.040*up+.012*f]),q:qMul(s.rot,qAx(0,0,1,job.dir*PI*r))};st={hero:0,moved:f*.9,gain:1,lip:true,key:[s.pos[0],-1.4,2.3],d:.03+.2*f,sh:.5*Math.min(1,up*2)}}}
   else{
    if(!job.ret&&T*1000>job.hold)back();
    let u=T;const RT=2.6;let p,vin;
    if(job.ret&&now>job.ret){const b=(now-job.ret)/1000;vin=1-seg(b,0,1.1);p=1-seg(b,.75,.75+RT);if(b>.8+RT){finish();paint(now)}}
    else{p=clamp(T/2.7);vin=seg(T,2.5,3.9)}
    if(job){
     job.sd+=((job.manual&&!job.ret?1:0)-job.sd)*(1-Math.exp(-dt*2.2));   // a tapped record moves left, to make room for its track list
     const lift=seg(p,0,.26),f=job.ret&&now>job.ret?p:seg(p,.14,1),D=.987,sway=T-2.7,hx=mix(.5,mix(.401,.272,ease(job.sd)),seg(vin,0,1));
     const tgt=at(mix(.5,hx,1),.445,D),qc=(()=>{const X=cam.x,Y=cam.z.map(v=>-v),Z=cam.y;return qMat([[X[0],Y[0],Z[0]],[X[1],Y[1],Z[1]],[X[2],Y[2],Z[2]]])})();
     const turn=-.62*Math.sin(PI*clamp(f*1.0))*(1-.2*f)+(.13*Math.sin(sway*.55)+.06)*f,tilt=.05*Math.sin(sway*.41+1)*f+.10*Math.sin(PI*f);
     const start=V.add(s.pos,[0,0,.045*lift]),arc=Math.sin(PI*f)*.05;
     o={pos:V.add(V.lerp(start,tgt,f),[0,0,arc]),q:qMul(qSlerp(s.rot,qc,f),qMul(qAx(0,0,1,turn),qAx(1,0,0,tilt)))};
     rotV=mix(rotV,vin>.6?3.49:0,1-Math.exp(-dt*1.6));job.rot=(job.rot||0)+rotV*dt;
     const dist=Math.max(0,s.pos[1]-o.pos[1]);
     st={hero:seg(f,.05,.55),moved:clamp(lift*.3+f*1.4),gain:1,lip:f<.35,key:[o.pos[0]-.42,o.pos[1]-.62,o.pos[2]+1.12],d:.02+dist,sh:.62*lift*(1-seg(dist,.25,1.1)),seed:job.seed,rot:-job.rot,vin};
     focus=seg(f,.25,1)}
   }}
  gl.bindFramebuffer(gl.FRAMEBUFFER,null);gl.viewport(0,0,cv.width,cv.height);gl.disable(gl.BLEND);
  const g=G.view;gl.useProgram(g.P);bind(g,'wall',0,FB.wall.t);bind(g,'b1',1,FB.b1.t);bind(g,'b2',2,FB.b2.t);gl.uniform2f(g.u('off'),...drift);gl.uniform1f(g.u('zoom'),1/WIDE);gl.uniform1f(g.u('focus'),focus);gl.uniform1f(g.u('dim'),1-.60*focus);gl.uniform1f(g.u('seed'),Math.random()*60);
  const L=lightsAt(now);gl.uniform1fv(g.u('L'),L);fadeTint(dt);gl.uniform3fv(g.u('LC'),LC.flat());gl.uniform1fv(g.u('LX'),LW.map(x=>{const p=wide([x,0,1.1]);return p[0]/p[2]}));
  const sa=spotOn?seg((now-spotOn.at)/1000,0,2.2):0;gl.uniform4f(g.u('spot'),spotOn?spotOn.s.c[0]:.5,spotOn?spotOn.s.c[1]:.5,sa,0);full();
  if(o&&st){gl.enable(gl.BLEND);gl.blendFunc(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA);
   const s=job.s;shadow(o,st.d,st.sh);const G3=setup(o,s,st),w=vec4w(s);
   if(st.vin>.002){const off=.202*st.vin,c={pos:place(o,[off,0,0]),q:o.q},h=VR+.001;gl.uniform1i(G3.u('part'),2);gl.uniform3fv(G3.u('N'),qRot(o.q,[0,-1,0]));gl.uniform3fv(G3.u('TX'),qRot(o.q,[1,0,0]));gl.uniform3fv(G3.u('TZ'),qRot(o.q,[0,0,1]));gl.uniform4f(G3.u('w'),off,HR,0,0);put(tri(verts4(c,h)).flat(),10)}
   if(job.kind==='flip')drawSleeve(G3,o,s,s.tex,job.tex2,w,vec4w({w:(s.w+5)%16}));else drawSleeve(G3,o,s,s.tex,s.tex,w,w);
   gl.disable(gl.BLEND)}
 }
 const verts4=(c,h)=>[[-h,0,h],[h,0,h],[h,0,-h],[-h,0,-h]].map(l=>{const w=place(c,l);return[...clip(w),...w,...l]});
 function tick(now){
  const c=opt.current&&opt.current();
  if(c&&c.id&&c.id!==lastSong&&now<mine){lastSong=c.id;mine=0;return}
  if(c&&c.id&&c.id!==lastSong){if(c.img){if(lastSong==='')wants=[c],wants.at=now+6500;else wants=[c],wants.at=now+600;lastSong=c.id;if(job&&job.kind==='pull'&&!job.manual)back()}}
  if(!c&&lastSong){lastSong='';spotOn=null}
  if(lights)return;
  if(wants.length&&now>wants.at&&free()&&!busyLoad){const w=wants[0];wants=[];song(w);return}
  if(job||busyLoad||wants.length)return;
  if(now>nextRest){lights={at:now,off:true,order:shuffle([0,1,2,3,4])};nextRest=now+15*60e3;return}
  if(!c&&now>nextIdle){nextIdle=now+75e3;const m=slots.filter(s=>s.full&&s.r<2);pull(m[Math.random()*m.length|0],null,false);return}
  if(now>nextSwap){nextSwap=now+20e3+Math.random()*10e3;swap()}
 }
 cv.addEventListener('webglcontextlost',e=>{e.preventDefault();stop();if(opt.onFail)opt.onFail(new Error('the graphics were reset'))});
 async function start(){
  if(running)return;if(!ready)ready=init().catch(e=>{ready=null;throw e});running='wait';await ready;if(running!=='wait')return;running=true;
  const n=performance.now();t0=n;last=0;fp={n:0,at:n,v:0};lights={at:n,order:[2,1,3,0,4]};nextSwap=n+26e3;nextRest=n+15*60e3;nextIdle=n+8e3;lastSong='';wants=[];job=null;out=-1;spotOn=null;dirty=true;raf=requestAnimationFrame(frame)}
 function stop(){running=false;cancelAnimationFrame(raf);if(job&&opt.onBack)opt.onBack();job=null;out=-1;dirty=true}
 // a tap at screen position (0..1): the record there comes out; true if it was used
 function tap(x,y){
  if(running!==true||lights)return false;
  if(job&&job.kind==='pull'){if(job.manual){back();return true}
   if(!job.ret&&x>.2&&x<.8&&y>.12&&y<.8){job.manual=true;job.hold=performance.now()-job.at+45000;if(opt.onPull)opt.onPull(job.rec,true);return true}return false}
  if(job||busyLoad)return true;
  const u=drift[0]+x/WIDE,v=drift[1]+y/WIDE,s=slots.find(s=>{let c=false;const q=s.q;for(let i=0,j=3;i<4;j=i++)if((q[i][1]>v)!==(q[j][1]>v)&&u<(q[j][0]-q[i][0])*(v-q[i][1])/(q[j][1]-q[i][1])+q[i][0])c=!c;return c});
  if(!s||!s.tex)return false;pull(s,null,true);return true}
 // the record that's out was just started from its Play button: keep it out as the song's own pull
 // someone is using the track list: keep the record out a while longer
const stay=()=>{if(job&&job.kind==='pull'&&job.manual&&!job.ret)job.hold=Math.max(job.hold,performance.now()-job.at+45000)};
const playing=keep=>{const n=performance.now();mine=n+(keep?30000:15000);if(!keep&&job&&job.kind==='pull'){job.manual=false;job.hold=n-job.at+15000}};
 return{start,stop,tap,back,playing,stay,tint,canvas:cv,get job(){return job&&job.kind},get slots(){return slots},rest:()=>{nextRest=0},swapNow:()=>{nextSwap=0}};
}
window.GTWall={create};
})();
