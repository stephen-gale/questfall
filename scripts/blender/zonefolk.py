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
KIT = 73; NAMES['KIT'] = KIT; IRIS, PUPIL, GLINT = 87, 88, 89; NAMES.update(IRIS=IRIS, PUPIL=PUPIL, GLINT=GLINT)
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
def mended(m, pid):      # faces of the head too small on the atlas to have been painted (they came out as black specks) take the nearest painted one's colour
    me = m.headm.data; uv = next(l for l in me.uv_layers if l.name != 'orig').data; R = pid.shape[0]; good, bad = [], []
    for f in me.polygons:
        q = [uv[l].uv.copy() for l in f.loop_indices]; c_ = sum(q, V((0, 0)).to_2d()) / len(q); P = [c_] + [c_.lerp(x, 0.6) for x in q]; area = sum(abs((q[i] - q[0]).cross(q[i + 1] - q[0])) / 2 for i in range(1, len(q) - 1)) * R * R; (good if all(int(round(float(pid[min(R - 1, int(x.y * R)), min(R - 1, int(x.x * R))]))) == HEAD for x in P) and area > 2 else bad if area < 8 or area < 60 and -0.045 < (f.center.z - m.HC.z) / m.hs < -0.011 and abs(f.center.x) < 0.11 * m.hs and f.center.y < m.HC.y else []).append((f, c_))
    ou = next((l for l in me.uv_layers if l.name == 'orig'), None); sw = lambda f: tuple(int(sum(ou.data[l].uv[i] for l in f.loop_indices) / len(f.loop_indices) * (8, 4)[i]) for i in (0, 1)) if ou else 0; un = lambda c: float(pid[min(R - 1, int(c.y * R)), min(R - 1, int(c.x * R))]) == 0
    for f, _c in bad:
        e = (f.center - m.HC) / m.hs
        if un(_c):      # (no speck of it painted at all: as the nearest painted face of its own old colour, so a lid stays a lid)
            kin_ = [(g, c) for g, c in good + bad if not un(c) and sw(g) == sw(f)]
            if kin_: k = min(kin_, key=lambda g: (g[0].center - f.center).length)[1]; [setattr(uv[l], 'uv', k) for l in f.loop_indices]; continue
        if math.hypot((abs(e.x) - 0.064) / 0.03, e.z / (0.02 if e.z > 0 else 0.013)) < 1: continue      # (his eyes keep their own)
        k = min(good, key=lambda g: (g[0].center - f.center).length + (9 if g[0].normal.dot(f.normal) < 0.2 else 0))[1]
        for l in f.loop_indices: uv[l].uv = k
def goblin(name, fig, wear, body, topknot=True, nose=1.0, face=None, flat=False, mark=None, chin_=(0.7, 0.7, 0.52), **q):      # a goblin of cityfolk.py's, by this file's own name; only his Idle and his walk kept
    def last(b, m, whole):      # the face: a paler chin, a warm tip to his nose, dark lips and brows, brown-edged ears
        x, y, z = ((b.pos[..., i:i + 1] - m.HC[i]) / m.hs for i in range(3)); w = np.ones(b.pos.shape[:-1] + (3,), np.float32); k = lambda c, t: np.where(b.pid[..., None] == HEAD, t, 0) * (np.array(c, np.float32) - 1); on = ss(0.16, 0.13, np.abs(x)) * ss(-0.02, -0.07, y); kn = fig == 'knight'
        tip = ss(-0.2, -0.24, y) if kn else ss(-0.205, -0.235, y); w = w + k(face or (1, 1, 1), on * ss(-0.085, -0.12, z)) + k((1.45, 0.95, 0.7), tip) + k((0.62, 0.55, 0.6), on * ss(0.008, 0.003, np.abs(z + (0.092 if kn else 0.1) - 0.15 * x * x)) * ss(0.06, 0.045, np.abs(x)))
        w = w + k((1.05, 0.85, 0.7), ss(0.2, 0.32, np.abs(x))) + k((0.72, 0.72, 0.72), ss(0.02, 0.09, y) * ss(0.13, 0.1, np.abs(x)) * kn) ; w = w if mark is None else np.where(b.pid[..., None] == HEAD, w * mark(m, b, x, y, z), w); chin = on * ss(-0.07, -0.125, z) * (0.62 if kn else 0) * (b.pid[..., None] == HEAD); w = mix(w, np.array(chin_, np.float32) * (0.8 + 0.4 * b.occ) / np.maximum(b.src, 0.06), chin); m.wash = np.clip(w, 0.15 if mark else 0.3, 9); mark and mended(m, b.pid); return whole
    iris = q.pop('iris', None)
    def dress(m):
        reshape(m, topknot, nose, flat); wear(m)
        for s in (1, -1) if iris else ():      # his eyes, round in their sockets: iris, pupil, a glint (build-models.mjs keeps them whole)
            ex, ez, k = (0.0715, 0.005, 1.3 * m.hs) if fig == 'mage' else (0.0555, 0.0065, m.hs); p = m.htree.ray_cast(m.hp(ex * s, -1, ez), V((0, 1, 0)))[0] or m.hp(ex * s, -0.15, ez); [K.ellipsoid(m.bits, p + V((dx * k, -o, dz * k)), (r * k, th, r * k), pid, 'head', g=0.5, seg=n, rings=6) for pid, r, th, o, dx, dz, n in ((IRIS, 0.0102, 0.004, 0.001, 0, 0, 12), (PUPIL, 0.0052, 0.004, 0.003, 0, 0, 10), (GLINT, 0.0019, 0.002, 0.0068, 0.003, 0.003, 6))]
    if iris: q.update(IRIS=lambda b: rgb(*iris) * one(b), PUPIL=lambda b: rgb(14, 12, 16) * one(b), GLINT=lambda b: rgb(240, 240, 245) * one(b))
    mark and q.setdefault('EARS', lambda b: flesh(b) * np.array((1.12, 0.74, 0.4), np.float32))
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

# ---- The goblins inside the dungeons (Steve, 2026-12-31) ----
_fbm, _kept = N.fbm, {}
def fbm_(pos, scale=4.0, octaves=3, seed=0):      # (the same noise asked for again and again, worked out once)
    if _kept.get('of') is not pos: _kept.clear(); _kept['of'] = pos
    k = (scale, octaves, seed); _kept[k] = _kept[k] if k in _kept else _fbm(pos, scale, octaves, seed); return _kept[k]
N.fbm = fbm_
def zz(u): return np.abs(np.mod(u, 1) - 0.5) * 2      # a zigzag, 0 to 1
def line(d, w, s=0.005): return ss(w + s, w, np.abs(d))
def grain(b):
    if not hasattr(b, 'grain_'): b.grain_ = b.noise(7.0, 3, 9)
    return b.grain_
def tone(b, col, k=0.0, f=26.0): return cloth(b, col) * (0.86 + 0.24 * grain(b) + k * np.sin(b.z * f + 4 * np.sin(b.ax * 15 + b.y * 7)))      # cloth or hide with its creases
def pyr(m, p, q, r, h, pid, bone, k=1.0, up=(0, 0, 1)):      # a stud, square and pointed, standing off along q
    q = V(q).normalized(); u = V(up).cross(q).normalized(); w = q.cross(u); P = [p + (u * a + w * b * k) * r for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; m.bits.add([v - q * 0.012 for v in P] + [v + q * 0.006 for v in P] + [p + q * h], [(i, (i + 1) % 4, 4 + (i + 1) % 4, 4 + i) for i in range(4)] + [(4 + i, 4 + (i + 1) % 4, 8) for i in range(4)], pid, [0.2] * 4 + [0.45] * 4 + [1.0], bone)
def strip(m, P, Q, w, pid, bone, th=0.018, lift=0.0, g=0.6):      # a strap through points P, Q the way out at each, w half its width
    vs = []; n = len(P); wd = w if callable(w) else (lambda t: w)
    for i, (p, q) in enumerate(zip(P, Q)): t = (P[min(n - 1, i + 1)] - P[max(0, i - 1)]).normalized(); s = t.cross(q).normalized() * wd(i / (n - 1)); vs += [p - s - q * 0.01, p - s + q * (lift + th), p + s + q * (lift + th), p + s - q * 0.01]
    m.bits.add(vs, [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j)[::-1] for i in range(n - 1) for j in range(4)] + [(0, 1, 2, 3), tuple(n * 4 - 1 - j for j in range(4))], pid, g, bone)
def flat_on(m, pts, w, pid, side=-1, th=0.018, n=9, bone='chest', **k):      # a strap laid on his breast (side -1) or back through (x, z)
    P = []; L = [V((x, 0, z)) for x, z in pts]
    for t in np.linspace(0, len(L) - 1, n):
        i = min(int(t), len(L) - 2); a, b, c_, d = L[max(0, i - 1)], L[i], L[i + 1], L[min(len(L) - 1, i + 2)]; f = t - i; v = 0.5 * ((2 * b) + (c_ - a) * f + (2 * a - 5 * b + 4 * c_ - d) * f * f + (3 * b - a - 3 * c_ + d) * f ** 3); h = K.hit(m.btree, V((v.x, 4 * side, v.z)), V((0, -side, 0)))[0]
        if h: P.append(h)
    Q = [V((p.x * 1.3, side * 0.35, 0)).normalized() for p in P]; strip(m, P, Q, w, pid, bone, th, **k) if len(P) > 1 else None; return P
def over(m, x, a0, a1, w, pid, th=0.02, n=9, z=0.86):      # a strap over the shoulder at x, from a0 degrees (0 before, 90 above, 180 behind) to a1
    P, Q = [], []
    for a in np.radians(np.linspace(a0, a1, n)):
        d = V((0, -math.cos(a), math.sin(a))); h = K.hit(m.btree, V((x, 0, z)) + d * 1.2, -d)[0]
        if h: P.append(h); Q.append(d)
    strip(m, P, Q, w, pid, 'chest', th); return P, Q
def on_arm(m, bone, t, a, out): o, d, r = m.on(bone, t); q = V((0, -math.sin(a), math.cos(a))); return o + q * (r + out), q      # a spot on a limb held out: a round it from above, to the front
def rag(m, bone, t, out, L, n, pid, way=1, flare=0.25):      # a torn edge: teeth standing round a limb
    o, d, r = m.on(bone, t); d = d.normalized() * way; a_ = d.orthogonal().normalized(); b_ = d.cross(a_); r += out; vs, fs = [], []
    for i in range(n):
        q = lambda a: a_ * math.cos(a) + b_ * math.sin(a); a0, a1 = (i - 0.08) * math.tau / n, (i + 1.08) * math.tau / n; k = L * (0.7 + 0.5 * ((i * 5) % 3) / 2); j = len(vs); vs += [o + q(a0) * r, o + q(a1) * r, o + q((a0 + a1) / 2) * (r + flare * k) + d * k, o + q((a0 + a1) / 2) * (r - 0.02)]; fs += [(j, j + 1, j + 2), (j + 1, j, j + 3), (j + 1, j + 3, j + 2), (j + 3, j, j + 2)]
    m.bits.add(vs, fs, pid, 0.5, bone)
def brawn(b):      # the muscles of a bare arm, shaded
    t = arm(b); g = np.arctan2(b.y, b.z - 0.965); f = flesh(b); d = line(t - 0.42 - 0.13 * np.cos(2 * g), 0.012, 0.07) + 0.8 * line(t - 0.98 - 0.05 * np.cos(3 * g), 0.012, 0.06) + 0.6 * line(np.abs(np.mod(g + 0.6, 2.094) - 1.047), 0.03, 0.14) * ((t > 0.5) & (t < 0.95) | (t > 1.1)); return f * (1 - 0.34 * np.clip(d, 0, 1)) * (0.97 + 0.05 * np.sin(b.ax * 110 + 3 * g))
def ears_(m, turn, L=1.0, w=1.0, y=0.0, hook=0):      # his ears cut finer and bent along their length: turn(t) the way they go at t, in degrees up from level
    import bmesh
    bm = bmesh.new(); bm.from_mesh(m.headm.data); lay = bm.verts.layers.int.new('ear'); far = lambda v: abs((v.co.x - m.HC.x) / m.hs); at = {}; [at.setdefault(tuple(round(c_, 4) for c_ in v.co), []).append(v) for v in bm.verts]; todo, ear = [v for v in bm.verts if far(v) > 0.25], set()
    while todo:
        a = todo.pop()
        if a not in ear: ear.add(a); todo += [e.other_vert(a) for e in a.link_edges] + at[tuple(round(c_, 4) for c_ in a.co)]
    for v in ear: v[lay] = 1
    E = [e for e in bm.edges if e.verts[0] in ear and abs(far(e.verts[0]) - far(e.verts[1])) > 0.04]; bmesh.ops.subdivide_edges(bm, edges=E, cuts=5, use_grid_fill=True); Q = [(v, (v.co - m.HC) / m.hs) for v in {v for f in bm.faces if any(w[lay] for w in f.verts) for v in f.verts}]
    tip = max((q for v, q in Q), key=lambda q: abs(q.x)); root = [q for v, q in Q if 0.15 < abs(q.x) < 0.2]; R0 = V((0.15, sum(q.y for q in root) / len(root), (min(q.z for q in root) + max(q.z for q in root)) / 2)); T = V((abs(tip.x), tip.y, tip.z)); ax = T - R0; N_ = ax.length; ax = ax / N_; a0 = math.atan2(ax.z, ax.x); st = [(0.0, 0.0)]
    for i in range(60): a = math.radians(turn((i + 0.5) / 60)); st.append((st[-1][0] + math.cos(a) * N_ * L / 60, st[-1][1] + math.sin(a) * N_ * L / 60))
    for v, q in Q:
        s = 1 if q.x > 0 else -1; p = V((abs(q.x), q.y, q.z)) - R0; t = max(0, min(1, p.x * math.cos(a0) + p.z * math.sin(a0)) / N_) if True else 0; t = max(0, min(1, (p.x * math.cos(a0) + p.z * math.sin(a0)) / N_)); u = (-p.x * math.sin(a0) + p.z * math.cos(a0)) * w; i = min(59, int(t * 60)); f = t * 60 - i; o = (st[i][0] + (st[i + 1][0] - st[i][0]) * f, st[i][1] + (st[i + 1][1] - st[i][1]) * f); a = math.radians(turn(t)); k = float(K.ss(0.08, 0.17, abs(q.x))); N1 = V((R0.x + o[0] - math.sin(a) * u, q.y + y * t * t, R0.z + o[1] + math.cos(a) * u)); q2 = V((abs(q.x), q.y, q.z)).lerp(N1, k); v.co = m.HC + V((q2.x * s, q2.y, q2.z)) * m.hs
    bm.verts.layers.int.remove(lay); bm.to_mesh(m.headm.data); bm.free(); m.htree = K.surface([m.headm])
    if hook:      # the tips, curled over
        a = math.radians(turn(0.94)); i = 55; o = m.HC + V(((R0.x + st[i][0]), T.y + y * 0.92, R0.z + st[i][1])) * m.hs; [m.tg((o.x * s, o.y, o.z), (math.cos(a) * s, -0.05, math.sin(a)), 0.1 if hook < 0 else 0.13, 0.021, EARS, 'head', flat=0.6, rings=9, sides=6, bend=V((-hook * s, -0.25, -0.75)), bendk=3.2 if hook > 0 else 2.2, profile=lambda t: 1 - 0.92 * t ** 0.8) for s in (1, -1)]
EARS = 86; NAMES['EARS'] = EARS
UPEARS = lambda t: 46 + 44 * t      # tall
SIDEEARS = lambda t: 34 - 42 * t      # out to the sides
def faced(eye=None, more=None, lit=1.0):      # his face in his own skin's colour, his eyes in theirs (the figure's head keeps its green and amber through the dye)
    def fn(m, b, x, y, z):
        hole = (b.pid == HEAD) & ((b.src.max(-1) < 0.13) | (b.src.max(-1) < 0.5) & (b.src[..., 1] < 1.05 * b.src[..., 0])) & (np.hypot((np.abs(x[..., 0]) - 0.062) / 0.029, z[..., 0] / 0.016) > 1); b.src[hole] = np.array((0.58, 0.72, 0.28), np.float32); src = np.maximum(b.src, 0.03); L = src.max(-1, keepdims=True); sk = ss(1.02, 1.12, src[..., 1:2] / src[..., :1]); t = np.array(K.SKIN[2], np.float32); w = mix(np.ones_like(src), t / t.max() * L * lit / src, sk)
        if eye is not None: ir = (1 - sk) * ss(0.13, 0.11, np.abs(x)) * ss(0.045, 0.03, np.abs(z)) * ss(0.35, 0.5, 1 - src[..., 2:3] / L); w = mix(w, np.array(eye, np.float32) / 255 * L / src, ir)
        return w if more is None else w * more(m, b, x, y, z)
    return fn
def earpaint(edge=(1.15, 0.8, 0.45), deep=0.72): return lambda m, b, x, y, z: 1 + ss(0.15, 0.2, np.abs(x)) * (np.array(edge, np.float32) * (1 - (1 - deep) * ss(0.2, 1.0, np.sin((z * 1.0 + np.abs(x) * 0.6) * 62)) * ss(0.0, 0.4, b.front)) - 1)      # yellow-brown ears, ridged inside
def tail(m, band=CORD, rim=SASH, k=1.0, at=(0, 0.05, 0.135)):      # the hair bound up on the crown, a full tail falling back from it
    o = m.hp(*at); ax = V((0, 0.4, 1)).normalized(); lathe(m, o - ax * 0.03, ax, [(0, 0.058), (0.04, 0.046), (0.1, 0.043), (0.15, 0.05)], band, 'head', 11); [ring(m.bits, o + ax * z, ax, 0.044, 0.02, 0.012, rim, 'head', sides=11) for z in (0.015, 0.1)]; K.ellipsoid(m.hair, o - ax * 0.015, (0.07, 0.07, 0.03), HAIR, 'head', g=0.3)
    pr = lambda t: 0.62 + 1.5 * t - 2.1 * t ** 2.4
    for x, up, L, w in ((0, 1.0, 0.44, 0.085), (0.75, 0.9, 0.38, 0.062), (-0.75, 0.9, 0.38, 0.062), (0.4, 1.35, 0.41, 0.065), (-0.4, 1.35, 0.41, 0.065), (0.05, 0.5, 0.34, 0.075)): m.tg(o + ax * 0.1 + V((0.05 * x, 0, 0)), (x * 0.1, 0.55, up), L * k, w * k, HAIR, part=m.hair, flat=0.6, rings=8, bend=V((-0.1 * x, 0.35, -1.5)), bendk=2.7, profile=pr)
    [m.tg(o + ax * 0.12, (x, 0.5, 1.5), 0.3 * k, 0.03 * k, HAIR, part=m.hair, rings=5, bend=V((0, 0.8, -1)), bendk=1.8) for x in (-0.25, 0.1, 0.4)]
def tied(m, bone, t0, t1, out, pid, n=3, flare=0.0):      # wrappings, each turn a little askew
    for i, t in enumerate(np.linspace(t0, t1, n)): o, d, r = m.on(bone, t); ring(m.bits, o, (d + V((0.1 * (-1) ** i, 0.09, 0.08 * (-1) ** i)) * 1.0).normalized(), r + out + flare * i, (m.on(bone, t1)[0] - m.on(bone, t0)[0]).length / max(1, n - 1) * 1.06 if n > 1 else 0.05, 0.014, pid, bone, sides=14, bulge=0.008)
def boots_(m, pid, z0=-0.25, z1=0.75, out0=0.07, out1=0.03): [m.cuff(f'lowerleg.{x}', z0, z1, out0, out1, pid, th=0.028, sides=16) for s, x in SIDES]
GNAVY, GOLIVE = c(38, 34, 60), c(96, 90, 56)

def _(m):      # Willix the Importer: a red leather harness on a teal shirt, olive bands set with steel points, great studded gauntlets and knees
    CH, HP = m.CH, m.HP; tail(m); ears_(m, UPEARS, 1.25, 0.92, hook=1)
    for s in (1, -1):      # the harness over his shoulders, torn along its inner edge, points before and behind
        P, Q = over(m, 0.135 * s, 8, 172, 0.036, VEST, 0.024, 11)
        for i, r in ((1, 0.022), (3, 0.018), (9, 0.022), (7, 0.018)): pyr(m, P[i] + Q[i] * 0.024, Q[i], r, 0.024, METAL, 'chest', 1.4, up=(0, 0.3, 1))
        for i in range(1, 10): p, q = P[i], Q[i]; t = (P[min(10, i + 1)] - P[i - 1]).normalized(); a = p + V((-0.03 * s, 0, 0)) + q * 0.016; m.bits.add([a - t * 0.02, a + t * 0.02, a + V((-(0.02 + 0.012 * (i % 2)) * s, 0, 0)) - q * 0.006, a - q * 0.02], [(0, 1, 2), (1, 0, 3), (1, 3, 2), (3, 0, 2)], VEST, 0.7, 'chest')
    flat_on(m, [(0, 0.86), (0, 0.76), (0, 0.66), (0, 0.55)], 0.05, SASH, th=0.016, n=8)
    P = flat_on(m, [(-0.125, 0.905), (-0.07, 0.855), (0, 0.84), (0.07, 0.855), (0.125, 0.905)], 0.021, SASH, th=0.032, n=11); [m.ball(p + V((0, -0.034, 0)), (0.011, 0.008, 0.011), METAL, 'chest', g=1, seg=5, rings=3) for p in P[3:8]]
    for z, x in ((0.735, 0.155), (0.61, 0.175)):
        P = flat_on(m, [(-x, z - 0.006), (-x * 0.5, z + 0.008), (0, z + 0.012), (x * 0.5, z + 0.008), (x, z - 0.006)], 0.021, SASH, th=0.032, n=9); [m.ball(p + V((0, -0.034, 0)), (0.011, 0.008, 0.011), METAL, 'chest', g=1, seg=5, rings=3) for p in P[3:6]]; [pyr(m, P[i] + V((0.012 * s, -0.036, -0.002)), V((0.55 * s, -1, 0)), 0.03, 0.034, METAL, 'chest', 1.1) for i, s in ((0, -1), (-1, 1))]
    flat_on(m, [(-0.17, 0.93), (-0.08, 0.885), (0, 0.875), (0.08, 0.885), (0.17, 0.93)], 0.022, SASH, 1, 0.022, 11); flat_on(m, [(-0.2, 0.6), (0, 0.6), (0.2, 0.6)], 0.03, SASH, 1, 0.016, 7)
    m.belt(0.215, 0.115, SASH, th=0.04); f = (m.front(0, HP.z + 0.215) or HP) + V((0, -0.052, 0)); P = [f + V((a * 0.068, 0, z * 0.05)) for a, z in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]; [cord(m, [P[i], P[i].lerp(P[i + 1], 0.5), P[i + 1]], 0.015, KIT, 'hips', n=3, sides=5) for i in range(4)]; m.ball(f + V((0, 0.008, 0)), (0.05, 0.012, 0.034), STRAP, 'hips', g=0.4); m.ball(f + V((0, -0.008, 0)), (0.026, 0.01, 0.012), METAL, 'hips', g=0.9)
    [pyr(m, p + q * 0.042, q, 0.014, 0.018, METAL, 'hips', 2.2) for a in (0.75, 0.9, -0.75, -0.9, 1.75, 1.9, -1.75, -1.9, math.pi - 0.075, math.pi + 0.075) for p, q in (m.at(a, HP.z + 0.215),) if p]
    p, q = m.at(math.pi, HP.z + 0.215); p and m.bits.add([p + q * h + V((x, 0, z)) for h in (0.0, 0.05) for x, z in ((-0.07, -0.065), (0.07, -0.065), (0.07, 0.065), (-0.07, 0.065))], [(4, 5, 6, 7)[::-1], (0, 1, 5, 4)[::-1], (1, 2, 6, 5)[::-1], (2, 3, 7, 6)[::-1], (3, 0, 4, 7)[::-1]], SASH, 0.9, 'hips')
    for s, x in SIDES:
        L = f'lowerarm.{x}'; m.cuff(L, 0.02, 0.5, 0.095, 0.05, CUFF, th=0.028, sides=16); rings(m, L, (-0.01,), 0.088, 0.055, 0.03, CLOTH, 16); rag(m, L, 0.46, 0.04, 0.06, 13, CLOTH, 1, 0.15); m.cuff(L, 0.48, 1.04, 0.035, 0.03, STRAP, th=0.02, sides=14); rings(m, L, (0.72, 0.94), 0.03, 0.04, 0.016, SASH, 14)
        for t, a, r in ((0.24, 0.25, 0.034), (0.3, 1.15, 0.024), (0.3, -0.75, 0.024), (0.24, 2.0, 0.024)): p, q = on_arm(m, L, t, a, 0.078); pyr(m, p, q, r, r * 1.1, METAL, L, 1.1, up=(1, 0, 0))
        G = f'lowerleg.{x}'; rings(m, f'upperleg.{x}', (0.72,), 0.012, 0.025, 0.02, FIN, 14); m.cuff(G, -0.45, 0.4, 0.08, 0.036, CUFF, th=0.028, sides=16); rings(m, G, (0.12,), 0.054, 0.018, 0.016, STRAP, 16); m.cuff(G, 0.36, 0.72, 0.03, 0.04, VEST, th=0.02, sides=15); rag(m, G, 0.7, 0.03, 0.03, 13, VEST, 1, 0.2); rings(m, G, (0.86,), 0.024, 0.034, 0.018, SASH, 15)
        o, d, r = m.on(G, -0.18); [pyr(m, o + q * (r + 0.076), q, 0.028, 0.032, METAL, G, 1.0) for a in (-0.35, 0.75, 2.0, -1.5) for q in (V((math.sin(a) * s, -math.cos(a), 0)),)]; o, d, r = m.on(G, 0.86); [m.ball(o + V((math.sin(a), -math.cos(a), 0)) * (r + 0.044), 0.012, METAL, G, g=1, seg=5, rings=3) for a in np.linspace(0, math.tau, 10)[:-1]]
WRED, TEAL2 = c(118, 42, 24), c(22, 76, 100)
def _wtrunk(b):
    m = b.man; red = tone(b, WRED, 0.05); teal = tone(b, TEAL2, 0.04); bib = b.ax < 0.165 + 0.05 * ss(0.8, 0.6, b.z); v = np.where(bib | (b.z < 0.7 + 0.12 * (b.y > 0)), red, teal); neck = (b.y < 0) & (b.z > 0.85 + 9 * b.ax ** 2 * 0.6) & (b.ax < 0.115); back = (b.y > 0) & (b.z > 0.97 + 0.03 * zz(b.x * 11)); v = np.where(neck | back, flesh(b), v); v = mix(v, v * 0.45, line(b.ax - 0.17 - 0.05 * ss(0.8, 0.6, b.z), 0.006) * (b.z > 0.6)); v = np.where((b.z > 1.0) & (b.ax < 0.12), flesh(b), v); return np.where(b.z < m.HP.z + 0.2, _wlegs(b), v)
def _wlegs(b): v = tone(b, c(140, 50, 24), 0.07, 40); d = b.z - 0.3 - 0.45 * (b.ax - 0.17) ; sl = np.maximum(ss(0.013, 0.007, np.abs(d)), ss(0.012, 0.006, np.abs(d - 0.05 - 0.1 * (b.ax - 0.17)))) * (b.ax > 0.12) * (b.y < 0.1); return mix(v, cloth(b, c(40, 38, 32)), sl)
def _wfoot(b): f = bh('foot.l'); y = b.y - f.y; toe = y + 0.1 + 0.25 * (b.z - 0.05); v = np.where(toe < 0, tone(b, c(72, 68, 42), 0.03), tone(b, c(122, 54, 32), 0.03)); return mix(v, v * 0.35, line(toe, 0.008) + ss(0.02, 0.012, b.z))
def _whand(b): x0 = bone_x('hand.l'); v = tone(b, c(156, 56, 22), 0.04, 50); u = b.ax - x0; v = np.where((u < 0.055 + 0.02 * zz(b.y * 9)) & (b.z > 0.95), cloth(b, c(66, 62, 40)), v); return np.where(u > 0.15, cloth(b, c(74, 70, 44)), mix(v, v * 0.4, line(u - 0.15, 0.006)))
goblin('willix', 'knight', _, (lambda b: np.where(arm(b) > 1.45, np.where(b.ax > bone_x('hand.l') - 0.05, cloth(b, c(66, 62, 40)), tone(b, c(48, 44, 30))), brawn(b)), _wtrunk, booted(_wlegs, _wfoot, 0.2), _whand), iris=(112, 120, 200), mark=faced((188, 132, 52), earpaint()), bare=True, bald=True, without=('Hair',), dye=dict(skin=((54, 84, 12), (158, 206, 52)), eyes=((30, 30, 70), (130, 140, 215))), HAIR=c(74, 26, 34), VEST=lambda b: tone(b, WRED), CLOTH=lambda b: tone(b, c(148, 54, 26)), SASH=lambda b: tone(b, c(88, 82, 48)) * (0.75 + 0.35 * ss(0.012, 0.018, np.abs(np.mod(b.z, 0.075) - 0.0375))), CUFF=lambda b: tone(b, c(104, 96, 62)), FIN=c(44, 44, 110), KIT=shine(214, 208, 196), STRAP=c(48, 44, 30), METAL=shine(168, 172, 190), CORD=c(98, 66, 52), SOLE=c(74, 70, 44))

def _(m):      # Kernobee: poisoned and bandaged, bare to the belt, torn shorts, boots gone at the toes
    CH, HP = m.CH, m.HP; tail(m); ears_(m, UPEARS, 1.25, 0.92, hook=1)
    for z, h, tl in ((0.93, 0.05, 0.02), (0.885, 0.055, -0.015), (0.84, 0.05, 0.02), (0.795, 0.05, -0.012), (0.71, 0.055, 0.012)): m.band(z, h, KIT, 'chest', off=-0.006, th=0.016, most=0.3, n=22, tilt=tl)
    m.belt(0.2, 0.125, STRAP, th=0.04); f = (m.front(0, HP.z + 0.2) or HP) + V((0, -0.05, 0)); P = [f + V((a * 0.066, 0, z * 0.036)) for a, z in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]; [cord(m, [P[i], P[i].lerp(P[i + 1], 0.5), P[i + 1]], 0.013, TRIM, 'hips', n=3, sides=5) for i in range(4)]; m.ball(f, (0.05, 0.012, 0.022), CORD, 'hips', g=0.6); m.ball(f + V((0.03, -0.006, 0)), (0.05, 0.01, 0.009), TRIM, 'hips', g=0.9)
    for a in (0.62, 0.98, 1.34, 1.9, 2.3, 2.7):      # crossed stitches round it, three tall ones behind
        for s in (1, -1):
            p, q = m.at(a * s, HP.z + 0.2)
            if p: e = V((q.y, -q.x, 0)); [cord(m, [p + q * 0.044 + (e * 0.022 + V((0, 0, 0.032 * k))), p + q * 0.044 - (e * 0.022 + V((0, 0, 0.032 * k)))], 0.007, FIN, 'hips', n=3, sides=4) for k in (1, -1)]
    [cord(m, [p + q * 0.046 + V((0, 0, 0.04)), p + q * 0.046 - V((0, 0, 0.04))], 0.008, FIN, 'hips', n=3, sides=4) for a in (math.pi - 0.12, math.pi, math.pi + 0.12) for p, q in (m.at(a, HP.z + 0.2),) if p]
    for s, x in SIDES:
        tied(m, f'upperarm.{x}', 0.45, 0.9, -0.004, KIT, 3); L = f'lowerarm.{x}'; tied(m, L, 0.86, 0.98, 0.0, KIT, 2); G = f'lowerleg.{x}'; 
        m.cuff(G, 0.0, 0.95, 0.028, 0.02, VEST, th=0.02, sides=15); rag(m, G, 0.04, 0.02, 0.04, 11, VEST, -1, 0.05); fx = bh(f'foot.{x}')
        for i, t in enumerate((0.2, 0.5, 0.8)): o, d, r = m.on(G, t); [cord(m, [o + V((0.045 * k, -r - 0.024, 0.02)), o + V((-0.045 * k, -r - 0.026, -0.025))], 0.007, CORD, G, n=3, sides=4) for k in (1, -1)]
def bandage(b):
    st = b.noise(5.0, 3, 21); u = np.where(b.ax > 0.33, b.ax, b.z); v = cloth(b, c(196, 190, 176)) * (0.72 + 0.34 * ss(-0.5, 0.8, np.sin(u * 130 + 5 * st))); return mix(v, cloth(b, c(150, 92, 78)), ss(0.52, 0.66, st) * 0.75)
def _kskin(b):      # his belly's muscles; a green shade below
    f = flesh(b); m = b.man; ab = (line(b.ax, 0.004, 0.012) + (line(b.z - 0.65 + 0.4 * b.ax, 0.003, 0.012) + line(b.z - 0.585 + 0.3 * b.ax, 0.003, 0.012)) * (b.ax < 0.11) + line(b.ax - 0.125, 0.003, 0.02)) * (b.y < 0) * (b.z < 0.69) + (b.y > 0) * line(b.ax, 0.005, 0.02) * (b.z > 0.5); pc = (b.y < 0) * line(b.z - 0.985 - 0.12 * b.ax, 0.004, 0.014) * (b.ax > 0.03) * (b.ax < 0.2); return mix(f, f * np.array((0.66, 0.68, 0.4), np.float32), np.clip(ab + pc, 0, 1) * 0.55)
def _kshort(b): v = tone(b, c(112, 98, 44), 0.09, 34); sm = line(b.y - 0.015 * np.sign(np.sin(b.z * 120)), 0.007) * (b.ax > 0.2); return mix(v, cloth(b, c(66, 44, 30)), sm)
def _ktrunk(b): w = (np.abs(b.z - 0.865) < 0.095) | (np.abs(b.z - 0.71) < 0.026); e = line(np.abs(b.z - 0.865) - 0.095, 0.006, 0.01) + line(np.abs(b.z - 0.71) - 0.026, 0.005, 0.01); v = np.where(w, bandage(b), _kskin(b)); return np.where(b.z < b.man.HP.z + 0.2, _kshort(b), mix(v, v * 0.5, np.clip(e, 0, 1)))
def _kleg(b): h = 0.235 + 0.03 * zz(np.arctan2(b.y, b.ax - 0.171) * 1.6); return np.where((b.z > h) | (b.pid[..., None] == 1), _kshort(b), flesh(b) * 0.92)
def _kfoot(b):      # brown leather, torn off round the toes and along the sole
    y = b.y - bh('foot.l').y; cut = -0.31 + 0.05 * zz((b.ax - 0.171) * 17) + 0.02 * zz(b.z * 21); low = 0.03 + 0.022 * zz(b.y * 14); v = tone(b, c(106, 62, 36), 0.06, 50); on = (y > cut) & (b.z > low); v = mix(v, v * 0.4, line(y - cut, 0.008) + line(b.z - low, 0.005)); sk = flesh(b) * np.array((0.72, 0.9, 0.8), np.float32); toe = line(np.mod((b.ax - 0.171) * 13 + 0.5, 1) - 0.5, 0.05, 0.05) * (y < -0.27); return np.where(on, v, mix(sk, sk * 0.5, toe))
def _khand(b): u = b.ax - bone_x('hand.l'); v = cloth(b, c(128, 112, 108)) * (0.84 + 0.22 * ss(-0.9, 0.7, np.sin((b.ax + 0.4 * b.z) * 130 + 4 * b.noise(5.0, 2, 6)))); return np.where(u > 0.12 + 0.025 * zz(b.y * 10), flesh(b), mix(v, v * 0.4, line(u - 0.12 - 0.025 * zz(b.y * 10), 0.006)))
goblin('kernobee', 'knight', _, (lambda b: np.where((arm(b) > 0.38) & (arm(b) < 0.97), bandage(b), brawn(b)), _ktrunk, booted(_kleg, _kfoot, 0.16), _khand), iris=(225, 60, 215), mark=faced((188, 132, 52), lambda m, b, x, y, z: earpaint((1.0, 1.02, 1.0))(m, b, x, y, z) * (1 - ss(-0.19, -0.23, y) * np.array((0.3, 0.05, 0.0), np.float32))), face=(0.95, 1.0, 1.1), EARS=lambda b: flesh(b) * np.array((0.85, 0.72, 0.6), np.float32), bare=True, bald=True, without=('Hair',), dye=dict(skin=((84, 72, 4), (218, 164, 28)), eyes=((90, 10, 90), (225, 80, 215))), HAIR=GNAVY, KIT=bandage, STRAP=lambda b: tone(b, c(96, 56, 32)) * (1 - 0.5 * ss(0.014, 0.008, np.hypot(np.mod(b.x + 0.02, 0.09) - 0.045, b.z - b.man.HP.z - 0.2))), TRIM=shine(204, 160, 70), CORD=c(70, 44, 32), SASH=c(150, 156, 176), FIN=c(122, 120, 40), CLOTH=_kshort, VEST=lambda b: tone(b, c(106, 62, 36), 0.06, 50), SOLE=c(106, 62, 36))

def _(m):      # Weegli Blastfuse: red leather strapped in studded tan, an X of it on his back, ringed sleeves, red cuffs over ragged ankles
    CH, HP = m.CH, m.HP; tail(m); ears_(m, SIDEEARS, 0.9, 0.95, hook=-1)
    n = 13; o = m.HD + V((0, 0.02, -0.085)); [m.tg(o + V((0.13 * math.sin(a), -0.125 * math.cos(a), 0)), (0.5 * math.sin(a), -0.5 * math.cos(a), 1), 0.085 + 0.02 * (i % 2), 0.06, VEST, 'chest', flat=0.35, rings=3, sides=4) for i, a in enumerate(np.linspace(0.5, math.tau - 0.5, n))]      # the torn collar, open at his throat
    for s in (1, -1):
        P, Q = over(m, 0.14 * s, 22, 118, 0.03, LEATHER, 0.022, 7); [m.ball(P[i] + Q[i] * 0.024, 0.011, METAL, 'chest', g=1, seg=6, rings=3) for i in (0, 2, 4)]
        P = flat_on(m, [(0.14 * s, 1.0), (0.08 * s, 0.93), (0, 0.86)], 0.032, LEATHER, 1, 0.022, 7); [m.ball(P[i] + V((0, 0.024, 0)), 0.011, METAL, 'chest', g=1, seg=6, rings=3) for i in (1, 3, 5) if i < len(P)]      # behind, a V to the middle of his back and out again to the waist
        P = flat_on(m, [(0, 0.86), (0.05 * s, 0.77), (0.15 * s, 0.67), (0.2 * s, 0.62)], 0.024, LEATHER, 1, 0.022, 7); [m.ball(P[i] + V((0, 0.024, 0)), 0.01, METAL, 'chest', g=1, seg=6, rings=3) for i in (2, 4) if i < len(P)]
    P = flat_on(m, [(-0.15, 0.925), (-0.1, 0.885), (0, 0.88), (0.1, 0.885), (0.15, 0.925)], 0.027, LEATHER, -1, 0.024, 11); [m.ball(p + V((0, -0.026, 0)), 0.011, METAL, 'chest', g=1, seg=6, rings=3) for p in P[1::2]]
    [flat_on(m, [(-0.075, z), (0, z - 0.008), (0.075, z)], 0.013, CORD, -1, 0.024, 5) for z in (0.945, 0.985)]; [flat_on(m, [(0.055 * s, 0.99), (0.05 * s, 0.9)], 0.012, LEATHER, -1, 0.03, 4) for s in (1, -1)]
    P = flat_on(m, [(-0.22, 0.655), (-0.12, 0.695), (0, 0.71), (0.12, 0.695), (0.22, 0.655)], 0.024, LEATHER, -1, 0.024, 13); [m.ball(p + V((0, -0.026, 0)), 0.011, METAL, 'chest', g=1, seg=6, rings=3) for p in P[2:11:2]]
    [flat_on(m, [(x, 0.7), (x * 0.8, 0.54)], 0.017, LEATHER, -1, 0.02, 5) for x in (-0.055, 0.055)]
    m.belt(0.215, 0.105, STRAP, th=0.042); m.belt(0.27, 0.02, CORD, th=0.048); m.belt(0.162, 0.02, CORD, th=0.048); f = (m.front(0, HP.z + 0.215) or HP) + V((0, -0.055, 0)); P = [f + V((a * 0.086, 0, z * 0.05)) for a, z in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]; [cord(m, [P[i], P[i].lerp(P[i + 1], 0.5), P[i + 1]], 0.018, METAL, 'hips', n=3, sides=5) for i in range(4)]; m.ball(f + V((0, 0.006, 0)), (0.066, 0.012, 0.034), STRAP, 'hips', g=0.6)
    for a in (0.72, -0.72): p, q = m.at(a, HP.z + 0.215); p and (ring(m.bits, p + q * 0.05, q, 0.024, 0.014, 0.01, METAL, 'hips', sides=9), m.ball(p + q * 0.05 + V((0.03 * a, 0, 0)), (0.03, 0.014, 0.008), METAL, 'hips', g=1, seg=6, rings=3))
    for i in range(20):      # white teeth above the belt
        a = 0.45 + (math.tau - 0.9) * i / 19 if i < 20 else 0; p, q = m.at(a, HP.z + 0.285)
        if p and not 2.3 < a < 4.0: e = V((q.y, -q.x, 0)) * 0.024; k = p + q * 0.02; m.tg(k, (0, 0, 1), 0.06, 0.028, KIT, 'hips', flat=0.5, rings=2, sides=4, profile=lambda t: 1 - t)
    for s, x in SIDES:
        U, L, G = f'upperarm.{x}', f'lowerarm.{x}', f'lowerleg.{x}'
        rings(m, U, (0.66, 0.96), 0.006, 0.022, 0.018, CLOTH, 11); m.cuff(U, 0.68, 0.94, 0.012, 0.012, LEATHER, th=0.016, sides=11); [m.ball(p, 0.013, METAL, U, g=1, seg=5, rings=3) for a in (-1.2, 0, 1.2) for p, q in (on_arm(m, U, 0.81, a, 0.016),)]
        m.cuff(L, 0.1, 0.3, 0.016, 0.018, LEATHER, th=0.018, sides=11); rings(m, L, (0.1, 0.3), 0.01, 0.024, 0.018, CLOTH, 11); [m.ball(p, 0.013, METAL, L, g=1, seg=5, rings=3) for a in (-1.0, 0.1, 1.2, 2.3) for p, q in (on_arm(m, L, 0.2, a, 0.02),)]
        rings(m, L, (0.66,), 0.018, 0.024, 0.016, LEATHER, 11); m.cuff(L, 0.72, 1.0, 0.024, 0.024, VEST, th=0.02, sides=11); [m.ball(p, 0.013, METAL, L, g=1, seg=5, rings=3) for a in (-1.0, 0.1, 1.2, 2.3) for p, q in (on_arm(m, L, 0.86, a, 0.026),)]
        m.cuff(G, -0.5, 0.5, 0.085, 0.034, FIN, th=0.028, sides=11); rings(m, G, (-0.46,), 0.078, 0.035, 0.022, FIN, 11); rings(m, G, (-0.05, 0.3), 0.05, 0.014, 0.014, STRAP, 11); m.cuff(G, 0.46, 0.8, 0.052, 0.03, FUR, th=0.02, sides=14, wob=lambda a, t: 1 + 0.05 * math.cos(a * 7)); m.cuff(G, 0.76, 1.15, 0.03, 0.062, FUR, th=0.02, sides=14, wob=lambda a, t: 1 + 0.06 * math.cos(a * 7)); rings(m, G, (0.78,), 0.028, 0.02, 0.016, CORD, 11)
        o, d, r = m.on(G, -0.2); a = 0.75 * (1 if s < 0 else -1); q = V((math.sin(a), -math.cos(a), 0)); [ring(m.bits, o + q * (r + 0.075) + V((0, 0, 0)) + V((q.y, -q.x, 0)) * k, q, 0.018, 0.014, 0.01, TRIM, G, sides=9) for k in ((0.03, -0.03) if s < 0 else ())]
    hl = m.staff(-0.15, 0.1, 0.03, WOOD); m.ball(hl(0, -0.17, 0), (0.04, 0.04, 0.04), TRIM, 'hand.r', g=0.9, seg=8, rings=5); m.blade(hl, [(-0.1, 0.1, 0.1), (-0.1, 0.1, 0.135)], TRIM, th=0.035); m.blade(hl, [(-0.045, 0.05, 0.135), (-0.045, 0.058, 0.25), (-0.045, 0.066, 0.4), (-0.045, 0.066, 0.46), (-0.012, 0.055, 0.55), (0.02, 0.026, 0.64)], METAL, th=0.02); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.03, 0.02, 0.01, CORD, 'hand.r', sides=8) for y in (-0.1, -0.03, 0.04)]      # his bowie knife
BLRED, TANL = c(122, 30, 26), c(150, 100, 64)
def _btrunk(b):
    m = b.man; v = tone(b, BLRED, 0.07, 22); a = np.arctan2(b.x, -b.y); up = 0.655 + 0.055 * np.cos(np.clip(a * 1.1, -1.57, 1.57)); lo = tone(b, c(92, 78, 72), 0.05, 50); lo = mix(lo, cloth(b, c(150, 48, 28)), (b.ax < 0.045) * (b.y < 0)); lo = mix(lo, lo * 0.45, line(np.mod(b.ax, 0.055) - 0.027, 0.004) * (b.y < 0) * (b.ax > 0.07)); bk = tone(b, c(124, 80, 58)) * (0.7 + 0.4 * ss(-0.5, 0.5, np.sin(b.z * 150))); v = np.where((b.z < up) & (b.y < 0.04), lo, v); v = np.where((b.y >= 0.04) & (b.z < 0.62), bk, v); v = np.where((b.y < 0) & (b.z > 0.93) & (b.ax < 0.1), tone(b, c(120, 88, 84), 0.08, 90), v)
    v = np.where((b.z > 1.0) & (b.ax < 0.09) & (b.y < 0), flesh(b), v); return np.where(b.z < m.HP.z + 0.2, _blegs(b), v)
def _blegs(b):      # red breeches with tan let in, the inner thighs bound in violet grey
    v = tone(b, c(146, 44, 40), 0.07, 40); a = np.abs(np.arctan2(b.x, -b.y)); d = np.minimum(np.abs(a - 0.95), np.abs(a - 2.25)) - 0.3 - 0.13 * np.sin(b.z * 44) * np.cos(b.z * 19); v = mix(v, tone(b, c(180, 124, 76), 0.04), ss(0.02, -0.02, d) * (b.z > 0.27)); v = mix(v, v * 0.45, line(d, 0.02, 0.03) * (b.z > 0.27)); v = mix(v, v * 0.6, line(np.minimum(np.abs(a - 0.95), np.abs(a - 2.25)) - 0.1 - 0.07 * np.sin(b.z * 44), 0.012, 0.03) * (b.z > 0.27)); wr = (b.ax < 0.25) & (b.z < 0.33) & (np.abs(b.y) < 0.4) & (b.ax > 0.03); return np.where(wr, cloth(b, c(100, 82, 104)) * (0.7 + 0.45 * ss(-0.4, 0.6, np.sin((b.z + 0.35 * b.ax) * 130))), v)
def _bsleeve(b):      # red at the shoulder, chevrons of ochre and olive, white teeth, grey scale; below the elbow an olive panel
    t = arm(b); g = np.arctan2(b.y, b.z - 0.965); q = t + 0.05 * np.abs(np.mod(g * 1.9099, 2) - 1); v = tone(b, BLRED, 0.05); v = np.where(q > 0.2, tone(b, c(204, 140, 62)), v); v = np.where((q > 0.29) & (q < 0.36), tone(b, c(112, 96, 46)), v); w = (t > 0.44) & (t < 0.63); v = np.where(w, cloth(b, c(206, 208, 198)) * (0.45 + 0.6 * ss(0.05, 0.25, zz(g * 1.9 + 3 * t * (np.sin(g * 6) > 0)))), v); v = mix(v, cloth(b, c(150, 26, 22)), line(t - 0.43, 0.025, 0.01)); v = np.where(t > 1.2, tone(b, BLRED), v); pn = (np.abs(np.mod(g + 0.9 + 3.14, 2.09) - 1.05) < 0.62) & (t > 1.24) & (t < 1.64); v = np.where(pn, tone(b, c(104, 92, 50)), v); d = np.abs(np.abs(np.mod(g + 0.9 + 3.14, 2.09) - 1.05) - 0.62); v = np.where((d < 0.12) & (t > 1.22) & (t < 1.66), cloth(b, TANL), v); return v
def _bfoot(b): y = b.y - bh('foot.l').y; toe = y + 0.13 + 0.2 * (b.z - 0.05); wrp = tone(b, c(110, 88, 58), 0.1, 60); wrp = mix(wrp, cloth(b, c(140, 26, 20)), ss(0.52, 0.6, b.noise(7.0, 2, 5)) + ss(0.03, 0.02, b.z)); v = np.where(toe < 0, tone(b, c(126, 72, 46), 0.03), wrp); return mix(v, v * 0.35, line(toe, 0.007))
goblin('weegli', 'knight', _, (_bsleeve, _btrunk, booted(_blegs, _bfoot, 0.18), None), iris=(112, 116, 150), mark=faced((188, 132, 52), earpaint((1.1, 0.86, 0.6))), chin_=(0.42, 0.5, 0.32), bare=True, bald=True, without=('Hair',), dye=dict(skin=((42, 74, 10), (118, 166, 50)), eyes=((110, 50, 0), (235, 140, 30))), HAIR=c(34, 32, 48), VEST=lambda b: tone(b, c(118, 34, 26)), LEATHER=lambda b: tone(b, TANL), CLOTH=lambda b: cloth(b, c(150, 28, 24)), FIN=lambda b: tone(b, c(178, 22, 18), 0.06, 60), KIT=c(212, 208, 188), FUR=c(150, 128, 92), STRAP=lambda b: tone(b, c(84, 50, 36)) * (0.75 + 0.35 * zz(b.x * 14 + 2 * np.abs(b.z - b.man.HP.z - 0.215) * 9)), CORD=c(110, 70, 48), METAL=shine(196, 198, 204), TRIM=shine(196, 150, 80), SASH=c(120, 130, 156), WOOD=c(84, 52, 34), SOLE=c(126, 72, 46))

def lock(m, P, w, th=0.016, n=9):      # a flat lock of hair lying on the head through points in its own units, to a point
    L = [m.hp(*p) for p in P]; vs = []; C = m.hp(0, 0.03, 0.03)
    for t in np.linspace(0, len(L) - 1, n):
        i = min(int(t), len(L) - 2); a, b, c_, d = L[max(0, i - 1)], L[i], L[i + 1], L[min(len(L) - 1, i + 2)]; f = t - i; v = 0.5 * ((2 * b) + (c_ - a) * f + (2 * a - 5 * b + 4 * c_ - d) * f * f + (3 * b - a - 3 * c_ + d) * f ** 3); g = ((c_ - a) * (1 - f) + (d - b) * f).normalized(); q = V((v.x - C.x, v.y - C.y, (v.z - C.z) * 0.5)); q = (q - g * q.dot(g)).normalized(); e = g.cross(q); u = t / (len(L) - 1); k = w * (0.6 + 1.3 * u - 1.85 * u ** 3); vs += [v - e * k, v + q * th, v + e * k, v - q * th * 0.6]
    m.hair.add(vs, [(i * 4 + j, i * 4 + (j + 1) % 4, i * 4 + 4 + (j + 1) % 4, i * 4 + 4 + j) for i in range(n - 1) for j in range(4)] + [(3, 2, 1, 0), tuple(n * 4 - 4 + j for j in range(4))], HAIR, [0.3 + 0.5 * (i // 4) / n + 0.2 * (i % 4 == 1) for i in range(n * 4)], 'head')
def _(m):      # Bijou: a corset of dark leather laced at the sides, plates of bronze set with pearls, her hair pinned up and swept over one eye
    CH, HP, hp = m.CH, m.HP, m.hp; m.btree = trunk(m, CH.z + 0.0, HP.z + 0.1, 0.235, 0.19, SASH2, 0.78); isles(m, lambda lo, hi: lo.x * hi.x > 0 and max(hi.x, -lo.x) < 0.24 and min(abs(hi.x), abs(lo.x)) > 0.12); ears_(m, lambda t: 50 + 25 * t, 0.85, 0.85)
    K.ellipsoid(m.hair, hp(0, 0.042, 0.05), (0.168 * m.hs, 0.172 * m.hs, 0.172 * m.hs), HAIR, 'head', g=0.4, seg=15, rings=9); K.ellipsoid(m.hair, hp(0, 0.125, -0.05), (0.12 * m.hs, 0.085 * m.hs, 0.1 * m.hs), HAIR, 'head', g=0.3, seg=11, rings=6)
    [lock(m, P, w) for P, w in ((((0.09, -0.02, 0.225), (0.02, -0.14, 0.18), (-0.06, -0.205, 0.09), (-0.115, -0.2, -0.035)), 0.05), (((0.1, -0.06, 0.205), (0.05, -0.165, 0.15), (-0.03, -0.215, 0.075), (-0.075, -0.222, -0.02)), 0.045), (((0.06, 0.02, 0.235), (-0.04, -0.11, 0.19), (-0.125, -0.165, 0.08), (-0.15, -0.155, -0.075)), 0.055), (((0.03, 0.04, 0.235), (-0.08, -0.06, 0.19), (-0.165, -0.09, 0.07), (-0.178, -0.085, -0.095)), 0.055), (((0.11, -0.08, 0.19), (0.08, -0.175, 0.13), (0.02, -0.212, 0.085), (-0.02, -0.218, 0.03)), 0.034),
        (((0.08, -0.04, 0.215), (0.14, -0.13, 0.13), (0.172, -0.135, 0.0), (0.165, -0.13, -0.26)), 0.042), (((0.08, 0.0, 0.22), (0.165, -0.08, 0.12), (0.186, -0.085, 0.0), (0.18, -0.08, -0.15)), 0.045))]      # swept from her left across her right eye, a long lock before her left ear
    o = hp(-0.075, 0.1, 0.2); ax = V((-0.4, 0.35, 1)).normalized(); ring(m.bits, o, ax, 0.06, 0.035, 0.016, KIT, 'head', sides=12); K.ellipsoid(m.hair, o + ax * 0.075, (0.085, 0.085, 0.075), HAIR, 'head', g=0.4, seg=12, rings=8); K.ellipsoid(m.hair, o + ax * 0.13, (0.055, 0.055, 0.05), HAIR, 'head', g=0.4, seg=10, rings=6)
    [m.tg(o + ax * 0.09 + V((math.sin(a), math.cos(a), 0)) * 0.05, V((math.sin(a), math.cos(a), u)), L, 0.02, HAIR, part=m.hair, rings=5, bend=V((0.4, 0, -0.6)), bendk=1.0) for a, u, L in ((0.3, 1.2, 0.15), (1.5, 0.5, 0.13), (2.6, 1.6, 0.14), (3.9, 0.6, 0.15), (5.2, 0.8, 0.16), (4.6, 0.1, 0.12))]; [m.tg(hp(x, 0.05, 0.19), (x * 4, 0.3, 1), 0.12, 0.022, HAIR, part=m.hair, rings=4) for x in (0.06, 0.09, 0.02)]
    H = K.surface([m.headm])      # rings through her left ear, a plug and two dark stones in both
    for s in (1, -1):
        for x, z, r, pid in ((0.19, -0.045, 0.026, FUR), (0.21, -0.012, 0.014, FIN), (0.228, 0.012, 0.014, FIN)):
            h = K.hit(H, hp(x * s, -2, z), V((0, 1, 0)))[0]; h and m.ball(h + V((0, -0.012, 0)), (r, r * 0.7, r), pid, 'head', g=0.9, seg=8, rings=5)
    for x, z in ((0.262, 0.115), (0.252, 0.16)): ring(m.bits, hp(x, 0.02, z), V((0, 0, 1)) + V((0.5, 0.2, 0)), 0.026, 0.012, 0.009, KIT, 'head', sides=10)
    lathe(m, m.HD + V((0, 0.02, -0.075)), V((0, 0, 1)), [(0, 0.15), (0.02, 0.125), (0.075, 0.115), (0.075, 0.1)], SASH, 'chest', 14); ring(m.bits, m.HD + V((0, 0.02, -0.06)), V((0, 0, 1)), 0.13, 0.018, 0.012, FUR, 'chest', sides=14)
    for s in (1, -1):
        p = m.front(0.085 * s, 0.87) or CH; m.ball(p + V((0, 0.04, 0)), (0.092, 0.09, 0.08), VEST, 'chest', g=0.6, seg=12, rings=8); cord(m, [p + V((0.09 * s, 0.0, 0.05)), p + V((0.075 * s, -0.045, -0.03)), p + V((0, -0.055, -0.055)), p + V((-0.07 * s, -0.035, -0.03)), V((0, p.y - 0.02, 0.9))], 0.008, FUR, 'chest', n=9, sides=4)
        for i, z in enumerate(np.linspace(0.75, 0.53, 5)):      # laces down her sides
            p, q = m.at(0.95 * s, z)
            if p: e = V((q.y, -q.x, 0)); [cord(m, [p + q * 0.02 + e * 0.035 * k + V((0, 0, 0.022)), p + q * 0.02 - e * 0.035 * k - V((0, 0, 0.022))], 0.007, FUR, 'chest', n=3, sides=4) for k in (1, -1)]
        p = K.hit(m.btree, V((0.13 * s, 4, 0.95)), V((0, -1, 0)))[0]; p and buckle_at(m, p + V((0, 0.018, 0)), METAL, 'chest'); flat_on(m, [(0.12 * s, 0.965), (0.125 * s, 0.9), (0.12 * s, 0.82)], 0.022, STRAP, 1, 0.012, 5)
    m.belt(0.16, 0.05, STRAP, th=0.036)
    for i in range(22):      # a cord plaited over the belt
        a = math.tau * i / 22; p, q = m.at(a, HP.z + 0.16)
        if p: e = V((q.y, -q.x, 0)); cord(m, [p + q * 0.04 + e * 0.03 + V((0, 0, 0.018 * (-1) ** i)), p + q * 0.046 - e * 0.03 - V((0, 0, 0.018 * (-1) ** i))], 0.009, FUR, 'hips', n=2, sides=4)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for (cx, cz, tz), rr, pp in (((0.08, 0.13, 0.5), (0.18, 0.225), ((0.0, 5, 0.03), (0.1, 3, 0.022))), ((0.19, 0.035, 0.85), (0.15, 0.195), ((0.075, 4, 0.026),))):      # two plates a shoulder, pearls along each
            o = u + V((cx * s, 0, cz)); d = V((math.sin(tz) * s, 0, math.cos(tz))); t = V((math.cos(tz) * s, 0, -math.sin(tz))); y = V((0, 1, 0)); vs = []; n = 7
            for h, k in ((-0.03, 1.0), (0.0, 1.03), (0.055, 0.72), (0.075, 0.3)): vs += [o + d * (h - 0.05 * (b * b)) + t * (a * rr[0] * k) + y * (b * rr[1] * k) for a, b in ((-0.85, -0.7), (-0.85, 0.7), (0.0, 1.0), (0.75, 0.75), (1.0, 0.0), (0.75, -0.75), (0.0, -1.0))]
            m.bits.add(vs, [(i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j)[::-s] for i in range(3) for j in range(n)] + [tuple(range(3 * n, 4 * n))[::-s], tuple(range(n))[::s]], VEST2, [0.1] * n + [0.35] * n + [0.8] * n + [1.0] * n, 'chest')
            T = K.surface([(lambda P_: (P_.add(vs, [(i * n + j, i * n + (j + 1) % n, i * n + n + (j + 1) % n, i * n + n + j) for i in range(3) for j in range(n)] + [tuple(range(3 * n, 4 * n))], 1, 0.5, 'chest'), P_.build())[1])(K.Part('_t'))])
            for a, k, r in pp:
                for b_ in np.linspace(-0.68, 0.68, k):
                    h = K.hit(T, o + t * (a * 0.95 + 0.02 - 0.05 * b_ * b_) + y * (b_ * rr[1]) + d * 0.5, -d)[0]; h and m.ball(h, (r, r, r * 0.6), KIT, 'chest', d.to_track_quat('Z', 'Y'), 0.95, 6, 4)
            bpy.data.objects.remove(bpy.data.objects['_t'])
        U, L, G = f'upperarm.{x}', f'lowerarm.{x}', f'lowerleg.{x}'; rings(m, U, (0.66,), 0.01, 0.03, 0.018, SASH, 11); rag(m, U, 0.68, 0.014, 0.045, 13, CREST, 1, 0.1)
        m.cuff(L, -0.06, 0.12, 0.03, 0.026, LEATHER, th=0.02, sides=11); rag(m, L, 0.1, 0.02, 0.03, 12, LEATHER, 1, 0.2); tied(m, L, 0.24, 0.6, 0.012, STRAP, 3); [cord(m, [p + V((0.03, 0, 0)), p + V((0.03, -0.035, -0.01)), p + V((-0.03, -0.035, -0.01)), p + V((-0.03, 0, 0)), p + V((0.03, 0, 0))], 0.006, METAL, L, n=5, sides=4) for t in (0.3, 0.42, 0.54) for p, q in (on_arm(m, L, t, 0.5, 0.034),)]
        m.cuff(L, 0.68, 0.84, 0.024, 0.026, SASH, th=0.02, sides=11); H_ = f'hand.{x}'; [m.tg(m.on(L, 0.8)[0] + V((0.0, 0.04 * j, m.on(L, 0.8)[2] + 0.026)), (s, 0.22 * j, 0.0), 0.18, 0.026, CREST, H_, flat=0.6, rings=3, bend=V((0, 0, -1)), bendk=0.5, profile=lambda t: 1 - 0.6 * t) for j in (-1.5, -0.5, 0.5, 1.5)]      # pale quills over the back of the hand
        W = f'upperleg.{x}'; o = V((0.171 * s, 0, 0)); [rings(m, W, (t,), 0.014, 0.034, 0.016, STRAP, 14) for t in (0.15, 0.6)]
        for t in (0.15, 0.6): o, d, r = m.on(W, t); a = 0.5; q = V((math.sin(a) * s, -math.cos(a), 0)); e = V((q.y, -q.x, 0)); p = o + q * (r + 0.034); P = [p + e * (0.028 * i) + V((0, 0, 0.024 * j)) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1), (-1, -1))]; [cord(m, [P[i], P[i + 1]], 0.008, METAL, W, n=2, sides=4) for i in range(4)]
        m.cuff(G, -0.3, 0.1, 0.075, 0.04, LEATHER, th=0.026, sides=11); m.cuff(G, 0.05, 0.92, 0.035, 0.022, VEST, th=0.022, sides=11); rings(m, G, (0.28, 0.6), 0.032, 0.026, 0.016, STRAP, 11); [cord(m, [o + V((k * 0.03, -r - 0.05, 0.012)), o + V((k * 0.03, -r - 0.05, -0.012))], 0.007, METAL, G, n=2, sides=4) for t in (0.28, 0.6) for o, d, r in (m.on(G, t),) for k in (1, -1)]
VEST2 = 84; NAMES['VEST2'] = VEST2
BJBR, BJDK = c(66, 52, 42), c(40, 34, 32)
def _jt(b):
    m = b.man; a = np.abs(np.arctan2(b.x, -b.y)); v = tone(b, c(58, 46, 38), 0.04, 30); v = mix(v, v * 0.5, line(np.mod(b.ax, 0.07) - 0.035, 0.004) * (b.y < 0) * (b.z < 0.82)); bk = tone(b, c(88, 74, 62)) * (0.88 + 0.14 * ss(-0.6, 0.6, np.sin((b.z - 2.5 * b.ax * b.ax) * 75))); v = np.where((b.y > 0.03) & (b.ax < 0.15), bk, v); v = mix(v, tone(b, c(36, 36, 56)), line(a - 1.35, 0.17, 0.02) * (b.z > 0.45)); v = mix(v, cloth(b, c(24, 20, 20)), line(a - 0.95, 0.11, 0.02) * (b.z < 0.8) * (b.z > 0.45)); sk = (b.y < 0) & (b.z > 0.93 - 0.03 * np.abs(np.sin(b.ax * 24))) & (b.ax < 0.105); v = np.where(sk, flesh(b), v); return np.where(b.z < m.HP.z + 0.15, _jl(b), v)
def _jl(b):
    v = tone(b, c(62, 52, 36), 0.05, 44); sd = (b.ax > 0.2) & (np.abs(b.y) < 0.1); v = np.where(sd, cloth(b, c(30, 26, 24)), v); la = np.minimum(np.abs(b.y - 0.06 * (2 * np.mod(b.z * 22, 1) - 1)), np.abs(b.y + 0.06 * (2 * np.mod(b.z * 22, 1) - 1))); v = mix(v, cloth(b, c(176, 156, 124)), line(la, 0.007) * sd * (np.abs(b.y) < 0.075)); return mix(v, v * 0.4, line(np.abs(b.y) - 0.1, 0.006) * (b.ax > 0.18))
def _jh(b): u = b.ax - bone_x('hand.l'); return np.where(u > 0.1, cloth(b, c(206, 128, 24)), mix(tone(b, c(58, 50, 50), 0.03), cloth(b, c(28, 24, 26)), line(u - 0.1, 0.008) + line(np.mod(b.y * 16, 1) - 0.5, 0.06, 0.05) * (u > 0.03)))
def _js(b): t = arm(b); return np.where(t < 0.68, tone(b, c(58, 46, 38), 0.04), np.where(t > 1.6, tone(b, c(58, 50, 50)), flesh(b)))
def _jf(b): y = b.y - bh('foot.l').y; v = tone(b, c(64, 44, 34), 0.04, 50); st = (line(y + 0.1, 0.006) + line(b.z - 0.035, 0.005) + line(b.ax - 0.171, 0.005) * (y < -0.1)); return mix(v, cloth(b, c(118, 84, 60)), np.clip(st, 0, 1) * (np.sin((b.x + b.y + b.z) * 190) > -0.2) * 0.9)
def _jmark(m, b, x, y, z):      # plum lips, an orange tip to her nose, orange lids
    e = earpaint((1.15, 0.92, 0.55), 0.75)(m, b, x, y, z); lip = ss(1, 0.75, np.hypot(x / 0.05, (z + 0.098) / 0.021)) * ss(-0.05, -0.08, y); sk = ss(1.02, 1.12, b.src[..., 1:2] / np.maximum(b.src[..., :1], 0.03)); lid = 0.6 * sk * ss(1.35, 0.8, np.hypot((np.abs(x) - 0.066) / 0.05, (z - 0.006) / 0.034)) * ss(-0.05, -0.08, y); w = e * (1 + lid * (np.array((1.35, 0.8, 0.35), np.float32) - 1)) * (1 - lip) + lip * np.array((0.55, 0.13, 4.0), np.float32)
    d = np.hypot(np.abs(x) - 0.067, z + 0.004); eye = (b.src[..., 2:3] > 0.4 * b.src[..., 1:2]) * (b.src.max(-1, keepdims=True) > 0.16) * (y < -0.1) * (d < 0.026) * (z < 0.009); c_ = np.array((226, 220, 204), np.float32) / 255; c_ = mix(c_, np.array((96, 150, 140), np.float32) / 255, ss(0.0125, 0.011, d)); c_ = mix(c_, np.array((14, 14, 18), np.float32) / 255, np.maximum(ss(0.006, 0.005, d), 0.6 * line(d - 0.012, 0.001, 0.001))); return mix(w, c_ / np.maximum(b.src, 0.03), eye)      # (grey-green eyes)
goblin('bijou', 'mage', _, (_js, _jt, booted(_jl, _jf, 0.15), _jh), topknot=False, nose=1.7, flat=True, bare=True, iris=(104, 146, 160), mark=_jmark, dye=dict(skin=((66, 88, 2), (176, 200, 20)), hair=((18, 14, 26), (62, 52, 78)), eyes=((40, 60, 50), (140, 180, 160))), HAIR=c(42, 34, 54), SASH2=_jt, VEST=lambda b: tone(b, c(56, 44, 36)), VEST2=lambda b: tone(b, c(88, 74, 28)) * (0.6 + 0.6 * b.g), KIT=((90, 96, 96), (190, 200, 196), (250, 255, 250)), SASH=lambda b: tone(b, c(78, 64, 58)), STRAP=c(38, 36, 44), LEATHER=lambda b: tone(b, c(128, 100, 66)), FUR=c(190, 164, 122), CREST=c(128, 140, 118), FIN=c(74, 20, 44), METAL=shine(150, 150, 158), CORD=c(120, 96, 70), SOLE=c(64, 44, 34))

def _(m):      # Knot Thimblejack: a navy waistcoat edged in gold on a pink shirt front, white sleeves, plum breeches, a violet stone at his belt
    CH, HP = m.CH, m.HP; ears_(m, UPEARS, 1.25, 0.92, hook=1)
    for s in (1, -1):      # the gold edge, worked in curls at the top
        P = flat_on(m, [(0.1 * s, 0.985), (0.082 * s, 0.9), (0.07 * s, 0.8), (0.062 * s, 0.66), (0.062 * s, 0.53)], 0.016, TRIM, -1, 0.026, 11); [m.ball(P[i] + V((dx * s, -0.018, dz)), (r, 0.014, r), TRIM, 'chest', g=0.9, seg=7, rings=4) for i, dx, dz, r in ((0, 0.018, 0.03, 0.02), (0, -0.012, 0.012, 0.014), (1, 0.026, 0.0, 0.022), (2, 0.02, 0.0, 0.016), (4, 0.0, 0.0, 0.02)) if i < len(P)]; m.tg(P[0] + V((0, -0.016, 0.02)), (0.6 * s, 0, 1), 0.07, 0.02, TRIM, 'chest', rings=4)
        for z in (0.68, 0.6): p, q = m.at(1.12 * s, z); p and m.ball(p + q * 0.012, 0.014, TRIM, 'chest', g=1, seg=7, rings=4)
        for z in (0.68, 0.6): p, q = m.at(1.5 * s, z); p and m.ball(p + q * 0.012, 0.014, TRIM, 'chest', g=1, seg=7, rings=4)
    for z, dz in ((0.89, 0.04), (0.78, 0.035)): [m.ball((m.front(x, z - dz * (1 - (x / 0.08) ** 2)) or CH) + V((0, -0.022, 0)), 0.0105, TRIM, 'chest', g=0.9, seg=5, rings=4) for x in np.linspace(-0.075, 0.075, 9)]      # two chains across
    [m.tg(m.HD + V((0.075 * s, -0.12, -0.05)), (-0.42 * s, -0.12, -1), 0.13, 0.04, KIT, 'chest', flat=0.35, rings=4) for s in (1, -1)]
    m.belt(0.205, 0.13, STRAP, th=0.042); f = (m.front(0, HP.z + 0.2) or HP) + V((0, -0.05, 0)); m.ball(f, (0.105, 0.022, 0.066), TRIM, 'hips', g=0.35, seg=18, rings=8); cord(m, [f + V((0.092 * math.sin(a), -0.016, 0.055 * math.cos(a))) for a in np.linspace(0, math.tau, 13)], 0.013, TRIM, 'hips', n=22, sides=5); m.ball(f + V((0, -0.016, 0)), (0.062, 0.022, 0.034), FIN, 'hips', g=0.9)
    for a in (0.8, -0.8): p, q = m.at(a, HP.z + 0.205); p and ring(m.bits, p + q * 0.05, q, 0.03, 0.016, 0.014, TRIM, 'hips', sides=13)
    for a in np.linspace(0.8, math.tau - 0.8, 13):      # the waistcoat's tails under the belt, open before, ragged
        p, q = m.at(a, HP.z + 0.13)
        if p: e = V((q.y, -q.x, 0)) * 0.085; k = 0.05 + 0.016 * (int(a * 7) % 2) + 0.03 * abs(math.sin(a / 2)); vs = [p + q * 0.012 - e, p + q * 0.012 + e, p + q * 0.05 + e * 1.08 - V((0, 0, k)), p + q * 0.055 - e * 1.08 - V((0, 0, k * 0.86))]; m.bits.add(vs + [v - q * 0.016 for v in vs], [(0, 1, 2, 3)[::-1], (4, 5, 6, 7), (3, 2, 6, 7)[::-1], (0, 3, 7, 4)[::-1], (2, 1, 5, 6)[::-1]], VEST, 0.6, 'hips')
    for s, x in SIDES:
        U, L, G = f'upperarm.{x}', f'lowerarm.{x}', f'lowerleg.{x}'; m.cuff(L, 0.05, 0.62, 0.022, 0.04, CLOTH, th=0.02, sides=15); m.cuff(L, 0.6, 0.78, 0.042, 0.02, CLOTH, th=0.02, sides=15); m.cuff(L, 0.76, 1.02, 0.026, 0.036, KIT, th=0.022, sides=16)
        for t in (0.84, 0.94): p, q = on_arm(m, L, t, -1.0, 0.034); e = V((0, q.z, -q.y)); cord(m, [p - e * 0.04 + V((0.01 * s, 0, 0)), p - e * 0.015 - V((0.014 * s, 0, 0)), p + e * 0.012 + V((0.012 * s, 0, 0)), p + e * 0.04 - V((0.01 * s, 0, 0))], 0.0075, TRIM, L, n=8, sides=4)
        m.cuff(G, -0.3, 0.75, 0.075, 0.03, SOLE, th=0.03, sides=17); rings(m, G, (-0.22,), 0.066, 0.036, 0.02, LEATHER, 17); rings(m, G, (-0.07,), 0.062, 0.012, 0.018, TRIM, 17); rings(m, G, (-0.37,), 0.074, 0.013, 0.018, TRIM, 17)
KNAVY = c(22, 42, 78)
def _nt(b):
    m = b.man; a = np.abs(np.arctan2(b.x, -b.y)); v = tone(b, KNAVY, 0.09, 40); e = 0.062 + 0.03 * ss(0.75, 1.0, b.z); sh = tone(b, c(190, 152, 136)) * (0.76 + 0.32 * ss(-0.7, 0.4, np.sin(b.x * 150))); v = np.where((b.ax < e + 0.01) & (b.y < 0), sh, v); gap = line(a - 1.31, 0.1 + 0.22 * ss(0.7, 0.86, b.z), 0.01) * (b.z > 0.5) * (b.ax < 0.34); rung = (np.abs(b.z - 0.68) < 0.016) | (np.abs(b.z - 0.6) < 0.016) | (np.abs(b.z - 0.53) < 0.012); v = mix(v, np.where(rung, v, sh), gap); v = mix(v, v * 0.35, line(np.abs(a - 1.31) - 0.11 - 0.22 * ss(0.7, 0.86, b.z), 0.012, 0.02) * (b.z > 0.5)); v = np.where((b.y < 0) & (b.z > 0.925 + 1.5 * b.ax) & (b.ax < 0.09), flesh(b), v); return np.where(b.z < m.HP.z + 0.19, _nl(b), v)
def _nl(b):
    v = tone(b, c(140, 62, 82), 0.13, 46); pk = (b.ax > 0.2) & (np.abs(b.y) < 0.11) & (b.z < 0.4) & (b.z > 0.27); v = np.where(pk, v * (0.55 + 0.6 * ss(-0.4, 0.6, np.sin(b.z * 160))), v); return mix(v, MT(b, *shine(204, 134, 50)), line(np.abs(b.y) - 0.11, 0.007) * (b.ax > 0.2) * (b.z < 0.4) * (b.z > 0.27))
def _nf(b): v = tone(b, c(132, 78, 32), 0.06, 40); return mix(v, v * 0.4, ss(0.03, 0.02, b.z) + 0.6 * line(b.y - bh('foot.l').y + 0.1 - 0.6 * (b.z - 0.1), 0.004, 0.012))
WHITEL = lambda b: cloth(b, c(206, 200, 186)) * (0.84 + 0.18 * np.sin(b.ax * 58 + 4 * np.sin(b.z * 13 + b.y * 9)))
goblin('knot', 'knight', _, (WHITEL, _nt, booted(_nl, _nf, 0.2), lambda b: np.where(b.ax < bone_x('hand.l') + 0.12, mix(tone(b, c(98, 60, 112), 0.05, 50), cloth(b, c(50, 28, 60)), line(b.ax - bone_x('hand.l') - 0.115, 0.006)), flesh(b))), iris=(118, 112, 205), mark=faced((188, 132, 52), earpaint()), chin_=(0.46, 0.55, 0.36), face=(0.9, 0.92, 0.95), bare=True, bald=True, without=('Hair',), dye=dict(skin=((44, 78, 8), (128, 180, 34)), eyes=((40, 30, 90), (140, 130, 220))), VEST=lambda b: tone(b, KNAVY, 0.05, 40), CLOTH=WHITEL, KIT=c(222, 218, 208), STRAP=lambda b: tone(b, c(56, 58, 56)) * (1 - 0.5 * line(np.abs(b.z - b.man.HP.z - 0.205) - 0.045, 0.004)), SASH=c(34, 36, 38), TRIM=shine(210, 146, 54), FIN=((50, 20, 110), (130, 90, 210), (220, 190, 255)), LEATHER=c(104, 28, 44), SOLE=lambda b: tone(b, c(140, 84, 36), 0.05, 50))

BEAM = 85; NAMES['BEAM'] = BEAM
def _(m):      # Demolisher Engineer Blastwrench: a white leather waistcoat hooked in bronze, bronze plate to his fingertips, a green eyeglass that throws a beam, a ring in his nose, a wrench
    CH, HP, hp = m.CH, m.HP, m.hp; tail(m, CORD, CORD); ears_(m, lambda t: 27 + 14 * t, 1.12, 1.0)
    ring(m.bits, hp(0, 0.0, 0.075), V((0, -0.12, 1)), 0.146 * m.hs, 0.034, 0.016, SASH, 'head', sides=20)
    d = V((-0.12, -1, 0.0)).normalized(); o = hp(-0.068, -0.12, 0.012); lathe(m, o, d, [(0, 0.062), (0.05, 0.068), (0.075, 0.074), (0.1, 0.072), (0.1, 0.055), (0.085, 0.05)], SASH, 'head', 14); m.ball(o + d * 0.088, (0.054, 0.02, 0.054), GLOW, 'head', d.to_track_quat('-Y', 'Z'), 0.9, 12, 8); lathe(m, o + d * 0.1, d, [(0, 0.05), (0.09, 0.056), (0.2, 0.064)], BEAM, 'head', 12); cord(m, [o + V((0.05, -0.02, 0.03)), hp(0.03, -0.17, 0.05), hp(0.1, -0.135, 0.055)], 0.013, SASH, 'head', n=6, sides=5); [m.ball(o + d * 0.05 + V((0.068 * math.sin(a), 0, 0.068 * math.cos(a))), 0.01, STRAP, 'head', g=1, seg=5, rings=3) for a in (0.6, 2.2, 3.8, 5.4)]
    ring(m.bits, hp(0, -0.225, -0.062), V((0.1, -1, 0.35)), 0.026, 0.012, 0.01, METAL, 'head', sides=12)
    o = m.HD + V((0, 0.03, -0.075)); n = 15; vs = []      # his collar, standing behind, open before
    for h, r in ((0, 0.155), (0.085, 0.165)):
        for i in range(n): a = 0.75 + (math.tau - 1.5) * i / (n - 1); k = h * (1 + 0.35 * abs(math.sin(a / 2)) + 0.18 * (i % 2 if h else 0)); vs += [o + V((r * math.sin(a), -r * math.cos(a), k)), o + V(((r - 0.016) * math.sin(a), -(r - 0.016) * math.cos(a), k))]
    q = 2 * n; m.bits.add(vs, [(i * 2, i * 2 + 2, q + i * 2 + 2, q + i * 2) for i in range(n - 1)] + [(i * 2 + 3, i * 2 + 1, q + i * 2 + 1, q + i * 2 + 3) for i in range(n - 1)] + [(q + i * 2, q + i * 2 + 2, q + i * 2 + 3, q + i * 2 + 1) for i in range(n - 1)] + [(0, q, q + 1, 1), (2 * n - 2, 2 * n - 1, 2 * q - 1, 2 * q - 2)], VEST, [0.2] * q + [1.0] * q, 'chest')
    for z in np.linspace(0.93, 0.565, 7):      # hooks and eyes down the front
        p = m.front(0, z)
        if p: m.ball(p + V((0, -0.016, 0)), (0.012, 0.012, 0.016), TRIM, 'chest', g=1, seg=5, rings=3); [m.tg(p + V((0.006 * s, -0.016, 0)), (s, -0.1, 0.35), 0.045, 0.012, TRIM, 'chest', rings=3, sides=4, bend=V((-s, 0, 1)), bendk=1.0) for s in (1, -1)]
    flat_on(m, [(0, 0.96), (0, 0.75), (0, 0.53)], 0.007, TRIM, -1, 0.012, 9)
    for s in (1, -1):      # bronze worked in knots at the collar, the seams
        [cord(m, [(m.front((0.1 + a) * s, 0.965 + z) or CH) + V((0, -0.016, 0)) for a, z in L], 0.0075, TRIM, 'chest', n=9, sides=4) for L in (((-0.025, 0.03), (0.02, 0.02), (0.035, -0.015), (0.0, -0.025), (-0.01, 0.0), (0.02, 0.03)), ((0.045, 0.025), (0.005, -0.005), (-0.025, -0.04), (0.01, -0.05), (0.035, -0.03)))]
        for i, z in enumerate((0.76, 0.71, 0.66, 0.61)): p, q = m.at(1.5 * s, z); p and m.ball(p + q * 0.008, (0.008, 0.03, 0.008), TRIM, 'chest', g=0.4, seg=5, rings=3)
    m.belt(0.2, 0.125, STRAP, th=0.038); [m.belt(z, 0.012, CORD, th=0.043) for z in (0.143, 0.257)]; f = (m.front(0, HP.z + 0.2) or HP) + V((0, -0.05, 0)); m.ball(f, (0.094, 0.026, 0.06), FIN, 'hips', g=0.75, seg=14, rings=6); ring(m.bits, f + V((0, -0.01, 0)), V((0, -1, 0)), 0.05, 0.012, 0.01, FIN, 'hips', sides=12); [cord(m, [f + V((-0.05, -0.022, z)), f + V((0, -0.03, z * 1.2)), f + V((0.05, -0.022, z))], 0.007, TRIM, 'hips', n=5, sides=4) for z in (-0.02, 0.0, 0.02)]
    for s, x in SIDES:
        U, L, G, H = f'upperarm.{x}', f'lowerarm.{x}', f'lowerleg.{x}', f'hand.{x}'; u = bh(U)
        m.shell(s, x, (0.05, 0, 0.03), (0.15, 0.17, 0.11), LEATHER, 0.5, 0.7, bone='chest', seg=12, rings=6); ring(m.bits, u + V((0.09 * s, 0, 0.01)), V((1 * s, 0, -0.35)), 0.15, 0.026, 0.018, METAL, 'chest', sides=11); m.cuff(U, 0.42, 0.7, 0.045, 0.04, LEATHER, th=0.022, sides=11); rings(m, U, (0.72,), 0.032, 0.024, 0.018, METAL, 11); m.cuff(U, 0.74, 1.0, 0.026, 0.02, LEATHER, th=0.02, sides=11)
        m.cuff(L, 0.0, 0.85, 0.11, 0.062, LEATHER, th=0.028, sides=11); rings(m, L, (-0.02,), 0.1, 0.05, 0.026, LEATHER, 11); rings(m, L, (0.07, 0.86), 0.104, 0.022, 0.018, METAL, 11) if False else (rings(m, L, (0.09,), 0.098, 0.022, 0.018, METAL, 11), rings(m, L, (0.84,), 0.052, 0.024, 0.018, METAL, 17)); [m.ball(p, 0.014, METAL, L, g=1, seg=5, rings=3) for a in (-1.3, 1.3, 0.0) for p, q in (on_arm(m, L, 0.76, a, 0.07),)]
        P = [on_arm(m, L, t, a, 0.1 - 0.03 * (t - 0.3)) for t, a in ((0.78, -0.75), (0.55, -0.72), (0.42, -0.4), (0.38, 0.0), (0.42, 0.4), (0.55, 0.72), (0.78, 0.75))]; cord(m, [p for p, q in P], 0.013, METAL, L, n=15, sides=5)      # the silver arch on the back of each gauntlet
        h0, h1 = bh(H), bt(H); [m.ball(h0 + V((0.17 * s, 0.045 * j, 0.045)), (0.055, 0.021, 0.03), LEATHER, H, g=0.8, seg=6, rings=4) for j in (-1.4, -0.45, 0.5, 1.4)]; [m.ball(h0 + V((0.225 * s, 0.045 * j, 0.0)), (0.028, 0.021, 0.045), LEATHER, H, g=0.95, seg=6, rings=4) for j in (-1.4, -0.45, 0.5, 1.4)]
        m.cuff(G, -0.32, 0.75, 0.07, 0.03, SOLE, th=0.03, sides=11); m.cuff(G, -0.4, 0.05, 0.082, 0.088, CLOTH, th=0.024, sides=11)
    hl = m.staff(-0.24, 0.38, 0.032, METAL); [cord(m, [hl(0, 0.36, 0), hl(0.09 * s, 0.41, 0), hl(0.125 * s, 0.52, 0), hl(0.075 * s, 0.63, 0), hl(0.05 * s, 0.64, 0)], lambda t: 0.042 - 0.012 * t, METAL, 'hand.r', n=7, sides=5, flat=0.7) for s in (1, -1)]; ring(m.bits, hl(0, -0.29, 0), hl(0, 0, 1) - hl(0, 0, 0), 0.04, 0.035, 0.03, METAL, 'hand.r', sides=9); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.032, 0.02, 0.008, STRAP, 'hand.r', sides=8) for y in (-0.14, -0.06, 0.02, 0.1)]
    old = K.materials
    def mats(form, parts, tex, kinds): K.materials = old; return old(form, parts, tex, {**kinds, '_beam_glow': ([BEAM], 0.7, 0.1)})      # (light is see-through)
    K.materials = mats
WLEA, BRZ = c(176, 180, 190), ((104, 44, 18), (206, 138, 72), (255, 226, 164))
def _bronze(b): v = cloth(b, BRZ); n = b.noise(6.0, 2, 8); k = np.sin(b.ax * 24 + 5 * n + 2 * np.arctan2(b.y, b.z - 0.965)); return mix(v * (0.62 + 0.5 * ss(-0.7, 0.8, k)), rgb(255, 232, 178) * b.occ, ss(0.8, 1.0, k) * 0.55)
def _et(b):
    m = b.man; a = np.abs(np.arctan2(b.x, -b.y)); v = tone(b, WLEA, 0.0) * (0.92 + 0.09 * np.sin(b.z * 36 + 2.5 * np.cos(b.x * 13) + (b.y > 0) * 12 * b.ax + 5 * b.noise(4.0, 2, 7))); sd = line(a - 1.45, 0.3, 0.012) * (b.z < 0.86); v = mix(v, tone(b, c(138, 156, 170), 0.06, 40), sd); v = mix(v, cloth(b, c(172, 112, 50)), line(a - 1.14 - 0.02 * np.sin(b.z * 60), 0.016, 0.01) + line(a - 1.76 - 0.4 * (b.z > 0.86) * (b.z - 0.86) * 3, 0.016, 0.01)); nk = (b.y < 0) & (b.z > 0.935 + 0.9 * b.ax) & (b.ax < 0.09); e = line(b.z - 0.935 - 0.9 * b.ax, 0.009) * (b.y < 0) * (b.ax < 0.1); v = mix(np.where(nk, flesh(b), v), cloth(b, c(176, 114, 48)), e); return np.where(b.z < m.HP.z + 0.2, _el(b), v)
def _el(b): v = tone(b, c(168, 170, 192), 0.12, 46); sl = line(b.y - 0.02, 0.014 * ss(0.0, 0.3, zz(b.z * 12))) * (b.ax > 0.2); return mix(v, cloth(b, c(76, 78, 98)), sl)
def _earm(b): t = arm(b); g = np.arctan2(b.y, b.z - 0.965); v = _bronze(b); return np.where((t > 0.66) & (t < 1.05) & (np.abs(g) > 1.9), cloth(b, c(30, 34, 50)), v)
def _ehand(b): u = b.ax - bone_x('hand.l'); v = _bronze(b); v = np.where(u < 0.06, cloth(b, c(150, 146, 156)), v); return mix(v, cloth(b, c(60, 28, 16)), line(np.mod(b.y * 21 + 0.5, 1) - 0.5, 0.06, 0.06) * (u > 0.1) + line(u - 0.06, 0.006) + line(u - 0.15, 0.007) + line(u - 0.21, 0.007))
def _ef(b): v = tone(b, c(66, 68, 74), 0.08, 40); return mix(v, v * 0.4, ss(0.03, 0.02, b.z) + 0.6 * line(b.y - bh('foot.l').y + 0.1 - 0.6 * (b.z - 0.1), 0.004, 0.012))
goblin('blastwrench', 'knight', _, (_earm, _et, booted(_el, _ef, 0.2), _ehand), iris=(230, 70, 215), mark=faced((188, 132, 52), earpaint((1.05, 0.85, 0.6))), face=(1.0, 0.95, 0.95), bare=True, bald=True, without=('Hair',), glow=(GLOW,), dye=dict(skin=((36, 58, 6), (108, 140, 34)), eyes=((90, 20, 90), (230, 90, 220))), HAIR=c(74, 26, 28), GLOW=lambda b: mix(rgb(50, 190, 5), rgb(130, 245, 50), ss(0.4, 1.0, b.g)) * one(b), BEAM=((70, 200, 30), (120, 250, 60), (190, 255, 130)), LEATHER=_bronze, CLOTH=lambda b: tone(b, c(138, 92, 30)), VEST=lambda b: mix(tone(b, WLEA), cloth(b, c(170, 104, 48)), ss(0.7, 0.9, b.g + 0.2 * b.noise(9.0, 2, 4))), SASH=lambda b: tone(b, c(136, 142, 150)), STRAP=lambda b: tone(b, c(98, 86, 72), 0.04, 60), CORD=c(80, 62, 50), METAL=shine(176, 182, 194), TRIM=shine(196, 128, 54), FIN=shine(206, 134, 40), SOLE=lambda b: tone(b, c(70, 72, 78), 0.06, 50))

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
        u, e = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'); d = (e - u).normalized(); r = m.on(f'upperarm.{x}', 0.5)[2]; K.lathe(m.bits, u - d * 0.01, d, [(0, r * 0.8), (0.03, r + 0.045), (0.09, r + 0.07), (0.15, r + 0.06), (0.185, r + 0.04), (0.195, r + 0.04), (0.235, r + 0.055), (0.232, r * 0.85), (0.19, r * 0.8)], VEST, f'upperarm.{x}', sides=18, wob=lambda a, t: 1 + 0.035 * math.cos(a * 9))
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

# ---- Inside the dungeons and raids (scripts/zone-people/z.json) ----
def stood(f):      # one who only stands and walks: his kind's other clips are let go before they're written
    def make():
        fin = K.export
        def export(*a, **k): [bpy.data.actions.remove(x) for x in list(bpy.data.actions) if x.name.split('.')[0] not in CLIPS]; return fin(*a, **k)
        K.export = export
        try: f()
        finally: K.export = fin
    FORMS[f'zp_{f.__name__}'] = make; return f
def seerbody(name, hood=False):      # a Broken as Akama is built: his long face, crest and ears, the feelers at his chin and down his back, banded in turquoise, spurs at his elbows, three toes and three claws
    from kinds import stand
    m = stand('broken', name); tg, HP, CH, HD = m.tg, m.HP, m.CH, m.HD
    def sculpt(hb):
        hb(0, 0.03, 0.06, 0.15, 0.92, 1.1, 1.05); hb(0, -0.08, -0.05, 0.11, 0.95, 1.0, 1.0); hb(0, -0.13, -0.09, 0.085, 1.05, 1.0, 0.75); hb(0, -0.17, 0.0, 0.03, 1, 1, 1.7); hb(0, -0.09, 0.15, 0.085, 1.1, 0.8, 1.0)
        for s in (1, -1): hb(0.065 * s, -0.14, 0.055, 0.042, 1.5, 0.9, 0.6, rot=rot((0, 1, 0), 0.25 * s)); hb(0.065 * s, -0.185, 0.02, 0.032, neg=True, stiff=3)
        hb(0, -0.215, -0.095, 0.045, 1.5, 1.0, 0.4, neg=True, stiff=4)
    m.head((0, -0.14, 0.13), sculpt, 1.12); hp = m.hp; m.eyes(0.066, 0.02, (0.034, 0.015, 0.018), -0.25)
    for s in (1, -1):
        tg(hp(0.15 * s, 0.02, 0.03), (0.85 * s, 0.4, 0.6), 0.2, 0.06, HEAD, flat=0.4, rings=6, bend=V((0, 0.2, 0.8)), bendk=0.5)
        if not hood: [tg(hp(0.055 * s, 0.03 + 0.05 * i, 0.17 - 0.03 * i), (0.2 * s, 1, 0.45 - 0.2 * i), 0.15, 0.05, HEAD, flat=0.5, rings=4) for i in range(3)]
    if not hood: [tg(hp(0, -0.02 + 0.07 * i, 0.19 - 0.035 * i), (0, 1, 0.45 - 0.2 * i), 0.19, 0.055, HEAD, flat=0.6, rings=5) for i in range(3)]
    for x, y, L, bend in ((0.035, -0.17, 0.27, 0.1), (0.13, -0.09, 0.68, 0.4), (-0.035, -0.17, 0.27, -0.1), (-0.13, -0.09, 0.68, -0.4)):
        o = hp(x, y, -0.13); tg(o, (bend, -0.3, -1), L, 0.034, FIN, bend=V((-bend * 0.75, -0.15, 0)), bendk=0.6, rings=9, profile=lambda t: 1 - 0.65 * t); [ring(m.bits, o + V((bend * t * L * 0.8, -0.3 * t * L, -t * L * 0.93)), V((bend, -0.3, -1)), 0.032, w, 0.012, q, 'head', sides=8) for t, w, q in (((0.2, 0.035, GEMS), (0.27, 0.014, TRIM), (0.55, 0.018, GEMS)) if L > 0.4 else ((0.3, 0.03, GEMS),))]
    b_ = m.at(math.pi, CH.z + 0.0)[0] or CH
    for x, L in ((-0.15, 0.9), (0.0, 1.08), (0.15, 1.0)):
        o = b_ + V((x, 0.0, -0.02)); tg(o + V((0, -0.04, -0.03)), (0.6 * x, 1, 0.35), 0.15, 0.075, FIN, 'chest', rings=4, sides=5); tg(o, (0.5 * x, 0.6, -1), L, 0.05, FIN, 'chest', rings=11, bend=V((0.5 * x, 0.75, -0.1)), bendk=0.6, profile=lambda t: 1 - 0.75 * t); [ring(m.bits, o + V((0.5 * x, 0.65, -0.92)) * L * t * 0.93, V((0.5 * x, 0.65, -1)), 0.05 * (1 - 0.5 * t), w, 0.013, q, 'chest', sides=8) for t, w, q in ((0.09, 0.045, GEMS), (0.14, 0.018, TRIM), (0.045, 0.018, TRIM), (0.42, 0.035, GEMS), (0.47, 0.014, TRIM))]
    for s, x in SIDES: c_, d, r_ = m.on(f'lowerarm.{x}', 0.02); tg(c_ + V((0, r_ * 0.6, 0.01)), (0, 0.8, 0.75), 0.24, 0.085, HEAD, f'lowerarm.{x}', rings=5)
    m.claws(0.15, 0.055, 3, 0.1); m.toeclaws(0.1, 0.06, 3); return m
def seerskin(m, b):      # lilac above, deep purple at the hands, the feet and down the back, the muscles of his breast and belly shaded
    lo, hi = C3(b, ((40, 20, 56), (84, 51, 104), (126, 88, 146)), 4.0), C3(b, ((96, 70, 108), (164, 134, 168), (208, 184, 208)), 4.0); k = ss(bh('lowerarm.l').x - 0.12, bh('lowerarm.l').x + 0.14, b.ax) * 0.95 + ss(m.CH.z - 0.05, m.HP.z + 0.1, b.z) * (0.45 + 0.5 * (b.y > 0.05)) * (b.ax < 0.5) + 0.3 * ss(m.HD.z + 0.05, m.CH.z, b.z) * (b.y > 0.1) * (b.ax < 0.5); k = np.where(b.z < m.HP.z - 0.1, 1.0, k); sk = mix(hi, lo, np.clip(k, 0, 1))
    z = b.z - m.CH.z; f = (b.y < 0) * (b.ax < 0.34); d = line(b.x, 0.004, 0.03) * ss(0.12, 0.05, z) * 0.7 + line(z + 0.07 - 0.35 * b.ax ** 2 + 0.02 * np.cos(b.ax * 20), 0.006, 0.035) * (b.ax < 0.27) + 0.55 * sum(line(z + q + 0.1 * b.ax, 0.004, 0.025) for q in (0.18, 0.27, 0.36)) * ss(0.15, 0.1, b.ax); sk = sk * (1 - 0.3 * np.clip(d * f, 0, 1))
    return sk, lo, hi
def seerlayers(m, b, sk, lo, hi): z = (b.z - m.HC.z) / m.hs; hd = mix(hi * 0.97, lo * 1.15, ss(0.02, -0.13, z) * 0.6 + 0.6 * ss(0.14, 0.22, b.ax)); hd = mix(hd, lo * 0.5, np.clip(1.4 * np.exp(-(((b.ax - 0.074) / 0.05) ** 2 + ((z - 0.02) / 0.032) ** 2)), 0, 1) * (b.front > 0.1) * 0.8); hd = mix(hd, lo * 0.55, line(z + 0.096, 0.006, 0.008) * (b.ax < 0.09) * (b.front > 0)); return ((LEGS, lo), (HEAD, hd), (FIN, lo * 0.86), (GEMS, C3(b, ((20, 92, 96), (80, 186, 190), (176, 240, 236)))), (CLAW, mix(lo, b.horn(rgb(110, 58, 26), rgb(196, 126, 70), rgb(236, 190, 130)), ss(0.35, 0.6, b.g))), (EYE, rgb(90, 225, 255) * one(b)))
def vein(b, f, dark, lit, hot, seed=3): v = np.abs(b.noise(f, 2, seed) - 0.5); w = ss(0.055, 0.02, v); return mix(mix(C3(b, dark, 7.0), rgb(*lit) * one(b), w), rgb(*hot) * one(b), ss(0.022, 0.006, v))      # rock split by light
def gauntlet(m, rim, band, seam):      # the great drum of a bracer: a rolled mouth wide of the elbow, a waist of split stone, a second roll at the wrist
    for s, x in SIDES:
        a, b = f'lowerarm.{x}', 14; m.cuff(a, 0.12, 0.95, 0.08, 0.075, band, th=0.05, sides=b); [rings(m, a, (t,), o, h, 0.04, rim, b) for t, o, h in ((0.1, 0.085, 0.1), (0.98, 0.07, 0.085))]; rings(m, a, (0.2, 0.88), 0.088, 0.022, 0.012, seam, b); rings(m, a, (0.0,), 0.075, 0.03, 0.02, rim, b)
def kilted(m, b): a = np.arctan2(b.x, -(b.y - m.HP.y)); return a, np.abs(a), np.clip(b.g, 0, 1)      # where on the kilt: round it, and up it from the hem
def threeply(m, wood, tape, end):      # a staff of three crooked lengths of wood, the ends lapped and bound in blue tape, more of it at the foot
    hl = N.slot('r'); ax = hl(0, 1, 0) - hl(0, 0, 0); P = [((-0.02, -0.9), (0.0, -0.6), (0.03, -0.3)), ((-0.015, -0.42), (0.015, 0.0), (-0.01, 0.42)), ((0.03, 0.3), (0.012, 0.7), (0.035, 1.08))]
    [cord(m, [hl(x, y, 0) for x, y in q], lambda t, k=k: 0.031 - 0.004 * t * (k == 2), wood, 'hand.r', n=8, sides=7) for k, q in enumerate(P)]
    for y0, n in ((-0.43, 4), (0.29, 4)): [ring(m.bits, hl(0.008, y0 + 0.045 * i, 0), ax + V((0.03 * (-1) ** i, 0, 0.03)), 0.036, 0.04, 0.016, tape, 'hand.r', sides=9, bulge=0.004) for i in range(n)]
    [ring(m.bits, hl(-0.018, -0.88 + 0.045 * i, 0), ax, 0.028, 0.038, 0.01, tape, 'hand.r', sides=8) for i in range(3)]; m.ball(hl(0.035, 1.08, 0), (0.028, 0.028, 0.02), end, 'hand.r', g=0.8, seg=7, rings=4)

@stood
def olum():      # Seer Olum of the Ashtongue, held in Serpentshrine Cavern: bare-breasted, a dome of blue crystal in bronze on either shoulder, bound wrists, a kilt hung with chains and garnets, its hem furred
    m = seerbody('Olum'); tg, HP = m.tg, m.HP
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); w = lambda a, y, z: u + V((a * s, y, z)); n = 11      # the plate standing by his neck, arched, a rolled edge to it
        A = [(-0.3, -0.06), (-0.34, 0.1), (-0.27, 0.27), (-0.13, 0.4), (0.0, 0.47), (0.13, 0.4), (0.27, 0.27), (0.34, 0.1), (0.3, -0.06)]; out = [w(-0.03 - 0.1 * z, y, z) for y, z in A]; mid = [w(0.07 - 0.02 * z, y * 0.72, 0.02 + z * 0.74) for y, z in A]; bk = [p - V((0.05 * s, 0, 0)) for p in out]; k = len(A)
        m.bits.add(out + mid + bk + [w(0.05, 0, 0.12)], [f if s > 0 else f[::-1] for i in range(k - 1) for f in ((i, i + 1, k + i + 1, k + i), (2 * k + i + 1, 2 * k + i, i, i + 1)[::-1] if False else (i + 1, i, 2 * k + i, 2 * k + i + 1), (k + i, k + i + 1, 3 * k))] + [tuple(range(2 * k, 3 * k)) if s < 0 else tuple(range(3 * k - 1, 2 * k - 1, -1))], PLATE, 0.55, 'chest'); cord(m, out, 0.026, TRIM, 'chest', n=17, sides=5); cord(m, mid, 0.017, TRIM, 'chest', n=13, sides=5)
        K.ellipsoid(m.bits, w(0.14, 0, 0.19), (0.19, 0.24, 0.215), LAMP, 'chest', rot=rot((0, 1, 0), 0.35 * s), seg=9, rings=6, g=0.8)
        for a in np.linspace(-1.35, 1.35, 9): tg(w(0.16 + 0.17 * math.cos(a), 0.25 * math.sin(a), 0.12), (0.5 * math.cos(a) * s, 0.5 * math.sin(a), 1), 0.1, 0.055, STRAP, 'chest', rings=3, sides=4)      # the dark teeth that hold it
        m.shell(s, x, (0.13, 0, -0.03), (0.28, 0.33, 0.12), PLATE, 0.3, 0.45, bone='chest', seg=16, rings=7); m.shell(s, x, (0.17, 0, -0.085), (0.285, 0.31, 0.1), RUST, 0.38, 0.6, bone='chest', seg=16, rings=6); q_ = [w(0.1 + 0.29 * math.cos(a), 0.34 * math.sin(a), 0.055 - 0.1 * math.cos(a)) for a in np.linspace(-1.7, 1.7, 9)]; cord(m, q_, 0.02, TRIM, 'chest', n=17, sides=5)
        [tg(w(0.27, 0.2 * j, -0.02), (0.9 * s, 0.75 * j, -0.05), 0.24, 0.1, PLATE, 'chest', flat=0.4, rings=5, bend=V((0, 0, 1)), bendk=0.8) for j in (-1, 0, 1)]; tg(w(0.03, -0.29, -0.02), (0.1 * s, -0.5, -1), 0.2, 0.08, TRIM, 'chest', rings=5); tg(w(0.03, 0.3, -0.02), (0.1 * s, 0.4, -1), 0.17, 0.08, PLATE, 'chest', rings=5)
        m.cuff(f'lowerarm.{x}', 0.3, 1.0, 0.03, 0.03, VEST, th=0.028, sides=16); [rings(m, f'lowerarm.{x}', (t,), 0.036, h, 0.016, q, 16) for t, h, q in ((0.33, 0.045, VEST), (0.42, 0.016, TRIM), (0.86, 0.016, TRIM), (0.96, 0.045, VEST))]
    m.belt(0.12, 0.13, SASH, th=0.045); f = m.front(0, HP.z + 0.12) or HP; m.bits.add([f + V((a * 0.11, -0.065 - 0.012 * (abs(a) < 1), z * 0.08)) for z in (-1, 1) for a in (-1, -0.8, 0.8, 1)], [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6)], BONE, 0.7, 'hips'); [m.ball(f + V((0.03 * s, -0.08, 0.01)), (0.02, 0.012, 0.034), LEATHER, 'hips', seg=7, rings=5) for s in (1, -1)]
    m.skirt(HP.z + 0.1, 0.19, 0.3, 0.425, CLOTH, wave=0.035, folds=11, legs=0.8, rows=9, n=36)      # the fur at its hem, tuft by tuft
    for i in range(46): a = math.tau * i / 46; k = 0.425 * (1 + 0.035 * math.sin(a * 11)); tg(V((math.sin(a) * k, -math.cos(a) * k, 0.25)), (0.3 * math.sin(a) + 0.2 * (-1) ** i, -0.3 * math.cos(a), -1), 0.095 + 0.015 * (i % 3), 0.085, FUR, 'hips', rings=3, sides=5, flat=0.6, profile=lambda t: 1 - 0.75 * t * t)
    rr = lambda z: 0.3 + 0.125 * (HP.z + 0.1 - z) / (HP.z - 0.09); c = lambda t, z, o=0.02: V((math.sin(t) * (rr(z) + o), -math.cos(t) * (rr(z) + o), z))      # two chains slung across the front
    for z0, sag, r, n in ((HP.z - 0.2, 0.07, 0.036, 11), (HP.z - 0.25, 0.14, 0.018, 17)):
        for i in range(n): t = -0.95 + 1.9 * i / (n - 1); p = c(t, z0 + sag * (t / 0.95) ** 2 - sag * 0.5); q = c(t + 0.05, z0 + sag * ((t + 0.05) / 0.95) ** 2 - sag * 0.5) - p; e = q.normalized().cross(V((math.sin(t), -math.cos(t), 0))) if i % 2 else V((math.sin(t), -math.cos(t), 0)); ring(m.bits, p, e, r, r * 0.55, r * 0.5, METAL, 'hips', sides=6)
    N.panel(m.bits, [c(0, HP.z + 0.08, 0.02), c(0, HP.z - 0.04, 0.02), c(0, HP.z - 0.17, 0.025)], 0.1, 0.014, LEATHER, 'hips', taper=0.95); [m.ball(c(a, HP.z + dz, o), (k, 0.022, k * 1.4), q, 'hips', rot((0, 0, 1), a), g=0.9, seg=8, rings=5) for a, dz in ((-0.68, 0.0), (0.68, 0.0), (-0.52, -0.13), (0.52, -0.13)) for q, k, o in ((METAL, 0.042, 0.0), (GLOW, 0.028, 0.009))]
    def paint(b):
        sk, lo, hi = seerskin(m, b); a, aa, t = kilted(m, b); front = aa < 1.15
        blue = C3(b, ((20, 18, 32), (54, 50, 78), (92, 88, 120)), 4.0) * (0.72 + 0.35 * (np.abs(np.sin(a * 9)) > 0.2)); red = C3(b, ((40, 10, 12), (92, 27, 27), (134, 58, 52)), 5.0); brown = C3(b, ((34, 26, 22), (82, 66, 56), (124, 104, 90)), 5.0) * (0.8 + 0.25 * np.sin(t * 90 + 3 * np.sin(a * 4)))
        up = np.where(front, mix(np.where(aa > 0.36 + 0.55 * (1 - t), red, blue), C3(b, ((60, 50, 44), (120, 106, 94), (170, 156, 140)), 9.0), (b.noise(5.0, 2, 4) > 0.52) * (t < 0.72) * (aa < 0.8) * 0.75), np.where(np.sin(t * 19 - 1.2) > 0.25, red, brown)); cl = np.where(t > 0.44, up, blue); cl = mix(cl, rgb(120, 150, 196) * b.occ, line(t - 0.4, 0.006, 0.008) * 0.8 + line(t - 0.26, 0.008, 0.008)); cl = np.where((np.abs(t - 0.46) < 0.025) & ~front, red, cl)
        band = t < 0.235; cl = np.where(band, C3(b, ((34, 26, 24), (80, 64, 56), (118, 98, 86)), 6.0), cl); u = np.mod(a / math.tau * 14, 2); lx, lz = (np.mod(a / math.tau * 14, 1) - 0.5) * 1.0, (t - 0.145) * 5.6; di = np.where(u < 1, np.abs(lx) * 1.25 + np.abs(lz), np.hypot(lx * 1.5, lz)); cl = np.where(band & (di < 0.42), rgb(200, 176, 150) * b.occ, cl); cl = np.where(band & (di < 0.31), rgb(150, 34, 40) * b.occ, cl); cl = np.where(band & (di < 0.13), rgb(236, 128, 116) * b.occ, cl)
        w = b.z * 0 + np.sin(np.arctan2(b.x, -b.y) * 26 + 2.4 * np.sin((b.z - m.HP.z) * 70)); w = (b.z - m.HP.z - 0.12) / 0.05; ph = np.arctan2(b.x, -b.y) * 11; w = np.minimum(np.abs(w - 0.7 * np.sin(ph)), np.abs(w + 0.7 * np.sin(ph * 1.0 + 0.6 * np.sin(ph * 2)))); sash = mix(C3(b, ((66, 12, 5), (138, 34, 12), (186, 70, 30))), rgb(234, 138, 40) * b.occ, ss(0.32, 0.14, w) * 0.9); ga = np.arctan2(b.y, b.z - 1.0); q0 = (b.ax - bh('lowerarm.l').x) / (bh('hand.l').x - bh('lowerarm.l').x); sw = np.minimum(np.abs((q0 - 0.64) / 0.16 - 0.75 * np.sin(ga * 6)), np.abs((q0 - 0.64) / 0.16 + 0.75 * np.sin(ga * 6))); scroll = mix(C3(b, ((62, 8, 12), (132, 26, 30), (176, 62, 54))), rgb(214, 92, 58) * b.occ, ss(0.32, 0.12, sw)); L_ = bh('lowerarm.l').x; W_ = bh('hand.l').x; q = (b.ax - L_) / (W_ - L_); wr = np.where((q > 0.44) & (q < 0.84), scroll, C3(b, ((86, 48, 14), (184, 122, 50), (228, 176, 94))))
        pl = mix(MT(b, (34, 26, 12), (134, 100, 44)), rgb(52, 34, 14) * b.occ, ss(0.12, 0.05, np.abs(np.sin(b.y * 16) * np.cos(b.z * 19 + 6 * b.ax))) * 0.55); ice = mix(rgb(40, 108, 190), rgb(208, 240, 255), ss(0.35, 0.75, b.noise(6.0, 2, 5)) * 0.8 + 0.3 * ss(0.3, 0.9, b.up)); ice = mix(ice, rgb(240, 252, 255), ss(0.05, 0.015, np.abs(b.noise(5.0, 1, 9) - 0.5)) * 0.8)
        return b.layer(sk, (*seerlayers(m, b, sk, lo, hi), (CLOTH, cl), (SASH, sash), (VEST, wr), (PLATE, pl), (TRIM, MT(b, (74, 62, 32), (212, 192, 130))), (RUST, C3(b, ((44, 8, 6), (112, 26, 20), (160, 60, 46)))), (STRAP, C3(b, ((12, 12, 14), (34, 34, 38), (70, 70, 76)))), (LAMP, ice * one(b)), (BONE, C3(b, ((84, 74, 58), (152, 138, 110), (196, 184, 156)))), (LEATHER, C3(b, ((40, 34, 30), (92, 82, 72), (136, 122, 108)))), (METAL, MT(b, (60, 62, 70), (196, 200, 210))), (FUR, HR3(b, ((62, 52, 42), (128, 112, 92), (182, 166, 142)))), (GLOW, mix(rgb(120, 22, 14), rgb(255, 130, 84), b.up * 0.5 + 0.5) * one(b))))
    m.paint(form_(), paint, glow=[EYE, LAMP], strength=0.7)

@stood
def kanai():      # Seer Kanai: a hood worked in rose-pink runes, a dark tunic set with teeth, shoulders and drums of bracers of rock split by fire, great teeth round the hem of his kilt
    m = seerbody('Kanai', True); tg, HP, CH, HD, hp = m.tg, m.HP, m.CH, m.HD, m.hp
    vs, gs, fs = [], [], []; n = 15; Z = ((-0.2, 0.19), (-0.1, 0.19), (0.0, 0.186), (0.09, 0.178), (0.165, 0.135), (0.215, 0.05))
    for k in (1.0, 0.9):
        for i, (z, r_) in enumerate(Z):
            o = 0.62 * (1 - 0.38 * max(0, i - 2))
            for j in range(n): a = o + (math.tau - 2 * o) * j / (n - 1); vs.append(hp(math.sin(a) * r_ * k, 0.0 - math.cos(a) * r_ * k * 1.16 - (0.03 if i > 3 else 0), z * (1 if k == 1 else 0.96))); gs.append(0.5)
    q = n * 6; m.bits.add(vs, [f for i in range(5) for j in range(n - 1) for a, b_ in ((i * n + j, (i + 1) * n + j),) for f in ((a, a + 1, b_ + 1, b_), (q + a, q + b_, q + b_ + 1, q + a + 1))] + [(i * n + j, (i + 1) * n + j, q + (i + 1) * n + j, q + i * n + j) for i in range(5) for j in (0, n - 1)] + [(75 + j, 76 + j, q + 76 + j, q + 75 + j) for j in range(n - 1)], KIT, gs, 'head'); tg(hp(0, 0.15, 0.16), (0, 1, 0.1), 0.15, 0.13, KIT, 'head', flat=0.5, rings=4)
    m.ball(hp(0, 0.02, 0.165), (0.135 * m.hs, 0.15 * m.hs, 0.075 * m.hs), KIT, 'head', g=0.5, seg=14, rings=8); [cord(m, [hp(math.sin(a) * 0.186 * s, -math.cos(a) * 0.218, z) for a, z in ((0.0, 0.12), (0.45, 0.075), (0.75, 0.0), (0.85, -0.1), (0.85, -0.2))], 0.017, STRAP, 'head', n=11, sides=5) for s in (1, -1)]
    lathe(m, HD + V((0, -0.03, -0.14)), (0, -0.3, 1), [(0, 0.37), (0.06, 0.355), (0.17, 0.25), (0.25, 0.19), (0.21, 0.14)], CUFF, 'chest', 18); tg((m.front(0, CH.z + 0.12) or CH) + V((0, -0.01, 0.06)), (0, -0.05, -1), 0.27, 0.26, CUFF, 'chest', flat=0.2, rings=5); tg((m.at(math.pi, CH.z + 0.12)[0] or CH) + V((0, 0.02, 0.06)), (0, 0.05, -1), 0.24, 0.24, CUFF, 'chest', flat=0.2, rings=5)
    for z in (0.06, -0.06, -0.18, -0.3):      # the teeth sewn on his tunic
        for a in (0.42, 0.95, math.pi - 0.95, math.pi - 0.45) if z != -0.3 else (0.5, math.pi - 0.5):
            for s in (1, -1): p, w = m.at(a * s, CH.z + z); p and abs(p.x) < 0.36 and tg(p, V((w.x * 0.5 - 0.6 * s * (a < 1.5), w.y * 0.5, -0.75)), 0.1, 0.034, BONE, 'chest' if z > -0.2 else 'spine', rings=4, sides=5, bend=V((-0.5 * s, 0, 0.4)), bendk=0.8)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); w = lambda a, y, z: u + V((a * s, y, z)); m.shell(s, x, (0.13, 0, 0.09), (0.25, 0.3, 0.18), PLATE, 0.45, 0.5, bone='chest', seg=11, rings=7); m.shell(s, x, (0.22, 0, -0.02), (0.22, 0.29, 0.13), PLATE, 0.6, 0.5, bone='chest', seg=11, rings=6)
        for a, y, z, dx, dy, dz, L, wd in ((0.12, 0.02, 0.2, 0.15, 0, 1, 0.32, 0.12), (0.22, -0.15, 0.13, 0.45, -0.3, 1, 0.24, 0.1), (0.22, 0.17, 0.13, 0.45, 0.35, 1, 0.24, 0.1), (0.34, 0.0, 0.08, 1, 0, 0.7, 0.28, 0.11), (0.36, -0.18, -0.02, 1, -0.4, 0.1, 0.2, 0.1), (0.36, 0.18, -0.02, 1, 0.4, 0.1, 0.2, 0.1)): tg(w(a, y, z), (dx * s, dy, dz), L, wd, BASKET, 'chest', rings=4, sides=5, profile=lambda t: 1 - t)
        A = [w(-0.13, y, z) for y, z in ((-0.23, -0.1), (-0.25, 0.14), (-0.13, 0.27), (0.13, 0.27), (0.25, 0.14), (0.23, -0.1))]; B = [p + V((0.13 * s, 0, 0)) for p in A]; k = 6; m.bits.add(A + B, [f if s > 0 else f[::-1] for i in range(5) for f in ((i, k + i, k + i + 1, i + 1),)] + [tuple(range(6))[::s] if s > 0 else tuple(range(6))[::-1], tuple(range(6, 12))[::-1] if s > 0 else tuple(range(6, 12))], TRIM, 0.6, 'chest'); [cord(m, [p + V((o_ * s, 0, 0.004)) for p in A], 0.016, TRIM, 'chest', n=11, sides=5) for o_ in (0.0, 0.065, 0.13)]      # the scrolled stone it's set in
    gauntlet(m, TRIM, WRAPS, SASH); m.belt(0.12, 0.1, LEATHER, th=0.04); [m.belt(z, 0.022, SASH, th=0.055) for z in (0.07, 0.17)]
    for a0 in (0, math.pi):      # the arch of gold at the belt's middle, before and behind
        p, w_ = m.at(a0, HP.z + 0.13); p = (p or HP) + w_ * 0.05; r_ = V((w_.y, -w_.x, 0)); cord(m, [p + r_ * (0.15 * math.cos(t)) + V((0, 0, -0.05 + 0.17 * math.sin(t))) for t in np.linspace(0, math.pi, 9)], 0.02, SASH, 'hips', n=17, sides=5); m.ball(p + V((0, 0, 0.03)), (0.11, 0.02, 0.09) , LEATHER, 'hips', g=0.5); [cord(m, [p + w_ * 0.02 + r_ * a + V((0, 0, z)) for a, z in P], 0.011, SASH, 'hips', n=7, sides=4) for P in (((-0.07, -0.04), (-0.03, 0.05), (0, 0.09)), ((0.07, -0.04), (0.03, 0.05), (0, 0.09)), ((-0.05, 0.0), (0, -0.03), (0.05, 0.0)))]; tg(p + V((0, 0, -0.06)), w_ * 0.4 + V((0, 0, -1)), 0.22, 0.1, RUST, 'hips', flat=0.35, rings=4)
    m.skirt(HP.z + 0.1, 0.17, 0.3, 0.425, CLOTH, wave=0.03, folds=9, legs=0.8, rows=9, n=36)
    for i in range(15):      # the great teeth, laid flat on it, points up, the greatest before
        a = math.tau * i / 15; O_, T_ = V((math.sin(a), -math.cos(a), 0)), V((math.cos(a), math.sin(a), 0)); w = 0.115 if i == 0 else 0.072; L = 0.2 if i % 2 == 0 else 0.165; q = lambda u, z, o: O_ * (0.432 - 0.12 * z + o) + T_ * u + V((0, 0, 0.195 + z)); E_ = [(-w * 0.6, 0.0), (w * 0.6, 0.0), (w, 0.07), (w * 0.62, L * 0.7), (0.0, L), (-w * 0.62, L * 0.7), (-w, 0.07)]
        m.bits.add([q(u, z, 0.0) for u, z in E_] + [q(u * 0.55, 0.02 + z * 0.8, 0.034) for u, z in E_], [(j, (j + 1) % 7, 7 + (j + 1) % 7, 7 + j) for j in range(7)] + [tuple(range(7, 14))], BONE, [0.2 + z * 2 for u, z in E_] + [0.6] * 7, 'hips')
    threeply(m, WOOD, SHELL_, METAL)
    def paint(b):
        sk, lo, hi = seerskin(m, b); a, aa, t = kilted(m, b); LAVA = ((22, 8, 8), (62, 24, 20), (104, 50, 40)); navy = C3(b, ((9, 10, 20), (28, 28, 50), (58, 58, 84)), 4.0); navy = navy * (0.72 + 0.4 * np.abs(np.sin(np.arctan2(b.x, -b.y) * 11 + 2 * np.sin(b.z * 8))) ** 0.6)
        tunic = (b.z > m.HP.z) & (b.z < HD.z + 0.02) & (b.ax < bh('upperarm.l').x + 0.03); body = np.where(tunic, mix(navy, C3(b, ((30, 34, 48), (72, 78, 98), (112, 118, 138))), line(b.x, 0.05, 0.03) * (np.sin(b.z * 60) > 0) * 0.6), sk)
        fire = vein(b, 7.5, LAVA, (208, 74, 12), (255, 196, 60)); cl = np.where(t > 0.62 + 0.03 * np.sin(a * 6), navy, fire); cl = np.where(t < 0.36 + 0.02 * np.sin(a * 9), C3(b, ((24, 6, 8), (64, 22, 22), (100, 44, 40)), 7.0), cl); shape = np.abs(aa - 0.0) < 0.1 * ss(0.95, 0.7, t); cl = np.where((t > 0.6) & (np.abs(aa - 0.17) < 0.07 * np.sin(np.clip((t - 0.6) / 0.26, 0, 1) * math.pi)), rgb(176, 158, 74) * b.occ, cl)
        rune = ss(0.35, 0.15, np.abs(np.sin(b.z * 46 + 3 * np.sin(np.arctan2(b.x, -b.y) * 9)))) * (np.abs(np.arctan2(b.x, -(b.y - m.HC.y))) < 1.25) * (b.y < m.HC.y); hood = mix(C3(b, ((26, 14, 24), (70, 44, 62), (108, 78, 96)), 4.0), rgb(236, 120, 214) * one(b), rune * 0.85); L_ = bh('lowerarm.l').x; W_ = bh('hand.l').x; stone = mix(C3(b, ((62, 60, 50), (138, 134, 114), (190, 186, 164)), 6.0), rgb(172, 156, 60) * b.occ, (np.sin(np.arctan2(b.y, b.z - 1.0) * 20) > 0) * (np.abs(b.ax - L_ - 0.02) < 0.05) * 0.7); stone = mix(stone, stone * 0.5, line(np.sin(b.y * 22 + 2 * np.sin(b.z * 24)), 0.12, 0.1) * (b.ax < L_ - 0.1) * 0.6)
        tip = ss(0.45, 0.9, b.g); rock = vein(b, 7.0, LAVA, (206, 84, 14), (255, 206, 60), 7); spk = mix(vein(b, 5.0, LAVA, (206, 84, 14), (255, 206, 60), 8), rgb(214, 196, 52) * (0.6 + 0.4 * b.occ), tip)
        return b.layer(body, (*seerlayers(m, b, sk, lo, hi), (CLOTH, cl), (KIT, hood), (STRAP, C3(b, ((16, 10, 16), (46, 30, 44), (82, 60, 76)))), (CUFF, C3(b, ((14, 14, 18), (38, 38, 44), (72, 72, 80)), 4.0)), (BONE, b.horn(rgb(104, 88, 40), rgb(192, 174, 104), rgb(230, 216, 156))), (PLATE, rock), (BASKET, spk), (TRIM, stone), (WRAPS, vein(b, 7.0, LAVA, (214, 90, 14), (255, 206, 60), 5)), (LEATHER, C3(b, ((30, 22, 14), (76, 58, 34), (118, 94, 60)))), (SASH, MT(b, (92, 64, 14), (232, 190, 72))), (RUST, vein(b, 6.0, LAVA, (208, 74, 12), (255, 196, 60))), *STAFF3(b)))
    m.paint(form_(), paint, glow=[EYE], strength=0.7)
SHELL_ = 90
def STAFF3(b): return ((WOOD, C3(b, ((44, 20, 12), (104, 54, 34), (150, 92, 62)), 6.0)), (SHELL_, C3(b, ((8, 48, 66), (26, 106, 136), (76, 164, 190)))), (METAL, MT(b, (64, 60, 58), (184, 178, 170))))

@stood
def okuno():      # Okuno, keeper of the way up in the Black Temple: bare to the waist, drums of bracers split by violet light, a purple kilt with an eye worked on it under a yoke of fur
    m = seerbody('Okuno'); tg, HP = m.tg, m.HP; gauntlet(m, TRIM, WRAPS, SASH)
    m.belt(0.12, 0.12, LEATHER, th=0.045); [tg((p or HP) + w * 0.04 + V((0, 0, 0.065)), w * 0.3 + V((w.y * 0.8, -w.x * 0.8, -0.8)), 0.13, 0.05, BONE, 'hips', flat=0.5, rings=4) for a in np.linspace(0, math.tau, 13)[:-1] for p, w in (m.at(a, HP.z + 0.12),)]
    m.skirt(HP.z + 0.1, 0.17, 0.3, 0.425, CLOTH, wave=0.03, folds=9, legs=0.8, rows=9, n=36)
    rr = lambda z: 0.3 + 0.125 * (HP.z + 0.1 - z) / (HP.z - 0.07); c = lambda t, z, o=0.02: V((math.sin(t) * (rr(z) + o), -math.cos(t) * (rr(z) + o), z)); Y = lambda a: HP.z + 0.0 - 0.1 * ss(1.1, 0.1, abs(a))      # the yoke of fur, down to a point before, and the band behind
    for i in range(23): a = -1.25 + 2.5 * i / 22; tg(c(a, Y(a), 0.012), (0.25 * math.sin(a) - 0.5 * np.sign(a), -0.4 * math.cos(a), -1), 0.095, 0.06, FUR, 'hips', flat=0.5, rings=4, sides=5)
    for i in range(15): a = math.pi + (-1.5 + 3.0 * i / 14); tg(c(a, HP.z - 0.22 + 0.04 * math.cos(a), 0.012), (0.25 * math.sin(a), -0.4 * math.cos(a), -1), 0.09, 0.06, FUR, 'hips', flat=0.5, rings=3, sides=5)
    p = [c(math.pi, z, 0.03 + 0.02 * i) for i, z in enumerate((HP.z + 0.06, HP.z - 0.06, HP.z - 0.18, HP.z - 0.3))]; N.panel(m.bits, p, 0.17, 0.014, RUST, 'hips', taper=0.9); [cord(m, [p[0] + V((0.17 * s, 0.015, 0)), p[2] + V((0.075 * s, 0.03, 0)), p[3] + V((0, 0.03, -0.02))], 0.013, TRIM, 'hips', n=7, sides=4) for s in (1, -1)]
    for s in (1, -1):
        P = [c(math.pi - 0.75 * s, HP.z + 0.02, 0.05), c(math.pi - 0.55 * s, HP.z - 0.2, 0.06), c(math.pi - 0.25 * s, HP.z - 0.36, 0.07), c(math.pi, HP.z - 0.42, 0.08)]
        for i in range(11): t = i / 10 * 3; j = min(2, int(t)); q = P[j].lerp(P[j + 1], t - j); d = (P[j + 1] - P[j]).normalized(); ring(m.bits, q, d.cross(V((0, 1, 0))) if i % 2 else V((0, 1, 0.2)), 0.028, 0.017, 0.014, METAL, 'hips', sides=6)
    tg(p[3] + V((0, 0.05, -0.1)), (0, 0.1, -1), 0.17, 0.09, METAL, 'hips', flat=0.3, rings=4); threeply(m, WOOD, SHELL_, METAL)
    def paint(b):
        sk, lo, hi = seerskin(m, b); a, aa, t = kilted(m, b); f = aa < 1.15; pur = C3(b, ((14, 8, 28), (42, 26, 72), (78, 56, 112)), 4.0) * (0.75 + 0.3 * np.abs(np.sin(a * 8 + 2 * t))); dk = C3(b, ((10, 6, 12), (32, 20, 34), (60, 44, 60)), 5.0); cl = mix(pur, dk, ss(0.5, 0.35, t) * ~f); ember = mix(C3(b, ((40, 14, 10), (110, 50, 30), (158, 90, 58)), 5.0), dk, ss(0.28, 0.08, t))
        yk = 0.8 - 0.14 * ss(1.1, 0.1, aa) + 0.02; cl = np.where(f & (t < yk + 0.05) & (aa < 0.95), ember, cl); cl = np.where(f & (np.abs(aa - 0.98 - 0.12 * np.sin(t * 5)) < 0.04) & (t < 0.62) & (t > 0.1), rgb(206, 176, 128) * b.occ, cl); cl = np.where(f & (t > 0.8) & (aa < 0.32) & (np.sin(t * 150) > 0.1), rgb(196, 176, 134) * b.occ, cl)
        x, z = a / 0.8, (t - 0.38) / 0.25; e = np.hypot(x, z * (0.85 if True else 1)); cr = f & (z < 0.1 - 0.0 * x) & (np.abs(x) < 1) & (z > -1.6 + 1.6 * np.abs(x)); cl = np.where(cr, rgb(196, 152, 92) * b.occ, cl); cl = np.where(f & (z < -0.02) & (z > -1.25 + 1.6 * np.abs(x)), C3(b, ((22, 14, 44), (62, 44, 104), (104, 82, 148))), cl); cl = np.where(f & (e < 0.92) & (z > -0.28 + 0.2 * np.abs(x)), rgb(222, 204, 172) * b.occ, cl); cl = np.where(f & (np.hypot(x / 0.55, (z - 0.05) / 0.34) < 1), rgb(112, 120, 112) * b.occ, cl); cl = np.where(f & (np.hypot(x / 0.46, (z - 0.05) / 0.25) < 1), rgb(196, 214, 158) * b.occ, cl); cl = np.where(f & (np.abs(np.abs(x) - 0.62) < 0.05) & (np.abs(z - 0.42) < 0.05), rgb(150, 74, 44) * b.occ, cl)
        L_ = bh('lowerarm.l').x; rim = mix(MT(b, (72, 44, 18), (206, 150, 76)), C3(b, ((60, 76, 100), (128, 148, 176), (184, 200, 218))), (np.sin(np.arctan2(b.y, b.z - 1.0) * 22) > 0.1) * (np.abs(b.ax - L_ - 0.02) < 0.05) * 0.85)
        return b.layer(sk, (*seerlayers(m, b, sk, lo, hi), (CLOTH, cl), (TRIM, rim), (WRAPS, vein(b, 7.0, ((20, 12, 28), (56, 40, 66), (96, 78, 104)), (150, 40, 226), (236, 130, 255), 5)), (SASH, MT(b, (72, 44, 18), (196, 140, 70))), (LEATHER, C3(b, ((22, 22, 12), (60, 58, 36), (98, 94, 64)))), (BONE, C3(b, ((60, 60, 42), (124, 120, 90), (172, 168, 134)))), (FUR, HR3(b, ((84, 56, 28), (166, 124, 74), (216, 182, 126)))), (RUST, C3(b, ((60, 24, 12), (140, 66, 36), (190, 112, 70)))), *STAFF3(b)))
    m.paint(form_(), paint, glow=[EYE], strength=0.7)

# ---- The children of Old Hillsbrad: WoW's human boy and girl, on Pamela's own trick of a small figure ----
KBELT, KBUCKLE, KSHOE, KSOLE, KSOCK, KHAFT, KGOLD, KSTEEL, KGRIP, KCAP, KTIE, BOW_ = range(91, 103); NAMES.update({k: globals()[k] for k in ('KBELT', 'KBUCKLE', 'KSHOE', 'KSOLE', 'KSOCK', 'KHAFT', 'KGOLD', 'KSTEEL', 'KGRIP', 'KCAP', 'KTIE', 'BOW_')})
BRAID_, NECK_ = 106, 107; NAMES.update(BRAID_=BRAID_, NECK_=NECK_)
def lift(b, v, k=0.76): return v * np.maximum(b.occ, k) / np.maximum(b.occ, 0.04)      # (cloth lying on cloth isn't black where they touch)
def waistcoat(col, edge, shirt, lace, old=False):      # painted on the trunk: a waistcoat open on a laced shirt, its edges piped, a seam and a half belt behind (old: the first model's, plain blue)
    def fn(b):
        m = b.man; x, z, f = b.ax, (b.z - m.CH.z) / 1.6, b.y < 0; e = (0.098 + 0.02 * np.cos(z * 13 + 0.6)) if not old else 0.07 + 0.035 * np.cos(z * 11); w = tone(b, col, 0.05, 30); sh = tone(b, shirt, 0.03, 22); pipe_ = cloth(b, edge)
        sh = mix(sh, sh * 0.55, line(b.x, 0.004, 0.004) * (z < 0.03)); neck = 0.03 + 1.0 * x; sh = mix(sh, sh * 0.6, line(z - neck, 0.005) * (x < 0.09)); sh = np.where((z > neck + 0.012) & (x < 0.05), flesh(b) if old else sh * 0.86, sh)
        if not old: sc = np.abs(np.mod(z * 9.5, 1) - 0.5) * 2; sh = mix(sh, sh * 0.72, line(x - 0.052 - 0.03 * np.sqrt(np.clip(1 - sc ** 2, 0, 1)), 0.0035, 0.004) * (z < 0.02)); sh = mix(sh, sh * 0.72, line(z + 0.235 + 0.35 * (0.09 - x), 0.004, 0.005) * (x < 0.09))
        la = cloth(b, lace)
        for zz_ in ((-0.02, -0.095, -0.17) if not old else (0.0, -0.045, -0.09, -0.135, -0.18, -0.225)): k = 0.022 if not old else 0.016; sh = np.where((np.abs(np.abs(z - zz_) - 0.72 * x) < 0.0065) & (x < k), la, sh); sh = np.where(np.hypot(x - k - 0.004, np.abs(z - zz_) - 0.016) < 0.0075, cloth(b, c(216, 164, 72)), sh)
        v = np.where(f & (x < e), sh, w); v = np.where(f, mix(v, pipe_, line(x - e - 0.009, 0.0075, 0.004)), v); v = np.where(f & ~np.zeros_like(f) if False else f, mix(v, v * 0.6, line(x - e - 0.052, 0.003, 0.004) * (not old)), v)
        bk = mix(w, w * 0.6, line(b.x, 0.004, 0.006)); hb = line(z + 0.17 - 0.12 * x, 0.02, 0.004) * (x < 0.15); bk = mix(bk, w * (0.6 if old else 1.25), hb * (0.35 if old else 0.6)); bk = mix(bk, bk * 0.5, line(np.abs(z + 0.17 - 0.12 * x) - 0.021, 0.004, 0.004) * (x < 0.15) * (not old)); bk = bk if old else mix(bk, pipe_, (np.abs(x - 0.155) / 0.022 + np.abs(z + 0.15) / 0.05 < 1) * 1.0); v = np.where(f, v, bk)
        lo = z + 0.255 - 0.25 * np.clip(x - 0.12, 0, 1); v = np.where(~f | (x > e), mix(v, pipe_, line(lo, 0.007, 0.004)), v); return lift(b, v)
    return fn
def boy(name, wool, edge, shirt, sleeve, breeches, stripe, belt, shoe, sole, sock, hairs, skin, lace, light=None, old=False, hammer=False, crop=False):
    def wear(m):
        CH, HP, HD, hp = m.CH, m.HP, m.HD, m.hp
        for v in m.body.data.vertices:      # (the clothes' collar laid down)
            if v.co.z > 0.985 and abs(v.co.x) < 0.27: k_ = 1 - 0.3 * float(K.ss(0.985, 1.02, v.co.z)); v.co.x, v.co.y, v.co.z = v.co.x * k_, v.co.y * k_, 1.0 + (v.co.z - 1.0) * 0.3 if v.co.z > 1 else v.co.z
        m.body.data.update(); rebuild(m); n0 = len(m.bits.faces); trunk(m, CH.z + 0.05, 0.522, 0.215, 0.185, KIT); lathe(m, V((0, 0, 0.99)), (0, 0, 1), [(0, 0.225), (0.05, 0.247), (0.12, 0.24), (0.17, 0.2), (0.205, 0.145), (0.225, 0.118), (0.23, 0.09)], KIT, 'chest', 20); lathe(m, V((0, 0, 1.17)), (0, 0, 1), [(0, 0.098), (0.16, 0.09)], NECK_, 'head', 14); T = BVHTree.FromPolygons([V(v) for v in m.bits.verts], m.bits.faces[n0:])
        for s, x in SIDES:
            u, e = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'); d = (e - u).normalized(); r = m.on(f'upperarm.{x}', 0.5)[2]; K.lathe(m.bits, u - d * 0.03, d, [(0, 0.0), (0, r * 0.9), (0.04, r + 0.026), (0.1, r + 0.036), (0.165, r + 0.03), (0.19, r + 0.022), (0.193, r + 0.03), (0.225, r + 0.033), (0.224, r * 0.85), (0.19, r * 0.8)], VEST, f'upperarm.{x}', sides=16, wob=lambda a, t: 1 + 0.015 * math.cos(a * 5))
            m.cuff(f'upperleg.{x}', 0.05, 0.93, 0.026, 0.05, CLOTH, th=0.024, sides=18); rings(m, f'upperleg.{x}', (0.89,), 0.048, 0.035, 0.008, CLOTH, 18)
        for (s, x), leg in zip(SIDES, m.legs):      # his shin drawn slim under the breeches; the sock's turned top, the shoe laced on a thick sole
            P = [v.co for v in leg.data.vertices if 0.14 < v.co.z < 0.27]; cx, cy = ((max(q[i] for q in P) + min(q[i] for q in P)) / 2 for i in (0, 1)); f_ = bh(f'foot.{x}')
            for v in leg.data.vertices:
                t = 1 - 0.34 * float(K.ss(0.13, 0.17, v.co.z)) * float(K.ss(0.42, 0.33, v.co.z)); v.co.x, v.co.y = cx + (v.co.x - cx) * t, cy + (v.co.y - cy) * t
                if old: t = 1 + 0.2 * float(K.ss(0.14, 0.1, v.co.z)); v.co.x, v.co.y = f_.x + (v.co.x - f_.x) * t, f_.y + (v.co.y - f_.y) * t
            leg.data.update(); L_ = K.surface([leg]); q = [(L_.ray_cast(V((cx + math.sin(a), cy - math.cos(a), 0.185)), V((-math.sin(a), math.cos(a), 0)))[0] or V((cx, cy, 0.185))) for a in np.linspace(0, math.tau, 13)[:-1]]; k = sorted(V((p.x - cx, p.y - cy, 0)).length for p in q)[2] + 0.004; ring(m.bits, V((cx, cy, 0.187)), V((0, 0, 1)), k - 0.004, 0.028, 0.014, KSOCK, f'lowerleg.{x}', sides=14)
            if not old:
                Q = [v.co for v in leg.data.vertices if v.co.z < 0.08]; fx, fy = ((max(q[i] for q in Q) + min(q[i] for q in Q)) / 2 for i in (0, 1)); rx, ry = ((max(q[i] for q in Q) - min(q[i] for q in Q)) / 2 + 0.012 for i in (0, 1)); m.ball((fx, fy, 0.036), (rx, ry, 0.022), KSOLE, f'foot.{x}', g=0.5, seg=16, rings=5)
                at = lambda dx, z: (L_.ray_cast(V((cx + dx, cy - 0.6, z)), V((0, 1, -0.0)))[0] or V((cx + dx, cy - 0.12, z))) + V((0, -0.004, 0)); [cord(m, [at(0.045 * j, z), at(0, z - 0.011), at(-0.045 * j, z - 0.022)], 0.0065, KSOLE, f'foot.{x}', n=5, sides=4) for z in (0.142, 0.118) for j in (1, -1)]; [m.ball(at(0.05 * j, z), 0.0095, KBUCKLE, f'foot.{x}', g=1, seg=6, rings=4) for j in (1, -1) for z in (0.142, 0.119)]
        fr = lambda x, z, o=0.008: (T.ray_cast(V((x, -3, z)), V((0, 1, 0)))[0] or V((x, -0.2, z))) + V((0, -o, 0)); [m.ball(fr((0.146 if not old else 0.125) * s, 0.965 - 0.082 * i), (0.0135, 0.009, 0.0135), KBUCKLE, 'chest' if i < 1 else 'spine', g=1, seg=8, rings=5) for s in (1, -1) for i in range(5)]
        zb = 0.548; N.girdle(m.bits, T, zb, -0.002, 0.075, 0.022, KBELT, 'hips', far=1.4)
        for a in (0.5, 1.15, 2.0, 2.75, -0.5, -1.15, -2.0, -2.75): w_ = V((math.sin(a), -math.cos(a), 0)); p = (T.ray_cast(w_ + V((0, 0, zb)), -w_)[0] or w_ * 0.2 + V((0, 0, zb))) + w_ * 0.018; r_ = V((w_.y, -w_.x, 0)); m.bits.add([p + r_ * i * 0.012 + V((0, 0, j)) + w_ * o for o in (0, 0.014) for j in (-0.052, 0.052) for i in (-1, 1)], [(4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], CLOTH, 0.8, 'hips')
        f = fr(0, zb, 0.034); W, H = 0.058, 0.05; q = [V((W, 0, H)), V((-W, 0, H)), V((-W, 0, -H)), V((W, 0, -H))]; [cord(m, [f + q[i], f + q[(i + 1) % 4]], 0.0135, KBUCKLE, 'hips', n=3, sides=6) for i in range(4)]; cord(m, [f + V((-W * 0.4, -0.004, 0)), f + V((W * 0.4, -0.004, 0))], 0.012, KBUCKLE, 'hips', n=3, sides=5)
        if old:      # his cap: a flat crown full at the sides, a peak, a button; white at the front
            isles(m, lambda lo, hi: lo.z > 0.12); lathe(m, hp(0, 0.002, 0.092), (0, 0.06, 1), [(0, 0.168 * m.hs), (0.03 * m.hs, 0.178 * m.hs), (0.075 * m.hs, 0.165 * m.hs), (0.115 * m.hs, 0.1 * m.hs), (0.125 * m.hs, 0.0)], KCAP, 'head', 16); m.ball(hp(0, 0.022, 0.206), (0.02, 0.02, 0.014), KCAP, 'head', g=1); N.panel(m.bits, [hp(0, -0.11, 0.125), hp(0, -0.18, 0.118), hp(0, -0.235, 0.095)], 0.13 * m.hs, 0.012, KCAP, 'head', taper=0.35)
        if hammer:      # Tirion's: a great waisted head of steel banded in gold, a spike before it, gold collars down a haft bound in red. As tall as he is
            hl = N.slot('r'); ax = hl(0, 1, 0) - hl(0, 0, 0); sd = hl(0, 0, 1) - hl(0, 0, 0); q = lambda y0, pr, pid: K.lathe(m.bits, hl(0, y0, 0), ax, pr, pid, 'hand.r', sides=9)
            q(-0.34, [(0, 0.0), (0.0, 0.03), (0.05, 0.04), (0.07, 0.03)], KSTEEL); q(-0.27, [(0, 0.03), (0.035, 0.052), (0.07, 0.03)], KGOLD); q(-0.2, [(0, 0.029), (0.3, 0.029)], KGRIP); q(0.1, [(0, 0.032), (0.02, 0.055), (0.05, 0.055), (0.08, 0.032)], KGOLD); q(0.18, [(0, 0.034), (0.28, 0.034)], KSTEEL); [q(y, [(0, 0.035), (0.0, 0.044), (0.026, 0.044), (0.026, 0.035)], KGOLD) for y in (0.2, 0.255, 0.31, 0.365)]; q(0.42, [(0, 0.034), (0.03, 0.062), (0.09, 0.05), (0.11, 0.03)], KGOLD)
            c_ = hl(0, 0.66, 0); L = 0.25; K.lathe(m.bits, c_ - sd * L, sd, [(0, 0.0), (0.02, 0.1), (0.03, 0.142), (0.085, 0.136), (L, 0.112), (2 * L - 0.085, 0.136), (2 * L - 0.03, 0.142), (2 * L - 0.02, 0.1), (2 * L, 0.0)], KSTEEL, 'hand.r', sides=8); [K.lathe(m.bits, c_ + sd * (j * (L - 0.06) - 0.022), sd, [(0, 0.13), (0, 0.15), (0.044, 0.15), (0.044, 0.13)], KGOLD, 'hand.r', sides=8) for j in (1, -1)]
            q(0.76, [(0, 0.05), (0.03, 0.062), (0.07, 0.03)], KGOLD); m.tg(hl(0, 0.81, 0), ax, 0.13, 0.03, KSTEEL, 'hand.r', rings=4)
    br = lambda b: mix(tone(b, breeches, 0.05, 20), cloth(b, stripe), ss(0.86, 0.95, np.sin(np.arctan2(b.y, b.ax - abs(bh('upperleg.l').x)) * 9)) * 0.55 * (not old)) * (1 - 0.25 * line(b.z - 0.345, 0.004, 0.005))
    shoe_, sock_ = (lambda b: tone(b, shoe, 0.1, 60)), (lambda b: cloth(b, sock) * (0.8 + 0.25 * np.abs(np.sin(np.arctan2(b.y, b.ax - 0.171) * 9)))); legs_ = lambda b: np.where(b.z > 0.31, br(b), np.where(b.z > 0.196, flesh(b), np.where(b.z > 0.152, sock_(b), np.where(b.z > 0.04, shoe_(b), cloth(b, sole))))); q = {'light': light} if light else {}
    cman(name, 'human', 'knight', wear, (lambda b: np.where(b.ax < bone_x('upperarm.l') + 0.15, lift(b, cloth(b, sleeve)), flesh(b)), lambda b: np.where(b.z < 0.55, lift(b, br(b)), waistcoat(wool, edge, shirt, lace, old)(b)), lambda b: lift(b, legs_(b)), lambda b: flesh(b)), bare=True, hairs=hairs, skin=skin, HAIR=c(*hairs), KIT=lambda b: np.where(b.z < 0.55, lift(b, br(b)), waistcoat(wool, edge, shirt, lace, old)(b)), VEST=lambda b: lift(b, cloth(b, sleeve)), NECK_=lambda b: lift(b, flesh(b)), CLOTH=br, KBELT=belt, KBUCKLE=shine(214, 150, 50), KSHOE=shoe_, KSOLE=sole, KSOCK=sock_,
        KGOLD=shine(206, 156, 40), KSTEEL=lambda b: MT(b, (74, 86, 104), (188, 200, 214)) * (0.8 + 0.35 * b.noise(7.0, 2, 3)), KGRIP=lambda b: mix(cloth(b, c(150, 64, 36)), cloth(b, c(226, 196, 150)), ss(0.8, 0.95, np.sin(b.z * 60 + b.x * 70))), KCAP=lambda b: np.where((b.y < m_front(b)) & (np.abs(b.x - 0.02) < 0.05 + 0.03 * np.sin(b.z * 60) + 0.02 * np.sin(b.y * 50)), cloth(b, c(226, 226, 224)), cloth(b, c(16, 78, 126)) * (0.85 + 0.2 * np.abs(np.cos(np.arctan2(b.x, b.y) * 4)))), **q); FORMS[f'zp_{name}'] = FORMS.pop(f'folk_{name}_human')
def m_front(b): return b.man.HC.y - 0.02
BLOND = dict(hairs=(196, 154, 80), skin=(206, 132, 96)); KID = dict(wool=c(34, 62, 128), edge=c(158, 112, 68), shirt=c(214, 206, 184), sleeve=c(178, 164, 142), breeches=c(122, 74, 32), stripe=c(70, 40, 16), belt=c(56, 34, 22), shoe=c(66, 44, 34), sole=c(104, 74, 54), sock=c(178, 170, 154), lace=c(150, 112, 62))
boy('taelan', hammer=True, **BLOND, **KID)      # Taelan Fordring, his father's hammer in his hand
boy('herod', **BLOND, **KID)      # Herod the Bully, dressed as Taelan is
boy('vishas', hairs=(44, 30, 26), skin=(96, 52, 40), crop=True, **{**KID, 'wool': c(34, 92, 40), 'edge': c(196, 150, 56), 'shirt': c(204, 184, 154), 'sleeve': c(158, 134, 104), 'breeches': c(178, 146, 116), 'stripe': c(124, 94, 70), 'belt': c(32, 28, 28), 'shoe': c(38, 34, 34), 'sole': c(112, 82, 62), 'sock': c(176, 158, 140)})      # Little Jimmy Vishas
boy('renault', hairs=(196, 146, 50), skin=(216, 152, 114), old=True, **{**KID, 'wool': c(14, 74, 122), 'edge': c(70, 140, 188), 'shirt': c(216, 212, 208), 'sleeve': c(220, 218, 216), 'breeches': c(98, 74, 34), 'stripe': c(98, 74, 34), 'belt': c(56, 50, 46), 'shoe': c(84, 72, 34), 'sole': c(84, 72, 34), 'sock': c(220, 216, 210), 'lace': c(170, 130, 60)})      # Renault Mograine, in a blue cap

def _(m):      # Sally Whitemane: a pink pinafore stitched with dark ribbon over a white blouse, two fair plaits in pink bows
    import bmesh; CH, HP, HD, hp = m.CH, m.HP, m.HD, m.hp
    for v in m.body.data.vertices:
        if 0.36 < v.co.z < 0.86 and v.co.y < -0.1 and abs(v.co.x) < 0.27: v.co.y = -0.2 * math.sqrt(max(0.1, 1 - (v.co.x / 0.31) ** 2))
    m.body.data.update(); rebuild(m); bm = bmesh.new(); bm.from_mesh(m.headm.data); u = bm.loops.layers.uv['orig']; bmesh.ops.delete(bm, geom=[f for f in bm.faces if (int((1 - sum(l[u].uv.y for l in f.loops) / len(f.loops)) * 4), int(sum(l[u].uv.x for l in f.loops) / len(f.loops) * 8)) == (1, 1)], context='FACES'); bm.to_mesh(m.headm.data); bm.free()
    for v in m.headm.data.vertices:
        q = (v.co - m.HC) / m.hs
        if q.y > 0.12 and q.z < 0.1 and abs(q.x) < 0.09 or q.y > 0.17 and q.z < 0.1: q.y, q.x = 0.09, q.x * 0.5; v.co = m.HC + q * m.hs
    for v in m.body.data.vertices:
        if v.co.z > 1.0 and abs(v.co.x) < 0.27: v.co.z = 1.0 + (v.co.z - 1.0) * 0.45
    m.body.data.update(); lathe(m, V((0, 0, 1.135)), (0, 0, 1), [(0, 0.075), (0.18, 0.078)], NECK_, 'head', 14); m.ball(hp(0, 0.04, 0.02), (0.153 * m.hs, 0.158 * m.hs, 0.168 * m.hs), BRAID_, 'head', g=0.4, seg=20, rings=12)
    for s in (1, -1):      # each plait: three strands' worth of knots, a bow, the loose end
        o, d = hp(0.165 * s, 0.05, 0.0), V((0.42 * s, 0.05, -1)).normalized()
        for i in range(5): m.ball(o + d * (0.045 * i) + V((0.012 * (-1) ** i, -0.012 * (-1) ** i, 0)), (0.052 - 0.003 * i, 0.049 - 0.003 * i, 0.037), BRAID_, 'head', rot((0, 1, 0), 0.5 * (-1) ** i), g=0.4 + 0.1 * (i % 2), seg=8, rings=6)
        e = o + d * 0.225; ring(m.bits, e, d, 0.02, 0.03, 0.014, BOW_, 'head', sides=9); [m.tg(e + V((0, -0.028, 0)), (j, -0.15, 0.35), 0.085, 0.036, BOW_, 'head', flat=0.45, rings=5, sides=6, profile=lambda t: 0.35 + 0.8 * t if t < 0.75 else 1.0 - 0.9 * (t - 0.75)) for j in (1, -1)]; [m.tg(e + V((0, -0.028, 0)), (0.5 * j, -0.15, -1), 0.075, 0.018, BOW_, 'head', flat=0.4, rings=3, sides=5, profile=lambda t: 1) for j in (1, -1)]; m.ball(e + V((0, -0.034, 0)), 0.016, BOW_, 'head', g=0.8, seg=7, rings=5)
        [m.tg(e + d * 0.012, d * 0.9 + V((0.2 * math.cos(a), 0.2 * math.sin(a), 0)), 0.13, 0.034, BRAID_, 'head', rings=5, bend=V((0, 0, -1)), bendk=0.8) for a in (0.5, 2.6, 4.7)]
    for s, x in SIDES:
        u, e = bh(f'upperarm.{x}'), bt(f'upperarm.{x}'); d = (e - u).normalized(); r = m.on(f'upperarm.{x}', 0.5)[2]; K.lathe(m.bits, u - d * 0.01, d, [(0, r * 0.8), (0.03, r + 0.035), (0.09, r + 0.055), (0.15, r + 0.04), (0.185, r + 0.016), (0.195, r + 0.016), (0.235, r + 0.036), (0.232, r * 0.85), (0.19, r * 0.8)], VEST, f'upperarm.{x}', sides=18, wob=lambda a, t: 1 + 0.035 * math.cos(a * 9))
        f = lambda px, z, o=0.012: (m.front(px * s, z) or V((px * s, CH.y - 0.14, z))) + V((0, -o, 0))
        m.tg(HD + V((0.03 * s, -0.115, -0.035)), (0.75 * s, -0.3, -0.62), 0.105, 0.05, VEST, 'chest', flat=0.3, rings=4, profile=lambda t: 1.1 - 0.75 * t); cord(m, [f(0.0, CH.z + 0.115, 0.035), f(0.03, CH.z + 0.1, 0.04), f(0.035, CH.z + 0.065, 0.035)], 0.011, KSOCK, 'chest', n=6, sides=5)
        b_ = f(0.118, CH.z + 0.052, 0.022); m.ball(b_, (0.029, 0.012, 0.029), KSHOE, 'chest', g=1, seg=10, rings=5); ring(m.bits, b_ + V((0, -0.006, 0)), V((0, -1, 0)), 0.016, 0.01, 0.007, KSOLE, 'chest', sides=9)
    trunk(m, CH.z + 0.03, HP.z + 0.08, 0.235, 0.205, KIT); nape(m, 0.1)
    for (s, x), leg in zip(SIDES, m.legs):
        P = [v.co for v in leg.data.vertices if 0.16 < v.co.z < 0.27]; cx, cy = ((max(q[i] for q in P) + min(q[i] for q in P)) / 2 for i in (0, 1))
        for v in leg.data.vertices: t = 1 - 0.4 * float(K.ss(0.15, 0.2, v.co.z)); v.co.x, v.co.y = cx + (v.co.x - cx) * t, cy + (v.co.y - cy) * t
        leg.data.update(); L_ = K.surface([leg]); q = [(L_.ray_cast(V((cx + math.sin(a), cy - math.cos(a), 0.185)), V((-math.sin(a), math.cos(a), 0)))[0] or V((cx, cy, 0.185))) for a in np.linspace(0, math.tau, 13)[:-1]]; k = max(V((p.x - cx, p.y - cy, 0)).length for p in q); ring(m.bits, V((cx, cy, 0.18)), V((0, 0, 1)), k - 0.004, 0.026, 0.013, KSOCK, f'lowerleg.{x}', sides=14)
        f_ = bh(f'foot.{x}'); S = [(L_.ray_cast(V((f_.x + 0.4 * math.sin(a), f_.y - 0.09, 0.03 + 0.4 * math.cos(a))), V((-math.sin(a), 0, -math.cos(a))))[0] or V((f_.x + 0.08 * math.sin(a), f_.y - 0.09, 0.03 + 0.08 * math.cos(a)))) for a in np.linspace(-1.5, 1.5, 9)]; cord(m, [p + V((0, 0, 0.003)) for p in S], 0.013, KSHOE, f'foot.{x}', n=13, sides=5); m.ball(S[1 if s < 0 else 7] + V((0.006 * s, -0.002, 0.004)), 0.014, KBUCKLE, f'foot.{x}', g=1, seg=7, rings=4)
    import mathutils
    m.wtree = mathutils.bvhtree.BVHTree.FromPolygons([V((0, 0, -9)), V((1, 0, -9)), V((0, 1, -9))], [(0, 1, 2)]); m.btree = K.surface([m.body]); cord(m, [V((math.sin(a) * 0.246, -math.cos(a) * 0.216, HP.z + 0.13)) for a in np.linspace(0, math.tau, 25)], 0.013, CORD, 'hips', n=49, sides=5)
    m.skirt(HP.z + 0.13, 0.15, 0.24, 0.3, CLOTH, folds=11, wave=0.01, legs=0.45, rows=9, n=36, y0=HP.y)
def dashes(v, q, d, w, ph): return mix(mix(v, v * 0.72, line(d, w + 0.004, 0.003)), cloth(q, c(112, 20, 52)), line(d, w, 0.002) * (np.sin(ph) > -0.35))
def _pinny(b):      # its bib: square before, high behind between the shoulders, the blouse at its sides, ribbon stitched along each edge
    m = b.man; x, z, f = b.ax, b.z - m.CH.z, b.y < 0; pk = tone(b, c(190, 86, 138), 0.04, 18); wh = tone(b, c(206, 202, 192), 0.03); side = np.where(f, 0.135 + 0.35 * np.clip(-0.02 - z, 0, 1), 0.105 + 0.6 * np.clip(0.02 - z, 0, 1)); top = np.where(f, 0.035, 0.135); strap_ = (x > 0.09) & (x < 0.15) & f; inn = ((x < side) & (z < top)) | strap_ | (z < -0.12); v = np.where(inn, pk, wh)
    v = np.where(inn & (x < 0.14), dashes(v, b, z - top + 0.013, 0.006, b.x * 170), v); v = np.where(inn & (z > -0.1) & ~strap_, dashes(v, b, x - side + 0.013, 0.006, z * 170), v); return lift(b, v) * (1 - 0.1 * ss(-0.12, -0.2, z) * np.abs(np.sin(np.arctan2(b.x, -b.y) * 15)))
def _pinks(b): v = cloth(b, c(186, 82, 136)); a = np.arctan2(b.x, -b.y); v = v * (0.76 + 0.34 * (0.5 + 0.5 * np.cos(a * 11 + 0.8 * np.sin(b.z * 5)))) * (0.92 + 0.1 * ss(0.2, 0.6, b.z)); v = mix(v, v * 0.62, line(b.z - 0.285, 0.004) + line(b.z - 0.195, 0.004)); return dashes(v, b, b.z - 0.24, 0.0105, a * 44)
def _sleg(b): y = b.y - bh('foot.l').y; sh = lift(b, tone(b, c(104, 66, 44), 0.05, 50)); so = lift(b, cloth(b, c(214, 214, 212))); low = 0.062 + 0.06 * ss(-0.12, -0.19, y) + 0.05 * ss(0.03, 0.09, y); return np.where(b.z > 0.185, flesh(b), np.where(b.z > low, so, mix(sh, sh * 0.5, ss(0.028, 0.02, b.z))))
cman('sally', 'human', 'mage', _, (lambda b: np.where(b.ax < bone_x('upperarm.l') + 0.19, lift(b, cloth(b, c(214, 210, 202))), flesh(b)), _pinny, _sleg, lambda b: flesh(b)), bare=True, hairs=(196, 156, 84), skin=(208, 136, 100), HAIR=c(196, 156, 84), BRAID_=lambda b: rgb(176, 136, 66) * one(b) * (0.8 + 0.25 * np.abs(np.sin(b.x * 60 + 6 * b.y))), NECK_=lambda b: lift(b, flesh(b)), KBUCKLE=shine(200, 160, 80), VEST=lambda b: rgb(212, 208, 200) * one(b) * (0.84 + 0.16 * ss(0.1, 0.7, b.occ)), CORD=c(140, 52, 98), KIT=_pinny, CLOTH=_pinks, BOW_=c(206, 96, 158), KSHOE=c(104, 66, 44), KSOLE=c(60, 36, 24), KSOCK=c(214, 214, 212)); FORMS['zp_sally'] = FORMS.pop('folk_sally_human')

def collarcape(m, P, side, hem, pid, rim=None, n=26, th=0.024, cy=0.86, bone='chest', open_=0.0, hug=0.0):      # a cape of rows (radius, height from the neck) round the shoulders; side(sin a) widens it, hem(a) lets its foot down
    k = len(P); vs, gs = [], []
    for t_ in (0, th):
        for i, (r, z) in enumerate(P):
            for j in range(n): a = open_ + (math.tau - 2 * open_) * j / (n - 1 if open_ else n); q = side(math.sin(a)); R_ = K.hit(m.btree, m.HD + V((math.sin(a) * 2, -math.cos(a) * 2, z)), V((-math.sin(a), math.cos(a), 0)))[0] if hug and i else None; R_ = (V((R_.x - m.HD.x, R_.y - m.HD.y, 0)).length + hug) if R_ else 0; h = hem(a) if i == k - 1 else hem(a) * 0.45 if i == k - 2 else 0; vs.append(m.HD + (V((math.sin(a) * (R_ - t_), -math.cos(a) * (R_ - t_), z - h - t_ * 0.6)) if 0.62 > R_ > math.hypot(math.sin(a) * r * q, math.cos(a) * r * cy) else V((math.sin(a) * (r * q - t_), -math.cos(a) * (r * (0.55 + 0.45 * q) - t_) * cy + 0.015, z - h - t_ * 0.6)))); gs.append(1 - i / (k - 1))
    q = n * k; J = range(n - 1) if open_ else range(n); f = [g for i in range(k - 1) for j in J for a, b_, c_, d in ((i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j),) for g in ((d, c_, b_, a), (q + a, q + b_, q + c_, q + d))] + [((k - 1) * n + j, q + (k - 1) * n + j, q + (k - 1) * n + (j + 1) % n, (k - 1) * n + (j + 1) % n) for j in J]
    m.bits.add(vs, f, pid, gs, bone)
    if rim: cord(m, [V(vs[(k - 1) * n + j % n]) + V((0, 0, 0.008)) for j in range(n + (0 if open_ else 1))], 0.019, rim, bone, n=2 * n - 1, sides=4)

@stood
def ythyar():      # Ythyar, the ethereal in Karazhan: wound in pale bandage with violet-white light between, a purple mantle scrolled in gold over his left shoulder, tall pointed greaves and gauntlets, a rose sash
    def drop(M, m): return lambda p, bone, c: p in (M.METAL, M.GLOW, M.LEATHER, M.FUR)
    def dress(M, m):
        HP, HD, CH, hp = m.HP, m.HD, m.CH, m.hp; m.eyes(0.045, 0.012, (0.06, 0.02, 0.014), -0.1); jag = lambda a: 0.05 * (0.5 + 0.5 * math.cos(a * 5)) + 0.03
        collarcape(m, ((0.15, 0.03), (0.23, 0.0), (0.33, -0.07), (0.4, -0.2)), lambda q: 1.0 + (0.3 if q > 0 else -0.24) * abs(q), lambda a: jag(a) + 0.12 * max(0, math.sin(a)), PLATE, SASH2)
        n = 17; J = [math.radians(35 + 235 * j / (n - 1)) for j in range(n)]; hc = lambda j: 0.13 + 0.2 * math.sin(math.pi * j / (n - 1)) ** 0.7 + 0.035 * (j % 4 == 2)      # the collar: one plate standing from before his left ear round to behind the right, highest at the back
        P = [[HD + V((math.sin(a) * (r_ + o), -math.cos(a) * (r_ + o) * 0.92 + 0.015, z)) for j, a in enumerate(J) for r_, z in ((r0 + (r1 - r0) * f, -0.04 + (hc(j) + 0.04) * f),)] for o in (0.0, -0.022) for f, r0, r1 in ((0.0, 0.17, 0.27), (0.5, 0.17, 0.27), (1.0, 0.17, 0.27))]; vs = [q for L in P for q in L]
        m.bits.add(vs, [f_ for i in (0, 1) for j in range(n - 1) for a in (i * n + j,) for f_ in ((a, a + 1, a + n + 1, a + n), (3 * n + a, 3 * n + a + n, 3 * n + a + n + 1, 3 * n + a + 1))] + [(2 * n + j, 2 * n + j + 1, 5 * n + j + 1, 5 * n + j) for j in range(n - 1)], PLATE, 0.6, 'chest'); cord(m, [P[0][0], P[1][0]] + P[2] + [P[1][-1], P[0][-1]], 0.016, SASH2, 'chest', n=33, sides=4)
        u = bh('upperarm.l'); m.shell(1, 'l', (0.15, 0, -0.06), (0.17, 0.2, 0.1), PLATE, 0.7, 0.5, bone='upperarm.l'); m.tg(u + V((0.12, 0.0, 0.12)), (0.85, 0.0, 0.6), 0.32, 0.13, PLATE, 'upperarm.l', flat=0.35, rings=6, bend=V((0, 0, 1)), bendk=0.5)
        for s, x in SIDES:
            for limb, t0, o0, L, w in (('lowerarm', 0.3, 0.055, 0.26, 0.085), ('lowerleg', 0.12, 0.05, 0.3, 0.1)):
                b_ = f'{limb}.{x}'; m.cuff(b_, t0, 1.0, o0, 0.028, PLATE, th=0.026, sides=14); rings(m, b_, (t0 + 0.02,), o0 + 0.004, 0.028, 0.012, SASH2, 14); rings(m, b_, (0.97,), 0.034, 0.03, 0.012, SASH2, 14); o, d, r = m.on(b_, t0 + 0.08); f = V((0.15 * s, -1, 0)) if limb == 'lowerleg' else V((0, 0.35, 1)); f = (f - d * f.dot(d)).normalized(); m.tg(o + f * (r + o0 - 0.012), d * -1 + f * 0.12, L, w, PLATE, b_, flat=0.3, rings=6, bend=f, bendk=0.1, profile=lambda t: 1.05 - t ** 1.7)
            for bone, ts in ((f'hand.{x}', (0.25, 0.6)),): rings(m, bone, ts, 0.004, 0.04, 0.012, STRAP, 11)
        m.belt(0.1, 0.12, SASH, th=0.04); m.belt(0.17, 0.025, SASH2, th=0.05); fz = lambda sg, z, o: V((0, (m.front(0, HP.z + 0.1) or HP).y - o if sg > 0 else HP.y + 0.17 + o, z))
        for sg in (1, -1): P = [fz(sg, HP.z + 0.1, 0.03), fz(sg, HP.z - 0.12, 0.07), fz(sg, HP.z - 0.36, 0.08), fz(sg, 0.24, 0.06)]; N.panel(m.bits, P, 0.15, 0.014, SASH, 'hips', taper=0.72); [cord(m, [P[0] + V((0.15 * j, -0.008 * sg, 0)), P[1] + V((0.115 * j, -0.008 * sg, 0)), P[2] + V((0.075 * j, -0.008 * sg, 0)), P[3] + V((0.04 * j, -0.008 * sg, 0))], 0.011, SASH2, 'hips', n=9, sides=4) for j in (1, -1)]
        m.tg(hp(-0.05, 0.14, 0.12), (-0.25, 1, 0.25), 0.5, 0.045, M.CLOTH, 'head', flat=0.2, rings=9, bend=V((-0.4, 0.4, -1)), bendk=0.7, profile=lambda t: 1 - 0.4 * t); [m.tg(o, d, L, 0.034, M.CLOTH, bn, flat=0.22, rings=7, bend=V((0, 0.5, -0.8)), bendk=0.8) for o, d, L, bn in ((V((-0.2, 0.13, HP.z + 0.12)), (-0.5, 0.7, -0.9), 0.42, 'hips'), (V((0.2, 0.13, HP.z + 0.1)), (0.5, 0.8, -0.8), 0.36, 'hips'), (bh('upperleg.r') + V((-0.1, 0.06, -0.12)), (-0.5, 0.5, -1), 0.3, 'upperleg.r'))]
    def paint(M, m, b):
        li = mix(rgb(120, 104, 232), rgb(222, 216, 255), ss(0.25, 0.65, b.noise(4.0))); wr = C3(b, ((62, 54, 58), (142, 128, 122), (202, 190, 178)), 9.0) * (0.82 + 0.25 * np.abs(np.sin(b.z * 70 + 5 * b.x))); dk = C3(b, ((22, 20, 26), (58, 52, 60), (96, 90, 98)), 7.0); z = b.z + 0.14 * b.x + 0.03 * np.sin(b.x * 9 + b.y * 6); g = np.sin(np.where(b.ax > bh('upperarm.l').x + 0.08, b.ax * 48, z * 50)); body = np.where(b.ax > bh('hand.l').x - 0.04, dk, mix(li, wr, ss(-0.25, 0.0, g)))
        gd = MT(b, (112, 84, 44), (236, 208, 142)); scr = ss(0.24, 0.12, np.abs(np.sin(b.x * 11 + 2.6 * np.sin(b.y * 10 + b.z * 5)) * np.cos(b.z * 12 + 2.4 * np.sin(b.x * 10 + b.y * 7)))); pl = mix(C3(b, ((30, 14, 48), (86, 48, 118), (140, 98, 168)), 5.0), gd, scr * 0.85); rose = mix(C3(b, ((76, 26, 48), (168, 74, 84), (222, 128, 110)), 5.0), C3(b, ((40, 18, 58), (96, 48, 112), (146, 92, 150)), 5.0), ss(HP_(m) + 0.04, 0.42, b.z)); rose = rose * (0.48 + 0.34 * np.abs(np.sin(b.x * 34 + 1.6 * np.sin(b.z * 7))))
        hd = np.where(np.sin((b.z + 0.25 * b.x) * 60) > -0.75, wr, li); return b.layer(body, ((LEGS, np.where(b.z < 0.2, dk * (0.7 + 0.5 * np.abs(np.sin(b.z * 45 + b.y * 28))), mix(li, wr, ss(-0.25, 0.0, g)))), (HEAD, hd), (M.CLOTH, wr), (PLATE, pl), (SASH, rose), (SASH2, MT(b, (128, 46, 34), (240, 138, 96))), (STRAP, dk), (EYE, rgb(214, 226, 255) * one(b))))
    vary('outfolk', lambda M: M.ethereal(False), dress, paint, drop, (1, 'EYE', 'LEGS', 'HEAD'), 0.5)
def HP_(m): return m.HP.z

@stood
def lakka():      # Lakka, the arakkoa held in Sethekk Halls: a ruff of gold feathers tipped magenta, a plum robe under a ragged shawl and a cape edged in orange, a fire-coloured tail, roses in her hand
    def drop(M, m): return lambda p, bone, c: p in (M.METAL, M.GLOW, M.HAIR, M.FUR) or p == M.WING
    def dress(M, m):
        HP, HD, CH, hp = m.HP, m.HD, m.CH, m.hp; R = np.random.RandomState(4)
        for row, (n, L, yy, zz, r, w) in enumerate(((13, 0.24, -0.03, 0.0, 0.155, 0.06), (13, 0.3, 0.05, -0.01, 0.16, 0.068), (11, 0.34, 0.12, -0.03, 0.14, 0.072), (9, 0.36, 0.16, -0.1, 0.1, 0.075))):      # the ruff, row behind row from the cheeks over the crown and down the nape
            for k in range(n): a = -2.3 + 4.6 * k / (n - 1) + 0.08 * (row % 2); q = V((math.sin(a), 0, math.cos(a))); m.tg(hp(q.x * r, yy, zz + 0.02 + q.z * r), (q.x * 0.9, 0.55 + 0.3 * row, q.z * 0.9 + 0.15 - 0.12 * row), L * R.uniform(0.9, 1.12), w, M.HAIR, part=m.hair, flat=0.3, rings=5, bend=V((0, 0.8, -0.35)), bendk=0.6, profile=lambda t: 0.6 + 0.9 * t - 1.45 * t ** 3)
        rag_ = lambda k, d, ph: lambda a: d * (0.5 + 0.5 * math.sin(a * k + ph)) + 0.03 * math.sin(a * 5 + ph)      # the shawls: tattered grey-plum lowest, the striped one, then the cape
        collarcape(m, ((0.2, -0.1), (0.36, -0.2), (0.46, -0.4), (0.5, -0.58)), lambda q: 1 + 0.12 * abs(q), rag_(9, 0.12, 1.0), RUST, n=40, hug=0.03); collarcape(m, ((0.18, -0.06), (0.33, -0.14), (0.44, -0.3), (0.49, -0.42)), lambda q: 1 + 0.14 * abs(q), rag_(12, 0.09, 0.0), TABARD, n=40, hug=0.055); collarcape(m, ((0.15, 0.0), (0.24, -0.04), (0.36, -0.13), (0.43, -0.27)), lambda q: 1 + 0.14 * abs(q), lambda a: 0.025 * math.cos(a * 4), KIT, SASH2, n=28, hug=0.08)
        f = V((0, HD.y - 0.2, HD.z - 0.1)); m.ball(f + V((0, -0.05, -0.02)), (0.045, 0.03, 0.055), GEMS, 'chest', g=1); ring(m.bits, f + V((0, -0.05, -0.02)), V((0, -1, 0.2)), 0.045, 0.03, 0.012, SASH2, 'chest', sides=12)
        for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.1, 0.85, 0.06, 0.16, M.CLOTH, th=0.022, sides=16, wob=lambda a, t: 1 + 0.07 * math.sin(a * 6) * (t > 0)); c_, d, r_ = m.on(f'lowerarm.{x}', 0.84); ring(m.bits, c_, d, r_ + 0.145, 0.03, 0.02, TABARD, f'lowerarm.{x}', sides=16)
        for row, (n, L, dz) in enumerate(((13, 0.66, 0.0), (11, 0.52, 0.08))):      # the tail
            for k in range(n): u = (k - (n - 1) / 2) / ((n - 1) / 2); m.tg(V((0.34 * u, 0.33 - 0.16 * u * u + 0.03 * row, HP.z + 0.06 + dz)), (0.6 * u, 0.55 + 0.1 * row - 0.25 * abs(u), -1), L * (1 - 0.1 * abs(u)), 0.09, M.WING, 'hips', part=m.hair, bend=V((0, 0.3, -1)), bendk=0.35, flat=0.3, rings=6, profile=lambda t: 0.7 + 0.6 * t - 1.25 * t ** 3.5)
        # the roses: three great red blooms, stems and leaves
        hl = N.slot('r'); ax = (hl(0, 1, 0) - hl(0, 0, 0)).normalized(); X_, Z_ = hl(1, 0, 0) - hl(0, 0, 0), hl(0, 0, 1) - hl(0, 0, 0)
        for i, (x_, y_, z_) in enumerate(((0.12, 0.44, 0.02), (-0.08, 0.5, 0.09), (-0.03, 0.4, -0.12))):
            e = hl(x_, y_, z_); cord(m, [hl(-0.02 * i, -0.2, 0.01 * i), hl(0, 0, 0), hl(x_ * 0.45, 0.22, z_ * 0.45), e], 0.011, FIN, 'hand.r', n=8, sides=4); d = (e - hl(0, 0.05, 0)).normalized(); u_ = d.orthogonal().normalized(); w_ = d.cross(u_); m.ball(e + d * 0.05, (0.045, 0.045, 0.06), GLOW, 'hand.r', g=0.2, seg=7, rings=5)
            for r_, n, L, o_ in ((0.028, 5, 0.12, 0.5), (0.03, 6, 0.13, 1.15)): [m.tg(e + (u_ * math.cos(a) + w_ * math.sin(a)) * r_, d + (u_ * math.cos(a) + w_ * math.sin(a)) * o_, L, 0.052, GLOW, 'hand.r', flat=0.35, rings=4, sides=6, bend=d, bendk=0.5, profile=lambda t: 0.6 + 1.0 * t - 1.5 * t ** 3) for a in np.linspace(o_, o_ + math.tau, n + 1)[:-1]]
        for i in range(13): t = 0.04 + 0.27 * (i / 12); a = i * 2.4; m.tg(hl(0.05 * math.cos(a) * (0.3 + t * 3), t, 0.05 * math.sin(a) * (0.3 + t * 3)), ax * 0.6 + X_ * math.cos(a) + Z_ * math.sin(a), 0.11, 0.032, FIN, 'hand.r', flat=0.35, rings=4, sides=5, bend=ax * -1, bendk=0.6)
    def paint(M, m, b):
        plum = C3(b, ((26, 16, 34), (66, 42, 76), (108, 78, 116)), 5.0); a = np.arctan2(b.x, -b.y); robe = plum * (0.8 + 0.25 * np.abs(np.sin(a * 9))); vio = C3(b, ((22, 14, 40), (54, 38, 82), (92, 72, 122)), 5.0); rb = np.where((np.abs(a) < 0.62), vio, robe); band = line(b.g - 0.07, 0.022) + line(b.g - 0.15, 0.011); rb = mix(rb, rgb(214, 158, 150) * b.occ, np.clip(band, 0, 1) * (np.abs(a) < 1.2)); rb = np.where(b.pid[..., None] == M.CLOTH, np.where(b.z > m.HP.z + 0.25, robe, rb), robe)
        gold = lambda tip, hot: mix(mix(C3(b, ((120, 62, 10), (222, 150, 34), (250, 206, 92)), 12.0), rgb(*hot) * one(b), ss(0.35, 0.6, b.g)), rgb(*tip) * one(b), ss(0.58, 0.85, b.g)) * (0.62 + 0.45 * ss(0.0, 0.5, b.g))
        skin = C3(b, ((110, 46, 14), (204, 104, 38), (240, 164, 88)), 9.0); skin = mix(skin, skin * 0.6, ss(0.4, 0.9, np.sin(b.z * 120)) * 0.5); y_, z_ = b.y - m.HC.y, b.z - m.HC.z; pink = C3(b, ((132, 58, 62), (212, 128, 122), (244, 184, 170)), 5.0); hd = mix(gold((170, 40, 110), (226, 120, 60)), pink, ss(0.02, -0.06, y_)); hd = mix(hd, rgb(60, 22, 34) * one(b), np.exp(-(((b.ax - 0.09) / 0.045) ** 2 + ((z_ - 0.055) / 0.035) ** 2)) * 0.6)
        st = np.sin(a * 26 + 3 * np.sin(b.z * 9)); sh = mix(C3(b, ((14, 14, 34), (38, 40, 78), (74, 78, 120)), 6.0), rgb(206, 104, 34) * b.occ, ss(0.72, 0.9, st) * 0.9); gr = C3(b, ((36, 28, 40), (88, 74, 92), (132, 118, 134)), 6.0) * (0.75 + 0.3 * np.abs(np.sin(a * 17))); cape = mix(plum * 1.05, plum * 0.6, line(np.sin(a * 6), 0.06, 0.06) * 0.6)
        rb = np.where(b.ax > bh('lowerarm.l').x + 0.16, skin, rb); return b.layer(rb, ((HEAD, hd), (LEGS, skin), (M.HAIR, gold((190, 40, 128), (236, 116, 60))), (M.WING, gold((186, 24, 120), (228, 92, 24))), (M.BONE, b.horn(rgb(150, 74, 78), rgb(226, 150, 134), rgb(116, 60, 74))), (M.CLAW, mix(skin, b.horn(rgb(60, 40, 36), rgb(40, 28, 30), rgb(20, 14, 18)), ss(0.45, 0.7, b.g))), (RUST, gr), (TABARD, sh), (KIT, cape), (SASH2, MT(b, (140, 66, 20), (240, 168, 72))), (GEMS, mix(rgb(70, 20, 120), rgb(214, 140, 250), b.up * 0.5 + 0.5) * one(b)), (FIN, mix(rgb(40, 54, 10), rgb(142, 164, 50), b.g) * b.occ), (GLOW, mix(rgb(120, 6, 14), rgb(232, 62, 58), b.g) * (0.7 + 0.3 * b.occ)), (EYE, rgb(255, 214, 60) * one(b))))
    vary('outfolk', lambda M: M.arakkoa(True), dress, paint, drop, ('EYE',), 0.5)

def cobbles(b, size, seed=1):      # how far inside his cobble each speck lies: 0 on the crack between two
    P = np.stack([np.broadcast_to(np.asarray(q, np.float32).reshape(b.z.shape), b.z.shape) for q in (b.x, b.y, b.z)], -1) / size; I = np.floor(P).astype(np.int64); d1 = np.full(b.z.shape, 9.0, np.float32); d2 = d1.copy()
    for o in np.ndindex(3, 3, 3):
        C_ = I + np.array(o) - 1; h = (C_[..., 0] * 73856093 ^ C_[..., 1] * 19349663 ^ C_[..., 2] * 83492791) + seed * 7919; J = np.stack([((h * k) % 10007) / 10007 for k in (15731, 7907, 3571)], -1); d = np.sqrt(((C_ + 0.15 + 0.7 * J - P) ** 2).sum(-1)); d2 = np.where(d < d1, d1, np.minimum(d2, d)); d1 = np.minimum(d1, d)
    return (d2 - d1).astype(np.float32)
@stood
def goran():      # Goran Steelbreaker of the Earthen, in Ulduar: a dwarf of cobbled sandstone, a beard of black slabs lit from within, dark stone breeches, cuffs and boots with blue crystals breaking through, the Pacifier in his hand
    from outkit import Man
    m = Man(os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), 'Goran', leg=1.75, sh=0.4, arm=1.28, w=1.36, ak=1.42, lk=1.3, hk=1.35, fk=1.3, wide=1.35, belly=0.55, fingers=4, toes=0, bend={'chest': 5, 'head': -5}); tg, HP, CH, HD, SP = m.tg, m.HP, m.CH, m.HD, m.SP
    def sculpt(hb):
        hb(0, 0.02, 0.06, 0.17, 1.0, 1.05, 0.98); hb(0, -0.05, -0.07, 0.14, 1.08, 1.0, 0.9); hb(0, -0.185, -0.03, 0.045, 1.1, 1, 1.2); hb(0, -0.13, 0.085, 0.08, 1.7, 0.7, 0.5)
        for s in (1, -1): hb(0.17 * s, 0.02, 0.0, 0.045, 0.6, 1, 1.3); hb(0.075 * s, -0.17, 0.022, 0.034, neg=True, stiff=3); hb(0.1 * s, -0.12, -0.05, 0.055)
    m.head((0, -0.07, 0.17), sculpt, 1.15); hp = m.hp; m.eyes(0.074, 0.022, (0.036, 0.016, 0.022), 0.0)
    crys = lambda p, d, L, w, bone: tg(p, d, L * 0.62, w * 0.95, GLOW, bone, sides=4, rings=3, profile=lambda t: 0.7 + 0.5 * t if t < 0.5 else 1.9 * (1 - t))
    # the beard: slabs from the cheeks, the longest at the middle, a mouth of light left between
    for x, y, z, dx, dz, L, w in ((0.17, -0.06, -0.02, 0.25, -1, 0.28, 0.085), (0.145, -0.12, -0.085, 0.2, -1, 0.34, 0.09), (0.09, -0.155, -0.13, 0.1, -1, 0.34, 0.1), (0.035, -0.165, -0.155, 0.04, -1, 0.38, 0.1), (0.115, -0.17, -0.055, 0.75, -0.45, 0.2, 0.05), (0.06, -0.185, -0.065, 0.95, -0.3, 0.17, 0.045)):
        for s in (1, -1): tg(hp(x * s, y, z), (dx * s, -0.2, dz), L, w, HAIR, flat=0.5, rings=5, sides=5, bend=V((0, 0.15, -1)), bendk=0.25, profile=lambda t: 1.0 if t < 0.55 else 2.0 - 1.85 * t)
    m.ball(hp(0, -0.17, -0.115), (0.055, 0.03, 0.02), LAMP, 'head', g=1, seg=8, rings=5); [tg(hp(0.05 * s, -0.17, 0.085), (0.8 * s, 0.35, 0.2), 0.1, 0.045, HAIR, flat=0.6, rings=4, sides=5) for s in (1, -1)]
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [m.ball(u + V((ax_ * s, y_, z_)), (r_, r_, r_ * 0.8), TRUNK_, f'upperarm.{x}', g=0.6, seg=7, rings=5) for ax_, y_, z_, r_ in ((0.04, -0.08, 0.13, 0.12), (0.1, 0.09, 0.12, 0.115), (0.17, -0.02, 0.09, 0.11))]      # cobbles standing on the shoulder
        for a_, y_, z_, d_, L in ((0.06, 0.02, 0.21, (0.3, 0.1, 1), 0.17), (0.16, -0.1, 0.14, (0.8, -0.5, 0.8), 0.12), (0.18, 0.1, 0.12, (0.9, 0.5, 0.6), 0.14)): crys(u + V((a_ * s, y_, z_)), (d_[0] * s, d_[1], d_[2]), L, 0.034, f'upperarm.{x}')
        b_ = f'lowerarm.{x}'; m.cuff(b_, 0.18, 0.98, 0.1, 0.05, PLATE, th=0.05, sides=8); rings(m, b_, (0.2,), 0.085, 0.09, 0.045, PLATE, 8); rings(m, b_, (0.93,), 0.05, 0.06, 0.03, PLATE, 8)
        for i, (t, a) in enumerate(((0.35, 0.3), (0.55, 1.5), (0.7, -0.4), (0.4, 2.4))): o, d, r = m.on(b_, t); q = V((0, -math.sin(a), math.cos(a))); crys(o + q * (r + 0.075), q + d * 0.3 * (-1) ** i, 0.12, 0.03, b_)
        b_ = f'lowerleg.{x}'; m.cuff(b_, 0.12, 1.0, 0.06, 0.035, PLATE, th=0.04, sides=8); rings(m, b_, (0.14,), 0.055, 0.09, 0.04, PLATE, 8); f = bh(f'foot.{x}'); K.lathe(m.bits, V((f.x, f.y + 0.13, 0.075)), V((0, -1, -0.02)), [(0, 0.0), (0.02, 0.12), (0.18, 0.155), (0.36, 0.135), (0.44, 0.07), (0.45, 0.0)], PLATE, f'foot.{x}', sides=8, wob=lambda a, t: 0.86 if math.sin(a) < -0.5 else 1.0)
        c_, d, r = m.on(b_, 0.12); [crys(c_ + V((math.sin(a) * (r + 0.075), -math.cos(a) * (r + 0.075), 0)), (math.sin(a), -math.cos(a), 0.8), L, 0.034, b_) for a, L in ((0.5 * s, 0.15), (-0.5 * s, 0.11), (2.1 * s, 0.13))]; m.cuff(f'upperleg.{x}', 0.05, 0.95, 0.05, 0.05, LEATHER, th=0.03, sides=10)
    # the waist: a high flared band of slabs, a crystal at the hip
    for i in range(12): a = math.tau * (i + 0.5) / 12; p, w_ = m.at(a, HP.z + 0.1); p = p or HP; r_ = V((w_.y, -w_.x, 0)); h = 0.13 + 0.035 * (i % 2); w2 = 0.105; m.bits.add([p + w_ * o + r_ * w2 * k * j + V((0, 0, z)) for o, z, k in ((0.0, -h, 0.9), (0.055, -h * 0.9, 0.85), (0.09, h * 0.95, 0.9), (0.03, h, 0.95)) for j in (-1, 1)], [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2)[::-1] for j in range(3)] + [(6, 7, 1, 0)[::-1], (0, 2, 4, 6)[::-1], (1, 3, 5, 7)], PLATE, 0.5 + 0.2 * (i % 2), 'hips')
    [crys(p + w_ * 0.09 + V((0, 0, 0.06)), w_ + V((0, 0, 0.7)), 0.13, 0.034, 'hips') for a in (0.9, -0.9, 2.3, -2.3) for p, w_ in (m.at(a, HP.z + 0.1),) if p]
    # the Pacifier: a ball of iron set with spikes on a banded haft
    hl = N.slot('r'); ax = hl(0, 1, 0) - hl(0, 0, 0); q = lambda y0, pr, pid, n=9: K.lathe(m.bits, hl(0, y0, 0), ax, pr, pid, 'hand.r', sides=n)
    q(-0.36, [(0, 0.0), (0.03, 0.02), (0.09, 0.05), (0.13, 0.03)], METAL); q(-0.24, [(0, 0.028), (0.36, 0.028)], TRIM); [q(y, [(0, 0.03), (0, 0.04), (0.03, 0.04), (0.03, 0.03)], z_) for y, z_ in ((0.12, STRAP), (0.16, TRIM), (0.2, STRAP))]; q(0.22, [(0, 0.03), (0.36, 0.03)], METAL); q(0.55, [(0, 0.03), (0.04, 0.06), (0.07, 0.06)], TRIM); K.ellipsoid(m.bits, hl(0, 0.76, 0), (0.17, 0.17, 0.17), METAL, 'hand.r', seg=10, rings=8, g=0.6)
    for d in [(0, 1, 0)] + [(math.cos(a), 0.12, math.sin(a)) for a in np.linspace(0, math.tau, 7)[:-1]]: e = (hl(*d) - hl(0, 0, 0)).normalized(); o = hl(0, 0.76, 0) + e * 0.15; tg(o, e, 0.15, 0.042, METAL, 'hand.r', rings=3, sides=6); ring(m.bits, o + e * 0.018, e, 0.036, 0.02, 0.014, TRIM, 'hand.r', sides=7)
    # the Rifle of the Stoic Guardian across his back: a fat barrel, a drum of holes, a scrolled lock, a stock of red wood, the long blade beneath
    bk = m.at(math.pi, CH.z - 0.04)[0] or V((0, 0.3, CH.z)); d = V((0.75, 0, 0.66)).normalized(); up = V((-0.66, 0, 0.75)); o = bk + V((0, 0.1, 0)); w = lambda t, h, y=0.0: o + d * t + up * h + V((0, y, 0)); L_ = lambda t, h, pr, pid, n=8: K.lathe(m.bits, w(t, h), d, pr, pid, 'chest', sides=n)
    L_(0.2, 0.04, [(0, 0.05), (0, 0.065), (0.28, 0.065), (0.28, 0.045), (0.2, 0.0)], METAL); L_(-0.05, 0.04, [(0, 0.06), (0, 0.085), (0.24, 0.085), (0.24, 0.06)], METAL); [m.ball(w(0.0 + 0.055 * i, 0.04 + 0.04 * j, 0.078), (0.016, 0.01, 0.016), STRAP, 'chest', g=0, seg=6, rings=4) for i in range(4) for j in (-1, 0, 1)]; L_(-0.02, 0.15, [(0, 0.0), (0, 0.045), (0.18, 0.045), (0.18, 0.0)], METAL); L_(-0.2, 0.03, [(0, 0.03), (0.02, 0.07), (0.15, 0.075), (0.15, 0.03)], VEST)
    for pid, E in ((WOOD, ((-0.16, 0.06), (-0.12, -0.03), (-0.3, -0.06), (-0.56, -0.13), (-0.58, 0.03), (-0.34, 0.04))), (METAL, ((0.05, -0.03), (0.3, -0.04), (0.62, 0.0), (0.3, -0.1), (-0.02, -0.1), (-0.12, -0.05)))): n = len(E); m.bits.add([w(a, b_, y) for y in (0.028, -0.028) for a, b_ in E], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)], pid, 0.6, 'chest')
    cord(m, [w(-0.32, 0.03, 0.02), V((-0.28, 0.0, HD.z - 0.02)), (m.front(-0.12, CH.z) or CH) + V((0, -0.03, 0)), (m.front(0.18, SP.z + 0.05) or CH) + V((0, -0.03, 0)), w(0.0, -0.07, 0.0)], 0.02, STRAP, 'chest', n=17, sides=4) if False else None
    def paint(b):
        cob = cobbles(b, 0.115); cell = ss(0.03, 0.16, cob); st = C3(b, ((82, 60, 32), (152, 118, 66), (206, 172, 110)), 6.0) * (0.85 + 0.3 * b.noise(3.0, 2, 8)); st = mix(rgb(52, 36, 22) * one(b), st, 0.25 + 0.75 * cell); st = mix(st, rgb(240, 216, 164) * b.occ, ss(0.2, 0.5, cob) * ss(0.0, 0.8, b.up) * 0.35); dk = C3(b, ((28, 24, 22), (76, 66, 58), (120, 108, 96)), 5.0) * (0.8 + 0.4 * b.noise(6.0, 2, 3)); dk = dk * (0.4 + 0.6 * ss(0.02, 0.14, cobbles(b, 0.14, 3))); dk = mix(dk, rgb(134, 124, 96) * b.occ, line(cobbles(b, 0.14, 3) - 0.18, 0.02, 0.05) * 0.35); br = dk * 0.92
        body = np.where(b.z < m.HP.z + 0.1, br, st); hd = mix(st, rgb(30, 20, 16) * one(b), np.clip(1.3 * np.exp(-(((b.ax - 0.085) / 0.05) ** 2 + ((b.z - m.HC.z - 0.027) / 0.036) ** 2)), 0, 1) * ss(0.1, 0.5, b.front) * 0.85); steel = MT(b, (50, 52, 58), (166, 172, 180)); return b.layer(body, ((LEGS, br), (HEAD, hd), (TRUNK_, st), (HAIR, C3(b, ((12, 10, 10), (40, 33, 30), (78, 68, 60)), 6.0) * (0.75 + 0.35 * b.g)), (PLATE, dk), (LEATHER, br), (GLOW, mix(rgb(60, 90, 232), rgb(196, 222, 255), ss(0.1, 0.9, b.g)) * one(b)), (LAMP, rgb(130, 200, 255) * one(b)), (METAL, steel), (TRIM, MT(b, (74, 50, 24), (206, 160, 92))), (STRAP, C3(b, ((16, 14, 14), (44, 38, 36), (76, 68, 62)))), (VEST, mix(steel, C3(b, ((40, 34, 60), (92, 84, 124), (140, 132, 170))), 0.6)), (WOOD, C3(b, ((44, 20, 10), (112, 58, 30), (160, 98, 58)), 6.0)), (CLAW, st), (EYE, rgb(120, 200, 255) * one(b))))
    m.paint(form_(), paint, glow=[EYE, GLOW, LAMP], strength=0.7)
TRUNK_ = 103; NAMES['TRUNK_'] = TRUNK_

@ours
def ironbark():      # Old Ironbark, the ancient of war in Dire Maul, on the body Tendris has: tusks of banded wood, a beard and ruff of moss, two carved stone pillars on his back, rings of stone faces at his ankles, vines all over
    import outfliers; outfliers.OUT = os.path.abspath(sys.argv[2])
    def drop(M, m): return lambda p, bone, c: p in (M.FUR, M.TOOTH, M.SHELL) or p == M.SPIKE and (bone or '').startswith(('jaw', 'chest', 'shin'))
    def dress(M, m):
        R = np.random.RandomState(6); tr = K.surface([m.body]); fr = lambda x, z: tr.ray_cast(V((x, -3, z)), V((0, 1, 0)))[0] or V((x, -0.4, z)); mt = lambda p, d, L, w, bone, **k: m.tg(p, d, L, w, **{'pid': M.FUR, 'bone': bone, 'flat': 0.45, 'rings': 4, 'sides': 5, **k})
        for i in range(60): u = 2 * R.rand() - 1; t = R.rand() * (1 - 0.5 * abs(u)); mt((0.34 * u, -0.5 + 0.16 * u * u - 0.08 * t, 2.22 + 0.22 * u * u - 0.55 * t), (0.2 * u, -0.35, -1), 0.3 + 0.12 * R.rand(), 0.06, 'jaw' if t > 0.2 else 'chest', bend=V((0, 0.4, -1)), bendk=0.4)
        for i in range(64):      # the moss about his crown and shoulders
            a, q = R.rand() * 6.28, R.rand() ** 0.6
            if math.cos(a) < -0.3 and q > 0.6: continue
            mt((0.68 * math.sin(a) * q, 0.08 + 0.42 * math.cos(a) * q, 3.02 - 0.45 * q * q), (math.sin(a) * (0.5 + q), math.cos(a) * (0.5 + q), 0.75 - 1.4 * q), 0.32 + 0.14 * R.rand(), 0.085, 'chest')
        h = tr.ray_cast(V((0, -3, 2.62)), V((0, 1, 0)))[0]
        for s, x in SIDES:
            # a bear's mask: ears, a brow plank; the tusk swept out and forward, bound
            m.tg((0.27 * s, -0.3, 2.82), (0.7 * s, -0.25, 0.9), 0.24, 0.12, M.HEAD, 'head', flat=0.4, rings=5, profile=lambda t: 1.1 - t ** 2); e = fr(0.15 * s, 2.585); m.tg(e + V((-0.06 * s, -0.012, -0.01)), (s, 0.1, 0.2), 0.12, 0.03, EYE, 'head', flat=0.6, rings=5, profile=lambda t: math.sin(math.pi * min(1, t * 0.9 + 0.08)))
            P = [V((0.26 * s, -0.42, 2.26)), V((0.46 * s, -0.72, 2.12)), V((0.6 * s, -1.08, 2.16)), V((0.56 * s, -1.36, 2.42))]; cord(m, P, lambda t: 0.115 * (1 - 0.82 * t ** 1.5), M.TOOTH, 'chest', n=16, sides=8); [ring(m.bits, P[0].lerp(P[1], t), P[1] - P[0], 0.1, 0.055, 0.035, RUST, 'chest', sides=9) for t in (0.35, 0.75)]; ring(m.bits, P[1].lerp(P[2], 0.35), P[2] - P[1], 0.085, 0.05, 0.03, RUST, 'chest', sides=9)
            # the pillar: four-square, carved in bands, a cap; the stump of a bough beside it, twigs on it
            a, d = V((0.3 * s, 0.3, 2.62)), V((0.2 * s, 0.22, 1)).normalized(); X_ = V((1, 0, 0)); X_ = (X_ - d * X_.dot(d)).normalized(); Y_ = d.cross(X_)
            def box(c_, u, v, w, pid): m.bits.add([c_ + u * i + v * j + w * k for k in (-1, 1) for j in (-1, 1) for i in (-1, 1)], [(0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5)], pid, 0.8, 'chest')
            for z0, z1, w in ((0, 0.4, 0.165), (0.4, 0.46, 0.15), (0.46, 0.78, 0.17), (0.78, 0.84, 0.155), (0.84, 1.2, 0.18), (1.2, 1.28, 0.195)): box(a + d * (z0 + z1) / 2, X_ * w, Y_ * w, d * (z1 - z0) / 2, STONE_)
            for z_, h_, w in ((0.62, 0.115, 0.17), (1.02, 0.13, 0.18)):
                for n_, u in ((X_, Y_), (Y_, X_), (-X_, Y_), (-Y_, X_)): f = a + d * z_ + n_ * w; box(f, u * 0.115, d * h_, n_ * 0.006, M.MOUTH); box(f, (u * 0.075 + d * 0.03), (d * 0.03 - u * 0.012), n_ * 0.014, STONE_); [box(f + (u * 0.06 + d * 0.07) * j, u * 0.035, d * 0.014, n_ * 0.014, STONE_) for j in (1, -1)]
            a, d = V((0.62 * s, 0.1, 2.62)), V((0.85 * s, 0.1, 0.62)).normalized(); cord(m, [a, a + d * 0.3, a + d * 0.55], lambda t: 0.2 - 0.02 * t, M.LEG, 'chest', n=6, sides=8); [m.tg(a + d * 0.5 + V((0, 0.1 * math.cos(q), 0.1 * math.sin(q))), d + V((0, 0.35 * math.cos(q), 0.35 * math.sin(q))), 0.2 + 0.08 * (i % 3), 0.075, M.LEG, 'chest', flat=0.5, rings=3, sides=5) for i, q in enumerate(np.linspace(0, math.tau, 8)[:-1])]; [m.tg(a + d * (0.2 + 0.1 * i), (0.4 * s, 0.7 * (-1) ** i, 0.9), 0.34, 0.03, M.SPIKE, 'chest', rings=5) for i in range(3)]
            # planks split over the forearm, twigs spurring from it
            for i in range(9): q = math.tau * i / 9; c_ = V((1.17 * s, -0.04, 1.5)) + V((0.17 * math.sin(q), 0.17 * math.cos(q), 0)); m.tg(c_, V((0.18 * s + 0.2 * math.sin(q), 0.2 * math.cos(q), 1)), 0.42, 0.075, M.LEG, f'fore.{x}', flat=0.4, rings=4, sides=5)
            [m.tg((1.24 * s, 0.1, 1.3 + 0.14 * i), (0.55 * s, 0.8, 0.5 + 0.2 * i), 0.36, 0.034, M.SPIKE, f'fore.{x}', rings=5) for i in range(3)]
            # the ankles: moss, then a ring of carved stone faces, each with its eyes and a row of teeth
            [mt(V((0.55 * s, 0.0, 0.78 + 0.1 * (i % 2))) + V((math.sin(q), math.cos(q), 0)) * 0.33, V((math.sin(q) * 0.5, math.cos(q) * 0.5, -1)), 0.34, 0.09, f'shin.{x}') for i, q in enumerate(np.linspace(0, math.tau, 15)[:-1])]
            G_ = [v.co for v in m.body.data.vertices if 0.2 < v.co.z < 0.62 and v.co.x * s > 0.05]; c_ = V(((min(q.x for q in G_) + max(q.x for q in G_)) / 2, (min(q.y for q in G_) + max(q.y for q in G_)) / 2, 0.27)); RR = max((V((q.x, q.y, 0)) - V((c_.x, c_.y, 0))).length for q in G_) + 0.1; K.lathe(m.bits, c_, V((0, 0, 1)), [(0, RR - 0.12), (0.0, RR - 0.02), (0.05, RR + 0.005), (0.24, RR), (0.31, RR - 0.04), (0.31, RR - 0.17)], STONE_, f'shin.{x}', sides=10)
            for i in range(5):
                q = math.tau * i / 5; O_, T_ = V((math.sin(q), -math.cos(q), 0)), V((math.cos(q), math.sin(q), 0)); f = c_ + O_ * RR; [m.ball(f + T_ * 0.075 * j + V((0, 0, 0.21)), (0.038, 0.038, 0.03), M.MOUTH, f'shin.{x}', g=0, seg=6, rings=4) for j in (1, -1)]; m.ball(f + V((0, 0, 0.1)), (0.11, 0.11, 0.045) if abs(O_.x) < 0.5 else (0.11, 0.11, 0.045), M.MOUTH, f'shin.{x}', g=0, seg=8, rings=4) if False else None
                [m.tg(f + T_ * 0.045 * j + V((0, 0, 0.13)) + O_ * 0.008, V((0, 0, -1)), 0.075, 0.021, TABARD, f'shin.{x}', rings=2, sides=4, profile=lambda t: 1) for j in (-1.5, -0.5, 0.5, 1.5)]; m.tg(f + V((0, 0, 0.245)) - T_ * 0.12, T_, 0.24, 0.035, STONE_, f'shin.{x}', rings=3, sides=5, profile=lambda t: 1)
        # vines wound over him, a few leaves on each
        S_ = K.surface([m.body])
        for pts in ([(0.34, -3, 2.05), (0.18, -3, 1.85), (-0.1, -3, 1.7), (-0.32, -3, 1.45)], [(-0.3, -3, 2.0), (-0.12, -3, 1.72), (0.12, -3, 1.5), (0.3, -3, 1.3)], [(0.4, 3, 2.5), (0.15, 3, 2.2), (-0.12, 3, 1.95), (-0.34, 3, 1.6)], [(-0.4, 3, 2.45), (-0.1, 3, 2.05), (0.2, 3, 1.75), (0.36, 3, 1.4)]):
            Q = [(S_.ray_cast(V(p), V((0, -math.copysign(1, p[1]), 0)))[0] or V((p[0], 0.4 * math.copysign(1, p[1]), p[2]))) + V((0, 0.02 * math.copysign(1, p[1]), 0)) for p in pts]; cord(m, Q, 0.032, GREEN_, 'chest', n=14, sides=5); [mt(Q[0].lerp(Q[3], t), (math.sin(9 * t), math.copysign(0.8, pts[0][1]), -0.3), 0.17, 0.05, 'chest') for t in (0.15, 0.4, 0.62, 0.9)]
        for s, x in SIDES: Q = [V((1.12 * s, 0, 1.8)) + V((math.sin(q) * 0.17 + 0.05 * q * 0.25 * s, math.cos(q) * 0.17, -0.09 * q)) for q in np.linspace(0, 7, 15)]; cord(m, Q, 0.026, GREEN_, f'fore.{x}', n=28, sides=5)
    def paint(M, m, p):
        n = p.noise(4.0, 3, 6); st = p.strands(17.0, 5, (1, 1, 0.1), 16); bk = mix(rgb(46, 40, 28), rgb(104, 94, 66), 0.35 + 0.65 * st); bk = mix(bk, rgb(156, 146, 110), ss(0.8, 0.96, st) * 0.5); bk = mix(bk, rgb(30, 20, 14), ss(0.1, 0.03, st) * 0.8); bk = mix(bk, rgb(74, 90, 34), ss(0.55, 0.68, n) * 0.55 * ss(-0.2, 0.6, p.up)) * (0.35 + 0.65 * p.occ)
        fc = ss(-0.3, -0.42, p.y) * ss(0.42, 0.32, p.ax) * ss(2.05, 2.25, p.z) * ss(2.98, 2.82, p.z); bk = mix(bk, mix(rgb(34, 24, 20), rgb(84, 62, 48), st) * p.occ, fc * 0.8); soc = np.clip(1.5 * np.exp(-(((p.ax - 0.145) / 0.08) ** 2 + ((p.z - 2.59) / 0.05) ** 2)), 0, 1) * ss(-0.3, -0.42, p.y); bk = mix(bk, rgb(8, 6, 6) * one(p), soc * 0.9)
        wd = mix(rgb(44, 34, 26), rgb(126, 106, 80), p.g) * (0.7 + 0.4 * st) * (0.5 + 0.5 * p.occ); lf = mix(rgb(28, 38, 12), rgb(112, 126, 48), ss(0, 0.9, p.g)) * (0.75 + 0.45 * n) * (0.5 + 0.5 * p.occ); sn = mix(rgb(74, 76, 72), rgb(158, 158, 146), 0.3 + 0.7 * n) * (0.4 + 0.6 * p.occ); gl = np.minimum(np.abs(np.mod(p.z * 6.0 + p.ax * 1.3, 1) - 0.5), np.abs(np.mod(p.x * 7 + p.y * 7, 1) - 0.5)); sn = mix(sn, sn * np.array((0.86, 0.95, 0.84), np.float32), 1.0); sn = mix(sn, rgb(86, 98, 48), ss(0.6, 0.72, n) * 0.5)
        return p.layer(bk, ((M.FUR, lf), (M.SPIKE, wd), (M.LEG, wd), (M.HEAD, mix(rgb(34, 24, 20), rgb(84, 62, 48), st) * p.occ), (M.TOOTH, mix(rgb(150, 122, 82), rgb(208, 186, 142), ss(0, 0.7, p.g)) * (0.7 + 0.35 * st) * (0.5 + 0.5 * p.occ)), (RUST, mix(rgb(56, 44, 30), rgb(112, 92, 62), p.g) * (0.5 + 0.5 * p.occ)), (STONE_, sn), (TABARD, rgb(186, 184, 166) * (0.5 + 0.5 * p.occ)), (GREEN_, mix(rgb(38, 58, 18), rgb(92, 126, 44), 0.4 + 0.6 * n) * (0.5 + 0.5 * p.occ)), (M.MOUTH, rgb(12, 9, 9) * one(p)), (EYE, rgb(150, 128, 62) * one(p))))
    vary('lairbeasts', lambda M: M.tendris(), dress, paint, drop, ('EYE',), 0.4, outfliers.Own)
STONE_, GREEN_ = 104, 105; NAMES.update(STONE_=STONE_, GREEN_=GREEN_)

@stood
def nagmara():      # Mistress Nagmara of the Grim Guzzler, a succubus: black-violet hair, navy corset and briefs edged in gold, flames of red up her thighs over scaled purple shins, great tattered purple wings, a coiled whip
    def drop(M, m): return lambda p, bone, c: p in (M.SHANK, M.WING, M.BONE) or (bone or '').startswith('tail') or p == M.LEATHER and (bone or '').startswith('upperarm') or p == M.HAIR and c.y < m.HC.y - 0.055 * m.hs and c.z < m.HC.z + 0.12 * m.hs or p == M.CLAW and (bone or '').startswith('wing')
    def dress(M, m):
        HP, HD, CH, SP, hp = m.HP, m.HD, m.CH, m.SP, m.hp
        for s, x in SIDES:      # her hair to the middle of her back, a lock before each ear
            m.tg(hp(0.13 * s, -0.03, 0.05), (0.12 * s, -0.12, -1), 0.36, 0.055, M.HAIR, part=m.hair, flat=0.5, rings=7, bend=V((0, 0.1, -1)), bendk=0.4)
            b_ = f'lowerleg.{x}'; o, d, r = m.on(b_, 0.32); m.tg(o + V((0, r * 0.8, 0)), (0, 0.8, 0.8), 0.26, 0.055, M.CLAW, b_, rings=5, bend=V((0, 0.2, 1)), bendk=0.6)      # the spur, the fringe down the back of the shin, the folds over her hooves
            for i in range(12): o, d, r = m.on(b_, 0.5 + 0.045 * i); a = 0.7 * math.sin(i * 2.1); m.tg(o + V((math.sin(a) * r, math.cos(a) * r, 0)), (math.sin(a), math.cos(a) * 1.2, 0.35), 0.13 + 0.03 * (i % 3), 0.02, M.SHANK, b_, flat=0.5, rings=3, sides=4)
            [rings(m, b_, (0.72 + 0.1 * i,), 0.012 + 0.014 * i, 0.075, 0.02, SASH2, 12) for i in range(3)]; f = bh(f'foot.{x}'); K.lathe(m.bits, V((f.x, f.y - 0.05, 0.17)), V((0, 0.12, -1)), [(0, 0.075), (0.02, 0.1), (0.09, 0.125), (0.1, 0.06)], SASH2, f'foot.{x}', sides=12)
            # the wing: an arm to a clawed wrist, long spars, the web between them torn at its hem and holed near the edge
            wb = f'wing.{x}'; a, t = bh(wb), bt(wb); m.tg(a, t - a, (t - a).length, 0.055, M.BONE, wb, sides=7, profile=lambda q: 1 - 0.35 * q); m.tg(t - V((0, 0, 0.03)), (0.25 * s, -0.15, 1), 0.3, 0.05, M.CLAW, wb, rings=6, bend=V((s, 0.2, 0.2)), bendk=0.9); m.tg(t, (-0.5 * s, -0.4, 0.6), 0.13, 0.03, M.CLAW, wb, rings=4)
            T = [t + V((q[0] * s, q[1], q[2])) for q in ((0.98, 0.1, 0.02), (0.92, 0.12, -0.46), (0.62, 0.1, -0.86), (0.24, 0.05, -0.98))]; root = a + V((0.02 * s, 0.03, -0.3)); [(cord(m, [t, t.lerp(q, 0.5) + V((0, 0, 0.05)), q], lambda k: 0.03 * (1 - 0.8 * k), M.BONE, wb, n=8, sides=5), m.tg(q, q - t, 0.09, 0.02, M.CLAW, wb, rings=3, sides=5)) for q in T]; R = np.random.RandomState(3)
            E = [t] + T + [root]; nu, nv = 5, 7
            for k in range(1, 5):
                A, B = E[k], E[k + 1]; G = {}
                for i in range(nu + 1):
                    for j in range(nv + 1): u, v = i / nu, j / nv; h = A.lerp(B, u); v2 = v * (1 - 0.24 * math.sin(math.pi * u) - (0.05 * R.rand() + 0.06 * (i % 2) if 0 < i < nu else 0)); G[i, j] = t.lerp(h, v2) + V((0, 0.025 * math.sin(math.pi * u) * v, 0.05 * (1 - (2 * u - 1) ** 2) * 0.0 + 0.2 * v * (1 - v) * 0.25))
                hole = ({(1, 5), (3, 6)}, {(2, 5)}, {(3, 5), (1, 6)}, {(2, 6)})[k - 1]; ids = {q: i for i, q in enumerate(G)}; n0 = len(ids); fs = [(ids[i, j], ids[i + 1, j], ids[i + 1, j + 1], ids[i, j + 1]) for i in range(nu) for j in range(nv) if (i, j) not in hole]; m.bits.add([q for q in G.values()] + [q + V((0, 0.012, 0)) for q in G.values()], fs + [tuple(n0 + z for z in f_[::-1]) for f_ in fs], M.WING, [j / nv for i, j in G] * 2, wb)
        [m.tg(hp(0.032 * (i - 3.5), 0.12 - 0.008 * abs(i - 3.5), 0.08), (0.05 * (i - 3.5), 0.45, -1), 0.72 - 0.03 * abs(i - 3.5), 0.062, M.HAIR, part=m.hair, flat=0.5, rings=9, bend=V((0, -0.15, -1)), bendk=0.5) for i in range(8)]
        P = [HP + V((x_, y_, (z_ - 1) * HP.z)) for x_, y_, z_ in ((0, 0.1, 1.04), (0.05, 0.35, 0.85), (0.12, 0.5, 0.45), (0.2, 0.75, 0.16), (0.3, 1.1, 0.14))]; Q = [M.curve_(P, i / 19) for i in range(20)]; M.pipe(m, Q, lambda t: 0.045 * (1 - 0.7 * t), M.SHANK, [f'tail_{i}' for i in range(4)], sides=7)
        for i in range(10, 20): d = (Q[i] - Q[i - 1]).normalized(); w_ = d.cross(V((0, 0, 1))).normalized(); u_ = w_.cross(d); [m.tg(Q[i], d * 0.75 + (w_ * math.cos(a) + u_ * math.sin(a)) * 0.8, 0.15, 0.016, M.SHANK, f'tail_{min(3, i // 5)}', flat=0.5, rings=3, sides=4) for a in ((0.3, 2.8, 1.6) if i % 2 else (0.9, 2.2, -0.2))]
        for z, x0 in ((SP.z + 0.07, 0.0), (CH.z + 0.02, 0.0)): N.girdle(m.bits, m.btree, z, -0.004, 0.02, 0.016, M.TRIM, 'spine' if z < CH.z - 0.05 else 'chest', far=0.45)
        [cord(m, [(m.at(a * s, z)[0] or HP) + m.at(a * s, z)[1] * 0.012 for a, z in ((0.05, HP.z - 0.05), (0.5, HP.z + 0.0), (1.1, HP.z + 0.06), (1.6, HP.z + 0.075))], 0.012, M.TRIM, 'hips', n=9, sides=5) for s in (1, -1)]
    def paint(M, m, b):
        HP, SP, CH = m.HP, m.SP, m.CH; sk = C3(b, ((104, 50, 76), (190, 122, 138), (228, 170, 178)), 5.0); nv_ = C3(b, ((8, 16, 34), (24, 52, 82), (54, 98, 128)), 5.0); gd = MT(b, (96, 60, 30), (206, 156, 96)); cor = mix(nv_, gd, np.clip(ss(0.014, 0.006, np.abs(np.abs(b.x) - 0.06 - 0.35 * np.abs(b.z - SP.z - 0.14))) * (b.z > SP.z + 0.05), 0, 1) * ss(0.0, 0.3, np.abs(b.front)) * 0.9); body = np.where((b.z > SP.z + 0.05) & (b.z < CH.z + 0.1) & (b.ax < 0.34), cor, sk); body = np.where((b.z < HP.z + 0.085) & (b.ax < 0.4) , nv_, body); mk = ss(0.1, 0.25, np.sin(b.ax * 70 + 3 * np.sin(b.y * 30 + b.z * 22))) * line(b.ax - bh('upperarm.l').x - 0.17, 0.045, 0.02); body = mix(body, rgb(168, 26, 40) * b.occ, mk * 0.85)
        cut = HP.z - 0.03 - 0.0 * b.ax + 0.28 * (b.ax - 0.1); fl = b.z - (HP.z - 0.26 + 0.09 * np.sin(np.arctan2(b.x - np.sign(b.x) * 0.15, b.y) * 3 + 1.0)); scale = ss(0.15, 0.5, np.abs(np.sin(b.z * 62 + 1.57 * (np.sin(np.arctan2(b.ax - 0.15, b.y) * 12) > 0)))) ; pur = C3(b, ((24, 8, 34), (70, 28, 78), (118, 62, 118)), 6.0) * (0.72 + 0.4 * scale); red = C3(b, ((70, 8, 24), (150, 24, 46), (196, 58, 70)), 5.0); lg = np.where(fl > 0, sk, mix(red, pur, ss(HP.z - 0.42, HP.z - 0.72, b.z))); lg = np.where(b.z > cut, nv_, lg); lg = mix(lg, C3(b, ((10, 14, 40), (36, 44, 92), (72, 86, 140))), ss(0.3, 0.16, b.z))
        fold = C3(b, ((12, 12, 40), (42, 38, 96), (82, 80, 146)), 5.0); hz = b.z > m.HC.z; wing_ = mix(C3(b, ((30, 8, 52), (86, 28, 126), (138, 68, 176)), 4.0), rgb(24, 8, 40) * one(b), 0.55 * ss(0.62, 0.45, b.noise(5.0, 2, 3)) + 0.35 * ss(0.3, 0.0, b.g)); clw = mix(b.horn(rgb(22, 26, 56), rgb(40, 50, 96), rgb(20, 22, 40)), b.horn(rgb(54, 20, 62), rgb(98, 50, 108), rgb(34, 18, 46)), hz & (b.ax < 0.3) & (b.y < m.HC.y + 0.2))
        return b.layer(body, ((LEGS, lg), (HEAD, M.facepaint(b, m, sk, rgb(60, 24, 60), rgb(120, 24, 60))), (M.HAIR, HR3(b, ((12, 8, 20), (36, 26, 52), (84, 70, 110)))), (M.LEATHER, np.where((b.z < m.HP.z + 0.1) & (b.ax > 0.4) | (b.ax > 0.82), C3(b, ((18, 8, 20), (50, 28, 48), (88, 58, 80))), nv_)), (M.TRIM, gd), (M.SHANK, pur), (SASH2, fold), (M.WING, lift(b, wing_, 0.8)), (M.BONE, C3(b, ((40, 8, 36), (104, 28, 72), (156, 70, 112)))), (M.CLAW, clw), (EYE, rgb(90, 250, 236) * one(b))))
    vary('oldwilds', lambda M: M.succubus(), dress, paint, drop, ('EYE',), 0.7)

if __name__ == '__main__':
    import dungeonmen
    for f in GOBLINS if sys.argv[-1] == 'goblins' else sys.argv[-1].split(','): dungeonmen.FORM = f; FORMS[f]()
