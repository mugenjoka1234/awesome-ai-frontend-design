// Headless verification: tabs, slider, buttons, keyboard, swipe, images,
// phone overflow, embed variants, predecessor switchers.
// Run from repo root: node examples/explore-gallery/verify.js
const path = require('path');
const { chromium } = require(path.join(__dirname, '..', '..', '.tools', 'node_modules', 'playwright-core'));
let fails = 0;
function check(name, ok, extra) {
  console.log((ok ? 'PASS' : 'FAIL') + ' ' + name + (extra ? ' — ' + extra : ''));
  if (!ok) fails++;
}
(async () => {
  const exe = path.join(__dirname, '..', '..', '.tools', 'browsers',
    'chromium_headless_shell-1260', 'chrome-headless-shell-linux64', 'chrome-headless-shell');
  const browser = await chromium.launch({ executablePath: exe, args: ['--no-sandbox'] });
  const page = await browser.newPage({ viewport: { width: 1000, height: 1400 } });
  const errors = [];
  page.on('pageerror', e => errors.push(String(e)));
  await page.goto('file://' + path.join(__dirname, 'index.html'));
  await page.waitForTimeout(600);

  const meta = () => page.locator('.xg-meta').innerText();
  const imgOk = () => page.evaluate(() => {
    const i = document.querySelector('.xg-figure img');
    return i.complete && i.naturalWidth > 0 ? i.getAttribute('src') : null;
  });
  check('initial stop is Directed (9 of 9)', (await meta()).includes('STOP 9 OF 9'), await meta());
  check('initial image resolves', !!(await imgOk()), await imgOk());

  await page.locator('.xg-prev').click(); await page.waitForTimeout(250);
  check('prev button -> cream (8 of 9)', (await meta()).includes('STOP 8 OF 9'));
  await page.locator('.xg-next').click(); await page.waitForTimeout(250);
  check('next button -> directed (9 of 9)', (await meta()).includes('STOP 9 OF 9'));
  check('next disabled at last stop', await page.locator('.xg-next').isDisabled());

  await page.evaluate(() => {
    const s = document.querySelector('.xg-slider input');
    s.value = 0; s.dispatchEvent(new Event('input', { bubbles: true }));
  });
  await page.waitForTimeout(250);
  check('slider -> 1995 (1 of 9)', (await meta()).includes('STOP 1 OF 9'));
  check('prev disabled at first stop', await page.locator('.xg-prev').isDisabled());

  await page.evaluate(() => document.body.focus());
  await page.keyboard.press('ArrowRight'); await page.waitForTimeout(250);
  check('keyboard ArrowRight -> 2000 (2 of 9)', (await meta()).includes('STOP 2 OF 9'));
  await page.keyboard.press('ArrowLeft'); await page.waitForTimeout(250);
  check('keyboard ArrowLeft -> 1995 (1 of 9)', (await meta()).includes('STOP 1 OF 9'));

  await page.evaluate(() => {
    const f = document.querySelector('.xg-figure');
    f.dispatchEvent(new PointerEvent('pointerdown', { clientX: 300, bubbles: true }));
    f.dispatchEvent(new PointerEvent('pointerup', { clientX: 180, bubbles: true }));
  });
  await page.waitForTimeout(250);
  check('swipe left -> next era (2 of 9)', (await meta()).includes('STOP 2 OF 9'));

  const tabs = page.locator('.xg-tabs button');
  check('five concept tabs', await tabs.count() === 5);
  for (let i = 0; i < 5; i++) {
    await tabs.nth(i).click(); await page.waitForTimeout(300);
    check('tab ' + i + ' image resolves', !!(await imgOk()), await imgOk());
  }
  // predecessor caption shows on dashboard 1995
  await tabs.nth(1).click();
  await page.evaluate(() => {
    const s = document.querySelector('.xg-slider input');
    s.value = 0; s.dispatchEvent(new Event('input', { bubbles: true }));
  });
  await page.waitForTimeout(300);
  const cap = await page.locator('.xg-caption').innerText();
  check('predecessor label in caption', /predecessor: a terminal report/i.test(cap));
  check('caption has constraint/optimised/cost',
    /CONSTRAINT \/ TASTE/.test(cap) && /OPTIMISED FOR/.test(cap) && /COST/.test(cap));

  // all 45 screenshot files resolve as images
  const allOk = await page.evaluate(async () => {
    const concepts = ['site', 'dashboard', 'chat', 'product', 'mobile'];
    const eras = ['1995', '2000', '2005', '2011', '2015', '2021', 'ai-default', 'cream', 'directed'];
    let ok = 0;
    for (const c of concepts) for (const e of eras) {
      const good = await new Promise(res => {
        const i = new Image();
        i.onload = () => res(i.naturalWidth === 840 && i.naturalHeight === 1120);
        i.onerror = () => res(false);
        i.src = 'screenshots/' + c + '-' + e + '.png';
      });
      if (good) ok++;
    }
    return ok;
  });
  check('all 45 screenshots resolve at 840x1120', allOk === 45, allOk + '/45');

  await page.screenshot({ path: '/tmp/explore-gallery-desktop.png' });

  // phone viewport: no horizontal overflow
  const phone = await browser.newPage({ viewport: { width: 390, height: 844 },
    reducedMotion: 'reduce' });
  await phone.goto('file://' + path.join(__dirname, 'index.html') + '#mobile/2005');
  await phone.waitForTimeout(600);
  const overflow = await phone.evaluate(() =>
    Math.max(document.documentElement.scrollWidth, document.body.scrollWidth));
  check('phone 390px: no horizontal overflow', overflow <= 390, 'scrollWidth=' + overflow);
  check('hash deep-link #mobile/2005', (await phone.locator('.xg-meta').innerText()).includes('STOP 3 OF 9'));
  await phone.screenshot({ path: '/tmp/explore-gallery-phone.png' });

  // embed variants load standalone
  for (const f of ['embed.html', 'embed-base64.html', 'embed-jpg.html']) {
    const p = await browser.newPage({ viewport: { width: 900, height: 1200 } });
    await p.goto('file://' + path.join(__dirname, f));
    await p.waitForTimeout(700);
    const ok = await p.evaluate(() => {
      const i = document.querySelector('.xg-figure img');
      return i && i.complete && i.naturalWidth > 0;
    });
    check(f + ' renders with resolving image', !!ok);
    await p.close();
  }

  // predecessor pages: switcher works, 3 stops each
  for (const c of ['dashboard', 'chat', 'product', 'mobile']) {
    const p = await browser.newPage({ viewport: { width: 1000, height: 1200 } });
    await p.goto('file://' + path.join(__dirname, c + '-eras.html'));
    await p.waitForTimeout(300);
    const btns = p.locator('nav.switcher button');
    await btns.nth(2).click(); await p.waitForTimeout(150);
    const visible = await p.locator('.render:not([hidden])').count();
    const label = await p.locator('.render:not([hidden]) .pred').first().innerText();
    check(c + '-eras.html switcher + predecessor label',
      await btns.count() === 3 && visible === 1 && /PREDECESSOR/.test(label), label);
    await p.close();
  }

  check('no page errors', errors.length === 0, errors.join('; '));
  await browser.close();
  console.log(fails ? fails + ' FAILURES' : 'ALL CHECKS PASSED');
  process.exit(fails ? 1 : 0);
})();
