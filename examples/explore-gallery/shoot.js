// Screenshot the 12 new predecessor stops (stage element only).
// Run from repo root: node examples/explore-gallery/shoot.js
// Then: python3 examples/explore-gallery/normalize.py
const path = require('path');
const { chromium } = require(path.join(__dirname, '..', '..', '.tools', 'node_modules', 'playwright-core'));
const PAGES = ['dashboard', 'chat', 'product', 'mobile'];
const ERAS = ['1995', '2000', '2005'];
(async () => {
  const exe = path.join(__dirname, '..', '..', '.tools', 'browsers',
    'chromium_headless_shell-1260', 'chrome-headless-shell-linux64', 'chrome-headless-shell');
  const browser = await chromium.launch({ executablePath: exe, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1000, height: 1600 }, deviceScaleFactor: 1 });
  let n = 0;
  for (const concept of PAGES) {
    await page.goto('file://' + path.join(__dirname, concept + '-eras.html'));
    await page.waitForTimeout(200);
    const btns = page.locator('nav.switcher button');
    if (await btns.count() !== ERAS.length) throw new Error(concept + ': expected 3 switcher buttons');
    for (let i = 0; i < ERAS.length; i++) {
      await btns.nth(i).click();
      await page.waitForTimeout(150);
      const out = path.join(__dirname, 'screenshots-raw', concept + '-' + ERAS[i] + '.png');
      await page.locator('.render:not([hidden])').first().screenshot({ path: out });
      console.log(concept + '-' + ERAS[i] + '.png');
      n++;
    }
  }
  await browser.close();
  console.log('done', n);
})();
