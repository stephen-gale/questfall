# The new Human man: MakeHuman's public-domain figure (CC0, from MPFB2's data) drawn to WoW's proportions, on the KayKit rig's bone names.
# Everything's in the game's space: metres, Y up, facing +Z, his left at +X.
import gzip, json, numpy as np, os
D = os.environ.get('MPFB', '/home/user/work/dl/anny/x/anny/data/mpfb2')
def obj():
    V, T, F, FT, G, g = [], [], [], [], [], None
    for l in open(f'{D}/3dobjs/base.obj'):
        p = l.split()
        if not p: continue
        if p[0] == 'v': V.append([float(x) for x in p[1:4]])
        elif p[0] == 'vt': T.append([float(x) for x in p[1:3]])
        elif p[0] == 'g': g = p[1]
        elif p[0] == 'f': q = [x.split('/') for x in p[1:]]; F.append([int(x[0]) - 1 for x in q]); FT.append([int(x[1]) - 1 if len(x) > 1 and x[1] else 0 for x in q]); G.append(g)
    return np.array(V), np.array(T), F, FT, G
def target(V, name, w=1.0):
    n = f'{D}/targets/{name}.target.gz'
    for l in gzip.open(n, 'rt'):
        if l[0] == '#' or not l.strip(): continue
        i, x, y, z = l.split()[:4]; V[int(i)] += w * np.array([float(x), float(y), float(z)])
BASE, UV, F, FT, G = obj()
SHAPE = {'macrodetails/caucasian-male-young': 1, 'macrodetails/universal-male-young-maxmuscle-averageweight': 1, 'macrodetails/proportions/male-young-maxmuscle-averageweight-idealproportions': 0.8,
    'torso/torso-vshape-incr': 0.35, 'torso/torso-muscle-pectoral-incr': 0.5, 'torso/torso-muscle-dorsi-incr': 0.6, 'stomach/stomach-tone-incr': 0.9, 'pelvis/bulge-decr': 1, 'pelvis/pelvis-tone-incr': .5,
    'head/head-square': 0.4, 'head/head-rectangular': 0.2, 'head/head-scale-vert-incr': 0.15, 'head/head-fat-decr': 0.4, 'chin/chin-width-incr': 0.8, 'chin/chin-prominent-incr': 0.5, 'chin/chin-height-incr': 0.25, 'chin/chin-bones-incr': 0.5, 'chin/chin-cleft-incr': 0.5,
    'eyebrows/eyebrows-trans-forward': 0.9, 'eyebrows/eyebrows-trans-down': 0.35, 'eyebrows/eyebrows-angle-down': 0.35, 'forehead/forehead-nubian-decr': 0.2,
    'nose/nose-scale-horiz-incr': 0.35, 'nose/nose-width1-incr': 0.5, 'nose/nose-width2-incr': 0.4, 'nose/nose-hump-incr': 0.3, 'nose/nose-scale-depth-incr': 0.3, 'nose/nose-volume-incr': .3,
    'mouth/mouth-scale-horiz-incr': 0.35, 'mouth/mouth-angles-down': 0.5, 'cheek/l-cheek-bones-incr': 0.6, 'cheek/r-cheek-bones-incr': 0.6,
    'expression/units/caucasian/eyebrows-left-down': 0.55, 'expression/units/caucasian/eyebrows-right-down': 0.55, 'expression/units/caucasian/mouth-depression': 0.15}
for s in 'lr':
    SHAPE |= {f'arms/{s}-lowerarm-muscle-incr': 0.8, f'arms/{s}-upperarm-muscle-incr': 0.6, f'arms/{s}-upperarm-shoulder-muscle-incr': 0.7, f'legs/{s}-upperleg-muscle-incr': 0.6, f'legs/{s}-lowerleg-muscle-incr': 0.7, f'eyes/{s}-eye-scale-incr': 0.8}
W = V0 = BASE.copy()
for n, w in SHAPE.items(): target(W, n, w)
W = W * 0.1
rig = json.load(open(f'{D}/rigs/standard/rig.game_engine.json')); rig = rig.get('bones', rig)
groups = json.load(open(f'{D}/mesh_metadata/basemesh_vertex_groups.json'))
ids = lambda g: np.concatenate([np.arange(a, b + 1) for a, b in groups[g]])
J = {b: W[ids(v['head']['cube_name'])].mean(0) for b, v in rig.items() if v['head'].get('cube_name')}
TAIL = {b: W[ids(v['tail']['cube_name'])].mean(0) for b, v in rig.items() if v['tail'].get('cube_name')}
PAR = {b: v['parent'] if v['parent'] in J else None for b, v in rig.items() if b in J}
wj = json.load(open(f'{D}/rigs/standard/weights.game_engine.json'))['weights']
NAMES = [b for b in J]
WT = np.zeros((len(W), len(NAMES)))
for b, l in wj.items():
    for i, w in l: WT[i, NAMES.index(b) if b in NAMES else NAMES.index('pelvis')] = w
eyes = np.r_[ids('helper-l-eye'), ids('helper-r-eye')]; WT[eyes] = 0; WT[eyes, NAMES.index('head')] = 1; WT[ids('joint-mouth')] = 0; WT[ids('joint-mouth'), NAMES.index('head')] = 1
WT /= np.maximum(WT.sum(1, keepdims=True), 1e-9)
unit = lambda v: v / np.linalg.norm(v)
# Each bone's share of him: (along, across, front to back) where its own axis runs along it. WoW's man, off its pictures: 6.4 heads tall,
# shoulders 2.6 heads across, crotch at 0.39 of his height, hands and forearms huge.
def style(b):
    n, s = b[:-2] if b[-2:] in ('_l', '_r') else b, b[-1]
    return {'pelvis': ('y', .95, 1.06, 1.06), 'spine_01': ('y', .92, 1.02, 1.05), 'spine_02': ('y', .95, 1.05, 1.06), 'spine_03': ('y', 1.0, 1.06, 1.06), 'neck_01': ('y', 1.0, 1.3, 1.22), 'head': ('y', 1.16, 1.14, 1.12),
        'clavicle': ('j', 1.06, 1.12, 1.1), 'upperarm': ('j', 1.0, 1.28, 1.24), 'lowerarm': ('j', 1.05, 1.36, 1.34), 'hand': ('j', 1.32, 1.36, 1.4), 'thigh': ('j', .86, 1.08, 1.08), 'calf': ('j', .86, 1.18, 1.18), 'foot': ('f', 1.05, 1.22, 1.2), 'ball': ('f', 1.05, 1.22, 1.2)}.get(n, ('h', 1.32, 1.36, 1.4))
def mats():
    M = {}
    for b in NAMES:
        kind, a, c, d = style(b); s = b[-2:]
        if kind == 'y': M[b] = np.diag([c, a, d]); continue
        if kind == 'f': M[b] = np.diag([c, a, d]); continue
        key = 'hand' + s if kind == 'h' else b
        ax = unit(J['middle_01' + s] - J[key]) if key.startswith('hand') else unit(TAIL.get(key, None) - J[key])
        M[b] = a * np.outer(ax, ax) + c * (np.eye(3) - np.outer(ax, ax))
    return M
M = mats(); J2 = {}
def place(b):
    if b in J2: return J2[b]
    p = PAR[b]; J2[b] = J[b].copy() if p is None else place(p) + M[p] @ (J[b] - J[p]); return J2[b]
for b in NAMES: place(b)
X = np.zeros_like(W)
for k, b in enumerate(NAMES):
    w = WT[:, k:k + 1]; m = w[:, 0] > 0; X[m] += w[m] * (J2[b] + (W[m] - J[b]) @ M[b].T)
body = np.r_[ids('body'), eyes]
lo = X[body, 1].min(); top = X[ids('body'), 1].max(); K = 1.9 / (top - lo)
place_ = lambda p: (p - [0, lo, 0]) * K
X = place_(X); J2 = {b: place_(p) for b, p in J2.items()}
sel = {'body', 'helper-l-eye', 'helper-r-eye'}
FB = [(f, t, g) for f, t, g in zip(F, FT, G) if g in sel]

# ---- Fingers closed round a handle, and the frames that tie his bones to KayKit's ----
def rot(ax, deg):
    t = np.radians(deg); ax = unit(ax); K_ = np.array([[0, -ax[2], ax[1]], [ax[2], 0, -ax[0]], [-ax[1], ax[0], 0]]); return np.eye(3) + np.sin(t) * K_ + (1 - np.cos(t)) * K_ @ K_
HAND, GRIP = {}, {}
CURL = {'index': (50, 72, 45), 'middle': (56, 75, 45), 'ring': (62, 76, 45), 'pinky': (66, 74, 45)}
for s in 'lr':
    j = lambda n: J2[f'{n}_{s}']
    a = unit(j('middle_01') - j('hand')); t = j('index_01') - j('pinky_01'); t = unit(t - a * (t @ a)); n = np.cross(a, t)
    if n @ (j('middle_03') - j('middle_02')) < 0: n = -n
    HAND[s] = (a, t, n); sg = np.sign(np.cross(t, a) @ n)      # (+: turning about t takes the fingers toward the palm)
    R, P = {}, dict(J2)
    def bend(b, ax, deg):
        p = PAR[b]; Rp = R.get(p, np.eye(3)); P[b] = P[p] + Rp @ (J2[b] - J2[p]); R[b] = rot(ax, deg) @ Rp
    for f, c in CURL.items():
        for k, d in enumerate(c): bend(f'{f}_0{k + 1}_{s}', t, sg * d)
    
    def aim(b, tip, to):      # (a thumb's bone turned to point where it's told, in the hand's own frame)
        p = PAR[b]; Rp = R.get(p, np.eye(3)); P[b] = P[p] + Rp @ (J2[b] - J2[p]); d = unit(J2[tip] - J2[b]) if tip in J2 else unit(J2[b] - J2[p]); to = unit(np.stack([a, t, n], 1) @ np.array(to, float)); ax = np.cross(d, to); R[b] = rot(ax, np.degrees(np.arctan2(np.linalg.norm(ax), d @ to)))
    aim(f'thumb_01_{s}', f'thumb_02_{s}', (.62, .42, .66)); aim(f'thumb_02_{s}', f'thumb_03_{s}', (.50, -.05, .86)); aim(f'thumb_03_{s}', '', (.35, -.75, .55))
    m = np.zeros(len(X)); Y = np.zeros_like(X)
    for b in R:
        w = WT[:, NAMES.index(b)]; i = w > 0; Y[i] += w[i, None] * (P[b] + (X[i] - J2[b]) @ R[b].T); m[i] += w[i]
    X = X * (1 - m[:, None]) + Y; GRIP[s] = j('middle_01') + n * 0.05 - a * 0.012
KAY = {'hips': 'pelvis', 'spine': 'spine_01', 'chest': 'spine_03', 'head': 'head'}
for s in 'lr': KAY |= {f'upperarm{s}': f'upperarm_{s}', f'lowerarm{s}': f'lowerarm_{s}', f'wrist{s}': f'hand_{s}', f'hand{s}': f'hand_{s}', f'upperleg{s}': f'thigh_{s}', f'lowerleg{s}': f'calf_{s}', f'foot{s}': f'foot_{s}', f'toes{s}': f'ball_{s}'}
KJ = {k: J2[b] for k, b in KAY.items()} | {f'handslot{s}': GRIP[s] for s in 'lr'}
KR = {k: np.eye(3) for k in KJ}
fr = lambda u, h: np.stack([u, h, np.cross(u, h)], 1)
for s, sx in (('l', 1.), ('r', -1.)):
    up, fo = unit(J2[f'lowerarm_{s}'] - J2[f'upperarm_{s}']), unit(J2[f'hand_{s}'] - J2[f'lowerarm_{s}']); h = unit(np.cross(up, fo)); r0 = fr(np.array([sx, 0, 0]), np.array([0, -sx, 0]))
    KR[f'upperarm{s}'], KR[f'lowerarm{s}'] = fr(up, h) @ r0.T, fr(fo, h) @ r0.T
    a, t, n = HAND[s]; Rh = np.stack([a, t, n], 1) @ np.array([[sx, 0, 0], [0, 0, 1], [0, -1, 0]]); KR[f'wrist{s}'] = KR[f'hand{s}'] = KR[f'handslot{s}'] = Rh
KB = list(KJ); KW = np.zeros((len(X), len(KB)))
TO = {'pelvis': 'hips', 'spine_01': 'spine', 'spine_03': 'chest', 'head': 'head'}
for k, b in enumerate(NAMES):
    n, s = (b[:-2], b[-1]) if b[-2:] in ('_l', '_r') else (b, '')
    for q, w in {'spine_02': {'spine': .5, 'chest': .5}, 'neck_01': {'chest': .5, 'head': .5}, 'clavicle': {'chest': 1}, 'upperarm': {'upperarm' + s: 1}, 'lowerarm': {'lowerarm' + s: 1}, 'thigh': {'upperleg' + s: 1}, 'calf': {'lowerleg' + s: 1}, 'foot': {'foot' + s: 1}, 'ball': {'toes' + s: 1}}.get(n, {TO[b]: 1} if b in TO else {'hand' + s: 1}).items(): KW[:, KB.index(q)] += WT[:, k] * w
LEG = (J2['thigh_l'][1] - J2['foot_l'][1]) / (0.519 - 0.145)
RIG = {'bones': KB, 'joint': {k: KJ[k].tolist() for k in KB}, 'turn': {k: KR[k].tolist() for k in KB}, 'leg': LEG}
if __name__ == '__main__':
    print({g for g in G if 'eye' in g or 'teeth' in g}, len(FB)); [print(b, np.round(J2[b], 3)) for b in NAMES if b[-2:] != '_r' and not any(q in b for q in ('02_l', '03_l'))]
    h = X[ids('head') if 'head' in groups else ids('body')]; print('uv', UV.min(0), UV.max(0))
