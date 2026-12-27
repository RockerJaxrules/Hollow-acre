/* ================= the rebuild (?v3=1): one screen for every shop (docs/SYSTEMS_V2.md §11.4; the owner's decision 110), in the look of the
   bench and the chests. It opens wherever the game asks for a shop (openShop); the old list never shows again. A shop is still its rows
   (vendors[id].rows(): k, name, desc, price, can, need, btn, buy), so whoever adds a row there adds a thing to this screen.
   - The goods in a grid with their price; the one you pick beside them with what it is, how many you have, what it takes, and how many to buy.
   - A shop that also buys from you has two tabs, Buy and Sell.
   - Mouse, touch, controller; keys: arrows, B buy, + and - how many, Q the other tab, Escape to leave.
   SHP3_KEEP  who stands at the counter, and what of the old game's shelf isn't sold in the new one: shop: {who, not:[row keys]}
   shp3Open(id), shp3Close(), shp3Buy(row,n) -> how many were bought ================= */
const SHP3={id:null,tab:0,k:'',n:1,rows:[],el:null,said:''};
const SHP3_KEEP={mae:{who:'mae',not:['tire']},v_bait:{who:'otto'},v_feed:{who:'ezra'},v_forge:{who:'gideon'},v_carp:{who:'nell'},hollis:{who:'hollis'},inn:{who:'june'},land:{who:'agnes'},fest_market:{who:'mae'},f2_prizes:{who:'nell'}};
// what you can buy several of at once: seed, food, supplies. The rest is one of a kind
const SHP3_MANY=/(^|_)(turnip|pumpkin|corn|seeds?|bait|bread|stew|oil3|nails3|cell|candle|feed|hay|grain|wood|stone|coal|cloth|salt|sugar|yeast|jar|bottle|fert|compost)|seed|×\s?\d/i;
const shp3Many=r=>!!(r.price>0&&(SHP3_MANY.test(String(r.k))||SHP3_MANY.test(String(r.name))));
const shp3Sell=r=>/^sell/i.test(r.btn||'')||/^sell /i.test(r.name||'');
let shp3Rows=()=>{const v=vendors[SHP3.id];if(!v)return [];const no=(SHP3_KEEP[SHP3.id]||{}).not||[];return v.rows().filter(r=>r&&r.name&&!no.includes(r.k));};
const shp3Needs=r=>Object.entries(r.need||{});
const shp3Can=r=>!!r.can&&S.coins>=(r.price||0)&&shp3Needs(r).every(([k,n])=>inv(k)>=n);
const shp3Max=r=>{if(!shp3Can(r))return 0;if(!shp3Many(r))return 1;let m=r.price?Math.floor(S.coins/r.price):1;for(const [k,n] of shp3Needs(r))m=Math.min(m,Math.floor(inv(k)/n));return Math.max(1,Math.min(20,m));};
// how many you have already, when the thing can be counted and its own line doesn't say so
function shp3Own(r){if(/you have/i.test(r.desc||''))return null;const k=String(r.k);if(S.seeds&&typeof S.seeds[k]==='number'&&/seed/i.test(r.name))return S.seeds[k];if(ITEMS[k])return inv(k);return null;}
// a picture for the rows whose key isn't an item's: by key, then furniture (f_...), house steps and fields
const SHP3_PIC={pack:'pack3',room:'in_bed',tractor:'tractor_So',drill:'v3_plough',reaper:'tractor_harrow_E',sellgem:'gem',sellf:'fish',selle:'egg',sellm:'milk',sellw:'lumber',sello:'copper',sellall:'basket',spr:'it_sprinkler',hood:'li_hood',cell:'li_cell',lamps:'lamp',seedc:'seed_corn',hen:'chicken',cow:'cow_1',ring:'it_ring',bouquet:'it_bouquet',bq:'it_bouquet',apple:'it_candy_apple',
  gh:'greenhouse',coop:'coop',rod2:'rod',rod3:'rod',rod4:'rod',stand:'it_f2_ribbon',jack:'jack_b',round:'ale',mc_feed:'mc_feed',mc_kero:'mc_kero',mc_grease:'mc_grease',farmbook:'in_shelf_books',ledger:'in_shelf_books',plans:'lumber',move:'lumber'};
const shp3Pic=r=>{try{const k=String(r.k),f=/^f_/.test(k)&&typeof FURN!=='undefined'&&FURN[k.slice(2)];for(const c of [typeof CRAFT_ICON!=='undefined'&&CRAFT_ICON[k],SHP3_PIC[k],f&&f[1],/^house/.test(k)?'lumber':/^land_/.test(k)?'hall_plat':''])if(c&&(ICON[c]||u37IconOK(c)))return iconOf(c);return u37RowIcon(r);}catch(e){return null;}};
// the old game's own goods had no buy() of their own: what they give
const SHP3_BASE={turnip(){S.seeds.turnip+=3;},pumpkin(){S.seeds.pumpkin+=2;},candle(){S.candles++;},oil(){S.flasks++;},tire(){S.parts.tire=1;},can(){S.bigCan=true;S.waterMax=20;S.water=20;}};
function shp3Buy(r,n){let got=0;for(let i=0;i<n;i++){const q=shp3Rows().find(x=>x.k===r.k&&(x.name===r.name||got));if(!q||!shp3Can(q)||!(q.buy||SHP3_BASE[q.k]))break;
    for(const [k,m] of shp3Needs(q))takeInv(k,m);S.coins-=q.price||0;if(q.buy)q.buy();else SHP3_BASE[q.k]();got++;}
  if(got){SFX.coin&&SFX.coin();updateHud();if(typeof renderHotbar==='function'){try{syncSlots();renderHotbar();}catch(e){}}v3Tell('bought',{shop:SHP3.id,k:r.k,n:got});}return got;}
const shp3Why=r=>{const o=[];for(const [k,n] of shp3Needs(r))if(inv(k)<n)o.push(`${n-inv(k)} more ${((ITEMS[k]||{name:k}).name).toLowerCase()}`);if(r.can&&r.price>S.coins)o.push(`${r.price-S.coins} more coins`);
  return !r.can?(r.why||''):o.length?'You need '+(o.length>1?o.slice(0,-1).join(', ')+' and '+o[o.length-1]:o[0])+'.':'';};
function shp3Paint(){if(SHP3.paint&&SHP3.id)SHP3.paint();}
function shp3Close(){if(!SHP3.id)return;SHP3.id=null;SHP3.el.hidden=true;S.paused=false;const a=document.activeElement;if(a&&a.blur)a.blur();}
function shp3Open(v){const V=vendors[v],K=SHP3_KEEP[v]||{};if(!V)return;const el=SHP3.el;shopV=v;Object.assign(SHP3,{id:v,tab:0,k:'',n:1,said:''});S.paused=true;setTxt($('shp3Name'),V.name);
  setTxt($('shp3Sub'),String(V.sub||'').replace(/<[^>]+>/g,'').replace(/(^|\s)"/g,'$1“').replace(/"/g,'”'));
  const wc=$('shp3Who');let ok=false;if(K.who)try{headIcon(K.who,wc);ok=true;}catch(e){}wc.style.display=ok?'':'none';
  el.classList.remove('pick');el.hidden=false;shp3Paint();$('shp3Grid').scrollTop=0;SFX.page&&SFX.page();v3Tell('shop',{id:v});}
if(V3.on){
{const css=document.createElement('style');css.textContent=`
#shp3{width:min(820px,95vw)!important;height:min(520px,calc(100dvh - 24px))}#shp3 .hd{min-width:0;flex:1}#shp3Who{width:52px;height:52px;flex:none;image-rendering:pixelated;background:#2a1a0e;box-shadow:0 0 0 2px #8a5a2a}#shp3Sub{font-size:13px;color:var(--dim);line-height:1.25}
#shp3 .pur{flex:none;display:flex;align-items:center;gap:6px;font-size:18px;color:#ffd27a;font-variant-numeric:tabular-nums}#shp3 .coin{display:inline-block;width:12px;height:12px;border-radius:50%;background:#f0b040;box-shadow:inset -2px -2px 0 #b8761e,inset 2px 2px 0 #ffe08a,0 0 0 2px #1a0e06;flex:none}
#shp3Tabs{flex:none;display:flex;gap:4px;margin-bottom:8px}#shp3Tabs .k3{min-height:36px;min-width:84px}
#shp3 .two{flex:1 1 auto;min-height:0;display:grid;grid-template-columns:minmax(0,1fr) 280px;gap:12px}#shp3Grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(104px,1fr));grid-auto-rows:min-content;gap:6px;padding:2px}
#shp3 .c3{position:relative;display:flex;flex-direction:column;align-items:center;gap:4px;min-height:104px;min-width:0;padding:9px 5px 7px;border:0;background:#3a2412;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 3px #6c4424;font-size:12px;line-height:1.15;text-align:center;touch-action:pan-y}
#shp3 .c3 img,#shp3 .c3 .no{width:40px;height:40px;object-fit:contain;image-rendering:pixelated}#shp3 .no{display:grid;place-items:center;color:#8a6a44;font-size:22px;background:rgba(0,0,0,.22)}#shp3 .c3 span{overflow-wrap:anywhere;flex:1}#shp3 .c3 b{display:flex;align-items:center;gap:5px;font-weight:400;font-size:14px;color:#ffd27a}
#shp3 .c3.no3{color:#b8a488}#shp3 .c3.no3 img{opacity:.6}#shp3 .c3.no3 b{color:#ff9474}#shp3 .c3.had b{color:#a6db78}#shp3 .c3.on{box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #ffd27a;background:#5a3a1a}#shp3 .c3:hover{filter:brightness(1.12)}#shp3 .none{grid-column:1/-1;color:var(--dim);font-size:14px;padding:18px 8px;text-align:center}
#shp3Side{background:rgba(0,0,0,.24);box-shadow:inset 0 0 0 2px #1a0e06;padding:12px;display:flex;flex-direction:column;gap:8px;box-sizing:border-box}#shp3Side .big{display:flex;gap:10px;align-items:center}#shp3Side .big img,#shp3Side .big .no{width:60px;height:60px;object-fit:contain;image-rendering:pixelated;background:rgba(0,0,0,.28);flex:none}
#shp3Side h3{margin:0;font-family:var(--font-display);font-weight:400;font-size:18px;line-height:1.1;color:var(--ember)}#shp3Side p{color:var(--bone);font-size:14px;line-height:1.35;margin:0}#shp3Side .own{color:var(--dim);font-size:13px}#shp3Side .own.new{color:#a6db78}
#shp3Side .nd{display:flex;align-items:center;gap:8px;font-size:14px}#shp3Side .nd img{width:26px;height:26px;image-rendering:pixelated}#shp3Side .nd span{flex:1;min-width:0}#shp3Side .nd b{font-weight:400;color:#a6db78}#shp3Side .nd.n b{color:#ff9474}
#shp3Side .how{margin-top:auto;display:flex;flex-direction:column;gap:6px}#shp3Side .qty{display:flex;align-items:center;gap:6px;font-size:16px}#shp3Side .qty b{min-width:32px;text-align:center;font-weight:400}#shp3Side .qty .k3{min-width:44px}#shp3Side .why{font-size:14px;color:#ffb48a}
#shp3 .do{display:flex;align-items:center;justify-content:center;gap:8px;min-height:50px;font-size:17px}#shp3 .do:not(:disabled){background:#9a5a1e;box-shadow:inset 0 0 0 2px #1a0e06,inset 0 0 0 4px #ffc060}#shp3Back{display:none}
@media (max-width:680px){#shp3{height:calc(100dvh - 24px)}#shp3 .two{grid-template-columns:minmax(0,1fr)}#shp3Side{display:none}#shp3.pick #shp3Side{display:flex}#shp3.pick #shp3Grid,#shp3.pick #shp3Tabs{display:none!important}#shp3.pick #shp3Back{display:inline-block}#shp3 .p3f .k3{flex:1}#shp3 .c3{min-height:108px}}
@media (max-height:460px){#shp3{height:calc(100dvh - 12px)}#shp3Who,#shp3Sub{display:none}#shp3Tabs{margin-bottom:4px}#shp3Side{padding:8px;gap:5px}#shp3Side .big img,#shp3Side .big .no{width:40px;height:40px}#shp3 .do{min-height:44px}}`;document.head.appendChild(css);
  const el=document.createElement('div');el.className='sheet p3';el.id='shp3';el.hidden=true;el.setAttribute('role','dialog');el.setAttribute('aria-label','Shop');SHP3.el=el;
  el.innerHTML=`<div class="p3h"><canvas id="shp3Who" width="64" height="64"></canvas><div class="hd"><h2 id="shp3Name"></h2><div id="shp3Sub"></div></div><div class="pur"><i class="coin"></i><span id="shp3Purse"></span></div></div>
    <div id="shp3Tabs"><button class="k3" data-t="0">Buy</button><button class="k3" data-t="1">Sell</button></div><div class="two"><div class="p3b" id="shp3Grid"></div><div class="p3b" id="shp3Side"></div></div>
    <div class="p3f"><button class="k3" id="shp3Back">Back</button><span class="sp"></span><button class="k3" id="shp3Close">Leave</button></div>`;document.body.appendChild(el);
  const html=s=>String(s).replace(/<[^>]+>/g,'').replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c])),pic=(r,a)=>{const s=shp3Pic(r);return s?`<img src="${s}" alt="">`:`<span class="no" aria-hidden="true">${html(r.name).slice(0,1)}</span>`;};
  const key=r=>r.k+'|'+r.name,cur=()=>SHP3.rows.find(r=>key(r)===SHP3.k),had=r=>!r.can&&/^(already|you fish with it|as good as it gets|done|yours)/i.test(r.desc||'');
  const word=r=>had(r)?'Yours':r.price?`<i class="coin"></i>${r.price}`:html(r.btn||'Free');
  SHP3.paint=()=>{const all=shp3Rows(),sell=all.filter(shp3Sell),two=sell.length>0&&sell.length<all.length;if(!two)SHP3.tab=0;SHP3.rows=!two?all:SHP3.tab?sell:all.filter(r=>!shp3Sell(r));
    $('shp3Tabs').style.display=two?'':'none';for(const b of $('shp3Tabs').children){b.classList.toggle('on',+b.dataset.t===SHP3.tab);b.setAttribute('aria-pressed',+b.dataset.t===SHP3.tab);}setTxt($('shp3Purse'),S.coins);
    if(!cur()){SHP3.k=SHP3.rows[0]?key(SHP3.rows[0]):'';SHP3.n=1;}const ae=document.activeElement,fk=ae&&el.contains(ae)?(ae.dataset.k?`[data-k="${CSS.escape(ae.dataset.k)}"]`:ae.id?'#'+ae.id:''):'';
    $('shp3Grid').innerHTML=SHP3.rows.map(r=>`<button class="c3${key(r)===SHP3.k?' on':''}${had(r)?' had':shp3Can(r)?'':' no3'}" data-k="${html(key(r))}">${pic(r)}<span>${html(r.name)}</span><b>${word(r)}</b></button>`).join('')||'<div class="none">Nothing on the shelf today.</div>';side();
    if(fk){const f=el.querySelector(fk);if(f&&!f.disabled)f.focus({preventScroll:true});}};
  const side=()=>{const r=cur(),E=$('shp3Side');if(!r){E.innerHTML='';return;}const m=shp3Max(r);SHP3.n=Math.max(1,Math.min(SHP3.n,m||1));const n=SHP3.n,own=shp3Own(r),why=shp3Why(r);
    E.innerHTML=`<div class="big">${pic(r)}<h3>${html(r.name)}</h3></div><p>${html(r.desc||'')}</p>${SHP3.said?`<div class="own new">${SHP3.said}</div>`:own!=null?`<div class="own">You have ${own}.</div>`:''}${shp3Needs(r).map(([k,q])=>{const h=inv(k),i=ITEMS[k]&&u37IconOK(ITEMS[k].icon)?iconOf(ITEMS[k].icon):'';return `<div class="nd${h<q*n?' n':''}">${i?`<img src="${i}" alt="">`:''}<span>${html((ITEMS[k]||{name:k}).name)}</span><b>${h}/${q*n}</b></div>`;}).join('')}
      <div class="how">${why?`<div class="why">${html(why)}</div>`:''}${m>1?`<div class="qty"><button class="k3" id="shp3Less" aria-label="One fewer"${n<2?' disabled':''}>-</button><b>${n}</b><button class="k3" id="shp3More" aria-label="One more"${n>=m?' disabled':''}>+</button><button class="k3" id="shp3Max">All ${m}</button></div>`:''}<button class="k3 do" id="shp3Buy"${m?'':' disabled'}>${had(r)?'Yours':html(r.btn||'Buy')+(r.price?` <i class="coin"></i>${r.price*n}`:'')}</button></div>`;};
  const buy=()=>{const r=cur();if(!r||!shp3Max(r))return;const id=SHP3.id,g=shp3Buy(r,SHP3.n);if(!g){SFX.deny&&SFX.deny();return;}SHP3.said=shp3Sell(r)?'Sold.':r.price?(g>1?`Bought ${g}.`:'Bought.'):'';SHP3.n=1;
    // (a row can open something else: the plans, the ledger. That one is on top now)
    const over=()=>{if(SHP3.id===id&&[...document.querySelectorAll('.sheet:not([hidden])')].some(q=>q!==el)){SHP3.id=null;el.hidden=true;S.paused=true;}};over();setTimeout(over,80);if(SHP3.id===id)shp3Paint();};
  el.addEventListener('click',e=>{const t=e.target.closest&&e.target.closest('button');if(!t||t.disabled)return;const d=t.dataset;
    if(d.k){if(SHP3.k!==d.k){SHP3.n=1;SHP3.said='';}SHP3.k=d.k;SFX.click&&SFX.click();el.classList.add('pick');shp3Paint();$('shp3Side').scrollTop=0;}
    else if(d.t){SHP3.tab=+d.t;SHP3.k='';SHP3.said='';SFX.page&&SFX.page();shp3Paint();$('shp3Grid').scrollTop=0;}
    else if(t.id==='shp3Buy')buy();else if(t.id==='shp3Less'||t.id==='shp3More'||t.id==='shp3Max'){const m=shp3Max(cur());SHP3.n=t.id==='shp3Max'?m:Math.max(1,Math.min(m,SHP3.n+(t.id==='shp3More'?1:-1)));SFX.click&&SFX.click();side();const f=$(t.id);if(f&&!f.disabled)f.focus({preventScroll:true});}
    else if(t.id==='shp3Back')el.classList.remove('pick');else if(t.id==='shp3Close')shp3Close();});
  addEventListener('keydown',e=>{const c=e.code;if(el.hidden||/^F\d+$/.test(c)||e.ctrlKey||e.metaKey)return;const hit=id=>{const b=$(id);if(b&&!b.disabled&&b.offsetParent)b.click();};
    if(c==='Escape'||c==='Tab'||c==='KeyE'||c==='KeyX'){if(el.classList.contains('pick')&&$('shp3Back').offsetParent)el.classList.remove('pick');else shp3Close();}
    else if(c==='KeyB')buy();else if(c==='Equal'||c==='NumpadAdd')hit('shp3More');else if(c==='Minus'||c==='NumpadSubtract')hit('shp3Less');else if(c==='KeyQ'||c==='BracketRight')hit2();
    else if(sto3Nav(el,e)){}else if(c==='Enter'||c==='Space'){const a=document.activeElement;if(a&&el.contains(a)&&a.click)a.click();}else return;e.preventDefault();e.stopImmediatePropagation();},true);
  const hit2=()=>{const b=$('shp3Tabs').querySelector('.k3:not(.on)');if(b&&b.offsetParent)b.click();};
}
// every door to a shop leads here; the benches keep their own screen
{const _os=openShop;openShop=function(v){if(!vendors[v]||(typeof CRAFT_VENDORS!=='undefined'&&CRAFT_VENDORS.has(v)))return _os.apply(this,arguments);shp3Open(v);};}
{const _rs=renderShop;renderShop=function(){if(SHP3.id){shp3Paint();return;}return _rs.apply(this,arguments);};}
// the morning slip ("Sold overnight", shipbin.js) stops the clock once, when it opens; a note, a scene or a shop that closes behind it started it again.
// Now the day waits as long as the slip is up, and when it goes and something else still lies open there, it waits for that too
{const slip=()=>{const s=$('saleSlip');return !!s&&!s.hidden;},_u=update;update=function(){if(slip()){S.paused=true;return;}return _u.apply(this,arguments);};
  if($('saleSlip'))new MutationObserver(()=>{if(!slip()&&S.mode==='play'&&document.querySelector('.sheet:not([hidden])'))S.paused=true;}).observe($('saleSlip'),{attributes:true,attributeFilter:['hidden']});}
v3Part('shop');
}
