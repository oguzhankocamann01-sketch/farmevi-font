// Opens the preview in Chromium and asks the browser which font really drew
// the text. Usage: node tests/test_preview.js   (needs playwright)
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const root = path.join(__dirname, '..'), url = 'file://' + (process.env.PREVIEW || path.join(root, 'preview/index.html'));
const shots = path.join(root, 'docs/screenshots');
(async () => {
  fs.mkdirSync(shots, { recursive: true });
  const b = await chromium.launch(), out = [];
  let bad = 0;
  const check = (n, ok, d = '') => { out.push({ name: n, ok: !!ok, detail: d }); if (!ok) bad++; console.log(ok ? 'ok  ' : 'FAIL', n, d); };
  await Promise.all([[320, 640], [390, 844], [820, 1180], [1366, 800]].map(async ([w, h]) => {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 }), err = [];
    p.on('pageerror', e => err.push(e.message)); p.on('console', m => m.type() === 'error' && err.push(m.text()));
    await p.goto(url); await p.waitForFunction('window.fontProof');
    const proof = await p.evaluate('fontProof');
    check(`${w}px: font yüklendi, ölçüm eşleşti`, proof.ok, proof.styles.map(s => `${s.style} ${s.measured.toFixed(0)}/${s.expected}`).join(', '));
    check(`${w}px: yatay taşma yok`, await p.evaluate('document.documentElement.scrollWidth<=innerWidth'));
    check(`${w}px: konsol hatası yok`, !err.length, err.join(' | '));
    const cdp = await p.context().newCDPSession(p);
    await cdp.send('DOM.enable'); await cdp.send('CSS.enable');
    const { root: doc } = await cdp.send('DOM.getDocument');
    const wrong = []; let n = 0;
    const { nodeIds } = await cdp.send('DOM.querySelectorAll', { nodeId: doc.nodeId, selector: 'body *' });
    const styles = new Set();
    for (const nodeId of nodeIds) {
      const { fonts } = await cdp.send('CSS.getPlatformFontsForNode', { nodeId });
      for (const f of fonts) { n += f.glyphCount; styles.add(f.postScriptName); if (!f.isCustomFont || !/Farmevi/.test(f.familyName)) wrong.push(f.familyName); }
    }
    check(`${w}px: dört ağırlık da gerçekten kullanılıyor`, styles.size === 4, [...styles].join(', '));
    // no yellow or brown, and only pure white text on dark grounds
    const colours = await p.evaluate(`(()=>{const bad=[],soft=[];const hsl=c=>{const m=c.match(/[\\d.]+/g);if(!m||(m[3]!==undefined&&+m[3]===0))return null;const[r,g,b]=m.map(v=>v/255),M=Math.max(r,g,b),l=Math.min(r,g,b),d=M-l;let h=!d?0:M===r?((g-b)/d+6)%6:M===g?(b-r)/d+2:(r-g)/d+4;return{h:h*60,s:M?d/M:0,v:M}};
      for(const e of document.querySelectorAll('body *')){const s=getComputedStyle(e);for(const k of['color','backgroundColor','borderTopColor','fill','stroke','stopColor']){const c=hsl(s[k]);if(c&&c.s>.15&&c.h>=14&&c.h<=75)bad.push(e.tagName+' '+k+' '+s[k])}
        if([...e.childNodes].some(n=>n.nodeType===3&&n.data.trim())&&!e.closest('svg,script,style,textarea')){const c=hsl(s.color);if(c.v>.4&&s.color!=='rgb(255, 255, 255)')soft.push(e.tagName+' '+s.color)}}
      return{bad:[...new Set(bad)],soft:[...new Set(soft)]}})()`);
    check(`${w}px: sarı veya kahverengi yok`, !colours.bad.length, colours.bad.slice(0, 5).join('; '));
    check(`${w}px: koyu zemindeki yazılar saf beyaz (#FFFFFF)`, !colours.soft.length, colours.soft.slice(0, 5).join('; '));
    check(`${w}px: sayfadaki tüm yazılar gömülü fontla çizildi`, n > 1200 && !wrong.length, `${n} glif; sistem fontu: ${wrong.length} ${[...new Set(wrong)].slice(0, 5)}`);
    if (w === 390) {
      await p.fill('#text', 'Çiftçi Şölen Iğdır'); await p.fill('#size', '80'); await p.click('#bg-beyaz'); await p.click('#wt-500'); await p.click('#fx');
      check('Metin, ağırlık, boyut, arka plan ve efekt denetimleri çalışıyor', await p.evaluate(`(()=>{const s=getComputedStyle(document.getElementById('text'));return s.fontSize==='80px'&&s.backgroundColor==='rgb(255, 255, 255)'&&s.fontWeight==='500'&&document.getElementById('text').className.includes('fx')})()`));
      await p.reload(); await p.waitForFunction('window.fontProof');
    }
    if (w === 390 || w === 1366) await p.screenshot({ path: path.join(shots, `preview-${w}.jpg`), fullPage: true, type: 'jpeg', quality: 85, scale: 'css' });
    await p.close();
  }));
  out.sort((a, b) => a.name.localeCompare(b.name, 'tr', { numeric: true }));
  await b.close();
  fs.writeFileSync(path.join(root, 'docs/preview-test-results.md'), `# Önizleme test sonuçları\n\n**${out.length - bad}/${out.length} test geçti** (Chromium, \`node tests/test_preview.js\`).\n\n| Test | Sonuç | Ayrıntı |\n|---|---|---|\n` + out.map(r => `| ${r.name} | ${r.ok ? '✅' : '❌'} | ${r.detail} |`).join('\n') + '\n');
  process.exit(bad ? 1 : 0);
})();
