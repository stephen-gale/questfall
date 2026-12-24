# Machines' parts, hard and riveted, laid into whichever Part `kit(part)` names (gnomebots.py's, ulduarbots.py's): turned drums, bevelled
# blocks, balls, spikes, rivets, lamps, exhausts and bolted hulls. Their paints are the numbers below.
import bpy, math
from mathutils import Quaternion
import elemkit as K
from elemkit import V, Part
HULL, STEEL, BRASS, DARK, LAMP, SKIN, PIPE, TRIM, CLOTH = 1, 2, 3, 4, 5, 6, 7, 8, 9
P = None; TAU = 2 * math.pi
def kit(part):
    global P; P = part; return part

# ---- Parts ----
def drum(a, b, ra, rb, pid, bone, sides=12, bev=0.18, g=0.5, hollow=False):
    """A turned part from a to b, its ends bevelled; hollow: the far end a dark mouth."""
    a, b = V(a), V(b); L = (b - a).length; e = min(bev * min(ra, rb) if min(ra, rb) > 0.01 else 0.0, L * 0.3)
    prof = [(0, 0.0), (0, ra - e), (e, ra), (L - e, rb), (L, max(rb - e, 0.001))]
    K.lathe(P, a, b - a, prof + ([(L, rb * 0.72), (L - rb * 0.7, rb * 0.66)] if hollow else [(L, 0.0)]), pid, bone, sides=sides, g=lambda j, k: 0.2 if j in (0, len(prof)) else 0.9 if j in (1, 2, 3, 4) else 0.5)
    if hollow: K.ellipsoid(P, a + (b - a).normalized() * (L - rb * 0.45), (rb * 0.72, rb * 0.72, rb * 0.72), DARK, bone, seg=8, rings=5)
def box(c, s, pid, bone, bev=0.03, taper=(1, 1), rot=None):
    """A bevelled block, size s about c; taper: its top's size across and along."""
    c = V(c); vs, gs = [], []; q = rot or Quaternion()
    for z, k in ((-1, 1), (-1, 0), (1, 0), (1, 1)):
        tx, ty = taper if z > 0 else (1, 1); hx, hy = s[0] / 2 * tx, s[1] / 2 * ty; zz = z * (s[2] / 2 - (0 if k else bev)); i = bev if k else 0
        for x, y in ((-hx + bev + i * 0.4, -hy + i), (hx - bev - i * 0.4, -hy + i), (hx - i, -hy + bev + i * 0.4), (hx - i, hy - bev - i * 0.4), (hx - bev - i * 0.4, hy - i), (-hx + bev + i * 0.4, hy - i), (-hx + i, hy - bev - i * 0.4), (-hx + i, -hy + bev + i * 0.4)):
            vs.append(c + q @ V((x, y, zz))); gs.append(0.9 if k else 0.45)
    fs = [(j * 8 + k, j * 8 + (k + 1) % 8, j * 8 + 8 + (k + 1) % 8, j * 8 + 8 + k) for j in range(3) for k in range(8)] + [tuple(range(8))[::-1], tuple(range(24, 32))]
    P.add(vs, fs, pid, gs, bone)
def ball(c, r, pid, bone, seg=10, rings=7, g=0.6, rot=None): K.ellipsoid(P, V(c), r if isinstance(r, tuple) else (r, r, r), pid, bone, rot=rot, seg=seg, rings=rings, g=g)
def spike(a, b, r, pid, bone, sides=8): a, b = V(a), V(b); K.tongue(P, a, b - a, (b - a).length, r, pid, bone, sides=sides, rings=4, profile=lambda t: 1 - t)
def rivets(c, axis, r, n, bone, size=0.018, a0=0.0):
    u, w = K.frame(V(axis))
    for k in range(n): a = a0 + TAU * k / n; ball(V(c) + (u * math.cos(a) + w * math.sin(a)) * r, size, BRASS, bone, seg=5, rings=4, g=1.0)
def lamp(c, d, r, bone):
    c, d = V(c), V(d).normalized(); drum(c - d * r * 0.7, c + d * r * 0.25, r * 0.8, r * 1.2, BRASS, bone, sides=12); ball(c + d * r * 0.2, r * 0.95, LAMP, bone, seg=10, rings=7, g=1.0)
def pipe(a, b, r, bone):
    """An exhaust: a pale perforated pipe, a dark mouth."""
    a, b = V(a), V(b); drum(a, b, r * 0.9, r, PIPE, bone, sides=9, hollow=True); d = (b - a).normalized(); u, w = K.frame(d)
    for j in range(3):
        for k in range(4): q = TAU * (k + 0.5 * (j % 2)) / 4; o = u * math.cos(q) + w * math.sin(q); ball(a.lerp(b, 0.3 + 0.2 * j) + o * r * 0.9, r * 0.24, DARK, bone, seg=6, rings=4)

def plates(secs, pid, bone, lift=0.022, gap=0.05, skip=()):
    """A hull of bolted panels: eight-sided sections (y, z, half width, half height, chamfer 0..1) along it, dark in the seams."""
    ring = lambda q: [V((x * q[2], q[0], q[1] + z * q[3])) for x, z in ((-q[4], -1), (q[4], -1), (1, -q[4]), (1, q[4]), (q[4], 1), (-q[4], 1), (-1, q[4]), (-1, -q[4]))]
    R = [ring(q) for q in secs]; n = len(R)
    P.add([v for r in R for v in r], [(i * 8 + k, i * 8 + (k + 1) % 8, i * 8 + 8 + (k + 1) % 8, i * 8 + 8 + k) for i in range(n - 1) for k in range(8)] + [tuple(range(8))[::-1], tuple(range(n * 8 - 8, n * 8))], DARK, 0.3, bone)
    for i in range(n - 1):
        mid = V((0, (secs[i][0] + secs[i + 1][0]) / 2, (secs[i][1] + secs[i + 1][1]) / 2))
        for k in range(8):
            if k in skip: continue
            q = [R[i][k], R[i][(k + 1) % 8], R[i + 1][(k + 1) % 8], R[i + 1][k]]; c = sum(q, V((0, 0, 0))) / 4; nn = (q[2] - q[0]).cross(q[3] - q[1])
            if nn.length < 1e-5: continue
            nn = nn.normalized() * (1 if nn.dot(c - mid) > 0 else -1); sz = min((q[1] - q[0]).length, (q[2] - q[1]).length); e = min(gap, sz * 0.4)
            inn = lambda v, m: v + (c - v) * min(0.45, m / max((c - v).length, 1e-4))
            P.add([inn(v, e * 0.3) for v in q] + [inn(v, e) + nn * lift for v in q], [(4, 5, 6, 7)] + [(j, (j + 1) % 4, 4 + (j + 1) % 4, 4 + j) for j in range(4)], pid, [0.35] * 4 + [0.75] * 4, bone)
