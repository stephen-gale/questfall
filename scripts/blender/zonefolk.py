# WoW's famous people who aren't of a race players can be, stood in the zones only for show (Steve, 2026-12-30): Gazlowe, Noggenfogger,
# Akama, Keeper Remulos and the rest, each on his kind's own body (the goblins on knight_goblin and mage_goblin, herokit.py; the others on
# the build in kinds.py or the very function that made their kind) in what WoW's own model of him wears, from its eight views.
# Who each is drawn with, his coat and his height: scripts/zone-people/n.json.
#
#   HEROES=<models repo>/mobs python3.11 scripts/blender/zonefolk.py <KayKit Adventurers dir> <out dir> <form,...|goblins>
# writes <out>/zp_<form>.glb, .blend and _texture.png. Built into the game by build-models.mjs (ZONEFOLK there).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cityfolk as F
from cityfolk import *
from cityfolk import c, shine, hair, man as cman, D, FORMS, _D
import herokit, elemkit as K, northkit as N
FORMS.clear()
KIT = 73; NAMES['KIT'] = KIT
GOBLINS = []
D.coat = lambda *a, **k: coat(*a, **k)


from mathutils.bvhtree import BVHTree
def coat(b, m, sleeve, trunk, legs, hands=None, neck=True):      # garrison.py's, told arm from trunk by the armpit too: a goblin's sides stand out past his shoulders
    sk = flesh(b); u, dz = abs(bh('upperarm.l').x), m.HP.z - 0.264; arm_ = (b.ax > u + 0.1) | (b.ax > u + 0.02) & (b.z > 0.82 + dz); body = np.where(arm_, sleeve, trunk); body = np.where(b.ax > abs(bh('hand.l').x) - 0.03, sk if hands is None else hands, body)
    return np.where(b.z < m.HP.z + 0.03, legs, body)
def rebuild(m): m.btree, m.wtree = K.surface([m.body]), K.surface([m.body] + m.legs); m.LT = {'l': K.surface([m.legs[0]]), 'r': K.surface([m.legs[1]])}
def trunk(m, z1, z0, rx, ry, pid, waist=1.0):      # the mage's trunk drawn in smooth from z1 down to z0 over where the pouches were, the body under it drawn back
    n = 24; CH = m.CH; ell = lambda a: 1 / math.sqrt((math.sin(a) / rx) ** 2 + (math.cos(a) / ry) ** 2)
    top = [max(((m.at(a, z1 - dz)[0] or CH) - V((0, 0, z1 - dz))).length for dz in (0.0, 0.03, 0.06)) + 0.012 for a in (i * math.tau / n for i in range(n))]; top = [min(0.27, sum(top[(i + k) % n] for k in (-1, 0, 1)) / 3) for i in range(n)]
    vs = [V((math.sin(a), -math.cos(a), 0)) * (top[i] * (1 - t) + ell(a) * t if t >= 0 else top[i] - 0.05) * (waist if t == 0.7 else (1 + waist) / 2 if t == 0.35 else 1) + V((0, 0, z1 + (z0 - z1) * t)) for i, a in enumerate(i * math.tau / n for i in range(n)) for t in (-0.09, 0, 0.35, 0.7, 1)]; m.bits.add(vs, [(i * 5 + j, i * 5 + j + 1, (i + 1) % n * 5 + j + 1, (i + 1) % n * 5 + j) for i in range(n) for j in range(4)], pid, 0.5, 'chest')
    F = [(i * 5 + j, i * 5 + j + 1, (i + 1) % n * 5 + j + 1, (i + 1) % n * 5 + j) for i in range(n) for j in range(1, 4)]
    for v in m.body.data.vertices:
        if v.co.z < z1 - 0.01 and abs(v.co.x) < 0.33: k = 1 - 0.35 * float(K.ss(z1 - 0.01, z1 - 0.05, v.co.z)); v.co.x *= k; v.co.y *= k
    m.body.data.update(); W = [v.co.copy() for v in m.body.data.vertices]; B = [tuple(p.vertices) for p in m.body.data.polygons if not all(z0 < W[i].z < z1 and abs(W[i].x) < 0.33 for i in p.vertices)]      # what's worn over it sits on the trunk as drawn
    return BVHTree.FromPolygons(W + vs, B + [tuple(i + len(W) for i in f) for f in F])
def nape(m, y=0.143):      # her own hair over the mage's knot, following the back of her head
    K.ellipsoid(m.hair, m.hp(0, y - 0.006, -0.105), (0.115 * m.hs, 0.03 * m.hs, 0.056 * m.hs), HAIR, 'head', g=0.3, seg=14, rings=8)
def isles(m, drop):      # the loose pieces of the head's own that go: drop(low, high) of each, in the head's units
    import bmesh
    bm = bmesh.new(); bm.from_mesh(m.headm.data); at = {}; [at.setdefault(tuple(round(c, 4) for c in v.co), []).append(v) for v in bm.verts]; done, kill = set(), []
    for v in bm.verts:
        if v in done: continue
        isle, todo = set(), [v]
        while todo:
            a = todo.pop()
            if a in isle: continue
            isle.add(a); todo += [w for e in a.link_edges for w in (e.other_vert(a),) if w not in isle] + [w for w in at[tuple(round(c, 4) for c in a.co)] if w not in isle]
        done |= isle; P = [(w.co - m.HC) / m.hs for w in isle]; lo, hi = (V([f(q[i] for q in P) for i in range(3)]) for f in (min, max))
        if drop(lo, hi): kill += list(isle)
    bmesh.ops.delete(bm, geom=kill, context='VERTS'); bm.to_mesh(m.headm.data); bm.free(); m.htree = K.surface([m.headm])
def reshape(m, topknot=True, nose=1.0, flat=False):      # a goblin made ready to dress: his legs a stub, the clothes' collar laid down, his feet grown into WoW's great boots
    m.shin = 0.62
    for v in m.body.data.vertices:
        if v.co.z > 1.0 and abs(v.co.x) < 0.27: v.co.z = 1.0 + (v.co.z - 1.0) * 0.3
    if flat:      # (her belly bare, the mage's pouches gone from it)
        for v in m.body.data.vertices:
            if 0.38 < v.co.z < 0.78 and v.co.y < -0.1 and abs(v.co.x) < 0.28: v.co.y = -0.205 * math.sqrt(max(0.1, 1 - (v.co.x / 0.31) ** 2))
    for leg in m.legs:
        fx = 0.171 if sum(v.co.x for v in leg.data.vertices) > 0 else -0.171
        for v in leg.data.vertices:
            k = float(K.ss(0.17, 0.09, v.co.z)); v.co.x = fx + (v.co.x - fx) * (1 + 0.1 * k); v.co.y *= 1 + (0.3 * k if v.co.y < 0 else 0)
    for o in (m.body, *m.legs): o.data.update()
    rebuild(m)
    if m.fig == 'mage':      # (the ribbon round that knot)
        import bmesh
        bm = bmesh.new(); bm.from_mesh(m.headm.data); u = bm.loops.layers.uv['orig']; bmesh.ops.delete(bm, geom=[f for f in bm.faces if (int((1 - sum(l[u].uv.y for l in f.loops) / len(f.loops)) * 4), int(sum(l[u].uv.x for l in f.loops) / len(f.loops) * 8)) == (1, 1)], context='FACES'); bm.to_mesh(m.headm.data); bm.free()
    if m.fig == 'knight': isles(m, lambda lo, hi: lo.z > 0.12)
    else:
        for v in m.headm.data.vertices:
            q = (v.co - m.HC) / m.hs
            if q.y > 0.17 and q.z < 0.1: q.y, q.x = 0.02, q.x * 0.5      # (the knot at the mage's nape)
            if nose != 1 and abs(q.x) < 0.03 and q.y < -0.1 and -0.08 < q.z < 0.02: q.y = -0.17 + (q.y + 0.17) * nose
            v.co = m.HC + q * m.hs
        isles(m, lambda lo, hi: not topknot and lo.z > 0.17)
def goblin(name, fig, wear, body, topknot=True, nose=1.0, face=None, flat=False, **q):      # a goblin of cityfolk.py's, by this file's own name; only his Idle and his walk kept
    def last(b, m, whole):      # the face: a paler chin, a warm tip to his nose, dark lips and brows, brown-edged ears
        x, y, z = ((b.pos[..., i:i + 1] - m.HC[i]) / m.hs for i in range(3)); w = np.ones(b.pos.shape[:-1] + (3,), np.float32); k = lambda c, t: np.where(b.pid[..., None] == HEAD, t, 0) * (np.array(c, np.float32) - 1); on = ss(0.16, 0.13, np.abs(x)) * ss(-0.02, -0.07, y); kn = fig == 'knight'
        tip = ss(-0.2, -0.24, y) if kn else ss(-0.205, -0.235, y); w = w + k(face or (1, 1, 1), on * ss(-0.085, -0.12, z)) + k((1.45, 0.95, 0.7), tip) + k((0.62, 0.55, 0.6), on * ss(0.008, 0.003, np.abs(z + (0.092 if kn else 0.1) - 0.15 * x * x)) * ss(0.06, 0.045, np.abs(x)))
        w = w + k((1.05, 0.85, 0.7), ss(0.2, 0.32, np.abs(x))) + k((0.72, 0.72, 0.72), ss(0.02, 0.09, y) * ss(0.13, 0.1, np.abs(x)) * kn) ; chin = on * ss(-0.07, -0.125, z) * (0.62 if kn else 0) * (b.pid[..., None] == HEAD); w = mix(w, np.array((0.7, 0.7, 0.52), np.float32) * (0.8 + 0.4 * b.occ) / np.maximum(b.src, 0.06), chin); m.wash = np.clip(w, 0.3, 9); return whole
    def dress(m): reshape(m, topknot, nose, flat); wear(m)
    cman(name, 'goblin', fig, dress, body, last=last, **q); FORMS[f'zp_{name}'] = FORMS.pop(f'folk_{name}_goblin'); GOBLINS.append(f'zp_{name}')
def bone_x(n): return abs(bh(n).x)
def arm(b, *cuts):      # an arm in lengths: (bone.x fraction from shoulder 0 to elbow 1 to wrist 2, colour from there on)
    s, e, w = bone_x('upperarm.l'), bone_x('lowerarm.l'), bone_x('hand.l'); t = np.where(b.ax < e, (b.ax - s) / (e - s), 1 + (b.ax - e) / (w - e)); return t
def toggles(m, zs, x, pid, cross=False):      # pairs of cords drawn across an opening
    for z in zs:
        for s in (1, -1):
            p = m.front(x * s, z)
            if not p: continue
            if cross: [cord(m, [p + V((-0.022, -0.02, 0.018 * k)), p + V((0.022, -0.02, -0.018 * k))], 0.006, pid, 'chest', n=4, sides=4) for k in (1, -1)]
            else: m.ball(p + V((0, -0.02, 0)), (0.02, 0.012, 0.013), pid, 'chest', g=1, seg=8, rings=5)
def buckle(m, pid, dz, w=0.07, h=0.055, th=0.016, fill=None):      # a square frame of a buckle
    f = (m.front(0, m.HP.z + dz) or m.HP) + V((0, -0.05, 0)); P = [f + V((a * w, 0, z * h)) for a, z in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]; [cord(m, [P[i], P[i].lerp(P[i + 1], 0.5), P[i + 1]], th, pid, 'hips', n=4, sides=5) for i in range(4)]
    fill and m.ball(f, (w * 0.7, 0.012, h * 0.7), fill, 'hips', g=0.8)
def bigboots(m, pid, top, cuffs=(), w=0.035):      # a goblin's great boots: the foot is his own, painted; a wide leg over the ankle and its turned top
    for s, x in SIDES: m.cuff(f'lowerleg.{x}', -0.35, 0.55, w + 0.02, w * 0.4, pid, th=0.03, sides=16); rings(m, f'lowerleg.{x}', (-0.3,), w + 0.018, 0.045, 0.024, top, 16); [rings(m, f'lowerleg.{x}', (t,), w - 0.004 + 0.012 * (0.5 - t), 0.022, 0.016, q, 16) for t, q in cuffs]
def booted(leg, boot, z=0.2): return lambda b: np.where(b.z < z, cloth(b, boot), flesh(b) if leg is None else cloth(b, leg))
def pony(m, L=0.4, tie=CORD, at=(0, 0.05, 0.135), k=1.0):      # a tail of hair bound upright on the crown, falling back in locks to the nape
    o = m.hp(*at); ax = V((0, 0.35, 1)).normalized(); lathe(m, o - ax * 0.03, ax, [(0, 0.06 * k), (0.07, 0.042 * k), (0.1, 0.05 * k)], tie, 'head', 11); [ring(m.bits, o + ax * z, ax, 0.045 * k, 0.018, 0.012, SASH if z > 0.02 else tie, 'head', sides=11) for z in (0.0, 0.035)]
    for i in range(9):
        a = i * math.tau / 9; d = V((0.3 * math.sin(a), 0.55 + 0.35 * math.cos(a), 1.0)); m.tg(o + ax * 0.05 + V((0.02 * math.sin(a), 0.02 * math.cos(a), 0)), d, L * (0.75 + 0.3 * ((i * 5) % 3) / 2) * (1.1 if math.cos(a) > 0 else 0.6), 0.085 * k, HAIR, part=m.hair, flat=0.5, rings=7, bend=V((0, 0.5, -1.6)), bendk=2.6)


# ---- The goblins ----
LIME = (150, 186, 30)
def _(m):      # Gazlowe: an orange-red waistcoat laced on his bare breast, torn shorts laced up the side, studded pink gauntlets with wide tan cuffs
    m.bits; pony(m); CH, HP = m.CH, m.HP
    for s in (1, -1):      # the collar's points, a pocket, the lacing
        p = m.front(0.1 * s, CH.z + 0.1) or CH; slab(m, [(p.x - 0.05 * s, p.z + 0.09), (p.x + 0.055 * s, p.z + 0.07), (p.x + 0.045 * s, p.z - 0.06)][::s], p.y - 0.03, p.y - 0.005, VEST, 'chest', 0.9)
        cord(m, [(m.front(0.055 * s + 0.012 * s * abs(t - 0.5), z) or CH) + V((0, -0.012, 0)) for t, z in ((t, CH.z + 0.12 - (CH.z - HP.z - 0.02) * t) for t in np.linspace(0, 1, 7))], 0.011, SASH, 'chest', n=14, sides=5)
    toggles(m, (CH.z + 0.01, CH.z - 0.07, CH.z - 0.16), 0.085, FUR, True)
    m.belt(0.03, 0.1, STRAP, th=0.04); buckle(m, METAL, 0.075, 0.06, 0.045, 0.014, STRAP); [N.panel(m.bits, [p + q * 0.045 + V((0, 0, 0.055)), p + q * 0.045 + V((0, 0, -0.055))], 0.035, 0.014, METAL, 'hips') for a in (-0.75, 0.75, 2.3, -2.3) for p, q in (m.at(a, HP.z + 0.075),) if p]
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.12, 1.0, 0.035, 0.028, CUFF, th=0.025, sides=14); m.cuff(f'lowerarm.{x}', -0.12, 0.2, 0.1, 0.045, FUR, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.95,), 0.03, 0.045, 0.016, FUR, 14); m.cuff(f'upperleg.{x}', 0.05, 0.72, 0.03, 0.045, CLOTH, th=0.025, sides=14)
        o, d, r = m.on(f'lowerarm.{x}', 0.42); [m.ball(m.on(f'lowerarm.{x}', t)[0] + V((0, -0.35 * r - 0.0, r + 0.035)), (0.024, 0.024, 0.014), METAL, f'lowerarm.{x}', g=1, seg=4, rings=4) for t in (0.42, 0.68)]
    bigboots(m, SOLE, SASH, ((0.05, TRIM), (0.3, SASH)))
def _vest(b):
    v = cloth(b, c(146, 42, 20)); m = b.man; w = 0.05 + 0.03 * ss(m.CH.z, m.CH.z + 0.16, b.z); v = v * (0.86 + 0.2 * np.sin(b.z * 46 + 3 * np.sin(b.x * 7))); v = np.where(b.z < m.HP.z + 0.13, _torn(b), v); pk = np.maximum(np.abs(b.ax - 0.17) / 0.055, np.abs(b.z - m.HP.z - 0.23) / 0.045); v = mix(v, v * 0.45, ss(0.16, 0.05, np.abs(pk - 1)) * (b.y < 0)); return np.where((b.ax < w) & (b.y < -0.02) & (b.z > m.HP.z + 0.1), flesh(b), v)
def _torn(b): s = cloth(b, c(140, 34, 30)) * (0.8 + 0.3 * np.sin(b.z * 60 + 5 * b.x)); side = np.abs(b.y + 0.0); lace = ss(0.02, 0.01, np.abs(b.y - 0.018 * np.sign(np.sin(b.z * 90)))) * (b.ax > 0.12); s = mix(s, cloth(b, c(30, 70, 20)), lace); return s
goblin('gazlowe', 'knight', _, (None, _vest, booted(lambda b: np.where(b.z < 0.27, flesh(b), _torn(b)), c(86, 44, 38)), lambda b: np.where(b.ax < bone_x('hand.l') + 0.13, cloth(b, c(120, 48, 58)), flesh(b))), bare=True, bald=True, without=('Hair',), dye=dict(skin=((54, 76, 6), (168, 196, 26)), eyes=((90, 20, 90), (230, 90, 220))), HAIR=c(74, 26, 34), VEST=c(150, 44, 20), CUFF=lambda b: cloth(b, c(128, 52, 62)) * (0.85 + 0.2 * np.sin(b.ax * 60)), CLOTH=_torn, FUR=c(196, 140, 78), SASH=c(92, 44, 22), TRIM=shine(206, 140, 50), STRAP=c(44, 44, 48), METAL=STEEL_, SOLE=c(86, 44, 38), CORD=c(84, 66, 62))

def _(m):      # Baron Revilgaz: a white shirt under a black buttoned waistcoat, grey breeches, a blue sash with a red stone in gold
    pony(m); CH, HP = m.CH, m.HP; [m.tg(m.hp(0.19 * s, 0.0, 0.05), (0.9 * s, 0.1, 1.2), 0.22, 0.05, HEAD, flat=0.4, rings=7, bend=V((-1.0 * s, -0.4, 0.2)), bendk=1.4) for s in ()]
    for s in (1, -1):
        slab(m, [(a * s, CH.z + z) for a, z in ((0.035, -0.04), (0.17, 0.15), (0.125, 0.19), (0.09, 0.12))][::s], (m.front(0.08 * s, CH.z + 0.04) or CH).y - 0.035, (m.front(0.08 * s, CH.z + 0.04) or CH).y - 0.005, KIT, 'chest', 0.8)
        m.tg((m.front(0.02 * s, CH.z + 0.13) or CH) + V((0, -0.03, 0)), (0.8 * s, -0.1, -0.35), 0.1, 0.055, FUR, 'chest', flat=0.35, rings=4)
    f = (m.front(0, CH.z + 0.1) or CH) + V((0, -0.035, 0)); m.ball(f, (0.02, 0.014, 0.018), STRAP, 'chest', g=0.6); [m.tg(f, (0.45 * s, -0.05, -1), 0.13, 0.04, STRAP, 'chest', flat=0.35, rings=4) for s in (1, -1)]
    collar(m, FUR, 0.15, 0.06, 0.012); toggles(m, np.linspace(CH.z - 0.05, HP.z + 0.17, 4), 0.032, TRIM); [cord(m, [(m.front(x, z) or CH) + V((0, -0.018, 0)) for x in (-0.032, 0, 0.032)], 0.006, KIT, 'chest', n=5, sides=4) for z in np.linspace(CH.z - 0.05, HP.z + 0.17, 4)]
    m.belt(0.03, 0.11, SASH, th=0.045); f = (m.front(0, HP.z + 0.08) or HP) + V((0, -0.055, 0)); ring(m.bits, f, V((0, -1, 0)), 0.062, 0.03, 0.02, TRIM, 'hips', sides=16); m.ball(f, (0.066, 0.026, 0.05), FIN, 'hips', g=0.9)
    for a in (-0.85, 0.85):
        p, q = m.at(a, HP.z + 0.08)
        if p: ring(m.bits, p + q * 0.045, q, 0.028, 0.012, 0.01, TRIM, 'hips', sides=12)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.72, 1.0, 0.022, 0.024, FUR, th=0.02, sides=14); [m.ball(m.on(f'lowerarm.{x}', 0.86)[0] + V((0.02 * j * s, 0.05, 0.085)), 0.011, TRIM, f'lowerarm.{x}', g=1, seg=6, rings=4) for j in (-1, 1)]
    bigboots(m, CUFF, CORD, ((0.15, CORD), (0.45, CORD)))
def _black(b): v = cloth(b, c(42, 42, 32)); m = b.man; return mix(np.where((b.y < 0) & (b.z > m.CH.z - 0.02) & (b.ax < (b.z - m.CH.z + 0.04) * 0.75), cloth(b, c(226, 222, 210)), v * (0.7 + 0.5 * ss(m.HP.z, m.CH.z + 0.2, b.z))), cloth(b, c(72, 72, 58)), ss(0.01, 0.004, np.abs(b.ax - 0.0)) * (b.y < 0) * (b.z < m.CH.z) * 0.6)
def folded(col, k=30.0, d=0.22): return lambda b: cloth(b, col) * (1 - d + d * 1.6 * (0.5 + 0.5 * np.sin(b.z * k + 4 * np.sin(b.ax * 17 + b.y * 6))))
goblin('revilgaz', 'knight', _, (folded(c(214, 210, 196), 40), _black, booted(folded(c(140, 142, 150), 34), lambda b: np.where(b.z < 0.1, cloth(b, c(28, 26, 30)), cloth(b, c(78, 58, 72))), 0.22), None), bald=True, without=('Hair',), dye=dict(skin=((46, 74, 10), (134, 168, 34)), eyes=((110, 40, 0), (240, 130, 20))), HAIR=c(40, 40, 58), KIT=c(82, 82, 66), FUR=c(228, 224, 212), STRAP=c(26, 26, 28), TRIM=shine(214, 168, 70), SASH=c(50, 70, 82), FIN=c(222, 70, 40), CUFF=lambda b: cloth(b, c(78, 58, 72)) * (0.75 + 0.4 * (np.sin(b.z * 90) > 0.3)), CORD=c(104, 70, 72))

def fur_trim(m, bone, t, out=0.02, n=17, L=0.075, pid=FUR, way=-1): o, d, r = m.on(bone, t); ring(m.bits, o, d, r + out - 0.012, 0.06, 0.032, pid, bone, sides=13, bulge=0.014); a_ = d.orthogonal().normalized(); b_ = d.cross(a_); [m.tg(o + (a_ * math.cos(a) + b_ * math.sin(a)) * (r + out - 0.004) - d * way * 0.012, (a_ * math.cos(a) + b_ * math.sin(a)) * 0.3 + d * way * -1, L * (0.75 + 0.4 * (i * 7 % 5) / 4), 0.062, pid, bone, flat=0.45, rings=3, sides=4) for i, a in enumerate(np.linspace(0, math.tau, n + 1)[:-1])]
def _(m):      # Marin Noggenfogger: stitched red-brown furs, grey pelt at every edge, white crosses, a violet stone at the belt
    pony(m); CH, HP = m.CH, m.HP
    for s, x in SIDES:      # the shoulders: a square of hide, its fringe
        u = bh(f'upperarm.{x}'); m.shell(s, x, (0.05, 0, 0.04), (0.19, 0.2, 0.09), VEST, 0.4, 0.6, bone='chest'); m.tg(u + V((0.02 * s, 0, 0.12)), (0.7 * s, 0, 0.55), 0.14, 0.2, VEST, 'chest', flat=0.35, rings=4)
        [m.tg(u + V(((0.05 + 0.15 * math.cos(a)) * s, 0.2 * math.sin(a), 0.045 - 0.05 * math.cos(a))), (0.75 * s * math.cos(a), 0.7 * math.sin(a), -0.9), 0.12 + 0.03 * (i % 2), 0.05, FUR, 'chest', flat=0.4, rings=4, sides=5) for i, a in enumerate(np.linspace(-1.75, 1.75, 11))]
        m.cuff(f'lowerarm.{x}', 0.1, 0.8, 0.045, 0.04, VEST, th=0.025, sides=14); fur_trim(m, f'lowerarm.{x}', 0.08, 0.05, way=1); fur_trim(m, f'lowerarm.{x}', 0.86, 0.04); rings(m, f'upperarm.{x}', (0.62,), 0.012, 0.045, 0.02, FUR, 13)
        m.cuff(f'lowerleg.{x}', -0.5, 0.4, 0.045, 0.035, VEST, th=0.025, sides=14); fur_trim(m, f'lowerleg.{x}', -0.5, 0.045, way=1); fur_trim(m, f'lowerleg.{x}', 0.4, 0.035)
        for bn, t in ((f'lowerarm.{x}', 0.62), (f'lowerleg.{x}', -0.05)):      # the white crosses, on a dark band
            o, d, r = m.on(bn, t); ring(m.bits, o, d, r + 0.036, 0.075, 0.016, STRAP, bn, sides=14); a_ = d.orthogonal().normalized(); b_ = d.cross(a_)
            for a in np.linspace(0, math.tau, 8)[:-1]: q = a_ * math.cos(a) + b_ * math.sin(a); e = d.cross(q); p = o + q * (r + 0.054); [cord(m, [p + (e + d * k) * 0.022, p - (e + d * k) * 0.022], 0.006, KIT, bn, n=3, sides=4) for k in (1, -1)]
    [m.tg(m.HD + V((0.16 * math.sin(a), 0.02 - 0.14 * math.cos(a), -0.05 - 0.05 * max(0, math.cos(a)))), (0.6 * math.sin(a), -0.6 * math.cos(a), -0.8), 0.13, 0.06, FUR, 'chest', flat=0.45, rings=4, sides=5) for a in np.linspace(0.3, math.tau - 0.3, 19)]
    [cord(m, [(m.front(0.03 * s, CH.z + 0.1) or CH) + V((0, -0.03, 0)), (m.front(0.012 * s, CH.z) or CH) + V((0, -0.03, 0))], 0.007, KIT, 'chest', n=4, sides=4) for s in (1, -1)]; m.tg((m.front(0, CH.z) or CH) + V((0, -0.03, 0)), (0, -0.1, -1), 0.05, 0.026, KIT, 'chest', rings=4)
    m.belt(0.03, 0.1, SASH, th=0.045); [m.belt(z, 0.02, STRAP, th=0.056) for z in (0.06, 0.1)]; f = (m.front(0, HP.z + 0.08) or HP) + V((0, -0.055, 0)); ring(m.bits, f, V((0, -1, 0)), 0.05, 0.03, 0.018, METAL, 'hips', sides=16); m.ball(f, (0.052, 0.026, 0.052), FIN, 'hips', g=0.9); 
def stitched(col, k=8.0):      # hides sewn edge to edge, the seams dark with pale stitches
    def fn(b): d = K.cells(b.pos + 2.0, k, 5); v = cloth(b, col); return mix(mix(v, v * 0.3, ss(0.02, 0.006, d)), v * 1.35, ss(0.035, 0.02, d) * ss(0.02, 0.026, d) * (np.sin(b.pos.sum(-1, keepdims=True) * 170) > 0.1) * 0.8)
    return fn
HIDE_ = stitched(c(66, 36, 33), 4.5); PELT = c(108, 104, 92)
goblin('noggenfogger', 'knight', _, (lambda b: np.where(arm(b) < 0.75, HR3(b, c(84, 98, 104)) * (0.7 + 0.5 * (np.sin(b.ax * 70) > 0)), HIDE_(b)), lambda b: np.where(b.z > b.man.HP.z + 0.05, HIDE_(b), HR3(b, PELT)), lambda b: np.where(b.z > b.man.HP.z - 0.12, HR3(b, PELT), np.where((b.z < 0.12) & (np.abs(b.z - 0.05 + 0.2 * (b.y + 0.1)) > 0.014), cloth(b, c(72, 38, 30)), np.where(b.z < 0.12, cloth(b, c(40, 32, 34)), HIDE_(b)))), c(66, 34, 32)), bald=True, without=('Hair',), dye=dict(skin=((56, 80, 4), (172, 196, 24)), eyes=((130, 20, 10), (250, 90, 40))), HAIR=c(40, 38, 60), VEST=HIDE_, FUR=c(118, 112, 98), KIT=c(226, 222, 206), STRAP=c(40, 32, 34), SASH=c(60, 62, 70), METAL=STEEL_, FIN=((60, 20, 90), (150, 84, 190), (220, 170, 250)), SOLE=c(86, 42, 32), CORD=c(120, 96, 88))

def star(x, z, r, n=5): a = np.arctan2(x, z); q = np.hypot(x, z); e = r * (0.62 + 0.38 * np.cos(np.arccos(np.clip(np.cos(a * n / 2) ** 2 * 2 - 1, -1, 1)))); return ss(0.011, 0.005, np.abs(q - e))
def rocket(b, x, z):      # the rocket on Fuselage's tabard, stars either side, its smoke below
    ax = np.abs(x); body = ss(0.004, -0.002, ax - np.clip(0.036 * np.sqrt(np.clip((0.12 - z) / 0.09, 0, 1)), 0, 0.03)) * (z > -0.1); port = ss(0.018, 0.012, np.hypot(x, z - 0.04)); fin = ss(0.004, -0.002, ax - 0.032 - 0.5 * np.clip(-0.03 - z, 0, 0.1)) * (z < -0.03) * (z > -0.1); smoke = ss(0.03, 0.02, np.minimum(np.hypot(ax - 0.05, z + 0.14), np.hypot(ax - 0.02, z + 0.13)))
    st = np.maximum.reduce([star(ax - 0.085, z - 0.07, 0.036), star(ax - 0.1, z - 0.01, 0.02), star(ax - 0.075, z + 0.045, 0.022)]); return np.clip(np.maximum(body, np.maximum(fin, smoke * 0.8)) - 0.5 * port, 0, 1), st
def _(m):      # Rocket-Chief Fuselage: a violet tabard with a rocket among stars, full red sleeves, white breeches with a red stripe, enamelled shoulders
    pony(m); CH, HP = m.CH, m.HP; o = m.hp(0, -0.26, -0.06); ring(m.bits, o, V((0.1, -0.35, 1)).cross(V((1, 0, 0))), 0.036, 0.012, 0.012, METAL, 'head', sides=13)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); q = lambda a, y, z: u + V((a * s, y, z)); P = [(-0.02, 0.13), (0.12, 0.15), (0.24, 0.06), (0.27, -0.06)]
        for inner, pid, k in ((0, KIT, 1.0), (0.02, FUR, 1.13)):      # a plate bent over the shoulder, violet scallops in a white rim
            vs = [q(a * (0.97 if inner else 1), y * 0.2 * k * (1 - 0.18 * (i == 3)), z - inner) for i, (a, z) in enumerate(P) for y in (-1, 0, 1)]; vs = [v + V((0, 0, 0.03 * (j % 3 == 1))) for j, v in enumerate(vs)]; vs += [v - V((0, 0, 0.03)) for v in vs]; f = [(i * 3 + j, i * 3 + j + 1, i * 3 + j + 4, i * 3 + j + 3) for i in range(3) for j in range(2)]
            m.bits.add(vs, [g[::s] for g in f] + [tuple(v + 12 for v in g[::-1])[::s] for g in f] + [(0, 1, 13, 12), (1, 2, 14, 13), (9, 10, 22, 21), (10, 11, 23, 22)] + [(i * 3, i * 3 + 3, i * 3 + 15, i * 3 + 12) for i in range(3)] + [(i * 3 + 2, i * 3 + 5, i * 3 + 17, i * 3 + 14) for i in range(3)], pid, 0.7, 'chest')
        m.tg(q(-0.03, -0.1, 0.16), (-0.35 * s, -0.1, 1), 0.12, 0.09, FUR, 'chest', flat=0.35, rings=4)
        rings(m, f'upperarm.{x}', (0.62, 0.78), 0.012, 0.03, 0.018, FUR, 13); m.cuff(f'upperarm.{x}', 0.84, 1.04, 0.025, 0.05, CLOTH, th=0.02, sides=14)
        m.cuff(f'lowerarm.{x}', -0.05, 0.5, 0.045, 0.085, CLOTH, th=0.025, sides=16); m.cuff(f'lowerarm.{x}', 0.48, 0.74, 0.088, 0.045, CLOTH, th=0.025, sides=16); rings(m, f'lowerarm.{x}', (0.74,), 0.045, 0.03, 0.022, SASH, 16); m.cuff(f'lowerarm.{x}', 0.74, 1.02, 0.05, 0.12, SASH, th=0.025, sides=20, wob=lambda a, t: 1 + 0.05 * math.sin(a * 10))
    for y, L in ((-1, 0.46), (1, 0.34)): p = m.at(0 if y < 0 else math.pi, HP.z + 0.05)[0] or HP; N.panel(m.bits, [p + V((0, y * (0.03 + 0.09 * t), 0.02 - L * t)) for t in np.linspace(0, 1, 7)], 0.27, 0.022, VEST, 'hips', taper=-0.06)
    collar(m, SASH, 0.15, 0.05, 0.008); m.belt(0.05, 0.14, SASH, th=0.05); buckle(m, FUR, 0.12, 0.052, 0.045, 0.014, SASH); [m.ball(p + q * 0.062, (0.012, 0.012, 0.016), METAL, 'hips', g=1, seg=6, rings=4) for a in np.linspace(0.35, math.tau - 0.35, 15) for z in (0.085, 0.155) for p, q in (m.at(a, HP.z + z),) if p]
    bigboots(m, CUFF, SASH, ((-0.05, FUR),))
def _tab(b):
    v = cloth(b, c(54, 36, 104)) * (0.8 + 0.25 * np.sin(b.z * 26 + 3 * np.sin(b.x * 8))); m = b.man; r_, st = rocket(b, b.x / 1.7, (b.z - m.CH.z + 0.08) / 1.7); up = b.z > m.HP.z + 0.1; v = mix(v, cloth(b, c(130, 158, 226)), r_ * up); v = mix(v, cloth(b, c(160, 170, 226)), st * up); w = 0.17 + 0.03 * ss(m.SP.z, m.CH.z, b.z); return mix(v, cloth(b, c(76, 110, 172)), np.maximum(ss(0.02, 0.01, np.abs(b.ax - w)) * up, ss(0.02, 0.012, np.abs(b.ax - 0.115)) * (1 - up)))
def _stripe(b): v = folded(c(206, 196, 164), 34)(b); s = (b.ax > 0.14) & (np.abs(b.y) < 0.055); return mix(np.where(s, cloth(b, c(190, 120, 50)), v), cloth(b, c(196, 34, 24)), ss(0.016, 0.008, np.abs(b.y - 0.02 * np.sin(b.z * 90))) * s + ss(0.008, 0.003, np.abs(np.abs(b.y) - 0.04)) * s)
RED_ = c(196, 30, 28)
def _scallop(b): v = cloth(b, c(70, 60, 78)); q = 0.5 + 0.5 * np.cos(b.y * 62); return mix(v, cloth(b, c(66, 44, 200)), ss(0.25, 0.45, q) * (b.ax > bone_x('upperarm.l') + 0.03))
goblin('fuselage', 'knight', _, (folded(RED_, 0.1, 0.1), _tab, booted(_stripe, lambda b: mix(cloth(b, c(190, 182, 152)), cloth(b, c(186, 36, 26)), ss(0.05, 0.04, np.abs(b.y - 0.03)) * (b.z > 0.02)), 0.2), c(128, 118, 100)), bare=True, bald=True, without=('Hair',), dye=dict(skin=((48, 72, 10), (140, 172, 36)), eyes=((90, 20, 90), (230, 90, 220))), HAIR=c(76, 28, 34), VEST=_tab, KIT=_scallop, FUR=c(206, 200, 184), CLOTH=folded(RED_, 26, 0.18), SASH=lambda b: cloth(b, c(172, 24, 26)), METAL=shine(206, 206, 216), CUFF=lambda b: mix(cloth(b, c(190, 182, 152)), cloth(b, c(186, 36, 26)), ss(0.05, 0.04, np.abs(b.y - 0.03)) * (b.z > 0.02) * (b.ax > bone_x('foot.l') - 0.0)), CORD=c(84, 60, 56))

def _(m):      # Ricket: a cropped bodice and torn hose in slate leather, long gauntlets, bunches, an eyeglass that throws violet light
    CH, HP, hp = m.CH, m.HP, m.hp; nape(m); m.btree = trunk(m, CH.z + 0.0, HP.z + 0.02, 0.235, 0.205, SASH2, 0.84)
    for s in (1, -1):      # two bunches from behind the ears, tied
        o = hp(0.13 * s, 0.12, -0.02); d = V((0.75 * s, 0.6, 0.05)).normalized(); lathe(m, o, d, [(0, 0.04), (0.06, 0.036), (0.08, 0.045)], CORD, 'head', 10); ring(m.bits, o + d * 0.04, d, 0.038, 0.022, 0.012, SASH, 'head', sides=10); [m.tg(o + d * 0.06 + V((0.02 * math.sin(a), 0.02 * math.cos(a), 0)), d + V((0.35 * math.sin(a), 0.35 * math.cos(a), 0.1)), 0.26 + 0.05 * (i % 2), 0.09, HAIR, part=m.hair, flat=0.55, rings=7, bend=V((0, 0, -1)), bendk=1.6) for i, a in enumerate(np.linspace(0, math.tau, 6)[:-1])]
    [m.tg(hp(x, -0.12, 0.17), (dx, -0.75, -0.25), L, 0.075, HAIR, part=m.hair, flat=0.4, rings=6, bend=V((0, 0.35, -1)), bendk=0.9) for x, dx, L in ((-0.09, -0.6, 0.27), (-0.04, -0.25, 0.2), (0.03, 0.35, 0.22), (0.09, 0.75, 0.3))]
    d = V((-0.3, -1, 0.0)).normalized(); o = hp(-0.075, -0.15, 0.005); lathe(m, o, d, [(0, 0.075), (0.03, 0.08), (0.06, 0.07), (0.06, 0.052)], METAL, 'head', 14); m.ball(o + d * 0.055, (0.054, 0.02, 0.054), GLOW, 'head', d.to_track_quat('-Y', 'Z'), 0.9); [m.ball(o + d * 0.045 + V((0.075 * math.sin(a), 0, 0.075 * math.cos(a))), 0.01, CORD, 'head', g=1, seg=6, rings=4) for a in (0.8, 2.4, 4.0, 5.5)]
    N.girdle(m.bits, m.btree, CH.z - 0.13, 0.0, 0.045, 0.022, KIT, 'chest', far=0.55); cord(m, [(m.front(x, CH.z - 0.1 + z) or CH) + V((0, -0.03, 0)) for x, z in ((-0.15, 0), (-0.06, 0.0), (0, 0.035), (0.06, 0), (0.15, 0))], 0.014, KIT, 'chest', n=11, sides=5)
    for s in (1, -1): cord(m, [m.HD + V((0.13 * s, -0.02, -0.03)), (m.front(0.11 * s, CH.z + 0.08) or CH) + V((0, -0.012, 0))], 0.02, STRAP, 'chest', n=6, sides=5); cord(m, [m.HD + V((0.13 * s, 0.0, -0.03)), (m.at(math.pi - 0.4 * s, CH.z + 0.06)[0] or CH) + V((0, 0.012, 0))], 0.02, STRAP, 'chest', n=6, sides=5); p, q = m.at(1.45 * s, CH.z - 0.13); p and buckle_at(m, p + q * 0.03, CORD, 'chest')
    m.belt(0.03, 0.055, STRAP, th=0.035); f = (m.front(0, HP.z + 0.06) or HP) + V((0, -0.05, 0)); [ring(m.bits, f + V((0.024 * s, 0, 0.004)), V((0.2 * s, -1, 0)), 0.02, 0.012, 0.009, METAL, 'hips', sides=10) for s in (1, -1)]; m.ball(f, (0.02, 0.012, 0.03), METAL, 'hips', g=1)
    for s, x in SIDES:
        rings(m, f'upperarm.{x}', (0.68,), 0.008, 0.1, 0.018, LEATHER if s < 0 else KIT, 13); rings(m, f'upperarm.{x}', (0.6, 0.76), 0.014, 0.018, 0.014, KIT, 13); m.cuff(f'lowerarm.{x}', 0.18, 1.0, 0.045, 0.024, KIT, th=0.022, sides=14); m.cuff(f'lowerarm.{x}', 0.12, 0.26, 0.055, 0.05, STRAP, th=0.02, sides=14); rings(m, f'lowerarm.{x}', (0.62,), 0.036, 0.05, 0.016, CORD, 14); [m.ball(m.on(f'lowerarm.{x}', t)[0] + V((0, -0.03, 0.115)), 0.012, METAL, f'lowerarm.{x}', g=1, seg=6, rings=4) for t in (0.3, 0.45)]
        o, dd, r = m.on(f'upperleg.{x}', 0.12); rings(m, f'upperleg.{x}', (0.86,), 0.012, 0.03, 0.016, CORD, 13); cord(m, [HP + V((0.17 * s, -0.1, 0.02)), HP + V((0.21 * s, -0.07, -0.12))], 0.011, CORD, 'hips', n=4, sides=4)
        m.cuff(f'lowerleg.{x}', -0.35, 0.6, 0.05, 0.03, KIT, th=0.025, sides=14); m.cuff(f'lowerleg.{x}', -0.45, -0.12, 0.07, 0.05, STRAP, th=0.022, sides=14); rings(m, f'lowerleg.{x}', (0.15, 0.4), 0.036, 0.03, 0.02, STRAP, 14)
def buckle_at(m, p, pid, bone): ring(m.bits, p, V((p.x, p.y, 0)).normalized(), 0.024, 0.014, 0.01, pid, bone, sides=4)
SLATE = c(62, 68, 78)
def _bod(b): m = b.man; s = cloth(b, SLATE) * 0.62; bk = cloth(b, SLATE); top = np.where(b.y < 0, s, bk); v = np.where(b.z > m.CH.z - 0.12, top, flesh(b)); v = np.where((b.z > m.CH.z + 0.1 - 0.0) & (b.y < 0) & (b.ax < 0.09), flesh(b), v); v = np.where((b.y > 0.03) & (b.z > m.SP.z + 0.02), bk, v); return np.where(b.z < m.HP.z + 0.06, cloth(b, SLATE) * 0.8, v)
def _hose(b): m = b.man; h = cloth(b, SLATE); n = b.noise(9.0, 2, 4); tear = ss(0.56, 0.6, n + 0.12 * np.sin(b.z * 60)) * (b.z < m.HP.z - 0.14) * (b.z > 0.2) * (b.front > -0.2); v = mix(h, flesh(b) * 0.9, tear); thigh = (np.abs(b.z - (m.HP.z - 0.03 + 0.5 * (b.ax - 0.1))) < 0.03) & (b.ax > 0.05); return np.where(thigh, flesh(b), v)
RSOLE = lambda b: np.where(b.y < bh('foot.l').y - 0.17, cloth(b, c(92, 56, 34)), cloth(b, c(116, 66, 32)))
goblin('ricket', 'mage', _, (None, _bod, booted(_hose, RSOLE, 0.13), c(66, 68, 76)), topknot=False, flat=True, bare=True, dye=dict(skin=((56, 78, 4), (174, 194, 40)), hair=((32, 10, 10), (96, 34, 28)), eyes=((90, 20, 90), (230, 90, 220))), glow=(GLOW,), HAIR=c(56, 21, 20), SASH2=_bod, KIT=c(66, 72, 82), STRAP=c(40, 43, 50), LEATHER=c(110, 58, 34), CORD=c(150, 80, 44), SASH=c(150, 140, 130), METAL=shine(180, 186, 196), GLOW=((190, 20, 200), (250, 90, 250), (255, 210, 255)), SOLE=lambda b: np.where(b.y < bh('foot.l').y - 0.12, cloth(b, c(66, 70, 78)), cloth(b, c(134, 76, 36))))

def _(m):      # Umi Rumplesnicker: a dark brown gown worked in bronze round a red panel, white bell sleeves, a gold chain belt, her hair in a knot
    CH, HP, hp = m.CH, m.HP, m.hp; nape(m)
    [m.ball(hp(0.2 * s, -0.01, -0.07), (0.028, 0.028, 0.028), STRAP, 'head', g=1) for s in (1, -1)]
    gown_(m, 0.045, 0.43, w=0.03, r0=0.26)
    m.belt(0.05, 0.065, TRIM, th=0.03); [ring(m.bits, p + q * 0.045, q, 0.028, 0.02, 0.013, TRIM, 'hips', sides=8) for a in np.linspace(-1.35, 1.35, 9) for p, q in (m.at(a, HP.z + 0.08),) if p]; f = (m.front(0, HP.z + 0.07) or HP) + V((0, -0.055, 0)); ring(m.bits, f, V((0, -1, 0)), 0.04, 0.024, 0.018, TRIM, 'hips', sides=4); [cord(m, [f + V((0.13 * s, 0.03, -0.02)), f + V((0.06 * s, -0.005, -0.07)), f + V((0, -0.01, -0.095))], 0.014, TRIM, 'hips', n=7, sides=5) for s in (1, -1)]
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', -0.02, 0.98, 0.028, 0.12, CUFF, th=0.025, sides=18); rings(m, f'lowerarm.{x}', (0.95,), 0.112, 0.035, 0.026, FUR, 18)
    collar(m, FUR, 0.14, 0.035, 0.01); shoes(m, SOLE, 0.95)
BRNZ = (180, 116, 44)
def _worked(b, front=True):
    m = b.man; v = cloth(b, c(62, 34, 24)); g = MT(b, *shine(*BRNZ)); up = b.z > m.HP.z + 0.06; w = np.where(up, 0.045 + 0.06 * ss(m.HP.z + 0.1, m.CH.z + 0.1, b.z), 0.06 + 0.05 * ss(m.HP.z, 0.1, b.z)); r_ = cloth(b, c(142, 28, 20)) * (0.75 + 0.35 * np.sin(b.z * 21)); fr = (b.y < 0) | up
    v = np.where((b.ax < w) & fr, r_, v); q = np.maximum(ss(0.011, 0.006, np.abs(b.ax - w)), ss(0.009, 0.005, np.abs(b.ax - w - 0.035))) * fr
    z = b.z - m.SP.z; scr = ss(0.011, 0.006, np.abs(np.abs(b.ax - w - 0.09) - 0.035 * np.cos(z * 26))) * up * (b.ax < 0.24) * (b.z < m.CH.z + 0.12); q = np.maximum(q, scr * fr)
    low = b.z < 0.3; a = np.abs(np.arctan2(b.x, -b.y)); e = 0.1 + 0.075 * (0.5 - 0.5 * np.cos(a * 2)); band = ss(0.012, 0.007, np.abs(b.z - e)) + ss(0.011, 0.006, np.abs(b.z - e - 0.035)); v = np.where(low & (b.z < e) & (b.ax > w + 0.03), cloth(b, c(128, 52, 22)), v); q = np.maximum(q, np.clip(band, 0, 1) * low * (b.ax > w)); q = np.maximum(q, ss(0.013, 0.008, np.abs(b.z - 0.06))); return mix(v, g, np.clip(q, 0, 1))
goblin('umi', 'mage', _, (lambda b: cloth(b, c(218, 214, 208)), _worked, c(60, 38, 28), None), bare=True, nose=2.3, dye=dict(skin=((58, 82, 2), (170, 200, 24)), hair=((30, 9, 14), (92, 32, 36)), eyes=((90, 20, 90), (230, 90, 220))), HAIR=c(82, 28, 34), CLOTH=_worked, CUFF=lambda b: mix(cloth(b, c(134, 122, 108)) * (0.85 + 0.2 * np.sin(b.ax * 70)), cloth(b, c(170, 124, 72)), ss(0.012, 0.006, np.abs(np.abs(b.ax - bone_x('lowerarm.l') - 0.13) - 0.025))), FUR=c(206, 196, 180), STRAP=c(74, 60, 58), CORD=c(110, 70, 50), TRIM=shine(226, 170, 60), SOLE=c(60, 38, 28))

def _(m):      # Pamela Redpath, a child: a pinafore with a sunflower worked on it over a white blouse, a rope for a belt, two red bunches, barefoot
    import bmesh; CH, HP, HD, hp = m.CH, m.HP, m.HD, m.hp
    for v in m.body.data.vertices:      # (the mage's pouches gone from her)
        if 0.36 < v.co.z < 0.86 and v.co.y < -0.1 and abs(v.co.x) < 0.27: v.co.y = -0.2 * math.sqrt(max(0.1, 1 - (v.co.x / 0.31) ** 2))
    m.body.data.update(); rebuild(m); bm = bmesh.new(); bm.from_mesh(m.headm.data); u = bm.loops.layers.uv['orig']; bmesh.ops.delete(bm, geom=[f for f in bm.faces if (int((1 - sum(l[u].uv.y for l in f.loops) / len(f.loops)) * 4), int(sum(l[u].uv.x for l in f.loops) / len(f.loops) * 8)) == (1, 1)], context='FACES'); bm.to_mesh(m.headm.data); bm.free()
    for v in m.headm.data.vertices:
        q = (v.co - m.HC) / m.hs
        if q.y > 0.12 and q.z < 0.1 and abs(q.x) < 0.09 or q.y > 0.17 and q.z < 0.1: q.y, q.x = 0.09, q.x * 0.5; v.co = m.HC + q * m.hs      # (the knot at the mage's nape)
    m.ball(hp(0, 0.045, 0.045), (0.168 * m.hs, 0.172 * m.hs, 0.17 * m.hs), HAIR, 'head', g=0.4, seg=20, rings=12)
    for s in (1, -1):
        o = hp(0.142 * s, 0.09, 0.0); d = V((0.7 * s, 0.55, -0.2)).normalized(); lathe(m, o, d, [(0, 0.045), (0.045, 0.03), (0.07, 0.04)], HAIR, 'head', 10); ring(m.bits, o + d * 0.045, d, 0.03, 0.022, 0.012, SASH, 'head', sides=10)
        for i in range(6): a = i * math.tau / 6; L = 0.2 + 0.04 * (i % 3); m.tg(o + d * 0.055 + V((0.014 * math.sin(a), 0.02 * math.cos(a), 0)), d * 0.35 + V((0.16 * math.sin(a), 0.34 * math.cos(a), -0.55)), L, 0.03, HAIR, part=m.hair, rings=7, bend=V((0, 0, -1)), bendk=1.7, profile=lambda t: 1 if t < 0.8 else 1 - 2.5 * (t - 0.8))
    for s, x in SIDES:      # puffed sleeves, gathered, a frill at the elbow; braces over the shoulders
        u, e = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'); d = (e - u).normalized(); r = m.on(f'upperarm.{x}', 0.5)[2]; K.lathe(m.bits, u - d * 0.01, d, [(0, r * 0.8), (0.03, r + 0.035), (0.09, r + 0.055), (0.15, r + 0.04), (0.185, r + 0.016), (0.195, r + 0.016), (0.235, r + 0.036), (0.232, r * 0.85), (0.19, r * 0.8)], VEST, f'upperarm.{x}', sides=18, wob=lambda a, t: 1 + 0.035 * math.cos(a * 9))
        f = lambda px, z, o=0.012: (m.front(px * s, z) or V((px * s, CH.y - 0.14, z))) + V((0, -o, 0)); top = HD + V((0.125 * s, 0.01, -0.02)); bk = m.at(math.pi - 0.42 * s, CH.z + 0.05)[0] or CH
        cord(m, [HD + V((0.075 * s, -0.095, -0.03)), f(0.035, CH.z + 0.1), f(0.004, CH.z + 0.055)], 0.013, VEST, 'chest', n=8, sides=5); m.tg(f(0.0, CH.z + 0.05, 0.02), (0.9 * s, -0.2, 0.55), 0.05, 0.02, SASH2, 'chest', flat=0.5, rings=4); m.tg(f(0.0, CH.z + 0.05, 0.02), (0.6 * s, -0.2, -0.9), 0.055, 0.016, SASH2, 'chest', flat=0.5, rings=4)
        f_ = bh(f'foot.{x}'); [m.ball((f_.x + (k - 2) * 0.026, f_.y - 0.215 + 0.008 * abs(k - 2 + s), 0.026), (0.017, 0.024, 0.02), LEGS, f'toes.{x}', g=0.6, seg=7, rings=5) for k in range(5)]
    trunk(m, CH.z + 0.03, HP.z + 0.08, 0.235, 0.205, KIT); nape(m, 0.1)
    for (s, x), leg in zip(SIDES, m.legs):      # her ankles, smooth over the tops of the mage's shoes
        P = [v.co for v in leg.data.vertices if 0.16 < v.co.z < 0.27]; cx, cy = ((max(q[i] for q in P) + min(q[i] for q in P)) / 2 for i in (0, 1))
        for v in leg.data.vertices: t = 1 - 0.4 * float(K.ss(0.15, 0.2, v.co.z)); v.co.x, v.co.y = cx + (v.co.x - cx) * t, cy + (v.co.y - cy) * t      # (kept within the skirt)
        leg.data.update(); k = 0.094; K.lathe(m.bits, V((cx, cy, 0.09)), V((0, 0, 1)), [(0, k * 0.8), (0.03, k), (0.08, k), (0.11, k * 0.6)], LEGS, f'lowerleg.{x}', sides=14)
    m.btree = K.surface([m.body])
    belt_ = [V((math.sin(a) * 0.246, -math.cos(a) * 0.216, HP.z + 0.13)) for a in np.linspace(0, math.tau, 25)]; cord(m, belt_, 0.019, CORD, 'hips', n=49, sides=5); f = V((0, -0.233, HP.z + 0.13)); m.ball(f, (0.028, 0.02, 0.022), CORD, 'hips', g=0.8); [cord(m, [f, f + V((0.045 * s, -0.022, -0.035)), f + V((0.05 * s, -0.03, -0.09)), f + V((0.028 * s, -0.035, -0.14))], 0.014, CORD, 'hips', n=9, sides=5) for s in (1, -1)]
    m.skirt(HP.z + 0.13, 0.165, 0.238, 0.27, CLOTH, folds=9, wave=0.03, legs=0.8, rows=8, n=32, y0=HP.y)
def petals(x, z, x0, z0, n, r0, r1, turn=0.0): dx, dz = x - x0, z - z0; r = np.hypot(dx, dz); a = np.arctan2(dx, dz) + turn; return r < r0 + (r1 - r0) * np.abs(np.cos(a * n / 2)) ** 0.8, r
def _pina(b):      # the pinafore's breast: a scooped neck on the blouse, the sunflower, small flowers pale above and blue below
    m = b.man; x, z = b.x, b.z - m.CH.z; f = b.y < 0; br = cloth(b, c(104, 64, 34)); br = mix(br, cloth(b, c(122, 80, 42)), ss(0.16, 0.04, b.ax) * f * 0.7); wh = cloth(b, c(196, 188, 180))
    P, r = petals(x, z, 0, -0.06, 8, 0.034, 0.102); br = np.where(P & f, mix(cloth(b, c(150, 100, 14)), cloth(b, c(206, 156, 30)), ss(0.02, 0.07, r)), br); br = np.where((r < 0.033) & f, cloth(b, c(70, 32, 14)), br)
    for s in (1, -1):
        P, r = petals(x, z, 0.115 * s, 0.015, 7, 0.012, 0.042); br = np.where(P & f, cloth(b, c(190, 164, 104)), br); br = np.where((r < 0.01) & f, cloth(b, c(150, 90, 40)), br); P, r = petals(x, z, 0.115 * s, -0.16, 7, 0.012, 0.044); br = np.where(P & f, cloth(b, c(70, 74, 104)), br); br = np.where((r < 0.011) & f, cloth(b, c(150, 74, 40)), br)
    edge = z - (0.03 + 5.5 * np.clip(b.ax - 0.03, 0, 1) ** 2) if True else z; top = np.where(f, edge, z - 0.17); v = np.where((top > 0) & (b.ax < 0.17), wh, br); v = mix(v, br * 0.5, ss(0.014, 0.007, np.abs(top)) * (b.ax < 0.17)); return np.where(f & (b.ax < 0.05 - 0.0 * z + 0.45 * np.clip(z - 0.06, 0, 1) - 0.03) & (z > 0.055), flesh(b), v)
def _pskirt(b):      # its skirt: darker at the sides and hem, a patch stitched on either knee
    m = b.man; v = mix(cloth(b, c(82, 44, 30)), cloth(b, c(112, 70, 38)), ss(0.24, 0.05, b.ax) * (b.y < 0.1)); v = v * (0.8 + 0.28 * (0.5 + 0.5 * np.cos(np.arctan2(b.x, -b.y) * 18))); z0 = 0.34
    dx, dz = b.ax - 0.155, (b.z - z0); r = np.hypot(dx, dz * 0.85) * (1 + 0.1 * np.cos(np.arctan2(dx, dz) * 5)); f = b.y < 0; v = np.where((r < 0.062) & f, cloth(b, c(126, 66, 48)), v); a = np.arctan2(dx, dz); v = np.where((np.abs(r - 0.064) < 0.014) & f, np.where(np.sin(a * 13) > 0.25, rgb(170, 128, 100) * b.occ, v * 0.55), v)
    return mix(v, v * 0.5, ss(0.012, 0.006, np.abs(b.z - 0.2)))
def _rope(b): return HR3(b, ((60, 48, 38), (128, 112, 92), (180, 164, 142))) * (0.62 + 0.5 * (np.sin(np.arctan2(b.x, -b.y) * 44 + b.z * 90) > 0))
SASH2 = 80; NAMES['SASH2'] = SASH2
_tan = lambda b: flesh(b) * np.array((0.74, 0.7, 0.68), np.float32)
cman('pamela', 'human', 'mage', _, (lambda b: np.where(b.ax < bone_x('upperarm.l') + 0.19, cloth(b, c(200, 194, 188)), _tan(b)), _pina, _tan, _tan), bare=True, hairs=(118, 46, 16), skin=(176, 108, 74), light=(0.35, 0.8, 0.5), HAIR=c(118, 46, 16), STRAP=c(84, 30, 12), VEST=c(200, 194, 188), SASH=c(170, 164, 158), SASH2=c(38, 52, 110), CORD=_rope, KIT=_pina, CLOTH=_pskirt); FORMS['zp_pamela'] = FORMS.pop('folk_pamela_human')

# ---- The others: each on the function that made his kind, dressed as he is ----
BASKET, SKULLS, TABARD, WRAPS, GEMS, RUST = 74, 75, 76, 77, 78, 79
def ours(f): FORMS[f'zp_{f.__name__}'] = f; return f
def form_(): return D.FORM
def shed(part, drop):      # out of a Part whatever drop(paint, bone, middle) says goes, a loose piece's faces at a time
    F = [f for f in part.faces if not drop(part.pid[f[0]], part.bone[f[0]], sum((V(part.verts[i]) for i in f), V((0, 0, 0))) / len(f))]; used = sorted({i for f in F for i in f}); at = {i: k for k, i in enumerate(used)}; part.faces = [tuple(at[i] for i in f) for f in F]
    for a in ('verts', 'pid', 'g', 'bone'): L = getattr(part, a); setattr(part, a, [L[i] for i in used])
def vary(module, make, dress, painter, drop=None, glow=(), strength=0.6, own=None):      # the kind's own function run whole, stopped as it comes to be painted: some of it shed, his own things added, his own colours
    import importlib, outkit
    M = importlib.import_module(module); K0 = own or outkit.Man; old = K0.paint
    def hook(m, *a, **q):
        K0.paint = old
        for p in (m.bits, getattr(m, 'hair', None)):
            if p and drop: shed(p, drop(M, m))
        dress(M, m); g = [getattr(M, k) if isinstance(k, str) else k for k in glow]
        if own: m.form = form_(); old(m, lambda b: painter(M, m, b), glow=g, strength=strength)
        else: old(m, form_(), lambda b: painter(M, m, b), glow=g, strength=strength)
    done = []; fin = N.finish      # (one on a rig of its own keys its clips after it's painted: its file waits for them)
    if own: N.finish = lambda *a, **k: done.append((a, k))
    K0.paint = hook
    try: make(M)
    finally: K0.paint = old; N.finish = fin
    [fin(*a, **k) for a, k in done]
def skull(m, c, r, bone, d=(0, -1, 0), pid=SKULLS):
    from naxxfolk import skullat
    skullat(m, c, r, bone, pid, d)
def basket(m, c, r, h, tilt=0.35, bone='chest', pole=True):      # a great basket of skulls, woven of twigs, hung at his back; a pole through it with one more hung from it
    ax = V((0, tilt, 1)).normalized(); c = V(c); K.lathe(m.bits, c, ax, [(0, 0.0), (0, r * 0.55), (h * 0.3, r * 0.85), (h * 0.7, r * 1.02), (h, r * 0.95), (h * 0.9, r * 0.8), (h * 0.85, 0.0)], BASKET, bone, sides=11)
    u, w = ax.orthogonal().normalized(), None; w = ax.cross(u); at = lambda a, z, q=1.0: c + ax * z + (u * math.cos(a) + w * math.sin(a)) * r * q
    for i in range(9): a = i * math.tau / 9; cord(m, [at(a, h * 0.05, 0.62), at(a + 0.45, h * 0.5, 1.0), at(a + 0.8, h * 0.98, 1.0)], 0.02, BASKET, bone, n=6, sides=4); cord(m, [at(a, h * 0.1, 0.7), at(a - 0.45, h * 0.55, 1.02), at(a - 0.7, h * 0.98, 1.0)], 0.018, BASKET, bone, n=6, sides=4)
    for i in range(7): a = i * math.tau / 7 + 0.3; m.tg(at(a, h * 0.92, 1.0), ax + (at(a, 0) - c).normalized() * 0.5, h * (0.3 + 0.12 * (i % 2)), 0.032, BASKET, bone, rings=4, sides=5)
    skull(m, c + ax * h * 0.98, r * 0.42, bone, (0, 1, 0.1)); [skull(m, at(a, h * 0.92, 0.55), r * 0.33, bone, (at(a, 0) - c)) for a in np.linspace(0, math.tau, 6)[:-1]]; [skull(m, at(a, h * 0.5, 0.94), r * 0.26, bone, (at(a, 0) - c)) for a in np.linspace(0.6, math.tau + 0.6, 7)[:-1] if (at(a, 0) - c).y > -0.1 * r]
    if pole: x = V((-r * 0.95, -0.02, 0)); cord(m, [c + x + V((0.06, 0, -0.1)), c + x + ax * h * 0.8, c + x + V((-0.05, 0, 0)) + ax * h * 1.7], 0.035, BASKET, bone, n=6, sides=6); m.tg(c + x + V((-0.05, 0, 0)) + ax * h * 1.68, ax, 0.12, 0.09, BASKET, bone, rings=4, sides=5); q = c + x + V((-0.05, -0.1, -0.1)) + ax * h * 1.45; cord(m, [c + x + V((-0.04, 0, 0)) + ax * h * 1.55, q], 0.012, BASKET, bone, n=3, sides=4); skull(m, q - V((0, 0, 0.06)), 0.085, bone, (-0.3, -1, 0))
def weave(b, d, l): q = np.sin((b.x + b.z) * 60) * np.sin((b.x - b.z) * 60); return mix(C3(b, ramp(d, l), 6.0) * 0.7, rgb(*l) * b.occ, ss(0.2, 0.6, np.abs(q)))
def ramp(d, l): return (d, tuple((a + c_) // 2 for a, c_ in zip(d, l)), l)
OLDBONE = ((66, 46, 30), (150, 120, 88), (214, 190, 156)); PALEBONE = ((150, 124, 104), (222, 204, 184), (252, 244, 232))

@ours
def akama():      # Akama as he stands in Shadowmoon: grey, hooded, one great skull of a shoulder, a sun of copper on his belly, his skulls in a basket at his back
    from kinds import stand
    m = stand('broken', 'Akama'); tg, HP, SP, CH, HD = m.tg, m.HP, m.SP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.15, 0.92, 1.1, 1.05); hb(0, -0.08, -0.05, 0.11, 0.95, 1.0, 1.0); hb(0, -0.13, -0.09, 0.085, 1.05, 1.0, 0.75); hb(0, -0.17, 0.0, 0.03, 1, 1, 1.7)
        for s in (1, -1): hb(0.065 * s, -0.14, 0.055, 0.042, 1.5, 0.9, 0.6, rot=rot((0, 1, 0), 0.25 * s)); hb(0.065 * s, -0.185, 0.02, 0.032, neg=True, stiff=3)
        hb(0, -0.215, -0.095, 0.045, 1.5, 1.0, 0.55, neg=True, stiff=4)
    m.head((0, -0.14, 0.13), sculpt, 1.12); hp = m.hp; m.eyes(0.066, 0.02, (0.032, 0.014, 0.016), -0.25); m.ball(hp(0, -0.155, -0.095), (0.075, 0.05, 0.035), MOUTH, 'head', g=0)
    [tg(hp(x, -0.2 + 1.6 * x * x, -0.07 if up else -0.12), (0.4 * x, -0.25, -1 if up else 1), L, 0.017, BONE, 'head', rings=4, sides=5) for up, X in ((1, (-0.062, -0.036, -0.012, 0.012, 0.036, 0.062)), (0, (-0.055, -0.03, 0, 0.03, 0.055))) for x in X for L in (0.05 if abs(x) < 0.05 else 0.075,)]
    # the hood: close over the skull, open at the face, a gold-worked band on its brow; its cape on his shoulders
    vs, gs, fs = [], [], []; n = 15; Z = ((-0.2, 0.19), (-0.1, 0.19), (0.0, 0.186), (0.09, 0.178), (0.165, 0.135), (0.215, 0.05))
    for k in (1.0, 0.9):
        for i, (z, r_) in enumerate(Z):
            o = 0.62 * (1 - 0.38 * max(0, i - 2))
            for j in range(n): a = o + (math.tau - 2 * o) * j / (n - 1); vs.append(hp(math.sin(a) * r_ * k, 0.0 - math.cos(a) * r_ * k * 1.16 - (0.03 if i > 3 else 0), z * (1 if k == 1 else 0.96))); gs.append(0.5)
    q = n * 6; fs = [f for i in range(5) for j in range(n - 1) for a, b_ in ((i * n + j, (i + 1) * n + j),) for f in ((a, a + 1, b_ + 1, b_), (q + a, q + b_, q + b_ + 1, q + a + 1))] + [(i * n + j, (i + 1) * n + j, q + (i + 1) * n + j, q + i * n + j) for i in range(5) for j in (0, n - 1)] + [(75 + j, 76 + j, q + 76 + j, q + 75 + j) for j in range(n - 1)]
    m.bits.add(vs, fs, CLOTH, gs, 'head'); tg(hp(0, 0.16, 0.17), (0, 1, 0.1), 0.16, 0.13, CLOTH, 'head', flat=0.5, rings=4); [cord(m, [hp(math.sin(a) * 0.184, -math.cos(a) * 0.218, 0.085 + 0.012 * math.cos(a)) for a in np.linspace(-1.2, 1.2, 9)], 0.02, TRIM, 'head', n=13, sides=5)]
    [tg(hp(0.16 * s, 0.02, 0.05), (1 * s, 0.35, 0.55), 0.17, 0.06, BONE, 'head', flat=0.5, rings=5) for s in (1, -1)]
    lathe(m, HD + V((0, -0.03, -0.12)), (0, -0.35, 1), [(0, 0.38), (0.06, 0.37), (0.17, 0.25), (0.24, 0.19), (0.2, 0.14)], CLOTH, 'chest', 18); tg((m.front(0, CH.z + 0.12) or CH) + V((0, -0.01, 0.06)), (0, -0.05, -1), 0.24, 0.3, CLOTH, 'chest', flat=0.2, rings=5)
    for x, y, L, bend in ((0.035, -0.17, 0.3, 0.1), (0.13, -0.09, 0.6, 0.35), (-0.035, -0.17, 0.3, -0.1), (-0.13, -0.09, 0.6, -0.35)):      # the feelers of his beard, banded
        o = hp(x, y, -0.13); tg(o, (bend, -0.3, -1), L, 0.034, HEAD, bend=V((-bend * 0.6, -0.15, 0)), bendk=0.6, rings=9, profile=lambda t: 1 - 0.65 * t); [ring(m.bits, o + V((bend * t * L * 0.8, -0.3 * t * L, -t * L * 0.93)), V((bend, -0.3, -1)), 0.032, 0.03, 0.012, GEMS, 'head', sides=8) for t in ((0.25, 0.62) if L > 0.4 else (0.35,))]
    # the shoulder: a pointed plate like a roof, a skull and two horns standing out of it
    u = bh('upperarm.l'); w = lambda a, y, z: u + V((a, y, z)); A = [w(-0.12, 0.0, 0.36), w(-0.1, -0.36, 0.0), w(-0.1, 0.38, 0.02), w(0.3, -0.33, -0.2), w(0.34, 0.34, -0.18), w(0.2, 0, 0.22), w(0.42, 0, -0.16)]
    vs = A + [p - V((0.035, 0, 0.045)) for p in A]; fs = [(0, 1, 5), (1, 3, 5), (3, 6, 5), (6, 4, 5), (4, 2, 5), (2, 0, 5)]; m.bits.add(vs, fs + [tuple(i + 7 for i in f[::-1]) for f in fs], PLATE, 0.6, 'chest'); E = (0, 1, 3, 6, 4, 2, 0); [cord(m, [A[E[i]], A[E[i]].lerp(A[E[i + 1]], 0.5), A[E[i + 1]]], 0.034, TRIM, 'chest', n=5, sides=5) for i in range(6)]
    skull(m, w(0.4, 0, 0.12), 0.165, 'chest', (1, 0, 0.1), VEST); [tg(w(0.2, 0.17 * j, 0.06), (0.8, 0.75 * j, 0.55), 0.4, 0.16, PLATE, 'chest', rings=6, sides=6, bend=V((0.2, 0, 1)), bendk=0.4) for j in (-1, 1)]
    for s, x in SIDES:
        [rings(m, f'upperarm.{x}', (t,), 0.012, 0.09, 0.022, WRAPS, 13) for t in (0.5, 0.68, 0.86)]; m.cuff(f'lowerarm.{x}', 0.28, 0.98, 0.05, 0.1, PLATE, th=0.04, sides=12); rings(m, f'lowerarm.{x}', (0.3,), 0.055, 0.05, 0.025, TRIM); rings(m, f'lowerarm.{x}', (0.95,), 0.095, 0.05, 0.025, TRIM); c_, d, r_ = m.on(f'lowerarm.{x}', 0.5)
        for a, t, L in ((0.9, 0.35, 0.22), (1.6, 0.62, 0.26), (2.3, 0.85, 0.22)): c_, d, r_ = m.on(f'lowerarm.{x}', t); tg(c_ + V((0, r_ * math.sin(a) * 0.9, r_ * math.cos(a) * -0.6 + 0.02)), (-0.35 * s, 1, 0.45), L, 0.1, PLATE, f'lowerarm.{x}', rings=5)
        c_, d, r_ = m.on(f'lowerarm.{x}', 0.05); tg(c_ + V((0, r_ * 0.7, 0)), (0, 1, 0.35), 0.2, 0.07, HEAD, f'lowerarm.{x}', rings=5)
        m.cuff(f'lowerleg.{x}', 0.05, 0.8, 0.045, 0.035, PLATE, th=0.03, sides=12); rings(m, f'lowerleg.{x}', (0.08, 0.76), 0.045, 0.05, 0.02, TRIM); c_, d, r_ = m.on(f'lowerleg.{x}', 0.1); tg(c_ + V((0, -r_ - 0.02, -0.05)), (0, -0.2, 1), 0.24, 0.12, PLATE, f'lowerleg.{x}', flat=0.4, rings=4)
    m.claws(0.15, 0.05, 3, 0.1); m.toeclaws(0.1, 0.05, 2)
    m.belt(0.1, 0.13, PLATE, th=0.05); [m.belt(z, 0.03, TRIM, th=0.062) for z in (0.09, 0.21)]; m.skirt(HP.z + 0.12, HP.z - 0.34, 0.33, 0.44, CLOTH, wave=0.05, folds=7, legs=0.85, rows=5); f = (m.front(0, HP.z + 0.12) or HP) + V((0, -0.1, 0)); N.panel(m.bits, [f + V((0, -0.06 - 0.17 * t, -0.1 - 0.5 * t)) for t in np.linspace(0, 1, 6)], 0.21, 0.02, RUST, 'hips', taper=0.9); [N.panel(m.bits, [f + V((0.22 * s + 0.09 * s * t, 0.0 - 0.06 * t, -0.02 - 0.24 * t)) for t in np.linspace(0, 1, 4)], 0.08, 0.016, RUST, 'hips', taper=0.1) for s in (1, -1)]
    o = f + V((0, -0.02, 0.16)); d = V((0, -1, -0.12)); lathe(m, o, d, [(0, 0.0), (0, 0.25), (0.04, 0.26), (0.05, 0.2), (0.035, 0.18), (0.035, 0.1), (0.055, 0.09), (0.06, 0.0)], PLATE, 'spine', 14); ring(m.bits, o + d * 0.045, d, 0.15, 0.02, 0.012, GEMS, 'spine', sides=16); m.ball(o + d * 0.06, (0.045, 0.02, 0.06), TRIM, 'spine', g=1); [m.ball(o + d * 0.03 + V((0.23 * math.sin(a), 0, 0.23 * math.cos(a))), (0.045, 0.03, 0.045), TRIM, 'spine', g=0.8, seg=6, rings=4) for a in np.linspace(0, math.tau, 9)[:-1]]; skull(m, o + V((0, -0.07, 0.27)), 0.1, 'spine'); [skull(m, o + V((0.12 * s, -0.03, 0.31)), 0.06, 'spine') for s in (1, -1)]
    b_ = m.at(math.pi, CH.z + 0.02)[0] or CH; basket(m, b_ + V((0.02, 0.18, -0.12)), 0.25, 0.42); [cord(m, [HD + V((0.16 * s, -0.12, -0.1)), (m.front(0.16 * s, CH.z) or CH) + V((0, -0.03, 0)), (m.at(math.pi - 0.9 * s, SP.z + 0.1)[0] or CH)], 0.018, STRAP, 'chest', n=9, sides=4) for s in (1, -1)]
    for x, L in ((-0.17, 0.75), (0.0, 0.95), (0.17, 0.85)):      # the three long feelers down his back
        o = b_ + V((x, 0.12, -0.16)); tg(o, (0.25 * x, 0.55, -1), L, 0.055, HEAD, 'chest', rings=10, bend=V((0, 0.5, -0.2)), bendk=0.6, profile=lambda t: 1 - 0.75 * t); [ring(m.bits, o + V((0.25 * x, 0.6, -0.94)) * L * t * 0.93, V((0.25 * x, 0.6, -1)), 0.05 * (1 - 0.5 * t), 0.05, 0.014, GEMS, 'chest', sides=8) for t in (0.08, 0.42)]
    def paint(b):
        sk = C3(b, ((54, 50, 58), (118, 112, 118), (170, 164, 164)), 4.0); sk = mix(sk, rgb(92, 66, 96) * b.occ, ss(0.5, 0.7, b.noise(3.0, 2, 3)) * 0.5); hands = ss(bh('hand.l').x + 0.12, bh('hand.l').x + 0.2, b.ax); body = mix(sk, C3(b, ((16, 14, 14), (38, 34, 30), (66, 58, 50))), (b.ax > bh('lowerarm.l').x + 0.1) * (1 - hands)); lg = np.where(b.z < 0.3, sk * 0.75, C3(b, ((14, 14, 16), (34, 34, 38), (60, 60, 64)), 3.0))
        cu = MT(b, (50, 23, 12), (156, 90, 46)); scr = ss(0.12, 0.04, np.abs(np.sin(b.x * 15 + 2.4 * np.sin(b.z * 17)) * np.cos(b.y * 15 + 2 * np.sin(b.z * 13)))); cu = mix(cu, cu * 0.45, scr * 0.6); bl = C3(b, ((14, 14, 16), (40, 40, 42), (72, 70, 70)), 3.0); hem = ss(m.HP.z - 0.2, m.HP.z - 0.22, b.z); rust = C3(b, ((38, 22, 17), (78, 46, 36), (118, 76, 56)), 5.0) * (0.75 + 0.35 * (np.abs(np.sin(b.z * 16 + 6 * b.ax)) > 0.12)); hd = mix(sk, rgb(150, 126, 158) * b.occ, ss(-0.02, -0.1, (b.z - m.HC.z) / 1.12) * 0.5)
        ro = hp(0, 0, 0); fl = ss(0.06, 0.02, np.abs(np.sin((b.z - ro.z) * 30 + 9 * b.ax))) * (b.y < ro.y - 0.1) * (b.z < ro.z + 0.05) * (b.z > ro.z - 0.2) * (b.ax < 0.25); hood = np.where((b.z < m.HP.z + 0.2), mix(bl, rust, hem), mix(bl, rgb(200, 96, 30) * b.occ, fl * 0.8))
        return b.layer(body, ((LEGS, lg), (HEAD, hd), (CLOTH, hood), (PLATE, cu), (VEST, np.maximum(cu, rgb(84, 46, 24)) * (0.75 + 0.25 * b.occ)), (TRIM, MT(b, (66, 38, 18), (168, 110, 56))), (WRAPS, bl), (RUST, rust), (GEMS, C3(b, ((24, 84, 74), (84, 176, 154), (170, 230, 210)))), (BONE, C3(b, PALEBONE)), (SKULLS, C3(b, OLDBONE, 5.0)), (BASKET, weave(b, (44, 26, 10), (142, 96, 44))), (STRAP, C3(b, ((20, 14, 10), (56, 40, 30), (90, 70, 54)))), (MOUTH, one(b) * rgb(28, 12, 16)), (CLAW, b.horn(rgb(50, 40, 36), rgb(140, 116, 80), rgb(230, 190, 110))), (EYE, rgb(90, 255, 240) * one(b))))
    m.paint(form_(), paint, glow=[EYE], strength=0.8)
def one(b): return np.ones_like(b.pos)

@ours
def kumisha():      # Kum'isha the Collector: the tuurem hunter's body, white, in blue wraps, a white tusk on one shoulder, his skulls in a basket
    def dress(M, m):
        CH, HP, HD = m.CH, m.HP, m.HD; b_ = m.at(math.pi, CH.z + 0.02)[0] or CH; basket(m, b_ + V((0.02, 0.2, -0.14)), 0.3, 0.5)
        for s, x in SIDES:
            m.cuff(f'lowerarm.{x}', 0.2, 0.98, 0.03, 0.04, WRAPS, th=0.025, sides=13); [rings(m, f'lowerarm.{x}', (t,), 0.03 + 0.008 * (i % 2), 0.075, 0.024, WRAPS, 13) for i, t in enumerate((0.3, 0.5, 0.7, 0.9))]; rings(m, f'lowerleg.{x}', (0.02, 0.2), 0.02, 0.07, 0.024, WRAPS, 13)
            for bone, t, L in ((f'lowerarm.{x}', 0.85, 0.35), (f'lowerleg.{x}', 0.1, 0.45)): c_, d, r_ = m.on(bone, t); m.tg(c_ + V((0.3 * r_ * s, r_, 0)), (0.05 * s, 0.12, -1), L, 0.06, WRAPS, bone, flat=0.2, rings=4, profile=lambda t: 1 - 0.3 * t)
        [rings(m, 'upperarm.r', (t,), 0.02, 0.08, 0.024, WRAPS, 13) for t in (0.62, 0.8)]; fb = m.front(0, HP.z + 0.05) or HP; N.panel(m.bits, [fb + V((0, -0.05 - 0.06 * t, 0.06 - 0.62 * t)) for t in np.linspace(0, 1, 6)], 0.2, 0.02, WRAPS, 'hips', taper=0.45); M.apron(m, HP.y + 0.27, HP.z + 0.08, 0.72, 0.29, WRAPS, tip=0.55); m.belt(0.05, 0.12, WRAPS, th=0.05)
    def drop(M, m): return lambda p, bone, c: (p in (M.CLOTH, M.HAIR, M.FUR, M.LEATHER) and bone == 'chest' and c.y > 0.24 + m.CH.y and p != M.CLOTH) or (p in (M.CLOTH, M.LEATHER) and bone == 'chest' and c.y > m.CH.y + 0.2 and c.z < m.CH.z + 0.35 and p == M.CLOTH and c.z < m.HD.z - 0.15) or (bone == 'upperarm.r' and p in (M.CORD, M.LEATHER)) or (bone == 'lowerarm.l' or bone == 'lowerarm.r') and p == M.LEATHER or (p == M.CORD and bone and bone.startswith(('upperleg', 'hips'))) or (p == M.LEATHER and bone and bone.startswith('lowerleg'))
    def paint(M, m, b):
        T = ((72, 78, 78), (150, 156, 150), (212, 216, 204)); sk = C3(b, T, 3.5); sk = M.muscle(b, m, sk, rgb(*T[0]), 0.4); sk = mix(sk, rgb(176, 150, 156) * b.occ, ss(0.56, 0.7, b.noise(3.0, 2, 3)) * 0.35); sk = mix(sk, rgb(206, 176, 176) * b.occ, ss(bh('hand.l').x - 0.05, bh('hand.l').x + 0.1, b.ax) * 0.5); hd = mix(sk, sk * 0.55, ss(0.4, 0.8, np.sin(b.z * 90)) * (b.z < m.HC.z - 0.02) * 0.4)
        bl = C3(b, ((8, 30, 54), (22, 74, 112), (58, 126, 164)), 4.0) * (0.78 + 0.3 * np.abs(np.sin(b.z * 26 + 5 * np.sin(b.x * 6)))); wr = C3(b, ((6, 24, 60), (18, 62, 128), (54, 112, 184)), 3.0)
        return b.layer(sk, ((LEGS, sk), (HEAD, hd), (M.CLOTH, bl), (M.LEATHER, bl), (M.CORD, bl), (WRAPS, np.where(b.z < m.HP.z + 0.25, np.where(b.ax < 0.45, bl, wr), wr)), (M.HAIR, C3(b, ((8, 20, 44), (22, 48, 84), (50, 90, 130)))), (M.HOOF, b.horn(rgb(66, 52, 48), rgb(130, 108, 102), rgb(190, 168, 160))), (M.BONE, b.horn(rgb(170, 160, 140), rgb(236, 230, 216), rgb(255, 253, 246))), (M.PELT, C3(b, OLDBONE, 4.0)), (SKULLS, C3(b, OLDBONE, 5.0)), (BASKET, weave(b, (8, 24, 64), (30, 84, 160))), (M.TOOTH, M.IV(b)), (MOUTH, one(b) * rgb(34, 18, 18)), (EYE, rgb(16, 70, 255) * one(b))))
    vary('oldfiends', lambda M: M.lostone(True), dress, paint, drop, ('EYE',), 0.7)

@ours
def remulos():      # Keeper Remulos: Celebras's body as it was before the corruption: a rose-skinned keeper, a chestnut stag, leaves for hair and saddle, one hand of roots
    def drop(M, m): return lambda p, bone, c: p in (M.SHIN, M.TRIM, M.FIN, M.CLAW, M.FUR) or (p == M.LOCK and bone == 'hand.l') or p == M.BONE2_ and c.z > 0.3
    def dress(M, m):
        hp, tg, q_, HP, CH, HD = m.hp, m.tg, M.STAG, m.HP, m.CH, m.HD; leaf = lambda p, d, L, w, bone, n, g=1.0: M.quill(m, p, d, L, w, M.FIN, bone, n, 0.014, 0.45, g)
        for s, x in SIDES:      # antlers broad and brown, the tines standing up from them
            P = [hp(0.07 * s, -0.03, 0.13), hp(0.2 * s, -0.03, 0.22), hp(0.36 * s, -0.02, 0.27), hp(0.5 * s, 0.0, 0.4), hp(0.6 * s, 0.02, 0.62), hp(0.56 * s, 0.02, 0.8)]; M.tube(m, P, lambda t: 0.058 * (1 - 0.65 * t), M.CLAW, 'head', n=16, sides=7); [tg(P[i], (a * s, b_, 1), L, 0.056, M.CLAW, 'head', rings=6, bend=V((-0.6 * s * k, 0, 0.5)), bendk=0.9, profile=lambda t: 1 - 0.8 * t) for i, a, b_, L, k in ((1, 0.1, -0.25, 0.22, 1), (2, 0.2, 0.1, 0.36, 1), (2, 0.9, -0.5, 0.2, 0), (3, 0.0, 0.0, 0.3, 1), (3, 1.0, 0.1, 0.26, -1), (4, -0.5, 0.0, 0.2, 0))]
            tg(hp(0.115 * s, -0.12, 0.06), (0.12 * s, -0.25, -1), 0.62, 0.085, M.HAIR, part=m.hair, flat=0.5, rings=9, bend=V((0, 0.1, -1)), bendk=0.4); tg(hp(0.13 * s, -0.06, 0.05), (0.2 * s, -0.1, -1), 0.56, 0.08, M.HAIR, part=m.hair, flat=0.5, rings=8)
            for t in (0.35, 0.6, 0.85): leaf(hp(0.125 * s, -0.15, 0.06) + V((0.05 * s, -0.12, -0.55)) * t, (0.3 * s, -0.4, -1), 0.13, 0.07, 'head', (0, -1, 0.2))
            m.cuff(f'lowerarm.{x}', -0.1, 1.0, 0.012, 0.03, M.LOCK, th=0.02, sides=11); rings(m, f'upperarm.{x}', (0.78, 0.94), 0.014, 0.07, 0.022, GEMS, 13); rings(m, f'upperarm.{x}', (0.86,), 0.02, 0.05, 0.018, M.LOCK, 13)
            for k in range(3):      # vines wound round the forearm, a leaf here and there
                pts = []
                for t in np.linspace(-0.15, 1.05, 7): c_, d, r_ = m.on(f'lowerarm.{x}', float(np.clip(t, 0, 1))); a = k * 2.1 + t * 3.2; e = d.orthogonal().normalized(); g = d.cross(e); pts.append(c_ + d * (t - min(max(t, 0), 1)) * 0.3 + (e * math.cos(a) + g * math.sin(a)) * (r_ + 0.03))
                cord(m, pts, 0.017, M.LOCK if k == 0 else M.FIN, f'lowerarm.{x}', n=13, sides=5); leaf(pts[2 + k], (0.3 * s, 0.5, -0.4), 0.14, 0.08, f'lowerarm.{x}', (0, 0.2, 1))
        h = bh('hand.l'); e = bt('hand.l'); dr = (e - h).normalized()      # the left hand: five long knotted fingers of root
        for j in (-2, -1, 0, 1, 2):
            a = e + V((0, 0.045 * j, 0)); b1 = a + (dr + V((0, 0.32 * j, 0.1))).normalized() * 0.24; b2 = b1 + (dr + V((0, 0.2 * j, -0.7))).normalized() * 0.2; tip = b2 + (dr * 0.5 + V((0, 0.05 * j, -1))).normalized() * 0.22; M.tube(m, [a - dr * 0.08, b1, b2, tip], lambda t: 0.05 * (1 - 0.75 * t ** 1.5), M.LOCK, 'hand.l', n=10, sides=6); [m.ball(p, 0.052 - 0.01 * i, M.LOCK, 'hand.l', g=0.7, seg=7, rings=5) for i, p in enumerate((b1, b2))]
        for i in range(5):      # leaves for a mane, down his neck to between the shoulders
            for j in (-2, -1, 0, 1, 2): o = HD.lerp(CH, 0.0 + 0.22 * i) + V((0.075 * j * (1 + 0.15 * i), 0.14 + 0.03 * i, 0.16 - 0.1 * i)); leaf(o, (0.25 * j, 0.55, -1), 0.25, 0.13, 'chest' if i > 1 else 'head', (0.1 * j, 1, 0.4))
        c = q_['belly']; R = q_['r'] + 0.01
        for i, y in enumerate(np.linspace(0.3, 0.98, 7)):      # the blanket of leaves, lapped from the ribs up to the spine
            for a in np.linspace(-1.75, 1.75, 11): a_ = a + 0.13 * (i % 2); o = V((math.sin(a_) * R * 1.04, y + 0.05 * math.sin(a_ * 5), c + 0.02 + math.cos(a_) * R)); s = 1 if a_ > 0 else -1; leaf(o, (math.cos(a_) * s * 0.8, 0.45 + 0.2 * math.sin(i * 3 + a * 7), -abs(math.sin(a_)) - 0.15), 0.26, 0.2, 'barrel', (math.sin(a_), 0, math.cos(a_)), 0.7 + 0.3 * ((i + int(a * 3)) % 2))
        tg(V((0, M.STAG['y1'] + R * 0.75, M.STAG['z'] - 0.12)), (0, 0.9, 0.75), 0.42, 0.13, M.HIDE, 'barrel', flat=0.6, rings=6, bend=V((0, 0, 1)), bendk=0.5)
        m.belt(0.06, 0.11, M.SHIN, th=0.05); f = (m.front(0, HP.z + 0.1) or HP) + V((0, -0.06, 0)); [m.belt(z, 0.02, M.LOCK, th=0.06) for z in (0.05, 0.16)]; K.lathe(m.bits, f, V((0, -1, 0)), [(0, 0.12), (0.035, 0.12), (0.045, 0.085), (0.03, 0.07), (0.03, 0.0)], M.TRIM, 'hips', sides=12); [m.tg(f + V((0.02 * s, -0.03, -0.05)), (0.6 * s, -0.1, 1), 0.12, 0.035, M.TRIM, 'hips', flat=0.5, rings=4) for s in (1, -1)]; [m.ball(p + q * 0.055, 0.017, M.TRIM, 'hips', g=1, seg=6, rings=4) for a in (-1.2, -0.85, 0.85, 1.2) for p, q in (m.at(a, HP.z + 0.115),) if p]
        o = f + V((0, -0.07, -0.03)); N.panel(m.bits, [o + V((0, -0.03 * math.sin(t * 3), -0.85 * t)) for t in np.linspace(0, 1, 8)], 0.115, 0.016, TABARD, 'hips', taper=-0.1)
    def paint(M, m, b):
        sk = C3(b, ((82, 32, 42), (150, 74, 84), (200, 126, 126)), 4.0); arm_ = b.ax > bh('lowerarm.l').x - 0.04; bark = C3(b, ((30, 24, 14), (82, 68, 42), (134, 114, 74)), 7.0); body = np.where(arm_, bark, M.waist(b, m, sk, rgb(84, 28, 42), 0.6))
        c = M.STAG['belly']; hd = HR3(b, ((46, 24, 12), (92, 52, 28), (134, 86, 52))); hd = mix(hd, HR3(b, ((96, 66, 46), (168, 134, 104), (206, 180, 150))), ss(c - 0.12, c - 0.2, b.z) * ss(0.16, 0.08, b.ax) * (b.y > 0.15) * (b.z > 0.8)); tl = (b.y > 1.02) & (b.z > 1.0) & (b.z < 1.3) & (b.ax < 0.1); hd = np.where(tl, HR3(b, ((96, 66, 46), (168, 134, 104), (206, 180, 150))), hd)
        lf = mix(rgb(34, 58, 14), rgb(96, 128, 40), np.clip(b.g, 0, 1)) * (0.7 + 0.3 * b.occ); tb = C3(b, ((6, 36, 40), (16, 78, 80), (48, 120, 116)), 3.0); dz = b.z - m.HP.z; emb = ss(0.02, 0.01, np.abs(np.abs(b.x) - 0.045 - 0.032 * np.sin(dz * 19))) * (dz < -0.12) + ss(0.012, 0.006, np.abs(np.abs(b.x) - 0.1)); tb = mix(tb, rgb(4, 30, 36), np.clip(emb, 0, 1) * 0.8)
        return b.layer(body, ((LEGS, hd), (M.HIDE, hd), (HEAD, M.facepaint(b, m, sk, rgb(84, 24, 60), rgb(110, 30, 50)) if hasattr(M, 'facepaint') else sk), (M.HAIR, HR3(b, ((6, 14, 8), (22, 40, 16), (58, 82, 34)))), (M.BONE2_, HR3(b, ((76, 56, 48), (150, 122, 108), (214, 192, 176)))), (M.FIN, lf), (M.SHIN, C3(b, ((30, 20, 14), (78, 54, 36), (124, 92, 62)))), (M.TRIM, MT(b, (60, 40, 24), (186, 136, 78))), (M.LOCK, bark), (M.CLAW, C3(b, ((40, 24, 12), (88, 56, 30), (132, 92, 54)), 5.0)), (M.HOOF, C3(b, ((30, 24, 22), (66, 54, 50), (110, 94, 86)))), (GEMS, C3(b, ((8, 42, 48), (30, 98, 104), (90, 160, 156)))), (TABARD, tb), (EYE, rgb(170, 255, 70) * one(b))))
    vary('oldhoof', lambda M: M.celebras(), dress, paint, drop, ('EYE',), 0.7)

@ours
def orfus():      # Orfus of Kamagua: a grey tuskarr, black-haired, his vest open on a painted belly, in great brown gauntlets and boots
    import outfliers; outfliers.OUT = os.path.abspath(sys.argv[2])
    def drop(M, m): return lambda p, bone, c: p in (M.WING2, M.SPIKE) or bone == 'hand.R' and p == M.LEG or (p == M.HORN and bone and bone.startswith(('foot', 'hand')) and False) or p in (M.HORN, M.LEG) and bone == 'hips' and c.z < 1.02
    def dress(M, m):
        tg = m.tg; f = K.hit(m.bt, V((0, -2, 0.84)), V((0, 1, 0)))[0]; N.panel(m.bits, [f + V((0, -0.05 - 0.03 * t, 0.06 - 0.66 * t)) for t in np.linspace(0, 1, 6)], 0.36, 0.03, RUST, 'hips', taper=0.85); [tg(f + V((0.045 * k, -0.06, -0.46 + 0.04 * abs(k))), (0.1 * k, -0.05, -1), 0.17, 0.05, WRAPS, 'hips', rings=4) for k in (-2, -1, 0, 1, 2)]; bk = K.hit(m.bt, V((0, 2, 0.8)), V((0, -1, 0)))[0]; N.panel(m.bits, [bk + V((0, 0.04, 0.08 - 0.42 * t)) for t in np.linspace(0, 1, 5)], 0.34, 0.03, M.HORN, 'hips', taper=0.1); N.girdle(m.bits, m.bt, 0.9, 0.015, 0.11, 0.035, M.LEG, 'hips', far=0.62); tg(bk + V((0, 0.02, 0.24)), (0, 1, 0.1), 0.24, 0.2, 1, 'hips', flat=0.35, rings=5)
        for s, x in SIDES:
            c_, d = V((0.96 * s, -0.08, 1.02)), V((0.18 * s, -0.42, -0.9)).normalized(); K.lathe(m.bits, V((0.88 * s, 0.01, 1.22)), V((0.25 * s, -0.43, -0.9)), [(0, 0.3), (0.05, 0.3), (0.2, 0.235), (0.44, 0.2), (0.44, 0.16), (0.0, 0.24)], M.HORN, f'fore.{x}', sides=12, wob=lambda a, t: 1 + 0.05 * math.cos(a * 6) * (t < 0.2)); K.lathe(m.bits, V((0.88 * s, 0.01, 1.22)) + V((0.25 * s, -0.43, -0.9)).normalized() * 0.2, V((0.25 * s, -0.43, -0.9)), [(0, 0.24), (0.0, 0.255), (0.12, 0.245), (0.12, 0.22)], RUST, f'fore.{x}', sides=12)
            K.lathe(m.bits, V((0.31 * s, 0.02, 0.46)), V((0, 0, -1)), [(0, 0.29), (0.05, 0.29), (0.3, 0.235), (0.42, 0.24)], M.HORN, f'shin.{x}', sides=12, wob=lambda a, t: 1 + 0.04 * math.cos(a * 7)); m.ball((0.33 * s, -0.16, 0.1), (0.17, 0.27, 0.115), RUST, f'foot.{x}', g=0.4)
            for k, (px, py, pz) in enumerate(((0.2, -0.34, 1.95), (0.26, -0.24, 2.0))): cord(m, [V((px * s, py, pz)), V(((px + 0.05) * s, py - 0.06, pz - 0.28)), V(((px + 0.04) * s, py - 0.09, pz - 0.5 + 0.1 * k))], 0.05, M.FUR, 'head', n=8, sides=6); m.ball((px * s + 0.045 * s, py - 0.08, pz - 0.4), 0.056, RUST, 'head', g=0.5, seg=8, rings=5); tg(((px + 0.04) * s, py - 0.09, pz - 0.45), (0, -0.1, -1), 0.2, 0.065, M.FUR, 'head', rings=5)
            cord(m, [V((x_ * s, 0, z)) + V((0, (K.hit(m.bt, V((x_ * s, -2, z)), V((0, 1, 0)))[0] or V((0, -0.3, 0))).y - 0.02, 0)) for x_, z in ((0.3, 1.7), (0.34, 1.5), (0.37, 1.3), (0.38, 1.14))], 0.022, WRAPS, 'chest', n=10, sides=5)
    def paint(M, m, b):
        sk = mix(rgb(52, 44, 44), rgb(116, 102, 100), ss(0.15, 0.85, b.noise(3.0))) * (0.5 + 0.5 * b.occ); belly = (b.y < -0.2) & (b.ax < 0.34) & (b.z > 0.86) & (b.z < 1.62); st = (np.sin(b.z * 46 + 0.5 * np.sin(b.x * 16)) > 0.0) & (b.ax < 0.27) & (b.ax > 0.03 + 0.03 * np.sin(b.z * 23)) | (b.ax < 0.035); body = np.where(belly, mix(sk, rgb(150, 122, 112) * b.occ, st * 0.8), sk)
        olive = mix(rgb(34, 26, 14), rgb(80, 64, 32), ss(0.1, 0.9, b.noise(5.0))) * (0.6 + 0.4 * b.occ); red = mix(rgb(40, 20, 16), rgb(88, 48, 36), ss(0.1, 0.9, b.noise(5.0))) * (0.6 + 0.4 * b.occ); hide = mix(rgb(38, 25, 16), rgb(88, 60, 38), ss(0.1, 0.9, b.noise(5.0))) * (0.6 + 0.4 * b.occ)
        vest = (b.z > 1.12) & (b.z < 1.92) & ((b.y > -0.12) | (b.ax > 0.28 + 0.1 * (1.7 - b.z))) & (b.ax < 0.55) & ~((b.y < 0.1) & (b.z > 1.85)); v = np.where((b.z > 1.62) & (b.ax > 0.0), red, olive); v = mix(v, v * 0.35, ss(0.03, 0.015, np.abs(b.z - 1.62)) + ss(0.03, 0.015, np.abs(b.z - 1.18))); body = np.where(vest, v, body); body = np.where((b.z < 0.36), hide, body); body = np.where((b.ax > 0.84) & (b.z < 0.85) & (b.z > 0.5), hide * 0.8, body)
        tat = (b.z > 1.5) & (b.z < 1.72) & (b.ax > 0.6) & (np.abs(b.y) < 0.12) & (np.sin(b.z * 60 + 40 * np.abs(b.y)) > 0.4); body = np.where(tat, mix(body, rgb(190, 164, 150), 0.5), body); hair = mix(rgb(14, 10, 14), rgb(62, 50, 54), ss(0.0, 0.8, b.g + 0.3 * (b.noise(12.0) - 0.5))) * (0.65 + 0.35 * b.occ); rg = ss(0.6, 0.9, np.sin(b.z * 60)); tusk = mix(b.horn(rgb(110, 74, 48), rgb(176, 134, 96), rgb(90, 66, 50)), rgb(70, 44, 30), rg * 0.4)
        rim = hide * (0.7 + 0.5 * (np.abs(np.sin(b.z * 22 + 3 * b.y)) > 0.25)); return b.layer(body, ((M.FUR, hair), (M.HORN, rim), (M.LEG, olive), (RUST, np.where((b.y < -0.35) & (b.z > 0.2) & (b.z < 0.95) & (b.ax < 0.42), olive, red) * (0.75 + 0.4 * (np.abs(np.sin(b.z * 20 + 8 * b.ax)) > 0.2))), (WRAPS, mix(rgb(120, 104, 80), rgb(206, 190, 160), b.g) * b.occ), (M.TOOTH, tusk), (M.MOUTH, rgb(28, 22, 26) * one(b)), (M.EYE, rgb(60, 40, 30) * one(b))))
    vary('shorefolk', lambda M: M.tuskarr(), dress, paint, drop, (), 0.0, own=outfliers.Own)

@ours
def mrglmrgl():      # King Mrgl-Mrgl: a murloc's suit, knitted and patched: a zip down the back, a buttoned seat, gloves and boots for hands and feet
    def drop(M, m): return lambda p, bone, c: p in (M.METAL, M.CORD, M.LEATHER) or p in (M.FIN, M.PAW)
    def dress(M, m):
        hp, CH, HP = m.hp, m.CH, m.HP; k = 2.0; B = [(p, d.normalized()) for p, d in M.backline(m, 7, 0.0, 1.0)]
        def spine(p, d, L, pid=None, bone='chest'):      # one stalk: bound at its root, flaring to a painted tip
            m.tg(p - d * 0.05, d, L, 0.05, pid or M.FIN, bone, part=m.hair, rings=8, sides=6, bend=V((0, 1, 0.1)), bendk=0.35, profile=lambda t: 0.75 + 0.55 * t if t < 0.78 else 1.18 - (t - 0.78) * 5); ring(m.bits, p + d * 0.05, d, 0.03, 0.08, 0.018, WRAPS, bone, sides=7)
        spine(hp(0, 0.0, 0.13), V((0, 0.05, 1)), 0.55, bone='head')
        for (i, x, yz, L, pid) in ((0, 0.12, 0.6, 0.72, None), (0, -0.12, 0.6, 0.72, None), (1, 0.2, 0.8, 0.75, None), (1, -0.2, 0.8, 0.6, GEMS), (3, 0.17, 1.6, 0.68, None), (3, -0.17, 1.6, 0.68, None)): p, d = B[min(i, len(B) - 1)]; spine(p + V((x, 0, -0.03)), (d + V((x * 2.2, 0.15 * yz, 0))).normalized(), L, pid)
        q, d = B[-1]; z = HP.z - 0.02; p = m.at(math.pi, z)[0] or HP; spine(p + V((0, 0.02, 0)), V((0, 0.7, -0.8)).normalized(), 0.45, bone='hips')
        cord(m, [B[i][0] + B[i][1] * 0.015 for i in range(len(B) - 1)], 0.035, M.METAL, 'chest', n=14, sides=5); e = B[-2][0] + B[-2][1] * 0.05; N.panel(m.bits, [e + V((0, 0.03, 0.02 - 0.18 * t)) for t in (0, 0.5, 1)], 0.045, 0.014, M.METAL, 'chest')
        m.belt(0.02, 0.09, TABARD, th=0.05); a = m.front(0, HP.z) or HP; N.panel(m.bits, [a + V((0, -0.03, 0.04 - 0.3 * t)) for t in np.linspace(0, 1, 4)], 0.13, 0.02, TABARD, 'hips', taper=0.5); N.panel(m.bits, [p + V((0, 0.035, 0.12 - 0.24 * t)) for t in np.linspace(0, 1, 4)], 0.2, 0.02, SKULLS, 'hips', taper=0.45); [m.ball(p + V((0.13 * s, 0.06, 0.1)), (0.03, 0.014, 0.03), M.TOOTH, 'hips', g=1, seg=8, rings=5) for s in (1, -1)]
        for s, x in SIDES:
            m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.055, 0.035, TABARD, th=0.03, sides=12); rings(m, f'lowerarm.{x}', (0.36,), 0.055, 0.06, 0.03, TABARD, 12); m.cuff(f'lowerleg.{x}', 0.2, 0.62, 0.028, 0.012, TABARD, th=0.022, sides=12)
    def paint(M, m, b):
        base = ((44, 50, 14), (92, 104, 34), (150, 158, 68)); kn = C3(b, base, 3.0); rib = np.where(b.ax > bh('lowerarm.l').x - 0.35, b.ax * 3, b.x + 0.6 * b.y); kn = kn * (0.62 + 0.26 * (0.5 + 0.5 * np.sin(rib * 150)))
        pa = K.cells(b.pos * 1.0 + 7.3, 2.6, 3); sel = b.noise(1.7, 1, 9); patch = (sel > 0.62) * 1.0; kn = mix(kn, C3(b, ((52, 62, 32), (110, 122, 66), (168, 172, 108)), 3.0), patch * 0.8); seam = ss(0.02, 0.008, np.abs(sel - 0.62)); kn = mix(kn, rgb(34, 30, 12), seam * 0.8); kn = mix(kn, rgb(40, 34, 14), seam * 0 + ss(0.075, 0.03, np.abs(sel - 0.62)) * (np.sin(b.pos.sum(-1, keepdims=True) * 120) > 0.75) * 0.9)
        dots = K.cells(b.pos + 1.0, 5.0, 11); sp = b.noise(5.5, 1, 21); hd = kn; H = (b.z - m.HC.z) / 2.0; back = b.y > m.HC.y + 0.02; kn2 = mix(kn, C3(b, ((20, 74, 62), (52, 134, 110), (120, 184, 154))), (sp > 0.72) * back * (b.z > m.HP.z + 0.3) * (b.ax < 0.45) * 0.85); kn2 = mix(kn2, rgb(150, 78, 36) * b.occ, (sp < 0.27) * back * (b.z > m.HP.z + 0.25) * (b.ax < 0.4) * 0.8)
        th = C3(b, ((60, 100, 84), (128, 172, 146), (190, 216, 190)), 3.0); hd = mix(kn2, th, ss(-0.1, -0.13, H) * 0.9); hd = mix(hd, C3(b, ((60, 62, 22), (128, 126, 56), (180, 172, 96))), ss(0.02, 0.01, np.abs(H + 0.085)) * 0.8); body = mix(kn2, th, ss(0.22, 0.12, b.ax) * ss(0.2, 0.6, b.front) * (b.z > m.HP.z + 0.05) * 0.8)
        glove = C3(b, ((28, 22, 8), (74, 58, 20), (118, 94, 38)), 4.0); body = mix(body, glove, ss(bh('lowerarm.l').x + 0.16, bh('lowerarm.l').x + 0.2, b.ax)); boot = C3(b, ((24, 16, 8), (62, 42, 18), (100, 72, 34)), 4.0); lg = mix(kn, boot, ss(0.44, 0.41, b.z)); st = C3(b, ((84, 26, 10), (156, 60, 26), (204, 112, 52)), 3.0) * (0.8 + 0.3 * b.noise(9.0, 1, 2)); st = mix(st, rgb(226, 156, 50) * b.occ, ss(0.8, 0.95, b.g) * 0.8); bu = mix(C3(b, ((60, 66, 76), (120, 126, 132), (172, 176, 176))), C3(b, ((14, 30, 84), (42, 74, 160), (96, 136, 214))), ss(0.55, 0.75, b.g))
        zz = MT(b, (44, 44, 48), (170, 168, 160)) * (0.55 + 0.6 * (np.sin(b.z * 110 + b.y * 110) > 0)); return b.layer(body, ((LEGS, lg), (HEAD, hd), (M.FIN, st), (GEMS, bu), (WRAPS, C3(b, ((60, 22, 12), (136, 66, 32), (196, 120, 60)))), (TABARD, np.where(b.z < 0.45, boot, np.where(b.ax > 0.4, glove, C3(b, ((40, 24, 10), (96, 64, 28), (146, 106, 54)), 4.0)))), (SKULLS, kn), (M.METAL, zz), (M.TOOTH, M.IV(b)), (MOUTH, one(b) * np.where(b.z > m.hp(0, 0, 0.0).z, rgb(30, 18, 10), rgb(70, 14, 14))), (EYE, mix(rgb(176, 120, 66), rgb(246, 220, 168), b.g) * one(b))))
    vary('oldhides', lambda M: M.murloc(), dress, paint, drop, (), 0.0)

def etherealman(tones):      # Nexus-Prince Haramad and Commander Ameer: one suit in two cloths: hood, scrolled mantle, one plated forearm the greater, a long robe with a layered front
    def drop(M, m): return lambda p, bone, c: p in (M.METAL, M.GLOW, M.LEATHER) or p == M.CLOTH and bone in ('head', 'upperarm.l', 'upperarm.r') and (bone == 'head') or bone == 'hand.r' or bone and 'leg' in bone
    def dress(M, m):
        hp, HP, CH, HD, SP = m.hp, m.HP, m.CH, m.HD, m.SP
        for o in list(m.legs): bpy.data.objects.remove(o)
        m.legs = []; m.wtree = m.btree
        for o in list(m.extra): bpy.data.objects.remove(o)
        m.extra = []; m.slimmed = True; m.skirt(HP.z + 0.2, 0.05, 0.215, 0.46, TABARD, wave=0.03, folds=6, rows=8, n=30, legs=0.7, flare=1.25); shoes(m, WRAPS, 0.9)
        # the hood, deep and pointed, its mouth rimmed in silver
        vs, gs, fs = [], [], []; n = 15; Z = ((-0.2, 0.215, 0.85), (-0.1, 0.2, 0.85), (0.0, 0.186, 0.8), (0.1, 0.16, 0.62), (0.17, 0.11, 0.4), (0.215, 0.04, 0.0))
        for k in (1.0, 0.88):
            for i, (z, r_, o) in enumerate(Z):
                for j in range(n): a = o + (math.tau - 2 * o) * j / (n - 1); vs.append(hp(math.sin(a) * r_ * k, 0.01 - math.cos(a) * r_ * k * 1.22 - (0.05 if i > 2 else 0.02) * (abs(math.sin(a / 2)) < 0.7) + (0, 0, 0, 0.02, 0.06, 0.09)[i] * (math.sin(a / 2) ** 2 if i < 5 else 1) * k, z * (1 if k == 1 else 0.95))); gs.append(0.5)
        q = n * 6; fs = [f for i in range(5) for j in range(n - 1) for a, b_ in ((i * n + j, (i + 1) * n + j),) for f in ((a, a + 1, b_ + 1, b_), (q + a, q + b_, q + b_ + 1, q + a + 1))]; m.bits.add(vs, fs, CLOTH, gs, 'head'); L_ = [V(vs[i * n]) for i in range(6)]; R_ = [V(vs[i * n + n - 1]) for i in range(5, -1, -1)]; cord(m, L_ + R_, 0.024, METAL, 'head', n=21, sides=5)
        # the mantle: a scrolled cape of plate, its hem in points, higher and longer on his left
        n = 24; vs, fs = [], []; P = ((0.17, 0.07), (0.25, 0.03), (0.33, -0.05), (0.39, -0.2))
        for th in (0, 0.03):
            for i, (r_, z) in enumerate(P):
                for j in range(n): a = math.tau * j / n; sx = 1.18 if math.sin(a) > 0 else 0.98; pt = (0.075 * (0.5 + 0.5 * math.cos(a * 4)) if i == 3 else 0); vs.append(HD + V((math.sin(a) * (r_ - th * 0.6 + pt * 0.6) * sx, -math.cos(a) * (r_ - th * 0.6) * 0.86 + 0.01, z - 0.05 - th - pt + (0.03 if math.sin(a) > 0.5 and i > 1 else 0))))
        q = n * 4; fs = [f for i in range(3) for j in range(n) for a, b_, c_, d in ((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j),) for f in ((d, c_, b_, a), (q + a, q + b_, q + c_, q + d))] + [(3 * n + j, q + 3 * n + j, q + 3 * n + (j + 1) % n, 3 * n + (j + 1) % n) for j in range(n)]; m.bits.add(vs, fs, PLATE, 0.6, 'chest'); cord(m, [V(vs[3 * n + j % n]) + V((0, 0, 0.012)) for j in range(n + 1)], 0.021, METAL, 'chest', n=49, sides=4)
        for s, x in SIDES:
            u = bh(f'upperarm.{x}'); k = 1.15 if s > 0 else 0.85; m.shell(s, x, (0.08, 0, 0.0), (0.18 * k, 0.2 * k, 0.1 * k), PLATE, 0.6, 0.6); m.tg(u + V((0.1 * s, 0.02, 0.1)), (0.9 * s, 0.25, 0.55), 0.26 * k, 0.1, METAL, f'upperarm.{x}', flat=0.35, rings=5, bend=V((0, 0, 1)), bendk=0.4)
            c_, d, r_ = m.on(f'lowerarm.{x}', 0.55); m.ball(c_ + V((0.0, 0.0, r_ * 0.75)), (0.17 * k, 0.1 * k, 0.045), PLATE, f'lowerarm.{x}', d.to_track_quat('X', 'Z'), 0.7); m.tg(c_ - d * 0.12 * k + V((0, 0, r_ + 0.03)), V((-0.7 * s, 0.25, 0.75)), 0.17 * k, 0.08, METAL, f'lowerarm.{x}', flat=0.4, rings=4); m.cuff(f'lowerarm.{x}', 0.75, 1.0, 0.02, 0.022, WRAPS, sides=12)
            [rings(m, f'hand.{x}', (t,), 0.004, 0.035, 0.012, WRAPS, 10) for t in (0.25, 0.6)]; [m.tg(bt(f'upperarm.{x}') + V((0, 0.05, -0.02)), (0.12 * s * j, 0.45, -1), 0.45 + 0.1 * j, 0.03, WRAPS, f'upperarm.{x}', flat=0.3, rings=6, bend=V((0, 0.5, -0.5)), bendk=0.6) for j in (0, 1)]
        m.belt(0.2, 0.1, PLATE, th=0.04); [m.belt(z, 0.022, METAL, th=0.05) for z in (0.19, 0.29)]; f = (m.front(0, HP.z + 0.22) or HP) + V((0, -0.05, 0)); [cord(m, [f + V((0.17 * s, 0.04, 0.03)), f + V((0.08 * s, 0, -0.06)), f + V((0, -0.02, -0.13))], 0.026, METAL, 'hips', n=7, sides=5) for s in (1, -1)]
    def paint(M, m, b):
        def coat(T):
            li = mix(rgb(*T['dim']), rgb(*T['lit']), ss(0.2, 0.7, b.noise(4.0))); wr = C3(b, T['wrap'], 9.0); z = b.z + 0.12 * b.x + 0.03 * np.sin(b.x * 9 + b.y * 6); g = np.sin(np.where(b.ax > bh('upperarm.l').x + 0.08, b.ax * 48, z * 52)); body = np.where(b.ax > bh('hand.l').x - 0.04, wr * T['hand'], mix(li, wr, ss(-0.1, 0.12, g)))
            cl = C3(b, T['cloth'], 4.0); me = MT(b, *T['trim']); scr = ss(0.16, 0.07, np.abs(np.sin(b.x * 14 + 2.6 * np.sin(b.y * 13)) * np.cos(b.z * 15 + 2.4 * np.sin(b.x * 12 + b.y * 3)))); pl = mix(C3(b, T['plate'], 5.0), me, scr * 0.9)
            a = np.abs(np.arctan2(b.x, -b.y)); t = np.clip((m.HP.z + 0.2 - b.z) / (m.HP.z + 0.15), 0, 1); e = 0.2 + 0.95 * np.sin(np.clip(t * 1.25, 0, 1) * 1.6) ** 1.6; inner = (a < e) & (t < 0.86); lay = C3(b, T['cloth'], 5.0); ch = b.z - 0.12 * np.cos(np.clip(b.ax / 0.28, 0, 1) * 1.57) * (0.6 + t); band = np.sin(ch * 62); lay = mix(lay, me * 0.7, ss(0.1, 0.4, band) * (t < 0.6)); side = C3(b, T['side'], 7.0) * (0.75 + 0.35 * np.abs(np.sin(a * 13 + b.z * 5))); low = cl; wav = 0.66 + 0.05 * np.cos(a * 5) ; r_ = np.where(a < e, np.where(t < 0.62, lay, low), np.where(t < wav, side, low)); r_ = mix(r_, me, ss(0.075, 0.045, np.abs(a - e) * (0.25 + 0.5 * t)) * (t < 0.68)); r_ = mix(r_, me * 0.8, ss(0.03, 0.02, np.abs(t - wav)) * (a > e)); fl = 0.9 + 0.045 * np.abs(np.sin(a * 4.5)) ** 0.5 * -1; r_ = mix(r_, me, np.maximum(ss(0.0, 0.012, t - fl) * 0.85, ss(0.03, 0.015, np.abs(np.hypot((np.mod(a, 0.7) - 0.35) * 0.45, t - 0.85) - 0.05)) * (np.mod(a, 0.7) < 0.42)))
            return b.layer(body, ((LEGS, wr), (HEAD, mix(li, wr, ss(0.4, 0.6, np.sin(b.z * 62 + b.x * 14 + 1.5)) * 0.9)), (CLOTH, np.where(b.z > m.HD.z - 0.02, cl, wr)), (WRAPS, wr), (PLATE, pl), (METAL, me), (TABARD, r_), (FUR, r_), (EYE, li)))
        K.save_tex(coat(tones[1]), f'{K.OUT}/{form_()}-ameer_texture.png'); return coat(tones[0])
    vary('outfolk', lambda M: M.ethereal(True), dress, paint, drop, (1, 'HEAD'), 0.5)
@ours
def haramad(): etherealman((dict(dim=(196, 206, 226), lit=(255, 252, 248), wrap=((40, 36, 37), (92, 84, 84), (144, 134, 132)), cloth=((10, 11, 13), (32, 34, 38), (62, 64, 68)), hand=0.55, side=((8, 10, 16), (20, 25, 34), (40, 46, 56)), plate=((14, 14, 13), (36, 36, 32), (62, 61, 55)), trim=((40, 40, 41), (142, 141, 142))), dict(dim=(150, 222, 240), lit=(244, 255, 255), wrap=((52, 72, 82), (112, 138, 150), (172, 194, 202)), cloth=((9, 27, 21), (22, 56, 43), (52, 88, 70)), hand=0.85, side=((25, 30, 41), (54, 63, 80), (90, 100, 118)), plate=((17, 31, 20), (45, 66, 43), (82, 104, 74)), trim=((76, 76, 75), (190, 190, 187)))))

@ours
def loklira():      # Lok'lira the Crone: the vrykul shield-maiden's own body (vrykul.py's, run as far as her gear) in a plum gown, a laced bodice, furs, a purple cape and a girdle of green stones
    here = os.path.dirname(os.path.abspath(__file__)); src = open(f'{here}/vrykul.py').read(); src = src[:src.index('\nskirts = []\n')]; argv = sys.argv; sys.argv = argv[:-1] + ['rarevrykulqueen']; G = {'__file__': f'{here}/vrykul.py', '__name__': 'vrykul'}
    try: exec(compile(src, 'vrykul.py', 'exec'), G)
    finally: sys.argv = argv
    from types import SimpleNamespace
    q = SimpleNamespace(**G); bits, tg = q.bits, lambda p, d, L, w, pid, bone='chest', part=None, **k: K.tongue(part or q.bits, V(p), V(d), L, w, pid, bone, **{**dict(sides=6, rings=6), **k}); CH, HP, HD, HC, hs, hp = q.CH, q.HP, q.HD, q.HC, q.hs, q.hp_; WZ = HP.z + 0.12
    q.hair.verts.clear(), q.hair.faces.clear(), q.hair.pid.clear(), q.hair.g.clear(), q.hair.bone.clear(); shed(bits, lambda p, bone, c: True); [K.ellipsoid(bits, K.hit(q.htree, q.hp_(0.066 * s, -2, -0.012), V((0, 1, 0)))[0] + V((0, 0.006, 0)), (0.036 * q.hs, 0.017 * q.hs, 0.02 * q.hs), EYE, 'head', rot=rot((0, 1, 0), 0.22 * s), seg=10, rings=6, g=1) for s in (1, -1)]
    m = SimpleNamespace(bits=bits); wrap = lambda bone, t, off, h, th, pid, bulge=0.0, sides=14: (lambda c, d, r: q.ring(bits, c, d, r + off, h, th, pid, bone, sides=sides, bulge=bulge))(*q.around(bone, t))
    # her hair: a cap parted in the middle, straight locks to her shoulders, one before each ear to the collar; a steel circlet to a point
    K.ellipsoid(q.hair, hp(0, 0.035, 0.07), (0.183 * hs, 0.203 * hs, 0.186 * hs), HAIR, 'head', seg=16, rings=9, g=0.4)
    for i in range(13): a = 0.95 + (math.tau - 1.9) * i / 12; tg(hp(0.142 * math.sin(a), 0.035 - 0.158 * math.cos(a), 0.15), (0.32 * math.sin(a), -0.32 * math.cos(a), -1), 0.4 if abs(a - math.pi) < 1.2 else 0.46, 0.058, HAIR, 'head', q.hair, bend=V((0, 0, -1)), bendk=1.6, flat=0.6, rings=7, profile=lambda t: 1 - 0.75 * t ** 3)
    for s in (1, -1): tg(hp(0.012 * s, -0.11, 0.222), (0.85 * s, -0.42, -0.32), 0.56, 0.05, HAIR, 'head', q.hair, bend=V((-0.12 * s, 0.12, -1)), bendk=3.4, flat=0.6, rings=9, profile=lambda t: 1 - 0.7 * t ** 2.5); tg(hp(0.15 * s, -0.1, 0.05), (0.06 * s, -0.2, -1), 0.43, 0.036, HAIR, 'head', q.hair, flat=0.6, rings=7)
    cord(m, [hp(math.sin(a) * 0.186, 0.0 - math.cos(a) * 0.2, 0.105 - 0.045 * max(0, 1 - abs(a) / 0.35)) for a in np.linspace(-0.85, 0.85, 9)], 0.014, METAL, 'head', n=15, sides=5); tg(hp(0, -0.196, 0.135), (0, -0.12, -1), 0.085, 0.045, METAL, 'head', flat=0.4, rings=4); K.ellipsoid(bits, hp(0, -0.212, 0.1), (0.014, 0.01, 0.018), GEMS, 'head', seg=7, rings=5, g=1)
    # the furs, high behind her neck, running down to a rose of red leather on either breast
    P = [V((math.sin(a) * 0.245, HD.y + 0.0 - math.cos(a) * 0.2 - (0.035 if abs(a) < 1 else 0), HD.z + 0.035 - 0.1 * max(0, math.cos(a)))) for a in np.linspace(0.75, math.tau - 0.75, 13)]; pipe_ = [0.05, 0.068, 0.082, 0.09, 0.095, 0.098, 0.1, 0.098, 0.095, 0.09, 0.082, 0.068, 0.05]
    cord(m, P, lambda t: float(np.interp(t, np.linspace(0, 1, 13), pipe_)), FUR, 'chest', n=26, sides=9)
    for i in range(15): t = i / 14 * 12; j = min(11, int(t)); p = P[j].lerp(P[j + 1], t - j); o = (p - V((0, HD.y, p.z))).normalized(); [tg(p + o * 0.045 + V((0, 0, 0.05 * k)), o * 0.35 + V((0, 0, -1)), 0.15, 0.075, FUR, flat=0.35, rings=4, bend=-o, bendk=0.7) for k in ((1.2, -0.4) if i % 2 else (0.4,))]
    sw = []
    for s in (1, -1):
        p = P[0 if s > 0 else 12] + V((0.0, -0.05, -0.05)); d = V((0.25 * s, -1, 0.35)); K.lathe(bits, p, d, [(0, 0.0), (0, 0.066), (0.025, 0.07), (0.035, 0.05), (0.028, 0.044), (0.04, 0.036), (0.05, 0.02), (0.05, 0.0)], RUST, 'chest', sides=14)
        # the bodice's stand-up collar, green-black at its edge
        f = lambda x, z, o=0.012: (q.front(z, x * s) or V((x * s, CH.y - 0.15, z))) + V((0, -o, 0)); z = CH.z; cord(m, [f(0.04, z - 0.07), f(0.028, z - 0.01), f(0.034, z + 0.06), f(0.06, z + 0.12), V((0.066 * s, HD.y - 0.085, HD.z - 0.0)), V((0.09 * s, HD.y - 0.05, HD.z + 0.055))], 0.017, TRIM, 'chest', n=14, sides=5); [cord(m, [f(-0.034, z - 0.05 + 0.045 * i, 0.016), f(0.034, z - 0.03 + 0.045 * i, 0.016)], 0.006, STRAP, 'chest', n=3, sides=4) for i in range(3)]
        cord(m, [f(0.045, z - 0.075), f(0.1, z - 0.1), f(0.17, z - 0.085)], 0.016, TRIM, 'chest', n=8, sides=5)
    hem = []
    for a in np.linspace(0, math.tau, 25): u = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(q.btree, V((0, CH.y, CH.z - 0.1)), u); hem.append((loc if loc and abs(loc.x) < 0.2 else V((0, CH.y, CH.z - 0.1)) + u * 0.17) + u * 0.006)
    cord(m, hem, 0.02, TRIM, 'chest', n=37, sides=5)
    for s, x in ((1, 'l'), (-1, 'r')):
        for t, h, pid, off in ((0.62, 0.1, WRAPS, 0.0), (0.52, 0.02, TRIM, 0.004), (0.72, 0.02, TRIM, 0.004)): wrap(f'upperarm.{x}', t, off, h, 0.012, pid)
        c_, d, r = q.around(f'upperarm.{x}', 0.76); [tg(c_ + V((0, r * math.cos(a), r * math.sin(a))), V((0.9 * s, 0.4 * math.cos(a), 0.4 * math.sin(a))), 0.055, 0.03, STRAP, f'upperarm.{x}', flat=0.4, rings=3, sides=5) for a in np.linspace(0, math.tau, 9)[:-1]]; K.lathe(bits, c_ - d * 0.05 + V((0, 0, r)), V((0, 0, 1)), [(0, 0.0), (0, 0.055), (0.018, 0.058), (0.026, 0.035), (0.02, 0.028), (0.034, 0.0)], RUST, f'upperarm.{x}', sides=12)
        # the gauntlets: a wide rolled mouth, tooled leather, a second roll, two green stones set in steel down the back; gloves with the fingers bare
        b0, b1 = q.bh(f'lowerarm.{x}'), q.bt(f'lowerarm.{x}'); D_ = (b1 - b0).normalized(); r = q.around(f'lowerarm.{x}', 0.5)[2]; K.lathe(bits, b0 + D_ * 0.0, D_, [(0, r * 0.95), (-0.01, r + 0.04), (0.03, r + 0.05), (0.07, r + 0.022), (0.12, r + 0.01), (0.22, r + 0.0), (0.235, r + 0.026), (0.275, r + 0.022), (0.285, r * 0.8)], KIT, f'lowerarm.{x}', sides=14, wob=lambda a, t: 1 + 0.05 * math.sin(a * 5 + 1))
        for t, k in ((0.07, 1.0), (0.2, 0.8)):
            p = b0 + D_ * t + V((0, 0, r + 0.02)); K.ellipsoid(bits, p, (0.07 * k, 0.05 * k, 0.022), METAL, f'lowerarm.{x}', seg=4, rings=4, g=0.7); K.ellipsoid(bits, p + V((0, 0, 0.014)), (0.052 * k, 0.036 * k, 0.024), GEMS, f'lowerarm.{x}', seg=4, rings=4, g=0.9)
        h0, h1 = q.bh(f'hand.{x}'), q.bt(f'hand.{x}'); wrap(f'hand.{x}', 0.15, 0.002, 0.07, 0.012, WRAPS); wrap(f'hand.{x}', 0.75, 0.0, 0.05, 0.01, WRAPS)
    # the gown to the floor; over it a skirt of tooled leather to a point before, and the girdle
    gown = q.skirt(WZ + 0.02, WZ - 0.02, 0.5, CLOTH, off=0.02); seat = lambda a: (lambda loc: (loc - V((0, 0, WZ))).length if loc else 0.24)(K.hit(q.wtree, V((0, 0, WZ)) + V((math.sin(a), -math.cos(a), 0)) * 0.6, -V((math.sin(a), -math.cos(a), 0)))[0]); fall = lambda a, z, o: (seat(a) + o) + (0.52 - seat(a)) * max(0, WZ - z) / WZ
    for v in gown.data.vertices: under = v.index >= len(gown.data.vertices) // 2; a = math.atan2(v.co.x, -v.co.y); r = math.hypot(v.co.x, v.co.y); k = fall(a, v.co.z, 0.012 + 0.012 * math.cos(a * 9) * (WZ - v.co.z) - 0.03 * under) / max(r, 1e-4); v.co.x *= k; v.co.y *= k      # (straight from the hips, as WoW's, not a bell)
    f = q.front(WZ); R_ = lambda a: 0.0
    vs, gs, fs = [], [], []; n = 32
    for k in range(n):
        a = math.tau * k / n; u = V((math.sin(a), -math.cos(a), 0)); loc, _ = K.hit(q.wtree, V((0, 0, WZ)) + u * 0.6, -u); r0 = (loc - V((0, 0, WZ))).length if loc else 0.24; L = 0.24 + 0.15 * max(0, math.cos(a)) ** 14 + (0.03 if abs(math.sin(a)) > 0.75 else 0)
        for j in range(4): t = j / 3; vs.append(u * fall(a, WZ - 0.02 - L * t, 0.062) + V((0, 0, WZ - 0.02 - L * t))); gs.append(1 - t)
    fs = [(k * 4 + j, k * 4 + j + 1, ((k + 1) % n) * 4 + j + 1, ((k + 1) % n) * 4 + j) for k in range(n) for j in range(3)]; bits.add(vs, fs, LEATHER, gs, 'hips'); cord(m, [V(vs[(k % n) * 4 + 3]) + V((0, 0, 0.004)) for k in range(n + 1)], 0.016, TRIM, 'hips', n=65, sides=4)
    q.waist(WZ + 0.035, 0.022, 0.13, 0.03, KIT, 'hips'); [q.waist(WZ + 0.035 + dz, 0.026, 0.022, 0.036, TRIM, 'hips') for dz in (-0.065, 0.065)]
    o = f + V((0, -0.075, 0.02)); N_ = [(-0.15, 0.075), (0.15, 0.075), (0.135, -0.04), (0.06, -0.09), (0, -0.14), (-0.06, -0.09), (-0.135, -0.04)]; vs = [o + V((x * k, dy + 0.9 * x * x * (k > 0.5), z_ * k)) for k, dy in ((1, 0.045), (1, 0.01), (0.84, 0.0), (0.8, 0.012)) for x, z_ in N_]; bits.add(vs, [(i * 7 + j, i * 7 + (j + 1) % 7, i * 7 + 7 + (j + 1) % 7, i * 7 + 7 + j) for i in range(3) for j in range(7)] + [tuple(range(21, 28))], METAL, 0.6, 'hips'); cord(m, [vs[7 + j % 7] for j in range(8)], 0.011, TRIM, 'hips', n=29, sides=4); K.lathe(bits, o, V((0, -1, 0)), [(0, 0.05), (0, 0.078), (0.028, 0.072), (0.028, 0.05)], METAL, 'hips', sides=16); K.ellipsoid(bits, o + V((0, -0.012, 0)), (0.053, 0.03, 0.066), GEMS, 'hips', seg=14, rings=8, g=1)
    for s in (1, -1):
        for a in (0.62, 0.98, 1.4, 1.85, 2.35):
            u = V((math.sin(a) * s, -math.cos(a), 0)); loc, _ = K.hit(q.wtree, V((0, 0, WZ + 0.035)) + u * 0.6, -u); p = (loc or f) + u * 0.055; K.ellipsoid(bits, p, (0.026, 0.026, 0.046), METAL, 'hips', seg=8, rings=5, g=0.6); K.ellipsoid(bits, p + u * 0.012, (0.018, 0.018, 0.032), GEMS, 'hips', seg=8, rings=5, g=0.9)
    # the cape: hung from under the furs, its hem in rags at the back of her knees
    cols, rows = 13, 7; vs, gs, fs = [], [], []; top = V((0, CH.y + 0.17, HD.z - 0.03)); rag = (0.0, 0.1, 0.02, 0.13, 0.04, 0.15, 0.06, 0.2, 0.03, 0.12, 0.02, 0.14, 0.0)
    for th in (0, 0.012):
        for i in range(rows):
            t = i / (rows - 1)
            for j in range(cols): u = 2 * j / (cols - 1) - 1; vs.append(top + V((u * (0.2 + 0.05 * t), 0.07 * t + 0.1 * math.sin(t * 3) * 0.4 + 0.02 * math.cos(j * 2.1) * (0.3 + t) - 0.05 * u * u + th, -(0.95 + rag[j]) * t))); gs.append(0.5 + 0.5 * math.cos(j * 2.1))
    Q = rows * cols; fs = [g_ for i in range(rows - 1) for j in range(cols - 1) for a in (i * cols + j,) for g_ in ((a, a + 1, a + cols + 1, a + cols), (Q + a, Q + a + cols, Q + a + cols + 1, Q + a + 1))] + [(i * cols + j, (i + 1) * cols + j, Q + (i + 1) * cols + j, Q + i * cols + j) for i in range(rows - 1) for j in (0, cols - 1)]; bits.add(vs, fs, TABARD, gs, 'chest'); N.panel(bits, [top + V((0, 0.022, -0.02)), top + V((0, 0.035, -0.08)), top + V((0, 0.05, -0.18))], 0.13, 0.012, RUST, 'chest', taper=0.95)
    def paint(b):
        T = ((128, 86, 60), (164, 120, 88), (204, 164, 128)); sk = C3(b, T, 3.0); z = b.z - CH.z; ax = b.ax; fr = b.y < CH.y; u = q.bh('upperarm.l')
        tat = ss(0.05, 0.02, np.abs(np.sin(ax * 34 + 3 * np.sin(b.y * 26)))) * (ax > u.x + 0.04) * (ax < u.x + 0.17) * (b.nrm[..., 2:3] > 0 if hasattr(b, 'nrm') else 1); sk1 = mix(sk, rgb(130, 82, 48) * b.occ, tat * 0.55)
        brd = C3(b, ((30, 16, 16), (70, 38, 34), (112, 66, 54)), 5.0); brd = mix(brd, rgb(142, 70, 50) * b.occ, np.exp(-(((ax - 0.095) / 0.06) ** 2 + ((z - 0.0) / 0.06) ** 2)) * fr * 0.75); brd = mix(brd, C3(b, ((22, 20, 32), (46, 42, 62), (74, 68, 90))), ss(CH.y - 0.02, CH.y + 0.06, b.y)); brd = mix(brd, brd * 0.45, ss(0.012, 0.006, np.abs(z - 0.075 - 0.02 * np.sin(ax * 60))) * 0.7)
        gap = (ax < 0.034 + 0.12 * np.clip(z - 0.05, 0, 1)) & fr & (z > -0.08); under = z < 0.03; bod = np.where((ax < u.x - 0.11) & (z > -0.105) & (b.z < HD.z + 0.02), np.where(gap, np.where(under, C3(b, ((60, 30, 10), (128, 70, 28), (170, 104, 46))), sk), brd), sk1)
        bod = np.where(b.z < WZ, C3(b, ((40, 22, 14), (90, 50, 30), (130, 80, 50))), bod); glove = ax > q.bh('hand.l').x - 0.03; hn = q.bt('hand.l').x; bod = np.where(glove, np.where(ax < hn - 0.01, C3(b, ((14, 14, 20), (34, 34, 46), (58, 58, 76))), C3(b, ((70, 40, 26), (132, 84, 56), (176, 124, 88)))), bod)
        hz = (b.z - HC.z) / hs; hx = ax / hs; hy = (b.y - HC.y) / hs; face = ss(-0.02, -0.1, hy); hd = mix(sk * 1.04, rgb(70, 30, 18), np.exp(-(((hx - 0.072) / 0.052) ** 2 + ((hz + 0.008) / 0.028) ** 2)) * face * 0.8); hd = mix(hd, rgb(66, 40, 14), np.exp(-((hz - 0.045 - 0.24 * (hx - 0.05)) / 0.01) ** 2) * ss(0.01, 0.03, hx) * ss(0.145, 0.12, hx) * face * 0.95); hd = mix(hd, rgb(150, 84, 66), np.exp(-((hx / 0.045) ** 2 + ((hz + 0.115) / 0.014) ** 2)) * face * 0.7); hd = mix(hd, rgb(120, 74, 50), np.exp(-((hx - 0.085 - 0.3 * np.abs(hz + 0.08)) / 0.012) ** 2) * (hz < -0.04) * (hz > -0.14) * face * 0.35); hd = np.where((hz > 0.13) | (hy > 0.03) & (hx < 0.15), rgb(48, 34, 10) * b.occ, hd)
        a = np.arctan2(b.x, -b.y); gn = C3(b, ((18, 11, 14), (42, 26, 31), (66, 43, 49)), 3.0) * (0.72 + 0.4 * (0.5 + 0.5 * np.sin(a * 13 + 1.5 * np.sin(b.z * 3)))); tool = ss(0.1, 0.03, np.abs(np.sin(b.x * 26 + 2.2 * np.sin(b.z * 30)) * np.cos(b.z * 24 + 2.0 * np.sin(b.x * 22 + b.y * 9)))); lea = C3(b, ((26, 16, 10), (62, 40, 27), (92, 64, 44)), 5.0); lea = mix(lea, lea * 0.5, tool * 0.75)
        kit = C3(b, ((20, 14, 9), (52, 37, 24), (84, 62, 42)), 7.0); kit = mix(kit, kit * 0.45, ss(0.14, 0.05, np.abs(np.sin(b.x * 30 + 2.2 * np.sin(b.y * 34)) * np.cos(b.y * 28 + 2 * np.sin(b.x * 26 + b.z * 9)))) * 0.8); kit = np.where(b.z < WZ + 0.11, np.where(b.ax < 0.45, C3(b, ((34, 28, 24), (82, 72, 64), (126, 112, 100))), kit), kit); grn = C3(b, ((16, 18, 10), (40, 42, 26), (66, 68, 44))); band = np.where(np.sin(b.y * 60 + b.z * 60) * np.sin(ax * 90) > 0.2, rgb(110, 78, 92), rgb(34, 28, 42)) * b.occ
        band = np.where(ax > q.bh('hand.l').x - 0.05, C3(b, ((12, 12, 20), (34, 34, 50), (58, 58, 80))), band); cp = C3(b, ((22, 6, 24), (54, 18, 54), (84, 36, 80)), 3.0) * (0.6 + 0.5 * b.g); fur = HR3(b, ((40, 40, 43), (84, 84, 88), (130, 130, 133)))
        return b.layer(bod, ((LEGS, C3(b, ((24, 26, 38), (56, 60, 80), (90, 94, 116)))), (HEAD, hd), (HAIR, HR3(b, ((36, 28, 10), (82, 68, 28), (126, 108, 52)))), (FUR, fur), (CLOTH, gn), (LEATHER, lea), (KIT, kit), (TRIM, grn), (WRAPS, band), (TABARD, cp), (RUST, np.where(b.z > CH.z + 0.1, C3(b, ((36, 14, 18), (72, 30, 36), (112, 62, 66)), 4.0), C3(b, ((54, 32, 22), (110, 70, 48), (150, 104, 74))))), (METAL, MT(b, (44, 42, 44), (132, 128, 124))), (GEMS, mix(rgb(56, 112, 98), rgb(170, 222, 200), np.clip(b.g, 0, 1) * ss(-0.05, 0.05, np.sin(b.x * 70 + b.z * 50)) * 0.6 + 0.2)), (STRAP, C3(b, ((60, 36, 18), (132, 88, 52), (184, 138, 92)))), (EYE, rgb(255, 176, 50) * one(b))))
    for a in q.head.data.attributes['pid'].data: a.value = HEAD
    N.finish(form_(), [q.body, *q.legs, q.head, q.hair.build(), bits.build(), gown], paint, glow=[EYE], strength=0.7)
def band(m, pts, w, pid, bone, off=0.02, th=0.05):      # a strap laid close over the body through (angle round him, height) points
    C = [(p, q) for a, z in pts for p, q in (m.at(a, z),) if p]; vs, fs = [], []
    for i, (p, q) in enumerate(C):
        t = (C[min(i + 1, len(C) - 1)][0] - C[max(i - 1, 0)][0]).normalized(); n = V((q.x, q.y, 0)).normalized(); b_ = t.cross(n).normalized()
        for sx, h in ((-1, off - th), (-1, off), (0, off + 0.012), (1, off), (1, off - th)): vs.append(p + b_ * sx * w / 2 + n * h)
    fs = [(i * 5 + j, i * 5 + (j + 1) % 5, i * 5 + 5 + (j + 1) % 5, i * 5 + 5 + j) for i in range(len(C) - 1) for j in range(5)] + [(0, 1, 2, 3, 4), tuple(len(vs) - 5 + j for j in (4, 3, 2, 1, 0))]; m.bits.add(vs, fs, pid, 0.5, bone); return [p for p, q in C]
def fringe(m, bone, t, off, L, w, pid, way=1, n=15, out=0.35, seed=0, flat=0.35, rings_=4):      # torn cloth or feathers standing out round a limb
    c_, d, r = m.on(bone, t); e = d.orthogonal().normalized(); g = d.cross(e)
    for i in range(n): a = i * math.tau / n + seed; o = e * math.cos(a) + g * math.sin(a); m.tg(c_ + o * (r + off), o * out + d * way, L * (0.75 + 0.45 * ((i * 7 + seed) % 5) / 4), w, pid, bone, flat=flat, rings=rings_, sides=5)
def bared(M, m):      # all he wears in the raid laid by
    [bpy.data.objects.remove(o) for o in m.extra]; m.extra.clear()
def scales(b, d, l): u = np.arctan2(b.x, -b.y) * 13; z = b.z * 21; k = np.floor(z); f = z - k; h = np.abs(((u + 0.5 * (k % 2)) % 1) - 0.5) * 2; return mix(rgb(*d), rgb(*l), ss(0.05, 0.9, f - 0.45 * h * h + 0.25)) * (0.5 + 0.5 * b.occ)
def edgewise(d, w): return ss(w, w * 0.55, np.abs(d))
def seat(m, a, z): u = V((math.sin(a), -math.cos(a), 0)); o = V((0, m.HP.y, z)); h = K.hit(m.wtree, o + u * 1.2, -u)[0]; return (h - o).length if h else 0.4      # how far out the hips stand that way, legs and all
EVERY = lambda M, m: lambda p, bone, c: True

@ours
def thorim():      # Thorim on the Storm Peaks, on the body he has in Ulduar: fair-haired in a winged circlet, blue plate edged in steel, light in its domes, a red scrolled stole
    def dress(M, m):
        bared(M, m); hp, tg, CH, HP, SP, HD = m.hp, m.tg, m.CH, m.HP, m.SP, m.HD; m.eyes(0.05, 0.024, (0.034, 0.014, 0.018), -0.2)
        m.ball(hp(0, 0.03, 0.075), (0.155 * m.hs, 0.175 * m.hs, 0.165 * m.hs), HAIR, 'head', g=0.4, seg=16, rings=10)
        for i in range(13): a = 0.85 + (math.tau - 1.7) * i / 12; tg(hp(0.13 * math.sin(a), 0.035 - 0.15 * math.cos(a), 0.12), (0.45 * math.sin(a), -0.45 * math.cos(a), -0.8), 0.5 + 0.08 * (i % 2), 0.1, HAIR, part=m.hair, flat=0.55, rings=7, bend=V((0.25 * math.sin(a), -0.3 * math.cos(a), -0.7)), bendk=1.0, profile=lambda t: 1 - 0.7 * t ** 2.5)
        for s in (1, -1):
            tg(hp(0.015 * s, -0.12, 0.205), (0.8 * s, -0.4, -0.25), 0.62, 0.085, HAIR, part=m.hair, flat=0.55, rings=9, bend=V((-0.1 * s, 0.1, -1)), bendk=2.8, profile=lambda t: 1 - 0.7 * t ** 2.5); tg(hp(0.13 * s, -0.09, 0.0), (0.25 * s, -0.4, -1), 0.36, 0.075, HAIR, part=m.hair, flat=0.5, rings=6)
            # the wings of the circlet, a bolt of light down each
            o = hp(0.165 * s, -0.085, 0.045); tg(o, (0.32 * s, 0.05, 1), 0.52, 0.15, KIT, 'head', flat=0.3, rings=7, bend=V((-0.35 * s, 0.1, 1)), bendk=0.6, profile=lambda t: 0.6 + 0.9 * t if t < 0.35 else 0.92 - 1.4 * (t - 0.35)); tg(o + V((0, 0, 0.02)), (-0.1 * s, -0.45, -1), 0.26, 0.09, KIT, 'head', flat=0.3, rings=5)
            Z = [(0.215, -0.09, 0.27), (0.205, -0.12, 0.17), (0.235, -0.07, 0.165), (0.2, -0.13, 0.055), (0.215, -0.085, 0.05), (0.175, -0.14, -0.05)]; cord(m, [hp((x + 0.012) * s, y - 0.01, z) for x, y, z in Z for _i in (0, 1)], 0.017, M.GLOW, 'head', n=31, sides=4)
        cord(m, [hp(math.sin(a) * 0.165, 0.0 - math.cos(a) * 0.192, 0.07 - 0.02 * math.cos(a)) for a in np.linspace(-1.35, 1.35, 9)], 0.034, KIT, 'head', n=17, sides=5); tg(hp(0, -0.195, 0.07), (0, -0.25, -1), 0.17, 0.05, KIT, 'head', flat=0.45, rings=4)
        # the cowl of the stole, its two scrolled tails, steel at the ends
        lathe(m, HD + V((0, 0.0, -0.17)), (0, -0.2, 1), [(0, 0.44), (0.03, 0.43), (0.09, 0.37), (0.16, 0.31), (0.24, 0.27), (0.2, 0.2)], TABARD, 'chest', 22); ring(m.bits, HD + V((0, -0.005, -0.155)), V((0, -0.2, 1)), 0.425, 0.05, 0.03, METAL, 'chest', sides=22)
        for s in (1, -1):
            zs = np.linspace(CH.z + 0.24, HP.z - 0.24, 9); P = []; y = 9
            for z in zs: p = m.front(0.36 * s * (1 - 0.0 * z), z); y = min(y, (p.y if p else y)); P.append(V((0.38 * s, y - 0.1 - 0.1 * float(K.ss(CH.z, HP.z + 0.2, z)), z)))
            N.panel(m.bits, P, 0.145, 0.03, RUST, 'chest', taper=-0.12); q = P[-1]; [cord(m, [o + V((w * (1 + 0.12 * i / 8), -0.018, 0)) for i, o in enumerate(P)], 0.018, METAL, 'chest', n=10, sides=4) for w in (-0.145, 0.145)]
            for k in range(5):      # a scroll in each length of it, turned left and right
                t = 0.9 + 1.55 * k; o = P[int(t)].lerp(P[min(8, int(t) + 1)], t % 1); cord(m, [o + V((sg * (0.012 + 0.0115 * a) * math.cos(a), -0.05, (0.012 + 0.0115 * a) * math.sin(a) * 1.15)) for sg in ((1 if k % 2 else -1) * s,) for a in np.linspace(0.4, 7.2, 13)], 0.015, METAL, 'chest', n=18, sides=4)
            m.bits.add([q + V((x, d_, z)) for d_ in (-0.05, 0.05) for x, z in ((-0.19, 0.03), (0.19, 0.03), (0.21, -0.1), (0.1, -0.075), (0, -0.12), (-0.1, -0.075), (-0.21, -0.1))], [tuple(range(7)), tuple(range(13, 6, -1))] + [(i, 7 + i, 7 + (i + 1) % 7, (i + 1) % 7) for i in range(7)], METAL, 0.6, 'chest')
        # the slung belt and its square buckle; the wide girdle and its light
        z = CH.z; band(m, [(a, z + 0.2 - 0.34 * ((a + 0.95) / 2.2)) for a in np.linspace(-0.95, 1.25, 11)], 0.15, LEATHER, 'chest', 0.03); band(m, [(math.pi + a, z - 0.16 + 0.42 * ((a + 1.1) / 2.2)) for a in np.linspace(-1.1, 1.1, 11)], 0.15, LEATHER, 'chest', 0.03); f = (m.at(0.18, z + 0.02)[0] or CH) + V((0, -0.06, 0)); ring(m.bits, f, V((0, -1, 0.05)), 0.09, 0.05, 0.035, METAL, 'chest', sides=4)
        N.girdle(m.bits, m.btree, CH.z - 0.06, 0.0, 0.05, 0.035, METAL, 'chest', far=0.75); rb = [max(seat(m, a, HP.z + dz) for dz in (0.1, 0.2, 0.32)) for a in (k * math.tau / 28 for k in range(28))]; hoop = lambda z_, h_, o_, t_, pid_: m.bits.add([V((0, HP.y, 0)) + V((math.sin(k * math.tau / 28), -math.cos(k * math.tau / 28), 0)) * (rb[k] + o_ + dr) + V((0, 0, HP.z + z_ + dz)) for k in range(28) for dz, dr in ((-h_ / 2, 0), (-h_ / 2, t_), (h_ / 2, t_), (h_ / 2, 0))], [(k * 4 + j, k * 4 + (j + 1) % 4, (k + 1) % 28 * 4 + (j + 1) % 4, (k + 1) % 28 * 4 + j) for k in range(28) for j in range(4)], pid_, 0.5, 'hips'); hoop(0.24, 0.26, -0.03, 0.05, LEATHER); [hoop(z_, 0.055, -0.02, 0.07, METAL) for z_ in (0.11, 0.37)]; f = V((0, HP.y - rb[0] - 0.04, HP.z + 0.25)); d = V((0, -1, 0)); lathe(m, f, d, [(0, 0.21), (0.035, 0.21), (0.05, 0.165), (0.03, 0.15), (0.03, 0.0)], METAL, 'hips', 16); m.ball(f + d * 0.03, (0.135, 0.055, 0.135), M.GLOW, 'hips', g=1)
        for y_ in (-1, 1):      # the straps of the apron, studded, before and behind
            for i in range(5):
                x = (i - 2) * 0.125; p = V((x, HP.y + y_ * (0.0 + seat(m, math.pi * (y_ > 0), HP.z + 0.04)), HP.z + 0.1)); L = 0.5 - 0.05 * abs(i - 2); N.panel(m.bits, [p + V((x * 0.18 * t, y_ * (0.09 + 0.12 * t), -L * t)) for t in np.linspace(0, 1, 5)], 0.057, 0.02, STRAP, 'hips', taper=-0.05); m.ball(p + V((x * 0.18, y_ * 0.235, -L + 0.06)), (0.042, 0.03, 0.042), METAL, 'hips', g=1, seg=8, rings=5)
        for s in (1, -1):      # three lapped plates on either hip
            for i in range(3):
                vs, n = [], 7
                for j, (dz, o) in enumerate(((0.0, 0.05), (-0.2, 0.13), (-0.235, 0.15), (-0.235, 0.1))):
                    for k in range(n): a = s * (0.62 + 1.9 * k / (n - 1)); q = V((math.sin(a), -math.cos(a), 0)); vs.append(V((0, HP.y, 0)) + q * (max(seat(m, a, HP.z + 0.1), seat(m, a, HP.z - 0.05)) + o + 0.03 * i) + V((0, 0, HP.z + 0.2 - 0.13 * i + dz)))
                m.bits.add(vs[:2 * n], [(j * n + k, j * n + k + 1, (j + 1) * n + k + 1, (j + 1) * n + k) for j in range(1) for k in range(n - 1)], PLATE, 0.6, 'hips'); cord(m, vs[n:2 * n], 0.028, METAL, 'hips', n=13, sides=5)
        n = 36; vs, gs = [], []      # the shirt of scales, hanging in points
        for k in range(n):
            a = math.tau * k / n; u = V((math.sin(a), -math.cos(a), 0)); r0 = max(seat(m, a, HP.z + dz) for dz in (0.1, 0.0, -0.1)); L = 0.56 + (0.07 if k % 3 == 1 else 0)
            for j in range(5): t = j / 4; vs.append(V((0, HP.y, 0)) + u * (r0 + 0.02 + 0.05 * t) + V((0, 0, HP.z + 0.12 - L * t))); gs.append(t)
        m.bits.add(vs, [(k * 5 + j, k * 5 + j + 1, ((k + 1) % n) * 5 + j + 1, ((k + 1) % n) * 5 + j) for k in range(n) for j in range(4)] + [(k * 5 + j, ((k + 1) % n) * 5 + j, ((k + 1) % n) * 5 + j + 1, k * 5 + j + 1) for k in range(n) for j in (3,)], CLOTH, gs, 'hips')
        for s, x in SIDES:
            for i, (pid, dx, dz, R_) in enumerate(((METAL, 0.16, -0.06, (0.36, 0.38, 0.17)), (PLATE, 0.13, 0.03, (0.33, 0.35, 0.17)), (METAL, 0.08, 0.09, (0.29, 0.31, 0.15)), (PLATE, 0.05, 0.13, (0.26, 0.28, 0.15)))): m.shell(s, x, (dx, 0, dz), R_, pid, 0.4 + 0.12 * i, 0.5, bone=f'upperarm.{x}')
            m.shell(s, x, (0.07, -0.05, 0.2), (0.19, 0.21, 0.1), M.GLOW, 0.5, 1, bone=f'upperarm.{x}'); fringe(m, f'upperarm.{x}', 0.42, 0.0, 0.2, 0.1, WRAPS, n=13)
            rings(m, f'upperarm.{x}', (0.8,), 0.012, 0.15, 0.035, LEATHER, 13); m.cuff(f'lowerarm.{x}', 0.35, 0.92, 0.05, 0.06, LEATHER, th=0.04, sides=12); rings(m, f'lowerarm.{x}', (0.33, 0.94), 0.05, 0.075, 0.05, METAL, 12); fringe(m, f'lowerarm.{x}', 0.3, 0.0, 0.14, 0.09, WRAPS, -1, 12); fringe(m, f'lowerarm.{x}', 0.96, 0.0, 0.14, 0.09, WRAPS, 1, 12); c_, d, r = m.on(f'lowerarm.{x}', 0.63); m.ball(c_ + V((0, 0, r + 0.075)), (0.115, 0.12, 0.05), METAL, f'lowerarm.{x}', g=0.6); m.ball(c_ + V((0, 0, r + 0.095)), (0.09, 0.095, 0.052), M.GLOW, f'lowerarm.{x}', g=1)
            fringe(m, f'upperleg.{x}', 0.82, 0.0, 0.16, 0.1, WRAPS, -1, 14); m.cuff(f'lowerleg.{x}', -0.14, 0.52, 0.12, 0.06, PLATE, th=0.05, sides=14); m.cuff(f'lowerleg.{x}', 0.5, 1.02, 0.045, 0.05, KIT, th=0.04, sides=14); rings(m, f'lowerleg.{x}', (-0.14, 0.5, 0.76), 0.1, 0.06, 0.04, METAL, 14); c_, d, r = m.on(f'lowerleg.{x}', 0.12); m.ball(c_ + V((0, -r - 0.13, 0)), (0.185, 0.05, 0.2), METAL, f'lowerleg.{x}', g=0.6); m.ball(c_ + V((0, -r - 0.155, 0)), (0.15, 0.055, 0.165), M.GLOW, f'lowerleg.{x}', g=1); c_, d, r = m.on(f'lowerleg.{x}', 0.3); cord(m, [c_ + V((0, r + 0.12, 0.2)), c_ + V((0, r + 0.13, 0.0)), c_ + V((0, r + 0.1, -0.16))], 0.03, METAL, f'lowerleg.{x}', n=6, sides=5)
        M.boots(m, KIT, 0.95)
        for s, x in SIDES: f_ = bh(f'foot.{x}'); ring(m.bits, V((f_.x, f_.y - 0.2, 0.1)), V((0, -1, 0.35)), 0.17, 0.05, 0.03, METAL, f'foot.{x}', sides=12)
    def paint(M, m, b):
        CH, HP = m.CH, m.HP; sk = C3(b, ((66, 58, 48), (118, 106, 88), (160, 148, 126)), 3.0); sk = M.muscle(b, m, sk, rgb(70, 50, 38), 0.4); crk = ss(0.03, 0.01, np.abs(b.noise(4.0, 2, 7) - 0.5)); sk = mix(sk, sk * 0.7, crk * 0.5)
        pl = MT(b, (16, 18, 34), (72, 84, 128)); pl = mix(pl, rgb(70, 46, 78) * b.occ, ss(0.45, 0.7, b.noise(1.6, 2, 5)) * 0.5); st = MT(b, (56, 60, 68), (170, 178, 186)); sc = scales(b, (8, 10, 20), (54, 62, 92)); u = bh('upperarm.l').x
        body = np.where(b.ax < u - 0.02, np.where(b.z > CH.z - 0.03 - 0.12 * (b.ax < 0.0), pl, sc), sk); body = np.where((b.ax < u - 0.02) & (np.abs(b.z - CH.z - 0.03) < 0.022), st, body)
        x = b.ax - 0.38; edge = np.maximum(edgewise(np.abs(x) - 0.095, 0.014), ss(0.12, 0.13, np.abs(x))); q = b.z * 5.6; k = np.floor(q); fz = (q - k - 0.5) / 5.6; side = np.where(k % 2 > 0, 1, -1); r = np.hypot(x * 1.0, fz * 1.0); th = np.arctan2(fz, x * side); curl = np.maximum(edgewise(np.sin((th + r * 85) / 2), 0.36) * (r < 0.076), ss(0.018, 0.012, r)); rd = C3(b, ((34, 14, 12), (76, 34, 29), (108, 58, 50)), 4.0); stole = mix(rd, rgb(140, 134, 132) * b.occ, np.clip(edge + curl * 0.8, 0, 1))
        cow = mix(rd, rgb(146, 138, 134) * b.occ, 0); lea = C3(b, ((30, 18, 10), (76, 48, 28), (112, 78, 50)), 5.0); tool = edgewise(np.sin(b.x * 24 + b.z * 14 + 2 * np.sin(b.z * 22 - b.x * 8)), 0.25); lea = mix(lea, lea * 0.55, tool * 0.7)
        strap = mix(C3(b, ((34, 20, 11), (84, 54, 32), (120, 84, 54)), 5.0), lea * 0.6, edgewise(np.sin(b.z * 30 + 2 * np.sin(b.x * 50)), 0.3) * 0.6); dk = MT(b, (14, 14, 26), (56, 62, 92)); dk = mix(dk, rgb(38, 26, 40) * b.occ, ss(0.5, 0.65, b.noise(2.0, 2, 6)) * 0.6)
        red = mix(rgb(56, 22, 16), rgb(104, 46, 36), b.g) * (0.6 + 0.4 * b.occ); hd = M.facepaint(b, m, sk, rgb(40, 40, 34), rgb(110, 76, 60))
        return b.layer(body, ((LEGS, np.where(b.z < bh('lowerleg.l').z - 0.05, dk, sk)), (HEAD, hd), (HAIR, HR3(b, ((82, 58, 44), (142, 112, 92), (188, 160, 138)))), (KIT, dk), (PLATE, pl), (METAL, st), (CLOTH, sc), (TABARD, cow), (RUST, stole), (WRAPS, red), (LEATHER, lea), (STRAP, strap), (M.GLOW, mix(rgb(20, 130, 170), rgb(130, 220, 240), ss(0.3, 0.7, b.noise(3.0, 2, 8)) * 0.6 + 0.2)), (EYE, rgb(60, 220, 250) * one(b))))
    vary('ulduarfolk', lambda M: M.thorim(), dress, paint, EVERY, ('EYE', 'GLOW'), 0.4)

@ours
def freya():      # the Avatar of Freya, on the body she has in Ulduar: olive-skinned, her hair green vines with leaves and violets in it, brown hides edged with fur, blue stones alight
    def dress(M, m):
        bared(M, m); hp, tg, CH, HP, SP, HD = m.hp, m.tg, m.CH, m.HP, m.SP, m.HD; m.eyes(0.05, 0.024, (0.03, 0.013, 0.017), -0.25); hs = m.hs
        m.ball(hp(0, 0.03, 0.065), (0.15 * hs, 0.17 * hs, 0.165 * hs), HAIR, 'head', g=0.4, seg=16, rings=10)
        for i in range(9): a = 1.15 + (math.tau - 2.3) * i / 8; tg(hp(0.125 * math.sin(a), 0.035 - 0.14 * math.cos(a), 0.13), (0.35 * math.sin(a), -0.5 * math.cos(a), -0.6), 0.62 + 0.16 * (i % 3 == 1) - 0.1 * (abs(i - 4) > 2), 0.082, HAIR, part=m.hair, flat=0.75, rings=8, bend=V((0, 0.05, -1)), bendk=1.6, profile=lambda t: 1 - 0.8 * t ** 2)
        for s in (1, -1):
            for i, (L, w) in enumerate(((0.36, 0.05), (0.33, 0.04))): tg(hp((0.02 + 0.05 * i) * s, -0.12 + 0.03 * i, 0.2 - 0.02 * i), ((0.75 + 0.2 * i) * s, -0.4, -0.3), L + 0.1, w, HAIR, part=m.hair, flat=0.6, rings=8, bend=V((-0.05 * s, 0.1, -1)), bendk=2.6)
            for (x, y, z), d, L, b_ in (((0.1, 0.07, 0.19), (0.9 * s, 0.7, 0.45), 0.72, (0.05 * s, 0.35, -1)), ((0.06, 0.12, 0.2), (0.45 * s, 1, 0.5), 0.5, (0.2 * s, 0.6, -0.8)), ((0.13, 0.0, 0.15), (1.0 * s, 0.45, 0.2), 0.6, (0, 0.2, -1))): tg(hp(x * s, y, z), d, L, 0.062, HAIR, part=m.hair, rings=9, bend=V(b_), bendk=2.0, profile=lambda t: 1 - 0.85 * t ** 1.8)
        for p, d in (((0.12, -0.02, 0.2), (0.4, -0.1, 1)), ((-0.05, 0.12, 0.23), (-0.3, 0.3, 1)), ((-0.17, 0.1, 0.09), (-1, 0.3, 0.3)), ((0.17, 0.13, 0.0), (1, 0.5, 0.2)), ((-0.1, 0.22, 0.02), (-0.4, 1, 0.2)), ((0.05, 0.2, 0.14), (0.4, 1, 0.5))): M.quill(m, hp(*p), d, 0.15, 0.07, FIN, 'head', (0.1, -0.3, 1), 0.012, 0.4, 0.8) if hasattr(M, 'quill') else tg(hp(*p), d, 0.15, 0.06, FIN, 'head', flat=0.2, rings=5, profile=lambda t: math.sin(0.25 + 2.7 * t) + 0.1)
        for p in ((0.13, -0.11, 0.13), (-0.06, -0.09, 0.22), (0.16, -0.03, -0.09), (-0.13, 0.1, 0.18), (0.08, 0.2, 0.1)): o = hp(*p); n = (o - hp(0, 0.03, 0.05)).normalized(); e = n.orthogonal().normalized(); g = n.cross(e); [m.ball(o + n * 0.018 + (e * math.cos(a) + g * math.sin(a)) * 0.021, 0.016, GEMS, 'head', g=0.7, seg=6, rings=4) for a in np.linspace(0, math.tau, 6)[:-1]]; m.ball(o + n * 0.028, 0.009, BONE, 'head', g=1, seg=5, rings=3)
        # the bodice: vines worked over it, a stone at the breast; the girdle and its great stone
        fr = lambda x, z, o=0.014: (m.front(x, z) or V((x, CH.y - 0.15, z))) + V((0, -o, 0)); z = CH.z
        for s in (1, -1):
            for P, r_ in ((((0.02, 0.17), (0.05, 0.1), (0.13, 0.06), (0.19, -0.01), (0.15, -0.1), (0.08, -0.13)), 0.014), (((0.01, 0.0), (0.06, 0.0), (0.12, -0.05), (0.1, -0.115)), 0.011), (((0.015, -0.05), (0.05, -0.09), (0.1, -0.17), (0.17, -0.22)), 0.015)): cord(m, [fr(x * s, z + dz) for x, dz in P], r_, TRIM, 'chest', n=15, sides=5)
            band(m, [(a * s, z - 0.17 - 0.14 * (a - 0.75)) for a in np.linspace(0.75, 2.4, 7)], 0.05, TRIM, 'spine', 0.012, 0.03); cord(m, [(m.at(math.pi - a * s, z - 0.13 - 0.2 * a)[0] or CH) + V((0, 0.012, 0)) for a in np.linspace(0, 0.9, 6)], 0.016, TRIM, 'spine', n=9, sides=5); cord(m, [HD + V((0.12 * s, -0.045, -0.035)), HD + V((0.07 * s, -0.1, -0.06)), fr(0.0, z + 0.165)], 0.014, TRIM, 'chest', n=9, sides=5)
        p = fr(0, z + 0.03, 0.01); m.ball(p, (0.028, 0.02, 0.052), TRIM, 'chest', g=0.6); m.ball(p + V((0, -0.012, 0)), (0.02, 0.018, 0.04), M.GLOW, 'chest', g=1); [N.girdle(m.bits, m.wtree, HP.z + z_, 0.0, h_, t_, pid_, 'hips', cy=HP.y) for z_, h_, t_, pid_ in ((0.185, 0.1, 0.04, KIT), (0.13, 0.024, 0.052, TRIM), (0.24, 0.024, 0.052, TRIM))]; f = V((0, HP.y - seat(m, 0, HP.z + 0.185) - 0.055, HP.z + 0.19)); d = V((0, -1, 0.05)); ring(m.bits, f, d, 0.07, 0.035, 0.022, TRIM, 'hips', sides=14); m.ball(f + d * 0.012, (0.076, 0.04, 0.076), M.GLOW, 'hips', g=1); [tg(f + V((0.03 * s, 0, 0.075)), (0.5 * s, -0.1, 1), 0.08, 0.026, TRIM, 'hips', rings=4) for s in (1, -1)]; [ring(m.bits, p_ + q_ * 0.05, q_, 0.018, 0.014, 0.01, TRIM, 'hips', sides=8) for a in (-1.2, -0.8, 0.8, 1.2) for p_, q_ in (m.at(a, HP.z + 0.17),) if p_]
        # the hide: wrapped close, long to a point before and behind, fur at its hem
        n = 32; vs, gs = [], []; Lh = lambda a: 0.34 + 0.4 * abs(math.cos(a)) ** 2.2
        for k in range(n):
            a = math.tau * k / n; u = V((math.sin(a), -math.cos(a), 0)); r0 = max(seat(m, a, HP.z + dz) for dz in (0.16, 0.08, 0.0))
            for j in range(6): t = j / 5; vs.append(V((0, HP.y, 0)) + u * (r0 + 0.02 + 0.07 * math.sin(min(1, t * 1.6) * 1.57) + 0.02 * t) + V((0, 0, HP.z + 0.16 - Lh(a) * t))); gs.append(t)
        m.bits.add(vs, [(k * 6 + j, k * 6 + j + 1, ((k + 1) % n) * 6 + j + 1, ((k + 1) % n) * 6 + j) for k in range(n) for j in range(5)] + [(k * 6 + j, ((k + 1) % n) * 6 + j, ((k + 1) % n) * 6 + j + 1, k * 6 + j + 1) for k in range(n) for j in range(1, 5)], CLOTH, gs, 'hips')
        for k in range(n * 3 // 2): a = math.tau * k / (n * 1.5); i = k * 2 / 3; p = V(vs[(int(i) % n) * 6 + 5]).lerp(V(vs[((int(i) + 1) % n) * 6 + 5]), i % 1); u = V((math.sin(a), -math.cos(a), 0)); tg(p + V((0, 0, 0.03)) + u * 0.004, u * 0.25 + V((-0.35 * math.sin(2 * a) * 0.6 * math.cos(a), 0, -1)), 0.105 + 0.03 * (k % 3), 0.05, FUR, 'hips', flat=0.35, rings=4, sides=5)
        for s, x in SIDES:
            u = bh(f'upperarm.{x}')
            for j in range(2):
                for i in range(9): a = -1.9 + 3.8 * i / 8; o = V((0, math.sin(a), math.cos(a))); tg(u + V((0.0 + 0.05 * j, 0, 0.0)) * (1 if 0 else 1) + V(((0.02 + 0.05 * j) * s - 0.05 * j, 0, 0.01)) + o * 0.09, V(((0.75 + 0.35 * (i % 2)) * s, 0, 0)) + o * (0.9 - 0.3 * j), 0.2 + 0.05 * ((i + j) % 3), 0.055, FEATHER, f'upperarm.{x}', flat=0.3, rings=5, sides=5, bend=V((0, 0, -0.4)), bendk=0.4)
            m.cuff(f'lowerarm.{x}', -0.02, 0.98, 0.075, 0.012, KIT, th=0.025, sides=13); rings(m, f'lowerarm.{x}', (0.02,), 0.07, 0.04, 0.026, TRIM, 13); rings(m, f'lowerarm.{x}', (0.97,), 0.014, 0.03, 0.02, TRIM, 13); fringe(m, f'lowerarm.{x}', 0.02, 0.055, 0.17, 0.045, FEATHER, -1, 14, 0.45)
            for t, k in ((0.28, 1.0), (0.72, 0.68)): c_, d, r = m.on(f'lowerarm.{x}', t); p = c_ + V((0, 0, r + 0.075 - 0.055 * t)); m.ball(p, (0.09 * k, 0.078 * k, 0.03), TRIM, f'lowerarm.{x}', g=0.6); m.ball(p + V((0, 0, 0.014)), (0.074 * k, 0.062 * k, 0.034), M.GLOW, f'lowerarm.{x}', g=1)
            c_, d, r = m.on(f'lowerarm.{x}', 0.5); [cord(m, [m.on(f'lowerarm.{x}', t)[0] + V((0, e * (m.on(f'lowerarm.{x}', t)[2] + w), 0.03 * math.sin(t * 7))) for t, w in ((0.05, 0.07), (0.3, 0.05), (0.55, 0.045), (0.95, 0.02))], 0.013, TRIM, f'lowerarm.{x}', n=9, sides=5) for e in (1, -1)]
            m.cuff(f'lowerleg.{x}', 0.1, 0.96, 0.04, 0.02, LEATHER, th=0.025, sides=13); rings(m, f'lowerleg.{x}', (0.1,), 0.038, 0.05, 0.026, TRIM, 13); rings(m, f'lowerleg.{x}', (0.62, 0.93), 0.026, 0.026, 0.018, TRIM, 13); fringe(m, f'lowerleg.{x}', 0.12, 0.03, 0.24, 0.05, FEATHER, -1, 15, 0.5, 0.2); c_, d, r = m.on(f'lowerleg.{x}', 0.06); p = c_ + V((0, -r - 0.055, 0)); m.ball(p, (0.082, 0.03, 0.1), TRIM, f'lowerleg.{x}', g=0.6); m.ball(p + V((0, -0.014, 0)), (0.066, 0.034, 0.083), M.GLOW, f'lowerleg.{x}', g=1); cord(m, [p + V((0.03 * s, 0.0, -0.09))] + [o_ + V((dx * s, -r_ - 0.035, 0)) for t_, dx in ((0.35, 0.05), (0.6, -0.03)) for o_, d_, r_ in (m.on(f'lowerleg.{x}', t_),)], 0.013, TRIM, f'lowerleg.{x}', n=8, sides=5)
            f_ = bh(f'foot.{x}'); m.ball((f_.x, f_.y - 0.1, 0.055), (0.09, 0.185, 0.075), SOLE, f'foot.{x}'); [m.ball((f_.x + (k - 2) * 0.031, f_.y - 0.265 + 0.012 * abs(k - 2 + s), 0.03), (0.019, 0.034, 0.026), SOLE, f'toes.{x}', g=0.6, seg=7, rings=5) for k in range(5)]
    def paint(M, m, b):
        CH, HP = m.CH, m.HP; T = ((52, 45, 16), (104, 91, 42), (146, 131, 76)); sk = C3(b, T, 3.0); hand = ss(bh('hand.l').x - 0.05, bh('hand.l').x + 0.05, b.ax); sk = mix(sk, C3(b, ((36, 27, 10), (76, 60, 26), (110, 90, 46))), hand); z = b.z - CH.z; br = C3(b, ((16, 11, 9), (42, 30, 25), (68, 51, 42)), 5.0)
        u = bh('upperarm.l').x; low = np.where(b.y < 0.02, -0.12 - 0.35 * np.clip(b.ax - 0.05, 0, 1) - 0.0 * b.ax, -0.13 - 0.2 * np.abs(np.arctan2(b.x, b.y))); hole = (b.ax > 0.12) & (z < -0.13) & (np.abs(b.y) < 0.1); bod = np.where((b.ax < u - 0.01) & (z > low) & ~hole & (b.z < m.HD.z - 0.04), br, sk)
        cl = C3(b, ((24, 16, 11), (56, 40, 28), (86, 66, 48)), 5.0); a = np.arctan2(b.x, -(b.y - HP.y)); aa = np.minimum(np.abs(a), math.pi - np.abs(a)); t = b.g; line_ = np.maximum(edgewise(t - 0.86, 0.02), edgewise(aa - 0.55 * np.sin(np.clip(t, 0, 1) * 2.6), 0.03) * (t < 0.72)); cl = mix(cl, rgb(84, 78, 34) * b.occ, line_ * 0.95); swirl = edgewise(np.sin(aa * 15 + 2.4 * np.sin(t * 15)) * np.cos(t * 13 + 2 * np.sin(aa * 12)), 0.12) * (t < 0.55) * 0.5; cl = mix(cl, rgb(74, 60, 26) * b.occ, swirl)
        k = np.floor(aa / 0.3); lx = (aa / 0.3 - k - 0.5) * 2; ty = (t - 0.68 - 0.02 * np.cos(k * 2)) / 0.11; rune = (edgewise(lx - 0.5 * np.sin(ty * 2.6 + k * 1.7), 0.3) + edgewise(ty - 0.5 * np.cos(k * 2.3), 0.22) * (np.abs(lx) < 0.55)) * (np.abs(ty) < 0.9) * (np.abs(lx) < 0.8) * (k < 3); cl = mix(cl, rgb(50, 122, 104), np.clip(rune, 0, 1) * 0.85)
        fe = HR3(b, ((44, 38, 36), (104, 94, 90), (166, 154, 148))); hd = M.facepaint(b, m, sk, rgb(50, 40, 10), rgb(118, 72, 34)); x_, z_ = b.ax / m.hs, (b.z - m.HC.z) / m.hs; hd = mix(hd, rgb(60, 48, 16), edgewise(x_ - 0.085 - 0.02 * np.sin(z_ * 50), 0.007) * (z_ < 0.0) * (z_ > -0.12) * (b.front > 0) * 0.6)
        return b.layer(bod, ((LEGS, sk), (HEAD, hd), (HAIR, HR3(b, ((14, 19, 7), (42, 54, 22), (78, 90, 44)))), (FIN, mix(rgb(30, 56, 12), rgb(84, 120, 34), np.clip(b.g, 0, 1)) * (0.7 + 0.3 * b.occ)), (GEMS, rgb(78, 48, 150) * (0.6 + 0.5 * b.g)), (BONE, rgb(220, 200, 120) * one(b)), (CLOTH, cl), (KIT, C3(b, ((26, 14, 26), (66, 42, 62), (100, 72, 94)), 5.0)), (TRIM, C3(b, ((26, 28, 8), (74, 74, 28), (118, 116, 54)), 6.0)), (FUR, fe), (FEATHER, fe), (LEATHER, C3(b, ((17, 11, 11), (44, 31, 30), (70, 52, 50)), 5.0)), (SOLE, C3(b, ((38, 29, 10), (82, 66, 28), (118, 98, 50)))), (M.GLOW, mix(rgb(16, 78, 96), rgb(80, 165, 180), ss(0.3, 0.75, b.noise(6.0, 2, 8)) * 0.6 + 0.2 * b.g)), (EYE, rgb(60, 230, 220) * one(b))))
    vary('ulduarfolk', lambda M: M.freya(), dress, paint, EVERY, ('EYE', 'GLOW'), 0.4)

@ours
def onu():      # Onu, on the body Tendris has: an ancient of Darkshore in autumn: ruffs of orange oak leaves, a beard of them, two lanterns hung from his boughs
    import outfliers; outfliers.OUT = os.path.abspath(sys.argv[2])
    def drop(M, m): return lambda p, bone, c: p in (M.FUR, M.TOOTH) or p == M.SPIKE and (bone or '').startswith(('shin', 'thigh', 'fore', 'jaw', 'chest'))
    def dress(M, m):
        R = np.random.RandomState(8)
        def leaf(p, d, L, bone, n=(0, 0, 1)):      # an oak leaf: lobed, folded down its middle
            d = V(d).normalized(); u = d.cross(V(n)); u = u.normalized() if u.length > 1e-3 else d.orthogonal().normalized(); w = u.cross(d); P = [(0, 0), (0.32, 0.25), (0.42, 0.16), (0.66, 0.36), (0.76, 0.18), (1, 0)]
            vs = [V(p) + d * L * a + u * L * b * k + w * L * 0.12 * (abs(b) * 1.6 - a * a) for k in (1, -1) for a, b in P]; g = R.rand(); m.bits.add(vs, [tuple(range(6)), tuple(range(11, 5, -1))] + [tuple(range(5, -1, -1)), tuple(range(6, 12))], M.FUR, g, bone)
        for s in (1, -1):
            h = K.surface([m.body]).ray_cast(V((0.15 * s, -3, 2.585)), V((0, 1, 0)))[0]; m.tg((h or V((0.15 * s, -0.5, 2.585))) + V((-0.075 * s, -0.012, -0.012)), (s, 0.1, 0.22), 0.15, 0.034, EYE, 'head', flat=0.6, rings=6, profile=lambda t: math.sin(math.pi * min(1, t * 0.9 + 0.08)))
        def ruff(c, r0, r1, h, n, rows, L, bone, up=-0.9):
            for j in range(rows):
                for i in range(n): a = math.tau * (i + 0.5 * (j % 2)) / n + 0.3 * R.rand(); q = V((math.sin(a), math.cos(a), 0)); t = j / max(1, rows - 1); leaf(V(c) + q * (r0 + (r1 - r0) * t) + V((0, 0, h * (1 - t))), q * (0.55 + 0.4 * R.rand()) + V((0.3 * (R.rand() - 0.5), 0.3 * (R.rand() - 0.5), up)), L * (0.8 + 0.5 * R.rand()), bone, q)
        for k in range(44): u = 2 * R.rand() - 1; t = R.rand() * (1 - 0.55 * abs(u)); leaf((0.3 * u * (1 - 0.4 * t), -0.52 + 0.14 * u * u - 0.12 * t, 2.2 + 0.2 * u * u - 0.72 * t), (0.5 * u, -0.6 + 0.5 * R.rand(), -1), 0.24 + 0.1 * R.rand(), 'jaw' if t > 0.2 else 'chest', (0, -1, 0.2))
        for i in range(130):
            a, q = R.rand() * 6.28, R.rand() ** 0.7
            if math.cos(a) < -0.45 and q > 0.72: continue      # (his eyes left clear)
            leaf((0.62 * math.sin(a) * (0.35 + 0.65 * q), 0.06 + 0.4 * math.cos(a) * (0.35 + 0.65 * q), 3.1 - 0.42 * q * q), (math.sin(a) * (0.4 + q), math.cos(a) * (0.4 + q), 0.7 - 1.3 * q), 0.3 + 0.12 * R.rand(), 'head' if q < 0.55 else 'chest', (math.sin(a) * q, math.cos(a) * q, 1))
        for s, x in SIDES:
            ruff((0.57 * s, 0.01, 0.2), 0.26, 0.4, 0.45, 13, 4, 0.27, f'shin.{x}'); ruff((1.2 * s, -0.07, 1.22), 0.2, 0.27, 0.42, 10, 4, 0.25, f'fore.{x}')
            for i in range(6): a = R.rand() * 6.28; m.ball((0.57 * s + 0.4 * math.sin(a), 0.01 + 0.4 * math.cos(a), 0.24 + 0.2 * R.rand()), 0.032, SKULLS, f'shin.{x}', g=1, seg=6, rings=4)
            m.tg((1.12 * s, 0.1, 1.75), (0.7 * s, 0.6, 0.9), 0.42, 0.045, M.SPIKE, f'fore.{x}', rings=5); [leaf(V((1.12 * s, 0.1, 1.75)) + V((0.7 * s, 0.6, 0.9)).normalized() * (0.2 + 0.05 * i), (math.sin(i * 2.4), math.cos(i * 2.4), 0.5), 0.2, f'fore.{x}') for i in range(7)]
            # a bough from either shoulder, bound in rope, its lantern
            P = [V((0.5 * s, 0.14, 2.75)), V((0.8 * s, 0.2, 3.08)), V((1.12 * s, 0.24, 3.3)), V((1.45 * s, 0.24, 3.38))]; cord(m, P, lambda t: 0.1 + 0.05 * t * t, M.SHELL, 'chest', n=12, sides=8); [ring(m.bits, P[1].lerp(P[2], t), P[2] - P[1], 0.1, 0.055, 0.035, RUST, 'chest', sides=9) for t in (0.1, 0.32, 0.54, 0.76, 0.98)]; e = P[3] + V((-0.12 * s, 0, -0.12)); cord(m, [e, e + V((0, 0, -0.42))], 0.012, RUST, 'chest', n=3, sides=4); o = e + V((0, 0, -0.42))
            lathe(m, o, (0, 0, -1), [(0, 0.0), (0.0, 0.03), (0.09, 0.15), (0.105, 0.15), (0.105, 0.0)], GEMS, 'chest', 4); lathe(m, o, (0, 0, -1), [(0.1, 0.0), (0.1, 0.1), (0.27, 0.085), (0.27, 0.0)], LAMP, 'chest', 4); lathe(m, o, (0, 0, -1), [(0.27, 0.0), (0.265, 0.115), (0.31, 0.12), (0.33, 0.0)], TABARD, 'chest', 4); [cord(m, [o + V((math.cos(a) * 0.112, math.sin(a) * 0.112, -0.1)), o + V((math.cos(a) * 0.1, math.sin(a) * 0.1, -0.28))], 0.014, TABARD, 'chest', n=2, sides=4) for q in (K.frame(V((0, 0, -1))),) for a in (math.atan2(V(q[0]).y, V(q[0]).x) + math.pi / 2 * i for i in range(4))]
            [ring(m.bits, V((0.2 * s, 0.05, 2.85)).lerp(V((0.36 * s, 0.05, 3.78)), t), V((0.16 * s, 0, 0.93)), 0.13 + 0.05 * t, 0.06, 0.035, RUST, 'head', sides=9) for t in (0.45, 0.54, 0.63, 0.72)]
    def paint(M, m, p):
        n = p.noise(4.0, 3, 6); st = p.strands(7.0, 5, (1, 1, 0.16), 14); bk = mix(rgb(48, 38, 35), rgb(84, 70, 61), 0.45 + 0.55 * n); bk = mix(bk, rgb(138, 120, 100), ss(0.86, 0.97, st) * 0.6); bk = mix(bk, bk * 0.5, ss(0.12, 0.04, st)) * (0.35 + 0.65 * p.occ)
        fc = ss(-0.3, -0.42, p.y) * ss(0.4, 0.3, p.ax) * ss(2.0, 2.2, p.z) * ss(2.95, 2.8, p.z); bk = mix(bk, mix(rgb(84, 70, 62), rgb(156, 138, 118), st) * p.occ, fc * 0.6); soc = np.clip(1.5 * np.exp(-(((p.ax - 0.145) / 0.085) ** 2 + ((p.z - 2.59) / 0.045) ** 2)), 0, 1) * ss(-0.3, -0.42, p.y); bk = mix(bk, rgb(14, 11, 12) * one(p), soc * 0.9)
        cut = mix(mix(rgb(34, 24, 20), rgb(92, 70, 56), ss(0.1, 0.7, p.g)), rgb(120, 92, 72), ss(0.85, 1.0, p.g)) * (0.7 + 0.4 * st) * (0.5 + 0.5 * p.occ); lf = np.where(p.g < 0.16, rgb(66, 74, 18), np.where(p.g < 0.4, rgb(170, 118, 14), np.where(p.g < 0.75, rgb(168, 92, 10), rgb(142, 70, 10)))) * (0.75 + 0.5 * n) * (0.55 + 0.45 * p.occ); wd = mix(rgb(40, 28, 24), rgb(116, 90, 72), p.g) * (0.55 + 0.45 * p.occ)
        return p.layer(bk, ((M.SHELL, cut), (M.FUR, lf), (M.SPIKE, wd), (M.LEG, wd * 0.9), (RUST, mix(rgb(52, 50, 16), rgb(118, 114, 44), p.g) * (0.55 + 0.45 * p.occ)), (SKULLS, rgb(200, 184, 130) * one(p)), (GEMS, rgb(60, 38, 66) * (0.6 + 0.4 * p.occ)), (TABARD, rgb(122, 100, 84) * (0.55 + 0.45 * p.occ)), (LAMP, mix(rgb(70, 170, 200), rgb(24, 40, 50), ss(0.3, 0.0, np.abs(np.sin(28 * np.hypot((p.ax - 1.33), (p.z - 2.66)) + np.arctan2(p.z - 2.66, p.ax - 1.33)))) * 0.8)), (M.MOUTH, rgb(12, 9, 9) * one(p)), (EYE, rgb(90, 220, 255) * one(p))))
    vary('lairbeasts', lambda M: M.tendris(), dress, paint, drop, ('EYE', LAMP), 0.6, outfliers.Own)
LAMP = 81

if __name__ == '__main__':
    import dungeonmen
    for f in GOBLINS if sys.argv[-1] == 'goblins' else sys.argv[-1].split(','): dungeonmen.FORM = f; FORMS[f]()
