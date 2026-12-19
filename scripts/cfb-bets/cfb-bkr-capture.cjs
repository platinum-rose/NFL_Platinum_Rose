// CFB bets lane: READ-ONLY Bookmaker CFB board text capture via Andy's BKR Chrome (CDP 9222). Opens its own page, closes only it.
// node scripts\cfb-bets\cfb-bkr-capture.cjs (Windows only; tracked copy of scratch\cfb_bkr_text.cjs)   -> data/cfb-bets/books/bkr-<YYYYMMDD-HHMM>pt.txt (+ bkr-cfb-board-url.json on first find)
const fs = require('fs');
const { chromium } = require('playwright');
const NFL = JSON.parse(fs.readFileSync('data/generated/props/diagnostics/bkr-nfl-board-url.json', 'utf8'));
const nflUrl = NFL.url || NFL.board_url || Object.values(NFL).find(v => typeof v === 'string' && v.startsWith('https://be.bookmaker.eu'));
const URLF = 'data/cfb-bets/books/bkr-cfb-board-url.json';
const stamp = () => { const d = new Date(Date.now() - 8 * 3600e3).toISOString(); return d.slice(0, 10).replace(/-/g, '') + '-' + d.slice(11, 16).replace(':', '') + 'pt'; };
(async () => {
  const browser = await chromium.connectOverCDP('http://127.0.0.1:9222');
  const ctx = browser.contexts()[0];
  const page = await ctx.newPage();
  try {
    let saved = fs.existsSync(URLF) ? JSON.parse(fs.readFileSync(URLF, 'utf8')).url : null;
    await page.goto(saved || nflUrl, { waitUntil: 'domcontentloaded', timeout: 60000 });
    await page.waitForTimeout(7000);
    if (/front\/login/.test(page.url())) { console.log('LOGIN PAGE - ask Andy to sign in to the 9222 window'); return; }
    const links = await page.$$eval('a', as => as.map(a => ({ t: a.innerText.trim().replace(/\s+/g, ' '), h: a.href })).filter(x => /NCAAF|COLLEGE/i.test(x.t)));
    console.log('anchor links matching NCAAF/College:', JSON.stringify(links));
    if (!saved || !(await page.innerText('body')).includes('BOWL GAMES')) {
      if (links[0]?.h) await page.goto(links[0].h, { waitUntil: 'domcontentloaded' });
      else { // left nav is not anchors: click the NCAAF menu item on OUR page only (navigation, not a bet control)
        const item = page.locator('div,span,li', { hasText: /^NCAAF(\s*\d+)?$/ }).first();
        await item.click();
      }
      await page.waitForTimeout(7000);
      saved = page.url();
      fs.writeFileSync(URLF, JSON.stringify({ url: saved, found: new Date().toISOString(), how: links[0] ? 'anchor' : 'left-nav NCAAF item (ALL GAMES / GAME LINES)' }, null, 1));
      console.log('CFB board URL saved:', saved);
    }
    await page.mouse.wheel(0, 20000); await page.waitForTimeout(2500);
    await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight)); await page.waitForTimeout(2500);
    const text = (await page.innerText('body')).replace(/^USD [\d,]+(\.\d+)?$/m, 'USD [balance redacted]'); // never save account data
    const out = `data/cfb-bets/books/bkr-${stamp()}.txt`;
    fs.writeFileSync(out, text);
    console.log('URL', page.url(), '| chars', text.length, '| saved', out);
  } finally { await page.close(); }
  process.exit(0); // CDP connection keeps node alive; never browser.close() (Andy's capture Chrome)
})().catch(e => { console.error('ERR', e.message); process.exit(1); });
