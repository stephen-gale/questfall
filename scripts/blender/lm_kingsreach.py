# Kingsreach's street furniture, from pictures of Stormwind (Steve 2026-12-25: the city reviewed for fullness): its blue-capped street lamps
# (Valley of Heroes), trees in square stone planters and the three-tiered fountain (Dwarven District), kerbed beds of shrubs and flowers
# (the Park, Cathedral Square) and the barrel wagon (Dwarven District). Set out along the streets by CITY_DRESS in src/engine/town.ts.
#
#   python scripts/blender/lm_kingsreach.py <out dir> [name ...]
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from human import *

ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = ARGS[0], ARGS[1:]
POST = P('#23262e', '#3c4250'); CAP = P('#12306e', '#1f4c98'); LIGHT = Paint('#ffcf6a', top='#ffe9a8', dark=1.0, glow=('#ffb040', 0.7), refine=False)
WHITE = Stone('#8f8f8c', '#7c7f82', '#9c9a92', '#a5a39a', '#5a6a7a', '#55565a'); SHRUB = Paint('#22400f', top='#40601c', dark=0.55, blotch=0.4, smooth=True)
SOIL = Paint('#4a3422', top='#6a4c32', dark=0.8, blotch=0.4); OAK = Paint('#1c3a12', top='#3e6220', dark=0.5, blotch=0.45, smooth=True, var='#3a5c1c'); BARK = P('#5a3f28', '#7a5a3a', 0.7, 0.35)
APPLE = P('#a01c18', '#d03a2a', 0.8); WATER = Paint('#2c7ec0', top='#5cb4e4', dark=0.95, glow=('#3a90d0', 0.12), refine=False); FALL = Paint('#a8dcf4', top='#d8f2ff', dark=0.95, glow=('#80c8f0', 0.2), refine=False)
BLOOM = [P('#b8302c', '#e05a4a', 0.85), P('#d8a828', '#f4d25a', 0.85), P('#7a58c0', '#a888e4', 0.85), P('#c8c4b8', '#f0ece0', 0.85)]

def lamp():
    k = Human('lm_kr_lamp', 3, WHITE); k.box((0.62, 0.62, 0.5), paint=k.st.tones[0], taper=0.88); k.box((0.7, 0.7, 0.12), paint=k.st.foot); k.box((0.62, 0.62, 0.1), (0, 0, 0.48), paint=k.st.trim)
    k.cyl(0.17, 0.09, 0.4, (0, 0, 0.56), n=8, paint=POST); k.cyl(0.085, 0.065, 2.1, (0, 0, 0.9), n=8, paint=POST); k.cyl(0.13, 0.13, 0.08, (0, 0, 1.75), n=8, paint=POST); k.cyl(0.1, 0.27, 0.18, (0, 0, 2.95), n=6, paint=POST)
    k.cyl(0.21, 0.29, 0.52, (0, 0, 3.13), n=6, paint=LIGHT); [k.tube([(math.cos(a) * 0.23, math.sin(a) * 0.23, 3.12), (math.cos(a) * 0.31, math.sin(a) * 0.31, 3.66)], 0.028, POST, n=4) for a in [i * math.tau / 6 for i in range(6)]]; k.cyl(0.29, 0.29, 0.04, (0, 0, 3.38), n=6, paint=POST)
    k.cyl(0.46, 0.2, 0.24, (0, 0, 3.65), n=6, paint=CAP); k.cyl(0.21, 0.04, 0.26, (0, 0, 3.88), n=6, paint=CAP); k.ball(0.06, (0, 0, 4.18), paint=GOLD); return k

def kerb(k, w, d, h=0.42, t=0.32):
    """A low bed walled with pale blocks, a post at each corner."""
    for s in (-1, 1):
        for a, b, L in ((0, s * (d - t) / 2, w), (s * (w - t) / 2, 0, d)):
            n = max(2, round(L / 0.8)); [k.box((L / n * 0.96, t, h) if a == 0 else (t, L / n * 0.96, h), (a + (0 if a else (i + 0.5) * L / n - L / 2), b + (0 if a == 0 else (i + 0.5) * L / n - L / 2), 0), paint=k.st.tones[(i + (s > 0)) % 3], jitter=0.012) for i in range(n)]
    [k.box((t * 1.35, t * 1.35, h * 1.35), (x * (w - t) / 2, y * (d - t) / 2, 0), paint=k.st.trim, taper=0.9) for x in (-1, 1) for y in (-1, 1)]; k.box((w - t, d - t, h * 0.72), paint=SOIL)

def leaves(k, spots, paint): [k.ball(r, (x, y, z), scale=(1, 1, 0.82), paint=paint, sub=2, jitter=0.07) for x, y, z, r in spots]

def flowers(k, w, d, n, z=0.3):
    for i in range(n):
        x, y = k.r.uniform(-w, w), k.r.uniform(-d, d); k.ball(0.17, (x, y, z), scale=(1, 1, 0.7), paint=SHRUB, sub=1); [k.ball(0.075, (x + q * 0.09, y - 0.07 + abs(q) * 0.1, z + 0.14), paint=BLOOM[(i + (q > 0)) % 4], sub=1) for q in (-1, 0, 1)]

def planter():  # (the Dwarven District's: a round apple tree)
    k = Human('lm_kr_planter', 5, WHITE); kerb(k, 2.3, 2.3); k.tube([(0, 0, 0.2), (0.07, 0, 1.1), (-0.04, 0.05, 1.9), (0.02, 0, 2.5)], [0.3, 0.2, 0.17, 0.12], BARK, n=7); [k.tube([(0, 0, 1.75), (x, y, 2.6)], [0.11, 0.05], BARK, n=5) for x, y in ((0.7, 0.2), (-0.65, 0.3), (0.05, -0.7))]
    top = [(0, 0, 3.35, 1.0), (0.85, 0.1, 2.85, 0.78), (-0.8, 0.25, 2.9, 0.8), (0.1, -0.8, 2.8, 0.75), (0.05, 0.85, 2.95, 0.75), (-0.5, -0.5, 3.4, 0.7), (0.55, 0.45, 3.45, 0.68)]; leaves(k, top, OAK)
    [k.ball(0.1, (x + math.cos(a) * r * 0.93, y - abs(math.sin(a)) * r * 0.93, z + 0.1), paint=APPLE, sub=1) for (x, y, z, r), a in zip(top, (0.4, 1.0, 2.3, 1.6, 2.8, 2.0, 0.9))]; flowers(k, 0.75, 0.75, 7, 0.34); return k

def pine():  # (and the tall yellow-green pine beside it)
    k = Human('lm_kr_pine', 6, WHITE); kerb(k, 2.1, 2.1); k.tube([(0, 0, 0.2), (0.04, 0, 2.0), (0, 0, 4.6)], [0.24, 0.15, 0.03], BARK, n=7); N = Paint('#263f14', top='#566a22', dark=0.5, blotch=0.4, var='#45601e')
    for i in range(6):
        z = 1.25 + i * 0.62; r = 1.2 * (1 - i / 6.6); m = k.mark(); k.cyl(r, 0.05, 0.85, (0, 0, z), rot=(k.r.uniform(-4, 4), k.r.uniform(-4, 4), i * 25), n=9, paint=N, jitter=0.07, rings=2)
        [k.box((0.2, 0.34, 0.1), (math.cos(a) * r * 0.95, math.sin(a) * r * 0.95, z - 0.05), rot=(0, 24, math.degrees(a)), paint=N, taper=0.4) for a in [j * math.tau / 7 + i for j in range(7)]]
    flowers(k, 0.65, 0.65, 6, 0.34); return k

def bed():  # (a long kerbed bed)
    k = Human('lm_kr_bed', 7, WHITE); kerb(k, 4.2, 1.6); [k.ball(r, (x, 0.12, 0.55), scale=(1, 0.85, 0.85), paint=SHRUB, sub=2, jitter=0.06) for x, r in ((-1.35, 0.5), (0, 0.6), (1.35, 0.5))]; flowers(k, 1.75, 0.45, 15, 0.36); return k

def fountain():
    k = Human('lm_kr_fountain', 8, WHITE); st = k.st; k.cyl(2.9, 2.9, 0.16, n=8, paint=st.foot); R = 2.6
    for i in range(8):
        a = i * math.tau / 8 + math.tau / 16; L = 2 * R * math.tan(math.pi / 8); m = k.mark(); [k.box((L / 2 * 0.98, 0.36, 0.62), ((j - 0.5) * L / 2, 0, 0.1), paint=st.tones[(i + j) % 3]) for j in (0, 1)]; k.box((L * 1.04, 0.5, 0.12), (0, 0, 0.7), paint=st.trim); k.group(m, loc=(math.cos(a) * R * 0.96, math.sin(a) * R * 0.96, 0), rot=(0, 0, math.degrees(a) + 90))
    k.cyl(2.4, 2.4, 0.06, (0, 0, 0.56), n=8, paint=WATER); k.cyl(0.85, 0.65, 1.1, (0, 0, 0.3), n=8, paint=st.tones[1]); k.cyl(0.95, 0.95, 0.16, (0, 0, 0.6), n=8, paint=st.trim)
    for r, z in ((1.45, 1.35), (0.85, 2.35)): k.cyl(r * 0.6, r, 0.26, (0, 0, z), n=8, paint=st.tones[0]); k.cyl(r * 1.05, r * 1.05, 0.12, (0, 0, z + 0.26), n=8, paint=st.trim); k.cyl(r * 0.9, r * 0.9, 0.04, (0, 0, z + 0.36), n=8, paint=WATER); k.cyl(0.4 * r, 0.32 * r, 0.85, (0, 0, z + 0.3), n=8, paint=st.tones[2])
    k.cyl(0.3, 0.42, 0.2, (0, 0, 3.15), n=8, paint=st.trim); k.ball(0.2, (0, 0, 3.45), paint=st.trim, sub=1)
    for r, z0, z1, n in ((1.5, 1.7, 0.6, 8), (0.88, 2.7, 1.72, 8)):
        for i in range(n): a = i * math.tau / n + 0.39; c, s = math.cos(a), math.sin(a); k.tube([(c * r * 0.95, s * r * 0.95, z0), (c * (r + 0.14), s * (r + 0.14), z0 - 0.18), (c * (r + 0.24), s * (r + 0.24), z1)], [0.06, 0.09, 0.12], FALL, n=5)
    return k

def wagon():  # (three great barrels' worth of ale on a dwarven wagon)
    k = Human('lm_kr_wagon', 9, WHITE); BR = P('#6a4426', '#8c6038', 0.7, 0.35, var='#573620'); [k.box((2.6, 0.24, 0.14), (0, y, 0.72), paint=PLANK) for y in (-0.6, -0.3, 0, 0.3, 0.6)]; [k.box((0.16, 1.5, 0.2), (x, 0, 0.55), paint=TIMBER_D) for x in (-0.85, 0.85)]; [k.tube([(1.2, y, 0.66), (2.5, y * 0.8, 0.35)], 0.06, TIMBER_D, n=5) for y in (-0.45, 0.45)]
    for x in (-0.85, 0.85):
        for y in (-0.88, 0.88):
            k.cyl(0.52, 0.52, 0.12, (x, y + 0.06, 0.52), rot=(90, 0, 0), n=14, paint=TIMBER_D); k.cyl(0.42, 0.42, 0.15, (x, y + 0.075, 0.52), rot=(90, 0, 0), n=14, paint=TIMBER); k.cyl(0.13, 0.13, 0.22, (x, y + 0.11, 0.52), rot=(90, 0, 0), n=8, paint=IRON); [k.box((0.08, 0.17, 0.8), (x, y, 0.52), rot=(0, i * 45, 0), paint=TIMBER_D) for i in range(0)]
    m = k.mark(); k.cyl(0.52, 0.66, 1.0, (0, 0, -1.0), n=12, paint=BR); k.cyl(0.66, 0.52, 1.0, (0, 0, 0), n=12, paint=BR); [k.cyl(r, r, 0.12, (0, 0, z), n=12, paint=IRON) for r, z in ((0.58, -0.9), (0.68, -0.35), (0.68, 0.23), (0.58, 0.78))]; k.cyl(0.44, 0.44, 0.06, (0, 0, 0.98), n=12, paint=LOGEND); k.group(m, loc=(0, 0, 1.45), rot=(0, 90, 0)); k.cyl(0.05, 0.05, 0.25, (1.05, 0, 1.15), rot=(0, 90, 0), n=6, paint=GOLD)
    return k

ALL = {'lamp': lamp, 'planter': planter, 'pine': pine, 'bed': bed, 'fountain': fountain, 'wagon': wagon}
if __name__ == '__main__':
    for n, f in ALL.items():
        if not WANT or n in WANT: f().export(OUT)
