#!/usr/bin/env node
/* Find slides whose content does not fit the 1280x720 canvas.

     node scripts/check-slides.js                 # every built deck in chapters/
     node scripts/check-slides.js 07              # one lecture
     node scripts/check-slides.js 07 --shots out/ # also save a PNG of every slide

   reveal.js has a fixed canvas and, unlike Beamer, nothing that shrinks or
   breaks an overfull slide: content just runs off the bottom. This opens each
   built deck in headless Chromium at exactly the canvas size, visits every
   slide, and measures the lowest and rightmost rendered content.

   It reports, per slide:
     OVERFLOW  content passes the safe area (bottom margin kept clear for the
               slide number). Fix by trimming, a density class (.smaller, then
               .dense), or splitting the slide -- in that order of preference.
     TIGHT     fits with under 12px to spare; one edit away from overflowing.
     IMG       an image failed to load.
     PENDING   a generated illustration is still a placeholder (informational).

   Exit status is non-zero if any slide overflows or any image is missing, so
   this can gate a deploy. Requires Playwright (preinstalled in Claude Code
   cloud sessions; otherwise `npm i -D playwright && npx playwright install chromium`).
*/
const fs = require('fs');
const path = require('path');
const { chromium } = require('playwright');

const ROOT = path.resolve(__dirname, '..');
const DIR = path.join(ROOT, 'chapters');
const W = 1280, H = 720, SAFE_BOTTOM = 28, SAFE_RIGHT = 40, TIGHT = 12;

(async () => {
  const args = process.argv.slice(2);
  const shotsAt = args.indexOf('--shots');
  const shots = shotsAt >= 0 ? path.resolve(args[shotsAt + 1]) : null;
  const want = args.filter((a, i) => !a.startsWith('--') && i !== shotsAt + 1 || (shotsAt < 0 && !a.startsWith('--')));
  const decks = fs.readdirSync(DIR).filter(f => /^\d\d_.*-slides\.html$/.test(f))
    .filter(f => !want.length || want.includes(f.slice(0, 2))).sort();
  if (!decks.length) { console.error('no built decks found; run scripts/build-chapters.sh first'); process.exit(2); }
  if (shots) fs.mkdirSync(shots, { recursive: true });

  const browser = await chromium.launch();
  let bad = 0;
  for (const deck of decks) {
    const page = await browser.newPage({ viewport: { width: W, height: H } });
    await page.goto('file://' + path.join(DIR, deck));
    await page.waitForFunction(() => window.Reveal && Reveal.isReady());
    await page.evaluate(() => document.fonts.ready);
    // measure and photograph each slide fully built: hidden steps still need room
    await page.addStyleTag({ content: '.reveal .fragment { opacity: 1 !important; visibility: visible !important; }' });
    await page.evaluate(() => document.querySelectorAll('details.answer').forEach(d => { d.open = true; }));
    const n = await page.evaluate(() => Reveal.getSlides().length);
    const rows = [];
    for (let i = 0; i < n; i++) {
      const r = await page.evaluate(([i, H, W]) => {
        const s = Reveal.getSlides()[i];
        const idx = Reveal.getIndices(s);
        Reveal.slide(idx.h, idx.v);
        s.querySelectorAll('details.answer').forEach(d => { d.open = true; });
        const top = s.getBoundingClientRect().top, left = s.getBoundingClientRect().left;
        let bottom = 0, right = 0, culprit = '';
        for (const el of s.querySelectorAll('*')) {
          if (el.closest('aside.notes') || el.closest('svg') && el.tagName !== 'svg') continue;
          const cs = getComputedStyle(el);
          if (cs.display === 'none' || cs.visibility === 'hidden') continue;
          const b = el.getBoundingClientRect();
          if (!b.width || !b.height) continue;
          if (b.bottom - top > bottom) { bottom = b.bottom - top; culprit = el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.split(' ')[0] : ''); }
          if (b.right - left > right) right = b.right - left;
        }
        const h = s.querySelector('h1, h2');
        return {
          title: h ? h.textContent.trim() : '(untitled)',
          bottom: Math.round(bottom), right: Math.round(right), culprit,
          broken: [...s.querySelectorAll('img')].filter(im => im.complete && !im.naturalWidth).map(im => im.getAttribute('src')),
          pending: s.querySelectorAll('img[src*="/gen/"]').length && [...s.querySelectorAll('img[src*="/gen/"]')].filter(im => im.classList.contains('pending')).length,
          cls: s.className,
        };
      }, [i, H, W]);
      await page.waitForTimeout(shots ? 60 : 0);
      if (shots) await page.screenshot({ path: path.join(shots, `${deck.slice(0, 2)}-${String(i + 1).padStart(2, '0')}.png`) });
      const over = Math.max(r.bottom - (H - SAFE_BOTTOM), r.right - (W - SAFE_RIGHT));
      let flag = '';
      const axis = r.bottom - (H - SAFE_BOTTOM) >= r.right - (W - SAFE_RIGHT) ? `bottom, ${r.culprit}` : 'right edge';
      if (over > 0) flag = `OVERFLOW +${over}px (${axis})`;
      else if (over > -TIGHT) flag = `TIGHT ${-over}px spare`;
      if (r.broken.length) flag += ` IMG ${r.broken.join(', ')}`;
      if (r.pending) flag += ` PENDING x${r.pending}`;
      if (over > 0 || r.broken.length) bad++;
      rows.push({ i: i + 1, title: r.title, flag: flag.trim(), build: /\bbuild\b/.test(r.cls), density: /\bdense\b/.test(r.cls) ? 'dense' : /\bsmaller\b/.test(r.cls) ? 'smaller' : '' });
    }
    await page.close();
    const flagged = rows.filter(r => r.flag);
    const tiers = rows.reduce((a, r) => (r.density && (a[r.density] = (a[r.density] || 0) + 1), a), {});
    console.log(`\n${deck}: ${n} slides, ${rows.filter(r => /OVERFLOW/.test(r.flag)).length} overflowing` +
      `, density classes: ${JSON.stringify(tiers)}, stepped (.build): ${rows.filter(r => r.build).length}`);
    for (const r of flagged) console.log(`  ${String(r.i).padStart(3)}  ${r.title.slice(0, 52).padEnd(52)}  ${r.density.padEnd(7)} ${r.flag}`);
  }
  await browser.close();
  process.exit(bad ? 1 : 0);
})();
