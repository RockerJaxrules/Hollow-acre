/* ================= W4 part two, Chapter One's pictures (story plan, chapter 1, beats 7-9): Coyle's corkboard of MISSING
   posters, one for every autumn; Agnes's open door, with Ruth's room kept the way it was past it; the valley from the cabin
   window on your first night, when the town's lit windows go out one at a time. Drawn here pixel by pixel on the close-up
   canvas (176x112, shown at 2x); nothing on the board or in the room shows a child hurt. ================= */
const W4F={H:['#.#','#.#','###','#.#','#.#'],P:['##.','#.#','##.','#..','#..'],U:['#.#','#.#','#.#','#.#','###'],Y:['#.#','#.#','.#.','.#.','.#.'],V:['#.#','#.#','#.#','#.#','.#.'],L:['#..','#..','#..','#..','###'],A:['.#.','#.#','###','#.#','#.#'],E:['###','#..','##.','#..','###'],'0':['###','#.#','#.#','#.#','###'],'1':['.#','##','.#','.#','.#'],'2':['###','..#','###','#..','###'],'6':['###','#..','###','#.#','###'],'7':['###','..#','.#.','.#.','.#.'],'8':['###','#.#','###','#.#','###'],'9':['###','#.#','###','..#','###'],M:['#...#','##.##','#.#.#','#...#','#...#'],I:['#','#','#','#','#'],S:['###','#..','###','..#','###'],N:['#..#','##.#','#.##','#..#','#..#'],
  G:['.###','#...','#.##','#..#','.###'],O:['.#.','#.#','#.#','#.#','.#.'],C:['###','#..','#..','#..','###'],T:['###','.#.','.#.','.#.','.#.']};
function w4Text(P,x,y,s,col){for(const ch of s){const g=W4F[ch];if(!g){x+=3;continue;}for(let r=0;r<g.length;r++)for(let c=0;c<g[r].length;c++)if(g[r][c]==='#')P(x+c,y+r,1,1,col);x+=g[0].length+1;}return x;}
const w4Hash=(a,b)=>(((a*73856093)^(b*19349663))>>>0)%1000/1000;

// ---- the corkboard: posters pinned over posters, the oldest at the bottom of the pile gone the colour of tea
function w4Board(){return st37Cv(176,112,(P,g)=>{
  // the store's back wall: planks, lit along their top edge
  for(let y=0;y<112;y++){const row=Math.floor(y/9),cy=y%9;const c=cy===0?'#2e1c12':cy===1?'#7a5232':row%2?'#5a3a22':'#62402a';P(0,y,176,1,c);}
  for(let row=0;row<13;row++){const x=((row*53)%37)+20;P(x,row*9+1,1,8,'#3e2818');P(x+71,row*9+1,1,8,'#3e2818');P(x+128,row*9+1,1,8,'#3e2818');}
  // the frame (oak), lit on top and left, dark on the right and bottom
  const X0=9,Y0=5,X1=167,Y1=107;P(X0-1,Y0-1,X1-X0+3,Y1-Y0+3,'#24160c');P(X0,Y0,X1-X0+1,Y1-Y0+1,'#6e4626');
  P(X0,Y0,X1-X0+1,1,'#b0804a');P(X0,Y0,1,Y1-Y0+1,'#9a6c3c');P(X0+1,Y0+1,X1-X0-1,1,'#8e5e32');P(X1,Y0,1,Y1-Y0+1,'#4a2e1a');P(X0,Y1,X1-X0+1,1,'#3e2616');
  // the cork: warm brown, a few broad darker patches (shapes, not grain)
  const CX0=14,CY0=10,CX1=162,CY1=102;P(CX0-1,CY0-1,CX1-CX0+3,1,'#3e2616');P(CX0-1,CY0-1,1,CY1-CY0+3,'#4a2e1a');
  P(CX0,CY0,CX1-CX0+1,CY1-CY0+1,'#8e6438');
  for(let i=0;i<46;i++){const x=CX0+Math.floor(w4Hash(i,3)*144),y=CY0+Math.floor(w4Hash(i,7)*88),w=3+Math.floor(w4Hash(i,11)*5),h=2+Math.floor(w4Hash(i,13)*3),c=i%3?'#7e5832':'#9e7242';
    for(let r=0;r<h;r++){const o=(r*7+i)%3-1;P(x+o,y+r,Math.max(2,w-Math.abs(r-1)),1,c);}}
  for(let i=0;i<14;i++){const x=CX0+Math.floor(w4Hash(i,17)*144),y=CY0+Math.floor(w4Hash(i,19)*88);P(x,y,2,2,'#6e4a2a');P(x+2,y+1,1,1,'#6e4a2a');}
  // posters, oldest first (the bottom of the pile); each newer one pinned over the last, like scales
  const AGES=[ // paper, shade, edge, ink, photo backdrop
    ['#c2a062','#a4844a','#7a6034','#8a5a3e','#9a8a62'],['#caa96a','#ac8c50','#7e6438','#8c5640','#9c8e6c'],['#d2b276','#b29458','#846a3c','#904e40','#8e8e7c'],
    ['#dcc088','#bca064','#8a7044','#984a3e','#848c88'],['#e4cc98','#c4ac74','#907a4c','#9c443a','#7c8890'],['#ead6a8','#ccb684','#988458','#a03e36','#748494'],
    ['#f0e2bc','#d2c296','#9e8c64','#a43630','#6c7e94'],['#f4eacc','#d8cca6','#a4946c','#a8302a','#667a96']];
  const SLOTS=[];   // [x,y] for each poster, oldest first
  const cols=7,rows=3;for(let r=0;r<rows;r++)for(let c=0;c<cols;c++){const x=CX0+2+c*21+Math.round((w4Hash(c,r+20)-.5)*5)+(r%2?6:0),y=CY0+2+r*25+Math.round(w4Hash(c+9,r)*3);if(x+31<=CX1&&y+38<=CY1)SLOTS.push([x,y]);}
  // draw order: back row first, so each row laps over the one above it; age falls row by row and across
  const order=SLOTS.map((s,i)=>i);const N=order.length;
  // four kinds of sheet, so the board reads as years of different hands: the printed MISSING bill, the typed sheet with a
  // black rule, the hand-lettered HELP, and a small index card. Text only: the missing stay offscreen.
  function sheet(x,y,W,H,A){g.globalAlpha=.45;P(x+2,y+H,W-1,2,'#322125');P(x+W,y+2,2,H,'#322125');g.globalAlpha=1;
    P(x,y,W,H,A[2]);P(x+1,y+1,W-2,H-2,A[0]);P(x+1,y+H-3,W-2,2,A[1]);P(x+W-2,y+1,1,H-2,A[1]);}
  function lines(x,y,W,n,k,col,gap){const L=[[4,7,3,6],[6,3,8],[3,5,4,5],[7,6],[5,2,7],[8,4]];for(let i=0;i<n;i++){const ln=L[(i+k)%L.length];let lx=x;for(const w of ln){if(lx+w>x+W)break;P(lx,y+i*(gap||2),w,1,col);lx+=w+2;}}}
  function poster(x,y,age,k,blank){const A=AGES[Math.min(AGES.length-1,Math.floor(age*AGES.length))];const ink=age<.3?'#5a4632':'#3a2e26';
    const kind=blank?'blank':['bill','typed','bill','help','card','bill','typed'][k%7];
    const W=kind==='card'?22:kind==='typed'?26:30,H=kind==='card'?16:kind==='typed'?34:36;
    sheet(x,y,W,H,A);if(kind==='blank')return [W,H];
    const AG=['6','7','8','9','10','11','12'][(k*3)%7];
    if(kind==='bill'){w4Text(P,x+2,y+3,'MISSING',age<.3&&k%2?'#4a3a2a':A[3]);
      const NM=[[8,6],[5,9],[10,4],[6,7],[9,5],[4,10],[7,8]][k%7];let xx=x+3;for(const w of NM){P(xx,y+11,w,2,ink);xx+=w+2;}
      w4Text(P,w4Text(P,x+3,y+16,'AGE',ink)+1,y+16,AG,ink);lines(x+3,y+23,W-6,1+(k%3),k,ink);w4Text(P,x+3,y+H-8,'OCT',A[3]);}
    else if(kind==='typed'){P(x+3,y+3,W-6,2,ink);lines(x+3,y+8,W-6,9,k,ink,2);w4Text(P,x+3,y+H-8,'OCT',ink);}
    else if(kind==='help'){const big=(xx,yy,str,col)=>{for(const ch of str){const gl=W4F[ch];for(let r=0;r<5;r++)for(let c=0;c<gl[r].length;c++)if(gl[r][c]==='#')P(xx+c*2,yy+r*2,2,2,col);xx+=gl[0].length*2+1;}};
      big(x+2,y+4,'HELP',A[3]);w4Text(P,w4Text(P,x+3,y+18,'AGE',ink)+1,y+18,AG,ink);lines(x+3,y+25,W-6,2,k,ink,3);}
    else {P(x+2,y+3,W-4,1,'#a84040');lines(x+3,y+6,W-6,3,k,ink,3);}
    if(age<.55){const cx=x+W-1,cy=y+H-1;for(let i=0;i<4;i++){P(cx-i,cy-3+i,1,4-i,A[1]);}P(cx-4,cy,4,1,A[2]);g.globalAlpha=.5;P(cx-3,cy+1,4,1,'#322125');g.globalAlpha=1;}
    if(age<.4){for(let i=0;i<2+(k%2);i++){const fx=x+3+Math.floor(w4Hash(k,i+40)*(W-8)),fy=y+3+Math.floor(w4Hash(k+3,i)*(H-8));P(fx,fy,2,1,A[1]);P(fx,fy+1,1,1,A[1]);}}
    return [W,H];}
  function pin(x,y,c){P(x+1,y+1,2,2,'#2a1c14');P(x,y,2,2,c[0]);P(x,y,1,1,c[1]);}
  const PINS=[['#b8302a','#e8786a'],['#3a5a9a','#8aa6d8'],['#c8a030','#f0d878'],['#4a7a44','#94c088']];
  order.forEach((i,j)=>{const [x,y]=SLOTS[i];const age=.85*j/N;const [w]=poster(x,y,age,i,false);pin(x+(w>>1)-1,y+1,PINS[i%4]);});
  // the store's LOST poster in the corner (the one you see from the floor), its face scratched out from inside the glass it hung in
  {Object.assign(W4F,{L:['#..','#..','#..','#..','###'],A:['.#.','#.#','###','#.#','#.#'],E:['###','#..','##.','#..','###'],'9':['###','#.#','###','..#','###']});
   const x=131,y=63,W=29,H=36;g.globalAlpha=.45;P(x+2,y+H,W-1,2,'#322125');P(x+W,y+2,2,H,'#322125');g.globalAlpha=1;
   P(x,y,W,H,'#a09474');P(x+1,y+1,W-2,H-2,'#e6dcc0');P(x+W-2,y+1,1,H-2,'#d0c4a4');w4Text(P,x+8,y+3,'LOST','#3a2e26');
   const px=x+7,py=y+10;P(px-1,py-1,16,15,'#9a9080');P(px,py,14,13,'#6e6e74');P(px,py+9,14,4,'#626268');   /* the photo box, flat grey */
   for(const [sx0,sy0,len] of [[2,1,9],[5,0,8],[1,5,7]]){for(let i=0;i<len;i++){P(px+sx0+i,py+sy0+i,2,1,'#a8a6a4');P(px+sx0+i,py+sy0+i+1,1,1,'#8a8a8e');}}   /* scratched out in three strokes, to the card */
   w4Text(P,x+7,y+H-9,'AGE 9','#3a2e26');P(x+13,y+1,3,2,'#c8c0a8');}
  // last year's: whole, on top, middle left
  poster(48,42,.97,12,false);pin(62,43,PINS[0]);
  // this year's: a clean blank sheet, taped at the top, the tape for the bottom already stuck on and folded back, waiting
  const bx=104,by=34;poster(bx,by,1,0,true);
  const tape=(x,y,w,h)=>{P(x,y,w,h,'#d8d0a8');P(x,y,w,1,'#ece6c8');P(x,y+h-1,w,1,'#b8b088');};
  tape(bx-2,by-2,9,4);tape(bx+23,by-2,9,4);tape(bx+1,by+33,7,3);tape(bx+22,by+33,7,3);
},null);}

// ---- Agnes's door: past her, down the hall, Ruth's door stands open and her room is kept the way it was. The bed is made,
// the doll sits on the pillow, the calendar on the wall is crossed off day by day into October and then stops.
Object.assign(W4F,{E:['###','#..','##.','#..','###'],R:['##.','#.#','##.','#.#','#.#'],B:['##.','#.#','##.','#.#','##.']});
function w4Door(){return st37Cv(176,112,(P,g)=>{
  // the hall: faded striped paper in the dim, a skirting board, the runner on the boards
  P(0,0,176,112,'#3e352e');for(let x=0;x<176;x+=6){P(x,0,2,98,'#463c34');P(x+3,0,1,98,'#362e28');}
  P(0,96,176,3,'#2a221c');P(0,99,176,13,'#4a3626');for(let y=101;y<112;y+=3)P(0,y,176,1,'#3e2c1e');
  // the doorway: inside it the room, lit by its own window
  const DX0=50,DX1=126,DY0=8,DY1=106;   // opening
  const BW=78;   // back wall bottom (the floor line)
  // back wall: old paper gone the colour of weak tea, a shade toward the corners; its sprigs in loose irregular clusters
  P(DX0,DY0,DX1-DX0,BW-DY0,'#a8967c');P(DX0,DY0,4,BW-DY0,'#988670');P(DX1-4,DY0,4,BW-DY0,'#988670');P(DX0,DY0,DX1-DX0,3,'#988670');
  for(let i=0;i<70;i++){const x=DX0+3+Math.floor(w4Hash(i,51)*(DX1-DX0-6)),y=DY0+5+Math.floor(w4Hash(i,53)*(BW-DY0-12)),v=i%4;
    if(v===0){P(x,y,1,2,'#8a7864');P(x+1,y,1,1,'#946c68');}else if(v===1){P(x,y,2,1,'#8a7864');P(x+1,y+1,1,1,'#946c68');}else if(v===2){P(x,y,1,1,'#946c68');P(x+1,y+1,1,1,'#8a7864');P(x-1,y+1,1,1,'#8a7864');}else P(x,y,1,1,'#8a7864');}
  P(DX0,BW-3,DX1-DX0,3,'#b8b0a2');P(DX0,BW-1,DX1-DX0,1,'#8a7e6c');   // skirting
  // the floor of the room: boards running away from you, lit pale where the window falls
  for(let y=BW;y<DY1;y++){const t=(y-BW)/(DY1-BW);P(DX0,y,DX1-DX0,1,t<.5?'#9a7048':'#8a6240');}
  for(let i=-4;i<=4;i++){const xa=88+i*6,xb=88+i*13;for(let y=BW;y<DY1;y++){const x=Math.round(xa+(xb-xa)*(y-BW)/(DY1-BW));if(x>DX0&&x<DX1)P(x,y,1,1,'#74502e');}}
  g.globalAlpha=.3;for(let y=BW+2;y<BW+20;y++){if(y===BW+10||y===BW+11)continue;const x0=58+(y-BW)*1.2,w=17;P(x0,y,7,1,'#e8f0f0');P(x0+9,y,w-9,1,'#e8f0f0');}g.globalAlpha=1;   /* the window's light on the boards, its glazing bars dark across it */   // the window's light on the boards
  // the rag rug
  for(let y=0;y<9;y++){const hw=Math.round(17*Math.sqrt(1-((y-4)/4.6)**2));const c=['#8a5a5a','#a88a6a','#6a7a8a','#a07060'][y%4];P(84-hw,92+y,hw*2,1,c);}
  P(70,96,1,1,'#5a3a2a');
  // the window (left), net curtains tied back
  const WX=56,WY=18;P(WX-1,WY-1,18,26,'#f0ece0');P(WX,WY,16,24,'#bcd0dc');P(WX,WY+12,16,12,'#c8d8d8');P(WX+7,WY,2,24,'#f0ece0');P(WX,WY+11,16,2,'#f0ece0');
  P(WX+1,WY+18,14,6,'#9ab08a');P(WX+1,WY+20,6,4,'#8aa078');   // a hedge outside
  for(const [cx,dir] of [[WX-3,1],[WX+15,-1]]){for(let y=0;y<28;y++){const w=y<16?4:Math.max(2,4-((y-16)>>2));P(cx+(dir<0?4-w:0),WY-3+y,w,1,y%5===0?'#e0dcd0':'#f4f0e6');}P(cx+1,WY+12,3,2,'#c08a8a');}   // curtains and their ties
  P(WX-4,WY-4,24,2,'#b8a888');   // the curtain rail
  // the calendar: a picture of an autumn tree, OCT, the days crossed off up to the 11th and then nothing
  const CX=73,CY=10,CW=31,CH=47;P(CX+1,CY+1,CW,CH,'#a89a74');P(CX,CY,CW,CH,'#ece2c6');P(CX,CY,CW,1,'#f6f0de');P(CX+CW-1,CY,1,CH,'#d0c4a4');P(CX,CY+CH-1,CW,1,'#d0c4a4');
  P(CX+14,CY-3,3,3,'#5a5048');P(CX+15,CY-2,1,1,'#8a8070');   /* the nail */
  P(CX+2,CY+2,CW-4,10,'#a8c0cc');P(CX+2,CY+9,CW-4,3,'#8a9a5a');P(CX+14,CY+6,2,4,'#5a3a24');   /* the picture: sky, field, a trunk */
  for(const [x,y,w,c] of [[CX+11,CY+2,8,'#e8a040'],[CX+9,CY+3,12,'#c86a2a'],[CX+8,CY+4,14,'#d88a34'],[CX+9,CY+6,12,'#b85a24']])P(x,y,w,2,c);
  {const big=(x,y,s,col)=>{for(const ch of s){const gl=W4F[ch];for(let r=0;r<5;r++)for(let c=0;c<gl[r].length;c++)if(gl[r][c]==='#')P(x+c*2,y+r*2,2,2,col);x+=gl[0].length*2+2;}};big(CX+5,CY+14,'OCT','#8a2a22');}
  const GX=CX+2,GY=CY+27;for(let d=0;d<31;d++){const c=(d+3)%7,r=Math.floor((d+3)/7);const x=GX+c*4,y=GY+r*2;if(r>4)continue;}
  for(let d=0;d<31;d++){const c=(d+3)%7,r=Math.floor((d+3)/7);const x=GX+c*4,y=CY+26+r*4;if(y+3>CY+CH-1)continue;P(x,y,3,3,'#dcd0b0');
    if(d<11){P(x,y,1,1,'#a83030');P(x+1,y+1,1,1,'#a83030');P(x+2,y+2,1,1,'#a83030');P(x+2,y,1,1,'#a83030');P(x,y+2,1,1,'#a83030');}}
  // the bed (right): white headboard against the wall, the quilt she made, the pillow, the doll sitting up
  const HX=104,HY=46;P(HX,HY,28,4,'#ccc2b2');P(HX+1,HY-2,26,2,'#ccc2b2');P(HX+4,HY-3,20,1,'#ccc2b2');P(HX,HY+4,28,22,'#b8ae9e');
  for(let x=HX+3;x<HX+28;x+=5)P(x,HY+5,2,20,'#a89e8e');P(HX,HY,1,26,'#948a7c');
  const QY=HY+16;   // quilt top surface, then its front edge hanging down
  const Q=['#9e7072','#74886a','#b4a68e','#707c98','#a28256'];
  for(let y=QY;y<QY+16;y++)for(let x=HX-6+((QY+16-y)>>2);x<DX1;x++){const qx=Math.floor((x-HX+12)/5),qy=Math.floor((y-QY)/4);P(x,y,1,1,Q[(qx+qy*2)%5]);}
  for(let y=QY+16;y<QY+25;y++)for(let x=HX-6;x<DX1;x++){const qx=Math.floor((x-HX+12)/5);P(x,y,1,1,['#7e5658','#566a50','#948670','#545e7a','#84663e'][(qx+1)%5]);}
  P(HX-6,QY+16,DX1-HX+6,1,'#cec2ac');P(HX-6,QY+25,DX1-HX+6,1,'#5a4a3a');   // the turned edge, the shadow under
  P(HX+3,HY+8,22,8,'#d8cfc0');P(HX+3,HY+14,22,2,'#b8ae9e');P(HX+4,HY+8,20,1,'#e8e0d2');   // the pillow
  // her cloth rabbit, sitting slumped against the pillow where she left it: long ears, one flopped, a button eye
  const RX=HX+11,RY=HY+4,FU='#9a7a64',FL='#b89a80',FD='#6e5444';
  P(RX,RY+8,10,9,FU);P(RX+1,RY+9,4,7,FL);P(RX+9,RY+9,1,8,FD);P(RX,RY+16,10,1,FD);   /* body, its lit side, its shade */
  P(RX+1,RY+2,8,7,FU);P(RX+2,RY+3,4,4,FL);P(RX+8,RY+3,1,6,FD);P(RX+3,RY+5,1,1,'#1e1618');P(RX+6,RY+5,1,1,'#1e1618');P(RX+4,RY+7,2,1,'#c07878');   /* head: two button eyes, a stitched nose */
  P(RX+2,RY-5,2,7,FU);P(RX+2,RY-4,1,5,'#d8a8a0');P(RX+6,RY-1,6,2,FU);P(RX+11,RY,2,4,FU);P(RX+7,RY-1,4,1,'#d8a8a0');   /* one ear up, one flopped over to the side */
  P(RX-2,RY+10,3,3,FU);P(RX+9,RY+10,3,3,FU);P(RX+1,RY+15,3,2,FL);P(RX+6,RY+15,3,2,FL);   /* paws, feet */
  for(const sx_ of [92,99]){P(sx_,99,6,3,'#5a2a24');P(sx_+1,98,4,1,'#3a1a16');P(sx_+1,99,3,1,'#24120e');P(sx_+4,100,2,1,'#8a4a3a');P(sx_,101,6,1,'#7a3a30');P(sx_,102,6,1,'#22140e');P(sx_+2,98,1,2,'#c8a050');}   /* small strapped shoes, buckles lit */
  // the door, swung in against the left wall of the room, its edge lit
  P(DX0,DY0,5,DY1-DY0,'#6e4a2e');P(DX0+5,DY0,1,DY1-DY0,'#9a6e44');
  // the frame of the doorway: painted trim, lit left, shade right, its shadow on the hall wall
  P(DX0-6,DY0-6,6,DY1-DY0+6,'#c8c0b0');P(DX1,DY0-6,6,DY1-DY0+6,'#a8a090');P(DX0-6,DY0-6,DX1-DX0+12,6,'#bcb4a4');
  P(DX0-6,DY0-6,1,DY1-DY0+6,'#e0d8c8');P(DX0-6,DY0-6,DX1-DX0+12,1,'#e0d8c8');P(DX1+5,DY0-6,1,DY1-DY0+6,'#7a7468');P(DX0-1,DY0-1,1,DY1-DY0+1,'#8a8478');
  g.globalAlpha=.5;P(DX1+6,DY0-4,3,DY1-DY0+4,'#1e1814');g.globalAlpha=1;
  // the room's light spilling out onto the hall boards
  g.globalAlpha=.22;for(let y=DY1;y<112;y++){const s=(y-DY1);P(DX0-s,y,DX1-DX0+s*2,1,'#ffe8b0');}g.globalAlpha=1;
},null);}

// ---- the cabin window, your first night: the field and the scarecrow under a thin moon, and across the valley the town's
// lit windows, which go out one at a time (the close-up's fx lays the dark copy over each in turn; the church's goes last)
function w4Night(allDark){const wins=[];const c=st37Cv(176,112,(P,g)=>{
  // the log wall round the window, barely lit from the room behind you
  P(0,0,176,112,'#1e140e');for(let y=0;y<112;y+=8){P(0,y,176,1,'#120c08');P(0,y+1,176,1,'#2a1c12');}
  const WX0=22,WX1=154,WY0=8,WY1=98;   // the glass
  // sky: deep blue to a lighter band over the hills; a thin moon; a few stars, placed, not sprinkled
  {const SK=['#111828','#131b2e','#151e33','#172138','#1a253e','#1d2944','#212e4a'];for(let y=WY0;y<WY1;y++){const t=Math.min(SK.length-1,Math.floor((y-WY0+((y*7)%3))/6.5));P(WX0,y,WX1-WX0,1,SK[t]);}}
  for(const [x,y] of [[36,16],[61,12],[79,22],[117,14],[140,24],[49,30],[104,27]])P(x,y,1,1,'#c8d0e0');P(131,13,1,1,'#e8ecf4');
  P(134,16,4,1,'#e8e4c8');P(136,17,3,1,'#e8e4c8');P(137,18,3,2,'#e8e4c8');P(136,20,3,1,'#e8e4c8');P(134,21,4,1,'#e8e4c8');   /* the moon, a sliver */
  // the far hills
  for(let x=WX0;x<WX1;x++){const h=Math.round(46-6*Math.sin((x-WX0)/22)-3*Math.sin((x-WX0)/9+1));P(x,h,1,60-h,'#141c2a');P(x,h,1,1,'#26324a');}
  // the town across the valley: roofs, the church with its steeple, lit windows
  // each house its own shape: gables, a hip roof, a barn's gambrel, a flat-topped store, a two-storey house; chimneys on some
  const HS=[[33,12,58,'gable',1,1],[47,9,57,'hip',1,0],[58,16,55,'gambrel',1,0],[86,10,57,'gable',1,1],[98,13,53,'two',2,1],[113,14,58,'flat',1,0],[129,10,56,'gable',1,0],[141,9,58,'hip',1,1]];
  const WALL='#182030',WEDGE='#222c40',ROOF='#101622',RLIT='#3a4866',RDIM='#2a3650';
  for(const [x,w,y,t,st,ch] of HS){P(x,y,w,64-y,WALL);P(x+w-1,y,1,64-y,WEDGE);
    if(t==='gable'||t==='two'){const hh=Math.ceil(w/2.4);for(let i=0;i<w;i++){const ry=Math.round(y-Math.min(i,w-1-i)*hh/(w/2));P(x+i,ry,1,y-ry+1,ROOF);P(x+i,ry,1,1,i>=w/2?RLIT:RDIM);}}
    else if(t==='hip'){for(let r=0;r<4;r++){P(x+r,y-r,w-r*2,1,r===3?RLIT:ROOF);}P(x+w-4,y-3,1,4,RDIM);}
    else if(t==='gambrel'){for(let i=0;i<w;i++){const d=Math.min(i,w-1-i),ry=d<4?y-d*2:y-8-Math.floor((d-4)/2);P(x+i,ry,1,y-ry+1,ROOF);P(x+i,ry,1,1,i>=w/2?RLIT:RDIM);}}
    else if(t==='flat'){P(x-1,y-2,w+2,2,ROOF);P(x-1,y-2,w+2,1,RDIM);P(x+2,y+1,w-4,1,RDIM);}
    if(ch){const cx=x+Math.floor(w*.7);P(cx,y-7,2,5,ROOF);P(cx+1,y-7,1,5,RDIM);}}
  const CHX=74,CHY=50;P(CHX,CHY,10,14,'#141c2a');P(CHX+9,CHY,1,14,'#2a3650');P(CHX+3,CHY-14,4,14,'#101622');P(CHX+6,CHY-14,1,14,'#2a3650');P(CHX+4,CHY-20,2,6,'#101622');P(CHX+5,CHY-20,1,6,'#3a4866');P(CHX+4,CHY-23,2,3,'#101622');P(CHX+3,CHY-21,4,1,'#101622');   /* the church and its steeple, a cross on top */
  P(CHX+4,CHY-9,2,3,'#1a2234');   /* the belfry opening */
  P(WX0,64,WX1-WX0,3,'#0e1420');   /* the street line */
  const W=[[36,60],[41,60],[50,60],[62,60],[69,59],[89,60],[93,60],[101,56],[106,56],[101,60],[116,60],[122,60],[132,60],[144,60]];
  W.forEach(([x,y],i)=>wins.push([x,y,3,3]));wins.push([CHX+4,CHY+3,2,5]);   /* the church window last */
  for(const [x,y,w,h] of wins){if(allDark){P(x,y,w,h,'#1a2030');continue;}
    g.globalAlpha=.28;P(x-1,y-1,w+2,h+2,'#d8a048');g.globalAlpha=1;P(x,y,w,h,'#f0c868');P(x,y,w,1,'#fae8a8');P(x,y+h-1,w,1,'#d89a40');}
  // the near field: ploughed rows running away toward the town (earth, not water), each ridge catching the moon on its right
  // side, stubble standing in them; lighter round the scarecrow's post so the post stands against it
  P(WX0,66,WX1-WX0,WY1-66,'#16150f');
  P(WX0,66,WX1-WX0,5,'#13130e');for(let r=-11;r<=11;r++){const xt=88+r*5;for(let y=71;y<WY1;y++){const t=(y-66)/(WY1-66),x=Math.round(xt+r*t*t*26+r*t*10);if(x<WX0||x>=WX1)continue;P(x,y,1,1,'#262a26');if(t>.25&&x+1<WX1)P(x+1,y,1,1,'#30363a');}}
  for(let i=0;i<40;i++){const t=.3+w4Hash(i,61)*.7,r=Math.floor(w4Hash(i,63)*22)-11,y=Math.round(66+t*(WY1-66)),x=Math.round(88+r*5+r*t*t*26+r*t*10);if(x<WX0+1||x>=WX1-1||y>=WY1-1)continue;P(x,y-1-(t>.7?1:0),1,1+(t>.7?1:0),'#3c4038');}
  for(let x=WX0+4;x<WX1;x+=14){P(x,74,2,9,'#0a0e14');P(x+1,74,1,9,'#26303c');}P(WX0,76,WX1-WX0,1,'#0a0e14');P(WX0,75,WX1-WX0,1,'#202a36');
  // the scarecrow on its post, a silhouette with the moon on its right edge: a wide-brimmed hat, a sack head tipped to one side,
  // a coat with a ragged hem, straw hanging from both cuffs
  {const K='#080b10',R='#2c3850',X=58;
   P(X-1,86,2,12,K);P(X-12,76,25,2,K);   /* the post and the crossbar */
   P(X-4,77,9,10,K);P(X-5,84,11,2,K);P(X-5,86,2,1,K);P(X-1,86,2,2,K);P(X+3,86,2,1,K);   /* the coat, its ragged hem */
   P(X-11,75,8,3,K);P(X+4,75,8,3,K);   /* the sleeves along the bar */
   for(const [x,l] of [[X-12,4],[X-10,3],[X-11,2],[X+10,3],[X+12,4],[X+11,2]])P(x,78,1,l,K);   /* straw hanging from the cuffs */
   P(X-2,69,6,7,K);P(X-3,70,1,5,K);P(X+3,75,1,1,K);   /* the sack head, tipped */
   P(X-6,68,13,2,K);P(X-3,64,7,4,K);P(X-2,63,5,1,K);   /* the hat: a wide brim, the crown */
   P(X+4,64,1,4,R);P(X+7,68,1,1,R);P(X+4,69,1,6,R);P(X+5,77,1,9,R);P(X+12,76,1,1,R);P(X+1,87,1,9,R);}
  // the frame: sash and mullions, lit a little on the room side
  const F='#3a2618',FL='#5a3c24',FD='#22160c';
  P(WX0-6,WY0-6,WX1-WX0+12,6,F);P(WX0-6,WY1,WX1-WX0+12,8,F);P(WX0-6,WY0,6,WY1-WY0,F);P(WX1,WY0,6,WY1-WY0,F);
  P(WX0-6,WY0-6,WX1-WX0+12,1,FL);P(WX0-6,WY1,WX1-WX0+12,1,FL);P(WX0-1,WY0,1,WY1-WY0,FD);P(WX1,WY0,1,WY1-WY0,FL);
  P(87,WY0,3,WY1-WY0,F);P(87,WY0,1,WY1-WY0,FL);P(WX0,30,WX1-WX0,3,F);P(WX0,30,WX1-WX0,1,FL);P(WX0,32,WX1-WX0,1,FD);
  P(WX0-10,WY1+8,WX1-WX0+20,4,'#4a3020');P(WX0-10,WY1+8,WX1-WX0+20,1,'#6a4630');   /* the sill */
});c.w4wins=wins;return c;}

// ---- Grandpa's album (Chapter Two): six photographs of places with nobody in them, in photo corners on a black album page.
// Each is where one page of his diary lies: his own fence where it meets the road, the town hall clock, the churchyard wall,
// the crossroads, a row of corn, the scarecrow's post with nothing on it.
function w4Album(){return st37Cv(176,112,(P,g)=>{
  P(0,0,176,112,'#16181a');for(let y=0;y<112;y+=2)P(0,y,176,1,'#191b1c');   /* the black album card */
  P(0,0,9,112,'#2a2320');P(8,0,1,112,'#0e0c0c');for(let y=8;y<112;y+=24){P(3,y,3,3,'#0e0c0c');P(4,y+1,1,1,'#4a3e36');}   /* the spine, its cord holes */
  const S5=['#2a2622','#4a443c','#6e665a','#948a78','#b8ae98','#d4cab2'];
  const SLOT=[[14,10],[69,10],[124,10],[14,61],[69,61],[124,61]];
  const scene=[
    (X,Y)=>{ /* his fence where it meets the road: rails running off to the right, a hay bale against them, the road */
      P(X,Y,44,13,S5[4]);P(X,Y+13,44,10,S5[2]);P(X,Y+23,44,7,S5[3]);P(X,Y+23,44,1,S5[4]);
      for(let i=0;i<5;i++){const px=X+3+i*9,h=13-i*2;P(px,Y+22-h,2,h+1,S5[0]);P(px,Y+22-h,1,h+1,S5[1]);}
      for(let i=0;i<40;i++){const x=X+3+i,y1=Y+12+Math.round(i*.12),y2=Y+16+Math.round(i*.08);if(x<X+44){P(x,y1,1,1,S5[1]);P(x,y2,1,1,S5[1]);}}
      P(X+24,Y+16,11,7,S5[3]);P(X+24,Y+16,11,1,S5[4]);P(X+25,Y+18,9,1,S5[2]);P(X+25,Y+20,9,1,S5[2]);P(X+24,Y+23,11,1,S5[0]);},
    (X,Y)=>{ /* the town hall: a gable front, the clock in it at quarter to nine, two dark windows */
      P(X,Y,44,30,S5[4]);for(let i=0;i<22;i++){P(X+22-i,Y+4+Math.round(i*.55),i*2,1,S5[2]);}P(X+3,Y+16,38,14,S5[2]);P(X+3,Y+16,38,1,S5[3]);
      const cx=X+22,cy=Y+12;for(let a=0;a<24;a++){const t=a/24*6.283;P(cx+Math.round(Math.cos(t)*5),cy+Math.round(Math.sin(t)*5),1,1,S5[0]);}
      for(let r=0;r<4;r++)for(let c=-4;c<=4;c++)if(c*c+r*r<17){P(cx+c,cy+r,1,1,S5[5]);P(cx+c,cy-r,1,1,S5[5]);}
      P(cx,cy-4,1,4,S5[0]);P(cx-3,cy,3,1,S5[0]);P(cx,cy,1,1,S5[0]);   /* quarter to nine */
      P(X+8,Y+20,6,8,S5[0]);P(X+30,Y+20,6,8,S5[0]);P(X+19,Y+21,6,9,S5[1]);P(X,Y+29,44,1,S5[1]);},
    (X,Y)=>{ /* the churchyard wall: dressed stones in courses, a pine behind, the tops of two graves showing over it */
      P(X,Y,44,30,S5[4]);for(let t=0;t<3;t++)for(let r=0;r<7;r++){const w=1+r*2-t;P(X+34-(w>>1),Y+1+t*5+r,w,1,r===6?S5[0]:S5[1]);}P(X+33,Y+17,2,3,S5[0]);
      P(X+6,Y+11,6,8,S5[3]);P(X+7,Y+10,4,1,S5[3]);P(X+15,Y+13,5,6,S5[3]);P(X+16,Y+12,3,1,S5[3]);P(X+11,Y+11,1,8,S5[2]);
      P(X,Y+18,44,12,S5[2]);for(let r=0;r<3;r++){P(X,Y+18+r*4,44,1,S5[1]);for(let c=(r%2)*4;c<44;c+=8)P(X+c,Y+18+r*4,1,4,S5[1]);}P(X,Y+18,44,1,S5[3]);},
    (X,Y)=>{ /* the crossroads: two roads crossing, a lamp post on the corner, hedges, a signpost with its boards blank */
      P(X,Y,44,10,S5[4]);P(X,Y+10,44,20,S5[2]);P(X,Y+10,44,3,S5[1]);
      for(let y=0;y<17;y++){const w=4+y*2;P(X+22-w/2,Y+13+y,w,1,S5[3]);}P(X,Y+19,44,4,S5[3]);
      P(X+31,Y+3,2,17,S5[0]);P(X+29,Y+2,6,3,S5[1]);P(X+30,Y+3,4,1,S5[5]);   /* the lamp */
      P(X+9,Y+8,1,12,S5[0]);P(X+5,Y+8,9,2,S5[3]);P(X+5,Y+8,9,1,S5[4]);P(X+8,Y+11,7,2,S5[3]);   /* the signpost, blank boards */
      P(X,Y+12,8,6,S5[1]);P(X+36,Y+12,8,6,S5[1]);},
    (X,Y)=>{ /* a row of corn, taller than a man, running away */
      P(X,Y,44,8,S5[4]);P(X,Y+8,44,22,S5[1]);
      for(let i=0;i<9;i++){const x=X+2+i*5,h=20-Math.abs(i-4)*1;P(x,Y+28-h,1,h,S5[3]);P(x-1,Y+30-h,1,2,S5[2]);P(x+1,Y+28-h+4,2,1,S5[3]);P(x-2,Y+28-h+8,2,1,S5[3]);P(x+1,Y+28-h+12,2,1,S5[2]);}
      for(let y=Y+22;y<Y+30;y++)P(X+20-(y-Y-22),y,(y-Y-22)*2+4,1,S5[2]);},
    (X,Y)=>{ /* the scarecrow's post in the field, its crossbar empty; the cabin far off */
      P(X,Y,44,15,S5[4]);P(X,Y+15,44,15,S5[2]);for(let r=0;r<4;r++)P(X,Y+18+r*3,44,1,S5[1]);P(X,Y+15,44,1,S5[3]);
      P(X+33,Y+10,7,5,S5[1]);for(let i=0;i<4;i++)P(X+33+i,Y+10-i,7-i*2,1,S5[1]);P(X+35,Y+12,2,3,S5[0]);
      P(X+16,Y+5,2,23,S5[0]);P(X+17,Y+5,1,23,S5[1]);P(X+5,Y+10,24,2,S5[0]);P(X+13,Y+28,10,1,S5[1]);   /* the post and its bar */
      /* an empty shirt hung on it: sleeves along the bar with their cuffs hanging, the body hanging limp under it, a ragged hem */
      P(X+6,Y+10,22,3,S5[3]);P(X+6,Y+10,22,1,S5[4]);P(X+5,Y+12,3,4,S5[3]);P(X+5,Y+16,1,1,S5[3]);P(X+7,Y+16,1,1,S5[3]);P(X+26,Y+12,3,4,S5[2]);P(X+26,Y+16,1,1,S5[2]);P(X+28,Y+16,1,1,S5[2]);
      P(X+12,Y+12,11,8,S5[3]);P(X+13,Y+20,9,2,S5[3]);P(X+19,Y+12,4,10,S5[2]);P(X+13,Y+22,2,1,S5[3]);P(X+17,Y+22,2,1,S5[2]);P(X+20,Y+22,2,1,S5[2]);
      P(X+16,Y+12,1,3,S5[1]);P(X+15,Y+12,1,1,S5[1]);P(X+17,Y+12,1,1,S5[1]);P(X+16,Y+16,1,1,S5[1]);P(X+16,Y+18,1,1,S5[1]);   /* the open collar, two buttons */
      /* the sack at the top, empty and slumped to one side, tied off at the neck */
      P(X+14,Y+3,6,6,S5[3]);P(X+13,Y+5,1,3,S5[3]);P(X+20,Y+4,2,3,S5[3]);P(X+15,Y+2,3,1,S5[3]);P(X+18,Y+4,3,4,S5[2]);P(X+14,Y+9,6,1,S5[1]);
    }];
  SLOT.forEach(([x,y],i)=>{const tilt=[0,1,-1,0,1,0][i];
    g.globalAlpha=.5;P(x+2,y+2,48,36,'#050606');g.globalAlpha=1;
    P(x,y,48,36,'#cfc6b0');P(x+1,y+1,46,34,'#e2d9c2');scene[i](x+2,y+2);P(x+2,y+32,44,2,'#e2d9c2');
    for(const [cx,cy,dx,dy] of [[x-2,y-2,1,1],[x+48,y-2,-1,1],[x-2,y+36,1,-1],[x+48,y+36,-1,-1]]){for(let k=0;k<5;k++)P(cx+(dx>0?0:-k),cy+(dy>0?k:-k),k+1,1,'#2e2c28');for(let k=0;k<5;k++)P(cx+(dx>0?0:-k),cy+(dy>0?k:-k),1,1,'#4a4640');}
    if(tilt)P(x+46,y+1,1,1,'#b8ae98');});
},null);}

// ---- June's mail (Chapter Three): an envelope on the post office counter, typed THE TITHE, HOLLOW ACRE; a stamp with a wheat
// sheaf, a postmark ring over it; no return address. An object only.
Object.assign(W4F,{W:['#...#','#...#','#.#.#','##.##','#...#'],K:['#..#','#.#.','##..','#.#.','#..#'],D:['##.','#.#','#.#','#.#','##.']});
function w4Mail(){return st37Cv(176,112,(P,g)=>{
  for(let y=0;y<112;y++){const r=Math.floor(y/11),c=y%11;P(0,y,176,1,c===0?'#2a1a10':c===1?'#7a5032':r%2?'#5e3c24':'#66422a');}   /* the counter top */
  for(let r=0;r<11;r++){const x=(r*61)%150+12;P(x,r*11+1,1,10,'#4a2e1a');}
  const EX=26,EY=22,EW=124,EH=70;g.globalAlpha=.5;P(EX+3,EY+EH,EW-2,3,'#1a0e08');P(EX+EW,EY+3,3,EH,'#1a0e08');g.globalAlpha=1;
  P(EX,EY,EW,EH,'#b8ac90');P(EX+1,EY+1,EW-2,EH-2,'#e4dac2');P(EX+1,EY+EH-4,EW-2,3,'#d0c6ac');P(EX+EW-3,EY+1,2,EH-2,'#d0c6ac');P(EX+1,EY+1,EW-2,1,'#f2ead6');
  for(let i=0;i<20;i++){P(EX+2+i,EY+EH-2-Math.floor(i/3),1,1,'#d0c6ac');}   /* a soft crease across the corner */
  // the stamp: a perforated edge, a wheat sheaf engraved in dull red, and the postmark ring and cancel waves over its edge
  const SX=EX+EW-24,SY=EY+5;P(SX,SY,18,21,'#ece4d0');for(let i=0;i<18;i+=2){P(SX+i,SY,1,1,'#e4dac2');P(SX+i,SY+20,1,1,'#e4dac2');}for(let i=0;i<21;i+=2){P(SX,SY+i,1,1,'#e4dac2');P(SX+17,SY+i,1,1,'#e4dac2');}
  P(SX+2,SY+2,14,17,'#a8584a');P(SX+3,SY+3,12,15,'#c4806e');
  {const K='#7a3028';for(const [ex,ey] of [[5,4],[8,3],[11,4]]){P(SX+ex,SY+ey,2,4,K);P(SX+ex+1,SY+ey-1,1,1,K);}   /* three ears of grain */
   for(const [x0,x1] of [[6,8],[9,9],[12,10]])for(let i=0;i<5;i++)P(SX+Math.round(x0+(x1-x0)*i/4),SY+8+i,1,1,K);P(SX+7,SY+12,5,1,K);   /* stalks drawn to a tie */
   for(const [x1] of [[6],[9],[12]])for(let i=0;i<4;i++)P(SX+Math.round(9+(x1-9)*i/3),SY+13+i,1,1,K);}   /* splayed below */
  const PX=SX-6,PY=SY+12;for(let a=0;a<40;a++){const t=a/40*6.283;P(PX+Math.round(Math.cos(t)*9),PY+Math.round(Math.sin(t)*9),1,1,'#4a4250');}
  for(let k=0;k<3;k++)for(let x=0;x<20;x++)P(PX+10+x,PY-3+k*3+Math.round(Math.sin(x/2.5)),1,1,'#4a4250');
  P(PX-5,PY-1,10,1,'#4a4250');P(PX-4,PY+2,8,1,'#4a4250');   /* the ring's town and date, too smudged to read */
  // the address, typed: big THE TITHE, then HOLLOW ACRE and MARROW HOLLOW
  const ink='#2a2228';const big=(x,y,s)=>{for(const ch of s){const gl=W4F[ch];if(!gl){x+=6;continue;}for(let r=0;r<5;r++)for(let c=0;c<gl[r].length;c++)if(gl[r][c]==='#')P(x+c*2,y+r*2,2,2,ink);x+=gl[0].length*2+2;}};
  big(EX+20,EY+30,'THE TITHE');w4Text(P,EX+20,EY+46,'HOLLOW ACRE',ink);w4Text(P,EX+20,EY+54,'MARROW HOLLOW',ink);
  P(EX+19,EY+42,64,1,'#bcb298');
},null);}

// ---- Dr Ashby's waiting room (Chapter Three): a framed photograph on the wall, the Ashby lumber mill at Charrow, a brass
// plate CHARROW 1909. Buildings, timber and smoke only.
function w4AshbyPhoto(){return st37Cv(176,112,(P,g)=>{
  P(0,0,176,112,'#4a5a52');for(let x=0;x<176;x+=7)P(x,0,1,78,'#46564e');P(0,78,176,4,'#6a5038');P(0,78,176,1,'#8a6c4c');P(0,82,176,30,'#5a4030');for(let x=3;x<176;x+=22)P(x,84,18,24,'#523a2a');   /* painted wall, rail, wainscot */
  const FX=30,FY=8,FW=116,FH=80;g.globalAlpha=.45;P(FX+4,FY+4,FW,FH,'#1a1410');g.globalAlpha=1;
  P(FX,FY,FW,FH,'#3a2616');P(FX,FY,FW,2,'#6a4a2c');P(FX,FY,2,FH,'#5a3e24');P(FX+FW-2,FY,2,FH,'#24160c');P(FX,FY+FH-2,FW,2,'#24160c');   /* the frame */
  P(FX+5,FY+5,FW-10,FH-10,'#d8ceb6');P(FX+5,FY+5,FW-10,1,'#c4baa2');   /* the mount */
  const X=FX+12,Y=FY+11,W=FW-24,H=48,S6=['#2e2822','#4c4238','#6c6052','#8e806c','#b0a28a','#cec2a8'];
  P(X-1,Y-1,W+2,H+2,'#3a3028');P(X,Y,W,H,S6[4]);P(X,Y,W,8,S6[5]);   /* sky */
  for(let i=0;i<W;i++){const h=Math.round(6+3*Math.sin(i/5)+2*Math.sin(i/2.3));P(X+i,Y+18-h,1,h,S6[2]);if(i%4===0)P(X+i,Y+18-h-2,1,2,S6[2]);}   /* pines on the hill behind */
  P(X,Y+18,W,30,S6[3]);P(X,Y+38,W,10,S6[2]);   /* the yard */
  P(X+52,Y+2,6,24,S6[1]);P(X+52,Y+2,2,24,S6[2]);P(X+51,Y+1,8,2,S6[0]);   /* the chimney */
  for(let k=0;k<6;k++){const sx=X+50-k*5,sy=Y-1-k;P(sx,sy,6+k,2,S6[k<3?3:4]);}   /* its smoke, drifting west */
  P(X+8,Y+20,60,18,S6[2]);for(let i=0;i<60;i+=12){for(let j=0;j<6;j++)P(X+8+i+j*2,Y+20-j,2,j+1,S6[1]);P(X+8+i+11,Y+14,1,6,S6[0]);}   /* the long shed, its sawtooth roof */
  P(X+8,Y+20,60,1,S6[3]);for(let i=0;i<5;i++)P(X+14+i*11,Y+29,6,8,S6[0]);   /* its open bays, dark */
  P(X+23,Y+21,28,7,S6[5]);P(X+23,Y+21,28,1,S6[4]);P(X+23,Y+27,28,1,S6[1]);
  w4Text(P,X+27,Y+22,'ASHBY',S6[0]);   /* the sign board */
  for(let r=0;r<3;r++)for(let c=0;c<5-r;c++){const lx=X+72+c*4+r*2,ly=Y+40-r*3;P(lx,ly,4,3,S6[2]);P(lx+1,ly+1,2,1,S6[4]);P(lx,ly+2,4,1,S6[1]);}   /* the log stack, ends to you */
  P(X+2,Y+42,30,2,S6[1]);for(let i=0;i<30;i+=6)P(X+2+i,Y+40,2,2,S6[1]);   /* a rail track out of the yard */
  // the brass plate on the mount
  P(FX+32,FY+FH-16,52,8,'#8a6a2c');P(FX+32,FY+FH-16,52,1,'#c8a456');P(FX+32,FY+FH-9,52,1,'#5a4418');w4Text(P,FX+35,FY+FH-14,'CHARROW 1909','#3a2a10');
},null);}

// ---- Hale's church book (Chapter Three): an open ledger on the lectern, NAME FAMILY YEAR, one line every October back to 1871
// in the same brown ink. Near the end: ABERNATHY 1987, COYLE 1999. The last line is yours: MARSH, the year struck through, and
// beside it in Grandpa's blue-black hand, LATE. Text and ink only.
Object.assign(W4F,{F:['###','#..','##.','#..','#..']});
function w4Book(){return st37Cv(176,112,(P,g)=>{
  P(0,0,176,112,'#2a1c14');for(let y=0;y<112;y+=6)P(0,y,176,1,'#24180f');   /* the lectern's wood in the dim */
  g.globalAlpha=.5;P(10,98,158,6,'#0e0806');g.globalAlpha=1;
  const L=12,R=164,T=8,B=100,M=74;P(L-2,T-2,R-L+4,B-T+4,'#4a2a1c');P(L-2,B,R-L+4,3,'#3a2014');   /* the boards */
  for(const [x0,x1] of [[L,M-1],[M+1,R]]){P(x0,T,x1-x0,B-T,'#ddd0b0');P(x0,T,x1-x0,2,'#cfc2a2');}   /* the two pages */
  P(M-1,T,2,B-T,'#a89a7a');P(M-3,T,2,B-T,'#cfc2a2');P(M+1,T,2,B-T,'#cfc2a2');   /* the gutter */
  for(let i=0;i<6;i++){P(L+1+i,B-1-i,1,1,'#c8bb9b');P(R-2-i,B-1-i,1,1,'#c8bb9b');}   /* thumb-worn lower corners */
  const ink='#6a3a22',inkL='#8a5a3a',rule='#b8a888',old='#9a7a62';
  const stroke=(x,y,ws,col)=>{let xx=x;for(const w of ws){P(xx,y+1,w,1,col);P(xx+1,y,Math.max(1,w-2),1,col);xx+=w+2;}};
  const page=(x0,x1,last)=>{const c1=x0+20,c2=x1-16;   /* columns: name, family to c2, year */
    if(last){w4Text(P,x0,T+4,'NAME',ink);w4Text(P,c1,T+4,'FAMILY',ink);w4Text(P,c2,T+4,'YEAR',ink);}P(x0,T+11,x1-x0,1,ink);   /* the left page carries on from the one before: no heading */P(c1-2,T+3,1,B-T-6,rule);P(c2-2,T+3,1,B-T-6,rule);
    const n=last?8:12;for(let i=0;i<n;i++){const y=T+14+i*6;P(x0,y+4,x1-x0,1,rule);const col=last?ink:(i<5?old:inkL);
      stroke(x0,y+1,[[5,4],[3,6],[6,3],[4,5]][i%4],col);stroke(c1,y+1,[[9],[6,3],[11],[4,5]][i%4],col);stroke(c2,y+1,[[4,6],[5,5],[6,4]][i%3],col);}
    if(!last)return;
    const rows=[T+62,T+70,T+78];for(const y of rows)P(x0,y+6,x1-x0,1,rule);
    stroke(x0,rows[0]+1,[4,6],ink);w4Text(P,c1,rows[0],'ABERNATHY',ink);w4Text(P,c2,rows[0],'1987',ink);
    stroke(x0,rows[1]+1,[6,4],ink);w4Text(P,c1,rows[1],'COYLE',ink);w4Text(P,c2,rows[1],'1999',ink);
    stroke(x0,rows[2]+1,[5,3,4],ink);w4Text(P,c1,rows[2],'MARSH',ink);stroke(c2,rows[2]+1,[6,5],ink);P(c2-1,rows[2]+2,14,1,'#2a1a12');   /* your year, struck through */
    w4Text(P,c2,rows[2]+7,'LATE','#26324a');};   /* and under it, in his ink */
  page(L+3,M-4,false);page(M+4,R-3,true);
},null);}

// ---- Greyfield's intake book (Chapter Three): a page of the ledger on the matron's desk, text only. Columns NAME AGE FROM SENT;
// under SENT, line after line, MARROW HOLLOW; a receipt pinned to the page, stamped M&N R&L CO and signed; and under the last
// year, 1951, in another hand pressed through the paper: IT SENT THEM BACK / IT WANTS ITS OWN.
Object.assign(W4F,{'&':['.#..','#.#.','.#..','#.#.','.#.#'],'5':['###','#..','###','..#','###']});
function w4Intake(){return st37Cv(176,112,(P,g)=>{
  P(0,0,176,112,'#3a2a20');for(let y=0;y<112;y+=5)P(0,y,176,1,'#34251c');   /* the desk */
  g.globalAlpha=.45;P(16,10,150,98,'#120a06');g.globalAlpha=1;
  const X=12,Y=6,W=150,H=98;P(X,Y,W,H,'#cfc4a6');P(X+1,Y+1,W-2,H-2,'#dcd2b6');P(X+1,Y+1,W-2,1,'#e8dfc6');   /* the page */
  const ink='#3e3428',rule='#b8ac8e',faint='#8a7e66';
  const cA=X+40,cF=X+54,cS=X+86;w4Text(P,X+4,Y+4,'NAME',ink);w4Text(P,cA,Y+4,'AGE',ink);w4Text(P,cF,Y+4,'FROM',ink);w4Text(P,cS,Y+4,'SENT',ink);P(X+3,Y+11,W-6,1,ink);
  for(const c of [cA-2,cF-2,cS-2])P(c,Y+3,1,H-8,rule);
  const stroke=(x,y,ws,col)=>{let xx=x;for(const w of ws){P(xx,y+1,w,1,col);P(xx+1,y,Math.max(1,w-2),1,col);xx+=w+2;}};
  for(let i=0;i<9;i++){const y=Y+14+i*7;P(X+3,y+6,W-6,1,rule);stroke(X+4,y+2,[[6,5],[4,7],[7,4],[5,6]][i%4],faint);stroke(cA+1,y+2,[[3]][0],faint);stroke(cF+1,y+2,[[8],[5,4],[9]][i%3],faint);
    w4Text(P,cS,y+1,'MARROW HOLLOW',i%3===2?faint:ink);}
  // a receipt pinned over the right edge of two lines: stamped, signed
  const RX=X+92,RY=Y+22;g.globalAlpha=.4;P(RX+2,RY+2,52,26,'#1a120c');g.globalAlpha=1;P(RX,RY,52,26,'#e8e2cc');P(RX,RY,52,1,'#f2eedc');
  w4Text(P,RX+3,RY+3,'PAID',ink);stroke(RX+3,RY+10,[8,5],faint);stroke(RX+3,RY+14,[5,9],faint);
  P(RX+2,RY+16,48,9,'#a8423a');P(RX+3,RY+17,46,7,'#e8e2cc');w4Text(P,RX+5,RY+18,'M&N R&L CO','#a8423a');   /* the company's stamp */
  P(RX+25,RY-1,2,2,'#6a6a72');P(RX+26,RY+1,1,2,'#4a4a52');   /* the pin */
  // the last year and what was written under it, hard, in another hand
  const LY=Y+80;P(X+3,LY-2,W-6,1,ink);w4Text(P,X+4,LY,'1951',ink);
  const hard='#1e1a1e';w4Text(P,X+26,LY,'IT SENT THEM BACK',hard);w4Text(P,X+26,LY+7,'IT WANTS ITS OWN',hard);
  P(X+25,LY+13,66,1,'#a89c80');   /* the line it pressed into the page under it */
},null);}

// ---- the Tithe House door, close (Chapter Three): weathered planks driven full of nails, a hundred and fifty years of them, rust
// running from every head; one head close in front of the rest, stamped CHARROW / IRONWORKS. Wood and iron only.
function w4Nails(){return st37Cv(176,112,(P,g)=>{
  const PL=['#5a5048','#625850','#564c44','#5e544a','#544a42','#605650','#58504a'];
  for(let i=0;i<8;i++){const x=i*22;P(x,0,22,112,PL[i%PL.length]);P(x,0,1,112,'#3a322c');P(x+1,0,1,112,'#6e645a');
    for(let k=0;k<4;k++){const gx=x+4+((i*7+k*5)%14),gy=(i*29+k*31)%100;P(gx,gy,1,10+(k*3)%8,'#4a423a');}}   /* planks, their grain in a few long lines */
  // nails: rows of heads, every one with its rust run; some only holes where an old one rusted through
  for(let r=0;r<9;r++)for(let c=0;c<15;c++){const x=6+c*11+((r*5)%7),y=6+r*11+((c*3)%5);if(x>106&&x<168&&y>24&&y<88)continue;
    if((r*7+c*3)%11===0){P(x,y,2,2,'#1e1a18');continue;}
    g.globalAlpha=.55;P(x,y+3,1,4+((r+c)%4),'#7a4a2a');g.globalAlpha=1;P(x-1,y,3,3,'#3e3a36');P(x-1,y,2,1,'#6a6660');P(x+1,y+2,1,1,'#2a2624');}
  // the one in front: a big domed head, stamped
  const cx=136,cy=56,R=26;g.globalAlpha=.5;for(let y=-R;y<=R;y++){const w=Math.floor(Math.sqrt(R*R-y*y));P(cx-w+3,cy+y+3,w*2,1,'#1a1410');}g.globalAlpha=1;
  for(let y=-R;y<=R;y++){const w=Math.floor(Math.sqrt(R*R-y*y));P(cx-w,cy+y,w*2,1,'#4e4a46');}
  for(let y=-R+2;y<=R-2;y++){const w=Math.floor(Math.sqrt((R-2)*(R-2)-y*y));P(cx-w,cy+y,w*2,1,y<-8?'#6a6660':y<6?'#5a5652':'#4a4642');}
  for(let a=0;a<180;a++){const t=a/180*6.283;const x=Math.round(cx+Math.cos(t)*(R-1)),y=Math.round(cy+Math.sin(t)*(R-1));P(x,y,1,1,t>3.6&&t<5.6?'#8a867e':'#2e2a28');}   /* the rim, lit at the top left */
  g.globalAlpha=.5;P(cx-2,cy+R,4,10,'#7a4a2a');P(cx-1,cy+R+10,2,6,'#7a4a2a');g.globalAlpha=1;   /* its rust run */
  const stamp=(x,y,s)=>{w4Text(P,x+1,y+1,s,'#8a867e');w4Text(P,x,y,s,'#24201e');};   /* struck letters: dark, a lit lower lip */
  stamp(cx-13,cy-8,'CHARROW');stamp(cx-18,cy+2,'IRONWORKS');
  for(let i=-12;i<=12;i+=3)P(cx+i,cy-12-Math.round(Math.sqrt(Math.max(0,144-i*i))/4),1,1,'#2e2a28');   /* the die's ring, worn */
},null);}

// ---- the album's last sleeve (Chapter Three): behind the card, a photograph. A grown woman in a coat and hat on a station platform
// with her suitcase, her back half to the camera, the night train's lit coach beside her; MARROW HALT on the board; inscribed along
// the border in Grandpa's hand: E. THE LAST TRAIN. SHE MADE IT. An adult, small and far, no face.
Object.assign(W4F,{'.':['.','.','.','.','#']});
function w4Gran(){return st37Cv(176,112,(P,g)=>{
  P(0,0,176,112,'#16181a');for(let y=0;y<112;y+=2)P(0,y,176,1,'#191b1c');P(0,0,9,112,'#2a2320');P(8,0,1,112,'#0e0c0c');   /* the album page, its spine */
  const X=30,Y=8,W=120,H=84;g.globalAlpha=.5;P(X+3,Y+3,W,H+10,'#050606');g.globalAlpha=1;
  P(X-3,Y-3,W+6,H+16,'#cfc6b0');P(X-2,Y-2,W+4,H+14,'#e2d9c2');   /* the border, wider at the foot for writing */
  const S=['#1e1a16','#3a332a','#5a5044','#7e7262','#a49680','#c8bca2'];
  P(X,Y,W,H,S[1]);for(let y=0;y<30;y++)P(X,Y+y,W,1,y<10?S[0]:y<20?S[1]:S[1]);   /* night sky */
  // the station: a board MARROW HALT on two posts, a lamp lit on its bracket
  P(X+8,Y+24,4,40,S[0]);P(X+9,Y+24,1,40,S[2]);P(X+5,Y+22,10,3,S[3]);P(X+7,Y+25,6,4,S[5]);P(X+8,Y+26,4,2,'#fff4d0');
  P(X+20,Y+14,50,10,S[4]);P(X+20,Y+14,50,1,S[5]);P(X+22,Y+24,2,12,S[0]);P(X+66,Y+24,2,12,S[0]);w4Text(P,X+23,Y+17,'MARROW HALT',S[0]);
  // the platform, its edge lit by the coach
  P(X,Y+56,W,28,S[2]);P(X,Y+56,W,2,S[4]);for(let x=0;x<W;x+=10)P(X+x,Y+58,1,26,S[1]);
  // the coach at right: one long dark body with a row of lit windows
  P(X+74,Y+20,46,38,S[0]);P(X+74,Y+20,46,2,S[2]);for(let i=0;i<4;i++){P(X+78+i*10,Y+28,7,9,S[5]);P(X+78+i*10,Y+28,7,1,'#fff4d0');}P(X+74,Y+50,46,3,S[1]);P(X+80,Y+53,6,4,S[0]);P(X+106,Y+53,6,4,S[0]);
  // the woman: coat to mid-calf, a hat with a brim, her back half turned to the camera, the suitcase in her right hand
  const wx=X+44,wy=Y+35;
  P(wx+3,wy,5,1,S[0]);P(wx+2,wy+1,7,2,S[0]);P(wx+1,wy+3,9,1,S[0]);   /* a rounded cloche hat */
  P(wx+3,wy+4,5,3,S[3]);P(wx+3,wy+4,5,1,S[4]);P(wx+4,wy+7,3,1,S[2]);   /* the back of her head, hair pinned up under it, her collar */
  P(wx+3,wy+8,5,1,S[2]);P(wx+2,wy+9,7,5,S[2]);P(wx+2,wy+14,8,3,S[2]);P(wx+1,wy+17,10,3,S[2]);   /* the coat: narrow shoulders, flaring to the hem */
  P(wx+8,wy+9,1,8,S[4]);P(wx+10,wy+17,1,3,S[4]);P(wx+2,wy+9,1,8,S[1]);P(wx+5,wy+10,1,7,S[1]);P(wx+1,wy+19,10,1,S[1]);   /* lit toward the coach, a seam, the hem */
  P(wx+4,wy+20,1,4,S[1]);P(wx+7,wy+20,1,4,S[1]);P(wx+3,wy+23,2,1,S[0]);P(wx+7,wy+23,2,1,S[0]);   /* her legs, her shoes */
  P(wx+12,wy+13,8,7,S[3]);P(wx+12,wy+13,8,1,S[4]);P(wx+12,wy+19,8,1,S[1]);P(wx+15,wy+12,3,1,S[0]);P(wx+9,wy+10,2,1,S[2]);P(wx+10,wy+11,2,2,S[2]);   /* the suitcase in her hand */
  g.globalAlpha=.4;P(wx-2,wy+24,18,2,'#0e0c0a');g.globalAlpha=1;
  // inscribed along the foot of the border
  w4Text(P,X+4,Y+H+3,'E. THE LAST TRAIN. SHE MADE IT.','#3a3a4a');
},null);}

// ---- June's dead-letter box (Chapter Three): a bundle of letters to Elias, tied with string, all sealed, each postmarked COLDWATER
// with a mining crest (crossed picks) for a stamp. Objects only.
Object.assign(W4F,{J:['..#','..#','..#','#.#','.#.']});
function w4Letters(){return st37Cv(176,112,(P,g)=>{
  for(let y=0;y<112;y++){const r=Math.floor(y/11),c=y%11;P(0,y,176,1,c===0?'#2a1a10':c===1?'#7a5032':r%2?'#5e3c24':'#66422a');}   /* June's counter */
  const ink='#2a2228';
  const env=(x,y,top)=>{g.globalAlpha=.45;P(x+2,y+2,92,52,'#1a0e08');g.globalAlpha=1;P(x,y,92,52,'#a89c82');P(x+1,y+1,90,50,top?'#e0d6bc':'#d4c9ac');
    if(!top)return;const SX=x+70,SY=y+4;P(SX,SY,18,21,'#ece4d0');P(SX+2,SY+2,14,17,'#5a6a7a');   /* the stamp: a mining crest */
    for(let i=0;i<10;i++){P(SX+4+i,SY+6+i,1,1,'#e8e0c8');P(SX+13-i,SY+6+i,1,1,'#e8e0c8');}   /* two pick handles, crossed */
    P(SX+3,SY+4,4,1,'#e8e0c8');P(SX+2,SY+5,2,1,'#e8e0c8');P(SX+6,SY+5,2,1,'#e8e0c8');P(SX+11,SY+4,4,1,'#e8e0c8');P(SX+10,SY+5,2,1,'#e8e0c8');P(SX+14,SY+5,2,1,'#e8e0c8');   /* their heads */
    const PX=x+38,PY=y+15;for(let a=0;a<160;a++){const t=a/160*6.283;P(PX+Math.round(Math.cos(t)*24),PY+Math.round(Math.sin(t)*8),1,1,'#4a4250');}
    w4Text(P,PX-18,PY-2,'COLDWATER','#4a4250');for(let k=0;k<3;k++)for(let xx=0;xx<6;xx++)P(PX+25+xx,PY-4+k*3+Math.round(Math.sin(xx/2.5)),1,1,'#4a4250');   /* the ring, its cancel running onto the stamp */
    w4Text(P,x+12,y+30,'ELIAS MARSH',ink);w4Text(P,x+12,y+38,'HOLLOW ACRE',ink);w4Text(P,x+12,y+46-1,'MARROW HOLLOW',ink);};
  for(let k=5;k>=1;k--)env(36+k*3,22+k*3,false);env(36,22,true);   /* the bundle: the top one, years of others under it */
  for(let k=0;k<5;k++){P(36+92+k*3,24+k*3,1,50,'#8a7e66');}
  const ST='#c8b896',SD='#8a7a5a';P(36,47,98,2,ST);P(36,49,98,1,SD);P(42,22,2,58,ST);P(44,22,1,58,SD);   /* the string, round the bundle clear of the writing */
  P(39,44,8,6,ST);P(38,46,2,6,ST);P(47,46,2,7,ST);P(40,45,6,1,'#e0d2b0');   /* its knot and ends */
},null);}
