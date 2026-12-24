# The two beasts of Serpentshrine and the Eye, on rigs of their own (outfliers.py's and outdens.py's kit):
#
#   lurker  the Lurker Below: a sea serpent reared out of the water on a ridged pale belly, long arms, a toad's flat head shut over a fence
#           of slab teeth, a crest of great blue fins behind it and barbs out to each side.
#   alar    a phoenix: gold at the breast, crowned with flame, wings and tail running out through orange into long ribbons of rose.
#
#   python scripts/blender/tempestbeasts.py <anything> <out dir> <form>
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from naxxbeasts import Own, curve, crawler, S, TAU, SIDES, X_, Y_, Z_, rad, rot, one, ss, K, N, V, rgb, MOUTH, EYE, CLAW, HIDE2, GEM, BONE, FLESH, gauss, OUT
from outdens import flyer
import naxxbeasts as NB, outkit as O
mix = NB.mix; FINS, WEB2, RIB = 28, 29, 30


def lurker():
    T = [(0, 0.3, 0.42), (0.15, 1.1, 0.3), (0.1, 1.9, 0.24), (-0.25, 2.6, 0.17), (-0.6, 3.2, 0.1)]
    B = [('hips', (0, 0.3, 0.42), (0, 0.15, 1.5), 'root'), ('chest', (0, 0.15, 1.5), (0, -0.1, 2.75), 'hips'), ('head', (0, -0.25, 2.95), (0, -1.05, 3.15), 'chest'), ('jaw', (0, -0.45, 2.85), (0, -1.0, 2.75), 'head')] + [(f'tail_{i}', T[i], T[i + 1], f'tail_{i - 1}' if i else 'hips') for i in range(4)] + [('arm.*', (0.72, -0.05, 2.62), (1.35, -0.1, 1.95), 'chest'), ('fore.*', (1.35, -0.1, 1.95), (1.42, -0.75, 1.15), 'arm.*')]
    def flesh(bl, tb):
        P = curve([(0, 0.95, 0.32), (0, 0.4, 0.4), (0, 0.12, 0.95), (0, 0.12, 1.6), (0, 0.0, 2.3), (0, -0.1, 2.75)], 22); [bl(p, float(np.interp(i / 21, [0, 0.25, 0.5, 0.8, 1], [0.33, 0.42, 0.43, 0.52, 0.56])), 1.05, 0.92, 1.0) for i, p in enumerate(P)]
        Q = curve(T, 24); [bl(p, 0.36 * (1 - i / 23) ** 0.85 + 0.03, 1.1, 1, 0.85) for i, p in enumerate(Q)]; bl((0, 0.15, 2.85), 0.6, 1.15, 1.0, 0.95); bl((0, -0.32, 3.02), 0.46, 1.15, 1.1, 0.8); bl((0, -0.68, 3.12), 0.36, 1.35, 1.1, 0.62); bl((0, -0.98, 3.1), 0.2, 1.8, 0.8, 0.6); bl((0, -0.6, 2.72), 0.34, 1.25, 1.05, 0.55)
        for s in (1, -1): bl((0.2 * s, -0.86, 3.27), 0.12, 1.1, 1.1, 0.8); bl((0.7 * s, 0.0, 2.62), 0.36, 1.05, 1, 1.05); tb((0.72 * s, -0.05, 2.62), (1.35 * s, -0.1, 1.95), 0.27, 0.19, 9); tb((1.35 * s, -0.1, 1.95), (1.42 * s, -0.7, 1.22), 0.2, 0.14, 9); bl((1.42 * s, -0.8, 1.1), 0.18, 1.0, 1.1, 0.9)
    o = Own('lurker', B, flesh, soft=['hips', 'chest', 'head', 'jaw'] + [f'tail_{i}' for i in range(4)] + [f'{a}.{x}' for a in ('arm', 'fore') for x in 'LR'], voxel=0.03, ratio=0.1, ao=0.35); tg = o.tg
    # the fence of teeth: broad slabs standing from the lower jaw up over the lip
    o.ball((0, -0.86, 2.9), (0.36, 0.2, 0.1), MOUTH, 'head', g=0)
    for k in range(7): u = (k - 3) / 3; tg((0.36 * u, -0.98 + 0.26 * u * u, 2.58 + 0.02 * abs(u)), (0.08 * u, -0.08, 1), 0.52 - 0.06 * (k % 2), 0.115, BONE, 'jaw', flat=0.45, sides=5, rings=5, profile=lambda t: 1 - 0.25 * t if t < 0.75 else 3.25 * (1 - t))
    # the crest: tall fins in a fan off the back of the skull and down the spine, a rib in each; long barbs either side
    for a, y, z, L, w in ((-0.95, 0.0, 3.25, 0.95, 0.2), (-0.55, 0.05, 3.35, 1.3, 0.24), (-0.18, 0.1, 3.4, 1.65, 0.27), (0.18, 0.1, 3.4, 1.6, 0.27), (0.55, 0.05, 3.35, 1.25, 0.24), (0.95, 0.0, 3.25, 0.95, 0.2), (-0.35, 0.4, 3.2, 1.15, 0.24), (0.35, 0.4, 3.2, 1.15, 0.24), (0, 0.55, 3.0, 1.2, 0.26), (0, 0.6, 2.5, 0.85, 0.24), (0, 0.6, 2.0, 0.7, 0.2), (0, 0.55, 1.5, 0.55, 0.17)):
        d = (math.sin(a), 0.3 + 0.9 * max(0, y - 0.1), math.cos(a) if z > 2.8 else 0.55); p = (0.32 * math.sin(a), y, z - 0.1); bn = 'head' if y < 0.2 else 'chest' if z > 1.7 else 'hips'; tg(p, d, L, w, FINS, bn, flat=0.3, sides=6, rings=7, profile=lambda t: 0.75 + 0.75 * t - 1.5 * t ** 2.6 if t < 0.98 else 0.02)
    for s, x in SIDES:
        for y, z, dz, L in ((-0.35, 3.1, 0.25, 0.9), (-0.25, 2.92, 0.0, 1.05), (-0.15, 2.76, -0.2, 0.8)): tg((0.42 * s, y, z), (1 * s, 0.25, dz), L, 0.1, FINS, 'head', flat=0.6, rings=7, bend=V((0, 0, 1)), bendk=0.25)
        tg((0.4 * s, -0.95, 3.18), (1 * s, -0.25, 0.7), 0.4, 0.08, FINS, 'head'); o.ball((0.22 * s, -0.97, 3.27), (0.07, 0.05, 0.04), EYE, 'head', g=1); tg((1.35 * s, 0.05, 1.98), (0.4 * s, 1, 0.5), 0.55, 0.17, FINS, f'fore.{x}', flat=0.25); tg((0.95 * s, 0.12, 2.45), (0.6 * s, 0.8, 0.7), 0.45, 0.15, FINS, f'arm.{x}', flat=0.25)
        for q in (-1.5, -0.5, 0.5, 1.5): tg((1.42 * s + 0.07 * q, -0.9, 1.05), (0.2 * q, -0.8, -0.75), 0.36, 0.062, HIDE2, f'fore.{x}', rings=5); tg((1.42 * s + 0.11 * q, -1.1, 0.84), (0.1 * q, -0.5, -1), 0.26, 0.055, CLAW, f'fore.{x}', rings=5)
        tg((-0.6 + 0.02 * s, 3.1, 0.12), (0.7 * s - 0.4, 1, 0.12), 0.75, 0.26, FINS, 'tail_3', flat=0.2, profile=lambda t: 0.6 + 0.9 * t - 1.5 * t ** 3)
    for i in range(6): t = i / 5; p = curve(T, 12)[1 + int(9 * t)]; tg((p[0], p[1], p[2] + 0.3 * (1 - t)), (0, 0.6, 1), 0.5 * (1 - 0.6 * t), 0.17 * (1 - 0.5 * t), FINS, f'tail_{min(3, int(4 * t))}', flat=0.25)
    def paint(p):
        te = p.hide(rgb(4, 34, 66), rgb(16, 104, 156), rgb(84, 196, 232), 2.6) * p.occ; sp = ss(0.66, 0.76, p.noise(7.0, 2, 4)) * ss(0.1, -0.1, p.front - 0.35); te = mix(te, rgb(226, 178, 70) * p.occ, sp * ss(0.35, 0.7, p.ax + 0.25 * (p.z > 2.4)) * 0.85); bel = p.hide(rgb(96, 100, 116), rgb(190, 194, 206), rgb(250, 252, 255), 3.0) * p.occ; arc = np.mod(p.z * 3.6 + 0.5 * p.ax ** 2 * 3, 1); bel = mix(bel, rgb(88, 74, 84) * p.occ, ss(0.86, 0.98, arc) * 0.85); bel = bel * (0.9 + 0.12 * np.sin(p.x * 60))
        w = ss(0.37, 0.3, p.ax) * ss(0.0, 0.4, p.front) * ss(2.75, 2.6, p.z) * ss(0.25, 0.4, p.z); w = np.maximum(w, ss(0.95, 1.1, p.ax) * ss(0.1, 0.6, -p.up) * ss(1.5, 1.8, p.z) * 0.8); body = mix(te, bel, w); body = mix(body, rgb(220, 180, 40) * one(p), gauss(p.z - 3.02, 0.05) * ss(-0.75, -0.95, p.y) * 0.8)
        fin = mix(mix(rgb(6, 50, 104), rgb(20, 130, 206), ss(0, 0.6, p.g)), rgb(120, 220, 255), ss(0.7, 1, p.g) * 0.7) * (0.7 + 0.3 * p.occ) * (0.88 + 0.14 * np.sin(p.x * 34 + p.y * 20)); return p.layer(body, ((FINS, fin), (HIDE2, te), (BONE, p.horn(rgb(112, 112, 126), rgb(196, 200, 210), rgb(252, 252, 255))), (CLAW, p.horn(rgb(20, 40, 48), rgb(90, 120, 124), rgb(210, 226, 224))), (MOUTH, rgb(170, 130, 16) * one(p)), (EYE, rgb(190, 255, 80) * one(p))))
    o.paint(paint, glow=(EYE,), strength=0.6); crawler(o, [('arm', 0.6, 0), ('fore', -0.5, 0.12)], [f'tail_{i}' for i in range(4)], jaw=None, idle=8, swing=22, bob=0.06, fall=0.3, lie=42, roll=30, rear=18, lunge=0.6, sway=3, tamp=9, spread=30)


def alar():
    B = [('hips', (0, 0.25, 1.75), (0, -0.4, 1.9), 'root'), ('head', (0, -0.55, 2.05), (0, -1.0, 2.2), 'hips'), ('jaw', (0, -0.95, 2.18), (0, -1.15, 2.1), 'head')] + [(f'tail_{i}', (0, 0.55 + 0.55 * i, 1.7 - 0.12 * i), (0, 1.1 + 0.55 * i, 1.58 - 0.12 * i), f'tail_{i - 1}' if i else 'hips') for i in range(3)] + [('wing.*', (0.22, -0.2, 2.0), (1.05, -0.2, 2.35), 'hips'), ('tip.*', (1.05, -0.2, 2.35), (2.2, 0.1, 2.2), 'wing.*'), ('leg.*', (0.15, 0.25, 1.55), (0.2, 0.45, 1.15), 'hips')]
    def flesh(bl, tb):
        bl((0, -0.15, 1.85), 0.33, 1.0, 1.25, 1.0); bl((0, 0.3, 1.75), 0.24, 1, 1.5, 0.9); tb((0, -0.35, 1.95), (0, -0.7, 2.2), 0.24, 0.16, 6); bl((0, -0.8, 2.27), 0.18, 1, 1.15, 0.95)
        for s, _ in SIDES: tb((0.14 * s, 0.25, 1.6), (0.2 * s, 0.4, 1.25), 0.1, 0.045); tb((0.2 * s, -0.2, 2.0), (1.05 * s, -0.2, 2.35), 0.13, 0.075, 9); tb((1.05 * s, -0.2, 2.35), (1.8 * s, -0.05, 2.32), 0.07, 0.03, 7)
    o = Own('alar', B, flesh, ratio=0.12); tg = o.tg; fe = lambda t: 0.7 + 0.6 * t - 1.25 * t ** 3.4
    o.path(curve([(0, -0.93, 2.3), (0, -1.1, 2.3), (0, -1.22, 2.2), (0, -1.21, 2.08)], 7), [0.09, 0.09, 0.08, 0.065, 0.045, 0.025, 0.005], CLAW, 'head'); tg((0, -0.92, 2.17), (0, -1, -0.15), 0.22, 0.055, CLAW, 'jaw', flat=0.7)
    for k in range(9): u = (k - 4) / 4; tg((0.1 * u, -0.72 + 0.08 * abs(u), 2.4 - 0.05 * u * u), (0.55 * u, 0.75, 1.0 - 0.3 * abs(u)), 0.55 - 0.12 * abs(u), 0.06, GEM, 'head', flat=0.4, rings=7, bend=V((0, 0.5, 0.6)), bendk=0.5)
    for s, x in SIDES:
        for i in range(8): t = i / 7; b = V((1.05 * s, -0.2, 2.33)).lerp(V((1.85 * s, -0.04, 2.3)), t); d = V((math.sin(0.25 + 1.15 * t) * s, math.cos(0.25 + 1.15 * t), -0.05)); tg(b, d, 0.95 + 0.85 * t ** 1.5, 0.12, RIB, f'tip.{x}', flat=0.16, rings=8, sides=6, profile=fe, bend=V((0.15 * s, 0.3, -0.7)), bendk=0.35)
        for i in range(8): t = i / 7; b = V((0.22 * s, -0.12, 1.98)).lerp(V((1.05 * s, -0.17, 2.32)), t); tg(b, (0.1 * s + 0.2 * t * s, 1, -0.1), 0.8 + 0.18 * t, 0.13, RIB, f'wing.{x}', flat=0.16, rings=6, profile=fe)
        for i in range(13): t = i / 12; b = V((0.2 * s, -0.24, 2.04)).lerp(V((1.75 * s, -0.08, 2.36)), t); b.z += 0.12 * math.sin(math.pi * min(1, t * 1.2)); tg(b, (0.25 * s, 1, 0.02), 0.44, 0.1, GEM, f'wing.{x}' if t < 0.55 else f'tip.{x}', flat=0.25, rings=5, profile=fe)
        for k in range(3): tg((0.2 * s, 0.42, 1.22), (0.25 * (k - 1), -0.7, -0.8), 0.2, 0.04, CLAW, f'leg.{x}', bend=V((0, 0.4, -1)), bendk=1.0, rings=5)
        # the ribbons of the tail, each a long curl of rose
        for k, (dx, L, z) in enumerate(((0.07, 1.0, 0.0), (0.22, 0.9, 0.05), (0.42, 0.75, 0.08))):
            P = curve([(0.05 * s + 0.03 * k * s, 0.55, 1.7), ((0.05 + dx * 0.6) * s, 1.2, 1.55 + z), ((0.05 + dx * 1.3) * s, 1.2 + 0.65 * L, 1.25 + 0.1 * k), ((0.05 + dx * 1.1) * s, 1.2 + 1.35 * L, 1.35 + 0.18 * k), ((0.05 + dx * 1.7) * s, 1.2 + 1.75 * L, 1.15 + 0.1 * k)], 16)
            for a, b_, bn in ((0, 6, 'tail_0'), (5, 11, 'tail_1'), (10, 16, 'tail_2')): o.path(P[a:b_], [0.1 * float(np.interp((a + i) / 15, [0, 0.3, 0.8, 1], [0.7, 1, 0.8, 0.03])) for i in range(b_ - a)], WEB2, bn, sides=6, flat=0.35, g0=a / 15, g1=(b_ - 1) / 15)
    for r_, (y, z, rr, L) in enumerate(((-0.72, 2.22, 0.14, 0.26), (-0.52, 2.08, 0.19, 0.3), (-0.3, 1.94, 0.27, 0.32), (0.0, 1.83, 0.29, 0.34), (0.3, 1.76, 0.22, 0.36))):
        for k in range(12): a = TAU * k / 12 + 0.26 * r_; d = V((math.sin(a), 0, math.cos(a))); tg(V((0, y, z)) + d * rr, d * 0.35 + V((0, 1, -0.15)), L, 0.09, GEM, 'head' if r_ < 1 else 'hips', flat=0.35, rings=4, sides=5, profile=lambda t: 1 - t ** 2.2)
    o.eyes(0.135, -0.9, 2.3, (0.024, 0.036, 0.026))
    def paint(p):
        f = p.noise(5.0, 3, 4); body = mix(rgb(206, 78, 4), rgb(250, 172, 26), np.clip(f * 0.8 + 0.3 * p.up, 0, 1)) * (0.75 + 0.25 * p.occ); q = np.clip(p.ax / 2.6, 0, 1); wing = mix(mix(rgb(250, 164, 14), rgb(236, 62, 4), ss(0.05, 0.45, 0.55 * q + 0.45 * p.g)), rgb(238, 40, 130), ss(0.45, 0.95, 0.55 * q + 0.5 * p.g)); wing = wing * (0.86 + 0.16 * np.sin(p.g * 22))
        rib = mix(mix(rgb(240, 96, 10), rgb(224, 24, 84), ss(0.0, 0.4, p.g)), rgb(190, 30, 200), ss(0.4, 1.0, p.g)); return p.layer(body, ((RIB, wing), (WEB2, rib), (GEM, mix(rgb(226, 74, 4), rgb(255, 184, 36), p.g)), (CLAW, p.horn(rgb(170, 60, 10), rgb(240, 130, 30), rgb(255, 220, 120))), (EYE, rgb(255, 255, 230) * one(p))))
    o.paint(paint, glow=(EYE, RIB, WEB2, GEM), strength=0.18); flyer(o, [('wing', 1, 0), ('tip', 0.8, 0.13)], ['tail_0', 'tail_1', 'tail_2'], tamp=9, idle_flap=26, run_flap=36, fall=1.4, jaw='jaw', idle_beats=2, bob=0.12, tail_ax=X_, wing_fall=14)


FORMS = {'lurker': lurker, 'alar': alar}
if __name__ == '__main__': done = []; fin = N.finish; N.finish = lambda *a, **k: done.append((a, k)); FORMS[sys.argv[-1]](); N.finish = fin; [fin(*a, **k) for a, k in done]      # (the clips are keyed before the export)
