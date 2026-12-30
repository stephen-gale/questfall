// The loading screens' pictures (Steve 2026-12-25): each zone, dungeon, raid and city seen from the ground, taken in the game itself.
//   npx vite build && OUT=/tmp/vistas node scripts/vistas.cjs try <zone ...>     a sheet of small tries for each (its landmarks, its boss's room, its town, its bridges and docks), named
//   OUT=/tmp/vistas node scripts/vistas.cjs look '{"redridge":[["bridge 0 a",-50,4],...]}'   a sheet of just those views, to choose between
//   OUT=/tmp/vistas node scripts/vistas.cjs take [zone ...]                     the ones chosen in scripts/vistas.json, big, made to look filmed (vistas_grade.py), into public/vistas/<zone>.webp
// vistas.json: a zone's [which try, by name (its best-known sight: `docs/vistas.md`), turned by (degrees), nearer or further (m), how far up the camera looks (degrees), a step to the right (m), and last { lens, who, high, back }], all but the first left out where they're 0.
// `lens` is how much of the height it takes in (degrees, 44 unless `take` closes in by itself so that the sight fills the picture: vistas_frame.py); `who` stands mobs or a boss there: [type, m to the right, m nearer, turned by] each; `high` lifts the camera (m), to see over a wall into a town, `back` moves it back (m) where nobody can stand: out over the deep sea.
// SIDE=horde for the Horde's cities.
// About 8 s a zone: run a few side by side, a third of the zones each. After the ground or a landmark changes, `take` them all again.
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { execFileSync } = require('child_process');
const ROOT = path.join(__dirname, '..'), DIST = process.env.DIST ?? path.join(ROOT, 'dist'), OUT = process.env.OUT ?? '/tmp/vistas', [how, ...ask] = process.argv.slice(2);
const PICK = JSON.parse(fs.readFileSync(path.join(__dirname, 'vistas.json'), 'utf8')), take = how === 'take', LOOK = how === 'look' ? JSON.parse(ask[0]) : {}, keys = how === 'look' ? Object.keys(LOOK) : ask.length ? ask : Object.keys(PICK);
const T = { js: 'text/javascript', html: 'text/html', css: 'text/css', webp: 'image/webp', json: 'application/json' };
const srv = http.createServer((q, r) => { let f = path.join(DIST, decodeURIComponent(q.url.split('?')[0])); if (f.endsWith('/')) f += 'index.html'; fs.readFile(f, (e, d) => { if (e) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': T[f.split('.').pop()] ?? 'application/octet-stream' }); r.end(d); }); }).listen(0);
for (const d of [OUT, path.join(ROOT, 'public/vistas')]) fs.mkdirSync(d, { recursive: true });
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const c = await b.newContext({ viewport: take ? { width: 560, height: 860 } : { width: 300, height: 460 }, deviceScaleFactor: take ? 1.5 : 1, serviceWorkers: 'block' });
  const p = await c.newPage(), at = `http://127.0.0.1:${srv.address().port}/`;
  await p.addInitScript(() => { let n = 7; Math.random = () => { n = n + 0x6D2B79F5 | 0; let t = Math.imul(n ^ n >>> 15, 1 | n); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }); // (the same hills and trees each run, so what's looked at is what's taken)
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
    await p.waitForTimeout(take ? 1500 : 5000); // (its models come in as it's drawn)
    // Where it can be seen from, by name: each landmark as you'd come up to it, a dungeon's boss's room (`lair`) and set pieces from the south, its town's own buildings (`town lakehall`), its bridges and docks
    // from the water either side (`bridge 0 a`, `dock 0 b`), a city from its square, hearth, flight master and its start (Stormwind's, up the Valley of Heroes).
    await p.evaluate(k => { window.__dry = k === 'silvermoon'; }, k);
    const names = await p.evaluate(() => {
      const z = __zone(), c = z.flight.at, l = [], lair = z.lairs?.[z.kind], dg = (z.marks ?? []).some(m => m.kind.startsWith('dg_')) || !z.town;
      if (z.kind === 'town') for (const [name, q, d] of [['square', z.town, 6], ['hearth', z.town.hearth, 0], ['landing', z.flight.land, 0], ['start', z.town.start, 0]]) for (const a of [0, 1, 2, 3]) l.push({ name: `${name} ${'nesw'[a]}`, x: q.x, z: q.z, a: a * Math.PI / 2, d });
      else {
        const ms = (z.marks ?? []).filter(m => m.kind), own = [...new Map((z.town?.pieces ?? []).filter(q => /_pt[a-z]/.test(q.kind) && !/^t_(wall|gate|flag)_/.test(q.kind)).map(q => [q.kind.replace(/^.*_pt_?/, ''), q]))].sort((a, b) => b[1].r - a[1].r).slice(0, 9);
        if (dg && lair) l.push({ name: 'lair', ...lair, a: Math.PI, d: 6 });
        for (const q of (z.camps ?? []).filter(q => q.boss)) l.push({ name: `boss ${q.enemies[0]}`, x: q.x, z: q.z, a: Math.PI, d: 6 });
        const called = m => (z.dungeons?.[0]?.places ?? []).reduce((a, q) => Math.hypot(q.x - m.x, q.z - m.z) < Math.hypot(a.x - m.x, a.z - m.z) ? q : a, { x: 1e9, z: 0, name: m.kind }).name;
        for (const m of ms) l.push({ name: called(m), x: m.x, z: m.z, a: dg ? Math.PI : Math.atan2(m.x - c.x, m.z - c.z), d: dg ? m.r + 3 : Math.max(8, m.r + 5) });
        for (const [name, q] of own) l.push({ name: `town ${name}`, x: q.x, z: q.z, a: Math.atan2(q.x - z.town.x, q.z - z.town.z), d: q.r + 8 });
        for (const pier of [false, true]) (z.bridges ?? []).filter(q => !!q.pier === pier).forEach((q, i) => { for (const s of [1, -1]) l.push({ name: `${pier ? 'dock' : 'bridge'} ${i} ${s > 0 ? 'a' : 'b'}`, x: q.x, z: q.z, a: Math.atan2(-q.dz * s, q.dx * s), d: 14 }); });
      }
      window.__at = l; return l.map(q => q.name);
    });
    const level = await p.evaluate(() => __zone().town || __zone().flight?.at && !__zone().dungeons?.[0] ? 5 : 2), n = names.length, files = [];
    const views = take ? [PICK[k]] : LOOK[k] ?? names.map(q => [q]), lost = views.filter(q => !names.includes(q[0]));
    if (lost.length) throw new Error(`no "${lost[0][0]}": ${names.join(', ')}`);
    for (const [j, view] of views.entries()) {
      const more = typeof view.at(-1) === 'object' ? view.at(-1) : {}, [what, turn = 0, off = 0, up = level, side = 0] = view.filter(q => q !== more);
      const t = names.indexOf(what);
      await p.evaluate(([t, turn, off, up, side, lens, who, high, back]) => {
        const q = __at[t], a = q.a + turn * Math.PI / 180, d = q.d + off, v = __view;
        __set(s => { s.player.facing = a; s.player.hp = s.player.maxHp = 1e6; s.enemies = []; s.camps = []; s.loot = []; });
        __tp(q.x - Math.sin(a) * d - Math.cos(a) * side, q.z - Math.cos(a) * d + Math.sin(a) * side);
        v.lens = lens; v.high = high; v.back = back;
        // Whoever's to be in it, facing the camera and taking no notice of it.
        v.marker(null, true); v.marker = () => {}; v.critters.update = () => {}; v.critters.group && (v.critters.group.visible = false);
        v.stand = () => __set(s => {
          Object.assign(s.player, { target: null, auto: false, swingT: 9, offT: 9 });
          s.enemies = who.map(([type, right = 0, near = 0, turned = 0], i) => {
            const pos = { x: q.x - Math.cos(a) * right - Math.sin(a) * near, z: q.z + Math.sin(a) * right - Math.cos(a) * near };
            return { id: 90001 + i, type, level: 60, camp: 0, home: { ...pos }, pos, knock: { x: 0, z: 0 }, facing: a + Math.PI + turned * Math.PI / 180, hp: 1e4, maxHp: 1e4, state: 'idle', t: 9, cd: 9, token: false, orbit: 1, slow: 0, bleed: 0, bleedT: 0, bleedDmg: 0, sunderT: 0 };
          });
        });
        v.stand();
        v.setCamera('behind'); v.setSight(1.4); v.pitch = 0.16; v.up = up * Math.PI / 180; v.hold = true; v.camYaw = v.heading = a;
        if (v.taking) return;
        v.taking = true; const w = v.weather, fall = w.update.bind(w); w.update = (seed, ...on) => { w.seed = seed; w.kind = null; w.amount = 0; fall(seed, ...on); }; // (dry, and nothing blowing)
        const T = __THREE, draw = v.renderer.render.bind(v.renderer);
        v.renderer.render = (s, c) => {
          if (s !== v.scene) return draw(s, c);
          v.stand(); v.player.root.visible = false; if (v.playerShadow) v.playerShadow.visible = false;
          v.usable.group.visible = false; // (no building lit up as one you can use: Steve, "Don't show buildings glowing")
          s.traverse(o => { if (o.isSprite && o.renderOrder === 5) o.visible = false; }); // (nor quests' marks)
          for (const q of v.world.pools.values()) for (const m of q.panes ?? []) m.visible = false; // (what's in the way isn't there at all: in the game it's glass)
          if (window.__dry) s.traverse(o => { if (o.material?.name === 'vapour') o.visible = false; }); // (Silvermoon's fountain, stood before its spire, goes with its spray)
          for (const o of v.folk.list) if (Math.hypot(o.fig.root.position.x - c.position.x, o.fig.root.position.z - c.position.z) < 16) o.fig.root.visible = false; // (nobody's back fills the picture)
          // (Down by the ground, a longer lens, looking a little up: what's there stands tall against the sky.)
          const a = v.camYaw; c.position.y += v.high - 1; c.position.x -= Math.sin(a) * v.back; c.position.z -= Math.cos(a) * v.back; c.fov = v.lens; c.updateProjectionMatrix();
          c.lookAt(c.position.x + Math.sin(a) * Math.cos(v.up), c.position.y + Math.sin(v.up), c.position.z + Math.cos(a) * Math.cos(v.up));
          draw(s, c); v.shotCam = c;
        };
        // The picture, and how far off everything in it is as another (white: 80 m or more): for the soft focus and haze.
        window.__shot = () => {
          v.renderer.setPixelRatio(1.5); v.flightNew(false, true); v.scene.traverse(o => { if (o.isSprite && o.renderOrder === 5) o.visible = false; }); // (the game shows the flight master's wing and the quest board's mark again each frame)
          const c = v.shotCam, png = () => v.renderer.domElement.toDataURL('image/png').split(',')[1], z = v.renderer.getDrawingBufferSize(new T.Vector2()), rt = new T.WebGLRenderTarget(z.x, z.y); rt.depthTexture = new T.DepthTexture(z.x, z.y, T.UnsignedIntType);
          v.renderer.setRenderTarget(rt); draw(v.scene, c); v.renderer.setRenderTarget(null); draw(v.scene, c);
          const seen = png();
          const q = new T.Mesh(new T.PlaneGeometry(2, 2), new T.ShaderMaterial({ depthTest: false, uniforms: { d: { value: rt.depthTexture }, n: { value: c.near }, f: { value: c.far } }, vertexShader: 'varying vec2 u; void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}', fragmentShader: 'uniform sampler2D d;uniform float n,f;varying vec2 u;void main(){float z=texture2D(d,u).x*2.-1.;gl_FragColor=vec4(vec3(sqrt(min(1.,2.*n*f/(f+n-z*(f-n))/80.))),1.);}' }));
          q.frustumCulled = false; const s = new T.Scene(); s.add(q); draw(s, c); return [seen, png()];
        };
      }, [t, turn, off, up, side, more.lens ?? 44, more.who ?? [], more.high ?? 0, more.back ?? 0]);
      await p.waitForTimeout(more.who ? 4000 : take || !j ? 2500 : 700);
      const f = path.join(OUT, `${k}${take ? '' : '-' + j}.png`); await p.screenshot({ path: f }); files.push('-label', LOOK[k] ? JSON.stringify(views[j]).slice(1, -1) : what, f);
    }
    if (take) {
      const shoot = async () => {
        const [seen, far] = await p.evaluate(() => __shot());
        fs.writeFileSync(path.join(OUT, `${k}.png`), Buffer.from(seen, 'base64')); fs.writeFileSync(path.join(OUT, `${k}-far.png`), Buffer.from(far, 'base64'));
      };
      await shoot();
      if (!PICK[k].at(-1).lens) {
        const [lens, turn] = JSON.parse(execFileSync('python3', [path.join(__dirname, 'vistas_frame.py'), path.join(OUT, `${k}-far.png`)]).toString());
        await p.evaluate(([lens, turn]) => { __view.lens = lens; __view.up += turn * Math.PI / 180; }, [lens, turn]); await p.waitForTimeout(700); await shoot();
        console.log(k, 'lens', lens, 'up', turn);
      }
      execFileSync('python3', [path.join(__dirname, 'vistas_grade.py'), OUT, path.join(ROOT, 'public/vistas'), k]);
    }
    else { execFileSync('montage', [...files, '-resize', '225x', '-tile', '8x', '-geometry', '+3+3', path.join(OUT, `_${k}.jpg`)]); files.filter(f => f.endsWith('.png')).forEach(f => fs.unlinkSync(f)); }
    console.log(k, n);
  } catch (e) { console.log(k, 'FAILED', e.message.split('\n')[0]); }
  await b.close(); srv.close();
})();
