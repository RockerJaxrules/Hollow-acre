/* The whole new valley, looked over by a tool (docs/V3_BUILD.md): every hand-set thing, every patch that grows, and every state that moves things.
   A thing's foot is measured on its own picture: the solid pixels of its lowest rows (a painted shadow doesn't count).
   Hard faults (exit 1):  way (a foot on a road, lane, path, walk, plaza, stair, rail or boardwalk) · bridge · door (on a step or within a step of a door)
     water (in it or hanging over it) · run (a fence or wall over water, a way or a ledge) · overlap (two feet in one place) · ledge (no ground under part of the foot)
     sign (in its road, or its road is behind it) · street (a lamp, box or bench in a street) · twin (two posts in one spot)
     end (a way that stops at nothing, breaks off, or runs into the back of a house) · dry (reeds or a boat away from the water) · loose (a bit of fence that belongs to nothing)
     hides (a tall thing over a road or a door, a tree over something set down by hand)
   Soft list:  canopy (a crown that hides the whole width of a way) · tuft (grass growing through a thing) · floats (the picture ends above its own foot)
   Usage: node lint_valley.js <url of the build> [--json <file>] [--shots <folder> [n]] [--all]      --all prints every fault, else twelve of a kind */
const {chromium}=require('playwright');const fs=require('fs');
const A=process.argv.slice(2),opt=(n,d)=>{const i=A.indexOf(n);return i<0?d:(A[i+1]||true);};
const url=(A[0]&&!/^--/.test(A[0])?A[0]:'http://127.0.0.1:8921/test2d_rel367.html').replace(/\?.*$/,'');
// ---- runs inside the game's own scope
const LINT=`(()=>{const L=window.__lint={};
  const HARD=L.HARD=['way','bridge','door','water','run','overlap','ledge','sign','street','twin','end','dry','loose','hides'],SOFT=L.SOFT=['canopy','tuft','floats'];
  const feet=new Map();
  // the solid pixels of a picture: how far its foot reaches left and right of the spot it stands on, how far it reaches in all, and its crown
  const foot=L.foot=s=>{if(feet.has(s))return feet.get(s);const m=SPR[s],im=m&&IMG[m.src];let r=null;if(im&&m.fw){const w=m.fw,h=m.fh,c=document.createElement('canvas');c.width=w;c.height=h;const g=c.getContext('2d',{willReadFrequently:true});g.drawImage(im,0,0,w,h,0,0,w,h);
      const a=g.getImageData(0,0,w,h).data,row=[];let lo=-1,hi=-1;for(let y=0;y<h;y++){let x0=-1,x1=-1,n=0;for(let x=0;x<w;x++)if(a[(y*w+x)*4+3]>=215){if(x0<0)x0=x;x1=x;n++;}row.push(n?[x0,x1,n]:null);if(n>1){if(hi<0)hi=y;lo=y;}}
      if(lo>=0){const ax=m.ax!==undefined?m.ax:w/2,ay=m.ay!==undefined?m.ay:h,k=PPM,rows=Math.max(3,Math.min(9,Math.round((lo-hi)*.12)));let x0=w,x1=0,X0=w,X1=0;for(let y=hi;y<=lo;y++){const q=row[y];if(!q)continue;X0=Math.min(X0,q[0]);X1=Math.max(X1,q[1]);if(y>lo-rows){x0=Math.min(x0,q[0]);x1=Math.max(x1,q[1]);}}
        r={x0:(x0-ax)/k,x1:(x1+1-ax)/k,X0:(X0-ax)/k,X1:(X1+1-ax)/k,b:(lo+1-ay)/k,t:(hi-ay)/k,a,w,h,ax,ay};}}
    feet.set(s,r);return r;};
  const W=T3W,ROAD={[W.path]:'path',[W.lane]:'lane',[W.gravel]:'gravel road',[W.walk]:'walk',[W.cobble]:'plaza',[W.tar]:'tar',[W.stair]:'stair',[W.board]:'boardwalk',[W.rail]:'rails'};
  const deck=(x,z)=>!!(T3.deck&&T3.deck.has(t3DK(x,z))),onWay=(x,z)=>{if(deck(x,z))return 'bridge';const k=t3Way(x,z);if(!ROAD[k])return 0;return t3Mix(x,z,(a,b)=>!!ROAD[t3Way(a,b)])>=.5?ROAD[k]:0;};
  const wet=(x,z)=>t3InWet(x,z);
  // what may stand in water, and what belongs on a plaza or beside a way because it is the way's own
  const SWIM=/dock|boat|reed|lily|lilies|bridge|float|spire_|roof_|stack_|weathercock|sign_lower|dam|sluice|cattail|pier|ferry|buoy|mill_?wheel|waterwheel|pile/;
  const PLAZA=/fountain|bench|board|stall|lamp|f2_|f_|v3_table|table|statue|tent|stand|planter|hydrant|mailbox|postbox|notice|clock|cart|barrel|crate|trash|bike|phone|pump/;
  const WAYS=/gate|arch|stile|cattle|barrier|chain|rockfall|fallen|cone|sawhorse|roadblock|plank|beam|rail_|hopper|minecart|train|n9_|car|truck|cruiser|hearse|wagon|tractor/;
  const SIGN=/sign|milestone|waypost|^st_/,STREET=/lamp|bench|box|mail|barrel|crate|bin|hydrant|planter/;
  const POST=/lamp|lantern_?post|sign|waypost|milestone|hook|_post|wk_lamp|mailbox|hydrant|^st_/;
  const small=o=>o.grass||o.kind==='anim'&&/grass|gold|reeds|fern/.test(o.spr),flat=o=>o.kind==='flat'||o.kind==='shadow'||o.kind==='light'||/shadow|_mat$|rug|leafpile|chalk|stripe|cornleaf|crack|stain|puddle/.test(o.spr);
  const grown=o=>/^(tree|pine|bush|corn|deco2|plant)$/.test(o.kind||'')||small(o);
  const doors=()=>{const D=[];for(const id in PLACE_MARKS)for(const k in PLACE_MARKS[id])if(/^(door|step|stair_top|stair_foot|porch_step)$/.test(k)){const q=PLACE_MARKS[id][k];if(q)D.push([q[0],q[1],id+'.'+k]);}for(const h of HOUSES)if(h.x<600&&h.door!==undefined)D.push([h.x+(+h.door||0),h.z+.3,'house '+(h.id||h.spr||'')]);return D;};
  const rec=o=>{const f=foot(o.spr);if(!f)return null;const tr=o.kind==='tree'||o.kind==='pine',fl=o.flip?-1:1,x0=fl>0?f.x0:-f.x1,x1=fl>0?f.x1:-f.x0,base=o.z+f.b;let dp=tr?.3:Math.min(.6,Math.max(.16,(x1-x0)*.3));const m=SPR[o.spr];if(!tr&&m.foot&&(m.foot[0]||m.foot[2]))dp=Math.min(3.5,Math.max(.16,m.foot[3]-m.foot[1]));if(small(o))dp=.12;
    return {o,f,tr,x0:o.x+x0,x1:o.x+x1,z1:base,z0:base-dp};};
  const mar=r=>r.tr?.42:r.o.kind==='bush'?.12:SIGN.test(r.o.spr)?.2:0;
  // on a pavement, a square or a doorstep's apron a thing may stand if it leaves room to walk past
  const pass=r=>{const cx=(r.x0+r.x1)/2,cz=(r.z0+r.z1)/2,go=(x,z,a,b)=>{let n=0;while(n<24&&onWay(x+a*n*.25,z+b*n*.25))n++;return n*.25;},w=go(r.x0-.05,cz,-1,0),e=go(r.x1+.05,cz,1,0),u=go(cx,r.z0-.05,0,-1),d=go(cx,r.z1+.05,0,1);return w+e<=u+d?Math.max(w,e):Math.max(u,d);};
  const apron=o=>HOUSES.some(h=>h.x<600&&Math.abs(h.x-o.x)<h.w/2+1.6&&o.z>h.z-.6&&o.z<h.z+2.6);
  const pts=(r,e)=>{e=e||0;if(e)r={x0:r.x0-e,x1:r.x1+e,z0:r.z0-e*.8,z1:r.z1+e*.6};const P=[],n=Math.max(2,Math.ceil((r.x1-r.x0)/.35)),m=Math.max(1,Math.ceil((r.z1-r.z0)/.45));for(let i=0;i<=n;i++)for(let j=0;j<=m;j++)P.push([lerp(r.x0+.04,r.x1-.04,i/n),lerp(r.z0,r.z1-.03,j/m)]);return P;};
  // one list of things against the ground and against each other (new: only pairs with one of these in them)
  L.look=(list,state,all)=>{const out=[],say=(k,o,why,v)=>out.push({k,s:o.spr,x:+o.x.toFixed(2),z:+o.z.toFixed(2),why:why||'',v:v||0,st:state,g:grown(o)?1:0});const D=doors();const R=[];
    for(const o of list){if(o.room||o.hide||o.x>=600||o.alpha===0||flat(o))continue;const r=rec(o);if(!r)continue;R.push(r);const P=pts(r),n=P.length,s=o.spr,fence=o.kind==='fence'||/fence|_wall|hedge|_rail/.test(s)&&!SWIM.test(s);
      if(o.house||HOUSES.some(h=>h.o===o||h.e===o))r.house=1;
      const wy={},N={w:0,l:0};for(const [x,z] of P){if(wet(x,z))N.w++;else if(t3Rock(x,z))N.l++;}const PW=mar(r)?pts(r,mar(r)):P;for(const [x,z] of PW){const q=onWay(x,z);if(q)wy[q]=(wy[q]||0)+1;}const nw=PW.length;
      if(wy['gravel road']&&!r.tr&&o.kind!=='bush')delete wy['gravel road'];   // a road's shoulder is where its signs, boxes and gates stand
      const big=r.x1-r.x0>4,tot=Object.values(wy).reduce((a,b)=>a+b,0),top=Object.keys(wy).sort((a,b)=>wy[b]-wy[a])[0],lim=big?.3:r.tr?.1:.2;
      if(tot/nw>lim&&!WAYS.test(s)){if(SIGN.test(s))say('sign',o,'stands in the '+top,tot/nw);else if(wy.bridge&&!/post|lamp|rail/.test(s))say('bridge',o,'',wy.bridge/nw);else if(!grown(o)&&!fence&&(r.house||(top==='plaza'||top==='walk'||top==='path'&&apron(o))&&pass(r)>=1.25)){}
        else if(fence)say('run',o,'across the '+top,tot/nw);else if(STREET.test(s))say('street',o,'in the '+top,tot/nw);else say('way',o,'on the '+top,tot/nw);}
      if(!SWIM.test(s)&&!r.house){if(N.w/n>.12)say(fence?'run':'water',o,'foot in water',N.w/n);
        else if(!r.tr&&!small(o)){let h=0,m=0;const y0=r.f.X0,y1=r.f.X1;for(let i=0;i<=8;i++){m++;if(wet(o.x+lerp(y0,y1,i/8),r.z1-.05))h++;}if(h/m>.3)say(fence?'run':'water',o,'hangs over water',h/m);}}
      if(N.l/n>.2&&!/ladder|stair|rockfall|face|cliff|mine|vine|root/.test(s))say(fence?'run':'ledge',o,'on a drop',N.l/n);
      else if(!r.house&&!fence&&!small(o)){const a=t3Lev(r.x0,r.z1-.1),b=t3Lev(r.x1,r.z1-.1);if(a!==b&&t3Lv(r.x0,r.z1-.1)!==t3Lv(r.x1,r.z1-.1))say('ledge',o,'half on the bank',.5);}
      if(!r.house&&!small(o))for(const [x,z,id] of D){const dx=Math.max(r.x0-x,0,x-r.x1),dz=Math.max(r.z0-z,0,z-r.z1);if(Math.hypot(dx,dz)<(/step|stair/.test(id)?.3:.45)&&!/door|step|porch|mat|house|stair/.test(s)){say('door',o,id,1-Math.hypot(dx,dz));break;}}
      if(SIGN.test(s)&&!/shop|store_sign/.test(s)){let near=99,front=99;for(let a=-6;a<=6;a+=.5)for(let b=-6;b<=6;b+=.5){const d=Math.hypot(a,b);if(d>6||!onWay(o.x+a,o.z+b))continue;near=Math.min(near,d);if(b>-.6)front=Math.min(front,d);}if(near<=4&&front>near+2)say('sign',o,'its way lies behind it',front-near);}
      if(POST.test(s)&&!r.house)for(const [kd,Q] of T3.ways){if(kd==='rail'||kd==='ferry')continue;for(let i=0;i+1<Q.length;i++){const d=segDist(o.x,o.z,Q[i][0],Q[i][1],Q[i+1][0],Q[i+1][1]);if(d<(T3HW[kd]||.8)*.75&&!(tot/nw>lim)){say(SIGN.test(s)?'sign':'street',o,'in the line of a '+kd,1);i=1e9;}}}
      if(/reed|cattail/.test(s)||/boat/.test(s)){let d=9;for(let a=-3;a<=3;a+=.5)for(let b=-3;b<=3;b+=.5)if(wet(o.x+a,o.z+b))d=Math.min(d,Math.hypot(a,b));if(d>(/boat/.test(s)?.9:1.3))say('dry',o,d>8?'no water within three paces':d.toFixed(1)+' from the water',d);}
      if(r.f.t<-5&&!r.tr&&!r.house&&o.kind!=='bld'){const f=r.f;let c=0;for(let b=f.t;b<-1.2;b+=.5)for(let a=f.X0;a<f.X1;a+=.5){const q=t3Way(o.x+a,o.z+b);if(q!==W.tar&&q!==W.lane&&q!==W.cobble&&q!==W.walk)continue;const px=Math.round(f.ax+a*PPM),py=Math.round(f.ay+b*PPM);if(px>=0&&py>=0&&px<f.w&&py<f.h&&f.a[(py*f.w+px)*4+3]>200)c++;}if(c>7)say('hides',o,(c/4).toFixed(1)+' square paces of road',c);}
      if(r.f.b<-.22&&o.kind!=='anim'&&!/bird|crow|bat|lantern|string|bunting|flag|wire|tarp/.test(s))say('floats',o,'ends '+(-r.f.b).toFixed(2)+' above its foot',-r.f.b);
      if(r.tr&&t3Dist(o.x,o.z)==='corn'){let c=0;for(const [a,b] of [[-1.6,0],[1.6,0],[0,-1.5],[0,1.5]])if(t3Dist(o.x+a,o.z+b)==='corn'&&!t3Way(o.x+a,o.z+b))c++;if(c>2)say('overlap',o,'stands in the corn',1);}
      if(r.tr){const f=r.f;let hid=0;for(let b=-7;b<.5;b+=.5){let run=0,cov=0;for(let a=-4;a<=4;a+=.25){const q=onWay(o.x+a,o.z+b),px=Math.round(f.ax+a*PPM),py=Math.round(f.ay+(b-.7)*PPM),c=px>=0&&py>=0&&px<f.w&&py<f.h&&f.a[(py*f.w+px)*4+3]>200;if(q){run++;if(c)cov++;}}if(run>3&&run<20&&cov/run>.92)hid++;}if(hid>=3)say('canopy',o,(hid/2).toFixed(1)+' paces of way',hid);}}
    if(!all&&!L.quick)L.wide(R,say);
    // feet in one place
    const cell=new Map(),K=(a,b)=>a*4096+b,put=r=>{for(let a=Math.floor(r.x0/3);a<=Math.floor(r.x1/3);a++)for(let b=Math.floor(r.z0/3);b<=Math.floor(r.z1/3);b++){const k=K(a,b);let c=cell.get(k);if(!c)cell.set(k,c=[]);c.push(r);}};
    const B=all||[];for(const r of B)put(r);const seen=new Set();let id=0;for(const r of B)r.id=id++;for(const r of R)r.id=id++;
    for(const r of R){for(let a=Math.floor(r.x0/3);a<=Math.floor(r.x1/3);a++)for(let b=Math.floor(r.z0/3);b<=Math.floor(r.z1/3);b++)for(const q of cell.get(K(a,b))||[]){if(q===r||q.o===r.o)continue;const ps=Math.min(q.id,r.id)*1e6+Math.max(q.id,r.id);if(seen.has(ps))continue;seen.add(ps);
        const ox=Math.min(r.x1,q.x1)-Math.max(r.x0,q.x0),oz=Math.min(r.z1,q.z1)-Math.max(r.z0,q.z0);if(ox<.14||oz<.07)continue;const ps_=small(r.o),qs=small(q.o);if(ps_&&qs||r.o.kind==='corn'&&q.o.kind==='corn')continue;
        if(L.own(r,q))continue;const v=ox*oz/Math.max(.01,Math.min((r.x1-r.x0)*(r.z1-r.z0),(q.x1-q.x0)*(q.z1-q.z0)));if(ps_||qs){if(v>.35)say('tuft',ps_?r.o:q.o,'through '+(ps_?q:r).o.spr,v);continue;}if(v>.12)say('overlap',r.o,'with '+q.o.spr+' at '+q.o.x.toFixed(1)+','+q.o.z.toFixed(1),v);}
      put(r);}
    L.last=R;return out;};
  // is there a way on foot over ways from one pace to another close by
  L.link=(x0,z0,x1,z1)=>{const q=[[x0,z0]],see=new Set([x0+','+z0]);while(q.length){const [x,z]=q.pop();if(x===x1&&z===z1)return true;for(const [u,v] of [[1,0],[-1,0],[0,1],[0,-1],[1,1],[1,-1],[-1,1],[-1,-1]]){const a=x+u,b=z+v,k=a+','+b;if(see.has(k)||Math.abs(a-x0)>12||Math.abs(b-z0)>12||!t3Way(a,b))continue;see.add(k);q.push([a,b]);}}return false;};
  // two posts in one spot, loose fence, ways that end in nothing, a tree in front of something set down by hand
  L.wide=(R,say)=>{const Q=R.filter(r=>POST.test(r.o.spr)&&!/fence|rail/.test(r.o.spr));for(let i=0;i<Q.length;i++)for(let j=i+1;j<Q.length;j++){const a=Q[i].o,b=Q[j].o,d=Math.hypot(a.x-b.x,a.z-b.z);if(d<1.15&&!L.own(Q[i],Q[j]))say('twin',a,b.spr+' '+d.toFixed(2)+' away',2-d);}
    const F=fenceDefs.filter(f=>f[0]<600),free=(x,z,me)=>!F.some(f=>f!==me&&segDist(x,z,f[0],f[1],f[2],f[3])<1.4)&&!rects.some(q=>q.x0<600&&x>q.x0-1.4&&x<q.x1+1.4&&z>q.z0-1.4&&z<q.z1+1.4)&&!R.some(r=>/gate|_wall|hedge/.test(r.o.spr)&&Math.hypot(Math.max(r.x0-x,0,x-r.x1),Math.max(r.z0-z,0,z-r.z1))<1.4);
    for(const f of F){const l=Math.hypot(f[2]-f[0],f[3]-f[1]);if(l<7&&free(f[0],f[1],f)&&free(f[2],f[3],f))say('loose',{spr:'fence',x:f[0],z:f[1]},l.toFixed(1)+' paces of fence',1);
      const n=Math.max(2,Math.ceil(l*2));let w=0,y=0,k=0,lv=null;for(let i=0;i<=n;i++){const x=lerp(f[0],f[2],i/n),z=lerp(f[1],f[3],i/n);if(wet(x,z))w++;const q=onWay(x,z);if(q&&q!=='gravel road')y=q,k++;const v=t3Lev(x,z);if(lv!==null&&v!==lv)lv=99;else if(lv!==99)lv=v;}
      if(w)say('run',{spr:'fence',x:f[0],z:f[1]},'to '+f[2].toFixed(1)+','+f[3].toFixed(1)+' over water',w/n);if(k>1)say('run',{spr:'fence',x:f[0],z:f[1]},'to '+f[2].toFixed(1)+','+f[3].toFixed(1)+' over a '+y,k/n);if(lv===99)say('run',{spr:'fence',x:f[0],z:f[1]},'to '+f[2].toFixed(1)+','+f[3].toFixed(1)+' over a ledge',.5);}
    const D=doors(),HB=HOUSES.filter(h=>h.x<600);
    const w_=T3.w,h_=T3.h,wy_=k=>{const v=T3.way[k];return v&&v!==W.yard&&v!==W.field&&v!==W.rail&&v!==W.gravel;},tips=[];for(let j=16;j<h_-16;j++)for(let i=16;i<w_-16;i++){const k=j*w_+i;if(!wy_(k))continue;const Rr=5,D_=11,q=[[0,0]],see=new Uint8Array(D_*D_);see[60]=1;let sx=0,sz=0,n=0,out=0,oth=0;while(q.length){const [a,b]=q.pop();const d=Math.hypot(a,b);n++;if(d>3.6){out++;sx+=a/d;sz+=b/d;}for(const [u,v] of [[1,0],[-1,0],[0,1],[0,-1]]){const A_=a+u,B_=b+v;if(Math.abs(A_)>Rr||Math.abs(B_)>Rr)continue;const m=(B_+5)*D_+A_+5;if(see[m])continue;see[m]=1;const kk=k+B_*w_+A_;if(wy_(kk))q.push([A_,B_]);else if(T3.way[kk])oth++;}}
        if(out&&n<34&&T3.way[k]!==W.walk&&Math.hypot(sx,sz)/out>.93){let far=1;const ux=sx/out,uz=sz/out;for(let a=-2;a<=2&&far;a++)for(let b=-2;b<=2;b++)if((a*ux+b*uz)<-.9&&wy_(k+b*w_+a)){far=0;break;}if(far)tips.push([i+T3.x0,j+T3.z0,k]);}}
    // a way whose middle shows grass: two kinds of ground meet there and neither reaches the other
    const LAY=[[1,2,6,10,11],[5,8],[4],[3],[7],[9]].map(a=>new Set(a)),top=(x,z)=>{if(deck(x,z)||wet(x,z))return 1;let m=0;for(const Q of LAY)m=Math.max(m,L.cov?L.cov(x,z,Q):t3Mix(x,z,(a,b)=>Q.has(t3Way(a,b))));return m;};
    for(const [kd,P] of T3.ways){if(kd==='rail'||kd==='ferry'||kd==='bridge')continue;let lx=1e9,lz=0;for(let j=0;j+1<P.length;j++){const a=P[j],b=P[j+1],l=Math.hypot(b[0]-a[0],b[1]-a[1]);for(let s=0;s<l;s+=.25){const x=lerp(a[0],b[0],s/l),z=lerp(a[1],b[1],s/l);if(x<T3.x0+8||x>T3.x0+T3.w-8||z<T3.z0+8||z>T3.z0+T3.h-8)continue;if(top(x,z)<.63&&Math.hypot(x-lx,z-lz)>5){lx=x;lz=z;say('end',{spr:kd,x,z},'grass across it',1);}}}
      if(kd==='road')for(const p of [P[0],P[P.length-1]])if(p[0]>T3.x0+20&&p[0]<T3.x0+T3.w-20&&!T3.ways.some(([k,Q])=>k==='bridge'&&Q.some(q=>Math.hypot(q[0]-p[0],q[1]-p[1])<4)))say('end',{spr:'road',x:p[0],z:p[1]},'the tar stops',1);}
    const got=[];for(const [x,z] of tips){if(got.some(g=>Math.hypot(g[0]-x,g[1]-z)<4))continue;got.push([x,z]);let yard=0;for(let a=-3;a<=3;a++)for(let b=-3;b<=3;b++){const v=t3Way(x+a,z+b);if(v===W.yard||v===W.field||v===W.rail||(v===W.gravel&&t3Way(x,z)!==W.tar))yard=1;}
      const br=(()=>{for(let a=-6;a<=6;a++)for(let b=-6;b<=6;b++)if(t3Way(x+a,z+b)&&Math.hypot(a,b)<=5){let n=0;for(const [u,v] of [[1,0],[-1,0],[0,1],[0,-1]])if(!t3Way(x+a+u,z+b+v))n++;if(n&&!L.link(x,z,x+a,z+b))return Math.hypot(a,b);}return 0;})();
      if(br){say('end',{spr:ROAD[t3Way(x,z)]||'way',x,z},'breaks off, goes on '+br.toFixed(1)+' further',1);continue;}
      if(yard||D.some(d=>Math.hypot(d[0]-x,d[1]-z)<3.4)||HB.some(h=>Math.abs(h.x-x)<h.w/2+1&&z>h.z-.8&&z<h.z+3.4)||wet(x+1.5,z)||wet(x-1.5,z)||wet(x,z+1.5)||wet(x,z-1.5)||Object.values(PLACE_MARKS).some(M=>Object.values(M).some(q=>q&&Math.hypot(q[0]-x,q[1]-z)<3.4)))continue;say('end',{spr:ROAD[t3Way(x,z)]||'way',x,z},'stops at nothing',1);}
    for(const h of HB){let n=0,x0=0,front=0;for(let x=Math.ceil(h.x-h.w/2+.6);x<=h.x+h.w/2-.6;x++){for(let z=Math.round(h.z)-5;z<=h.z-1.4;z++){const v=t3Way(x,z);if(ROAD[v]&&v!==W.cobble&&v!==W.walk){n++;x0=x;}}}if(n>2)say('end',{spr:'way',x:x0,z:h.z-2},'runs into the back of '+h.e.spr,n);}
    const T=R.filter(r=>r.tr);L.cover(T,R,say);};
  // a crown over a barrel, a bench, a sign, a door
  L.cover=(T,R,say)=>{for(const t of T){const f=t.f;for(const r of R){const o=r.o;if(r.tr||r.house||grown(o)||o.kind==='fence'||/rock|stump|log|lumber|firewood|juniper|bush|boulder|hook|mushroom|weeds|flower/.test(o.spr)||/fence|_wall|hedge/.test(o.spr)||r.z1>=t.z1||r.z1<t.z1+f.t-1||r.x1<t.o.x+f.X0||r.x0>t.o.x+f.X1)continue;let n=0,c=0;for(let y=r.z1-.1;y>o.z+r.f.t&&y>r.z1-2.2;y-=.2)for(let x=r.x0+.05;x<r.x1;x+=.2){n++;const px=Math.round(f.ax+(x-t.o.x)*PPM),py=Math.round(f.ay+(y-t.o.z)*PPM);if(px>=0&&py>=0&&px<f.w&&py<f.h&&f.a[(py*f.w+px)*4+3]>200)c++;}if(n&&c/n>.55)say('hides',t.o,'covers '+o.spr+' at '+o.x.toFixed(1)+','+o.z.toFixed(1),c/n);}
      for(const [x,z,id] of doors()){const px=Math.round(f.ax+(x-t.o.x)*PPM),py=Math.round(f.ay+(z-1-t.o.z)*PPM);if(z<t.o.z&&px>=0&&py>=0&&px<f.w&&py<f.h&&f.a[(py*f.w+px)*4+3]>200)say('hides',t.o,'covers '+id,1);}}};
  // parts of one thing: pieces of one wall or fence, a thing set on a table or a counter, a house and what is fixed to it
  const fam=s=>s.replace(/^(v3|rg|f2|f|wk|k3)_/,'').split('_')[0].replace(/\\d+$/,'');
  const HS=o=>HOUSES.some(h=>h.e===o)||o.kind==='bld'||/_posts$|_front$|_porch|_steps?$|stall|wagon|cart|table|counter|shelf|dock|platform/.test(o.spr);
  L.own=(r,q)=>{const a=r.o,b=q.o;if(a.on===b||b.on===a||a.part||b.part)return true;if(Math.abs(a.x-b.x)<.05&&Math.abs(a.z-b.z)<.05&&a.spr!==b.spr)return true;if((HS(a)||HS(b))&&!grown(a)&&!grown(b)&&!/hedge|fence|_wall/.test(a.spr+b.spr))return true;const fa=/fence|wall|hedge|rail|corn|string|lantern/;if(fa.test(a.spr)&&fa.test(b.spr))return true;if(fam(a.spr)===fam(b.spr)&&Math.abs(a.x-b.x)<.02&&Math.abs(a.z-b.z)<.3)return true;return false;};
  // the whole valley: what stands there by hand, then patch after patch
  L.base=()=>OBJ.filter(o=>!o.room&&o.x<600);
  L.run=()=>{VAL3.memo=null;val3Clear([...VAL3.pat.keys()]);const out=[];let hand=OBJ.filter(o=>!o.room&&o.x<600);out.push(...L.look(hand,''));const H=L.last;L.hand=H;const G=new Map();for(const r of H)for(let i=Math.floor((r.x0-2)/VAL3.W);i<=Math.floor((r.x1+2)/VAL3.W);i++)for(let j=Math.floor((r.z0-2)/VAL3.W);j<=Math.floor((r.z1+2)/VAL3.W);j++){const k=i+','+j;if(!G.has(k))G.set(k,[]);G.get(k).push(r);}
    let n=H.length,np=0;const i0=Math.floor(T3.x0/VAL3.W),i1=Math.floor((T3.x0+T3.w)/VAL3.W),j0=Math.floor(T3.z0/VAL3.W),j1=Math.floor((T3.z0+T3.h)/VAL3.W);L.count={};const x_=i=>(i+.5)*VAL3.W,z_=j=>(j+.5)*VAL3.W;L.near=(x,z)=>H.filter(r=>Math.abs(r.o.x-x)<VAL3.W/2+4&&Math.abs(r.o.z-z)<VAL3.W/2+8);
    for(let j=j0;j<=j1;j++)for(let i=i0;i<=i1;i++){val3Grow(i,j);const k=val3Key(i,j),p=VAL3.pat.get(k),o=p?p.o.slice():[];np++;n+=o.length;out.push(...L.look(o,'',G.get(k)||[]));L.cover(L.last.filter(r=>r.tr),L.near(x_(i),z_(j)),(k,o,why,v)=>out.push({k,s:o.spr,x:+o.x.toFixed(2),z:+o.z.toFixed(2),why,v,st:'',g:1}));val3Clear([k]);}
    L.n=n;L.np=np;val3Near(true);return out;};
  // the states that move things: only what each one adds
  L.states=()=>{L.quick=1;const keep=JSON.stringify([S.day,S.hour,S.v3&&S.v3.val||null]),out=[],key=f=>f.k+f.s+f.x+','+f.z,base=new Set(L.look(OBJ.filter(o=>!o.room&&o.x<600&&!L.gr(o)),'').map(key)),ran=[];
    const st=(n,fn)=>{try{fn();}catch(e){ran.push(n+' !'+e.message);return;}ran.push(n);for(const f of L.look(OBJ.filter(o=>!o.room&&o.x<600&&!L.gr(o)),n))if(!base.has(key(f))){base.add(key(f));out.push(f);}};
    const day=(d,h)=>()=>{S.day=d;S.hour=h;for(const f of ['val3FestSet','val3St3Set','val3Tables','val3LakeSet'])try{eval(f+'()');}catch(e){}};
    for(const [d,h] of [[7,11],[14,12],[21,18],[28,11],[28,19]])st('day '+d+' at '+h,day(d,h));day(3,11)();for(const n of [1,2,3])st('bridge '+n,()=>val3Bridge(n));for(const id of ['stair','greyfield','rim','road','lake'])st('open '+id,()=>val3Open(id));
    for(const c of ['val3Cart(1)','val3DogBed(1)','val3Stripe(1)','val3Chalk(1)','val3AgLamp(1)','val3Barrow(1)'])st(c.replace(/\\(.*/,''),()=>eval(c));L.ran=ran;return out;};
  const grownSet=()=>{const s=new Set();for(const p of VAL3.pat.values())for(const o of p.o)s.add(o);return s;};L.gr=o=>{if(L.gs_!==VAL3.pat.size){L.gs=grownSet();L.gs_=VAL3.pat.size;}return L.gs.has(o);};
  return 1;})()`;
(async()=>{const t0=Date.now(),b=await chromium.launch(),ctx=await b.newContext({viewport:{width:1280,height:720}});await ctx.route(/fonts\.googleapis|nostr|relay|degmods|peerjs|trystero|version\.json/,r=>r.abort());const pg=await ctx.newPage();pg.setDefaultTimeout(280000);
  const ev=c=>pg.evaluate(c=>__game.ev(c),c);await pg.goto(url+'?v3=1&sh=1',{timeout:280000});await pg.waitForFunction(()=>window.__game&&__game.S&&__game.S.mode==='title'&&!document.getElementById('loadScr'),null,{timeout:280000});
  await pg.click('#begin');await pg.waitForTimeout(500);if(await pg.$('#cGo'))await pg.click('#cGo');await pg.waitForFunction(()=>__game.ev('VAL3.built&&S.mode!=="title"'),null,{timeout:120000});
  for(let i=0;i<60&&await ev(`typeof CUT3!=='undefined'&&CUT3.cur?(CUT3.speed=6,cut3Skip(),1):0`);i++)await pg.waitForTimeout(250);
  await ev(`try{S.v3.story.step='';st3Clear(true);}catch(e){}if(typeof cine!=='undefined'&&cine)cine=null;S.mode='play';S.room=null;S.paused=true;S.day=3;S.hour=11;1`);const t1=Date.now();
  await ev(LINT);const R=await ev('__lint.run()'),t2=Date.now(),M=await ev('__lint.states()'),info=await ev('({n:__lint.n,np:__lint.np,ran:__lint.ran,HARD:__lint.HARD,SOFT:__lint.SOFT})');
  const F=R.concat(M).sort((a,b)=>b.v-a.v),all=A.includes('--all');let hard=0;console.log(`${info.n} things in ${info.np} patches, ${info.ran.length} states (${((t1-t0)/1000).toFixed(0)} s to start, ${((Date.now()-t1)/1000).toFixed(0)} s to look)`);const er=info.ran.filter(x=>/!/.test(x));if(er.length)console.log('states that failed: '+er.join(' | '));
  for(const k of info.HARD.concat(info.SOFT)){const L=F.filter(f=>f.k===k),soft=info.SOFT.includes(k);if(!soft)hard+=L.length;console.log(`${soft?'soft':L.length?'FAIL':'ok  '} ${k}: ${L.length}`+(L.length?`  (set by hand ${L.filter(f=>!f.g).length}, grown ${L.filter(f=>f.g).length})`:''));for(const f of L.slice(0,all?1e5:12))console.log(`       ${f.s} ${f.x},${f.z}  ${f.why}${f.st?'  ['+f.st+']':''}`);}
  if(opt('--json'))fs.writeFileSync(opt('--json'),JSON.stringify(F));
  const dir=opt('--shots');if(dir){fs.mkdirSync(dir,{recursive:true});const n=+A[A.indexOf('--shots')+2]||8,pick=[],per={};for(const f of F.filter(f=>info.HARD.includes(f.k)&&!f.st)){const near=pick.some(q=>Math.hypot(q.x-f.x,q.z-f.z)<9);if(near||(per[f.k]=per[f.k]||0)>=2)continue;per[f.k]++;pick.push(f);if(pick.length>=n)break;}
    await ev(`(()=>{const u=document.querySelectorAll('.hud,#hud');for(const e of u)e.style.visibility='hidden';return 1;})()`);
    for(const [i,f] of pick.entries()){await ev(`(()=>{S.weather='clear';S.day=3;S.hour=11;P.x=${f.x}+2.2;P.z=${f.z}+1.6;cam.x=${f.x};cam.z=${f.z};H.vis=false;S.paused=true;val3Near(true);return 1;})()`);await pg.waitForTimeout(700);await pg.screenshot({path:`${dir}/w${i}_${f.k}.png`});console.log(`shot w${i}_${f.k}: ${f.s} ${f.x},${f.z} ${f.why}`);}}
  console.log(hard?`FAIL ${hard}`:'OK');await b.close();process.exit(hard?1:0);})().catch(e=>{console.log('FAIL '+String(e.stack||e).slice(0,400));process.exit(1);});
