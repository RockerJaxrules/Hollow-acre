/* ================= W4, Chapter Three part F (story plan, chapter 3, beat 10): your grandmother. Dunn: "Your grandmother's the only
   one I ever saw leave. Took the night train, before you were born." Then Grandpa's album gives up its last sleeve, which looked
   empty: behind the card, a woman on a station platform with her suitcase, E. THE LAST TRAIN. SHE MADE IT. And June hands you
   the letters to Elias from her dead-letter box, all sealed, all postmarked COLDWATER. They stay sealed. Adults and objects. ===== */
const w4S8=()=>{if(!S.w4||typeof S.w4!=='object')S.w4={};return S.w4;};
const w4TitheOn8=()=>{try{return !!(S.st&&S.st.started&&!S.st.done);}catch(e){return false;}};
const w4Here8=id=>{try{const n=npcById(id);return !!(n&&!n.gone&&!n.dead);}catch(e){return false;}};
{const _t=talk;talk=function(n){const r=_t.apply(this,arguments);try{w4OnTalk8(n);}catch(e){console.warn('w4h',e);}return r;};}
function w4OnTalk8(n){if(!n||!n.def||isNight()||!w4TitheOn8())return;const line=$('talkLine'),box=$('talk');if(!line||!box||box.hidden)return;const s=w4S8(),id=n.def.id;
  const nm=typeof ldName==='function'?ldName(n):n.def.name.split(' ')[0];const add=t=>line.insertAdjacentHTML('beforeend',`<br><span class="ldsay">${t}</span>`);
  if(!s.granTold&&(s.intake||(S.saga&&S.saga.done&&S.saga.done.greyfield))&&(id==='dunn'||!w4Here8('dunn'))&&(id==='dunn'||!line.querySelector('.ldsay'))){s.granTold={d:S.day,n:nm};
    add(`“Your grandmother’s the only one I ever saw leave,” says ${nm}. “Took the night train, before you were born.”`);return;}
  if(id==='june'&&s.granTold&&!s.letters&&!s.lettersOpen&&s.mail&&!s.mailOpen){   /* after her envelope, never on the same talk */s.lettersOpen=1;add('“These came for Elias. Years of them,” says June. “I kept them in the dead-letter box. You’re next of kin.” She ties the string tighter before she hands them over.');}}
setInterval(()=>{try{const s=w4S8();if(!s.lettersOpen||S.mode!=='play'||!$('talk').hidden||(typeof RU!=='undefined'&&RU.on))return;s.lettersOpen=0;const n=npcById('june');
  sgtOpen(n?{x:n.x,z:n.z}:{x:P.x,z:P.z},w4Letters(),'“He never opened one,” says June.',{},()=>{s.letters=S.day;
    try{addLore('June gave me the letters to Elias from her dead-letter box, as next of kin: years of them, all sealed, all postmarked COLDWATER with a mining crest. I haven’t opened them.');}catch(e){}});}catch(e){}},400);
// the album's last sleeve, once Dunn has said it
if(typeof w4AlbumOpen==='function'){const _ao=w4AlbumOpen;w4AlbumOpen=function(){const s=w4S8();if(s.granTold&&s.album&&!s.gran){
    sgtOpen(rp('cabin',5.85,1.4),w4Gran(),'The album’s last sleeve looked empty. Behind the card, a photograph.',{},()=>{s.gran=S.day;
      try{if(typeof fearAdd==='function')fearAdd(1,'the last sleeve');}catch(e){}try{addLore('Behind the card in the album’s last sleeve: a woman on the platform at Marrow Halt with her suitcase. In Grandpa’s hand: E. The last train. She made it.');}catch(e){}});return;}
  return _ao.apply(this,arguments);};}
if(typeof leadsHtml==='function'){const _lh=leadsHtml;leadsHtml=function(){let h=_lh.apply(this,arguments);try{const s=w4S8(),rows=[];
    if(s.granTold)rows.push(`<p class="ldrow"><b>${s.granTold.n} said</b> My grandmother was the only one he ever saw leave. She took the night train, before I was born.${s.album&&!s.gran?' Grandpa’s album has a last sleeve.':''}</p>`);
    if(s.gran)rows.push('<p class="ldrow"><b>Grandpa’s album</b> E. The last train. She made it. (Marrow Halt, on the board behind her.)</p>');
    if(s.letters)rows.push('<p class="ldrow"><b>June gave me</b> Grandpa’s letters, all sealed, all postmarked COLDWATER.</p>');
    if(rows.length)h=h.replace(/(<h4>To follow<\/h4>)(<p class="jsub">Nothing right now\.<\/p>)?/,'$1'+rows.join(''));}catch(e){}return h;};}
window.__w4h={s:w4S8};
