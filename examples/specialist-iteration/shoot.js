// Screenshot each specialist variant's .stage. Run from repo root:
// node examples/specialist-iteration/shoot.js
const path=require('path');
const {chromium}=require(path.join(__dirname,'..','..','.tools','node_modules','playwright-core'));
const CONCEPTS=['dashboard','chat','product','mobile','site'];
(async()=>{
  const exe=path.join(__dirname,'..','..','.tools','browsers','chromium_headless_shell-1260','chrome-headless-shell-linux64','chrome-headless-shell');
  const browser=await chromium.launch({executablePath:exe,args:['--no-sandbox']});
  for(const c of CONCEPTS){
    const page=await browser.newPage({viewport:{width:1000,height:1400},deviceScaleFactor:1});
    const errs=[]; page.on('pageerror',e=>errs.push(e.message));
    await page.goto('file://'+path.join(__dirname,c,'index.html'));
    await page.waitForTimeout(600);
    await page.locator('.stage').first().screenshot({path:path.join(__dirname,'screenshots',c+'-specialist.png')});
    console.log(c, errs.length?('ERRORS '+errs.join('; ')):'ok');
    await page.close();
  }
  await browser.close();
})();
