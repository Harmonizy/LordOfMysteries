// Rules 15ก and 15ข: arms through the body, elbows the wrong way, for every 3D person in a film. node film/check-body.cjs FILM_FOLDER [moments per shot, default 3]
// The film's kit.js must export seen (a Set of who was posed in this frame), C3 (the people) and CL (lib/anime/clash.js), as ep10-apothecary/kit.js does.
// Two things are as on the approved cards and not counted: Hazel's belt vials on her dress, and Eli's coat lying over his thighs when he sits (model-sheets/eli-3d.jpg).
// It does not measure furniture, held things or 2D figures: look at those in close stills.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), ROOT = path.join(__dirname, '..'), film = path.basename(process.argv[2] || ''), M = +(process.argv[3] || 3), T = { '.js': 'text/javascript', '.css': 'text/css', '.woff2': 'font/woff2', '.html': 'text/html' };
if (!film || !fs.existsSync(path.join(__dirname, film, 'kit.js'))) { console.error('usage: node film/check-body.cjs FILM_FOLDER [moments]'); process.exit(2); }
(async () => {
  const s = http.createServer((q, r) => { const f = path.normalize(path.join(ROOT, decodeURIComponent(q.url.split('?')[0]))); if (!f.startsWith(ROOT) || !fs.existsSync(f)) { r.statusCode = 404; return r.end(); } r.setHeader('content-type', T[path.extname(f)] || 'application/octet-stream'); fs.createReadStream(f).pipe(r); }).listen(0, '127.0.0.1'); await new Promise((k) => s.on('listening', k));
  const out = []; let jobs, people = 0;
  const open = async () => { const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), p = await b.newPage(); p.on('pageerror', (e) => { console.error(String(e.stack || e)); process.exit(1); }); await p.goto(`http://127.0.0.1:${s.address().port}/film/${film}/index.html`); await p.waitForFunction('window.ready', null, { timeout: 90000 }); return { b, p }; };
  const W = await Promise.all([0, 1, 2, 3].map(open)), shots = await W[0].p.evaluate('window.shots');
  jobs = shots.slice(0, -1).flatMap(([id, a], i) => [...Array(M)].map((_, j) => [id, a + (shots[i + 1][1] - a) * (.1 + .8 * (M > 1 ? j / (M - 1) : .5))]));
  await Promise.all(W.map(async ({ b, p }) => { for (let j; (j = jobs.shift());) { const r = await p.evaluate(async ([film, t]) => { const K = await import(`/film/${film}/kit.js`); if (!K.seen || !K.C3 || !K.CL) throw new Error('kit.js must export seen, C3 and CL'); window.frame(Math.ceil(t * 12)); return [...K.seen].map((w) => [w, K.CL.clash(K.C3[w], {}, { skip: w === 'eli' ? ['vials/body', 'legs/body'] : ['vials/body'] })]); }, [film, j[1]]); people += r.length; for (const [w, c] of r) if (c.length) out.push([j[1], `${j[0]} ${j[1].toFixed(1)}s ${w}: ${c.join(' | ')}`]); } await b.close(); }));
  s.close(); if (!people) { console.error('no 3D person was measured: is seen filled by body()?'); process.exit(1); }
  out.sort((a, b) => a[0] - b[0]).forEach((x) => console.log(x[1])); console.log(out.length ? `${out.length} poses to fix` : `bodies ok (${people} poses)`); process.exit(out.length ? 1 : 0);
})().catch((e) => { console.error(e.message); process.exit(1); });
