// Screenshot .stage per era. Run from repo root: node examples/site-eras/shoot.js
// Uses the shared .tools playwright-core + headless chromium (same pattern as .tools/shoot.js).
const path = require('path');
const { chromium } = require(path.join(__dirname, '..', '..', '.tools', 'node_modules', 'playwright-core'));
const SHOTS = [
  'site-1995-html.png',
  'site-2000-portal.png',
  'site-2005-web2.png',
  'site-2008-mobile.png',
  'site-2011-skeuo.png',
  'site-2015-flat.png',
  'site-2021-saas.png',
  'site-ai-default.png',
  'site-2026-cream.png',
  'site-directed.png',
];
(async () => {
  const exe = path.join(__dirname, '..', '..', '.tools', 'browsers',
    'chromium_headless_shell-1260', 'chrome-headless-shell-linux64', 'chrome-headless-shell');
  const browser = await chromium.launch({ executablePath: exe, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1000, height: 1400 }, deviceScaleFactor: 1 });
  await page.goto('file://' + path.join(__dirname, 'index.html'));
  await page.waitForTimeout(600);
  const btns = page.locator('nav.switcher button');
  const n = await btns.count();
  if (n !== SHOTS.length) throw new Error(`expected ${SHOTS.length} switcher buttons, got ${n}`);
  for (let i = 0; i < n; i++) {
    const label = (await btns.nth(i).innerText()).replace(/\s+/g, ' ').trim();
    await btns.nth(i).click();
    await page.waitForTimeout(500);
    await page.locator('.stage').first().screenshot({ path: path.join(__dirname, 'screenshots', SHOTS[i]) });
    console.log(SHOTS[i], '<-', label);
  }
  await browser.close();
  console.log('done', SHOTS.length);
})();
