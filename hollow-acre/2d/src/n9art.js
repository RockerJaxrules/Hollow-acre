/* ================= N9, Chapter Four's pictures (story plan, chapter 4, beats 1-2): the boarding, told as three close-ups on the
   st37Cv canvas (176x112, shown at 2x). The ticket held to the light, its punch holes spelling the passenger's name (rendered
   at run time from the profile name; nothing is baked in); the berth window with the country going by; the viaduct at dusk, with
   the line shut past it and the train turned back. No skin in any frame; no child anywhere. ================= */
// a 3x5 capital alphabet for the printed ink and the punched name (digits and a few marks)
const N9F={A:['.#.','#.#','###','#.#','#.#'],B:['##.','#.#','##.','#.#','##.'],C:['.##','#..','#..','#..','.##'],D:['##.','#.#','#.#','#.#','##.'],
  E:['###','#..','##.','#..','###'],F:['###','#..','##.','#..','#..'],G:['.##','#..','#.#','#.#','.##'],H:['#.#','#.#','###','#.#','#.#'],
  I:['###','.#.','.#.','.#.','###'],J:['..#','..#','..#','#.#','.#.'],K:['#.#','#.#','##.','#.#','#.#'],L:['#..','#..','#..','#..','###'],
  M:['#.#','###','###','#.#','#.#'],N:['##.','#.#','#.#','#.#','#.#'],O:['.#.','#.#','#.#','#.#','.#.'],P:['##.','#.#','##.','#..','#..'],
  Q:['.#.','#.#','#.#','##.','.##'],R:['##.','#.#','##.','#.#','#.#'],S:['.##','#..','.#.','..#','##.'],T:['###','.#.','.#.','.#.','.#.'],
  U:['#.#','#.#','#.#','#.#','###'],V:['#.#','#.#','#.#','#.#','.#.'],W:['#.#','#.#','###','###','#.#'],X:['#.#','#.#','.#.','#.#','#.#'],
  Y:['#.#','#.#','.#.','.#.','.#.'],Z:['###','..#','.#.','#..','###'],
  '0':['###','#.#','#.#','#.#','###'],'1':['.#.','##.','.#.','.#.','###'],'2':['###','..#','###','#..','###'],'3':['###','..#','.##','..#','###'],
  '4':['#.#','#.#','###','..#','..#'],'5':['###','#..','###','..#','###'],'6':['###','#..','###','#.#','###'],'7':['###','..#','..#','..#','..#'],
  '8':['###','#.#','###','#.#','###'],'9':['###','#.#','###','..#','###'],'.':['...','...','...','...','.#.'],'&':['.#.','#.#','.#.','#.#','.##'],
  '-':['...','...','###','...','...']};
// printed ink: one pixel per cell, letters 3 wide with a 1 px gap; a space is 2 px
function n9Text(P,x,y,s,col){for(const ch of s){if(ch===' '){x+=2;continue;}const g=N9F[ch];if(!g){x+=4;continue;}
  for(let r=0;r<5;r++)for(let c=0;c<3;c++)if(g[r][c]==='#')P(x+c,y+r,1,1,col);x+=4;}return x;}
// punched holes: the same letters, one hole per cell, pitched 2 px apart (a dot grid, not a line)
function n9Holes(P,x,y,s,col){for(const ch of s){if(ch===' '){x+=4;continue;}const g=N9F[ch];if(!g){x+=7;continue;}
  for(let r=0;r<5;r++)for(let c=0;c<3;c++)if(g[r][c]==='#')P(x+c*2,y+r*2,1,1,col);x+=7;}return x;}
// the passenger's name, as the profile has it: upper case, letters the font knows, twelve at most; a generic word when there is none
function n9Name(raw){let s=String(raw||'').toUpperCase().replace(/[^A-Z0-9 .&-]/g,'').replace(/\s+/g,' ').trim().slice(0,12).trim();return s||'PASSENGER';}
// fill a canvas row by row, merging runs of one colour (fn(x,y) gives the colour)
function n9Fill(P,W,H,fn){for(let y=0;y<H;y++){let s=0,c=fn(0,y);for(let x=1;x<=W;x++){const k=x<W?fn(x,y):'#end';if(k!==c){P(s,y,x-s,1,c);s=x;c=k;}}}}
// ---- the ticket: the card held to a lamp, its paper glowing, the holes bright where the light comes through
function n9Ticket(name){const nm=n9Name(name);return st37Cv(176,112,(P,g)=>{
  // the lamp behind the card: stepped discs of amber going to the dark counter
  n9Fill(P,176,112,(x,y)=>{const dx=(x-88)/92,dy=(y-56)/62,r=dx*dx+dy*dy;return r<.12?'#e8b464':r<.3?'#cf8f4a':r<.55?'#9a5e34':r<.85?'#5e3a22':'#2a1a12';});
  // the card: dark outline, tan paper, a lit top edge and a dark bottom edge
  P(13,19,150,74,'#2a1812');P(14,20,148,72,'#b89a62');P(14,20,148,1,'#d6bb84');P(14,91,148,1,'#7e6238');
  // the printed band across the top
  P(14,20,148,11,'#6a2a2a');P(14,20,148,1,'#86403e');n9Text(P,20,23,'MARROW & NORTHERN','#f0dfb4');
  // the perforation and the stub
  for(let y=34;y<90;y+=3)P(118,y,1,2,'#7e6238');
  P(126,56,20,20,'#7e6238');P(127,57,18,18,'#8f3a32');n9Text(P,128,62,'PAID','#f0dfb4');
  // the printed lines (ink)
  const INK='#4e2020';
  n9Text(P,20,34,'NO. 9 TEST RUN',INK);n9Text(P,20,42,'SLEEPER A',INK);n9Text(P,20,50,'BERTH 3',INK);
  n9Text(P,122,34,'ADULT',INK);n9Text(P,122,42,'NO 0047',INK);
  n9Text(P,20,78,'NOT TRANSFERABLE',INK);n9Text(P,20,85,'ADULT FARE',INK);
  // the punched name: the holes, bright where the lamp comes through
  n9Holes(P,20,62,nm,'#fffbe6');
});}
// ---- the berth window: the curtain pulled back, the sash and the country going by (fence, poles, wires, a lake)
function n9Berth(){return st37Cv(176,112,(P,g)=>{
  const wall=(x,y)=>x%37===19&&y>0?'#2e161c':'#3e1e24';
  n9Fill(P,176,112,wall);
  // the window's glass: sky, clouds, the far ridge, the lake, pines, the embankment
  const ridge=x=>Math.round(44+3*Math.sin(x/9)+2*Math.sin(x/3.7));
  const wire=(x)=>{const y=Math.round(31+(25-31)*(x-58)/64+6*(1-Math.pow((x-90)/32,2)));return y;};
  const pine=(cx,base,h)=>{for(let dy=0;dy<h;dy++){const hw=Math.floor((h-dy)*.42);for(let x=cx-hw;x<=cx+hw;x++)P(x,base-dy,1,1,x<cx?'#44594a':'#2f4238');}};
  const GLINT58=[[46,9],[70,4],[84,7],[104,11],[126,5],[141,3]],GLINT61=[[52,6],[92,4],[99,8],[120,3],[137,6]];
  const cl=(x,y,cx,cy,rx,ry)=>((x-cx)/rx)**2+((y-cy)/ry)**2<1;
  const glass=(x,y)=>{
    if(cl(x,y,60,22,16,5))return y<22?'#d6dad0':'#b4bcb4';
    if(cl(x,y,130,30,12,4))return y<30?'#d6dad0':'#b4bcb4';
    if(y<18)return '#7f8f98';if(y<26)return '#8e9ca2';if(y<34)return '#a4afaa';if(y<40)return '#b8bdb0';
    if(y>=ridge(x)&&y<56)return y===ridge(x)?'#7a8d7a':'#5a6c5e';
    if(y>=56&&y<=63&&x>=40&&x<=150){if(y===58&&GLINT58.some(([a,n])=>x>=a&&x<a+n))return '#cbd8d4';if(y===61&&GLINT61.some(([a,n])=>x>=a&&x<a+n))return '#cbd8d4';return '#7d939c';}
    if(y>=64&&y<78)return '#3a4a3c';
    if(y>=78&&y<88)return '#4c5a42';
    if(y>=88&&y<96){if(y===88)return '#8a8076';const sl=[10,33,52,79,101,128,150].some(a=>x>=a&&x<a+2);return sl&&y<94?'#3e3832':'#5e5850';}
    return null;};
  // the glass, pixel by pixel (merged runs)
  const GX0=18,GX1=157,GY0=14,GY1=96;
  const Q=(x,y,w,h,c)=>P(x+GX0,y+GY0,w,h,c);
  n9Fill(Q,GX1-GX0+1,GY1-GY0+1,(x,y)=>{const X=x+GX0,Y=y+GY0;let c=glass(X,Y);if(c===null)c='#4c5a42';
    return c;});
  // pines on the far bank: three, stepped (the lit side is the left)
  pine(34,76,12);pine(132,77,15);pine(150,76,9);
  // the wires and the poles: two poles, a crossarm each, two wires with the sag
  for(const [px,top,base] of [[122,18,92],[58,24,92]]){P(px,top,2,base-top,'#2c2018');P(px-10,top+6,22,1,'#2c2018');P(px-9,top+4,1,2,'#8a9aa0');P(px+11,top+4,1,2,'#8a9aa0');}
  for(let x=58;x<=122;x++){const y=wire(x);P(x,y,1,1,'#2a2220');P(x,y+4,1,1,'#2a2220');}
  // the fence along the bank: posts at uneven spacing, two rails
  let fx=20;for(let k=0;k<9&&fx<160;k++){P(fx,76,1,13,'#3a2c22');fx+=9+((k*5)%4);}
  P(20,80,140,1,'#3a2c22');P(20,84,140,1,'#3a2c22');
  // the window frame: a maroon sash, lit along its top-left
  P(10,8,156,6,'#5a2c2c');P(10,8,156,1,'#7a4444');P(10,8,1,95,'#7a4444');P(165,8,1,95,'#241014');P(10,102,156,1,'#241014');
  P(10,8,8,95,'#5a2c2c');P(157,8,8,95,'#4a2424');P(88,14,3,83,'#4a2424');P(18,54,140,3,'#4a2424');P(88,92,3,2,'#b08a4a');
  // the curtain pulled back to the left: cream cloth in uneven folds, a dark hem, a brass tie-back
  for(let x=18;x<=44;x++){const f=((x-18)*7+((x*x)%5))%9;const c=f===0||f===1?'#a8946a':f===5?'#dccaa0':'#c9b48a';P(x,14,1,82,c);}
  P(18,92,27,4,'#a8946a');
  P(38,50,6,6,'#b08a4a');P(38,50,6,1,'#c8a25e');P(40,56,2,9,'#8a6a3a');
  // the reflection of the lamp in the glass, a warm patch, lit top edge
  P(137,18,7,1,'#e6b874');P(136,19,9,3,'#d9a866');P(137,22,7,1,'#b98a58');P(139,19,3,1,'#f0d090');
});}
// ---- the viaduct in the morning (the slice's ride boards the 9.4 stand, so the light is the morning's): stone arches over the
// gorge, the line running on, the barrier across the rails at the far end
function n9Viaduct(){return st37Cv(176,112,(P,g)=>{
  // the morning sky, stepped up to a pale warm horizon; the band edges wander with x (no straight stripes)
  n9Fill(P,176,112,(x,y)=>{const w=Math.round(2*Math.sin(x/13)+Math.sin(x/5+1));const v=y-w;return v<12?'#7f9aa6':v<24?'#9ab0b8':v<34?'#b4c4c0':v<40?'#cdd2c2':'#d8d0b8';});
  // the far side of the gorge: a ridge of trees over a dark bank, drawn column by column
  const hill=x=>Math.round(40+2*Math.sin(x/11)+1.5*Math.sin(x/4.3));
  for(let x=0;x<176;x++){const h=hill(x);P(x,h,1,1,'#7f9274');P(x,h+1,1,60-h,'#3e4c3e');}
  for(const [cx,h] of [[7,11],[18,8],[160,9],[172,12]]){const b=hill(cx)+1;for(let dy=0;dy<h;dy++){const hw=Math.floor((h-dy)*.45);for(let x=cx-hw;x<=cx+hw;x++)P(x,b-dy,1,1,x<cx?'#2e3e34':'#243228');}}
  // the stone body of the viaduct from the deck down
  for(let y=50;y<100;y++)P(0,y,176,1,'#6e6a62');
  // the arches: semicircles of radius 10, springing at y 64; each opening shows the gorge haze, the floor and the river
  const archTop=(x,cx)=>Math.round(64-Math.sqrt(Math.max(0,100-(x-cx)*(x-cx))));
  for(let k=0;k<6;k++){const x0=6+28*k+8,x1=6+28*(k+1)-1,cx=(x0+x1)/2;
    for(let x=x0;x<=x1;x++){for(let y=archTop(x,cx);y<100;y++){const c=y<70?'#8a9aa0':y<90?'#4e5c60':(y%4<2?'#5a6e6a':'#4a5656');P(x,y,1,1,c);}}
    for(let x=x0;x<=x1;x++){const t=archTop(x,cx);P(x,t-1,1,1,'#5c5852');}}
  // the piers: each one lit down its left edge and shaded down its right; courses on each pier only
  for(let k=0;k<7;k++){const px=6+28*k;for(let y=50;y<100;y++){P(px,y,1,1,'#a09a8c');P(px+7,y,1,1,'#4a463e');}
    for(let y=58+(k%2)*3;y<100;y+=7)P(px+1,y,6,1,'#5a564e');P(px+1,50,6,3,'#7c786e');}
  // the deck, its rails and the barrier at the far end
  P(0,44,176,6,'#8a8680');P(0,44,176,1,'#aaa6a0');P(0,49,176,1,'#4a463e');
  P(0,41,176,1,'#2a2a2a');P(0,42,176,1,'#2a2a2a');
  // the far signal: a post and a red lamp with its halo
  P(164,28,2,17,'#2a2026');P(163,25,4,4,'#8a3a2e');P(164,26,2,2,'#c8503a');P(164,26,1,1,'#f0a080');
  // the barrier across the rails: an arm in stripes, pale and dull red
  for(let x=118;x<=172;x++){P(x,34,1,3,(Math.floor((x-118)/4)%2)?'#d6cbb0':'#a8443a');}
  P(118,34,1,3,'#2a2026');P(150,36,2,8,'#2a2026');
  // the river below: a band with a few lit streaks
  P(0,100,176,12,'#4a5656');P(0,103,176,4,'#7a9aa0');
  for(const [a,n] of [[6,14],[38,9],[61,17],[96,8],[118,12],[150,16]])P(a,104,n,1,'#dfeae6');
});}
