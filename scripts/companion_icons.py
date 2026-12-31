# The companions' and mounts' pictures for the Collections screen and the market (public/companions/<id>.webp,
# public/mounts/<id>.webp) and the bosses' for the Lore Library (public/bosses/<id>.webp), taken of the game's own models by
# companions.html (src/companionIcons.ts), mounts.html (src/mountIcons.ts) and bosses.html (src/bossIcons.ts), and the beasts a Hunter can tame for the
# stable master (public/pets/looks/<id>.webp, by pets.html and src/petIcons.ts). Re-run after adding one or changing a model one uses:
#   python3 -I scripts/companion_icons.py [mounts|bosses|pets] [id ...]
# Four pages take them side by side. A boss's is stamped with what he's drawn from (src/ui/bossPictures.json), so bossPictures.test.ts can say when it's old.
# Starts Vite's dev server for the page, as scripts/showcase.py does.
import base64, io, os, signal, socket, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from playwright.sync_api import sync_playwright

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
what = sys.argv[1] if sys.argv[1:2] in (['mounts'], ['bosses'], ['pets']) else 'companions'; ids = sys.argv[1:] if what == 'companions' else sys.argv[2:]
out = os.path.join(root, 'public', what, *(['looks'] if what == 'pets' else [])); size, quality = (144, 82) if what == 'pets' else (192, 88)
os.makedirs(out, exist_ok=True)
with socket.socket() as s:
    s.bind(('127.0.0.1', 0)); port = s.getsockname()[1]
if os.environ.get('PORT'): port = int(os.environ['PORT'])   # (PORT=: a dev server already running)
vite = None if os.environ.get('PORT') else subprocess.Popen(['npx', 'vite', '--port', str(port), '--strictPort', '--host', '127.0.0.1'], cwd=root,
                        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
try:
    for _ in range(120):
        try:
            socket.create_connection(('127.0.0.1', port), 0.5).close(); break
        except OSError:
            time.sleep(0.5)
    chrome = os.environ.get('CHROME') or next((c for c in ('/usr/bin/google-chrome', '/opt/pw-browsers/chromium') if os.path.exists(c)), None)
    def take(mine, all_of=False):
        done = []
        with sync_playwright() as p:
            b = p.chromium.launch(executable_path=chrome, args=['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'])
            pg = b.new_page()
            pg.on('pageerror', lambda e: print(e, file=sys.stderr))
            pg.goto(f'http://127.0.0.1:{port}/{what}.html')
            pg.wait_for_function('!!window.__shoot', timeout=60000)
            if all_of: done = pg.evaluate('__ids')
            for i in mine:
                png = base64.b64decode(pg.evaluate('id => __shoot(id)', i).split(',')[1])
                im = Image.open(io.BytesIO(png)); x0, y0, x1, y1 = im.getchannel('A').point(lambda a: 255 if a > 40 else 0).getbbox()
                r = max(x1 - x0, y1 - y0) * 0.53; cx, cy = (x0 + x1) / 2, (y0 + y1) / 2 # (square on what's drawn, a little room round it)
                im = im.crop(tuple(round(v) for v in (cx - r, cy - r, cx + r, cy + r))).resize((size, size), Image.LANCZOS)
                im.save(os.path.join(out, f'{i}.webp'), quality=quality, method=6); done.append(i)
                print(i, os.path.getsize(os.path.join(out, f'{i}.webp')) // 1024, 'KB', flush=True)
            b.close()
        return done
    ids = ids or take([], True)
    with ThreadPoolExecutor(4) as pool: taken = sum(pool.map(take, [ids[n::4] for n in range(min(4, len(ids)))]), [])
    if what == 'bosses' and taken: subprocess.run(['npx', 'vitest', 'run', 'src/ui/bossPictures.test.ts'], cwd=root, env={**os.environ, 'TAKEN': ' '.join(taken)}, check=True, stdout=subprocess.DEVNULL)
finally:
    if vite: os.killpg(vite.pid, signal.SIGTERM)
