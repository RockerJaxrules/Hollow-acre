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
// ---- the dining car's kitchen in the morning: the range still warm, copper on the wall, the chalk menu, bread on the table,
// the chef's apron on its hook. No figure: the kitchen is the picture, and Bastien is only in the caption's line.
function n9Kitchen(){return st37Cv(176,112,(P,g)=>{
  // the wall: cream above a staggered tile course, the tiles' joints offset row by row (no straight grid)
  n9Fill(P,176,112,(x,y)=>{if(y<58)return '#d8ccb0';const row=Math.floor((y-58)/7),cy=(y-58)%7;if(cy===0)return '#9a9284';const j=(x+(row%2)*5)%10;return j===0?'#9a9284':'#b8b0a0';});
  // the morning window, top left: pale sky over a stepped rim
  P(5,7,30,30,'#3a2a22');P(6,8,28,28,'#a8c4c8');P(6,8,28,1,'#c4d8d4');
  for(let x=6;x<34;x++){const h=Math.round(26+2*Math.sin(x/4));P(x,h,1,36-h,'#5a6e62');P(x,h,1,1,'#7f9274');}
  P(19,8,2,28,'#3a2a22');P(6,20,28,2,'#3a2a22');
  // the range: the firebox glow through the oven door, the top plate, the flue going up the wall
  P(16,66,78,33,'#2e2a2c');P(14,63,82,4,'#4a4448');P(14,63,82,1,'#6a6266');
  P(30,76,30,18,'#3a3436');P(31,77,28,1,'#5a5256');P(36,82,18,8,'#e8803a');P(40,84,8,4,'#ffc070');
  P(64,78,20,14,'#3a3436');P(65,79,18,1,'#5a5256');P(66,84,16,2,'#c85a2a');
  P(19,92,72,1,'#a08040');P(16,96,78,1,'#1e1a1c');
  P(79,40,4,24,'#3a3436');P(79,40,1,24,'#5a5256');P(78,38,6,3,'#4a4448');
  // the pot on the hob, round: its lid a dome with a knob, the body lit on the left, steam rising off the lid as stepped puffs
  for(let y=55;y<=64;y++)for(let x=21;x<=41;x++){const dx=(x-31)/10,dy=(y-60)/5;if(dx*dx+dy*dy>1)continue;P(x,y,1,1,dx<-.35?'#6a5e54':dx<.3?'#4a4038':'#3a3430');}
  for(let x=22;x<=40;x++)P(x,55,1,1,x<31?'#8a7e72':'#6a5e54');P(29,52,4,3,'#8a7e72');P(30,51,2,1,'#a0948a');
  for(const [cx,cy,r,c] of [[31,44,3,'#a8a090'],[28,37,3,'#b8b0a0'],[33,30,2,'#c8c0b0']]){for(let y=cy-r;y<=cy+r;y++)for(let x=cx-r;x<=cx+r;x++){if(((x-cx)**2+(y-cy)**2)<=r*r+1)P(x,y,1,1,c);}}
  // copper on the wall: three pans on a rail, each seen at a slant: a rim, a lighter floor, a handle out to the side on a hook
  P(98,26,70,2,'#3a3430');
  for(const [cx,cy,r] of [[110,42,9],[134,40,11],[156,44,8]]){
    P(cx,28,1,cy-r-27,'#3a3430');
    for(let y=cy-r;y<=cy+r;y++)for(let x=cx-r;x<=cx+r;x++){const dx=(x-cx)/r,dy=(y-cy)/(r*.62);const d=dx*dx+dy*dy;if(d>1)continue;const l=-dx*.6-dy*.8;const edge=d>.72;
      const c=edge?(l>0?'#8e5630':'#4a2a18'):(dx*dx+dy*dy<.2?'#e2a060':l>.2?'#c08048':'#b0703e');P(x,y,1,1,c);}
    P(cx+r+1,cy-1,6,2,'#3a3430');P(cx+r+6,cy-2,2,4,'#2e2a2c');}
  // the chalk menu: a slate in a wood frame, three lines
  P(44,10,42,30,'#6a4a2a');P(46,12,38,26,'#2c3434');P(46,12,38,1,'#3e4a4a');
  n9Text(P,50,17,'STEW','#d8d4c4');n9Text(P,50,23,'BREAD','#d8d4c4');n9Text(P,50,29,'COFFEE','#d8d4c4');
  // the apron on its hook: a bib on top, two neck straps up to the hook, the skirt with waist ties drooping at the sides, a fold
  P(134,46,1,8,'#3a3430');P(132,46,5,1,'#3a3430');
  P(133,54,8,6,'#e6e0d2');P(131,60,12,7,'#e6e0d2');P(130,67,14,2,'#d0c8b8');P(129,69,16,16,'#e6e0d2');P(127,85,20,4,'#e6e0d2');
  P(129,69,1,16,'#f2eee4');P(144,64,2,22,'#c0b8a6');P(145,66,1,20,'#a8a090');P(127,85,1,4,'#f2eee4');P(146,85,1,4,'#a8a090');
  P(124,68,5,2,'#d0c8b8');P(143,68,5,2,'#d0c8b8');P(138,52,2,2,'#d0c8b8');   /* ties at the waist, the neck strap */
  P(134,76,8,1,'#c8c0b0');P(132,80,12,1,'#c8c0b0');   /* folds across the skirt */
  // the table at the bottom right, two loaves on it: long, scored along the top
  P(100,86,70,4,'#7a5a3a');P(100,86,70,1,'#9a7450');P(100,90,70,1,'#4a3620');
  P(104,90,4,22,'#3a2a1a');P(162,90,4,22,'#3a2a1a');
  // a cut loaf on a board (the crumb face lit, the crust dark), and a whole loaf beside it, scored three times
  P(102,86,30,2,'#7a5a3a');P(102,86,30,1,'#9a7450');
  P(106,79,22,8,'#a87a44');P(106,79,22,1,'#c89a5e');P(107,80,20,4,'#e8d4a8');P(107,80,20,1,'#f2e4c0');P(108,83,18,1,'#c8b088');P(106,86,22,1,'#7a5430');
  for(let y=74;y<=87;y++)for(let x=134;x<=162;x++){const dx=(x-148)/13,dy=(y-81)/5.5;if(dx*dx+dy*dy>1)continue;P(x,y,1,1,dy<-.3?'#e0b47a':dy<.35?'#c89a5e':'#a87a44');}
  for(const x of [141,146,151,156])P(x,77,1,3,'#8a5e34');
  // the floor
  P(0,100,176,12,'#4a3a2e');for(let x=0;x<176;x+=22)P(x,100,1,12,'#3a2c22');
});}
// ---- the water stop: the engine takes water at a lake under the rim; the column on the bank, reeds, the track in front
function n9Lake(){return st37Cv(176,112,(P,g)=>{
  n9Fill(P,176,112,(x,y)=>{const w=Math.round(2*Math.sin(x/13)+Math.sin(x/5+1));const v=y-w;return v<14?'#8ea8b0':v<30?'#a4bcc0':'#b8c8c0';});
  // the far rim: a ridge of pines, lit on the left of each tree
  const ridge=x=>Math.round(34+2*Math.sin(x/9)+Math.sin(x/4));
  for(let x=0;x<176;x++){const h=ridge(x);P(x,h,1,1,'#5a6e62');P(x,h+1,1,22,'#3a5048');}
  for(const [cx,h] of [[12,12],[26,9],[44,13],[70,10],[92,8],[124,12],[150,10],[166,13]]){const b=ridge(cx)+1;for(let dy=0;dy<h;dy++){const hw=Math.floor((h-dy)*.45);for(let x=cx-hw;x<=cx+hw;x++)P(x,b-dy,1,1,x<cx?'#4e6a5e':'#2e4238');}}
  // the lake: deep teal, the pines' reflection below the shore, glints in short uneven runs
  P(0,54,176,34,'#4e6e74');
  for(const [cx,h] of [[12,12],[44,13],[124,12],[150,10]]){for(let dy=0;dy<h;dy++){const hw=Math.floor((h-dy)*.45);for(let x=cx-hw;x<=cx+hw;x++)P(x,54+dy,1,1,'#2e4a4c');}}
  for(const [a,y,n] of [[30,60,7],[66,66,5],[88,58,9],[106,74,6],[132,68,8],[18,80,5],[64,84,10],[120,88,7]])P(a,y,n,1,'#8fb0b0');
  // the near shore: reeds with brown heads, uneven heights
  for(const [x,h,hd] of [[8,22,0],[13,18,1],[19,25,0],[28,16,1],[34,20,0],[150,19,1],[156,24,0],[163,17,1],[169,21,0]]){
    P(x,96-h,1,h,'#4a5a3a');if(hd)P(x-1,96-h-4,3,5,'#6a4a2e');else P(x,96-h-3,2,3,'#6a4a2e');}
  P(0,94,176,4,'#5a6246');P(0,98,176,1,'#3a4230');
  // the water column on the bank: two legs, a tank, the spout over the track
  P(102,44,2,50,'#3a3430');P(116,44,2,50,'#3a3430');P(98,40,24,8,'#5a4a3a');P(98,40,24,1,'#7a6a58');P(98,47,24,1,'#3a2e26');
  P(108,48,3,28,'#2e2a2c');P(108,48,1,28,'#5a5256');P(106,76,7,2,'#2e2a2c');
  // a board by the column: WATER in cream on a plank
  P(120,64,28,10,'#6a5030');P(120,64,28,1,'#8a6a40');n9Text(P,124,67,'WATER','#f0dfb4');
  // the track in front: ballast, sleepers, two rails
  P(0,100,176,12,'#6a6258');P(0,100,176,1,'#8a8076');
  for(const a of [4,30,58,84,112,140,166])P(a,104,3,4,'#3e3832');
  P(0,103,176,1,'#2a2a2a');P(0,106,176,1,'#2a2a2a');
});}
// ---- the sleeper corridor, empty: the compartment doors with their brass numbers (2, 3, 4 with the access panel beside it,
// 6 locked), the porter's cubby, a tea tray on a small table, a wall lamp, and the carpet runner. No figure, nothing child-sized.
function n9Porter(){return st37Cv(176,112,(P,g)=>{
  // the panelled wall, the rails between the panels, a lit top edge
  n9Fill(P,176,112,(x,y)=>{if(y<88)return (y%28===0)?'#3a2c26':(y%28===1)?'#5a4a42':'#4a3a34';return '#3a2822';});
  // the carpet runner on the floor: maroon with a gold border and a few short pattern dashes
  P(0,92,176,20,'#5a2428');P(0,92,176,1,'#8a6a3a');P(0,111,176,1,'#8a6a3a');P(0,96,176,1,'#7a1e22');P(0,107,176,1,'#7a1e22');
  for(let x=2;x<176;x+=9)P(x,100,4,1,'#7a2a2e');
  // the doors: frame, a dark panel, two raised panels lit on the top left, a brass plate with the number
  const door=(x0,num,lock)=>{const y0=30,w=22,h=54;P(x0-1,y0-1,w+2,h+1,'#2a1e18');P(x0,y0,w,h,'#6a4a36');
    P(x0,y0,w,1,'#8a6a4c');P(x0,y0,1,h,'#7a5a42');P(x0+w-1,y0,1,h,'#4a3224');
    P(x0+3,y0+4,w-6,18,'#5a3e2e');P(x0+3,y0+4,w-6,1,'#4a3224');P(x0+3,y0+4,1,18,'#4a3224');
    P(x0+3,y0+26,w-6,22,'#5a3e2e');P(x0+3,y0+26,w-6,1,'#4a3224');P(x0+3,y0+26,1,22,'#4a3224');
    const px=x0+Math.floor(w/2)-4,py=y0+8;P(px,py,8,7,'#7a5c30');P(px,py,8,1,'#d6b070');P(px+7,py+1,1,6,'#7a5c30');
    n9Text(P,px+2,py+1,num,'#2a1a10');
    if(lock){P(px+2,py+10,4,4,'#b08a4a');P(px+3,py+8,2,3,'#d6b070');P(px+3,py+11,2,1,'#2a1a10');}
    P(x0+w-4,y0+28,2,3,'#b08a4a');P(x0+w-4,y0+28,1,1,'#d6b070');};
  door(6,'2',false);door(38,'3',false);door(70,'4',false);door(102,'6',true);
  // the berth 4 access panel beside its door: a flat panel with two brass screws at each corner
  P(94,38,6,30,'#4a3224');P(94,38,6,1,'#6a4a36');P(94,38,1,30,'#6a4a36');P(94,67,6,1,'#2a1e18');
  P(95,40,1,1,'#b08a4a');P(98,40,1,1,'#b08a4a');P(95,66,1,1,'#b08a4a');P(98,66,1,1,'#b08a4a');
  // the porter's cubby: a door at the end of the corridor with its plate, PORTER
  const cx0=134,cw=26;P(cx0-1,29,cw+2,56,'#2a1e18');P(cx0,30,cw,54,'#5e4230');P(cx0,30,cw,1,'#7e5e44');P(cx0,30,1,54,'#6e4e38');
  P(cx0+3,34,cw-6,22,'#4e3426');P(cx0+3,58,cw-6,22,'#4e3426');
  P(cx0+2,31,cw-4,1,"#7e5e44");
  P(cx0,12,cw,9,'#7a5c30');P(cx0,12,cw,1,'#d6b070');n9Text(P,cx0+1,14,'PORTER','#2a1a10');
  P(cx0+cw-5,60,2,3,'#b08a4a');
  // the wall lamp: a brass arm, a glass shade, an amber glow on the wall round it (stepped)
  const lx=168;for(const [r,c] of [[11,'#4a3a24'],[8,'#6a4e26'],[5,'#8a6230']]){for(let y=24-r;y<=24+r;y++)for(let x=lx-r;x<=lx+r;x++){if(((x-lx)**2)/(r*r)+((y-24)**2)/(r*r)<=1)P(x,y,1,1,c);}}
  P(lx-3,17,6,2,'#b08a4a');P(lx-4,19,8,4,'#e8c070');P(lx-2,20,4,2,'#fff0c0');P(lx-4,23,8,1,'#b08a4a');P(lx-1,24,2,6,'#7a5c30');
  // the small table in front of the doors, the tea tray on it: a teapot, two cups, the sugar bowl
  P(6,84,46,3,'#6a4a30');P(6,84,46,1,'#8a6a46');P(8,87,3,6,'#3a2a1e');P(47,87,3,6,'#3a2a1e');
  P(10,76,36,8,'#4a3020');P(10,76,36,1,'#b08a4a');P(10,83,36,1,'#7a5c30');
  P(19,69,14,7,'#c8b090');P(19,69,14,1,'#e0d0b0');P(18,72,1,3,'#c8b090');P(33,72,1,3,'#c8b090');P(18,74,16,2,'#a89070');P(31,71,4,2,'#c8b090');P(32,70,2,1,'#e0d0b0');P(23,66,6,3,'#c8b090');P(23,66,6,1,'#e0d0b0');P(25,64,2,2,'#b08a4a');
  P(14,72,4,4,'#e8e0d0');P(14,72,4,1,'#f4eee0');P(14,75,4,1,'#b8b0a0');P(38,72,4,4,'#e8e0d0');P(38,72,4,1,'#f4eee0');P(38,75,4,1,'#b8b0a0');
  P(27,73,6,3,'#d8d0c0');P(27,73,6,1,'#f0e8d8');
  // the floor under the table and the runner
  P(0,88,176,4,'#3a2c20');
});}
