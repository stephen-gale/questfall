#!/usr/bin/env python3
"""The coats of the zones' well-known people who are a kind the game already draws, in their own colours from WoW's picture (n.json).

    node scripts/atlas.mjs <dir> frostgiant@2 nerubian@2 waterelemental@2 valithria@3 wyrm@3      (each body's atlas, and where on it each speck lies)
    python3 scripts/zone-people/coats.py <dir> [name ...]                                     (paints public/models/zp-<name>.webp)
"""
import json
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy.ndimage import binary_closing, distance_transform_edt, gaussian_filter
from scipy.spatial import cKDTree

OUT = Path(__file__).resolve().parents[2] / 'public' / 'models'


class Atlas:
    def __init__(s, d, body):
        s.rgb = np.asarray(Image.open(d / f'{body}.webp').convert('RGB')).astype(float) / 255
        j = json.loads((d / f'{body}.place.json').read_text()); b = (d / f'{body}.place.bin').read_bytes(); n = j['w'] * j['h']
        at = np.frombuffer(b[:n * 24], np.float32).reshape(j['h'], j['w'], 6); s.bone = np.frombuffer(b[n * 24:], np.int16).reshape(j['h'], j['w']); s.names = j['names']
        near = tuple(distance_transform_edt(s.bone < 0, return_distances=False, return_indices=True)); s.real = s.bone >= 0; at, s.bone = at[near], s.bone[near]      # what lies between the pieces goes with the nearest, so no edge shows
        s.x, s.y, s.z, _, s.up, s.fwd = np.moveaxis(at, 2, 0); s.ax = abs(s.x)      # (y up, z before it)
        if s.rgb.shape[:2] != s.bone.shape: s.rgb = np.asarray(Image.open(d / f'{body}.webp').convert('RGB').resize((j['w'], j['h']), Image.BICUBIC)).astype(float) / 255
        mx, mn = s.rgb.max(2), s.rgb.min(2); c = np.maximum(mx - mn, 1e-6); r, g, b_ = np.moveaxis(s.rgb, 2, 0)
        s.h = 60 * np.where(mx == r, ((g - b_) / c) % 6, np.where(mx == g, (b_ - r) / c + 2, (r - g) / c + 4)); s.s = (mx - mn) / np.maximum(mx, 1e-6); s.v = mx; s.out = s.rgb.copy()

    def on(s, *starts): return np.isin(s.bone, [i for i, n in enumerate(s.names) if n.startswith(starts)])

    def dye(s, where, dark, mid, light, k=1.0):      # its own shading kept, through three colours: its middling tone lands on the middle one
        if not where.any(): return
        v = s.v[where]; t = np.clip(v / max(np.quantile(v, 0.6), 0.05) / 2, 0, 1)[:, None]; d, m, l = (np.array(q, float) / 255 for q in (dark, mid, light))
        q = np.where(t < 0.5, d + (m - d) * t * 2, m + (l - m) * (t * 2 - 1)); k = np.broadcast_to(np.asarray(k, float), s.v.shape)[where][:, None]; s.out[where] = s.out[where] * (1 - k) + q * k

    def save(s, name): Image.fromarray((s.out.clip(0, 1) * 255).round().astype('uint8')).save(OUT / f'zp-{name}.webp', quality=88, method=6)


def soft(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def cells(x, y, z, f): return np.sin(x * f + 1.7 * np.sin(z * f * 0.7)) * np.sin(y * f + 1.3 * np.sin(x * f * 0.8)) * np.sin(z * f + 1.1 * np.sin(y * f * 0.6))


def cracks(a, size, seed=5):      # how near each speck is to the edge between two scales of about this size (m), 0 on it
    r = np.random.RandomState(seed); P = np.stack([a.x, a.y, a.z], -1); q = P[a.real]; q = q[r.choice(len(q), min(len(q), 40000), False)]; grid = np.floor(q / size).astype(int); pts = q[np.unique(grid, axis=0, return_index=True)[1]]
    d, _ = cKDTree(pts).query(P.reshape(-1, 3), k=2); return ((d[:, 1] - d[:, 0]) / size).reshape(a.x.shape)


def shade(a, where, k):      # darkened or lit by so much
    k = np.broadcast_to(k, a.v.shape); a.out[where] = a.out[where] * k[where][:, None]


def tint(a, where, colour, k):
    k = np.broadcast_to(k, a.v.shape)[where][:, None]; a.out[where] = a.out[where] * (1 - k) + np.array(colour, float) / 255 * k


def jokkum(a):      # King Jokkum: hides near black, slate-grey fur rimed blue at its edges, a grey face, the beard's ice left as it is
    ice = (a.h > 185) & (a.h < 225) & (a.s > 0.35); horn = a.on('head') & (a.y > np.quantile(a.y[a.on('head')], 0.45)) & ~ice
    fur = ~ice & (a.s < 0.2); hide = ~ice & ~fur
    a.dye(fur, (15, 15, 20), (48, 49, 59), (104, 116, 134)); a.dye(hide, (12, 9, 10), (38, 31, 31), (72, 60, 55)); a.dye(horn, (26, 22, 17), (76, 69, 53), (126, 117, 94))
    a.dye(a.on('head') & ~ice & ((a.y < 2.5) & (a.ax < 0.3) | (a.y < 2.62) & (a.ax < 0.4)), (16, 11, 9), (44, 32, 26), (78, 60, 49)); a.dye(a.on('head') & ~ice & (a.ax < 0.24) & (a.y < 2.24), (28, 25, 30), (74, 67, 74), (116, 107, 114)); a.dye(ice, (12, 44, 84), (46, 118, 170), (138, 200, 228), 0.55)
    skin = a.on('hand', 'upperarm') & hide; a.dye(skin, (20, 17, 22), (54, 47, 55), (94, 82, 88), 0.7); tint(a, fur, (96, 140, 176), 0.55 * soft(0.1, 0.8, a.up) * (0.5 + 0.5 * cells(a.x, a.y, a.z, 9)).clip(0, 1))
    seam = (hide | fur) & a.on('chest', 'spine', 'hips', 'hand', 'lowerarm', 'foot', 'lowerleg'); d = cracks(a, 0.34); shade(a, seam, 1 - 0.4 * soft(0.09, 0.02, d))      # hides sewn together


def kilix(a):      # Kilix: rosy flesh, plates and leg-guards of a dark moss brown, his head cased in the same, red eyes
    eye = (a.h > 90) & (a.h < 160) & (a.v > 0.8) & (a.s > 0.4); plate = (a.h > 130) & (a.h < 200) & (a.s > 0.15) & ~eye; gold = (a.h > 30) & (a.h < 50) & (a.s > 0.55); cloth = (a.h > 240) & (a.h < 300) & (a.s > 0.4); spike = (a.h > 15) & (a.h < 50) & (a.s < 0.5) & (a.v > 0.62) & ~a.on('Abdomen')
    flesh = ~(eye | plate | gold | cloth | spike); belly = a.on('Abdomen')
    a.dye(flesh, (40, 23, 19), (112, 76, 63), (170, 130, 111)); a.dye(flesh & belly, (56, 30, 23), (106, 72, 59), (156, 114, 96)); hole = flesh & belly; c = cells(a.x, a.y, a.z, 5.5); tint(a, hole, (74, 44, 34), 0.8 * soft(0.28, 0.34, c)); tint(a, hole, (46, 19, 13), soft(0.35, 0.4, c))
    vein = flesh & belly; shade(a, vein, 1 - 0.14 * soft(0.05, 0.01, np.abs(cells(a.x, a.z, a.y, 4.5))))
    legs = [n for n in a.names if 'Leg' in n]; upper = flesh & a.on(*[n for n in legs if '2.' in n]); a.dye(upper, (14, 14, 9), (40, 38, 25), (72, 68, 47), soft(0.0, 0.45, a.y / max(1e-3, a.y[upper].max() if upper.any() else 1)))
    high = a.y / a.y[a.on('Body')].max(); head = ~eye & ~plate & a.on('Body') & (high > 0.865) & (high < 0.94); a.dye(head, (13, 13, 8), (44, 42, 27), (84, 78, 54), 0.9)
    a.dye(plate, (12, 14, 8), (42, 44, 26), (84, 82, 52)); a.dye(gold, (20, 15, 9), (56, 41, 26), (96, 75, 49)); a.dye(cloth, (10, 16, 7), (30, 44, 16), (56, 74, 32)); a.dye(spike, (42, 37, 21), (112, 102, 66), (172, 159, 116)); a.out[eye] = (0.85, 0.08, 0.04)


def hydraxis(a):      # Duke Hydraxis: sea-green, deep teal behind, threads of light running through him like sun through water, foam at his crests
    gold = (a.h > 20) & (a.h < 60) & (a.s > 0.3); w = ~gold; pale = w & (a.v > 0.86) & (a.s < 0.45); ripple = 0.028 * np.sin(a.y * 21 + 3 * np.sin(a.x * 13)); b = np.array(a.fwd)
    a.dye(w, (0, 22, 26), (6, 74, 54), (54, 146, 98)); a.dye(w, (0, 18, 32), (2, 56, 68), (40, 132, 134), soft(0.25, -0.45, b + ripple * 3))
    for size, wide, k, seed in ((0.21, 0.10, 0.66, 4), (0.1, 0.09, 0.34, 9)): d = cracks(a, size, seed) + ripple; tint(a, w, (150, 232, 190), k * soft(wide, 0.0, d) ** 1.6 * (0.45 + 0.55 * soft(-0.3, 0.4, cells(a.x, a.y, a.z, 5))))
    a.dye(pale, (70, 122, 104), (122, 166, 146), (190, 218, 200), 0.85); a.dye(gold, (58, 32, 6), (142, 96, 28), (212, 166, 78)); cut = gold & (np.abs(((a.y * 17 + np.abs(((a.x * 17 + a.z * 17) % 2) - 1) * 0.9) % 1) - 0.5) < 0.13); a.out[cut] *= 0.5


def dragon(a, scale, belly, back, wing, spar, horn, claw, extra):
    limb = a.on('wing', 'finger0', 'finger1', 'finger2', 'finger3'); tooth = (a.s < 0.42) & (a.v > 0.45) & a.on('head', 'jaw', 'toe', 'fingers'); trunk = a.on('chest', 'neck', 'hips', 'tail') & ~tooth; mem = limb & (a.v > np.quantile(a.v[limb], 0.42)) & (a.s > 0.3)
    down = a.fwd * 0.55 - a.up * 0.85; wide = 0.62 * np.quantile(a.ax[a.on('chest')], 0.95); under = trunk & (down > 0.0) & (a.ax < wide * 1.2); body = ~limb & ~tooth
    a.dye(body, *scale); a.dye(body & (trunk | a.on('head')), *back, soft(0.5, 0.95, a.up)); a.dye(limb, *spar); a.dye(mem, *wing); a.dye(tooth, *claw); a.dye(tooth & a.on('head'), *horn)
    d = cracks(a, 0.17); extra(limb, mem, tooth, trunk, body, d, down); a.dye(under, *belly, soft(0.08, 0.3, down) * soft(wide * 1.2, wide * 0.95, a.ax))
    shade(a, mem, 1 - 0.1 * soft(0.5, 0.9, cells(a.x, a.y, a.z, 2.6) * 0.5 + 0.5))


def tusks(a): return a.on('head') & ((a.ax > 0.5) | (a.y > 4.5) | (a.z > 3.05) & (a.y > 4.0))      # the wyrm's horns, his nose's too


def ysera(a):      # Ysera: deep green, a violet throat and belly, sea-green wings, pale horns, legs in dark guards wound with gold and lit blue
    def more(limb, mem, tooth, trunk, body, d, down):
        spine = trunk & ((a.h < 28) | (a.h > 340)) & (a.s > 0.5) & (down < -0.2) & ~a.on('tail_5', 'tail_4'); shade(a, body, 1 - 0.32 * soft(0.13, 0.0, d)); a.dye(spine, (14, 14, 17), (42, 42, 48), (82, 82, 90))
        leg = a.on('forearm', 'shin', 'hand', 'foot', 'thigh', 'upperarm') & ~tooth; top = np.where(a.z > -0.25, 1.32, 1.05) + 0.08 * np.sin(np.arctan2(a.z - np.where(a.z > -0.25, 0.55, -0.8), a.ax - 0.8) * 3); g = soft(0.04, -0.04, a.y - top); a.dye(leg, (12, 13, 15), (34, 40, 38), (76, 78, 58), g)
        tint(a, leg, (124, 98, 48), 0.85 * soft(0.055, 0.03, np.abs(a.y - top + 0.03))); vine = np.abs(np.sin(a.y * 9 + 1.6 * np.sin((a.z + a.ax) * 9))); tint(a, leg, (112, 90, 46), 0.7 * g * soft(0.14, 0.05, vine))
        foot = a.on('hand', 'foot', 'toe', 'fingers') & ~tooth; a.dye(foot, (22, 11, 26), (64, 37, 70), (104, 68, 108), soft(0.5, 0.34, a.y)); a.dye(a.on('tail_5', 'tail_4') & (a.h < 50), (26, 25, 9), (76, 73, 32), (122, 117, 62)); a.dye(limb & a.on('wing1') & (a.h < 45), (28, 13, 31), (78, 43, 82), (120, 78, 122))
        front = leg & (a.fwd > 0.2) & (a.z > -0.1); q = np.hypot((a.ax - 0.88) / 0.17, (a.y - 0.82) / 0.2); tint(a, front, (22, 26, 26), soft(1.35, 1.2, q)); tint(a, front, (70, 214, 240), soft(1.0, 0.75, q)); tint(a, front, (214, 250, 255), soft(0.5, 0.1, q) * 0.8)
        shade(a, a.on('head') & body, 0.85)
    dragon(a, ((5, 18, 10), (18, 52, 27), (50, 94, 50)), ((32, 12, 36), (88, 46, 88), (136, 86, 134)), ((4, 16, 11), (14, 42, 25), (38, 76, 42)), ((6, 44, 30), (18, 82, 58), (56, 128, 94)), ((11, 20, 8), (34, 46, 20), (64, 76, 38)), ((50, 43, 25), (112, 102, 68), (170, 161, 122)), ((32, 26, 12), (88, 76, 42), (140, 126, 82)), more)


def nozdormu(a):      # Nozdormu: old gold in great cracked scales, crimson along the ribs over a white belly, wings of night blue, dark horns and beard
    def more(limb, mem, tooth, trunk, body, d, down):
        d2 = cracks(a, 0.27, 8); shade(a, body & ~a.on('head', 'jaw'), (1 - 0.62 * soft(0.13, 0.02, d2)) * (0.86 + 0.24 * soft(0.1, 0.7, d2))); shade(a, a.on('head', 'jaw') & body, 1 - 0.25 * soft(0.12, 0.0, d))
        ribs = trunk & (a.z > -1.6); a.dye(ribs, (28, 5, 3), (80, 20, 8), (124, 48, 20), 0.85 * soft(-0.3, 0.02, down) * soft(-1.6, -0.6, a.z)); low = a.on('hand', 'foot', 'toe', 'fingers', 'forearm', 'shin') & ~tooth; a.dye(low, (24, 11, 4), (74, 38, 11), (118, 72, 24), 0.8 * soft(1.2, 0.3, a.y))
        for w in (tusks(a), a.on('tail_5'), a.on('tail_4') & (a.z < -3.3)): a.dye(w, (18, 14, 15), (56, 46, 46), (104, 90, 85))
        a.dye(a.on('jaw') & (a.y < 3.26), (17, 11, 8), (52, 35, 23), (86, 63, 42)); a.dye(limb & ~mem & (a.y < 2.9), (12, 8, 7), (38, 24, 16), (72, 50, 34), 0.8)
    dragon(a, ((30, 18, 4), (102, 70, 14), (168, 128, 42)), ((90, 74, 68), (150, 139, 132), (208, 202, 196)), ((24, 16, 5), (80, 58, 14), (130, 100, 34)), ((11, 14, 29), (31, 39, 69), (68, 80, 114)), ((28, 16, 4), (92, 63, 14), (148, 110, 36)), ((18, 14, 15), (56, 46, 46), (104, 90, 85)), ((12, 10, 10), (38, 33, 33), (82, 75, 71)), more)


def anachronos(a):      # Anachronos: bronze, a green crest down his neck and green dapples on his flanks, a cream belly, wings the grey of parchment
    def more(limb, mem, tooth, trunk, body, d, down):
        shade(a, body, 1 - 0.36 * soft(0.14, 0.0, d)); a.dye(trunk & (a.z > -1.0), (5, 20, 9), (22, 56, 26), (52, 92, 44), soft(0.3, 0.16, a.ax) * soft(0.35, 0.6, a.up))
        c = cracks(a, 0.24, 2); dap = body & a.on('chest', 'hips', 'thigh', 'upperarm'); tint(a, dap, (44, 72, 34), 0.8 * soft(0.3, 0.45, c) * soft(0.0, 0.2, cells(a.x, a.y, a.z, 3.4)) * soft(1.0, 1.3, a.y)); low = a.on('forearm', 'shin', 'thigh', 'hand', 'foot', 'upperarm') & ~tooth; a.dye(low, (22, 11, 4), (66, 38, 12), (106, 70, 26), 0.75 * soft(1.7, 0.7, a.y))
        foot = a.on('hand', 'foot', 'toe', 'fingers') & ~tooth; a.dye(foot, (46, 38, 27), (108, 93, 70), (156, 141, 112), soft(0.5, 0.3, a.y)); tuft = a.on('tail_5') | a.on('tail_4') & (a.z < -3.3); a.dye(tuft, (54, 20, 5), (136, 74, 17), (192, 134, 48))
        a.dye(tusks(a), (52, 38, 27), (118, 97, 72), (168, 150, 120)); a.dye(a.on('jaw') & (a.y < 3.26), (52, 48, 38), (118, 111, 92), (168, 162, 142)); a.dye(limb & a.on('wing1', 'wing2'), (32, 17, 5), (96, 62, 14), (148, 108, 34)); tint(a, limb & a.on('wing1'), (24, 15, 8), 0.8 * soft(0.2, 0.6, np.sin(a.y * 15 + 1.5 * np.sin(a.z * 5))))
    dragon(a, ((28, 18, 4), (90, 66, 13), (146, 116, 36)), ((78, 73, 58), (138, 133, 110), (194, 190, 166)), ((22, 17, 5), (74, 55, 14), (120, 92, 32)), ((44, 37, 28), (104, 92, 74), (160, 149, 126)), ((32, 17, 5), (96, 59, 14), (148, 100, 34)), ((58, 48, 37), (120, 103, 81), (172, 156, 130)), ((7, 10, 12), (27, 32, 34), (70, 77, 77)), more)


def awbee(a):      # Awbee, a whelp: cobalt back, a white breast, throat and inner thighs, wings teal by the bone paling to white at the hem, black horns and claws
    az = np.asarray(Image.open(OUT / 'whelp-azure.webp').convert('RGB').resize((a.v.shape[1], a.v.shape[0]), Image.BICUBIC)).astype(float) / 255; mx, mn = az.max(2), az.min(2); a.v = mx; a.s = (mx - mn) / np.maximum(mx, 1e-6); a.out = az.copy()
    wing = a.on('wing', 'finger0', 'finger1', 'finger2', 'finger3'); r, g, b = np.moveaxis(az, 2, 0); mem = wing & (a.v > 0.47) & (a.s < 0.86); eye = a.on('head') & (r > 0.6) & (b < 0.4); mouth = a.on('head', 'jaw') & (r > 1.6 * b) & ~eye; pale = (a.s < 0.34) & ~wing & ~mouth & ~eye
    trunk = a.on('hips', 'chest', 'neck', 'tail', 'jaw', 'head'); belly = binary_closing(pale & trunk & ~a.on('head'), iterations=9) & trunk & ~a.on('head') & ~mouth; low = a.on('head') & (a.y < np.quantile(a.y[a.on('head')], 0.35)); claw = (a.s < 0.3) & a.on('foot', 'toe', 'hand', 'fingers', 'head', 'wing') & ~low & ~mem & ~mouth & ~eye; body = ~mem & ~belly & ~claw & ~mouth & ~eye
    a.dye(body, (2, 16, 62), (4, 68, 164), (30, 128, 220)); a.dye(belly, (112, 112, 104), (206, 204, 192), (246, 244, 236)); a.dye(claw, (4, 5, 12), (18, 20, 34), (74, 80, 104)); far = np.clip((a.v - 0.5) / 0.42, 0, 1); a.out[mem] = (np.array((24, 132, 156)) * (1 - far[..., None]) + np.array((226, 238, 230)) * far[..., None])[mem] / 255 * (0.85 + 0.15 * a.v[..., None])[mem]
    leg = a.on('thigh', 'shin'); mid = np.median(a.ax[leg]); tint(a, body & leg, (214, 212, 200), 0.95 * gaussian_filter(soft(mid - 0.02, mid - 0.09, a.ax) * leg, 5)); tint(a, mem, (18, 96, 170), 0.35 * soft(0.2, 0.7, cells(a.x, a.y, a.z, 14)))


COATS = {'awbee': ('whelp', awbee), 'jokkum': ('frostgiant', jokkum), 'kilix': ('nerubian', kilix), 'hydraxis': ('waterelemental', hydraxis), 'ysera': ('valithria', ysera), 'nozdormu': ('wyrm', nozdormu), 'anachronos': ('wyrm', anachronos)}

if __name__ == '__main__':
    d = Path(sys.argv[1])
    for name in sys.argv[2:] or COATS: body, paint = COATS[name]; a = Atlas(d, body); paint(a); a.save(name)
