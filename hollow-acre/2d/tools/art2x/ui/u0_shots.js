/* U0 shots and checks (round 2): render every U0 page (u0_pages.py) at its screen size (desktop 1280x720 at DPR 1, the
   phone 390x844 at DPR 2) and measure, in css px, from the DOM:
   - touch targets ("hit"), their overlaps;
   - every text: its size, the colour behind it (its nearest ancestor with an opaque background short of the page: text
     straight on the world has none) and its contrast; whether it is VISIBLE, reachable by SCROLL (inside a scrolling list
     whose "more below" cue shows), or HIDDEN (clipped, off screen);
   - text that runs out of its own button or card (either way);
   - every image's scale against its natural size (art at 1x; on the phone also exactly 1/2, which is 1:1 device px);
   - the data each state must follow: recipe cards (have/need -> the dot), the make buttons, Buy (price against coins),
     the toolbar (hotbar length against the bag's top row), a chest's kinds, what a filtered list shows.
   A page with a scrolling list is also captured whole (<page>_full.png), the list let out to its full length.
   Usage: node u0_shots.js <kit dir> <out dir> */
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const KIT = process.argv[2], OUT = process.argv[3];
fs.mkdirSync(OUT, {recursive: true});
const pages = fs.readdirSync(KIT).filter(f => f.endsWith('.html')).sort();
const measure = () => {
  const lum = c => { const m = c.match(/[\d.]+/g).map(Number); const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); };
    return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]); };
  const ratio = (a, b) => { const A = lum(a), B = lum(b); return (Math.max(A, B) + .05) / (Math.min(A, B) + .05); };
  const bgOf = el => { for (let e = el; e && e !== document.body; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor;
      const m = c.match(/[\d.]+/g); if (m && (m.length < 4 || +m[3] > .9)) return c; } return null; };
  const W = innerWidth, H = innerHeight, out = {hits: [], texts: [], off: [], clip: [], imgs: [], data: {}};
  const vis = (el, r) => {   // 'v' visible, 's' reachable by scrolling a list, 'h' hidden
    for (let e = el.parentElement; e && e !== document.body; e = e.parentElement) {
      const cs = getComputedStyle(e); if (cs.overflowY === 'visible' && cs.overflowX === 'visible') continue;
      const pr = e.getBoundingClientRect();
      if (r.bottom > pr.bottom + 1 || r.top < pr.top - 1 || r.right > pr.right + 1 || r.left < pr.left - 1)
        return ((cs.overflowY === 'auto' || cs.overflowY === 'scroll') && e.scrollHeight > e.clientHeight + 1) ? 's' : 'h';
    }
    return (r.bottom > H + 1 || r.right > W + 1 || r.left < -1 || r.top < -1) ? 'h' : 'v';
  };
  document.querySelectorAll('.hit').forEach(e => { const r = e.getBoundingClientRect(); if (!r.width || !r.height) return;
    const v = vis(e, r); if (v === 'v') out.hits.push([Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height), (e.innerText || e.className).slice(0, 24)]);
    let w = 0; e.querySelectorAll('*').forEach(c => { if ([...c.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) { const cr = c.getBoundingClientRect(); w = Math.max(w, cr.right - r.right, r.left - cr.left, cr.bottom - r.bottom, r.top - cr.top); } });
    if ([...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) { const rg = document.createRange(); rg.selectNodeContents(e); const tr = rg.getBoundingClientRect(); w = Math.max(w, tr.right - r.right, r.left - tr.left, tr.bottom - r.bottom, r.top - tr.top); }
    if (w > 1) out.clip.push((e.innerText || '').slice(0, 24) + ' +' + Math.round(w)); });
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = walker.nextNode())) { const t = n.textContent.trim(); if (!t) continue; const el = n.parentElement; const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const r = el.getBoundingClientRect(); const bg = bgOf(el); const v = vis(el, r);
    out.texts.push([t, parseFloat(cs.fontSize), bg ? +ratio(cs.color, bg).toFixed(2) : -1, v, el.closest('.more') ? 1 : 0, el.closest('.kbd') ? 1 : 0, el.closest('.lbl,.edge') ? 1 : 0]);
    if (v === 'h' && !el.closest('.scroll')) out.off.push(t.slice(0, 30)); }
  document.querySelectorAll('img').forEach(im => { const r = im.getBoundingClientRect(); if (!im.naturalWidth || !r.width) return;
    out.imgs.push([im.getAttribute('src'), +(r.width / im.naturalWidth).toFixed(3), +(r.height / im.naturalHeight).toFixed(3), vis(im, r)]); });
  const D = out.data;
  // the icons of the controls (an icon-only button is matched by its picture)
  D.hitIcons = [...document.querySelectorAll('.hit')].filter(e => { const r = e.getBoundingClientRect(); return r.width && vis(e, r) !== 'h'; })
    .flatMap(e => [...e.querySelectorAll('img')].map(i => i.getAttribute('src')));
  D.iconOnly = [...document.querySelectorAll('.btn.hit')].filter(e => !e.innerText.trim()).map(e => { const i = e.querySelector('img'); return i ? i.getAttribute('src') : ''; });
  const bagEl = document.querySelector('[data-bag]');
  D.bag = bagEl ? [bagEl.querySelectorAll('.slot:not(.lock)').length, bagEl.querySelectorAll('.slot.lock').length] : null;
  D.edges = [...document.querySelectorAll('[data-edge]')].map(l => l.dataset.edge);
  D.moreOk = [...document.querySelectorAll('.more')].filter(m => getComputedStyle(m).display !== 'none').length;
  D.overflow = [...document.querySelectorAll('.scroll')].filter(e => e.scrollHeight > e.clientHeight + 1).length;
  D.cards = [...document.querySelectorAll('[data-card]')].map(c => [c.dataset.card, c.dataset.state, JSON.parse(c.dataset.have), JSON.parse(c.dataset.need),
    !!c.querySelector('.good'), c.dataset.kind]);
  D.make = [...document.querySelectorAll('[data-make]')].map(b => [+b.dataset.make, b.classList.contains('off'), b.innerText]);
  D.buy = [...document.querySelectorAll('[data-price]')].map(b => [+b.dataset.price, b.classList.contains('off')]);
  D.coins = +document.body.dataset.coins;
  const hb = document.querySelector('[data-hotbar]'); D.hotbar = hb ? [+hb.dataset.hotbar, hb.querySelectorAll('.slot').length] : null;
  const tr = document.querySelector('[data-toprow]'); D.toprow = tr ? +tr.dataset.toprow : null;
  const kd = document.querySelector('[data-kinds]'); D.kinds = kd ? [+kd.dataset.kinds, kd.innerText] : null;
  D.filtered = [...document.querySelectorAll('[data-filtered]')].map(g => [g.dataset.filtered, [...g.querySelectorAll('[data-kind]')].map(c => c.dataset.kind),
    (document.querySelector('[data-filter].on') || {dataset: {}}).dataset.filter]);
  D.legend = [...document.querySelectorAll('[data-legend]')].map(l => l.dataset.legend);
  D.marks = [...document.querySelectorAll('[data-mark]')].map(l => l.dataset.mark);
  D.more = [...document.querySelectorAll('.more')].filter(m => getComputedStyle(m).display !== 'none').map(m => { const r = m.getBoundingClientRect(); return r.bottom <= H && r.top >= 0; });
  D.scrolls = document.querySelectorAll('.scroll').length;
  return out;
};
(async () => {
  const b = await chromium.launch(); const res = {};
  for (const f of pages) {
    const phone = f.includes('_p_');
    const ctx = await b.newContext(phone ? {viewport: {width: 390, height: 844}, deviceScaleFactor: 2} : {viewport: {width: 1280, height: 720}, deviceScaleFactor: 1});
    const pg = await ctx.newPage();
    await pg.goto('file://' + path.resolve(KIT, f)); await pg.evaluate(() => document.fonts.ready); await pg.waitForTimeout(150);
    await pg.screenshot({path: path.join(OUT, f.replace('.html', '.png'))});
    res[f] = await pg.evaluate(measure);
    if (res[f].data.scrolls) {      // the whole scroll: the lists let out to their full length
      await pg.evaluate(() => { document.body.style.height = 'auto'; document.body.style.overflow = 'visible';
        document.querySelectorAll('.scroll').forEach(e => { const extra = e.scrollHeight - e.clientHeight; e.style.height = 'auto'; e.style.overflow = 'visible';
          for (let p = e.parentElement; p && p !== document.body; p = p.parentElement) if (p.style.height) p.style.height = (parseFloat(p.style.height) + extra) + 'px'; });
        document.querySelectorAll('.more').forEach(m => m.style.display = 'none');
        // a sheet over a list goes below it in the whole capture (never over the list)
        const others = [...document.querySelectorAll('.panel')].filter(p => !p.classList.contains('sheet') && !p.closest('.sheet') && !p.parentElement.closest('.panel'));
        let bot = Math.max(...others.map(p => p.getBoundingClientRect().bottom));
        document.querySelectorAll('.panel.sheet').forEach(sh => { sh.style.top = bot + 'px'; bot += sh.getBoundingClientRect().height; });
        const h = Math.max(...[...document.querySelectorAll('.panel,.paper')].map(p => p.getBoundingClientRect().bottom)) + 8;
        document.body.style.height = h + 'px'; document.querySelectorAll('.world,.scrim').forEach(w => w.style.height = h + 'px'); });
      await pg.screenshot({path: path.join(OUT, f.replace('.html', '_full.png')), fullPage: true});
    }
    await ctx.close();
  }
  fs.writeFileSync(path.join(OUT, 'checks.json'), JSON.stringify(res));
  await b.close();
})();
