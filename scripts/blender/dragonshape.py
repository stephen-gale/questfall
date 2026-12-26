# WoW's two dragon bodies, as joints (P), features (F) and clip settings (A) for scripts/blender/dragonkit.py, held against large
# pictures of the drakes and the great dragons of every flight (Steve 2026-12-24: ours "look like fairytale dragons not wow dragons").
#
#   drake()   never stands: it hangs hunched in the air, humped at the shoulders, the haunches and great paws dangling under it, a neck
#             as deep as its chest running straight on into a long heavy head held low, a thin tail curling up to a pine cone of a club
#   whelp()   hangs upright in the air like a bat, belly to you: a blunt heavy head as wide as the chest, little arms held to the breast,
#             big clawed feet dangling, a thin tail hanging down, wings out from the shoulders twice as wide as it is tall
#   great()   (from the front: a small broad head high over a pale chest as wide as it, between forelegs like pillars set wide)
#             a bull of a dragon reared up in front: a deep chest high between long pillars of forelegs, the back sloping down to
#             the haunches, the neck as thick as the body rising to a huge head held level, a pleated fan of skin from jaw to
#             breast, wing arms like tree trunks ringed in folds of skin, and wings arching down like an umbrella's ribs
#
# What makes a fairytale's: a swan's neck, a small head, big round eyes, slim legs, wings held out flat. None of those here.
import math
from dragonkit import Part, loft, cone, V, R_CLOTH, R_GOLD, R_HORN, R_CLUB, R_SPIKE, resample


def drake():
    P = dict(
        hips=(0, 0.42, 1.3), mid=(0, 0.16, 1.82), chest=(0, -0.24, 2.28),
        neck=[(0, -0.24, 2.28), (0, -0.58, 2.6), (0, -0.96, 2.78), (0, -1.32, 2.78), (0, -1.6, 2.66)],
        head_dir=(0, -1, -0.32), head_len=0.88,
        jaw=[(0, -1.62, 2.53), (0, -2.38, 2.32)],
        tail=[(0, 0.42, 1.3), (0, 0.68, 0.9), (0, 0.98, 0.56), (0, 1.4, 0.3), (0, 1.9, 0.2), (0, 2.45, 0.3), (0, 2.95, 0.54)],
        back_leg=[(0.32, 0.4, 1.3), (0.44, -0.06, 0.98), (0.42, 0.24, 0.5), (0.42, 0.14, 0.32), (0.43, -0.14, 0.16)],
        front_leg=[(0.42, -0.3, 2.2), (0.58, -0.22, 1.66), (0.44, -0.66, 1.42), (0.4, -0.8, 1.3), (0.38, -1.04, 1.1)],
        wing=[(0.32, 0.0, 2.5), (0.72, 0.18, 3.2), (1.22, -0.16, 3.85)],
        fingers=[(4.25, 0.2, 3.3), (3.75, 1.0, 2.35), (2.7, 1.45, 1.95), (1.45, 1.35, 1.95)],
        wing_attach=(0.28, 0.45, 1.7), finger_bow=0.42,
        eye=((0.2, -2.1, 2.0), (0.05, 0.08, 0.04), 0.45))
    F = dict(
        trunk_r=[(0, (0.03, 0.03)), (0.04, (0.13, 0.13)), (0.09, (0.18, 0.18)), (0.15, (0.12, 0.12)), (0.19, (0.08, 0.08)), (0.32, (0.13, 0.14)), (0.42, (0.24, 0.26)),
                 (0.5, (0.4, 0.4)), (0.58, (0.46, 0.46)), (0.66, (0.56, 0.56)), (0.73, (0.54, 0.58)), (0.81, (0.42, 0.48)), (0.9, (0.33, 0.38)), (1, (0.27, 0.31))],
        head_r=[(-0.2, (0.29, 0.31)), (0.05, (0.31, 0.31)), (0.26, (0.32, 0.28)), (0.42, (0.24, 0.2)), (0.68, (0.205, 0.15)), (0.9, (0.235, 0.17)), (1.0, (0.16, 0.12)), (1.04, (0.08, 0.06))],
        head_lift=[(-0.2, 0.05), (0.3, 0.08), (1.1, 0.0)],
        jaw_r=[(0, (0.2, 0.13)), (0.3, (0.19, 0.12)), (0.7, (0.15, 0.09)), (0.95, (0.11, 0.07)), (1.0, (0.06, 0.04))],
        jaw_scale=(1.2, 1.35), jaw_drop=0.03, eye_at=(0.34, 0.29), eye_front=0.9, eye_in=0.86, eye_out=0.03, eye_r=(0.017, 0.072, 0.019), eye_tilt=32, brow=2.5,
        teeth=[(0.45, 0.05), (0.56, 0.05), (0.66, 0.06), (0.76, 0.06), (0.86, 0.07), (0.95, 0.11)],
        horns=[((0.02, 0.16, 0.2), (-0.36, 0.3, 0.44), 0.075, (0, 0, 0.06)), ((0.1, 0.09, 0.24), (-0.1, 0.13, 0.42), 0.045, None), ((0.0, 0.26, 0.02), (-0.3, 0.44, 0.04), 0.06, None), ((0.02, 0.26, -0.12), (-0.18, 0.42, -0.2), 0.045, None),
               ((0.95, 0.0, 0.1), (1.06, 0.0, 0.34), 0.06, None)],
        spikes=[(0.46 + 0.034 * i, 0.1 + 0.05 * math.sin(math.pi * i / 14), 0.075) for i in range(15)], club=[],
        back_r=[(0.36, 0.42), (0.26, 0.29), (0.17, 0.17), (0.2, 0.14), (0.17, 0.1)], front_r=[(0.34, 0.38), (0.25, 0.26), (0.15, 0.15), (0.18, 0.13), (0.16, 0.1)],
        claw=0.25, spar_r=(0.17, 0.045), arm_r=(0.25, 0.2, 0.2, 0.13, 0.12), membrane_th=0.03, sag=0.2, trunk_n=38, trunk_sides=14, wing_grid=(8, 4))
    A = dict(size=1.0, wing_spread=0, wing_fold=0.0, wing_sweep=0, run_flap=30, hover=1.0, jaw_open=35, bite_flare=15, death_drop=1.0)
    return P, F, A


def whelp():
    P = dict(
        hips=(0, 0.24, 0.72), mid=(0, 0.17, 0.92), chest=(0, 0.02, 1.14),
        neck=[(0, 0.02, 1.14), (0, -0.05, 1.33), (0, -0.14, 1.47)],
        head_dir=(0, -1, -0.24), head_len=0.47,
        jaw=[(0, -0.14, 1.41), (0, -0.55, 1.325)],
        tail=[(0, 0.24, 0.72), (0, 0.38, 0.55), (0, 0.45, 0.4), (0, 0.5, 0.26), (0, 0.58, 0.13), (0, 0.72, 0.05)],
        back_leg=[(0.15, 0.2, 0.7), (0.24, 0.0, 0.5), (0.23, 0.14, 0.3), (0.23, 0.08, 0.2), (0.24, -0.1, 0.12)],
        front_leg=[(0.17, -0.05, 1.06), (0.25, -0.02, 0.88), (0.21, -0.2, 0.82), (0.2, -0.25, 0.78), (0.19, -0.33, 0.73)],
        wing=[(0.13, 0.12, 1.24), (0.45, 0.25, 1.4), (0.84, 0.16, 1.5)],
        fingers=[(1.6, 0.3, 1.86), (1.5, 0.52, 1.28), (1.12, 0.6, 1.06), (0.64, 0.54, 0.98)],
        wing_attach=(0.13, 0.3, 0.94), finger_bow=0.08,
        eye=((0.2, -0.42, 1.4), (0.05, 0.05, 0.03), 0.5), pupil=False)
    F = dict(
        trunk_r=[(0, (0.012, 0.012)), (0.1, (0.03, 0.03)), (0.25, (0.05, 0.05)), (0.38, (0.09, 0.09)), (0.48, (0.18, 0.17)), (0.58, (0.22, 0.2)),
                 (0.7, (0.24, 0.22)), (0.8, (0.23, 0.22)), (0.9, (0.19, 0.2)), (1, (0.18, 0.19))],
        head_r=[(-0.2, (0.18, 0.19)), (0.05, (0.19, 0.19)), (0.28, (0.195, 0.17)), (0.45, (0.15, 0.13)), (0.68, (0.12, 0.09)), (0.9, (0.145, 0.105)), (1.0, (0.12, 0.09)), (1.04, (0.06, 0.05))],
        head_lift=[(-0.2, 0.03), (0.3, 0.05), (1.1, 0.0)],
        jaw_r=[(0, (0.12, 0.07)), (0.3, (0.115, 0.065)), (0.7, (0.095, 0.055)), (0.95, (0.08, 0.045)), (1.0, (0.04, 0.03))],
        jaw_scale=(1.25, 1.4), jaw_drop=0.03, eye_at=(0.34, 0.31), eye_front=0.9, eye_in=0.86, eye_out=0.03, eye_r=(0.02, 0.046, 0.034), eye_tilt=30, brow=1.35,
        teeth=[(0.4 + 0.075 * i, 0.034 + 0.012 * (i == 7)) for i in range(8)],
        horns=[((0.04, 0.11, 0.13), (-0.28, 0.26, 0.4), 0.052, (0, 0, -0.04)), ((0.0, 0.18, 0.0), (-0.14, 0.27, 0.02), 0.03, None)],
        spikes=[(0.4 + 0.045 * i, 0.05 + 0.03 * (1 - abs(i - 6) / 6), 0.035) for i in range(12)], club=[],
        back_r=[(0.15, 0.17), (0.115, 0.13), (0.08, 0.08), (0.095, 0.07), (0.085, 0.05)], front_r=[(0.08, 0.09), (0.06, 0.06), (0.05, 0.05), (0.055, 0.045), (0.05, 0.03)],
        claw=0.1, spar_r=(0.06, 0.02), arm_r=(0.075, 0.06, 0.06, 0.045, 0.04), membrane_th=0.018, sag=0.24, trunk_n=26, wing_grid=(6, 3))
    A = dict(size=0.45, wing_spread=0, wing_fold=0.0, wing_sweep=0, run_flap=34, hover=0.35, jaw_open=38, bite_flare=18, death_drop=0.55)
    return P, F, A


def great():
    P = dict(
        hips=(0, 1.05, 1.62), mid=(0, 0.3, 2.02), chest=(0, -0.5, 2.42),
        neck=[(0, -0.5, 2.42), (0, -0.95, 2.95), (0, -1.33, 3.42), (0, -1.68, 3.78), (0, -2.02, 3.92)],
        head_dir=(0, -1, -0.24), head_len=1.4,
        jaw=[(0, -2.08, 3.7), (0, -3.26, 3.5)],
        tail=[(0, 1.05, 1.62), (0, 1.6, 1.36), (0, 2.1, 1.02), (0, 2.6, 0.74), (0, 3.1, 0.55), (0, 3.6, 0.48), (0, 4.05, 0.52)],
        back_leg=[(0.52, 1.0, 1.42), (0.76, 0.56, 0.92), (0.78, 1.0, 0.44), (0.78, 0.86, 0.28), (0.8, 0.48, 0.18)],
        front_leg=[(0.52, -0.6, 2.8), (0.92, -0.42, 1.4), (0.92, -0.68, 0.62), (0.92, -0.8, 0.3), (0.96, -1.2, 0.2)],
        wing=[(0.46, -0.1, 3.0), (1.05, 0.5, 4.1), (1.65, -0.25, 5.25)],
        fingers=[(5.5, 0.45, 3.2), (4.7, 1.75, 2.1), (3.35, 2.45, 1.75), (1.9, 2.4, 1.85)],
        wing_attach=(0.46, 1.0, 2.05), finger_bow=0.75,
        eye=((0.3, -2.7, 3.28), (0.05, 0.08, 0.04), 0.45))
    F = dict(
        trunk_r=[(0, (0.04, 0.04)), (0.06, (0.12, 0.12)), (0.18, (0.17, 0.18)), (0.3, (0.32, 0.34)), (0.4, (0.54, 0.55)), (0.47, (0.66, 0.66)), (0.56, (0.7, 0.74)), (0.66, (0.8, 0.94)),
                 (0.73, (0.86, 0.96)), (0.8, (0.76, 0.82)), (0.87, (0.62, 0.66)), (0.94, (0.5, 0.54)), (1, (0.42, 0.46))],
        head_r=[(-0.16, (0.4, 0.42)), (0.05, (0.52, 0.48)), (0.24, (0.54, 0.45)), (0.4, (0.4, 0.33)), (0.7, (0.37, 0.27)), (0.9, (0.4, 0.29)), (1.0, (0.33, 0.23)), (1.04, (0.18, 0.13))],
        head_lift=[(-0.2, 0.06), (0.3, 0.1), (1.1, 0.0)],
        jaw_r=[(0, (0.38, 0.2)), (0.3, (0.36, 0.19)), (0.7, (0.29, 0.15)), (0.95, (0.25, 0.12)), (1.0, (0.14, 0.07))],
        jaw_scale=(1.2, 1.35), jaw_drop=0.03, eye_at=(0.33, 0.29), eye_front=0.9, eye_in=0.86, eye_out=0.03, eye_r=(0.026, 0.115, 0.03), eye_tilt=32, brow=2.5,
        teeth=[(0.42, 0.08), (0.52, 0.07), (0.61, 0.09), (0.7, 0.08), (0.79, 0.1), (0.87, 0.09), (0.95, 0.17)],
        horns=[], spikes=[(0.3 + 0.03 * i, 0.16 + 0.12 * math.sin(math.pi * i / 19), 0.1) for i in range(20)], club=[],
        back_r=[(0.56, 0.64), (0.46, 0.5), (0.36, 0.38), (0.4, 0.28), (0.36, 0.19)], front_r=[(0.62, 0.72), (0.58, 0.58), (0.4, 0.42), (0.44, 0.32), (0.4, 0.2)],
        claw=0.46, spar_r=(0.24, 0.075), arm_r=(0.34, 0.27, 0.27, 0.19, 0.18), membrane_th=0.035, sag=0.2, trunk_n=40, trunk_sides=16, wing_grid=(8, 4))
    A = dict(size=1.25, wing_spread=0, wing_fold=0.0, wing_sweep=0, run_flap=16, jaw_open=38, bite_flare=12, death_drop=0.5)
    return P, F, A


def cone_club(P, F, at=(0.0, 0.15), rows=5, k=1.0):
    """The tail's end as WoW's drakes and red dragons have it: a pine cone, blunt scales lapping round it row on row."""
    out = Part('Club'); n = 60; path, fr = resample(list(reversed(P['tail'])) + [P['mid'], P['chest']] + P['neck'][1:], n)
    for j in range(rows):
        f = at[0] + (at[1] - at[0]) * (j + 0.5) / rows; i = min(range(n), key=lambda q: abs(fr[q] - f)); c = path[i]; d = (path[min(i + 1, n - 1)] - path[max(i - 1, 0)]).normalized()
        a = d.cross(V(0, 0, 1)).normalized(); b = a.cross(d).normalized(); r = (0.1, 0.16, 0.19, 0.17, 0.13)[min(j, 4)] * k
        for q in range(6):
            th = math.tau * (q + 0.5 * (j % 2)) / 6; m = b * math.cos(th) + a * math.sin(th); cone(out, c + m * r * 0.55 + d * 0.06 * k, c + m * r * 1.75 - d * 0.17 * k, 0.115 * k, ['tail_5', 'tail_4'], region=R_SPIKE, sides=5, n=3, flat=0.7, up=tuple(m))
    return out


def folds(P, n=6, r=(0.33, 0.24), region=R_CLOTH):
    """Rings of loose skin round the root of each wing."""
    out = Part('Folds', smooth=True); W = [V(q) for q in P['wing']]; d = (W[1] - W[0]).normalized()
    for i in range(n):
        t = 0.05 + i * 0.95 / n; c = W[0].lerp(W[1], t); q = r[0] + (r[1] - r[0]) * t; h = (W[1] - W[0]).length * 0.5 / n
        loft(out, [c - d * h, c, c + d * h], [q * 0.9, q, q * 0.9], region, ['wing1.L'], sides=9)
    out.fixed = [{'wing1.L': 1.0} for _ in out.cand]
    return out


def throat(P, n=29, deep=1.12, wide=0.74, region=R_GOLD):
    """The pleated fan of pale skin, hanging from the jaw's hinge to the breast: one deep keel, gathered in folds, its edge scalloped."""
    out = Part('Throat', smooth=False); N = [V(q) for q in P['neck']]; N = [N[0] + V(0, 0.12, -0.75)] + N; m = len(N) - 1; verts, faces, par, cand = [], [], [], []; K = 7
    for i in range(n):
        t = i / (n - 1); u = t * m * 0.98; a = min(int(u), m - 1); c = N[a].lerp(N[a + 1], u - a); up = i % 2
        L = deep * math.sin(math.pi * min(1, 0.12 + 0.8 * t)) ** 0.8 * (1.0 if up else 0.93) + 0.12; w = wide * (1 - 0.3 * t) * (1.0 if up else 0.92)
        for k in range(K):
            q = (k / (K - 1) - 0.5) * 2; e = 1 - abs(q); verts.append(c + V(w * q / max(abs(q), 1e-6) * min(1, abs(q) * 1.15) ** 0.6 if q else 0, 0.16 * e * (1 - t), -0.12 - (0.2 + L) * e ** 0.75)); cand.append([f'neck_{a - 1}' if a else 'chest']); nm = (N[a + 1] - N[a]).normalized(); z_ = verts[-1].z - c.z; verts[-1] = V(verts[-1].x, verts[-1].y, c.z) + V(0, -nm.z, nm.y) * -z_
    for i in range(n - 1):
        for k in range(K - 1): a = i * K + k; faces.append((a, a + 1, a + K + 1, a + K)); par.append([(k / K, i / n), ((k + 1) / K, i / n), ((k + 1) / K, (i + 1) / n), (k / K, (i + 1) / n)])
    for r_ in (0, (n - 1) * K): f = tuple(range(r_, r_ + K)); f = f[::-1] if r_ else f; faces.append(f); par.append([(0.5, 0.5)] * K)
    out.add(verts, faces, par, region, None); out.cand = cand; out.fixed = [{c[0]: 1.0} for c in cand]
    return out
