/* ================= WAITING, with the new look of the menus (decision 175). Two things, both only where the game stands on a black screen anyway:
   - the new day: after a night slept through, the hill under the moon turns into the farm in the first light, with the day's name over it. Two and a half
     seconds, any key or touch ends it. A night that went wrong (you fell down, it had you, the story's own nights) stays black: that is what they are for.
   - a wait: whenever the black lasts longer than it should (a door whose room isn't ready, your clothes being put on), the red car of the loading screen
     drives along at the foot of the screen. Never for something that is there at once. ================= */
if(typeof TITLE3!=='undefined'&&TITLE3.paint){const WAIT3=window.WAIT3={day:null,car:null};
  const css=document.createElement('style');css.textContent=`#day3,#car3{position:fixed;image-rendering:pixelated;pointer-events:none}#day3{inset:0;z-index:72;background:#08080e;transition:opacity .5s;overflow:hidden}#day3 canvas{position:absolute;left:0;top:0;image-rendering:pixelated}
#day3 b{position:absolute;left:0;right:0;top:24%;text-align:center;font:400 60px/1 'Acre Sign','Hollow Pixel',monospace;color:#f0a040;text-shadow:3px 0 0 #1f130c,-3px 0 0 #1f130c,0 -3px 0 #1f130c,0 3px 0 #8a4a1c,3px 3px 0 #1f130c,-3px 3px 0 #1f130c,0 6px 0 #1f130c;opacity:0;transition:opacity .4s}
#car3{left:50%;bottom:9vh;z-index:71;transform:translateX(-50%);opacity:0;transition:opacity .3s}`;document.head.appendChild(css);
  const scale=()=>{const d=Math.max(1,Math.min(4,window.devicePixelRatio||1)),vw=innerWidth,vh=innerHeight,f=vh>vw?Math.min(vw/190,vh/400):Math.min(vw/560,vh/330);let n=Math.max(1,Math.floor(f*d));while(vw/(n/d)>750||vh/(n/d)>540)n++;return n/d;};
  const black=()=>{const f=$('fade');return !!f&&f.style.opacity==='1';};
  // ---- the new day
  WAIT3.show=n=>{if(WAIT3.day||!TITLE3.ready('night')||!TITLE3.ready('acre'))return false;const K=scale(),M=2,W=Math.ceil(innerWidth/K),H=Math.ceil(innerHeight/K),e=document.createElement('div'),c=document.createElement('canvas'),b=document.createElement('b'),g=c.getContext('2d'),t0=performance.now();
    e.id='day3';e.setAttribute('role','status');c.width=W*M;c.height=H*M;c.style.width=W*K+'px';c.style.height=H*K+'px';b.textContent='Day '+n;b.style.fontSize=Math.min(4,K*2)*20+'px';e.append(c,b);document.body.appendChild(e);
    const end=ev=>{if(!WAIT3.day)return;if(ev&&ev.type){ev.preventDefault();ev.stopImmediatePropagation();}   // the press that ends it does nothing else
      WAIT3.day=null;removeEventListener('keydown',end,true);removeEventListener('pointerdown',end,true);e.style.opacity=0;setTimeout(()=>e.remove(),520);};WAIT3.day={el:e,end,n:0};
    addEventListener('keydown',end,true);addEventListener('pointerdown',end,true);
    const draw=now=>{if(!e.isConnected)return;requestAnimationFrame(draw);const t=(now-t0)/1000;if(WAIT3.day)WAIT3.day.n++;const k=Math.max(0,Math.min(1,(t-.45)/.95)),u=k*k*(3-2*k);g.setTransform(1,0,0,1,0,0);g.fillStyle='#08080e';g.fillRect(0,0,c.width,c.height);
      if(u<1)TITLE3.paint(g,W,H,'night',20+t,Math.min(1,t/.35));if(u>0)TITLE3.paint(g,W,H,'acre',20+t,u);if(t>.7)b.style.opacity=1;if(t>2.4&&!WAIT3.hold)end();};requestAnimationFrame(draw);return true;};
  {const _nd=newDay;newDay=function(msg){const quiet=S.mode==='trans'&&black()&&/^Day \d+\.$/.test(String(msg||''));let on=false;if(quiet)try{on=WAIT3.show(S.day+1);}catch(e){console.warn('day',e);}
    const a=[...arguments];if(on)a[0]=' ';return _nd.apply(this,a);};}   // (the picture says which day it is: not a second time in a box)
  // ---- a wait: the car
  const carOn=()=>{const im=window.LOAD3&&LOAD3.car;if(WAIT3.car||!im||!im.complete)return;const K=Math.max(1,Math.min(3,scale())),W=190,H=70,c=document.createElement('canvas'),g=c.getContext('2d'),t0=performance.now();c.id='car3';c.setAttribute('aria-hidden','true');c.width=W;c.height=H;c.style.width=W*K+'px';c.style.height=H*K+'px';document.body.appendChild(c);WAIT3.car=c;requestAnimationFrame(()=>{c.style.opacity=1;});
    const draw=now=>{if(!c.isConnected)return;requestAnimationFrame(draw);const x=(now-t0)/1000*70,X=72,Y=48,f=Math.floor(x/4.3)%4;g.clearRect(0,0,W,H);
      for(let i=-1;i<7;i++){const a=i*34-Math.floor(x)%34;for(let k=0;k<18;k+=2){const q=a+k;g.globalAlpha=Math.max(0,Math.min(.8,q/40,(W-q)/40));g.fillStyle='#6e6340';g.fillRect(q,66,2,2);}}g.globalAlpha=1;
      for(let k=0;k<9;k++){g.fillStyle='rgba(255,214,130,'+(.075-.007*k).toFixed(3)+')';const L=8+k*5;g.beginPath();g.moveTo(X+61,Y-6);g.lineTo(X+61+L,Y-6-L*.16);g.lineTo(X+61+L,Y+15);g.lineTo(X+61,Y+6);g.fill();}
      g.drawImage(im,f*140,0,140,96,X-70,Y-64-(Math.sin(x*.11)>.93?1:0),140,96);};requestAnimationFrame(draw);};
  const carOff=()=>{const c=WAIT3.car;if(!c)return;WAIT3.car=null;c.style.opacity=0;setTimeout(()=>c.remove(),320);};
  let since=0,kind='',got=0;setInterval(()=>{if(document.hidden)return;if(!got&&S.mode==='play'&&(S.hour>=18||S.hour<6))got=TITLE3.ready('night')&TITLE3.ready('acre');   // (the morning's pictures are fetched in the evening: a slow phone has them by bedtime)
    const w=$('st3wait'),dress=!!w&&w.style.opacity!=='0',dark=!dress&&S.mode==='trans'&&black()&&!$('st3black')&&!(typeof CUT3!=='undefined'&&CUT3.cur)&&!WAIT3.day,k=dress?'dress':dark?'dark':'';
    if(k!==kind){kind=k;since=performance.now();}if(!k){carOff();return;}const t=performance.now()-since;if(t>(k==='dress'?700:3600))carOn();},100);}
