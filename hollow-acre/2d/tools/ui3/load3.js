/* The loading screen with the new look of the menus (decision 175): the hill under the moon or the farm at sunset, another one each time, and along the
   road in front the red car, which is the progress bar: it comes in from the left with its lamps on, and when it is across, the valley is there. It runs
   before anything else of the game, so its two pictures and the car lie in the page (made by tools/ui3/mkload.py from the game's own sheets). */
(function(){const q=new URLSearchParams(location.search),v3=window.HOLLOW_V3===1||q.get('v3')==='1',on=v3&&q.get('ui3')!=='0';if(!on||!document.getElementById('loadCv'))return;
  const PIC={}/*PICS*/,scr=document.getElementById('loadScr'),cv=document.getElementById('loadCv'),g=cv.getContext('2d'),bar=document.getElementById('loadBar'),txt=document.getElementById('loadTxt');window.LOAD3={};
  const st=document.createElement('style');st.textContent=(PIC.font?'@font-face{font-family:"Acre Sign L";src:url('+PIC.font+')}':'')+'#loadScr .lt{--p:calc(var(--lg,3)*.75px);font-family:"Acre Sign L","Hollow Pixel",monospace;font-size:calc(var(--lg,3)*20px);line-height:1}#loadScr .lc{font-size:16px!important;letter-spacing:.06em!important;color:#e6d3a6!important}#loadScr{background:#08080e!important}#loadScr .lb{display:none!important}#loadScr .lfoot{bottom:calc(var(--rd,130px)*1.42 + 6px)!important;text-shadow:0 0 6px #08080e,0 2px 0 #08080e}#loadScr .lwrap{background:none!important}#loadScr .ls,#loadScr .lk{text-shadow:0 2px 0 #08080e,0 0 8px #08080e}#loadCv{image-rendering:pixelated;filter:none!important;opacity:1!important}';document.head.appendChild(st);
  let n=0;try{n=(+localStorage.getItem('hollowLoad3')||0)%2;localStorage.setItem('hollowLoad3',n+1);}catch(e){}
  const load=u=>{const i=new Image();i.src=u;return i;},bg=load(n?PIC.acre:PIC.night),car=load(PIC.car),night=!n,RD=62;LOAD3.car=car;let W=0,H=0,K=2,x=-1e3,t0=0,last=0;
  const hn=(i,k)=>{const v=Math.sin(i*127.1+k*311.7)*43758.5453;return v-Math.floor(v);},R=(a,b,w,h,c)=>{g.fillStyle=c;g.fillRect(Math.round(a),Math.round(b),w,h);};
  function size(){const vw=innerWidth,vh=innerHeight,d=Math.max(1,Math.min(4,devicePixelRatio||1)),f=vh>vw?Math.min(vw/190,vh/440):Math.min(vw/560,vh/330);let m=Math.max(1,Math.floor(f*d));while(vw/(m/d)>700||vh/(m/d)>440+RD)m++;K=m/d;const w=Math.ceil(vw/K),h=Math.ceil(vh/K);if(w!==W||h!==H){W=w;H=h;cv.width=W;cv.height=H;}cv.style.width=W*K+'px';cv.style.height=H*K+'px';scr.style.setProperty('--rd',RD*K+'px');scr.style.setProperty('--lg',Math.max(1,Math.min(Math.floor((vw-22)/105*d)/d,K*2)));}
  // the road: a verge with grass, the shoulder's line, asphalt with its patches, and the broken line down the middle
  function road(){const y=H-RD,G=night?['#0a0f14','#121a20','#1c2830']:['#170f1e','#2a1a2a','#4a2c30'],A=night?['#14151d','#1a1c26','#101118','#4b4c50','#6e6340']:['#231a28','#2c2130','#1b1420','#6a5458','#9a7440'];
    R(0,y-4,W,8,G[0]);for(let i=0;i<W;i+=2){const h=2+hn(i,1)*5|0;R(i,y-3-h,1,h+1,G[hn(i,2)>.8?2:1]);if(hn(i,3)>.6)R(i+1,y-1,1,3,G[1]);}
    R(0,y+4,W,RD,A[0]);R(0,y+4,W,1,A[2]);R(0,y+7,W,1,A[3]);for(let i=0;i<40;i++){const a=hn(i,4)*W,b=y+11+hn(i,5)*(RD-14);R(a,b,3+hn(i,6)*14|0,1,A[hn(i,7)>.5?1:2]);}for(let i=-10;i<W;i+=34)R(i,H-10,18,2,A[4]);}
  function frame(n0){if(!document.getElementById('loadScr'))return;requestAnimationFrame(frame);if(n0-last<30||!bg.complete)return;const dt=Math.min(.1,(n0-(last||n0))/1000);last=n0;if(!t0)t0=n0;const t=(n0-t0)/1000;size();g.imageSmoothingEnabled=false;
    const of=window.HOLLOW_OWN_OF||0,b1=(parseFloat(bar&&bar.style.width)||0)/100,p=Math.max(0,Math.min(1,of?.45*Math.min(1,(window.HOLLOW_OWN_N||0)/of)+.55*b1:b1)),   // first the picture files beside the page come in, then the valley is built
      bw=bg.naturalWidth,bh=bg.naturalHeight,tall=H>W,fx=tall?(night?474:360):bw/2,sx=Math.round(Math.max(0,Math.min(bw-W,fx-W/2))),low=tall?48:0,sy=Math.max(0,bh-(H-RD)-low);
    R(0,0,W,H,'#08080e');g.drawImage(bg,sx,sy,Math.min(W,bw),bh-sy,0,H-RD+low-(bh-sy),Math.min(W,bw),bh-sy);
    for(let i=0;i<14;i++){const u=Math.sin(t*(.7+hn(i,8))+i*2);if(u>.5)R(hn(i,9)*W,hn(i,10)*H*.3,1,1,u>.9?'#f4f2ff':'#9aa2c8');}
    road();
    // the car: always on its way, never back; it runs up to where the loading is
    const X0=-60,X1=W-(tall?52:86),to=X0+(X1-X0)*p;if(x<-900)x=X0;const v=Math.max(0,Math.min(150,(to-x)*1.6));x=Math.min(X1,x+Math.max(v,x<X1-6?5:0)*dt);const f=((Math.floor(x/4.3)%4)+4)%4,X=Math.round(x),Y=H-30,b=Math.sin(x*.11)>.93?1:0;
    if(car.complete){g.save();g.globalAlpha=.45;R(X-60,Y+17,122,5,'#05050a');R(X-54,Y+22,110,2,'#05050a');g.restore();
      g.save();g.globalCompositeOperation='lighter';for(let k=0;k<9;k++){g.fillStyle='rgba(255,214,130,'+(.075-.007*k).toFixed(3)+')';const L=10+k*9;g.beginPath();g.moveTo(X+61,Y-6);g.lineTo(X+61+L,Y-6-L*.16);g.lineTo(X+61+L,Y+20+Math.min(8,L*.12));g.lineTo(X+61,Y+6);g.fill();}g.restore();
      for(let i=0;i<5;i++){const u=(t*.8+i/5)%1;g.globalAlpha=.28*(1-u);R(X-66-u*22,Y+4-u*9,2+u*4|0,2+u*3|0,'#c8c4cc');}g.globalAlpha=1;g.drawImage(car,f*140,0,140,96,X-70,Y-64-b,140,96);}
    LOAD3.x=x;LOAD3.n=(LOAD3.n||0)+1;}
  requestAnimationFrame(frame);})();
