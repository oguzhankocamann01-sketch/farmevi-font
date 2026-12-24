// Opens the preview in Chromium and asks the browser which font really drew
// the text. Usage: node tests/test_preview.js   (needs playwright)
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
const root = path.join(__dirname, '..'), url = 'file://' + path.join(root, 'preview/index.html');
const shots = path.join(root, 'docs/screenshots');
(async () => {
  fs.mkdirSync(shots, { recursive: true });
  const b = await chromium.launch(), out = [];
  let bad = 0;
  const check = (n, ok, d = '') => { out.push({ name: n, ok: !!ok, detail: d }); if (!ok) bad++; console.log(ok ? 'ok  ' : 'FAIL', n, d); };
  for (const [w, h] of [[320, 640], [390, 844], [820, 1180], [1366, 800]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 2 }), err = [];
    p.on('pageerror', e => err.push(e.message)); p.on('console', m => m.type() === 'error' && err.push(m.text()));
    await p.goto(url); await p.waitForFunction('window.fontProof');
    const proof = await p.evaluate('fontProof');
    check(`${w}px: font yüklendi, ölçüm eşleşti`, proof.ok, `ölçülen ${proof.measured.toFixed(1)}, dosyadan ${proof.expected}`);
    check(`${w}px: yatay taşma yok`, await p.evaluate('document.documentElement.scrollWidth<=innerWidth'));
    check(`${w}px: konsol hatası yok`, !err.length, err.join(' | '));
    const cdp = await p.context().newCDPSession(p);
    await cdp.send('DOM.enable'); await cdp.send('CSS.enable');
    const { root: doc } = await cdp.send('DOM.getDocument');
    const wrong = []; let n = 0;
    for (const sel of ['h1', 'h2', '.f', '.phone', '.phone *', '#sizes p', '#dev p', '.grid button', '.hero text', '#big']) {
      const { nodeIds } = await cdp.send('DOM.querySelectorAll', { nodeId: doc.nodeId, selector: sel });
      for (const nodeId of nodeIds) {
        const { fonts } = await cdp.send('CSS.getPlatformFontsForNode', { nodeId });
        for (const f of fonts) { n += f.glyphCount; if (!f.isCustomFont || !/Farmevi/.test(f.familyName)) wrong.push(`${sel}:${f.familyName}`); }
      }
    }
    check(`${w}px: örnek yazıların tamamı gömülü fontla çizildi`, n > 300 && !wrong.length, `${n} glif; sistem fontu: ${wrong.length} ${[...new Set(wrong)].slice(0, 5)}`);
    if (w === 390) {
      await p.fill('#text', 'Çiftçi Şölen Iğdır'); await p.fill('#size', '80'); await p.click('#bg-krem'); await p.click('#fx');
      check('Metin, boyut, arka plan ve efekt denetimleri çalışıyor', await p.evaluate(`(()=>{const s=getComputedStyle(document.getElementById('text'));return s.fontSize==='80px'&&s.backgroundColor==='rgb(255, 243, 217)'&&document.getElementById('text').className.includes('fx')})()`));
      await p.reload(); await p.waitForFunction('window.fontProof');
    }
    if (w === 390 || w === 1366) await p.screenshot({ path: path.join(shots, `preview-${w}.jpg`), fullPage: true, type: 'jpeg', quality: 85, scale: 'css' });
    await p.close();
  }
  await b.close();
  fs.writeFileSync(path.join(root, 'docs/preview-test-results.md'), `# Önizleme test sonuçları\n\n**${out.length - bad}/${out.length} test geçti** (Chromium, \`node tests/test_preview.js\`).\n\n| Test | Sonuç | Ayrıntı |\n|---|---|---|\n` + out.map(r => `| ${r.name} | ${r.ok ? '✅' : '❌'} | ${r.detail} |`).join('\n') + '\n');
  process.exit(bad ? 1 : 0);
})();
