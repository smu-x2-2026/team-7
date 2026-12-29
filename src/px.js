// 기존 그림을 작은 픽셀 그림으로 바꿔 px.json 에 저장
const { chromium } = require('/opt/node22/lib/node_modules/playwright'), fs = require('fs');
const src = fs.readFileSync('/tmp/w/src18.html', 'utf8').replace('window.__b={', 'window.__b={buddy,FB,TI,');
fs.writeFileSync('/tmp/w/tpx.html', src);
(async () => {
  const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome' });
  const p = await b.newPage(); await p.goto('file:///tmp/w/tpx.html'); await p.waitForTimeout(900);
  const out = await p.evaluate(async () => {
    const hex = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
    const px = async (svg, w, h, pal, th = 128) => {
      const im = new Image(); im.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg); await im.decode();
      const c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(im, 0, 0, w, h);
      const d = x.getImageData(0, 0, w, h).data, P = pal.map(hex), D = pal.map(() => '');
      for (let j = 0; j < h; j++) for (let i = 0; i < w;) {
        const at = k => { const o = (j * w + k) * 4; if (d[o + 3] < th) return -1; let q = 0, m = 1e9; P.forEach((c, n) => { const e = (c[0] - d[o]) ** 2 + (c[1] - d[o + 1]) ** 2 + (c[2] - d[o + 2]) ** 2; if (e < m) { m = e; q = n } }); return q };
        const q = at(i); let k = i + 1; while (k < w && at(k) === q) k++; if (q >= 0) D[q] += `M${i} ${j}h${k - i}v1h${i - k}z`; i = k;
      }
      return `<svg viewBox="0 0 ${w} ${h}" shape-rendering="crispEdges">` + D.map((s, n) => s && `<path fill="${pal[n]}" d="${s}"/>`).join('') + '</svg>';
    };
    const ns = (s, w, h) => s.replace('<svg', `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"`), R = { buddy: {}, fb: {}, ti: {} };
    const B = ['#24435F', '#FFFFFF', '#FFB9C6', '#DCEEFB'];
    for (const m of ['idle', 'happy', 'sad', 'hint']) R.buddy[m] = await px(ns(__b.buddy(m).replace('viewBox="0 0 240 156"', 'viewBox="44 4 152 152"'), 304, 304), 34, 34, B, 110);
    R.buddy.hands = await px(ns(__b.buddy('idle', true), 432, 312), 54, 39, B, 110);
    for (const k in __b.FB) R.fb[k] = await px(`<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="0 0 100 100"><g fill="#fff">${__b.FB[k]}</g></svg>`, 24, 24, ['#FFFFFF'], 105);
    for (const k in __b.TI) R.ti[k] = await px(ns(__b.TI[k], 180, 180), 18, 18, ['#17324D', '#FF6B7F', '#6CC6FF', '#FFC93A'], 120);
    return R;
  });
  fs.writeFileSync('/tmp/w/px.json', JSON.stringify(out)); console.log(JSON.stringify(out).length); await b.close();
})();
