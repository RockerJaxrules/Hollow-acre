/* ================= the items' new pictures, behind ?v3=1 (the owner's decisions 151 and 167). One sheet, spr/v3/items.png: cells of 32, eight in a
   row, in the order of ITM3.list; tools/px/items3/make.py draws it and reads the order from here, so a new picture is a name at the end of the
   list and a function there. A picture takes the old one's name (icon32_<key>, what iconOf is asked for), so bar, bag, chest, shop, bench, bin and
   gift show it, and so does whatever is drawn from the sprite: the thing held up after a harvest, the thing laid on the stone.
   <key>_s is the same thing at the size it has lying about in the world (16 x 16, its foot at 8,15).
   <name>_w is what stands about in the world, 32 x 32, its foot at 16,29: it takes the place of the old picture <name>_w of the same thing.
   li_*: his light (the bar, src/lights364.js), the same lanterns that hang from the hand, larger. gf3_*: the gifts on the step (src/gifts3.js).
   ITM3.cv[key]  the picture as a canvas, once the sheet is in;  itm3Lie(key,X,Y) draws the small one on the ground, true if there is one ================= */
const ITM3={cv:{},list:('turnip seed_turnip wood plank3 kindling stone fiber bread stew soup egg egg_fried pumpkin seed_pumpkin potato seed_potato '+
  'copper iron coal mushroom fish watch3 nails3 oil3 turnip_s egg_s '+
  'carrot seed_carrot cabbage seed_cabbage corn seed_corn pie chowder hash fish_fried glowstew potato_soup milk bait candle3 cloth3 jack3 leg3 cbar ibar gem bonemeal lens3 it_flask '+
  'fish_perch fish_sunfish fish_carp fish_chub fish_trout fish_bass fish_catfish fish_eel fish_pike fish_hollow barley seed_barley hops seed_hops grapes seed_grapes basket rope compost mc_flour '+
  'li_tin li_walt li_flash li_hood li_cell gf3_button gf3_knife gf3_whistle gf3_marble gf3_glasses gf3_key sunseed3 butter cheese cornbread carrot_cake jam kraut_raw sauerkraut poultry roast_hen beef beef_stew hide rawhide '+
  'pack3 mc_feed mc_kero mc_grease hay it_ring it_bouquet it_candy_apple it_sprinkler it_club it_sickle it_machete it_jacket it_coat it_mail '+
  'gf3_button_s gf3_knife_s gf3_whistle_s gf3_marble_s gf3_glasses_s gf3_key_s bread_s pie_s stew_s sprinkler_w groc_w '+
  'it_chicory it_rosehip it_cranberry it_ghostcorn it_pearl it_resin it_chaga it_coin ale pumpkin_ale wine old_wine whiskey white_dog vodka hollow_gin '+
  'wort_ale wort_pump mash_corn mash_potato must_grape wash_corn wash_potato').split(' '),
  // old names that showed another thing's picture: the debris in the field, the mine's rocks
  as:{twig:'wood',rock_0:'stone',rock_1:'stone',weeds_0:'fiber',weeds_1:'fiber',ore_copper:'copper',ore_iron:'iron',ore_coal:'coal',ore_gem:'gem'}};
function itm3Lie(k,X,Y){const c=ITM3.cv[k+'_s'];if(!c)return false;ctx2.fillStyle='rgba(20,12,6,.34)';ctx2.fillRect(X-4,Y-1,9,2);ctx2.drawImage(c,X-8,Y-15);return true;}
if(V3.on){
  for(const k of ['kindling','watch3'])if(ITEMS[k]&&ITM3.list.includes(k))ITEMS[k].icon=k;   // they borrowed the wood's and the iron's
  img3('spr/v3/items.png',im=>{ITM3.list.forEach((k,i)=>{const s=/_s$/.test(k),w=/_w$/.test(k),n=s?16:32,c=document.createElement('canvas');c.width=c.height=n;c.getContext('2d').drawImage(im,i%8*32,(i>>3)*32,n,n,0,0,n,n);
      const id='mem:item3_'+k,q=s?'icon_'+k.slice(0,-2):w?k:'icon32_'+k;ITM3.cv[k]=IMG[id]=c;
      SPR[q]=Object.assign({foot:[0,0,0,0]},SPR[q]||{},s?{src:id,fw:16,fh:16,ax:8,ay:15}:w?{src:id,fw:32,fh:32,ax:16,ay:29}:{src:id,fw:32,fh:32,ax:16,ay:32});if(!s)ICON[k]=icMid(c).toDataURL();
      const f=/^fish_(.+)$/.exec(k);if(f&&typeof FISH_LOOK!=='undefined'&&FISH_LOOK[f[1]]){FISH_ICV[f[1]]=c;ICON['fish~'+f[1]]=ICON[k];}});   // the ten fish by kind: bag, reel, catch and card
    for(const o in ITM3.as)if(ITM3.cv[ITM3.as[o]])ICON[o]=ICON[ITM3.as[o]];
    try{if(S.mode==='play')renderHotbar();}catch(e){}});
  // held up after the harvest: the very thing that goes into the bag, at its own size and not the plant shrunk down
  const _h=holdDraw;holdDraw=function(){const h=P.hold,k=h&&h.t>0?String(h.spr).replace(/^icon32_/,'').replace(/_3$/,''):'';if(!ITM3.cv[k])return _h.apply(this,arguments);
    drawSpr('icon32_'+k,Math.round(sx(P.x)),Math.round(sz(P.z))-46+Math.round(Math.sin(h.t*9)),null,null,0);};
}
