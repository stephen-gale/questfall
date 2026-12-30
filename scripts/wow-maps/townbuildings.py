"""What buildings WoW places where, read off AzerothCore's collision lists: the source of townbuildings.txt (names and spots only; nothing of Blizzard's is kept).
  python3 townbuildings.py data.zip [place ...]      (github.com/wowgaming/client-data, release v19, data.zip, 1.2 GB)
Prints each named place with its buildings and how many of each; with no places, all of them. Trees, rocks and props are left out."""
import collections, struct, sys, zipfile
z = zipfile.ZipFile(sys.argv[1]); names = z.namelist(); MID, TILE = 32 * 533.33333, 533.33333
b = z.read(next(n for n in names if n.endswith('/AreaTable.dbc'))); _, N, F, R, _ = struct.unpack_from('<4sIIII', b); area = {}
for i in range(N):
    r = struct.unpack_from(f'<{F}I', b, 20 + i * R); o = 20 + N * R + r[11]; area[r[0]] = (b[o:b.index(b'\0', o)].decode(), r[2])
grid = {}
for n in names:
    f = n.split('/')[-1]
    if f.endswith('.map') and f[:3] in ('000', '001', '530', '571'):
        d = z.read(n); at = struct.unpack_from('<I', d, 12)[0]; _, flat, one = struct.unpack_from('<4sHH', d, at)
        grid[int(f[:3]), int(f[3:5]), int(f[5:7])] = [one] * 256 if flat & 1 else struct.unpack_from('<256H', d, at + 8)
found, seen = collections.defaultdict(collections.Counter), set()
for n in names:
    f = n.split('/')[-1]
    if not n.endswith('.vmtile') or f[:3] not in ('000', '001', '530', '571'): continue
    d = z.read(n); m = int(f[:3]); p = 12
    for _ in range(struct.unpack_from('<I', d, 8)[0]):
        flags, _, i = struct.unpack_from('<IHI', d, p); x, y, _ = struct.unpack_from('<3f', d, p + 10); p += 38 + (24 if flags & 4 else 0)
        l, = struct.unpack_from('<I', d, p); what = d[p + 4:p + 4 + l].decode('latin1').strip('\0').replace('.wmo', ''); p += 8 + l
        if flags & 1 or (m, i) in seen: continue
        seen.add((m, i)); a, c = x / TILE, y / TILE; g = grid.get((m, int(a), int(c)))
        name, zone = area.get(g[int(a % 1 * 16) * 16 + int(c % 1 * 16)] if g else 0, ('?', 0)); found[area.get(zone, ('',))[0], name][what] += 1
for (zone, name), c in sorted(found.items()):
    if len(sys.argv) < 3 or name in sys.argv[2:]: print(f'{zone or name}: {name}: ' + ', '.join(f'{w} x{k}' for w, k in c.most_common()))
