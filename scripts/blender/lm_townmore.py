# What the towns still lacked of WoW's (Steve 2026-12-30: "Continue to fill gaps where you have reliable source material. Don't guess where to place them
# either"): each found by holding every town against WoW's own list of what stands in it (scripts/wow-maps/townplaces.py), and built only where there was a
# picture to build it from (docs/human-towns.md, What else stood there). Fronts toward -Y, in metres.
#
#   STATUES=<dir> python scripts/blender/lm_townmore.py <out> [name ...]      (node scripts/statues.mjs <dir> varian, first)
import sys, os, math
sys.path.insert(0, os.path.dirname(__file__))
from lm_humantowns import *
ARGS = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]
OUT, WANT = (ARGS[0], ARGS[1:]) if ARGS else ('', [])

OUTPLANK = [P('#5e4c42', '#76625a', 0.7, 0.35, var='#4e3e38'), P('#6a564a', '#846e62', 0.7, 0.35, var='#584840'), P('#544238', '#6a564c', 0.7, 0.35, var='#463630')]; OUTTRIM = P('#40322c', '#54443c', 0.75, 0.3); BLACKIRON = P('#26262c', '#3e3e48', 0.65, 0.2)
EBONY = P('#2c2426', '#40363a', 0.7, 0.3, var='#221c1e'); EBONY_L = P('#46393a', '#5c4c4e', 0.7, 0.3, var='#382e30'); LACE = P('#7c8088', '#9ca0a8', 0.8, 0.2); PANE_D = P('#3c4650', '#566470', 0.8, 0.1); WHEELW = P('#5a4c44', '#74645a', 0.7, 0.3, var='#4a3e38')
WEATHERED = P('#6e6658', '#8a8070', 0.68, 0.35, var='#5c5448'); WEATHERED_D = P('#4e463c', '#625a4e', 0.7, 0.3); VANE = P('#7e8486', '#9ca2a4', 0.7, 0.25, var='#6c7274'); RUSTY = P('#6a4a36', '#86604a', 0.7, 0.3)
BRASSY = P('#b08430', '#dcb456', 0.62, 0.2, var='#96702a'); STEELP = P('#8a8c8e', '#b4b6b6', 0.62, 0.28, var='#747678'); STEELD = P('#4a4c52', '#64666e', 0.65, 0.25); COPPERD = P('#7a4430', '#9c5e42', 0.66, 0.25, var='#643626')
TPOLE = P('#6c4e34', '#866446', 0.68, 0.35, var='#5a402a'); TPOLE_D = P('#4c3524', '#624630', 0.7, 0.3); WINGHIDE = P('#8a6844', '#a88460', 0.62, 0.4, var='#6e5032'); WINGHIDE_D = P('#5c4028', '#745238', 0.65, 0.3); BASINS = P('#a4988a', '#bcb0a2', 0.7, 0.3, var='#90857a'); CARVEDB = P('#a89074', '#c4ac8e', 0.65, 0.3)
MOSSST = Stone('#6c6e72', '#5e6064', '#7a7c80', '#7e776c', '#4e4c4c', '#38383a'); LICHEN = P('#6a7458', '#7e8a68', 0.8, 0.3); SAILP = P('#b8a67a', '#d4c498', 0.62, 0.35, var='#9c8a60'); SAILT = P('#4a4236', '#5e5446', 0.7, 0.3); WINDOWG = Paint('#ffd070', dark=1.0, glow=('#f0a030', 0.7))
KINGST = Stone('#7c7e7c', '#6e706e', '#8a8c88', '#969892', '#5e605e', '#3a3c3c'); MARSHR = Paint('#5e4e34', top='#74683e', dark=0.55, blotch=0.5, freq=0.9); MARSHD = Paint('#463a28', top='#5e6436', dark=0.55, blotch=0.4); VINEG = P('#4c6a2c', '#64863a', 0.7, 0.3)
def gem(a, b, g=0.35): return Paint(a, top=b, dark=0.75, glow=(a, g))
GEMS = {'red': gem('#e03048', '#ff8898'), 'green': gem('#58c828', '#c0f870'), 'blue': gem('#3c8ce8', '#a8dcff'), 'yellow': gem('#e8a828', '#ffe890')}

def outhouse():
    """A tall plank privy: iron straps round its corners and its door, a moon cut in it, a shingled cap run out over a deep eave, a boarded step round its foot."""
    k = HTown('huouthouse', 1201, DUSK); w, h, z = 1.3, 2.05, 0.12; k.box((1.7, 1.7, 0.14), (0, 0, 0), paint=OUTTRIM); [k.box((1.76, 0.2, 0.08), (0, -0.75 + i * 0.215, 0.12), rot=(0, k.r.uniform(-1, 1), 0), paint=OUTPLANK[i % 3]) for i in range(8)]; k.box((w * 0.96, w * 0.96, h), (0, 0, z), paint=OUTTRIM)
    for a in range(4):
        m = k.mark(); n = 5
        for i in range(n): k.box((w / n * 0.95, 0.08, h - k.r.uniform(0, 0.05)), (((i + 0.5) / n - 0.5) * w, -w / 2, z), rot=(0, k.r.uniform(-0.9, 0.9), 0), paint=OUTPLANK[(i * 2 + a) % 3])
        [k.box((w + 0.12, 0.07, 0.13), (0, -w / 2 - 0.05, q), paint=OUTTRIM) for q in ((z, z + h - 0.13) if a else (z + h - 0.13,))]
        k.box((0.18, 0.18, h + 0.03), (-w / 2, -w / 2, z), paint=OUTTRIM)
        for q in (0.12, 1.0, 1.72): k.box((0.32, 0.1, 0.16), (-w / 2 + 0.12, -w / 2 - 0.06, z + q), paint=BLACKIRON); k.box((0.1, 0.32, 0.16), (-w / 2 - 0.06, -w / 2 + 0.12, z + q), paint=BLACKIRON); [k.ball(0.028, (-w / 2 + e, -w / 2 - 0.115, z + q + 0.08), paint=STUD_M, sub=1) for e in (0.03, 0.2)]
        k.group(m, rot=(0, 0, 90 * a))
    F = -w / 2 - 0.07; [k.box((0.075, 0.07, 1.78), (s * 0.41, F, z + 0.06), paint=OUTTRIM) for s in (-1, 1)]; k.box((0.9, 0.07, 0.08), (0, F, z + 1.8), paint=OUTTRIM); [k.box((0.24, 0.07, 1.72), ((i - 1) * 0.25, F, z + 0.08), paint=OUTPLANK[(i + 1) % 3]) for i in range(3)]
    [k.box((0.56, 0.06, 0.1), (-0.1, F - 0.05, z + q), paint=BLACKIRON) for q in (0.36, 1.18)]; [k.ball(0.03, (x, F - 0.09, z + q + 0.05), paint=STUD_M, sub=1) for q in (0.36, 1.18) for x in (-0.33, -0.12, 0.12)]; k.ring(0.075, 0, 0.03, n=8, paint=BLACKIRON); k.group(k.mark() - 1, rot=(90, 0, 0)); k.group(k.mark() - 1, loc=(0.27, F - 0.06, z + 0.86))
    arc = [(cos(rad(a)) * 0.17, sin(rad(a)) * 0.17) for a in range(-110, 111, 22)]; k.prism([(x - 0.05, z + 1.5 + y) for x, y in arc] + [(x * 0.72 + 0.01, z + 1.5 + y * 0.82) for x, y in arc[::-1]], F - 0.05, F, VOID)
    zt = z + h; k.box((w + 0.62, w + 0.62, 0.13), (0, 0, zt - 0.02), paint=OUTTRIM); k.hip(w + 0.36, w + 0.36, zt + 0.1, 0.62, Roof('#6e5c50', '#5e4e44', '#40342e'), rows=4, over=0.2, n=4); k.ball(0.1, (0, 0, zt + 0.72), paint=OUTTRIM, sub=1); return k

def hearse():
    """The black hearse outside every graveyard town: a planked box wider at its head, an oval pane hung with lace in each side, a slatted lid under a rail of iron spikes, four boarded wheels."""
    k = HTown('huhearse', 1202, DUSK); L, z = 2.7, 0.72
    def body(w0, w1, z0, z1, l0, l1, p): v = [(sx * (w0 if i < 1 else w1) / 2, sy * (l0 if i < 1 else l1) / 2 + 0.2, (z0, z1)[i]) for i in (0, 1) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; k.mesh(v, [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], p)
    k.box((1.24, L + 0.2, 0.13), (0, 0.2, z - 0.12), paint=EBONY); k.box((1.42, L + 0.3, 0.1), (0, 0.2, z), paint=EBONY_L); [k.box((0.05, L + 0.32, 0.05), (s * 0.72, 0.2, z + 0.05), paint=STUD_M) for s in (-1, 1)]; body(1.0, 1.26, z + 0.08, z + 1.02, L - 0.3, L, EBONY)
    for s in (-1, 1): # (its planked sides, leaning out, and the pane)
        m = k.mark(); [k.box((0.035, 0.27, 0.92), (0, (i - 4) * 0.29, 0), paint=EBONY_L if i % 2 else EBONY) for i in range(9)]
        N = 20; el = lambda a, b, t, p: k.mesh([(q, cos(tau * i / N) * a, 0.47 + sin(tau * i / N) * b) for q in (0, t) for i in range(N)], [list(range(N, 2 * N))] + [[i, (i + 1) % N, N + (i + 1) % N, N + i] for i in range(N)], p)
        el(0.92, 0.36, 0.055, EBONY); [k.tube([(0.05, cos(tau * i / N) * 0.9, 0.47 + sin(tau * i / N) * 0.345), (0.05, cos(tau * (i + 1) / N) * 0.9, 0.47 + sin(tau * (i + 1) / N) * 0.345)], 0.035, STUD_M, n=4) for i in range(N)]; el(0.84, 0.3, 0.062, PANE_D)
        for i in range(9): y = (i - 4) * 0.19; hh = 0.29 * math.sqrt(max(0, 1 - (y / 0.84) ** 2)); k.box((0.02, 0.17, hh * (0.95 if i % 2 else 0.75)), (0.066, y, 0.47 + hh * (0.03 if i % 2 else 0.22)), paint=LACE)
        [k.box((0.05, 0.09, 0.96), (0.03, q * 1.28, 0), paint=EBONY) for q in (-1, 1)]; [k.box((0.05, 0.2, 0.16), (0.045, q * 1.24, h), paint=BLACKIRON) for q in (-1, 1) for h in (0.02, 0.8)]
        if s < 0: k.group(m, rot=(0, 0, 180))
        k.group(m, rot=(0, s * 8, 0)); k.group(m, loc=(s * 0.51, 0.2, z + 0.09))
    zt = z + 1.02; k.box((1.46, L + 0.18, 0.1), (0, 0.2, zt), paint=EBONY); k.box((1.32, L + 0.02, 0.08), (0, 0.2, zt + 0.09), paint=EBONY_L, taper=0.94); [k.box((1.14, 0.1, 0.07), (0, 0.2 + (i - 3.5) * 0.34, zt + 0.16), paint=EBONY) for i in range(8)]; [k.box((0.09, L - 0.15, 0.09), (s * 0.55, 0.2, zt + 0.16), paint=EBONY_L) for s in (-1, 1)]
    for i in range(14): [(k.cyl(0.018, 0.018, 0.2, (s * 0.68, 0.2 + (i - 6.5) * 0.2, zt + 0.1), n=4, paint=BLACKIRON), k.cyl(0.036, 0.0, 0.11, (s * 0.68, 0.2 + (i - 6.5) * 0.2, zt + 0.28), n=4, paint=BLACKIRON)) for s in (-1, 1)]
    [k.box((0.03, L - 0.1, 0.03), (s * 0.68, 0.2, zt + 0.23), paint=BLACKIRON) for s in (-1, 1)]; [(k.cyl(0.05, 0.05, 0.3, (s * 0.68, 0.2 + q * 1.38, zt + 0.08), n=6, paint=BLACKIRON), k.cyl(0.07, 0.0, 0.2, (s * 0.68, 0.2 + q * 1.38, zt + 0.38), n=5, paint=STUD_M)) for s in (-1, 1) for q in (-1, 1)]
    for s in (-1, 1):
        for y, R in ((-0.85, 0.36), (1.15, 0.46)):
            m = k.mark(); k.cyl(R * 0.9, R * 0.9, 0.08, (-0.04, 0, 0), rot=(0, 90, 0), n=14, paint=WHEELW); [k.box((0.1, 0.03, R * 1.7), (0, (i - 1) * R * 0.5, -R * 0.85), paint=EBONY) for i in range(3)]; [k.tube([(0, cos(tau * i / 14) * R, sin(tau * i / 14) * R), (0, cos(tau * (i + 1) / 14) * R, sin(tau * (i + 1) / 14) * R)], 0.055, BLACKIRON, n=4) for i in range(14)]
            k.cyl(R * 0.36, R * 0.3, 0.09, (0.02, 0, 0), rot=(0, 90, 0), n=10, paint=STUD_M); k.cyl(R * 0.16, R * 0.12, 0.14, (0.03, 0, 0), rot=(0, 90, 0), n=7, paint=BLACKIRON)
            if s < 0: k.group(m, rot=(0, 0, 180))
            k.group(m, loc=(s * 0.8, y, R))
    [k.box((1.5, 0.09, 0.09), (0, y, h), paint=BLACKIRON) for y, h in ((-0.85, 0.34), (1.15, 0.43))]; k.box((1.0, 0.4, 0.09), (0, -1.45, 0.98), paint=EBONY_L); k.box((1.0, 0.08, 0.42), (0, -1.27, 1.02), rot=(8, 0, 0), paint=EBONY); k.box((0.95, 0.36, 0.08), (0, -1.62, 0.58), rot=(16, 0, 0), paint=EBONY); [k.tube([(s * 0.44, -1.4, 0.5), (s * 0.5, -2.2, 0.4), (s * 0.46, -2.9, 0.1)], [0.055, 0.05, 0.04], WHEELW, n=6) for s in (-1, 1)]; k.lantern(0.62, -1.42, 1.3, 0.9, GLASSD); return k

def windmill():
    """Westfall's wind pump: four splayed legs on stone feet braced across, a boarded platform, the head on it with its many-bladed wheel and square tail vane."""
    k = HTown('huwindmill', 1203, WEST); H = 3.7
    for sx in (-1, 1):
        for sy in (-1, 1): k.box((0.62, 0.62, 0.3), (sx * 1.02, sy * 1.02, 0), paint=k.st.tones[(sx + sy) % 3], taper=0.86); k.box((0.44, 0.44, 0.16), (sx * 1.0, sy * 1.0, 0.29), paint=k.st.trim); k.tube([(sx * 1.0, sy * 1.0, 0.3), (sx * 0.5, sy * 0.5, H)], [0.13, 0.11], WEATHERED, n=4); [k.tube([(sx * q, sy * q, z), (sx * q * 0.985, sy * q * 0.985, z + 0.09)], 0.155, RUSTY, n=4) for q, z in ((0.93, 0.75), (0.56, 3.2))]
    for a in range(4):
        m = k.mark()
        for z0, z1 in ((0.55, 1.75), (1.75, 2.85)): f = lambda z: 1.0 - 0.5 * (z - 0.3) / (H - 0.3); [k.tube([(s * f(z0), -f(z0) - 0.06 - 0.03 * s, z0), (-s * f(z1), -f(z1) - 0.06 - 0.03 * s, z1)], 0.05, WEATHERED_D, n=4) for s in (-1, 1)]; k.box((2 * f(z1) + 0.16, 0.1, 0.13), (0, -f(z1) - 0.03, z1), paint=WEATHERED)
        k.group(m, rot=(0, 0, 90 * a))
    m = k.mark(); [k.box((0.11, 0.07, 3.45), (x, 0.0, 0.25), paint=WEATHERED) for x in (-0.18, 0.18)]; [k.box((0.44, 0.09, 0.05), (0, 0, 0.5 + i * 0.3), paint=WEATHERED_D) for i in range(11)]; k.group(m, rot=(8, 0, 0)); k.group(m, loc=(0, -1.03, 0)); k.cyl(0.05, 0.05, H, (0, 0, 0.1), n=6, paint=RUSTY); k.cyl(0.2, 0.24, 0.5, (0, 0, 0), n=9, paint=k.st.foot)
    k.cyl(0.88, 0.98, 0.14, (0, 0, H - 0.05), n=8, paint=WEATHERED_D, rot=(0, 0, 22.5)); [k.box((0.2, 1.7 if i in (2, 3, 4) else 1.2, 0.07), ((i - 3) * 0.23, 0, H + 0.08), paint=WEATHERED) for i in range(7)]; [k.box((0.34, 0.09, 0.42), (cos(a) * 0.86, sin(a) * 0.86, H + 0.12), rot=(0, 0, math.degrees(a) + 90), paint=(WEATHERED, WEATHERED_D)[i % 2]) for i, a in enumerate(tau * (i + 0.5) / 16 for i in range(16))]; k.ring(0.93, H + 0.46, 0.07, n=16, paint=RUSTY)
    k.box((0.62, 0.95, 0.72), (0, 0.05, H + 0.15), paint=WEATHERED, taper=1.22); [k.box((0.66 + z * 0.16, 1.0 + z * 0.2, 0.08), (0, 0.05, H + 0.15 + z), paint=WEATHERED_D) for z in (0.12, 0.55)]; k.pitched(0.42, H + 0.86, 0.26, -0.55, 0.65, HTAN, rows=2, n=4, over=0.1); hz = H + 0.6; k.cyl(0.07, 0.07, 0.9, (0, -0.35, hz), rot=(90, 0, 0), n=7, paint=BLACKIRON)
    m = k.mark(); k.cyl(0.17, 0.12, 0.2, (0, 0, 0), rot=(90, 0, 0), n=9, paint=RUSTY)
    for i in range(12):
        b = k.mark(); k.box((0.05, 0.05, 1.15), (0, 0, 0.08), paint=WEATHERED_D); k.mesh([(x, y, z) for y in (-0.02, 0.02) for x, z in ((-0.08, 0.42), (0.08, 0.42), (0.23, 1.22), (-0.16, 1.28))], [[0, 1, 2, 3], [7, 6, 5, 4], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], VANE); k.group(b, rot=(0, 0, 24)); k.group(b, rot=(0, 30 * i, 0))
    for R in (0.5, 1.02): [k.tube([(cos(tau * i / 24) * R, 0.05, sin(tau * i / 24) * R), (cos(tau * (i + 1) / 24) * R, 0.05, sin(tau * (i + 1) / 24) * R)], 0.028, RUSTY, n=4) for i in range(24)]
    k.group(m, loc=(0, -1.15, hz)); k.box((0.08, 1.35, 0.1), (0, 1.15, hz + 0.05), paint=WEATHERED); k.box((0.05, 0.75, 0.75), (0, 1.85, hz - 0.3), paint=VANE); [k.box((0.08, 0.8, 0.07), (0, 1.85, hz - 0.32 + q), paint=RUSTY) for q in (0, 0.72)]; [k.box((0.075, 0.04, 0.74), (0, 1.85 + q, hz - 0.3), paint=RUSTY) for q in (-0.2, 0.15)]; return k

def steamtank():
    """Ironforge's steam tank: a hull of steel plates with brass at every corner, four drum wheels with their brass studs, a long brass-mouthed gun laid up over the bow, copper boilers slung at its sides, twin funnels."""
    k = HTown('husteamtank', 1204, VIO)
    def hull(p, x): return [(s * x, y, z) for s in (-1, 1) for y, z in p]
    pro = [(-1.55, 0.42), (-1.62, 0.95), (-1.05, 1.5), (0.85, 1.62), (1.5, 1.2), (1.5, 0.42)]; n = len(pro); k.mesh(hull(pro, 0.78), [list(range(n)), list(range(2 * n - 1, n - 1, -1))] + [[i, (i + 1) % n, n + (i + 1) % n, n + i] for i in range(n)], STEELP)
    for s in (-1, 1): [k.tube([(s * 0.79, *pro[i]), (s * 0.79, *pro[(i + 1) % n])], 0.075, BRASSY, n=4) for i in range(n)]; [k.ball(0.035, (s * 0.84, y, z), paint=STUD_M, sub=1) for i in range(n - 1) for y, z in ((pro[i][0] * 0.6 + pro[i + 1][0] * 0.4, pro[i][1] * 0.6 + pro[i + 1][1] * 0.4),)]
    [k.tube([(-0.79, *pro[i]), (0.79, *pro[i])], 0.075, BRASSY, n=4) for i in range(n)]; k.box((0.09, 0.13, 0.55), (0, -1.6, 0.4), rot=(4, 0, 0), paint=BRASSY); [k.box((0.5, 0.05, 0.36), (s * 0.4, -1.66, 0.5), rot=(4, 0, 0), paint=STEELD) for s in (-1, 1)]; [k.box((0.4, 0.05, 0.08), (s * 0.4, -1.7, 0.65), rot=(4, 0, 0), paint=VOID) for s in (-1, 1)]; [k.cyl(0.07, 0.05, 0.28, (s * 0.4, -1.66, 0.82), rot=(90, 0, 0), n=7, paint=BLACKIRON) for s in (-1, 1)]
    m = k.mark(); [k.box((0.62, 0.6, 0.05), (s * 0.36, 0, 0), paint=STEELD) for s in (-1, 1)]; [k.ball(0.03, (s * 0.36 + a * 0.24, b * 0.23, 0.06), paint=BRASSY, sub=1) for s in (-1, 1) for a in (-1, 1) for b in (-1, 1)]; k.group(m, rot=(44, 0, 0)); k.group(m, loc=(0, -1.35, 1.24))
    for s in (-1, 1):
        for y in (-0.82, 0.62):
            m = k.mark(); R = 0.62; k.cyl(R, R, 0.34, (0, 0, 0), rot=(0, 90, 0), n=16, paint=STEELD); [k.cyl(R + 0.045, R + 0.045, 0.07, (x, 0, 0), rot=(0, 90, 0), n=16, paint=BRASSY) for x in (0.0, 0.27)]; k.cyl(R * 0.8, R * 0.8, 0.03, (0.33, 0, 0), rot=(0, 90, 0), n=16, paint=STEELD); k.cyl(R * 0.45, R * 0.42, 0.06, (0.34, 0, 0), rot=(0, 90, 0), n=12, paint=STEELP)
            [k.ball(0.085, (0.37, cos(tau * i / 8) * R * 0.66, sin(tau * i / 8) * R * 0.66), scale=(0.5, 1, 1), paint=BRASSY, sub=1) for i in range(8)]; k.box((0.03, 0.2, 0.1), (0.4, 0, 0.02), paint=STEELD); k.box((0.03, 0.06, 0.2), (0.4, 0, -0.16), paint=STEELD) # (the hammer on its hub)
            [k.box((0.3, 0.1, 0.05), (0.17, cos(a) * (R + 0.01), sin(a) * (R + 0.01) - 0.025), rot=(math.degrees(a) - 90, 0, 0), paint=BLACKIRON) for a in (tau * i / 16 for i in range(16))]
            if s < 0: k.group(m, rot=(0, 0, 180))
            k.group(m, loc=(s * 0.84, y, R))
        m = k.mark(); k.cyl(0.29, 0.29, 1.05, (0, 0, 0), rot=(90, 0, 0), n=8, paint=COPPERD); [k.ring(0.315, 0, 0.07, n=8, paint=BLACKIRON) or k.group(k.mark() - 1, rot=(90, 0, 0)) or k.group(k.mark() - 1, loc=(0, -y, 0)) for y in (0.08, 0.5, 0.92)]; k.cyl(0.18, 0.12, 0.08, (0, -1.04, 0), rot=(90, 0, 0), n=8, paint=BRASSY); k.group(m, loc=(s * 1.02, 0.65, 1.42)); k.tube([(s * 1.02, 0.6, 1.42), (s * 1.02, 0.85, 1.42), (s * 0.8, 0.98, 1.4)], 0.07, BRASSY, n=6)
    k.cyl(0.62, 0.52, 0.3, (0, 0.05, 1.52), n=10, paint=STEELD); k.ring(0.64, 1.52, 0.09, at=(0, 0.05), n=10, paint=BRASSY); [k.box((0.13, 0.7, 0.4), (s * 0.27, 0.0, 1.78), paint=STEELP) for s in (-1, 1)]
    m = k.mark(); k.lathe([(0.2, -0.35), (0.26, -0.25), (0.26, 0.2), (0.17, 0.28), (0.17, 0.75), (0.27, 0.8), (0.27, 1.0), (0.17, 1.05), (0.17, 1.55), (0.24, 1.62), (0.33, 1.85), (0.33, 2.05), (0.26, 2.25), (0.19, 2.25)], (0, 0, 0), 10, STEELP); [k.ring(r, z, h, n=10, paint=BRASSY) for r, z, h in ((0.285, -0.05, 0.12), (0.295, 0.84, 0.12), (0.35, 1.78, 0.08), (0.35, 2.0, 0.07), (0.27, 2.2, 0.07))]; [k.box((0.05, 0.05, 1.3), (cos(a) * 0.18, sin(a) * 0.18, 0.3), paint=BRASSY) for a in (0.5, 2.6, 4.7)]; k.cyl(0.18, 0.18, 0.02, (0, 0, 2.25), n=10, paint=SOOT); k.group(m, rot=(64, 0, 0)); k.group(m, loc=(0, 0.1, 1.98))
    for s in (-1, 1): m = k.mark(); k.cyl(0.11, 0.12, 0.55, (0, 0, 0), n=8, paint=STEELD); k.ring(0.15, 0.4, 0.1, n=8, paint=BRASSY); k.cyl(0.13, 0.2, 0.42, (0, 0, 0.5), n=8, paint=STEELD); k.cyl(0.16, 0.16, 0.02, (0, 0, 0.92), n=8, paint=SOOT); k.group(m, rot=(-26, s * 6, 0)); k.group(m, loc=(s * 0.45, 1.2, 1.35))
    k.box((0.55, 0.5, 0.42), (0, 1.0, 1.6), paint=STEELP); [k.box((0.6, 0.06, 0.46), (0, 1.0 + q, 1.59), paint=BRASSY) for q in (-0.22, 0.22)]; return k

def refuge():
    """The cave at the back of Marshal's Refuge: a mossy hump of rock, its wide mouth going back into the dark, crystals of all four colours growing round it."""
    k = HTown('hurefugecave', 1205, WEST); W, H = 1.75, 2.3; r = k.r; arc = [(-W, 0), (-W * 1.02, H * 0.45), (-W * 0.7, H * 0.86), (-W * 0.1, H), (W * 0.6, H * 0.9), (W * 1.0, H * 0.5), (W * 0.96, 0)]
    for x, y, z, s, q in ((-2.7, 0.2, 0, 1.55, 1.5), (2.7, 0.3, 0, 1.6, 1.45), (-1.9, 1.9, 0, 1.9, 1.5), (1.9, 2.0, 0, 1.95, 1.4), (0, 2.7, 0, 2.0, 1.4), (-1.2, 1.2, 2.35, 1.35, 0.8), (1.1, 1.3, 2.4, 1.4, 0.8), (0, 2.1, 2.3, 1.5, 0.75), (-3.6, 1.3, 0, 1.0, 1.0), (3.6, 1.5, 0, 1.05, 0.95)): k.rock(s, (x, y, z), scale=(1, 1, q), paint=MARSHR, sub=2, rough=0.3)
    m = k.mark(); k.prism(arc, -0.35, -0.2, VOID); k.prism([(x * 1.02, z * 1.01) for x, z in arc], -0.21, 1.6, MARSHD); k.group(m, loc=(0, -0.55, 0))
    for i in range(11): t = i / 10 * pi; q = r.uniform(0.5, 0.72); k.rock(q, (-cos(t) * (W + 0.35), -0.95 + r.uniform(-0.12, 0.12), sin(t) * (H + 0.18)), scale=(1, 0.95, 0.95), paint=MARSHR if i % 3 else MARSHD, sub=2, rough=0.32)
    for x, z, h in ((-0.95, 2.2, 0.55), (-0.3, 2.35, 0.8), (0.55, 2.3, 0.45), (1.1, 2.0, 0.6)): k.cyl(0.0, 0.16, h, (x, -0.95, z - h), n=6, paint=MARSHD)
    def cluster(x, y, z, s, col, n=6):
        for i in range(n):
            a = tau * i / n + r.uniform(-0.3, 0.3); L = s * (1.15 if i == 0 else r.uniform(0.55, 0.95)); w = Vector((cos(a) * (0.12 if i == 0 else 0.6), sin(a) * (0.12 if i == 0 else 0.6) - 0.15, 1)).normalized(); at = Vector((x + cos(a) * s * 0.16, y + sin(a) * s * 0.16, z - 0.1)); k.tube([tuple(at), tuple(at + w * L * 0.7), tuple(at + w * L)], [s * 0.13, s * 0.16, 0.012], GEMS[col], n=6)
    for x_, y_, z_, s_, *c_ in ((-2.35, -1.75, 0, 1.0, 'yellow', 7), (-1.45, -1.55, 0, 0.8, 'red', 7), (1.4, -1.6, 0, 0.75, 'blue', 6), (2.35, -1.75, 0, 1.15, 'green', 7), (-0.75, -0.85, 0, 0.45, 'green', 5), (0.7, -0.85, 0, 0.42, 'blue', 5), (-3.35, -0.45, 0, 0.7, 'green', 5), (3.4, -0.5, 0, 0.7, 'red', 5), (-1.6, 0.1, 2.9, 0.65, 'green', 5), (1.5, 0.1, 3.0, 0.6, 'yellow', 5), (0.1, 0.1, 3.25, 0.5, 'blue', 5)): cluster(x_, y_, z_, s_ * 1.35, *c_)
    for x, z in ((-1.35, 2.75), (0.4, 2.95), (1.55, 2.5)): k.tube([(x, -0.9, z), (x + 0.1, -1.55, z - 0.35), (x + 0.02, -1.5, z - 1.0), (x + 0.12, -1.42, z - 1.5)], [0.055, 0.05, 0.045, 0.02], VINEG, n=5); [k.ball(0.1, (x + 0.06 * (-1) ** i, -1.52, z - 0.45 - i * 0.25), scale=(1, 0.4, 0.8), paint=VINEG, sub=1) for i in range(4)]
    [k.ball(0.3, (x, y, 0.1), scale=(1.2, 1, 0.8), paint=BUSH, sub=1, jitter=0.07) for x, y in ((-3.0, -1.1), (3.1, -1.25), (-3.9, 0.4))]; k.group(0, scale=0.92); k.group(0, loc=(0, -0.95, 0)); return k

def twing(k, s, L=1.55, n=3):
    """One wing of the Tauren's wind pump: two poles lashed end to end, a hide of feathers' edge hung under."""
    m = k.mark(); [(k.tube([(0.08, 0, z), (L, 0, z + 0.06)], [0.075, 0.06], TPOLE, n=6), [k.cyl(0.095, 0.095, 0.07, (0.25 + i * L * 0.3, 0, z + 0.02 + i * 0.015), rot=(0, 90, 0), n=6, paint=TPOLE_D) for i in range(4)]) for z in (0.0, 0.17)]
    N = 7; top = [(0.12 + (L - 0.2) * i / N, -0.02) for i in range(N + 1)]; bot = [(x, -0.62 + 0.2 * abs(i / N - 0.55) - (0.09 if i % 2 else 0)) for i, (x, _) in enumerate(top)]
    for i in range(N): k.mesh([(x, y, z) for y in (-0.025, 0.025) for x, z in (top[i], top[i + 1], bot[i + 1], bot[i])], [[0, 1, 2, 3], [7, 6, 5, 4], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], (WINGHIDE, WINGHIDE_D)[i % 2]); k.box((0.03, 0.08, 0.08), (top[i][0] + 0.08, 0, -0.08), paint=STITCHROPE)
    k.group(m, rot=(0, -24, 0))
    if s < 0: k.group(m, rot=(0, 0, 180))
    return m
def birdhead(k, z, s=1.0):
    """The carved bird's head at its top, ringed like a totem, its beak to the wind."""
    k.cyl(0.13 * s, 0.17 * s, 0.4 * s, (0, 0, z), n=8, paint=TPOLE); [k.ring(0.175 * s, z + q * s, 0.06 * s, n=8, paint=TPOLE_D) for q in (0.05, 0.2, 0.35)]; k.ball(0.23 * s, (0, -0.02, z + 0.56 * s), scale=(0.9, 1.05, 0.8), paint=CARVEDB, sub=2); k.tube([(0, -0.16 * s, z + 0.56 * s), (0, -0.38 * s, z + 0.55 * s), (0, -0.48 * s, z + 0.42 * s)], [0.12 * s, 0.08 * s, 0.012], CARVEDB, n=6); [k.ball(0.04 * s, (q * 0.17 * s, -0.14 * s, z + 0.62 * s), paint=VOID, sub=1) for q in (-1, 1)]; k.box((0.4 * s, 0.1 * s, 0.05 * s), (0, -0.1 * s, z + 0.68 * s), paint=TPOLE_D)
def tmillsmall():
    """The Tauren's wind pump over its trough: a round basin of pale stone with water in it, a lashed post on struts, two hide wings and a carved bird's head."""
    k = HTown('tmillsmall', 1206, WEST); k.lathe([(0.72, 0), (0.98, 0.1), (1.05, 0.38), (0.98, 0.44), (0.82, 0.42), (0.76, 0.26)], (0, 0, 0), 10, BASINS); k.cyl(0.84, 0.84, 0.03, (0, 0, 0.29), n=12, paint=WATERB); [k.box((0.05, 0.12, 0.4), (cos(a) * 1.0, sin(a) * 1.0, 0.03), rot=(0, 0, math.degrees(a)), paint=TPOLE_D) for a in (tau * (i + 0.5) / 10 for i in range(10))]
    k.tube([(0, 0, 0.1), (0, 0, 1.75)], [0.13, 0.12], TPOLE, n=7); k.cyl(0.24, 0.2, 0.42, (0, 0, 1.0), n=8, paint=TPOLE); [k.ring(0.25, z, 0.07, n=8, paint=TPOLE_D) for z in (1.04, 1.3)]; [k.tube([(cos(a) * 0.42, sin(a) * 0.42, 0.2), (cos(a) * 0.17, sin(a) * 0.17, 1.12)], [0.07, 0.055], CARVEDB, n=5) for a in (0.6, 2.7, 4.7)]
    for s in (-1, 1): m = twing(k, s, 1.6); k.group(m, loc=(s * 0.02, 0, 1.55))
    birdhead(k, 1.65, 1.05); return k
def millhead(k, H):
    """The stage at a tall mill's head, and on it the bird-headed post with its great hide wings."""
    [k.tube([(cos(a) * 0.14, sin(a) * 0.14, H - 0.65), (cos(a) * 0.62, sin(a) * 0.62, H)], 0.05, TPOLE_D, n=5) for a in (tau * i / 6 for i in range(6))]; k.cyl(0.7, 0.76, 0.12, (0, 0, H - 0.02), n=8, paint=TPOLE); k.ring(0.78, H + 0.06, 0.09, n=8, paint=TPOLE_D); [k.box((0.2, 1.36 - abs(i - 2.5) * 0.12, 0.05), ((i - 2.5) * 0.215, 0, H + 0.12), paint=WINGHIDE) for i in range(6)]
    [k.tube([(cos(a) * 0.4, sin(a) * 0.4, H + 0.1), (cos(a) * 0.15, sin(a) * 0.15, H + 0.95)], [0.085, 0.065], TPOLE, n=5) for a in (0.6, 2.55, 3.75, 5.7)]; k.tube([(0, 0, H + 0.1), (0, 0, H + 1.2)], 0.12, TPOLE, n=7); k.ring(0.2, H + 0.85, 0.12, n=8, paint=STITCHROPE)
    for s in (-1, 1): m = twing(k, s, 1.95); k.group(m, loc=(s * 0.02, 0, H + 1.05))
    birdhead(k, H + 1.15, 1.0); [k.tube([(s * 0.5, 0.0, H + 1.25), (s * 0.5, 0, H + 0.6)], 0.015, STITCHROPE, n=4) for s in (-1, 1)]
def tmilltall():
    """The Tauren's tall windmill: a lashed pole four times a brave's height, an eight-sided stage at its head, and on it the bird-headed post with its great hide wings."""
    k = HTown('tmilltall', 1207, WEST); H = 5.2; k.cyl(0.62, 0.26, 0.85, (0, 0, 0), n=6, paint=TPOLE_D); [k.rock(0.26, (cos(a) * 0.62, sin(a) * 0.62, 0), paint=BASINS, sub=1) for a in (tau * i / 7 for i in range(7))]; k.tube([(0, 0, 0.3), (0.03, 0, 2.6), (0, 0, H)], [0.2, 0.17, 0.15], TPOLE, n=8); [k.cyl(0.215, 0.21, 0.24, (0.015, 0, z), n=8, paint=STITCHROPE) for z in (1.3, 2.55, 3.9)]
    [k.box((0.05, 0.3, 0.05), (0.02, -0.13, 1.7 + i * 0.4), paint=TPOLE_D) for i in range(8)]; millhead(k, H); return k

def belltentm():
    """The Tauren's tall hut as Bloodhoof and the Crossroads have it, the great windmill's pole standing out of its peak."""
    import lm_pact2
    k = lm_pact2.belltent(); k.name = 'lm_pt_belltentm'; k.S = WEST; k.barge = TIMBER; H = 6.2
    k.tube([(0, 0, 3.6), (0, 0, H)], [0.17, 0.13], TPOLE, n=8); [k.cyl(0.19, 0.18, 0.16, (0, 0, z), n=8, paint=STITCHROPE) for z in (4.75, 5.6)]; millhead(k, H); return k
def tirismill():
    """Tirisfal's mill (Ambermill's three): a stone cone on a wide skirt of buttresses, timber hoops round it, a yellow window, ten patched sails on a double-ringed wheel, one of them bare."""
    k = HTown('tirismill', 1208, MOSSST); k.drum(1.95, 1.55, 0, 1.25, 4, n=13, proud=0.06); k.drum(1.28, 0.95, 1.25, 3.7, 7, n=11, proud=0.05); [k.box((0.7, 0.12, 0.35), (cos(a) * (1.86 - z * 0.33), sin(a) * (1.86 - z * 0.33), z), rot=(0, 0, math.degrees(a) + 90), paint=LICHEN) for a, z in ((0.2, 0.2), (2.4, 0.7), (4.1, 0.15), (5.3, 0.75))]
    for i in range(8): a = tau * (i + 0.5) / 8; k.tube([(cos(a) * 2.12, sin(a) * 2.12, 0), (cos(a) * 1.58, sin(a) * 1.58, 1.3)], [0.13, 0.11], DKTIMBER, n=4)
    for R, z in ((1.68, 1.2), (1.03, 3.55)): [k.tube([(cos(tau * i / 16) * R, sin(tau * i / 16) * R, z), (cos(tau * (i + 1) / 16) * R, sin(tau * (i + 1) / 16) * R, z)], 0.11, DKTIMBER, n=4) for i in range(16)]
    m = k.mark(); k.hip(2.1, 2.1, 3.6, 1.6, HGREY, rows=5, over=0.15, n=8); k.ball(0.1, (0, 0, 5.2), paint=BLACKIRON, sub=1); k.box((0.95, 0.34, 1.15), (0, -1.88, 0), paint=DKTIMBER); k.box((0.7, 0.4, 0.98), (0, -1.9, 0), paint=EBONY); [k.box((0.74, 0.44, 0.07), (0, -1.9, z), paint=BLACKIRON) for z in (0.22, 0.7)]
    for a in (28, 152, -20): b = k.mark(); k.box((0.44, 0.16, 0.62), (0, -1.09, 2.45), rot=(-8, 0, 0), paint=DKTIMBER); k.box((0.28, 0.2, 0.44), (0, -1.1, 2.54), rot=(-8, 0, 0), paint=WINDOWG); k.box((0.05, 0.22, 0.46), (0, -1.11, 2.53), rot=(-8, 0, 0), paint=DKTIMBER); k.group(b, rot=(0, 0, a))
    hz = 3.35; k.cyl(0.13, 0.13, 1.3, (0, -0.7, hz), rot=(90, 0, 0), n=8, paint=DKTIMBER); m = k.mark(); k.cyl(0.22, 0.14, 0.24, (0, 0.05, 0), rot=(90, 0, 0), n=9, paint=BLACKIRON)
    for R in (0.72, 0.42): [k.tube([(cos(tau * i / 20) * R, 0, sin(tau * i / 20) * R), (cos(tau * (i + 1) / 20) * R, 0, sin(tau * (i + 1) / 20) * R)], 0.045, SAILT, n=4) for i in range(20)]
    for i in range(10):
        b = k.mark(); k.box((0.075, 0.075, 1.85), (0, 0, 0.1), paint=SAILT)
        if i == 3: [k.box((0.24, 0.04, 0.05), (0.02, 0, z), paint=SAILT) for z in (1.0, 1.35, 1.7)]; k.mesh([(0.0, -0.02, 0.9), (0.2, -0.02, 1.0), (0.16, -0.02, 1.22), (0.05, -0.02, 1.4), (0.0, 0.02, 0.9), (0.2, 0.02, 1.0), (0.16, 0.02, 1.22), (0.05, 0.02, 1.4)], [[0, 1, 2, 3], [7, 6, 5, 4], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], SAILT)
        else:
            e = k.r.uniform(-0.06, 0.06); v = [(-0.1, 0.8), (0.12, 0.8), (0.25, 1.92 + e), (0.05, 1.86), (-0.17, 1.98 - e)]; n = 5; k.mesh([(x, y, z) for y in (-0.035, 0.035) for x, z in v], [list(range(n)), list(range(2 * n - 1, n - 1, -1))] + [[j, (j + 1) % n, n + (j + 1) % n, n + j] for j in range(n)], SAILP); [k.box((0.24 + z * 0.09, 0.09, 0.05), (0, 0, z), paint=SAILT) for z in (0.95, 1.5)]; k.box((0.13, 0.085, 0.16), (0.05, 0, 1.2 + 0.1 * (i % 3)), paint=TENTCLOTH_D)
        k.group(b, rot=(0, 0, 16)); k.group(b, rot=(0, 36 * i + 9, 0))
    k.group(m, loc=(0, -1.55, hz)); return k

def varian():
    """King Varian Wrynn's statue at Valiance Keep: in his plate, a lion's head for his shoulder, a circlet, his great sword held low across him; an eight-sided plinth with its round boss and small plate."""
    import capital_stormwind as cs
    from capital_stormwind import carve
    cs.CARVED[:] = [P('#4e5650', '#626c64', 0.55, 0.2, var='#464e48'), P('#606a62', '#78847a', 0.55, 0.2, var='#565f58'), P('#727e74', '#8c988e', 0.55, 0.2, var='#667068')]; cs.GILT = cs.CARVED[2]; C = cs.CARVED
    k = cs.Cap('lm_pt_huvarian', 1209, cs.ST); st = cs.ST; k.cyl(1.32, 1.26, 0.34, (0, 0, 0), n=10, paint=KINGST.tones[0]); k.cyl(1.2, 1.14, 0.38, (0, 0, 0.33), n=10, paint=KINGST.tones[1]); k.cyl(1.22, 1.16, 0.1, (0, 0, 0.7), n=10, paint=KINGST.trim); [k.box((0.035, 1.05, 0.02), (cos(a) * 0.62, sin(a) * 0.62, 0.795), rot=(0, 0, math.degrees(a) - 90), paint=KINGST.joint) for a in (tau * i / 10 for i in range(10))]
    k.cyl(0.38, 0.38, 0.04, (0, -0.5, 0.79), n=16, paint=C[0]); k.cyl(0.3, 0.3, 0.05, (0, -0.5, 0.79), n=16, paint=P('#8a92a4', '#a4acbc', 0.8)); k.box((0.34, 0.05, 0.16), (0, -1.17, 0.38), paint=C[0]); Z = 0.8
    m = k.mark(); (l, r), h = carve(k, 'varian', 3.3, stretch=1.3)
    # (the lion on his right shoulder, its jaws open, its mane swept back over it)
    b = k.mark(); k.ball(0.34, (0, 0.02, 0), scale=(1, 1.1, 0.95), paint=C[1], sub=2); k.box((0.3, 0.42, 0.2), (0, -0.4, 0.0), rot=(-6, 0, 0), paint=C[1], bevel=0.06, taper=0.8); k.box((0.24, 0.32, 0.1), (0, -0.34, -0.2), rot=(16, 0, 0), paint=C[1], bevel=0.03); k.box((0.2, 0.3, 0.09), (0, -0.33, -0.1), paint=VOID); [k.cyl(0.03, 0.0, 0.13, (q * 0.1, -0.54, 0.0), rot=(180, 0, 0), n=5, paint=C[2]) for q in (-1, 1)]; [k.cyl(0.026, 0.0, 0.1, (q * 0.08, -0.45, -0.14), n=5, paint=C[2]) for q in (-1, 1)]; k.box((0.12, 0.07, 0.08), (0, -0.62, 0.08), paint=C[0]); [k.ball(0.045, (q * 0.12, -0.3, 0.18), paint=VOID, sub=1) for q in (-1, 1)]; [k.box((0.15, 0.09, 0.05), (q * 0.12, -0.3, 0.23), rot=(0, q * 18, 0), paint=C[2]) for q in (-1, 1)]; [k.cyl(0.09, 0.03, 0.15, (q * 0.2, 0.0, 0.26), n=6, paint=C[1]) for q in (-1, 1)]
    for i in range(13): a = pi * (i / 12) * 1.3 - 0.47; k.tube([(cos(a) * 0.28, 0.0, sin(a) * 0.28), (cos(a) * 0.42, 0.18, sin(a) * 0.42), (cos(a) * 0.4, 0.44, sin(a) * 0.38)], [0.09, 0.08, 0.015], C[i % 3], n=5)
    k.group(b, scale=1.35); k.group(b, rot=(0, 0, -16)); k.group(b, loc=(h.x - 0.74, h.y - 0.06, h.z - 0.16))
    [k.box((0.3 - i * 0.05, 0.5 - i * 0.06, 0.09), (h.x + 0.6 + i * 0.05, h.y + 0.02, h.z - 0.16 + i * 0.07), rot=(0, 24, 0), paint=C[2 - i % 2], bevel=0.02) for i in range(3)]
    # (Shalamayne: two curved blades from the one hilt, the long one down across him, the short one back over his arm)
    g = r + Vector((0.0, -0.12, -0.02)); d = Vector((1, -0.22, -0.3)).normalized(); up = Vector((0, 0, 1))
    def blade(way, L, w, bend): p = [g + way * (L * q) + up * (bend * q * q) for q in (0.14, 0.4, 0.65, 0.85, 1.0)]; ws = [w * 0.8, w, w * 1.1, w * 0.75, 0.01]; [k.mesh([tuple(c + up * e * v + Vector((0, t, 0))) for t in (-0.035, 0.035) for c, v, e in ((p[i], ws[i], 0.5), (p[i + 1], ws[i + 1], 0.5), (p[i + 1], ws[i + 1], -0.5), (p[i], ws[i], -0.5))], [[0, 1, 2, 3], [7, 6, 5, 4], [0, 1, 5, 4], [1, 2, 6, 5], [2, 3, 7, 6], [3, 0, 4, 7]], C[2]) for i in range(4)]
    blade(d, 2.1, 0.23, 0.22); blade(-d + up * 0.2, 0.95, 0.2, 0.22); k.tube([tuple(g - d * 0.3), tuple(g + d * 0.3)], 0.06, C[0], n=7); [k.tube([tuple(g + d * 0.3 + up * 0.26 * q), tuple(g + d * 0.22)], [0.03, 0.055], C[2], n=5) for q in (-1, 1)]; k.ball(0.09, tuple(g + d * 0.24), paint=C[1], sub=1)
    # (the pointed collar and belt plate, his long coat's skirts behind, thigh plates, round knees and heavy toes)
    dia = lambda x, y, z, w, t, p: k.prism([(x - w, z), (x, z - w * 1.05), (x + w, z), (x, z + w * 0.8)], y - t, y, p); dia(0, -0.4, 1.5, 0.3, 0.09, C[0]); dia(0, -0.46, 1.5, 0.2, 0.06, C[2]); [k.box((0.34, 0.1, 0.2), (q * 0.36, -0.33, 1.42), rot=(0, 0, q * 24), paint=C[1], bevel=0.03) for q in (-1, 1)]; k.prism([(-0.17, 1.4), (0.17, 1.4), (0.14, 0.55), (0, 0.45), (-0.14, 0.55)], -0.34, -0.28, C[1]); [k.box((0.24, 0.12, 0.1), (q * 0.17, -0.36, 2.52), rot=(0, q * 32, 0), paint=C[2], bevel=0.02) for q in (-1, 1)]; dia(0, -0.4, 2.42, 0.12, 0.06, C[2])
    [k.box((0.34, 0.07, 1.25), ((i - 1.5) * 0.36, 0.42, 0.3), rot=(-8, (i - 1.5) * -5, 0), paint=C[i % 2]) for i in range(4)]; [(k.cyl(0.17, 0.12, 0.09, (x, -0.26, 0.86), rot=(90, 0, 0), n=10, paint=C[2]), k.ball(0.06, (x, -0.36, 0.86), paint=C[0], sub=1), k.ball(0.27, (x, -0.24, 0.12), scale=(0.95, 1.25, 0.62), paint=C[1], sub=2), k.box((0.36, 0.06, 0.08), (x, -0.28, 0.5), paint=C[2])) for x in (-0.5, 0.56)]
    e = h.z + 0.44; k.cyl(0.335, 0.335, 0.07, (h.x, h.y + 0.02, e), n=16, paint=C[2]); [k.cyl(0.06, 0.0, 0.2, (h.x + cos(a) * 0.32, h.y + 0.02 + sin(a) * 0.32, e + 0.04), n=4, paint=C[2]) for a in (-pi / 2, -pi / 2 - 0.55, -pi / 2 + 0.55)]
    k.group(m, loc=(0, 0, Z)); return k

MORE = {'huouthouse': outhouse, 'huhearse': hearse, 'huwindmill': windmill, 'husteamtank': steamtank, 'hurefugecave': refuge, 'tmillsmall': tmillsmall, 'tmilltall': tmilltall, 'belltentm': belltentm, 'tirismill': tirismill, 'huvarian': varian, 'huwaggone': lambda: waggon('huwaggone', 1210, WEST, '')}
if __name__ == '__main__':
    for n, f in MORE.items():
        if not WANT or n in WANT: f().export(OUT)
