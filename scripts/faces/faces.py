# Everyone's faces: each a finely sculpted
# mask with a painted skin, laid over KayKit's flat face as a head loads (src/ui/faces.ts), so a hero, a boss and a
# townsman of one race and sex all have the one face, and every helm still fits: the mask follows the old face's own
# surface, and only its features stand off it. The Orcs, Trolls and Tauren (`own`) have heads of their own, so theirs is the
# whole head: its old balls and tubes of brow, nose and jaw melted into one skin, the tusks, horns, ears and hair kept.
#
#   python3 scripts/faces/faces.py <questfall-models>/mobs [human_m dwarf_f ...]
#
# (BARE=1 nightelf_f: a Night Elf woman's without her markings, for those who choose others, as nightelf_f_bare.webp.)
# (deathless_m-toothy: one of the Undead's Features, FEATURES in looks.py: the same face with its cheeks, jaw or mouth as WoW has them.)
# Writes public/models/faces/<race>_<m|f>.bin (the mask: its points and normals, and what it takes the place of) and .webp (the
# painting; its alpha says where the eyes are, and more faintly the brows, which take the colour of the hair). All in the head bone's own space: x to the figure's left, y up, z out of the face.
import os, re, sys, json, struct
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter as blur, map_coordinates, distance_transform_edt

HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from looks import LOOKS, FEATURES
import rot
OUT = os.path.join(HERE, '../../public/models/faces')
TEX = 512                                   # px, the painting
N = 1100                                    # the working sheet, seen from the front: px a side...
X0, Y0, SPAN = -0.5, -0.14, 1.0             # ...and what of the face it holds, before a race's own `size`
rng = np.random.default_rng(7)


# ---- KayKit's head, read from a figure's file ----
def gltf(path):
    d = open(path, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]
    return json.loads(d[20:20 + n]), d[28 + n:]


def read(j, b, i):
    a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]
    t = {5126: 'f4', 5123: 'u2', 5125: 'u4', 5121: 'u1'}[a['componentType']]; c = {'SCALAR': 1, 'VEC2': 2, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}[a['type']]
    return np.frombuffer(b, t, a['count'] * c, v.get('byteOffset', 0) + a.get('byteOffset', 0)).reshape(a['count'], c)


def head_of(path):
    """Every triangle of a figure's head (n x 3 x 3, in the head bone's space), which square of the atlas each is painted from, and which loose part it is of."""
    j, b = gltf(path); tris, cells = [], []
    for nd in j['nodes']:
        if 'mesh' not in nd or not re.fullmatch(r'(Knight|Rogue|Mage)_Head(_Hooded)?', nd['name']): continue
        sk = j['skins'][nd['skin']]; k = next(i for i, x in enumerate(sk['joints']) if j['nodes'][x]['name'] == 'head')
        H = read(j, b, sk['inverseBindMatrices'])[k].reshape(4, 4).T
        for p in j['meshes'][nd['mesh']]['primitives']:
            P = read(j, b, p['attributes']['POSITION']).astype(float); uv = read(j, b, p['attributes']['TEXCOORD_0']); I = read(j, b, p['indices']).reshape(-1, 3)
            Q = (P @ H[:3, :3].T) + H[:3, 3]; c = uv[I].mean(1)
            tris.append(Q[I]); cells.append((c[:, 1] * 4).astype(int) * 8 + (c[:, 0] * 8).astype(int))
    T = np.concatenate(tris); C = np.concatenate(cells); key = {}
    ids = np.array([[key.setdefault(tuple(np.round(p * 2e3).astype(int)), len(key)) for p in t] for t in T]); up = list(range(len(key)))
    def f(i):
        while up[i] != i: up[i] = up[up[i]]; i = up[i]
        return i
    for a, q, r in ids: up[f(q)] = f(a); up[f(r)] = f(a)
    return T, C, np.array([f(t[0]) for t in ids])


def old_head(path, own=False):
    """What the face is cast from: the head's skin and its hair, without the eyes, brows, nose and ears (`own`: the head and its jaw)."""
    T, C, L = head_of(path); main = np.bincount(L).argmax()
    if own:
        keep = C == 24
        for q in np.unique(L):
            P = T[L == q].reshape(-1, 3); keep |= (L == q) & np.isin(C, (0, 27)) & (P[:, 1].min() < 0.03) & (P[:, 2].min() > -0.1) & (abs(P[:, 0].mean()) < 0.05)   # (the jaw)
        return T[keep], T[:0]
    return T[(L == main) & (C == 0)], T[(L == main) & (C != 0)]


ROUND, UNDER, OVER = 1.8, -1.15, 0.72       # how much of the old skin the mask covers (rad: round, down and up from the middle of the head)


def replaced(mobs, race, sex, own, size):
    """The points of all the mask takes the place of, on every figure of this race and sex: the old eyes, brows and nose, and the
    skin under it (an `own` head's: all but its tusks, ears, horns and hair). A model's triangle with all its corners here comes off (src/ui/faces.ts)."""
    r = '' if race == 'human' else f'_{race}'; out = []
    figs = [f'knight{r}', f'rogue{r}_m', f'mage{r}_m'] if sex == 'm' else [f'knight{r}_f', f'rogue{r}', f'mage{r}', f'mage{r}_f', f'rogue_hooded{r}']
    for fig in figs:
        if not os.path.exists(f'{mobs}/{fig}/{fig}.glb'): continue
        T, C, L = head_of(f'{mobs}/{fig}/{fig}.glb'); Q = T / size
        for q in np.unique(L):
            I = np.flatnonzero(L == q); P = Q[I].reshape(-1, 3); lo, hi = P.min(0), P.max(0); x, y, z = abs(lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, (lo[2] + hi[2]) / 2
            if own:
                cell = np.bincount(C[I]).argmax()
                if cell in (24, 31) or cell in (0, 27, 28, 29) and lo[2] > -0.13 and x * size < 0.25 and y * size < 0.5 and not (cell == 29 and x > 0.15): out.append(T[I])
                elif race == 'tauren' and sex == 'f' and cell == 1 and lo[2] * size > 0.17 and x * size < 0.24: out.append(T[I])     # (two locks that hung over her eyes)
            elif hi[0] - lo[0] < 0.3 and z > 0.18 and x < 0.3 and 0.1 < y < 0.5: out.append(T[I])
            elif hi[0] - lo[0] > 0.4:
                D = Q[I] - np.array([0, 0.27, 0.03]); el = np.arctan2(D[..., 1], np.hypot(D[..., 0], D[..., 2])); ok = (abs(np.arctan2(D[..., 0], D[..., 2])) < ROUND) & (el > UNDER) & (el < OVER)
                out.append(T[I][(C[I] == 0) & ok.all(1)])
    return np.unique(np.round(np.concatenate(out).reshape(-1, 3) * 2 ** 14 / 16).astype(int), axis=0) * 16


def cast(o, D, T):
    """How far along each of the directions D from o the furthest of the triangles T is (nan: none)."""
    e1, e2, s = T[:, 1] - T[:, 0], T[:, 2] - T[:, 0], o - T[:, 0]; q = np.cross(s, e1); far = np.full(len(D), np.nan)
    if not len(T): return far                                                    # (a bald one's hair)
    for i in range(0, len(D), 2000):
        d = D[i:i + 2000, None]; h = np.cross(d, e2[None]); a = (h * e1).sum(-1); a = np.where(abs(a) < 1e-12, 1e-12, a)
        u = (h * s).sum(-1) / a; v = (d * q).sum(-1) / a; t = (e2 * q).sum(-1) / a
        t = np.where((u >= -1e-4) & (v >= -1e-4) & (u + v <= 1.0002) & (t > 0), t, np.nan)
        with np.errstate(all='ignore'): far[i:i + 2000] = np.fmax.reduce(t, axis=1)
    return far


# ---- Shapes ----
def ss(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def bump(x, y, cx, cy, rx, ry, turn=0.0):
    c, s = np.cos(turn), np.sin(turn); dx, dy = x - cx, y - cy
    return np.exp(-(((dx * c + dy * s) / rx) ** 2 + ((-dx * s + dy * c) / ry) ** 2))
def smax(a, b, k): h = np.clip(0.5 + (a - b) / (2 * k), 0, 1); return b + (a - b) * h + k * h * (1 - h)
def line(x, pts):
    """A smooth curve through a few points."""
    from scipy.interpolate import PchipInterpolator
    p = np.array(sorted(pts)); return PchipInterpolator(p[:, 0], p[:, 1])(np.clip(x, p[0, 0], p[-1, 0]))
def mix1(a, b, t): return a + (b - a) * t
def mix(a, b, t): t = np.asarray(t)[..., None] if np.ndim(t) else t; return a + (b - a) * t
def rgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], float) / 255


def sheet():
    v = (np.arange(N) + 0.5) / N * SPAN
    return np.meshgrid(X0 + v, Y0 + v)


def sculpt(L, base, X, Y):
    """The face's surface (its z, on the front sheet) with every feature on it, and the masks the painter needs.
    In a human's measurements: the caller has taken out the race's own width and size."""
    a = abs(X); m = {}; z = base.copy(); g = L.get
    ex, ey = L['eye']; hw, hh = L['open']; tilt = L['tilt']
    # The brow, the sockets under it, cheekbones and hollows, the chin and the corners of the jaw.
    by = ey + L['brow_y'] + line(a, [(0, -0.012), (0.06, 0.0), (0.15, 0.012), (0.25, -0.02), (0.3, -0.05)])
    z += L['brow'] * np.exp(-((Y - by) / 0.034) ** 2) * ss(0.33, 0.2, a) * (0.75 + 0.25 * ss(0.0, 0.07, a))
    z -= L['socket'] * bump(a, Y, ex - 0.004, ey + g('sock_y', 0.004), 0.085, 0.052)
    z += L['cheek'] * bump(a, Y, 0.215, ey - 0.095, 0.085, 0.04, 0.35)
    z -= L['hollow'] * bump(a, Y, 0.205, L['mouth_y'] + 0.013, 0.07, 0.06, 0.4)
    z += L['chin'] * bump(X, Y, 0, 0.028, 0.075, 0.036) - g('cleft', 0) * bump(X, Y, 0, 0.022, 0.009, 0.026)
    z += L['jaw'] * bump(a, Y, 0.225, 0.045, 0.07, 0.05, 0.5)
    z -= 0.006 * bump(a, Y, 0.275, ey + 0.03, 0.04, 0.06)                      # (the temple)
    if g('roots'): z += 0.02 * bump(a, Y, 0.095, 0.015, 0.05, 0.04) + 0.022 * bump(a, Y, 0.215, 0.045, 0.05, 0.05)   # (a Draenei man's jaw, swelling into his tendrils: `tendrils` in faces.ts)
    # The mouth: the swell of the teeth, the groove under the lower lip.
    my, mw = L['mouth_y'], L['mouth_w']
    z += 0.013 * bump(X, Y, 0, my + 0.005, 0.12, 0.055) - 0.006 * bump(X, Y, 0, my - 0.05, 0.07, 0.014)
    lip = my + line(a / mw, [(0, -0.001), (0.18, 0.0005), (0.5, g('smile', 0) * 0.22), (0.85, g('smile', 0) * 0.8), (1, g('smile', 0) * 1.2)]) # (the line between the lips)
    w = np.clip(1 - (a / mw) ** 2.2, 0, 1)
    up = L['lips'][0] * w ** 0.75 * (1 - 0.22 * np.exp(-(X / 0.012) ** 2)); lo = L['lips'][1] * w ** 0.7
    tu, tl = (Y - lip) / np.maximum(up, 1e-4), (lip - Y) / np.maximum(lo, 1e-4); inside = a < mw
    U = inside * (tu >= 0) * (tu < 1); D = inside * (tl > 0) * (tl < 1)
    z += L['full'] * (U * np.sin(np.pi * np.clip(tu, 0, 1) ** 0.8) * 0.75 + D * np.sin(np.pi * np.clip(tl, 0, 1) ** 0.75)) * w ** 0.5
    seam = np.exp(-((Y - lip) / 0.0045) ** 2) * ss(mw * 1.1, mw * 0.85, a); z -= 0.012 * seam
    z -= 0.004 * bump(a, Y, mw * 1.04, my + g('smile', 0) * 1.2, 0.014, 0.016)    # (the corners)
    z -= 0.004 * np.exp(-(X / 0.008) ** 2) * ss(my + 0.012, my + 0.025, Y) * ss(0.2, 0.185, Y)
    m['lips'] = np.clip(blur((U + D).astype(float), 1.6) * 1.15, 0, 1); m['seam'] = seam; m['lower'] = blur(D.astype(float), 2)
    # The nose: a bridge widening to its tip, the wings either side, the nostrils under.
    ny, top, reach = L['nose_y'], ey + 0.035, L['nose']
    t = np.clip((top - Y) / (top - ny), 0, 1.4)
    prof = line(t, [(0, 0.0), (0.12, 0.012), (0.35, 0.034 + g('hump', 0)), (0.65, 0.066 + g('hump', 0) * 0.6), (0.9, 0.099), (1.0, 0.102), (1.1, 0.088), (1.22, 0.034), (1.32, 0.004), (1.4, 0)]) * reach
    wide = line(t, [(0, 0.03), (0.3, 0.021), (0.6, 0.026), (0.88, 0.036), (1.05, 0.038), (1.4, 0.03)]) * L['nose_w']; end = L['nose_w'] * g('tip', 1.0); wide = wide * mix1(1, g('tip', 1.0), ss(0.5, 0.88, t))
    under = z - 0.004
    if g('pad'):                                                             # (a bull's: a broad wet pad across the muzzle's end)
        px_, py_ = L['pad']; pad = ss(1.12, 0.8, np.hypot(X / px_ * (1 + 0.25 * (Y - ny) / py_ * -1), (Y - ny) / py_)); hole = bump(a, Y, px_ * 0.56, ny - 0.012, px_ * 0.24, py_ * 0.44, 0.5)
        rim = np.clip(bump(a, Y, px_ * 0.56, ny - 0.005, px_ * 0.42, py_ * 0.68, 0.5) - hole, 0, 1); split = np.exp(-(X / 0.007) ** 2) * ss(ny - py_ * 0.95, ny - py_ * 0.6, Y) * ss(ny + py_ * 0.5, ny, Y)
        z = z + 0.035 * pad + 0.03 * rim * pad - 0.06 * hole - 0.012 * split
        for k in range(3): f = np.exp(-((Y - ny - py_ * 1.35 - k * 0.034 - 0.5 * a * a) / 0.006) ** 2) * ss(0.13, 0.05, a); z -= 0.006 * f
        m.update(hole=np.clip(hole * 1.2, 0, 1), nose=pad, tip=pad * 0, pad=pad, split=split)
    else: m['pad'] = None
    nose = under + prof * np.exp(-(a / wide) ** 2.6) + 0.004
    wing = under + 0.052 * reach * np.exp(-(((a - 0.04 * end) / (0.024 * end)) ** 2 + ((Y - ny - 0.004) / 0.022) ** 2) ** 1.4)
    if g('bulb'):                                                            # (a dwarf's or gnome's: a round end to it, bigger than the bridge)
        rb = g('bulb'); by_ = ny + rb * 0.45; d2 = (X / 1.2) ** 2 + ((Y - by_) * np.where(Y > by_, 0.7, 1.15)) ** 2
        nose = smax(nose, under + rb * g('bulge', 1.05) * np.exp(-(d2 / rb ** 2) ** g('round', 1.25)), 0.02)
    if not g('pad'): z = smax(z, smax(nose, wing, 0.014), 0.007)
    if not g('pad'): hole = bump(a, Y, 0.024 * end, ny - 0.0155, 0.0125 * end, 0.0075, 0.35); z -= 0.02 * hole; m['hole'] = hole; m['nose'] = np.exp(-(a / (wide * 1.7)) ** 2) * ss(top, top - 0.08, Y) * ss(ny - 0.03, ny, Y); m['tip'] = bump(X, Y, 0, ny + 0.008, 0.035 * end, 0.03)
    # The fold from the nose's wing to past the corner of the mouth.
    fx = line(Y, [(my - 0.02, mw + 0.028), (my + 0.01, mw + 0.026), (ny - 0.01, 0.062 * end + 0.004), (ny + 0.015, 0.058 * end)])
    fold = np.exp(-((a - fx) / 0.0075) ** 2) * ss(my - 0.03, my + 0.015, Y) * ss(ny + 0.022, ny + 0.004, Y); z -= L['fold'] * fold; z += L['fold'] * 0.45 * np.exp(-((a - fx - 0.022) / 0.018) ** 2) * ss(my - 0.03, my + 0.02, Y) * ss(ny + 0.04, ny + 0.01, Y)
    m['fold'] = fold
    # The eyes: a ball in each socket, a lid over it, open in an almond.
    r, sit = L['ball'], L['sit']; ax = (a - ex); lift = tilt * ax
    i0, j0 = int((ex - X0) / SPAN * N), int((ey - Y0) / SPAN * N); zc = z[j0, i0] + sit - r
    # (It lies along the face, which falls away to the temple: a ball facing dead ahead stands out at its outer corner, and bulges.)
    di = int(hw / SPAN * N); lie = (z[j0, i0 + di] - z[j0, i0 - di]) / (2 * hw) * 0.85; zc = zc + lie * ax
    rr = np.sqrt(np.maximum(r * r - (ax * 0.92) ** 2 - (Y - ey) ** 2, 0)); ball = zc + rr; thick = np.where(Y > ey + lift, 0.0085, 0.0085 - 0.006 * ss(0.0, hh, ey + lift - Y)); lid = zc + np.sqrt(np.maximum((r + thick) ** 2 - (ax * 0.92) ** 2 - (Y - ey) ** 2, 0))
    out = np.hypot(ax / (hw * 1.2), (Y - ey - 0.004) / (hh * 1.1 + np.where(Y > ey, 0.02, 0.012))); z = mix1(z, smax(z, lid, 0.012), ss(1.05, 0.72, out))
    q = ax / hw                                                              # (-1 the inner corner .. 1 the outer)
    yu = ey + lift + hh * np.clip(1 - abs(q + 0.12) ** 2.3 / (1 + 0.12 * np.sign(q + 0.12) * 1.0) ** 2.3, 0, 1) ** 0.62
    yl = ey + lift - hh * L['low'] * np.clip(1 - abs(q - 0.1) ** 2.2 / (1 - 0.1 * np.sign(q - 0.1)) ** 2.2, 0, 1) ** 0.7
    op = (abs(q) < 1) & (Y < yu) & (Y > yl); soft = blur(op.astype(float), 1.5)
    z = z * (1 - soft) + ball * soft
    crease = np.exp(-((Y - yu - L['crease']) / 0.0055) ** 2) * ss(1.15, 0.75, abs(q)); z -= 0.006 * crease * (1 - soft)
    m.update(open=soft, q=q, ax=ax, yu=yu, yl=yl, crease=crease, ey=ey + lift, bag=np.exp(-((Y - yl + 0.017) / 0.007) ** 2) * ss(1.05, 0.6, abs(q)))
    # The eyebrows: hair standing a little off the brow, thick within, tapering to a point.
    bx0, bx1, thick, rise, dip = L['eyebrow']; u = (a - bx0) / (bx1 - bx0)
    yb = ey + L['eyebrow_y'] + line(u, [(-0.1, dip), (0, dip), (0.6, rise), (1, rise * 0.35 + g('sweep', 0)), (1.1, rise * 0.25 + g('sweep', 0) * 1.1)])
    th = thick * line(u, [(-0.12, 0), (-0.03, 0.75), (0.1, 1), (0.55, 0.85), (1, 0.12), (1.08, 0)])
    n = blur(rng.standard_normal(X.shape), (1.0, 6)) * 9                      # (ragged with hairs along it)
    d = abs(Y - yb) / np.maximum(th, 1e-4) + n * 0.18; hair = (u > -0.12) * (u < 1.08) * ss(1.15, 0.75, d); hair = blur(hair, 0.8)
    z += L['tuft'] * blur((u > -0.1) * (u < 1.05) * ss(1.1, 0.3, abs(Y - yb) / np.maximum(th, 1e-4)), 2)
    m['brows'] = hair; m['strand'] = n
    # Lines across the forehead and between the brows.
    if g('lines'):
        for k, h in enumerate((0.052, 0.079, 0.104)):
            yy = ey + L['eyebrow_y'] + h + 0.01 * np.cos(X * 16 + k) - 0.12 * a * a
            f = np.exp(-((Y - yy) / 0.0042) ** 2) * ss(0.2 - k * 0.02, 0.08, a); z -= 0.0035 * L['lines'] * f; m['fold'] = m['fold'] + f * 0.45 * L['lines']
        f = np.exp(-((a - 0.022 - (Y - ey - 0.05) * 0.12) / 0.0045) ** 2) * ss(ey + 0.03, ey + 0.05, Y) * ss(ey + 0.115, ey + 0.08, Y); z -= 0.005 * L['lines'] * f; m['fold'] = m['fold'] + f * 0.7 * L['lines']
        f = sum(np.exp(-(((Y - ey - lift * 0) - s * (a - ex - hw * 1.05)) / 0.0032) ** 2) for s in (-0.45, 0.0, 0.45)) * ss(ex + hw * 1.08, ex + hw * 1.3, a) * ss(ex + hw * 1.95, ex + hw * 1.5, a); m['fold'] = m['fold'] + f * 0.3 * L['lines']
    if L.get('rot'): z = rot.carve(L, z, m, X, Y, KIT)
    return z, m


def noise(s, k=1.0):
    n = blur(rng.standard_normal((N, N)), s); return n / n.std() * k


def paint(L, z, m, X, Y, side):
    """The front sheet's colours (sRGB, 0..1), and where the eyes are. `side`: how squarely each point faces the front."""
    a = abs(X); g = L.get; ey = L['eye'][1]; px = SPAN / N
    dark, mid, lite = (rgb(c) for c in L['skin'])
    # Light from above the brow, laid in as a painter does: the forms' own shading, their hollows and their ridges.
    zy, zx = np.gradient(blur(z, 2.5), px); nn = 1 / np.sqrt(1 + zx ** 2 + zy ** 2); top = (-zy * 0.75 + 0.62) * nn; top = (top - 0.62) * side
    fine, broad = z - blur(z, 7), z - blur(z, 26); hol = np.clip(-fine / 0.0035, 0, 1) * 0.55 + np.clip(-broad / 0.013, 0, 1) * 0.6; rid = np.clip(fine / 0.004, 0, 1) * 0.5 + np.clip(broad / 0.018, 0, 1) * 0.45
    side = side ** 1.5; k = np.clip(L['light'] + top * 0.55 - hol * side * L['depth'] + rid * side * 0.6 + noise(14, 0.04) + noise(4, 0.02), -1, 1)
    c = mix(mid, dark, np.clip(-k * 1.0, 0, 1)); c = mix(c, lite, np.clip(k * 1.05, 0, 1))
    c = mix(c, dark * np.array([0.78, 0.62, 0.62]), np.clip(hol * 1.2 - 0.75, 0, 0.5) * side)            # (the deepest go to a warm dark)
    if g('fur'): c = fur(L, c, a, X, Y, k)
    # Blood under the skin: cheeks, nose, lids; the face cooler toward the jaw.
    blush = rgb(L['blush']); warm = bump(a, Y, 0.215, ey - 0.115, 0.075, 0.05) * L['rosy'] + m['tip'] * L['rosy'] * 1.1 + m['crease'] * 0.25 + m['bag'] * 0.06
    c = mix(c, c * 0.55 + blush * 0.45, np.clip(warm, 0, 1) * 0.5); c = mix(c, c * np.array(g('jawtone', [0.93, 0.95, 0.98])), ss(0.14, 0.0, Y))
    if g('weather'): c = mix(c, c * 0.86, np.clip(noise(5) - 0.9, 0, 1) * g('weather'))
    if g('freckles'):
        f = np.clip(noise(1.7) - 2.1, 0, 1) * bump(a, Y, 0.1, ey - 0.09, 0.14, 0.05); c = mix(c, c * np.array([0.72, 0.52, 0.42]), np.clip(f * 2.5, 0, 0.7) * g('freckles'))
    if g('moles'):
        for x_, y_ in ((-0.115, ey - 0.135), (-0.15, ey - 0.155), (0.13, ey - 0.2), (0.09, ey + 0.13), (-0.06, 0.045)): d = np.hypot(X - x_, Y - y_); c = mix(c, lite, ss(0.0085, 0.004, np.hypot(X - x_ + 0.002, Y - y_ - 0.002)) * 0.5); c = mix(c, dark, ss(0.003, 0.0, abs(d - 0.0095)) * 0.35)
    # A shaven beard's shadow.
    if g('stubble'):
        s = ss(0.2, 0.13, Y) * ss(0.035, 0.075, a + (Y < 0.09) * 0.2 + (abs(Y - 0.165) < 0.02) * 0.08) * (1 - bump(a, Y, 0.17, 0.2, 0.1, 0.055)); s = np.clip(s + bump(a, Y, 0.3, 0.17, 0.05, 0.12) * 0.7, 0, 1) * (1 - m['lips'])
        s = s * (0.75 + 0.3 * np.clip(noise(1.6), -1, 1) * 0.6); c = mix(c, c * 0.45 + rgb(L['stubble_c']) * 0.4, np.clip(s, 0, 1) * g('stubble'))
    c = mix(c, dark * np.array([0.62, 0.5, 0.5]), np.clip(m['fold'], 0, 1) * L['fold_ink'])
    if m['pad'] is not None:
        pc = rgb(L['pad_c']); p_ = pc * (0.8 + np.clip(k, -0.4, 0.45) * 0.7 + np.clip(noise(2.2), 0, 1) * 0.06)[..., None]; c = mix(c, np.clip(p_, 0, 1), m['pad'] * 0.95); c = mix(c, pc * 0.25, np.clip(m['split'], 0, 1) * 0.8)
    # The lips: darker above, a wet light on the lower.
    lc = rgb(L['lip_c']); lips = lc * (0.82 + 0.2 * m['lower'] + np.clip(k, -0.4, 0.5) * 0.35)[..., None]; my = L['mouth_y']
    lips = mix(lips, np.minimum(lc * 1.45 + 0.08, 1), bump(X, Y, 0.012, my - L['lips'][1] * 0.5, L['mouth_w'] * 0.42, 0.0045) * g('gloss', 0.5)); c = mix(c, lips, m['lips'] * g('lip_ink', 0.85))
    c = mix(c, lc * 0.2, np.clip(m['seam'] * 1.0, 0, 0.92)); c = mix(c, dark * 0.18, np.clip(m['hole'] * 1.3 - 0.15, 0, 0.92))
    # Round the eye: shadow in the socket, the lid's crease, lashes.
    if g('shadow'): c = mix(c, rgb(g('shadow_c', '#5a3a3a')), np.clip(bump(m['ax'], Y, 0.01, L['eye'][1] + 0.022, L['open'][0] * 1.15, 0.032) * g('shadow'), 0, 1) * (1 - m['open']))
    c = mix(c, dark * 0.45, np.clip(m['crease'], 0, 1) * 0.6 * (1 - m['open']))
    q, yu, yl = m['q'], m['yu'], m['yl']; lash = L['lash']
    up = np.exp(-(np.clip((Y - yu) / (0.0042 * lash), -0.6, 9)) ** 2) * (Y > yu - 0.0045) * ss(1.2 + 0.08 * lash, 0.95, abs(q)) * (0.6 + 0.5 * ss(-0.6, 0.8, q))
    if g('flick'): f = np.exp(-((Y - L['eye'][1] - L['tilt'] * m['ax'] - (q - 0.9) * L['open'][0] * 0.42 - 0.002) / (0.0036 * lash * np.clip(1.5 - q, 0.12, 0.6))) ** 2) * (q > 0.86) * ss(1.0 + g('flick'), 0.95 + g('flick') * 0.7, q); up = np.maximum(up, f)
    dn = np.exp(-((Y - yl) / 0.0026) ** 2) * ss(1.05, 0.8, abs(q)) * (0.3 + 0.35 * ss(-0.2, 0.9, q))
    # The eye itself: the white, shaded under the lid; the iris, its dark rim and lit foot; the pupil; a glint.
    ir, (gx, gy) = L['iris'], (0.0, -0.001); rad = np.hypot(m['ax'] - gx + 0.003, (Y - L['eye'][1] - gy)); shade = ss(0.0, 0.018, yu - Y); c1, c2 = rgb(L['eye_c'][0]), rgb(L['eye_c'][1])
    glow = m['open'] * 1.0                                                 # (where the eyes are: the game says whether they shine)
    if L['glow']:
        e = mix(c1, c2, ss(ir * 1.7, ir * 0.3, rad)); e = mix(e, np.ones(3), ss(ir * 0.95, 0.0, rad) * g('core', 0.4)); e = e * (0.72 + 0.28 * shade)[..., None]
        halo = np.exp(-np.maximum(np.maximum(Y - yu, yl - Y), 0) / 0.011) * np.exp(-np.maximum(abs(q) - 0.9, 0) / 0.16) * (1 - m['open']); c = mix(c, c * 0.6 + c1 * 0.55, halo * 0.6); 
    else:
        e = mix(rgb(g('white', ('#8d8078', '#e0d6c8'))[0]), rgb(g('white', ('#8d8078', '#e0d6c8'))[1]), 0.25 + 0.75 * shade * (0.55 + 0.45 * ss(1.05, 0.55, abs(q)))); e = mix(e, rgb('#c98476'), ss(0.86, 1.0, -q) * 0.7)
        iris = mix(c2, c1, np.clip(0.5 - (Y - L['eye'][1]) / ir * 0.75, 0, 1)); iris = iris * (0.9 + 0.12 * np.sin(np.arctan2(Y - L['eye'][1], m['ax']) * 17))[..., None]; iris = mix(iris, c2 * 0.35, ss(ir * 0.72, ir * 0.97, rad)); iris = iris * (0.6 + 0.4 * shade)[..., None]
        e = mix(e, iris, ss(ir * 1.05, ir * 0.93, rad)); e = mix(e, np.array([0.03, 0.02, 0.02]), ss(ir * 0.52, ir * 0.42, rad))
        e = mix(e, np.ones(3), ss(0.0075, 0.005, np.hypot(X - np.sign(X) * L['eye'][0] - 0.008, Y - L['eye'][1] - 0.0095)) * 0.95)
    c = mix(c, e, m['open']); ink = rgb(L['lash_c']); c = mix(c, ink, np.clip(up, 0, 1) * 0.95); c = mix(c, ink, np.clip(dn, 0, 1) * 0.8); glow = glow * (1 - np.clip(up + dn, 0, 1))
    if g('marks') and not os.environ.get('BARE'): c = g('marks')(c, a, X, Y, ey, dict(ss=ss, bump=bump, line=line, mix=mix, rgb=rgb, noise=noise, open=m['open'], brows=m['brows'], lips=m['lips']))
    # The brows, hair by hair.
    hd, hl = (rgb(h_) for h_ in g('brow_c', L['hair'])); h = mix(hd, hl, np.clip(0.45 + m['strand'] * 0.5 + top * 1.2, 0, 1)); c = mix(c, h, m['brows'] * 0.96)
    if m.get('over'): c, glow = rot.lay(c, glow, m, k)
    return np.clip(c, 0, 1), np.clip(glow, 0, 1)


KIT = dict(ss=ss, bump=bump, line=line, mix=mix, rgb=rgb, noise=noise, blur=blur)


def fur(L, c, a, X, Y, k):
    """Short hair lying back from the muzzle, pale round it: strokes that run out from the nose."""
    ny = L['nose_y']; r = np.hypot(X, (Y - ny) * 0.9); t = np.arctan2(X, Y - ny); n = noise(1.0); at = lambda f, g_: map_coordinates(blur(n, (0, 0)), [(r * g_ * N) % (N - 1), ((t + np.pi) * f * N) % (N - 1)], order=1, mode='wrap')
    s = at(0.16, 0.07) * 0.6 + at(0.33, 0.12) * 0.4; pale = rgb(L['fur']); c = mix(c, pale * (0.85 + np.clip(k, -0.5, 0.5) * 0.5)[..., None], np.clip(ss(0.36, 0.2, r + s * 0.02) * 0.85 + np.exp(-(X / 0.045) ** 2) * ss(0.62, 0.45, Y) * 0.0, 0, 1))
    return np.clip(c * (1 + s * 0.13)[..., None], 0, 1)


def hide(L, c, B, a, e):
    """The rest of a whole head's skin, round the sides and back: lit from above, mottled."""
    dark, mid, lite = (rgb(k) for k in L['skin']); n = lambda s, k: map_coordinates(noise(s), [(e + 1.6) / 3.2 * (N - 1) * k % (N - 1), (a + np.pi) / 6.3 * (N - 1) * k % (N - 1)], order=1, mode='wrap')
    k = (B[..., 1] - 0.42) * 1.1 + n(14, 1) * 0.07 + n(4, 1) * 0.05; c = mix(mid, dark, np.clip(-k, 0, 0.8))
    if L.get('fur'): c = mix(c, rgb(L['fur']), ss(0.3, 0.46, B[..., 2] + n(5, 1) * 0.02) * 0.7) * (1 + 0.13 * map_coordinates(noise(1.0), [((e + 1.6) * 190) % (N - 1), ((a + np.pi) * 16) % (N - 1)], order=1, mode='wrap'))[..., None]
    return mix(c, lite, np.clip(k, 0, 0.7))


# ---- The mask ----
def grid(own=False):
    """Where its columns and rows run: closest at the eyes, nose and mouth. (Angles from the middle of the head, rad.)"""
    f = lambda pts, n: np.interp(np.linspace(0, 1, n), np.cumsum([0] + [p[1] for p in pts[1:]]) / sum(p[1] for p in pts[1:]), [p[0] for p in pts])
    half = f([(0, 0), (0.17, 7), (0.55, 13), (0.85, 5), (1.95, 7)], 33) if not own else f([(0, 0), (0.17, 7), (0.55, 13), (0.85, 6), (1.95, 7), (np.pi, 5)], 38); return np.r_[-half[:0:-1], half]


def make(key, mobs):
    key, _, feature = key.partition('-'); race, sex = key.split('_'); body = 'bloodelf' if race == 'highelf' else race; L = dict(LOOKS['base_' + sex]); L.update(LOOKS.get(race, {})); L.update(LOOKS.get(key, {})); L.update(FEATURES[key][feature] if feature else {}); key += f'-{feature}' if feature else ''
    fig = 'knight' + ('' if race == 'human' else f'_{body}') + ('_f' if sex == 'f' else '')
    own = L.get('own'); fig = L.get('cast', fig); skin, hairs = old_head(f'{mobs}/{fig}/{fig}.glb', own); size, wide = L.get('size', 1.0), L.get('wide', 1.0)
    S = np.array([size * wide, size, size]); O = np.array([0, L.get('rise', 0), 0]); skin, hairs = (skin - O) / S, (hairs - O) / S   # (into a human's measurements)
    if L.get('short'):                                                                          # (drawn up below this height: a Troll's muzzle, whose tusks and teeth go with it, `drawnUp` in faces.ts; an Orc woman's chin)
        at, k = L['short']; skin = skin.copy(); y = skin[..., 1]; skin[..., 1] = np.where(y < at, at - (at - y) * k, y)
    AZ, LO, HI = (np.pi, -1.5, np.pi / 2) if own else (2.1, -1.35, 1.15)
    # The old face, as distances from the middle of the head; under the hair, carried on from what's seen, well inside it.
    C = np.array([0, 0.27, 0.03]); nu, nv = (361, 247) if own else (241, 201); az, el = np.linspace(-AZ, AZ, nu), np.linspace(LO, HI, nv); A, E = np.meshgrid(az, el)
    D = np.stack([np.sin(A) * np.cos(E), np.sin(E), np.cos(A) * np.cos(E)], -1).reshape(-1, 3)
    R, Rh = cast(C, D, skin).reshape(nv, nu), cast(C, D, hairs).reshape(nv, nu)
    known = np.isfinite(R); bare = np.where(np.isfinite(Rh), np.minimum(Rh - 0.03, 0.5), 0.36); idx = distance_transform_edt(~known, return_distances=True, return_indices=True); far, (iy, ix) = idx
    R = np.where(known, R, R[iy, ix]); R = np.where(known, R, np.minimum(R, np.where(np.isfinite(Rh), bare, 9)))
    for x, y, w, h, d in L.get('swell', ()):                                                    # (more flesh: an ellipsoid each, its middle's height and depth, half its width, height and depth)
        q = np.array([w, h, d]); o = (C - np.array([0, x, y])) / q; v = D / q; qa, qb, qc = (v * v).sum(1), 2 * (v @ o), o @ o - 1; det = qb * qb - 4 * qa * qc
        R = smax(R, np.where(det > 0, (-qb + np.sqrt(np.maximum(det, 0))) / (2 * qa), 0).reshape(nv, nu), 0.03)
    R = (R + R[:, ::-1]) / 2; R = blur(R, L.get('melt', 5.0), mode=['nearest', 'wrap' if own else 'nearest'])
    def base_at(a, e): return map_coordinates(R, [(e - LO) / (HI - LO) * (nv - 1), (a + AZ) / (2 * AZ) * (nu - 1)], order=1, mode='nearest')
    def point(a, e): r = base_at(a, e); return C + np.stack([np.sin(a) * np.cos(e), np.sin(e), np.cos(a) * np.cos(e)], -1) * r[..., None]
    # Seen from the front, on the working sheet.
    X, Y = sheet(); A2, E2 = np.meshgrid(np.linspace(-1.6, 1.6, 2200), np.linspace(-1.35, 1.15, 1900)); P = point(A2, E2).reshape(-1, 3)
    i, j = ((P[:, 0] - X0) / SPAN * N).astype(int), ((P[:, 1] - Y0) / SPAN * N).astype(int); ok = (i >= 0) & (i < N) & (j >= 0) & (j < N)
    cell = j[ok] * N + i[ok]; count = np.bincount(cell, minlength=N * N); Z = (np.bincount(cell, P[ok, 2], N * N) / np.maximum(count, 1)).reshape(N, N); gap = count.reshape(N, N) == 0; near = distance_transform_edt(gap, return_distances=False, return_indices=True); Z = blur(Z[near[0], near[1]], 5)
    zy, zx = np.gradient(blur(Z, 6), SPAN / N); lo, hi = L.get('facing', (0.28, 0.62)); side = ss(lo, hi, 1 / np.sqrt(1 + zx ** 2 + zy ** 2)) * (~blur(gap.astype(float), 2).round().astype(bool)) * ss(0.33, 0.27, abs(X))
    seen = side if not L.get('fur') else side * np.maximum(ss(0.45, 0.7, 1 / np.sqrt(1 + zx ** 2 + zy ** 2)), ss(1.25, 0.8, np.hypot((abs(X) - L['eye'][0]) / 0.11, (Y - L['eye'][1] - 0.02) / 0.09)) + ss(1.1, 0.75, np.hypot(X / L['mouth_w'] / 1.5, (Y - L['mouth_y'] - 0.03) / 0.12)) + ss(1.35, 1.05, np.hypot(X / L['pad'][0], (Y - L['nose_y']) / L['pad'][1]))).clip(0, 1)   # (what's painted from the front: not a muzzle's sides)
    z, m = sculpt(L, Z, X, Y); z = Z + (z - Z) * side; c, glow = paint(L, z, m, X, Y, side)
    at = lambda img, x, y: map_coordinates(img, [(y - Y0) / SPAN * N - 0.5, (x - X0) / SPAN * N - 0.5], order=1, mode='nearest')
    # The mask's points: rows follow the features down the face, so the eyes and lips have their edges.
    U = grid(own); gape = L.get('gape'); ex, ey = L['eye']; my, ny = L['mouth_y'], L['nose_y']; hh = L['open'][1]
    rows = np.r_[np.linspace(0.06, 0.05, 0), [ey + 0.27, ey + 0.2, ey + 0.15, ey + 0.115, ey + 0.092, ey + 0.074, ey + 0.058, ey + 0.043], ey + hh * np.array([1.12, 0.92, 0.6, 0.2, -0.2, -0.55, -0.85, -1.15]), [ey - 0.055, ey - 0.075, ey - 0.095],
                 np.linspace(ny + 0.03, ny - 0.028, 8), my + np.array([0.026, 0.014, 0.005, -0.001, -0.007, -0.016, -0.027, -0.04, -0.056]), [0.045, 0.022, 0.004]]; rows = np.sort(np.unique(np.round(rows, 5)))[::-1]
    # (the elevation that brings each to its height on the front; the last few go under the chin)
    es = np.linspace(-1.35, 1.15, 2000); ys = point(np.zeros_like(es), es)[:, 1]; order = np.argsort(ys); V = np.r_[np.interp(rows, ys[order], es[order]), 0]; V = V[:-1]
    V = np.r_[V, np.linspace(V[-1], -1.25, 6)[1:]]
    if own: V = np.r_[V[V < 1.2], np.linspace(max(V[V < 1.2]), np.pi / 2, 7)[1:]]
    V = np.unique(np.round(V, 5))[::-1]; T = np.full(len(V), np.nan)
    if gape: V, T = rot.open_rows(V, float(np.interp(my, ys[order], es[order])))   # (rows of its own for the inside of an open mouth)
    A, E = np.meshgrid(U, V); P = point(A, E); rs = np.gradient(P, axis=1); front = at(side, P[..., 0], P[..., 1]) * (P[..., 2] > 0.02)
    P[..., 2] += (at(z, P[..., 0], P[..., 1]) - at(Z, P[..., 0], P[..., 1])) * front
    if gape: P = rot.gaped(L, P, T, ss)
    # (its rim laid just over the old skin, so nothing shows between)
    h, w = P.shape[:2]; tri = []
    for r in range(h - 1):
        for q in range(w - 1):
            a0, b0, c0, d0 = r * w + q, r * w + q + 1, (r + 1) * w + q, (r + 1) * w + q + 1
            tri += [(a0, c0, b0), (b0, c0, d0)] if np.linalg.norm(P[r, q + 1] - P[r + 1, q]) < np.linalg.norm(P[r, q] - P[r + 1, q + 1]) else [(a0, c0, d0), (a0, d0, b0)]
    tri = np.array(tri); P = P.reshape(-1, 3); P[:, 0] *= 1 + (L.get('broad', 1) - 1) * ss(0.92, 0.6, P[:, 1])   # (broader than it was modelled, less so toward the crown: `BROAD` in faces.ts moves the tusks out with it)
    P = P * S + O; n = np.zeros_like(P); f = np.cross(P[tri[:, 1]] - P[tri[:, 0]], P[tri[:, 2]] - P[tri[:, 0]])
    for k in range(3): np.add.at(n, tri[:, k], f)
    if own: n = n.reshape(h, w, 3); n[:, 0] = n[:, -1] = n[:, 0] + n[:, -1]; n[0] = [0, 1, 0]; n = n.reshape(-1, 3)   # (it meets itself at the back and on the crown)
    n /= np.maximum(np.linalg.norm(n, axis=1), 1e-9)[:, None]
    # The painting, laid out by the mask's own columns and rows (so the close ones have the most of it).
    uu, vv = np.meshgrid((np.arange(TEX) + 0.5) / TEX, (np.arange(TEX) + 0.5) / TEX); a = np.interp(uu, np.linspace(0, 1, w), U); e = np.interp(vv, np.linspace(0, 1, h), V)
    B = point(a, e); fr = at(seen, B[..., 0], B[..., 1]) * (B[..., 2] > 0.02); img = np.stack([at(c[..., k], B[..., 0], B[..., 1]) for k in range(3)], -1); gl = at(glow, B[..., 0], B[..., 1]) * fr
    if L.get('calm'):                                                                           # (plain skin below this height and round the jaw, where the flesh turns under and the painting's own lines would smear)
        q = L['calm']; fr = fr * ss(q - 0.035, q + 0.045, B[..., 1]) * (1 - ss(0.13, 0.22, abs(B[..., 0])) * ss(q + 0.2, q + 0.1, B[..., 1]))
    if not own: fr = fr * (1 - ss(ey + 0.15, ey + 0.18, B[..., 1]) * ss(0.15, 0.19, abs(B[..., 0])))   # (its upper corners, where the sheet's edge left a dark spot: seen on a bald head)
    br = at(m['brows'], B[..., 0], B[..., 1]) * ss(0.0, 0.7, fr) * (1 - np.clip(gl * 4, 0, 1))
    mid, dark = rgb(L['skin'][1]), rgb(L['skin'][0]); plain = np.ones_like(img) * mid; plain = mix(plain, dark * 0.75, ss(0.03, -0.03, B[..., 1]) * 0.75)[...] if True else plain
    if own: plain = hide(L, plain, B, a, e)
    if L.get('calm'): plain = mix(plain, rgb(L['skin'][2]), 0.34 * ss(0.0, 0.15, B[..., 2]) * ss(-0.01, 0.06, B[..., 1]) * ss(0.4, 0.3, B[..., 1]))
    img = mix(plain, img, ss(0.0, 0.7, fr)); img = mix(img, dark * 0.6, ss(0.012, -0.02, B[..., 1]) * 0.6)
    if gape: img, gl, br = rot.inside(L, img, gl, br, a, vv, T, U, KIT, B)
    img = np.clip(img, 0, 1); os.makedirs(OUT, exist_ok=True)
    Image.fromarray(np.concatenate([(img * 255), (255 - gl * 200 - br * 50)[..., None]], -1).round().astype('u1'), 'RGBA').save(f"{OUT}/{key}{'_bare' if os.environ.get('BARE') else ''}.webp", quality=88, method=6, exact=True)
    # The file: how many rows and columns and how many of the old points, then each point's place (2^14 to a unit), the
    # old points', and each point's normal. (What joins the points and where they are on the painting go by row and column.)
    bare = replaced(mobs, race, sex, own, size); q14 = lambda p: np.round(p * 2 ** 14).astype('i2').tobytes()
    if not os.environ.get('BARE'): open(f'{OUT}/{key}.bin', 'wb').write(np.array([h, w, len(bare)], 'u4').tobytes() + q14(P) + bare.astype('i2').tobytes() + np.round(n * 127).astype('i1').tobytes())
    print(key, len(P), 'points', len(tri), 'triangles', len(bare), 'old points', os.path.getsize(f'{OUT}/{key}.webp') // 1024, 'KB painting')
    if os.environ.get('SHEET'): Image.fromarray((np.clip(c, 0, 1) * 255).astype('u1')[::-1]).save(f"{os.environ['SHEET']}/{key}.png")


if __name__ == '__main__':
    from multiprocessing import Pool
    want = sys.argv[2:] or [k for k in LOOKS['all']] + [f'{k}-{f}' for k in FEATURES for f in FEATURES[k]]; want = [w for k in want for w in ([f'{k[:-2]}-{f}' for f in FEATURES[k[:-2]]] if k.endswith('-*') else [k])]
    with Pool(min(4, len(want))) as p: p.starmap(make, [(k, sys.argv[1]) for k in want])
