// The loading screens' pictures (Steve 2026-12-25): each zone, dungeon, raid and city seen from the ground, taken in the game itself.
//   npx vite build && OUT=/tmp/vistas node scripts/vistas.cjs try <zone ...>     a sheet of small tries for each (its landmarks, its boss's room), numbered
//   OUT=/tmp/vistas node scripts/vistas.cjs take [zone ...]                     the ones chosen in scripts/vistas.json, big, made to look filmed (vistas_grade.py), into public/vistas/<zone>.webp
// vistas.json: a zone's [which try, turned by (degrees), nearer or further (m), how far up the camera looks (degrees)], all but the first left out where they're 0. SIDE=horde for the Horde's cities.
// About 8 s a zone: run a few side by side, a third of the zones each. After the ground or a landmark changes, `take` them all again.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const ROOT = path.join(__dirname, '..'), DIST = process.env.DIST ?? path.join(ROOT, 'dist'), OUT = process.env.OUT ?? '/tmp/vistas', [how, ...ask] = process.argv.slice(2);
const PICK = JSON.parse(fs.readFileSync(path.join(__dirname, 'vistas.json'), 'utf8')), take = how === 'take', keys = ask.length ? ask : Object.keys(PICK);
const T = { js: 'text/javascript', html: 'text/html', css: 'text/css', webp: 'image/webp', json: 'application/json' };
const srv = http.createServer((q, r) => { let f = path.join(DIST, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': T[f.split('.').pop()] ?? 'application/octet-stream' }); r.end(d); }); }).listen(0);
for (const d of [OUT, path.join(ROOT, 'public/vistas')]) fs.mkdirSync(d, { recursive: true });
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const c = await b.newContext({ viewport: take ? { width: 560, height: 860 } : { width: 300, height: 460 }, deviceScaleFactor: take ? 1.5 : 1, serviceWorkers: 'block' });
  const p = await c.newPage(), at = `http://127.0.0.1:${srv.address().port}/`;
  await p.goto(at + 'logo.webp');
  await p.evaluate(([race, cls]) => { localStorage.clear(); sessionStorage.setItem('laststand-home', '1'); localStorage.setItem('laststand-character', JSON.stringify({ cls, race, level: 60, cap60: true, xp: 0, xpScale: 10, talents: {}, name: 'Test', worn: {}, bag: [], nextId: 1 })); }, [process.env.SIDE === 'horde' ? 'orc' : 'human', keys.includes('enclave') ? 'dreadknight' : 'knight']); // (only a Death Knight may go there)
  await p.goto(at + '#autotest'); await p.waitForSelector('#go', { timeout: 60000 }); await p.click('#go'); await p.waitForTimeout(5000);
  await p.addStyleTag({ content: 'body > *:not(#game) { opacity: 0 !important; }' });
  await p.evaluate(() => { window.__cities = ['kingsreach', 'ironforge', 'darnassus', 'exodar', 'orgrimar', 'thunderbluff', 'undercity', 'silvermoon', 'shattrath', 'dalaran']; });
  for (const k of keys) try {
    const go = async k => { // (out of a dungeon by way of the city, as in the game)
      await p.evaluate(k => { window.__was = __game().worldSeed; __view.setCamera('top'); __fly(k); }, k);
      await p.waitForFunction(k => __zone().kind === k || (k === 'town' || __cities.includes(k)) && __zone().kind === 'town' && __game().worldSeed !== __was, k, { timeout: 15000 });
      await p.waitForTimeout(600);
    };
    if (await p.evaluate(() => !!__game().rift?.on)) { await p.evaluate(() => __set(s => { delete s.rift; })); await go(process.env.SIDE === 'horde' ? 'orgrimar' : 'kingsreach'); }
    if (k !== keys[0] || k !== 'kingsreach' && k !== 'orgrimar') await go(k); // (it starts in its side's city)
    await p.waitForTimeout(1500);
    // Where it can be seen from: before each landmark as you'd come up to it, a dungeon's boss's room and set pieces from the south, a city from its flight master, hearth and square, and its start (Stormwind's, up the Valley of Heroes).
    const n = await p.evaluate(() => {
      const z = __zone(), c = z.flight.at, l = [], lair = z.lairs?.[z.kind], dg = (z.marks ?? []).some(m => m.kind.startsWith('dg_')) || !z.town;
      if (z.kind === 'town') for (const [q, d] of [[z.town, 6], [z.town.hearth, 0], [z.flight.land, 0], [z.town.start, 0]]) for (const a of [0, 1, 2, 3]) l.push({ x: q.x, z: q.z, a: a * Math.PI / 2, d });
      else { const ms = (z.marks ?? []).filter(m => m.kind); if (dg && lair) l.push({ ...lair, a: Math.PI, d: 6 }); for (const m of ms) l.push({ x: m.x, z: m.z, a: dg ? Math.PI : Math.atan2(m.x - c.x, m.z - c.z), d: dg ? m.r + 3 : Math.max(8, m.r + 5) }); }
      window.__at = l; return l.length;
    });
    const [i = 0, turn = 0, off = 0, up = await p.evaluate(() => __zone().town || __zone().flight?.at && !__zone().dungeons?.[0] ? 5 : 2)] = PICK[k] ?? [], tries = take ? [i] : [...Array(Math.min(n, 8)).keys()], files = [];
    for (const t of tries) {
      await p.evaluate(([t, turn, off, up]) => {
        const q = __at[t], a = q.a + turn * Math.PI / 180, d = q.d + off, v = __view;
        __set(s => { s.player.facing = a; s.player.hp = s.player.maxHp = 1e6; s.enemies = []; s.camps = []; s.loot = []; });
        __tp(q.x - Math.sin(a) * d, q.z - Math.cos(a) * d);
        v.setCamera('behind'); v.setSight(1.4); v.pitch = 0.16; v.up = up * Math.PI / 180; v.hold = true; v.camYaw = v.heading = a;
        if (v.taking) return;
        v.taking = true;
        const T = __THREE, draw = v.renderer.render.bind(v.renderer);
        v.renderer.render = (s, c) => {
          if (s !== v.scene) return draw(s, c);
          v.player.root.visible = false; if (v.playerShadow) v.playerShadow.visible = false;
          v.usable.group.visible = false; // (no building lit up as one you can use: Steve, "Don't show buildings glowing")
          for (const o of v.folk.list) if (Math.hypot(o.fig.root.position.x - c.position.x, o.fig.root.position.z - c.position.z) < 16) o.fig.root.visible = false; // (nobody's back fills the picture)
          // (Down by the ground, a longer lens, looking a little up: what's there stands tall against the sky.)
          const a = v.camYaw; c.position.y -= 1; c.fov = 44; c.updateProjectionMatrix();
          c.lookAt(c.position.x + Math.sin(a) * Math.cos(v.up), c.position.y + Math.sin(v.up), c.position.z + Math.cos(a) * Math.cos(v.up));
          draw(s, c); v.shotCam = c;
        };
        // The picture, and how far off everything in it is as another (white: 80 m or more): for the soft focus and haze.
        window.__shot = () => {
          v.renderer.setPixelRatio(1.5);
          const c = v.shotCam, png = () => v.renderer.domElement.toDataURL('image/png').split(',')[1], z = v.renderer.getDrawingBufferSize(new T.Vector2()), rt = new T.WebGLRenderTarget(z.x, z.y); rt.depthTexture = new T.DepthTexture(z.x, z.y, T.UnsignedIntType);
          v.renderer.setRenderTarget(rt); draw(v.scene, c); v.renderer.setRenderTarget(null); draw(v.scene, c);
          const seen = png();
          const q = new T.Mesh(new T.PlaneGeometry(2, 2), new T.ShaderMaterial({ depthTest: false, uniforms: { d: { value: rt.depthTexture }, n: { value: c.near }, f: { value: c.far } }, vertexShader: 'varying vec2 u; void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'uniform sampler2D d;uniform float n,f;varying vec2 u;void main(){float z=texture2D(d,u).x*2.-1.;gl_FragColor=vec4(vec3(sqrt(min(1.,2.*n*f/(f+n-z*(f-n))/80.))),1.);}' }));
          q.frustumCulled = false; const s = new T.Scene(); s.add(q); draw(s, c); return [seen, png()];
        };
      }, [t, turn, off, up]);
      await p.waitForTimeout(take ? 2500 : 900);
      const f = path.join(OUT, `${k}${take ? '' : '-' + t}.png`); await p.screenshot({ path: f }); files.push(f);
    }
    if (take) {
      const [seen, far] = await p.evaluate(() => __shot());
      fs.writeFileSync(path.join(OUT, `${k}.png`), Buffer.from(seen, 'base64')); fs.writeFileSync(path.join(OUT, `${k}-far.png`), Buffer.from(far, 'base64'));
      execFileSync('python3', [path.join(__dirname, 'vistas_grade.py'), OUT, path.join(ROOT, 'public/vistas'), k]);
    }
    else { execFileSync('montage', [...files, '-label', '%t', '-resize', '225x', '-tile', '8x1', '-geometry', '+3+3', path.join(OUT, `_${k}.jpg`)]); files.forEach(f => fs.unlinkSync(f)); }
    console.log(k, n);
  } catch (e) { console.log(k, 'FAILED', e.message.split('\n')[0]); }
  await b.close(); srv.close();
})();
