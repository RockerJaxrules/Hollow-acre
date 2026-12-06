/* U0 shots and checks: render every U0 page (u0_pages.py) at its screen size (desktop 1280x720 at DPR 1, the phone
   390x844 at DPR 2) and measure, in css px, from the DOM:
   - touch targets: every element of class "hit" is 44x44 or more on the phone (32 on the desktop, where a mouse points);
   - no two hit targets overlap;
   - text size: every element with its own text is set at 20, 30 or 40 px (the pixel font at 2x, 3x, 4x: never smaller,
     never a fractional scale);
   - contrast: each text's colour against the background colour behind it (the nearest ancestor with one), WCAG ratio
     4.5:1 or more;
   - nothing runs off the screen.
   Usage: node u0_shots.js <kit dir> <out dir>   (writes <page>.png and checks.json) */
const {chromium} = require('playwright'); const fs = require('fs'); const path = require('path');
const KIT = process.argv[2], OUT = process.argv[3];
fs.mkdirSync(OUT, {recursive: true});
const pages = fs.readdirSync(KIT).filter(f => f.endsWith('.html')).sort();
const measure = () => {
  const lum = c => { const m = c.match(/[\d.]+/g).map(Number); const f = v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); };
    return .2126 * f(m[0]) + .7152 * f(m[1]) + .0722 * f(m[2]); };
  const ratio = (a, b) => { const A = lum(a), B = lum(b); return (Math.max(A, B) + .05) / (Math.min(A, B) + .05); };
  // the colour behind a text: its nearest ancestor with an opaque background, short of the page itself (text straight on
  // the world has no plate and is reported, never measured against black)
  const bgOf = el => { for (let e = el; e && e !== document.body; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor;
      const m = c.match(/[\d.]+/g); if (m && (m.length < 4 || +m[3] > .9)) return c; } return null; };
  const W = innerWidth, H = innerHeight, out = {hits: [], texts: [], off: []};
  out.clip = [];
  document.querySelectorAll('.hit').forEach(e => { const r = e.getBoundingClientRect(); if (r.width && r.height) out.hits.push([Math.round(r.left), Math.round(r.top), Math.round(r.width), Math.round(r.height), (e.innerText || e.className).slice(0, 24)]);
    // text that runs out of its own button or card
    let w = 0; e.querySelectorAll('*').forEach(c => { if (c.childNodes.length && [...c.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) { const cr = c.getBoundingClientRect(); w = Math.max(w, cr.right - r.right, r.left - cr.left, cr.bottom - r.bottom, r.top - cr.top); } });
    if ([...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) { const rg = document.createRange(); rg.selectNodeContents(e); const tr = rg.getBoundingClientRect(); w = Math.max(w, tr.right - r.right, r.left - tr.left, tr.bottom - r.bottom, r.top - tr.top); }
    if (w > 1) out.clip.push((e.innerText || '').slice(0, 24) + ' +' + Math.round(w)); });
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
  let n; while ((n = walker.nextNode())) { const t = n.textContent.trim(); if (!t) continue; const el = n.parentElement; const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none') continue;
    const r = el.getBoundingClientRect();
    const bg = bgOf(el);
    out.texts.push([t.slice(0, 30), parseFloat(cs.fontSize), bg ? +ratio(cs.color, bg).toFixed(2) : -1, Math.round(r.right), Math.round(r.bottom)]);
    if (r.right > W + 1 || r.bottom > H + 1 || r.left < -1) out.off.push(t.slice(0, 30)); }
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
    await ctx.close();
  }
  fs.writeFileSync(path.join(OUT, 'checks.json'), JSON.stringify(res));
  await b.close();
})();
