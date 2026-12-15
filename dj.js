/* GriffTunes DJ (1.51): plans the "Josh DJ" in sets, like Spotify's DJ. Shared by the jukebox (index.html) and
   GriffTunes Car (car.html), so both pick the same way.
   It never talks to Spotify. It works from a profile the jukebox builds (Josh's own songs, each with a score from his
   Liked Songs, saved albums, playlists, top tracks and what he plays) and a list of "new to you" songs: chart hits from
   the song library by artists and styles he likes that aren't in his library yet.

   GTDJ.prep(profile, history) → X (ready to plan from)
   GTDJ.plan(X, state, {ratio, size, now}) → {n, name, kind, key, desc, tracks:[…], fresh} or null
     state is the caller's to keep (sets played, ids already planned, the new-music carry-over, a steer); plan updates it.
   GTDJ.newState() → a fresh state
   GTDJ.stats(X) → counts for Settings

   Profile rows (kept short, because the jukebox sends the whole profile to the car):
     t: [id, name, artist, album, img, durationMs, year, genre, score, flags, lastSeenOnSpotifyMs, peakListeningYear]
        (peakListeningYear, 1.56: the year Josh played the song most, from his Spotify lifetime history; 0 if unknown)
     d: [id, name, artist, album, img, durationMs, year, genre, score]
     a: {artistKey: [name, weight 0–1, genre]}
     hot: {artistKey: {name, n: plays in the last 7 days, isNew}} artists Josh is hooked on right now (1.52)
   History: {trackId: [plays, skips, lastPlayedMs]}
*/
(function(){
'use strict';
const F={liked:1,album:2,pl:4,topS:8,topM:16,topL:32,recent:64,old:256,hit:512,more:1024,life:2048};
const GN={pop:'Pop',country:'Country',hiphop:'Hip-Hop',rock:'Rock'};
const DAY=864e5;
const fold=s=>String(s||'').normalize('NFD').replace(/[̀-ͯ]/g,'').toLowerCase();
const lead=a=>String(a||'').split(/\s*,\s*|\s+(?:feat\.?|ft\.?|featuring)\s+/i)[0].trim();
const artKey=a=>fold(lead(a)).replace(/^the\s+/,'').replace(/&/g,'and').replace(/[^a-z0-9$]/g,'');
const songKey=n=>fold(n).replace(/\s*[\(\[][^)\]]*[\)\]]/g,'').replace(/\s+-\s+.*$/,'').replace(/[^a-z0-9]/g,'');
const decOf=y=>y?Math.floor(y/10)*10:0;
const decName=d=>d>=2000?d+'s':String(d).slice(2)+'s';
const yrName=y=>"'"+String(y).slice(2);

function prep(p,hist){
 p=p||{};
 const mk=(r,disc)=>({id:r[0],uri:'spotify:track:'+r[0],name:r[1]||'',artist:r[2]||'',album:r[3]||'',img:r[4]||'',duration:r[5]||0,
  y:+r[6]||0,g:r[7]||'other',s:+r[8]||0,f:disc?0:(+r[9]||0),sp:disc?0:(+r[10]||0),ly:disc?0:(+r[11]||0),ak:artKey(r[2]),k:songKey(r[1])+'|'+artKey(r[2]),disc});
 const T=(p.t||[]).filter(r=>r&&r[0]).map(r=>mk(r,false)),known=new Set(T.map(t=>t.k)),ids=new Set(T.map(t=>t.id));
 const D=(p.d||[]).filter(r=>r&&r[0]).map(r=>mk(r,true)).filter(d=>!known.has(d.k)&&!ids.has(d.id));
 // an artist he's hooked on: their songs come back sooner and score higher
 const hot=p.hot||{};T.forEach(t=>{t.hot=hot[t.ak]||null});D.forEach(d=>{d.hot=hot[d.ak]||null});
 return{T,D,A:p.a||{},H:hist||{},hot,at:p.at||0};
}
const newState=()=>({n:0,sets:[],ids:[],acc:0,steer:null});
function stats(X){return{songs:X?X.T.length:0,fresh:X?X.D.length:0,artists:X?Object.keys(X.A).length:0,at:X?X.at:0}}

// How much a song fits right now: its score, nudged by what the jukebox has seen (plays up, skips down). -1: not now.
function live(t,X,ctx){
 if(ctx.used.has(t.id)||ctx.usedK.has(t.k))return-1;
 const h=X.H[t.id];
 const last=Math.max(h?+h[2]||0:0,t.sp||0),ago=last?(ctx.now-last)/DAY:1e9;
 let s=t.s;
 if(t.disc){if(h&&h[1]>0)return-1;if(ago<45)return-1}
 else if(t.hot){if(ago<.25)return-1;s+=.8*Math.min(1,(t.hot.n||0)/8)}   // hooked: back after 6 hours, not 2 days
 else{if(ago<2)return-1;if(ago<7)s*=.55}
 if(h){const p=+h[0]||0,k=+h[1]||0;if(k>=2&&k>=p*.5)return-1;s+=Math.min(1,.12*p)-.9*k}
 return Math.max(.01,s);
}
const sumTop=(L,n)=>L.map(x=>x[1]).sort((a,b)=>b-a).slice(0,n).reduce((a,b)=>a+b,0);
const nArt=L=>new Set(L.map(x=>x[0].ak)).size;
const median=a=>{const b=a.filter(Boolean).sort((x,y)=>x-y);return b.length?b[Math.floor(b.length/2)]:0};
function topGenre(L){const c={};L.forEach(([t])=>{c[t.g]=(c[t.g]||0)+1});const k=Object.keys(c).sort((a,b)=>c[b]-c[a])[0]||'other';return{g:k,share:L.length?c[k]/L.length:0}}

// Every set the DJ could play next, with a weight for how well it fits Josh
function themes(X,ctx){
 const elig=[];for(const t of X.T){const s=live(t,X,ctx);if(s>0)elig.push([t,s])}
 const out=[];
 const group=fn=>{const m=new Map();for(const x of elig){const k=fn(x[0]);if(k==null)continue;if(!m.has(k))m.set(k,[]);m.get(k).push(x)}return m};
 // a decade and a genre: "90s Country"
 for(const[k,L]of group(t=>t.y?decOf(t.y)+'|'+t.g:null)){
  if(L.length<6||nArt(L)<3)continue;const[d,g]=k.split('|');
  out.push({kind:'era',key:'era:'+k,dec:+d,g,name:GN[g]?`${decName(+d)} ${GN[g]}`:`${decName(+d)} Favorites`,
   desc:`${decName(+d)} ${GN[g]?GN[g].toLowerCase()+' ':''}songs from Josh's own library`,pool:L,w:sumTop(L,8)});
 }
 // one year (give or take a year): "Back to '94"
 const byY=group(t=>t.y||null);
 for(const[y,L0]of byY){
  if(L0.length<3)continue;const L=elig.filter(([t])=>t.y&&Math.abs(t.y-y)<=1);
  if(L.length<6||nArt(L)<4)continue;
  out.push({kind:'year',key:'year:'+y,y:+y,g:topGenre(L).g,name:`Back to ${yrName(y)}`,desc:`songs from around ${y} that Josh loves`,pool:L,w:sumTop(L,7)*.6});
 }
 // what he was playing in one year of his life (his Spotify history): "Flashback: 2015"
 const thisY=new Date(ctx.now).getFullYear();
 for(const[y,L]of group(t=>t.ly&&t.ly<=thisY-2?t.ly:null)){
  if(L.length<6||nArt(L)<4)continue;
  out.push({kind:'then',key:'then:'+y,ly:+y,g:topGenre(L).g,name:`Flashback: ${y}`,desc:`the songs Josh played most back in ${y} (from his Spotify listening history)`,pool:L,w:sumTop(L,7)*.55});
 }
 // one artist plus company: "Spotlight: Snoop Dogg"
 for(const[ak,L]of group(t=>t.ak)){
  if(L.length<3)continue;const a=X.A[ak],aw=a?+a[1]||0:.15,{g}=topGenre(L),my=median(L.map(x=>x[0].y));
  const comp=elig.filter(([t])=>t.ak!==ak&&t.g===g&&(!my||!t.y||Math.abs(t.y-my)<=7));
  if(comp.length<3)continue;
  out.push({kind:'spot',key:'spot:'+ak,ak,g,y:my,name:`Spotlight: ${a?a[0]:lead(L[0][0].artist)}`,
   desc:`a spotlight on ${a?a[0]:lead(L[0][0].artist)}, one of Josh's favorite artists, plus a few songs that go with them`,pool:L,comp,w:sumTop(L,4)*.55+aw*3+(X.hot&&X.hot[ak]?2.5:0)});
 }
 // an artist he's suddenly hooked on (new to him): "New Obsession: Zach Bryan"
 for(const[ak,h]of Object.entries(X.hot||{})){
  if(!h||!h.isNew)continue;const L=elig.filter(([t])=>t.ak===ak);if(L.length<3)continue;
  const{g}=topGenre(L);let comp=elig.filter(([t])=>t.ak!==ak&&t.g===g&&g!=='other');
  if(comp.length<3)comp=elig.filter(([t])=>t.ak!==ak&&(t.f&(F.recent|F.topS)));
  out.push({kind:'hot',key:'hot:'+ak,ak,g,name:`New Obsession: ${h.name}`,desc:`${h.name}, an artist Josh just discovered and has been playing nonstop (${h.n} plays this week), plus a few songs that go with them`,pool:L,comp,w:(sumTop(L,6)+6+(h.n||0)/2)*1.5});   // strong: it comes up in the first set or two, then waits its turn
 }
 // what he's been playing lately
 const rep=elig.filter(([t])=>t.f&(F.topS|F.recent)||((X.H[t.id]||[])[0]>=2&&ctx.now-((X.H[t.id]||[])[2]||0)<30*DAY));
 if(rep.length>=6&&nArt(rep)>=3)out.push({kind:'repeat',key:'repeat',g:topGenre(rep).g,name:'On Repeat',desc:"the songs Josh has been playing a lot lately",pool:rep,w:sumTop(rep,8)*1.1});
 // old favorites he hasn't heard in a while
 const back=elig.filter(([t])=>(t.f&(F.old|F.topL|F.life))&&!(t.f&(F.topS|F.topM|F.recent))&&ctx.now-(t.sp||0)>120*DAY&&(()=>{const h=X.H[t.id];return!h||ctx.now-(h[2]||0)>120*DAY})());
 if(back.length>=6&&nArt(back)>=3)out.push({kind:'back',key:'back',g:topGenre(back).g,name:'Back in Rotation',desc:"favorites Josh hasn't played in a long time",pool:back,w:sumTop(back,8)*.8});
 // album tracks that weren't the singles
 const deep=elig.filter(([t])=>(t.f&F.album)&&!(t.f&(F.liked|F.hit|F.topS|F.topM|F.topL)));
 if(deep.length>=6&&nArt(deep)>=3)out.push({kind:'deep',key:'deep',g:topGenre(deep).g,name:'Deep Cuts',desc:'album tracks from records Josh saved, not the big singles',pool:deep,w:sumTop(deep,8)*.45});
 // a tiny library: just a mix
 if(!out.length&&elig.length>=4)out.push({kind:'mix',key:'mix',g:topGenre(elig).g,name:'Your Mix',desc:"a mix of Josh's favorites",pool:elig,w:1});
 return out;
}
function weigh(th,ctx){
 let w=th.w;const recent=ctx.sets.slice(-8),last=ctx.sets[ctx.sets.length-1];
 if(recent.some(s=>s.key===th.key))w*=.06;
 // variety: each set of the same kind among the last four halves the chance (twice in a row: a quarter)
 w*=Math.pow(.5,ctx.sets.slice(-4).filter(x=>x.kind===th.kind).length);if(last&&last.kind===th.kind)w*=.5;
 if(last&&th.g&&last.g===th.g&&th.g!=='other')w*=.7;   // a change of style from set to set
 const s=ctx.steer;
 if(s&&s.g){const share=th.g===s.g?1:th.pool.filter(([t])=>t.g===s.g).length/th.pool.length;w*=share>=.6?8:share>=.3?.7:.08}
 if(s&&s.ly)w*=th.kind==='then'&&th.ly===s.ly?60:th.kind==='year'&&Math.abs(th.y-s.ly)<=1?8:.03;   // "play my 2015"
 if(s&&(s.era==='newer'||s.era==='older')){const my=median(th.pool.map(x=>x[0].y));if(my)w*=s.era==='newer'?(my>=2008?6:my>=2001?1:.12):(my<=1992?6:my<=1999?1:.12)}
 return w;
}
function pickWeighted(list,wf){
 const ws=list.map(wf),sum=ws.reduce((a,b)=>a+b,0);if(!list.length||sum<=0)return list[0];
 let r=Math.random()*sum;for(let i=0;i<list.length;i++){r-=ws[i];if(r<=0)return list[i]}return list[list.length-1];
}
// n songs from a pool, the better-scored ones more likely, at most `per` from one artist
function draw(L,n,per,ctx,cap){
 const out=[],cnt={},pool=L.map(([t,s])=>[t,s*(.55+Math.random()*.9)]).sort((a,b)=>b[1]-a[1]);
 for(const[t]of pool){
  if(out.length>=n)break;if(ctx.used.has(t.id)||ctx.usedK.has(t.k))continue;
  const c=cnt[t.ak]||0;if(c>=((cap&&cap[t.ak])||per))continue;
  cnt[t.ak]=c+1;out.push(t);ctx.used.add(t.id);ctx.usedK.add(t.k);
 }
 return out;
}
// New-to-you songs that fit the set (best fits first)
function fresh(th,X,ctx,n,setArts){
 if(n<=0)return[];
 const fit=d=>{
  if(th.kind==='era')return d.y&&decOf(d.y)===th.dec&&(th.g==='other'||d.g===th.g)?2+(X.A[d.ak]?1:0):0;
  if(th.kind==='year')return d.y&&Math.abs(d.y-th.y)<=1?2+(X.A[d.ak]?1:0):0;
  if(th.kind==='then')return d.y&&Math.abs(d.y-th.ly)<=1&&(th.g==='other'||d.g===th.g)?2+(X.A[d.ak]?1:0):0;
  if(th.kind==='hot')return d.ak===th.ak?3:(th.g!=='other'&&d.g===th.g&&X.A[d.ak])?1:0;
  if(th.kind==='spot')return d.ak===th.ak?3:(d.g===th.g&&(!th.y||!d.y||Math.abs(d.y-th.y)<=7)&&X.A[d.ak])?1.5:0;
  if(setArts.has(d.ak))return 2.5;
  return d.g===th.g&&X.A[d.ak]?1:0;
 };
 const c=[];for(const d of X.D){if(ctx.used.has(d.id)||ctx.usedK.has(d.k))continue;const f=fit(d);if(!f)continue;const s=live(d,X,ctx);if(s>0)c.push([d,f*(.4+s)*(.6+Math.random()*.8)])}
 c.sort((a,b)=>b[1]-a[1]);
 const out=[],arts=new Set();
 for(const[d]of c){if(out.length>=n)break;if(arts.has(d.ak))continue;arts.add(d.ak);out.push(d);ctx.used.add(d.id);ctx.usedK.add(d.k)}
 return out;
}
// The order: the strongest song opens the set, new songs land in the middle, and one artist never plays twice in a row
function order(fam,nw){
 if(!fam.length)return nw.slice();
 const rest=fam.slice(1).sort(()=>Math.random()-.5),out=[fam[0]];
 // next: a different artist from the last song, taking the artist with the most songs left first (so none pile up at the end)
 while(rest.length){const c={};rest.forEach(x=>{c[x.ak]=(c[x.ak]||0)+1});let k=-1;
  rest.forEach((x,i)=>{if(x.ak!==out[out.length-1].ak&&(k<0||c[x.ak]>c[rest[k].ak]))k=i});if(k<0)k=0;out.push(rest.splice(k,1)[0])}
 nw.forEach((d,i)=>{let at=Math.min(out.length,i?5:2);
  const ok=p=>(!out[p-1]||out[p-1].ak!==d.ak)&&(!out[p]||out[p].ak!==d.ak);
  for(const p of[at,at+1,at-1,at+2,...out.map((x,i)=>i+1)])if(p>=1&&p<=out.length&&ok(p)){at=p;break}
  out.splice(at,0,d)});
 return out;
}
function plan(X,state,opt){
 opt=opt||{};state=state||newState();
 const size=Math.max(4,Math.min(10,opt.size||7)),ratio=Math.max(0,Math.min(.5,opt.ratio==null?.15:+opt.ratio)),now=opt.now||Date.now();
 const ctx={now,used:new Set(state.ids||[]),usedK:new Set(),sets:state.sets||[],steer:state.steer||null};
 // songs planned recently also block other versions of themselves (the same song on a different album)
 const byId=new Map(X.T.concat(X.D).map(t=>[t.id,t]));ctx.used.forEach(id=>{const t=byId.get(id);if(t)ctx.usedK.add(t.k)});
 let list=themes(X,ctx);
 if(!list.length){
  // everything has played lately: start over on what's been planned, keep the jukebox's own history
  ctx.used=new Set();ctx.usedK=new Set();state.ids=[];list=themes(X,ctx);
  if(!list.length)return null;
 }
 // the best few of each kind, so a dozen "Back to '9x" years can't crowd out everything else
 const capK={year:2,spot:3,era:4,hot:2,then:2},nK={};
 list=list.map(th=>Object.assign(th,{ww:weigh(th,ctx)})).sort((a,b)=>b.ww-a.ww).filter(th=>(nK[th.kind]=(nK[th.kind]||0)+1)<=(capK[th.kind]||1)).slice(0,8);
 // a new obsession that hasn't had its set lately usually goes first
 const fresh0=list.find(t=>t.kind==='hot'&&t.ww>t.w*.5);
 const th=fresh0&&Math.random()<.65?fresh0:pickWeighted(list,t=>t.ww);
 // a steer ("more country", "something newer") also narrows a mixed set to the songs that fit it, when there are enough
 const st=ctx.steer,fits=t=>st.ly?t.ly===st.ly||(t.y&&Math.abs(t.y-st.ly)<=1):st.g?t.g===st.g:st.era==='newer'?t.y>=2005:st.era==='older'?t.y&&t.y<=1995:true;
 if(st&&(st.g||st.era||st.ly)){const p=th.pool.filter(([t])=>fits(t));if(p.length>=5&&p.length<th.pool.length)th.pool=p;if(th.comp){const c=th.comp.filter(([t])=>fits(t));if(c.length>=3)th.comp=c}}
 // how many new songs: the ratio, carried from set to set so 15% of 7 songs comes out right over a few sets
 const want=(state.acc||0)+ratio*size;let nNew=Math.min(2,Math.floor(want+1e-9));
 let fam;
 if(th.kind==='hot'){
  const star=draw(th.pool,Math.min(4,size-nNew-2),4,ctx);
  fam=star.concat(draw(th.comp,size-nNew-star.length,2,ctx));
 }else if(th.kind==='spot'){
  const star=draw(th.pool,Math.min(3,size-nNew-2),3,ctx);
  fam=star.concat(draw(th.comp,size-nNew-star.length,2,ctx));
 }else fam=draw(th.pool,size-nNew,2,ctx);
 if(fam.length<3)return null;
 const nw=fresh(th,X,ctx,nNew,new Set(fam.map(t=>t.ak)));
 // a set that couldn't find its new songs carries them over to the next one (never more than 2 waiting)
 state.acc=Math.max(0,Math.min(1.5,want-nw.length));
 // short of familiar songs? top the set up from the same pool with a looser artist limit
 if(fam.length+nw.length<size)fam=fam.concat(draw(th.comp||th.pool,size-fam.length-nw.length,th.comp?3:4,ctx));
 const tracks=order(fam,nw);
 state.n=(state.n||0)+1;
 state.sets=(state.sets||[]).concat([{key:th.key,kind:th.kind,g:th.g,name:th.name,at:now}]).slice(-12);
 state.ids=(state.ids||[]).concat(tracks.map(t=>t.id)).slice(-300);
 if(state.steer){state.steer.left=(state.steer.left||1)-1;if(state.steer.left<=0)state.steer=null}
 const set={n:state.n,name:th.name,kind:th.kind,key:th.key,desc:th.desc,fresh:nw.length};
 set.tracks=tracks.map((t,i)=>({id:t.id,uri:t.uri,name:t.name,artist:t.artist,album:t.album,img:t.img,duration:t.duration,
  djSet:{n:set.n,name:th.name,i,of:tracks.length,kind:th.kind,isNew:!!t.disc}}));
 return set;
}
window.GTDJ={prep,plan,newState,stats,artKey,songKey,F};
})();
