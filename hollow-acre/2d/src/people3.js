/* ================= the redrawn townsfolk, behind ?v3=1 (docs/V3_BUILD.md; drawn in tools/art2x/reset/people_f.py). Each stands in for
   today's sprite everywhere it is drawn (the valley, rooms, cutscenes, their face on the map and in the lists), with their own step,
   height and drawn mourning clothes. Their sheets are loose files, spr/v3/people/<id>.png and <id>_black.png: 48x64 frames, the feet at
   24,60; rows walk N W S E (standing, then eight steps), then idle N W S E (rest, breath, breath, blink); a sit, once drawn, is four more.
   A new person: draw them, `python3 -I people.py install <2d>/spr/v3/people`, and add one line here. Nothing else.
   Until both of a person's pictures are in, or if one is missing, they are today's sprite, whole. A pose nobody has drawn yet is their
   standing: never today's sheet for a moment. The switch off: no request, nothing wrapped. ================= */
// h: their height in px. fps: the walk's frames a second where the ground they cover isn't known (known, it is
// fpm: that many frames to a metre of 32 px, 3 px a frame unless they say; ns: the same walking N and S). eye: where
// their eyes glow at night (2 x 2 px from the point), from the feet: the row, the eye facing W and E, the two facing S if they aren't at -5 and 4, the row facing S if
// it's another. bob: how far the head is from there in each frame of a clip: lower, facing S to the right, facing E ahead (`people_t.py table <who>` prints both). hand: the
// hand that holds things, from the feet. v: their own walking speed, metres a second. sit:1 once there is a sit. book:1 if their sheet has a book in hand already
// (fiddle:1 the same). use: their poses with a hand for whatever a scene gives them (pe3Use, below). clips: more of their sheet's rows, {name:{N:[row, how many],...}}, after the sit; poses: which of them a scene's pose is, {pose:[clip,[frames],seconds a frame]}
const PEOPLE3={
  mae:pe3Row('mae',{h:47,fps:13,ns:16,v:1.25,eye:[-33,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-10,-10],N:[11,-10],E:[-2,-10],W:[3,-10]},
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
  agnes:pe3Row('agnes',{h:43,fps:8,fpm:13.3,ns:19,v:.6,eye:[-24,-6,6],hand:{S:[0,-8],N:[0,-10],E:[7,-10],W:[-6,-10]}}),
  // the town's men (drawn in reset/people_m_w.py and people_t.py); Ezra, Quinn and Corwin stand in until their next critics
  hale:pe3Row('hale',{h:49,fps:7,ns:13.3,eye:[-33,-5,4,-5,3],bob:{walk:[[0,0,1,1,0,0,1,1,0]],sit:[[3,4,4,3]]},hand:{S:[-10,-9],N:[9,-9],E:[-2,-10],W:[-4,-12]},book:1,sit:1,
    use:{row:12,sit:16,row2:20,sit2:24,dy:3,hold:[[-5,-15],[6,-15,1],[9,-16],[-10,-17,1]],lift:[[-19,-33],[17,-33],[19,-33],[-20,-33]],raise:[[-19,-41],[17,-41],[19,-40],[-20,-40]],give:[[-3,-15],[13,-33,1],[18,-18],[-18,-18]],lamp:[[-21,-40],[19,-40],[19,-36],[-20,-36]],both:[[-1,-14],[-1,-14,1],[11,-15],[-11,-15]],hang:{hold:[[-5,-17,-11],[6,-17,-11,1],[9,-18,-12],[-10,-19,-13,1]],give:[[-3,-12,-9],[13,-36,-31,1],[17,-21,-15],[-18,-21,-15]],lamp:[[-21,-42,-37],[19,-42,-37],[19,-38,-33],[-20,-38,-33]]},pair:{both:[[-4,-14,2,-14],[2,-14,-4,-14,1],[8,-14,13,-16],[-9,-14,-14,-16]]}}}),
  hollis:pe3Row('hollis',{h:47,fps:9,ns:13.3,eye:[-30,-6,5,-5,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,-1,-2,-1,0,1,2,1]],sit:[[2,3,3,2]]},hand:{S:[15,-10],N:[-16,-10],E:[-2,-10],W:[-3,-12]},sit:1,
    use:{row:12,sit:16,row2:20,sit2:24,dy:3,hold:[[-6,-15],[6,-15,1],[7,-16],[-14,-16,1]],lift:[[-19,-30],[17,-30],[16,-31],[-17,-31]],raise:[[-19,-39],[17,-39],[19,-38],[-20,-38]],give:[[-2,-13],[14,-30,1],[15,-18],[-15,-18]],lamp:[[-21,-38],[19,-38],[19,-34],[-20,-34]],both:[[-1,-12],[-1,-12,1],[10,-14],[-10,-14]],hang:{hold:[[-6,-17,-11],[6,-17,-11,1],[7,-18,-12],[-14,-18,-12,1]],give:[[-2,-10,-7],[14,-33,-27,1],[14,-21,-15],[-15,-21,-15]],lamp:[[-21,-40,-35],[19,-40,-35],[19,-36,-31],[-20,-36,-31]]},pair:{both:[[-4,-12,2,-12],[2,-12,-4,-12,1],[7,-13,12,-16],[-8,-13,-13,-16]]}}}),
  silas:pe3Row('silas',{h:48,fps:8,ns:13.3,eye:[-32,-5,4,-5,3],bob:{walk:[[0,1,2,1,0,1,2,1,0]],sit:[[4,5,5,4],0,[2,2,2,2]]},hand:{S:[-10,-9],N:[9,-9],E:[-4,-9],W:[4,-9]},sit:1,
    use:{row:12,sit:16,row2:20,sit2:24,dy:3,hold:[[-5,-13],[6,-13,1],[5,-14],[-10,-15,1]],lift:[[-19,-31],[17,-31],[17,-31],[-18,-31]],raise:[[-19,-39],[17,-39],[19,-38],[-20,-38]],give:[[-3,-13],[13,-31,1],[14,-16],[-14,-16]],lamp:[[-21,-38],[19,-38],[19,-34],[-20,-34]],both:[[-1,-12],[-1,-12,1],[7,-13],[-7,-13]],hang:{hold:[[-5,-15,-9],[6,-15,-9,1],[5,-16,-10],[-10,-17,-11,1]],give:[[-3,-10,-7],[13,-34,-29,1],[13,-19,-13],[-14,-19,-13]],lamp:[[-21,-40,-35],[19,-40,-35],[19,-36,-31],[-20,-36,-31]]},pair:{both:[[-4,-12,2,-12],[2,-12,-4,-12,1],[4,-12,9,-14],[-5,-12,-10,-14]]}}}),
  gideon:pe3Row('gideon',{h:49,fps:8,ns:13.3,eye:[-34,-7,6,-5,3],bob:{walk:[[0,0,1,0,0,0,1,0,0],[0,0,-1,-1,0,0,1,1,0]],sit:[[3,4,4,3]]},hand:{S:[-15,-12],N:[14,-12],E:[-4,-13],W:[4,-13]},sit:1,
    use:{row:13,sit:17,row2:21,sit2:25,dy:3,hold:[[-9,-17],[7,-17,1],[7,-17],[-12,-17,1]],lift:[[-19,-30],[17,-30],[17,-30],[-18,-30]],raise:[[-18,-41],[16,-41],[16,-37],[-17,-37]],give:[[-2,-13],[15,-29,1],[18,-19],[-17,-19]],lamp:[[-20,-42],[18,-42],[18,-38],[-19,-38]],both:[[-1,-14],[-1,-14,1],[10,-15],[-10,-15]],hang:{hold:[[-9,-20,-13],[7,-20,-13,1],[7,-20,-13],[-12,-20,-13,1]],give:[[-4,-11,-8],[15,-33,-26,1],[17,-23,-16],[-17,-23,-16]],lamp:[[-20,-44,-38],[18,-44,-38],[18,-40,-34],[-19,-40,-34]]},pair:{both:[[-4,-14,3,-14],[3,-14,-4,-14,1],[7,-14,12,-17],[-8,-14,-13,-17]]}},
    clips:{hammer:{N:[12,6],W:[5,1],S:[6,1],E:[7,1]}},poses:{blow:['hammer',[0,1,2,3,4,5],.075]}}),   // at the anvil, his back to us: the fourth lands, the last lies on the iron
  abel:pe3Row('abel',{h:48,fps:9,ns:13.3,eye:[-32,-6,5,-5,2,-31],bob:{walk:[[0,0,1,1,0,0,1,1,0],[0,-1,-2,-2,0,1,2,2,0]]},hand:{S:[-14,-9],N:[13,-9],E:[-2,-9],W:[2,-9]},fiddle:1,
    clips:{free:{N:[8,4],W:[9,4],S:[10,4],E:[11,4]},play:{S:[12,6],N:[8,1],W:[9,1],E:[11,1]}},   // without his sack; and with his own fiddle, four strokes, the bow still, the blink
    poses:{free:['free',[0,1,2,0,0,1,2,0,0,1,2,3],.33],play:['play',[0,1,2,3],.14],fiddle:['play',[4,4,4,4,4,4,4,4,4,5],.3]},
    use:{row:13,row2:17,hold:[[-4,-13],[6,-13,1],[10,-13],[-15,-15,1]],lift:[[-19,-31],[18,-31],[18,-31],[-18,-31]],raise:[[-19,-39],[18,-39],[19,-38],[-19,-38]],give:[[-2,-13],[14,-31,1],[17,-17],[-17,-17]],lamp:[[-20,-38],[19,-38],[19,-34],[-19,-34]],both:[[-1,-11],[-1,-11,1],[12,-12],[-12,-12]],hang:{hold:[[-4,-15,-9],[6,-15,-9,1],[10,-15,-9],[-15,-17,-11,1]],give:[[-2,-10,-7],[14,-34,-29,1],[16,-20,-14],[-17,-20,-14]],lamp:[[-20,-40,-35],[19,-40,-35],[19,-36,-31],[-19,-36,-31]]},pair:{both:[[-4,-11,2,-11],[2,-11,-4,-11,1],[9,-11,14,-14],[-10,-11,-15,-14]]}}}),
  otto:pe3Row('otto',{h:44,fps:9,ns:13.3,eye:[-29,-5,4,-5,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,-1,-2,-1,0,1,2,1,0]],sit:[[3,4,4,3]]},hand:{S:[-15,-10],N:[14,-10],E:[-2,-10],W:[2,-10]},sit:1}),
  dunn:pe3Row('dunn',{h:54,fps:8,ns:13.3,eye:[-32,-7,6,-5,3],bob:{walk:[[0,1,2,2,1,1,2,2,1],0,[0,1,1,1,1,1,1,1,1]],idle:[[0,1,1,0]],sit:[[3,4,4,3]]},hand:{S:[6,-13],N:[12,-12],E:[9,-15],W:[-9,-15]},sit:1}),
  ezra:pe3Row('ezra',{h:47,fps:8,ns:13.3,eye:[-30,-9,8,-5,3,-28],bob:{walk:[[0,0,1,0,0,0,1,0,0],[0,0,-1,-1,0,0,1,1,0]],sit:[[3,4,4,3]]},hand:{S:[-11,-10],N:[10,-10],E:[-3,-10],W:[3,-10]},sit:1}),
  wes:pe3Row('wes',{h:52,fps:8,ns:13.3,eye:[-35,-6,5,-5,3],bob:{walk:[[0,1,0,-1,0,1,0,-1,0],[0,0,-1,-1,0,0,1,1,0],[0,1,1,1,1,1,1,1,1]],sit:[[3,4,4,3]]},hand:{S:[-5,-11],N:[4,-11],E:[0,-11],W:[3,-11]},sit:1}),
  tobias:pe3Row('tobias',{h:37,fps:11,ns:13.3,eye:[-23,-7,6,-5,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]],sit:[[2,3,3,2]]},hand:{S:[-10,-6],N:[9,-6],E:[-2,-6],W:[2,-6]},sit:1}),
  bram:pe3Row('bram',{h:46,fps:10,ns:13.3,eye:[-30,-8,7,-4,4,-29],bob:{walk:[[0,0,1,0,-1,0,1,0,-1]],sit:[[3,4,4,3]]},hand:{S:[-14,-12],N:[12,-12],E:[-2,-12],W:[2,-12]},sit:1}),
  corwin:pe3Row('corwin',{h:52,fps:7,ns:13.3,eye:[-33,-7,6,-5,3],bob:{walk:[[0,1,0,-1,0,1,0,-1,0],[0,0,-1,-1,0,0,1,1,0],[0,1,1,1,1,1,1,1,1]]},hand:{S:[11,-10],N:[-12,-10],E:[13,-14],W:[-3,-14]}}),
  finn:pe3Row('finn',{h:39,fps:11,ns:13.3,eye:[-23,-7,6,-6,4],bob:{walk:[[0,0,1,0,-1,0,1,0,-1]]},hand:{S:[9,-6],N:[-10,-6],E:[1,-6],W:[-1,-6]}}),
  lyle:pe3Row('lyle',{h:51,fps:8,ns:13.3,eye:[-36,-8,7,-5,3,-35],bob:{walk:[[0,0,1,0,0,0,1,0,0]]},hand:{S:[4,-15],N:[11,-10],E:[-4,-10],W:[-3,-16]}}),
  quinn:pe3Row('quinn',{h:46,fps:8,ns:13.3,eye:[-30,-7,6,-5,3],bob:{walk:[[0,0,1,0,0,0,1,0,0],0,[0,1,1,1,1,1,1,1,1]]},hand:{S:[0,-11],N:[0,-11],E:[8,-12],W:[-8,-12]}}),
  hob:pe3Row('hob',{h:53,fps:7,fpm:8,ns:13.3,eye:[-32,-7,6,-5,3],bob:{walk:[[0,0,1,0,0,0,1,0,0],[0,0,-2,-2,0,0,2,2,0]]},hand:{S:[0,-13],N:[0,-13],E:[6,-13],W:[-6,-13]}}),
  moss:pe3Row('moss',{h:54,fps:9,ns:13.3,eye:[-33,-7,6,-5,3],bob:{walk:[[0,0,1,1,0,0,1,1,0],0,[0,1,1,1,1,1,1,1,1]]},hand:{S:[-12,-10],N:[11,-10],E:[-4,-10],W:[-4,-16]}}),
  // the town's women and Everett, stand-ins too (people_w.py)
  june:pe3Row('june',{h:48,fps:13,ns:16,v:1.25,eye:[-31,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-9,-10],N:[9,-10],E:[-2,-10],W:[0,-10]},
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
  pip:pe3Row('pip',{h:44,fps:12,ns:13.3,eye:[-29,-7,6,-5,3],bob:{walk:[[0,1,0,-1,0,1,0,-1,0]],sit:[[5,6,6,5]]},hand:{S:[-9,-10],N:[8,-10],E:[-2,-10],W:[2,-10]},sit:1,
    use:{row:12,sit:16,row2:20,sit2:24,dy:5,hold:[[-1,-15],[0,-15,1],[7,-16],[-7,-16,1]],lift:[[-16,-27],[15,-27],[15,-26],[-15,-26]],raise:[[-17,-34],[16,-34],[15,-34],[-15,-34]],give:[[0,-14],[14,-22,1],[13,-17],[-13,-17]],lamp:[[-20,-28],[19,-28],[17,-28],[-17,-28]],hang:{hold:[[-1,-17,-12],[0,-17,-12,1],[7,-18,-13],[-7,-18,-13,1]],lamp:[[-20,-29,-25],[19,-29,-25],[17,-29,-25],[-17,-29,-25]]}},
    clips:{write:{N:[4,4],W:[28,4],S:[29,4],E:[30,4]}},poses:{write:['write',[0,1,2,1,0,1,2,1,0,1,2,3,3],.24]}}),   // Everett: his notebook and pencil, along the line and back, then he looks up
  ida:pe3Row('ida',{h:47,fps:11,ns:16,v:1,eye:[-31,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-9,-10],N:[9,-10],E:[-2,-10],W:[-5,-13]},book:1,
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
  cora:pe3Row('cora',{h:52,fps:12,ns:16,v:1.1,eye:[-31,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-9,-10],N:[9,-10],E:[-2,-10],W:[-5,-13]},
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
  nell:pe3Row('nell',{h:47,fps:13,ns:16,v:1.2,eye:[-31,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-8,-12],N:[7,-12],E:[-4,-13],W:[-2,-9]},
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
  orla:pe3Row('orla',{h:48,fps:10,ns:16,v:.95,eye:[-31,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-1,-12],N:[0,-13],E:[2,-12],W:[0,-12]},
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
  della:pe3Row('della',{h:47,fps:10,ns:16,v:.95,eye:[-31,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-9,-10],N:[9,-10],E:[-2,-10],W:[3,-10]},
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
  maud:pe3Row('maud',{h:47,fps:12,ns:16,v:1.1,eye:[-31,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-6,-12],N:[5,-12],E:[-3,-13],W:[4,-13]},
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
  nan:pe3Row('nan',{h:52,fps:10,ns:16,v:.95,eye:[-31,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-9,-10],N:[9,-10],E:[-2,-10],W:[3,-10]},
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
  tess:pe3Row('tess',{h:47,fps:11,ns:16,v:1.05,eye:[-31,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-9,-10],N:[9,-10],E:[-2,-10],W:[3,-10]},
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
  iris:pe3Row('iris',{h:47,fps:12,ns:16,v:1.15,eye:[-31,-5,5,-4,3],bob:{walk:[[0,0,1,0,-1,0,1,0,-1],[0,0,1,1,0,0,-1,-1,0]]},hand:{S:[-9,-10],N:[9,-10],E:[-2,-10],W:[4,-13]},
    use:{row:8,row2:12,hold:[[-3,-15],[1,-15,1],[6,-18],[-5,-18]],lift:[[-18,-30],[16,-30],[14,-26],[-14,-26]],raise:[[-18,-36],[16,-36],[16,-33],[-16,-33]],give:[[-1,-14],[13,-30,1],[12,-17],[-12,-17]],lamp:[[-20,-34],[18,-34],[17,-28],[-17,-28]],hang:{hold:[[-3,-17,-12],[1,-17,-12,1],[6,-19,-15],[-5,-19,-15]],give:[[-1,-14,-11],[13,-31,-27,1],[12,-18,-15],[-12,-18,-15]],lamp:[[-20,-35,-31],[18,-35,-31],[17,-29,-25],[-17,-29,-25]]}}}),
};
// use: the owner's rule (OWNER_QUEUE 87), nobody's arm is ever drawn by a scene: poses with a hand for whatever it gives them. HOLD, LIFT (half raised), RAISE and
// GIVE are the clip use, standing (row) and seated (sit, dy px lower): rows N W S E of 8 frames, the four, then the same four's hand alone, to lay over the thing.
// LAMP (raised, with something hanging from the fist) and BOTH (both fists before the belly) are use2 (row2, sit2), laid out the same: a hand is always 4 frames on.
// A pose's list is the hand's places S N E W, px from the feet: [x,y]. hang, for a lantern, a bag, a bucket: [x,y,y2], always plumb below the fist: the plumb line, the
// row the wire lies on over the knuckles, the row the thing's top is in. A 1 at the end: the thing goes behind them. pair: BOTH's two fists.
// Out come clips use use2 sup sup2, poses hold lift raise give lamp both (seated: sithold ...), hand[pose], hang[pose], pair[pose].
function pe3Use(o){const PG=[['hold','lift','raise','give'],['lamp','both']],u=o.use,C={},S={},H=Object.assign({},o.hand),G={},P={};
  const at=(L,ys,dy)=>{const r={};['S','N','E','W'].forEach((d,i)=>{r[d]=L[i].map((v,k)=>ys.includes(k)?v+dy:v);});return r;};
  for(const [pre,clip,r1,r2,dy] of [['','use',u.row,u.row2,0],['sit','sup',u.sit,u.sit2,u.dy]])PG.forEach((names,pg)=>{const row=pg?r2:r1,c=clip+(pg?2:'');if(!row)return;
    C[c]={N:[row,8],W:[row+1,8],S:[row+2,8],E:[row+3,8]};
    names.forEach((n,i)=>{if(!u[n])return;S[pre+n]=[c,[i],.3];H[pre+n]=at(u[n],[1],dy);if(u.hang&&u.hang[n])G[pre+n]=at(u.hang[n],[1,2],dy);if(u.pair&&u.pair[n])P[pre+n]=at(u.pair[n],[1,3],dy);});});
  return Object.assign(o,{clips:Object.assign({},o.clips,C),poses:Object.assign({},o.poses,S),hand:H,hang:G,pair:P});}
function pe3Row(id,o){if(o.use)pe3Use(o);return Object.assign({s:'p3_'+id,black:'p3_'+id+'_black',fpm:10.7,walk:[1,8],idle:[4,3]},o);}   // (cut3.js reads this table too)
const PE3={on:{},at:{}};   // on: whose pictures are in; at: the ground each has covered
function pe3Meta(q,src){const R=(a,n)=>({N:[a,n],W:[a+1,n],S:[a+2,n],E:[a+3,n]});return {src,fw:48,fh:64,ax:24,ay:60,clips:Object.assign({walk:R(0,9),idle:R(4,4)},q.sit?{sit:R(8,4)}:{},q.clips)};}
// both pictures are in: the game's own entry for them is the new sheet from now on, and what was cut from the old one is forgotten
function pe3In(id){const q=PEOPLE3[id],m=SPR[id];if(!m||PE3.on[id])return;delete m.hands;Object.assign(m,pe3Meta(q,SPR[q.s].src));PE3.on[id]=q;
  const drop=(o,k0)=>{for(const k of Object.keys(o))if(k.startsWith(k0))delete o[k];};
  drop(SILF,id);drop(M6HEAD_C,id+'|');if(typeof F2SL!=='undefined')delete F2SL[id];if(typeof CUT3!=='undefined'&&CUT3.skins)for(const k of [...CUT3.skins.keys()])if(k.startsWith(id+':'))CUT3.skins.delete(k);}
function pe3Load(id){const q=PEOPLE3[id];let left=2;for(const [n,f] of [[q.s,id],[q.black,id+'_black']]){const src='spr/v3/people/'+f+'.png';SPR[n]=pe3Meta(q,src);const im=new Image();
  im.onload=()=>{IMG[src]=im;if(!--left)pe3In(id);};im.onerror=()=>{if(typeof PACK!=='undefined'&&PACK[src]&&im.src!==PACK[src]){im.src=PACK[src];return;}console.warn('no art: '+src);};im.src=src+'?b='+BUILD_ID;}}
// the walk's frame, by the ground they really cover and nothing else, so a planted foot stays where it is put. Nobody goes faster than their drawn legs can:
// pe3Top, metres a second, at PE3_LEGS frames a second (cut3.js's CUT3_LEGS); whoever leads the player in story3.js asks it too
const PE3_LEGS=20,pe3Fpm=(q,d)=>(d==='N'||d==='S')&&q.ns||q.fpm;
function pe3Top(id,d){const q=PE3.on[id];return q?PE3_LEGS/pe3Fpm(q,d):0;}
function pe3Step(id,t,q){const n=npcById(id);if(!n||!n.vis||n.t!==t)return t*q.fps;
  const p=PE3.at[id]||(PE3.at[id]={f:0,x:n.x,z:n.z}),s=Math.hypot(n.x-p.x,n.z-p.z);if(s<1)p.f+=s*pe3Fpm(q,Math.abs(n.z-p.z)>Math.abs(n.x-p.x)?'S':'E');p.x=n.x;p.z=n.z;return p.f;}
if(V3.on){
  {const _f=frameOf;frameOf=function(name,clip,t){const q=clip==='walk'&&PE3.on[name];return q?q.walk[0]+Math.floor(pe3Step(name,t,q))%q.walk[1]:_f.apply(this,arguments);};}
  if(typeof npcSpeed==='function'){const _v=npcSpeed;npcSpeed=function(n){const q=n&&n.def&&PE3.on[n.def.id];return q?Math.min(q.v||(n.def.kid?1.4:1.15),pe3Top(n.def.id,'S'),pe3Top(n.def.id,'E')):_v.apply(this,arguments);};}   // their own pace; 1.15 if nobody has given them one, a child 1.4
  // the drawn mourning clothes, where the recolour was asked for
  if(typeof cut3Skin==='function'){const _s=cut3Skin;cut3Skin=function(s,kind){const q=kind==='black'&&PE3.on[s];if(!q)return _s.apply(this,arguments);return q.blk||(q.blk={c:IMG[SPR[q.black].src],rows:Array.from({length:Math.round(IMG[SPR[q.black].src].height/64)},(_,i)=>i)});};}
  // nobody sits who has no sitting pose: they stand beside the chair, not on it
  {const _n=npcSeats;npcSeats=function(){_n.apply(this,arguments);for(const n of npcs){const q=n._seat&&PE3.on[n.def.id];if(q&&!q.sit)n._seat=null;}};}
  // the night's red eyes on their own eyes, and the pale blank of a bad night over their own face
  {const _e=npcEyePts;npcEyePts=function(n,X,Y){const fr=n&&n._fr,q=fr&&PE3.on[fr[0]];if(!q)return _e.apply(this,arguments);const d=fr[2]||'S',B=q.bob&&q.bob[fr[1]]||[],o=i=>B[i]&&B[i][fr[3]|0]||0,
      y=Math.round(Y)+(d==='S'&&q.eye[5]||q.eye[0])+o(0),x=Math.round(X)+(d==='S'?o(1):d==='W'?-o(2):o(2));
    return d==='N'?[]:d==='S'?[[x+(q.eye[3]===undefined?-5:q.eye[3]),y],[x+(q.eye[4]===undefined?4:q.eye[4]),y]]:[[x+q.eye[d==='W'?1:2],y]];};}
  {const _m=mindNPCOver;mindNPCOver=function(n,X,Y){const q=PE3.on[n.def.id];return _m.call(this,n,X,q?Y+q.eye[0]+34:Y);};}
  // a scene's book (or fiddle) isn't drawn over one their own sheet has in hand; Abel's is there while he plays it
  if(typeof CUT3_H!=='undefined')for(const k of ['book','fiddle'])if(CUT3_H[k]&&CUT3_H[k].front){const _b=CUT3_H[k].front;CUT3_H[k].front=function(g,x,y,C,a){const q=a&&PE3.on[a.id];if(!(q&&q[k]&&(k==='book'||a.pose&&q.poses[a.pose.n]&&q.poses[a.pose.n][0]==='play')))_b.apply(this,arguments);};}
  for(const id of Object.keys(PEOPLE3))pe3Load(id);
  v3Part('people3');
}
