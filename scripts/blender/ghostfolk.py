# The dead of WoW's towns and keeps who had been drawn as banshees (Steve, 2026-12-30: "Cursed marines should look like human soliders but
# made translucent"; and "Yes, all of them" to the rest): Shadowfang Keep's servants and guards, Stratholme's citizens, Deadwind Pass's
# residents, Silithus's Sentinel and the Wetlands' drowned sailor, each a player's figure in his own WoW outfit. Which are drawn
# see-through: `ghost` in models.ts. Their hair and beards are WoW's own styles (BARBERED, src/ui/mobHair.ts), so they're made bald here.
# What each must show, part by part, from its large picture: scripts/wow-maps/looks.txt.
#
#   HEROES=<models branch>/mobs python scripts/blender/ghostfolk.py - <out dir> <form,...|all>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import campfolk as F
from campfolk import *
from campfolk import FORMS as _F
_F.clear(); FORMS = _F
FEATHERS, REDL_, GEM2, BEARDG = 90, 91, 92, 93; NAMES.update(FEATHERS=FEATHERS, REDL_=REDL_, GEM2=GEM2, BEARDG=BEARDG); CLOTH2_ = 94; NAMES.update(CLOTH2_=CLOTH2_)
SILVER, BRASSY = shine(196, 200, 210), shine(222, 176, 70)


# ---- Painted cloth: b.z is up, b.ax out from the middle, b.y < 0 the front ----
def band(b, z, w, soft=0.006): return ss(w + soft, w, np.abs(b.z - z))
def shin(b, t): return bh('lowerleg.l').z * (1 - t) + 0.02      # t of the way down it
def thigh(b, t): return bh('upperleg.l').z + (bh('lowerleg.l').z - bh('upperleg.l').z) * t
def seams(b, o, k=0.82): return o * (1 - (1 - k) * ss(0.02, 0.004, np.abs(np.sin(b.z * 21 + 2.2 * np.sin(b.x * 9))) * 0.1))      # soft creases across worn cloth
def worn(cl, dark, k=0.45): return lambda b: mix(cloth(b, cl), cloth(b, dark), k * ss(0.1, 0.9, 0.5 + 0.5 * np.sin(b.z * 17 + 2.6 * np.sin(b.x * 13 + b.y * 7))))
def waistcoat(cl, shirt, gap=0.03, v=0.55, edge=None, below=None, skin=False, v0=0.03, stitch=None):      # open down the front this wide, wider to the neck; its edges stitched, darker at the side seams; `skin`: bare in the opening above the shirt
    def fn(b):
        t = b.z - b.man.CH.z; op = gap + v * np.clip(t - v0, 0, 0.2); f = b.y < 0; sh = shirt(b) if callable(shirt) else cloth(b, shirt); inn = np.where(t > v0 + 0.07, flesh(b), sh) if skin else sh
        o = cloth(b, cl); o = o * (1 - 0.3 * ss(0.018, 0.004, np.abs(b.ax - 0.17)) * f); e = ss(0.012, 0.006, np.abs(b.ax - op - 0.012)) * f; o = mix(o, cloth(b, edge), e) if edge else o * (1 + 0.45 * e)
        if stitch: o = mix(o, cloth(b, stitch), ss(0.006, 0.002, np.abs(b.ax - op - 0.035)) * f * (np.sin(b.z * 160) > 0))
        o = np.where((b.ax < op) & f, inn * (1 - 0.45 * ss(op - 0.03, op, b.ax)), o); return o if below is None else np.where(b.z < b.man.SP.z + 0.06, below(b) if callable(below) else cloth(b, below), o)
    return fn
def trousers(cl, bands=(), knee=None, low=None, zlow=None):      # bands: (how far down the thigh, half its height, colour); knee: a patch; low: another colour under `zlow`
    def fn(b):
        o = np.clip((cl(b) if callable(cl) else cloth(b, cl)) * 1.4, 0, 1); o = o * (1 - 0.25 * ss(0.012, 0.004, np.abs(b.ax - 0.135)) * (b.y < 0) * (b.z > bh('lowerleg.l').z))
        for t, w, c_ in bands: z = thigh(b, t); o = mix(o * (1 - 0.4 * band(b, z - 0.006, w + 0.012)), cloth(b, c_), band(b, z, w))
        if knee: d = np.hypot((b.ax - bh('lowerleg.l').x) * 0.95, b.z - bh('lowerleg.l').z - 0.01); o = mix(o, cloth(b, knee), ss(0.085, 0.078, d) * (b.y < 0)) * (1 - 0.45 * ss(0.012, 0.004, np.abs(d - 0.083)) * (b.y < 0))
        return o if low is None else np.where(b.z < zlow(b), cloth(b, low), o)
    return fn
def sleeve(cl, to_=0.0, hem_=None, low=None):      # to the elbow, or so far short of it or past it, turned up in a band
    def fn(b): e = bh('lowerarm.l').x + to_; o = cloth(b, cl); o = o if hem_ is None else mix(o, cloth(b, hem_), ss(0.05, 0.044, e - b.ax)); o = o * (1 - 0.35 * ss(0.01, 0.003, np.abs(e - 0.05 - b.ax))); return np.where(b.ax < e, o, flesh(b) if low is None else low(b))
    return fn
def mitts(cl): return lambda b: np.where(b.ax < abs(bh('hand.l').x) + 0.075, cloth(b, cl), flesh(b))      # gloves without fingers
def panels_(side, mid, w=0.1, seam=None): return lambda b: (lambda k: mix(mix(cloth(b, side), cloth(b, mid), ss(0.008, 0.0, b.ax - k)), cloth(b, seam or mid) * 0.5, ss(0.012, 0.004, np.abs(b.ax - k))))(w * (0.75 + 0.5 * np.clip((b.man.HP.z - b.z) / 0.5, 0, 1.2)))      # a long skirt, its middle another cloth


# ---- Cut and sewn: what stands off the body ----
def girt(m, pid, frame, dz=0.1, h=0.1, w=0.085, plate=None, holes=None, tail=False):      # a broad belt, a square buckle in its frame, holes punched along it
    m.belt(dz, h, pid, th=0.045); z = m.HP.z + dz + h * 0.5; f = m.front(0, z) or m.HP; y = f.y - 0.05; k = h * 0.62; q = lambda a, c_: [(-a, z - c_), (a, z - c_), (a, z + c_), (-a, z + c_)]
    slab(m, q(w, k), y - 0.022, y + 0.03, frame, 'hips', 0.95); slab(m, q(w * 0.64, k * 0.55), y - 0.03, y, plate or pid, 'hips', 0.35); slab(m, [(-0.008, z - k * 0.55), (0.008, z - k * 0.55), (0.008, z + k * 0.55), (-0.008, z + k * 0.55)], y - 0.036, y, frame, 'hips', 0.8)
    if holes: [m.ball(p + n * 0.045, (0.013, 0.013, 0.013), holes, 'hips', g=0.9, seg=6, rings=4) for a in (-1.25, -0.95, -0.65, -0.42, 0.42, 0.65, 0.95, 1.25) for u in (1, -1) for p, n in (m.at(a, z + 0.022 * u),) if p]
    for s in (1, -1): p, n = m.at(0.55 * s, z); p and slab(m, [(p.x - 0.014, z - h * 0.6), (p.x + 0.014, z - h * 0.6), (p.x + 0.014, z + h * 0.6), (p.x - 0.014, z + h * 0.6)], p.y - 0.05, p.y, plate or pid, 'hips', 0.7)      # its loops
def hooks(m, pid, x=0.045, zs=(0.09, 0.0, -0.09), r=0.013, bar=None):      # pairs of clasps down the breast, each two small hooks and an eye
    for t in zs:
        for s in (1, -1): p = (m.front(x * s, m.CH.z + t) or m.CH) + V((0, -0.022, 0)); m.ball(p, (r * 1.25, r * 0.7, r), pid, 'chest', g=1, seg=7, rings=5); [m.tg(p, (0.8 * s, 0, u), 0.034, 0.011, pid, 'chest', rings=3, sides=5) for u in (0.7, -0.7)]
        bar and cord(m, [(m.front(x * a, m.CH.z + t) or m.CH) + V((0, -0.022, 0)) for a in (-1, 0, 1)], 0.006, bar, 'chest', n=5, sides=4)
def lacing(m, pid, x=0.05, z0=0.06, z1=-0.12, n=4, r=0.0075):      # crossed cords drawn through eyelets
    zs = np.linspace(z0, z1, n); P = lambda s, z: (m.front(x * s, m.CH.z + z) or m.CH) + V((0, -0.024, 0)); [cord(m, [P(-s, a), P(0, (a + b) / 2) + V((0, -0.008, 0)), P(s, b)], r, pid, 'chest', n=6, sides=5) for a, b in zip(zs, zs[1:]) for s in (1, -1)]; [m.ball(P(s, z), (0.011, 0.008, 0.011), pid, 'chest', g=1, seg=6, rings=4) for z in zs for s in (1, -1)]
def lapels(m, pid, w=0.075, z=0.13, x=0.07):      # his collar turned back in two points
    for s in (1, -1): a = m.HD + V((0.09 * s, 0.03, -0.055)); [slab_tri(m, a, (m.front((x + w) * s, m.CH.z + z - 0.02) or m.CH) + V((0, -0.03, 0)), (m.front(x * 0.55 * s, m.CH.z + z - 0.05) or m.CH) + V((0, -0.028, 0)), pid)]
def slab_tri(m, a, b, d, pid, bone='chest', th=0.016):
    n = (b - a).cross(d - a).normalized(); n = n if n.y < 0 else -n; vs = [q + n * k for k in (th, -th * 0.2) for q in (a, b, d)]; m.bits.add(vs, [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)], pid, 0.75, bone)
def hems(m, pid, t=0.78, out=0.012, h=0.16, bone='upperarm'): [m.cuff(f'{bone}.{x}', t - h, t, out, out + 0.01, pid, th=0.022, sides=13) for s, x in SIDES]
def puffs(m, pid, rim, w=0.07, t0=0.0, t1=0.9, trims=(0.93,), up=True):      # full sleeves, gathered into a cuff
    for s, x in SIDES: up and m.cuff(f'upperarm.{x}', 0.3, 0.78, 0.018, 0.038, pid, th=0.03, sides=13); m.ball(bh(f'lowerarm.{x}'), (0.165, 0.158, 0.153), pid, f'lowerarm.{x}', g=0.4, seg=12, rings=8); m.cuff(f'lowerarm.{x}', t0 + 0.2, (t0 + t1) * 0.62, 0.055, w, pid, th=0.03, sides=14); m.cuff(f'lowerarm.{x}', (t0 + t1) * 0.6, t1, w, 0.028, pid, th=0.03, sides=14); rings(m, f'lowerarm.{x}', trims, 0.03, 0.055, 0.022, rim, 13)
def flares(m, pid, rim, bands=None, w=0.12):      # bell sleeves, widest at the wrist, bound at the mouth
    for s, x in SIDES: m.ball(bh(f'lowerarm.{x}'), (0.122, 0.12, 0.116), pid, f'lowerarm.{x}', g=0.4, seg=12, rings=8); m.cuff(f'lowerarm.{x}', 0.14, 0.9, 0.03, w, pid, th=0.028, sides=14); rings(m, f'lowerarm.{x}', (0.88,), w - 0.006, 0.04, 0.026, rim, 14); bands and rings(m, f'lowerarm.{x}', (0.6, 0.72), w * 0.72, 0.03, 0.02, bands, 14)
def topboots(m, pid, cuff, top=0.66, k=1.0, foot=None, seam=None, c1=0.5, out=0.06, rim=None):      # boots with a deep cuff turned down
    boots(m, foot or pid, pid, top, 0.03, seam or pid); [m.cuff(f'lowerleg.{x}', c1 - 0.26, c1, out * k, (out + 0.018) * k, cuff, th=0.032, sides=14) for s, x in SIDES]; rim and [rings(m, f'lowerleg.{x}', (c1 - 0.24,), out * k + 0.004, 0.026, 0.018, rim, 14) for s, x in SIDES]
def longskirt(m, pid=CLOTH, r0=0.225, r1=0.33, z1=0.135, folds=9, wave=0.035): m.skirt(m.HP.z + 0.13, z1, r0, r1, pid, wave=wave, folds=folds, legs=0.8, rows=8, n=32)
def dressed(trunk, legs, waist=0.13, sole=None):      # laid over the whole body: his coat round his flanks too, and his trousers up to the belt
    def fn(b, m, o):
        z = m.HP.z + waist; t = trunk(b) if callable(trunk) else cloth(b, trunk); l = legs(b) if callable(legs) else cloth(b, legs)
        o = np.where((b.z < bh('upperarm.l').z - 0.1) & (b.ax < abs(bh('hand.l').x) - 0.05), t, o); o = np.where(b.z < z, l, o); return np.where(b.z < 0.17, cloth(b, sole), o) if sole else o
    return fn
def flat(m):      # the pouches the Mage's figure wears at her belly, pressed flat: a townswoman has none
    me = m.body.data; lo, hi = m.HP.z + 0.06, m.CH.z - 0.08; near = [[] for _ in me.vertices]; [(near[a].append(b), near[b].append(a)) for a, b in (e.vertices for e in me.edges)]
    at = [v for v in me.vertices if lo < v.co.z < hi and abs(v.co.x) < 0.28 and v.co.y < 0.02]
    for _ in range(14):
        for v in at:
            if abs(v.co.x) < 0.255 and v.co.y < 0: v.co.y = max(v.co.y, -0.245 * (1 - (v.co.x / 0.262) ** 2) ** 0.5)
        new = [sum((me.vertices[n].co for n in near[v.index]), V((0, 0, 0))) / len(near[v.index]) for v in at]
        for v, q in zip(at, new): v.co = v.co.lerp(q, 0.6)
    me.update(); m.btree = K.surface([m.body])
def bust(m, pid, w=0.082): flat(m); [m.ball((m.front(0.062 * s, m.CH.z - 0.03) or m.CH) + V((0, 0.036, 0)), (0.115, 0.064, 0.085), pid, 'chest', g=0.75, seg=16, rings=9) for s in (1, -1)]
def cleaver(m, k=1.0):      # a butcher's: a deep square blade on a short riveted haft
    hl = N.slot('r'); N.haft(m.bits, hl, -0.12, 0.1, 0.024, WOOD, 'hand.r'); [m.ball(hl(0, y, 0.02), 0.01, METAL, 'hand.r', g=1, seg=5, rings=3) for y in (-0.06, 0.04)]; m.blade(hl, [(-0.03, 0.03, 0.09), (-0.05, 0.16 * k, 0.15), (-0.06, 0.2 * k, 0.24), (-0.062, 0.2 * k, 0.48 * k), (-0.05, 0.17 * k, 0.52 * k)], METAL, th=0.022); m.ball(hl(-0.02, 0.45 * k, 0), (0.018, 0.018, 0.02), STRAP, 'hand.r', g=0.1); return hl


def shod(lg, sole): return lg if sole is None else lambda b: np.where(b.z < 0.17, cloth(b, sole), lg(b) if callable(lg) else cloth(b, lg))
GHOST = lambda n, race, fig, wear, sl, tr, lg, hd, **q: man(n, race, fig, wear, (sl, tr, shod(lg, q.get('SOLE')), hd), last=q.pop('last', None) or dressed(tr, lg, q.pop('waist', 0.13), q.get('SOLE')), without=('Beard',), bare=True, **q)

# ---- Shadowfang Keep ----
BLUEGREY, CHARCOAL, OLIVE = c(126, 164, 172), c(66, 62, 68), c(122, 116, 70)
def _(m):      # Haunted Servitor: a waistcoat hooked over a pale blue shirt, a great square buckle, olive trousers banded at the thigh, green cuffs to his boots
    lapels(m, VEST); hooks(m, METAL, 0.075, r=0.017); hems(m, SASH, 0.86, 0.014, 0.12); girt(m, STRAP, METAL, 0.1, 0.11, 0.1, FIN); topboots(m, SOLE, CUFF, seam=LEATHER); hems(m, CHAIN_, 1.02, 0.008, 0.2, 'lowerarm'); cleaver(m)
GHOST('servitor', 'human', 'knight', _, sleeve(BLUEGREY, -0.02, c(150, 188, 194)), waistcoat(CHARCOAL, BLUEGREY, 0.04, 0.35, stitch=c(110, 106, 112)), trousers(worn(OLIVE, c(96, 92, 56)), ((0.8, 0.024, c(106, 66, 36)),), c(140, 130, 92)), mitts(c(74, 88, 94)), bald=True, hairs=(74, 48, 34), VEST=CHARCOAL, SASH=c(150, 188, 194), STRAP=c(58, 44, 42), FIN=c(70, 66, 92), CHAIN_=c(60, 74, 80), CUFF=c(38, 92, 44), SOLE=c(148, 92, 36), LEATHER=c(104, 62, 26), METAL=SILVER, WOOD=c(92, 60, 36))

def _(m):      # Haunted Servitor, a woman: the waistcoat laced, a skirt to the ground with a dark middle between green sides
    bust(m, VEST); lapels(m, FIN, 0.05, 0.13, 0.055); lacing(m, METAL, 0.045, 0.02, -0.12, 4); hems(m, SASH, 0.84, 0.01, 0.13); longskirt(m); girt(m, STRAP, METAL, 0.13, 0.08, 0.075, SASH); hems(m, CHAIN_, 1.02, 0.006, 0.2, 'lowerarm'); shoes(m, SOLE, 0.9); cleaver(m, 0.9)
WC1 = waistcoat(CHARCOAL, BLUEGREY, 0.035, 0.4, skin=True)
GHOST('servitress', 'human', 'mage', _, sleeve(BLUEGREY, -0.04, c(150, 188, 194)), WC1, CHARCOAL, mitts(c(74, 88, 94)), hairs=(96, 38, 40), CLOTH=panels_(c(44, 82, 66), c(74, 66, 66), 0.12), VEST=WC1, FIN=CHARCOAL, SASH=c(150, 188, 194), STRAP=c(64, 40, 38), CHAIN_=c(60, 74, 80), SOLE=c(120, 78, 40), METAL=SILVER, WOOD=c(92, 60, 36))


STEELY, NAVY = shine(150, 154, 160), c(52, 56, 120)
def plated(b):      # polished steel with the breast, ribs and joins drawn in it, a dark blue strap at each join
    t = b.z - b.man.CH.z; o = cloth(b, STEELY); ln = lambda d, w: ss(w, w * 0.3, np.abs(d)); f = b.y < 0
    o = o * (1 - 0.45 * np.clip(ln(b.ax, 0.009) * f * (t < 0.1) * (t > -0.1) + ln(t + 0.16 - 0.05 * np.cos(b.ax * 16), 0.012) * f, 0, 1)); o = mix(o, cloth(b, NAVY), ln(t + 0.075 - 0.25 * np.clip(b.ax - 0.03, 0, 0.12), 0.016) * f); return mix(o, cloth(b, NAVY), ln(b.ax - 0.185 - 0.03 * np.cos(t * 14), 0.016) * (t > -0.2))
def cuisses(b): d = bh('lowerleg.l').z; o = cloth(b, STEELY) * (1 - 0.35 * ss(0.012, 0.004, np.abs(b.ax - 0.13)) * (b.y < 0)); o = mix(o, cloth(b, NAVY), ss(0.02, 0.014, np.abs(b.z - thigh(b, 0.72)))); o = mix(o, cloth(b, NAVY), ss(0.018, 0.01, np.abs(b.z - thigh(b, 0.0) + 0.0 - 0.9 * (b.ax - 0.05))) * (b.y < 0) * (b.ax < 0.2)); return o * (1 - 0.5 * ss(0.014, 0.004, np.abs(b.z - d + 0.12 - 0.5 * np.abs(b.ax - bh('lowerleg.l').x))) * (b.y < 0))
def steel_suit(m):      # the full plate both the guard and his officer wear
    z0 = m.HP.z + 0.155; m.belt(0.11, 0.09, SASH, th=0.045)
    for a in np.linspace(0, math.tau, 13)[:-1]:      # his belt of steel roundels, the three greatest before
        p, q = m.at(a, z0); g = min(a, math.tau - a); r = 0.054 if g < 0.1 else 0.043 if g < 0.6 else 0.034
        if p: m.ball(p + q * 0.04, (max(r * 1.3 * abs(q.y), 0.018), max(r * 1.3 * abs(q.x), 0.018), r), METAL, 'hips', g=0.95); ring(m.bits, p + q * 0.052, q, r * 0.72, 0.012, 0.01, LEATHER, 'hips', sides=12)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); m.ball(u + V((0.05 * s, 0, 0.02)), (0.135, 0.15, 0.125), METAL, f'upperarm.{x}', g=0.7, seg=14, rings=9); m.cuff(f'upperarm.{x}', 0.42, 0.88, 0.02, 0.024, METAL, th=0.026, sides=13); hems(m, SASH, 1.0, 0.02, 0.1)
        m.cuff(f'upperleg.{x}', 0.15, 0.78, 0.022, 0.02, METAL, th=0.026, sides=13); rings(m, f'upperleg.{x}', (0.76,), 0.022, 0.05, 0.02, SASH, 13)
        k = bh(f'lowerleg.{x}'); slab(m, [(k.x + a * s, k.z + z) for a, z in ((-0.085, 0.07), (0.085, 0.07), (0.075, -0.03), (0.0, -0.13), (-0.075, -0.03))][::s], k.y - 0.17, k.y - 0.09, METAL, f'lowerleg.{x}', 0.95); m.ball(k + V((0, -0.165, 0.025)), (0.05, 0.03, 0.04), METAL, f'lowerleg.{x}', g=1)      # knees drawn to a point below
        m.cuff(f'lowerleg.{x}', 0.35, 0.92, 0.03, 0.02, METAL, th=0.028, sides=13)
def _(m):      # Wailing Guardsman: plate from neck to ankle, joined in navy, brass-banded bracers, a one-bladed glaive
    steel_suit(m); collar(m, CHAIN_, 0.13, 0.08, 0.0); [m.ball(m.HD + V((0.145 * math.sin(a), 0.03 - 0.145 * math.cos(a), -0.055 + 0.02 * math.cos(a))), (0.012, 0.012, 0.012), METAL, 'chest', g=1, seg=6, rings=4) for a in np.linspace(-2.2, 2.2, 13)]
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.24, 0.86, 0.062, 0.03, TRIM, th=0.03, sides=13); rings(m, f'lowerarm.{x}', (0.52, 0.86), 0.05, 0.03, 0.016, STRAP, 13); [m.ball(c_ + n * (r + 0.066), (0.02,) * 3, BONE, f'lowerarm.{x}', g=1, seg=6, rings=4) for t in (0.38, 0.68) for c_, d, r in (m.on(f'lowerarm.{x}', t),) for a in (-0.9, 0, 0.9) for n in (V((0, -math.cos(a), math.sin(a))),)]; hems(m, SASH, 1.02, 0.008, 0.26, 'lowerarm')
    shoes(m, SOLE, 1.02); hl = m.staff(-0.62, 0.78, 0.027, WOOD); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.034, 0.05, 0.02, METAL, 'hand.r', sides=9) for y in (-0.6, 0.5, 0.74)]; m.blade(hl, [(-0.03, 0.05, 0.52), (-0.035, 0.12, 0.62), (-0.03, 0.17, 0.78), (0.0, 0.19, 0.95), (0.06, 0.18, 1.1), (0.13, 0.15, 1.2)], METAL, th=0.026); m.blade(hl, [(-0.14, -0.03, 0.7), (-0.12, -0.03, 0.74), (-0.05, -0.03, 0.82)], METAL, th=0.022)
GHOST('guardsman', 'human', 'knight', _, STEELY, plated, cuisses, mitts(c(58, 70, 130)), waist=0.1, hairs=(110, 108, 112), skin=(128, 84, 58), VEST=plated, SASH=NAVY, CHAIN_=c(38, 36, 44), METAL=STEELY, BONE=c(236, 226, 196), TRIM=shine(214, 180, 104), STRAP=c(120, 80, 42), LEATHER=c(96, 98, 106), SOLE=c(36, 34, 42), WOOD=c(82, 58, 40))

def _(m):      # Tormented Officer: the same plate under a shut helm with a slit like a T, flared gauntlets, a falchion and a battered little shield
    R = 0.2; foot = m.hp(0, 0.0, -0.2); skin = lambda x, z, e=0.0: V((foot.x + x, foot.y - (max(0.0, R * R - x * x)) ** 0.5 - e, m.hp(0, 0, z).z))
    lathe(m, foot, (0, 0.0, 1), [(0, 0.0), (0, 0.15), (0.06, 0.185), (0.15, R), (0.26, R), (0.34, 0.178), (0.4, 0.125), (0.435, 0.06), (0.445, 0.0)], METAL, 'head', 22)
    [m.ball(skin(0.024 * i, 0.028 + 0.003 * abs(i), -0.014), (0.036, 0.024, 0.024), STRAP, 'head', g=0.05) for i in (-4, -2, 0, 2, 4)]; m.ball(skin(0, -0.09, -0.014), (0.02, 0.026, 0.11), STRAP, 'head', g=0.05)      # the slit
    for s in (1, -1): cord(m, [skin(x * s, z, 0.0) for x, z in ((0.0, 0.055), (0.07, 0.062), (0.128, 0.052), (0.13, 0.012), (0.06, 0.002), (0.028, -0.03), (0.026, -0.19))], 0.01, TRIM, 'head', n=21, sides=5); m.ball(skin(0.058 * s, 0.028, 0.004), (0.022, 0.008, 0.009), GLOW, 'head', g=1); [m.ball(skin(0.09 * s, z, 0.0), (0.009, 0.008, 0.009), LEATHER, 'head', g=0.3) for z in (-0.06, -0.1, -0.14)]
    cord(m, [m.hp(0, y, z) for y, z in ((-0.185, 0.09), (-0.13, 0.19), (0, 0.245), (0.13, 0.19), (0.19, 0.06))], 0.016, TRIM, 'head', n=15, sides=6)      # a ridge over its crown
    steel_suit(m); collar(m, SASH, 0.13, 0.07, 0.0)
    for s, x in SIDES: m.cuff(f'lowerarm.{x}', 0.22, 0.92, 0.095, 0.03, METAL, th=0.03, sides=13); rings(m, f'lowerarm.{x}', (0.24,), 0.092, 0.055, 0.022, SASH, 13); [m.ball(c_ + n * (r + 0.085 - 0.09 * (t - 0.36)), (0.015,) * 3, LEATHER, f'lowerarm.{x}', g=1, seg=6, rings=4) for t in (0.42, 0.7) for c_, d, r in (m.on(f'lowerarm.{x}', t),) for a in (-0.8, 0.8) for n in (V((0, -math.cos(a), math.sin(a))),)]; m.cuff(f'lowerleg.{x}', 0.34, 0.66, 0.066, 0.04, METAL, th=0.03, sides=13); rings(m, f'lowerleg.{x}', (0.36,), 0.064, 0.05, 0.022, SASH, 13)
    shoes(m, METAL, 1.05); hl = N.slot('r'); N.haft(m.bits, hl, -0.13, 0.08, 0.022, WOOD, 'hand.r'); m.ball(hl(0, -0.15, 0), 0.032, BONE, 'hand.r', g=0.9); m.blade(hl, [(-0.1, 0.12, 0.08), (-0.08, 0.1, 0.12)], BONE, th=0.034); m.blade(hl, [(-0.035, 0.04, 0.12), (-0.035, 0.05, 0.35), (-0.03, 0.075, 0.6), (-0.01, 0.1, 0.78), (0.06, 0.1, 0.9)], METAL, th=0.022)
    P = [(0.2 * math.cos(a) * k, 0.2 * math.sin(a) * k) for a, k in zip(np.linspace(0, math.tau, 15)[:-1], (1, 1, 1, 0.93, 1, 1, 1, 0.8, 1, 1, 1, 0.95, 1, 1))]; shield(m, P, FIN, METAL)
GHOST('tormentedofficer', 'human', 'knight', _, STEELY, plated, cuisses, lambda b: mix(cloth(b, c(34, 34, 40)), cloth(b, c(92, 94, 104)), ss(0.2, 0.8, np.sin(b.x * 190) * np.sin(b.y * 190))), waist=0.1, bald=True, tuck=0.72, glow=(GLOW,), VEST=plated, SASH=NAVY, METAL=STEELY, TRIM=shine(160, 164, 172), LEATHER=c(96, 98, 106), STRAP=c(48, 34, 28), BONE=shine(170, 140, 84), FIN=lambda b: mix(cloth(b, STEELY) * 0.75, cloth(b, c(110, 74, 48)), ss(0.25, 0.7, np.sin(b.x * 23 + 2 * np.sin(b.z * 19)))), WOOD=c(70, 48, 34), GLOW=((150, 160, 170), (210, 225, 235), (245, 250, 255)))


# ---- Stratholme's living side ----
def _(m):      # Spectral Citizen, 10483: a caped olive coat faced in orange, gathered sleeves, a white neckcloth, a studded belt
    zc = m.CH.z + 0.035; [m.tg(p + q * 0.012 + V((0, 0, 0.02)), (q.x * 0.35, q.y * 0.35, -1), 0.085, 0.085, GEM, 'chest', flat=0.3, rings=4) for a in np.linspace(0.35, math.tau - 0.35, 14) for p, q in (m.at(a, zc),) if p]; [m.tg(bh(f'upperarm.{x}') + V((0.1 * s, 0.13 * math.sin(a), 0.13 * math.cos(a))), (1 * s, 0.12 * math.sin(a), 0.12 * math.cos(a) - 0.1), 0.085, 0.09, GEM, f'upperarm.{x}', flat=0.3, rings=4) for s, x in SIDES for a in (-2.2, -1.4, -0.6, 0.2, 1.0, 1.8)]; collar(m, GEM, 0.14, 0.06, 0.03)      # its cape, the edge cut in tongues
    for s in (1, -1): slab_tri(m, m.HD + V((0.03 * s, -0.17, -0.02)), (m.front(0.07 * s, m.CH.z + 0.07) or m.CH) + V((0, -0.09, 0)), (m.front(0.005 * s, m.CH.z - 0.0) or m.CH) + V((0, -0.09, 0)), BONE)
    m.ball(m.HD + V((0, -0.165, -0.035)), (0.034, 0.024, 0.026), BONE, 'chest', g=0.9); hooks(m, STRAP, 0.035, (-0.03, -0.1, -0.17), 0.014); puffs(m, VEST, SASH, 0.075)
    girt(m, STRAP, TRIM, 0.09, 0.1, 0.075, LEATHER, holes=METAL); [rings(m, f'lowerleg.{x}', (0.06,), 0.016, 0.055, 0.02, CUFF, 13) for s, x in SIDES]; topboots(m, SOLE, CREST, c1=0.56, rim=LEATHER)
    [m.ball(c_ + V((math.sin(a), -math.cos(a), 0)) * (r + 0.075), (0.015,) * 3, TRIM, f'lowerleg.{x}', g=1, seg=6, rings=4) for s, x in SIDES for t in (0.42, 0.52) for c_, d, r in (m.on(f'lowerleg.{x}', t),) for a in (-1.1, -0.4, 0.4, 1.1)]; [N.panel(m.bits, [c_ + V((r * s + 0.012 * s, 0, 0.05)), c_ + V((r * s + 0.018 * s, 0, -0.05))], 0.075, 0.014, LEATHER, f'upperleg.{x}') for s, x in SIDES for c_, d, r in (m.on(f'upperleg.{x}', 0.45),)]
COAT, ORANGE = c(112, 116, 58), c(186, 122, 50)
CAPE = c(126, 104, 54)
GHOST('spectralcoat', 'human', 'knight', _, lambda b: np.where(b.ax < bh('upperarm.l').x + 0.11, cloth(b, CAPE), cloth(b, COAT)), lambda b: np.where(b.z > b.man.CH.z + 0.03, cloth(b, CAPE), np.where((b.ax < 0.045) & (b.y < 0) | (b.z < b.man.SP.z + 0.13), cloth(b, ORANGE) * (1 - 0.4 * ss(0.012, 0.004, np.abs(b.ax - 0.04))), cloth(b, COAT))), trousers(worn(c(158, 126, 98), c(126, 96, 72)), ()), None, waist=0.1, hairs=(182, 92, 34), VEST=COAT, GEM=CAPE, BONE=c(232, 226, 206), SASH=ORANGE, STRAP=c(92, 60, 38), TRIM=shine(206, 176, 130), METAL=shine(190, 160, 110), LEATHER=c(58, 44, 40), CUFF=c(62, 76, 110), CREST=c(126, 84, 34), SOLE=c(54, 50, 56))

def _(m):      # Spectral Citizen, 10484: a navy waistcoat open on his bare breast, a gold chain and frill, full white sleeves, a great gold buckle
    lapels(m, VEST, 0.05); puffs(m, CHAIN_, BONE, 0.095); cord(m, [(m.front(x, m.CH.z + z) or m.CH) + V((0, -0.03, 0)) for x, z in ((-0.085, 0.12), (-0.06, 0.04), (0, 0.0), (0.06, 0.04), (0.085, 0.12))], 0.013, TRIM, 'chest', n=17, sides=6); [m.tg((m.front(0.062 * s, m.CH.z + 0.1 - 0.05 * i) or m.CH) + V((0, -0.02, 0)), (-0.6 * s, -0.25, -0.6), 0.06, 0.05, TRIM, 'chest', flat=0.35, rings=4) for s in (1, -1) for i in range(3)]
    m.belt(0.1, 0.1, SASH, th=0.04); f = (m.front(0, m.HP.z + 0.15) or m.HP) + V((0, -0.05, 0)); m.ball(f, (0.105, 0.03, 0.06), TRIM, 'hips', g=0.95, seg=18, rings=9); cord(m, [f + V((0.085 * math.cos(a), -0.018, 0.047 * math.sin(a))) for a in np.linspace(0, math.tau, 17)], 0.008, STRAP, 'hips', n=17, sides=5); [cord(m, [f + V((-0.05, -0.03, z)), f + V((0, -0.034, z)), f + V((0.05, -0.03, z))], 0.006, STRAP, 'hips', n=5, sides=4) for z in (-0.015, 0.015)]
    topboots(m, SOLE, CUFF, c1=0.52, rim=SOLE); [rings(m, f'lowerleg.{x}', (0.08,), 0.016, 0.06, 0.02, STRAP, 13) for s, x in SIDES]
SKYNAVY = c(28, 56, 98)
GHOST('spectralgent', 'human', 'knight', _, c(224, 226, 236), waistcoat(SKYNAVY, lambda b: flesh(b), 0.045, 0.3, stitch=c(60, 92, 140)), trousers(worn(c(56, 84, 154), c(40, 62, 120))), None, hairs=(140, 120, 104), skin=(196, 140, 104), VEST=SKYNAVY, CHAIN_=c(212, 212, 226), BONE=c(150, 150, 168), TRIM=GOLDEN, SASH=c(38, 48, 96), STRAP=c(196, 118, 34), CREST=c(82, 126, 132), CUFF=c(76, 118, 126), SOLE=c(56, 56, 64))

def bodice(top, under, panel, zc=-0.09, w=0.03):      # a blouse to the ribs, a tight dark waist under it, a panel down the middle
    def fn(b): t = b.z - b.man.CH.z; f = b.y < 0; o = np.where(t < zc, cloth(b, under), cloth(b, top)); o = np.where(f & (b.ax < w) & (t < zc + 0.02), cloth(b, panel), o); o = o * (1 - 0.4 * ss(0.012, 0.004, np.abs(b.ax - w)) * f * (t < zc)); o = np.where(f & (t > 0.06) & (b.ax < 0.02 + 0.5 * np.clip(t - 0.06, 0, 0.2)), flesh(b), o); return o * (1 - 0.35 * ss(0.014, 0.004, np.abs(t - zc)))
    return fn
def _(m):      # Spectral Citizen, 10485: a white bodice, bell sleeves, a figured grey belt, short flared tails, gold at her ankles
    bust(m, VEST); flares(m, CHAIN_, BONE, w=0.1); lacing(m, STRAP, 0.022, 0.09, 0.03, 2); girdle_ = m.CH.z - 0.1; N.girdle(m.bits, m.btree, girdle_, 0.0, 0.05, 0.026, STRAP, 'chest', far=0.55)
    m.skirt(m.HP.z + 0.13, m.HP.z - 0.07, 0.235, 0.3, CHAIN_, wave=0.05, folds=5, legs=0.25, rows=3, n=30); m.belt(0.11, 0.075, CREST, th=0.04); [m.ball(p + q * 0.045, (0.02, 0.012, 0.02), METAL, 'hips', g=0.95, seg=8, rings=5) for a in np.linspace(0, math.tau, 15)[:-1] for p, q in (m.at(a, m.HP.z + 0.148),) if p]
    [rings(m, f'lowerleg.{x}', (0.62, 0.72), 0.014, 0.05, 0.02, TRIM, 13) for s, x in SIDES]; shoes(m, SOLE, 0.95)
BLOUSE = bodice(c(222, 208, 204), c(216, 204, 202), c(98, 62, 60), -0.1, 0.03)
GHOST('spectralblouse', 'human', 'mage', _, c(200, 186, 188), BLOUSE, trousers(worn(c(72, 62, 40), c(52, 44, 30))), None, hairs=(178, 64, 28), VEST=BLOUSE, CHAIN_=c(214, 202, 202), BONE=c(240, 236, 232), STRAP=c(62, 32, 36), CREST=c(74, 72, 78), METAL=shine(150, 150, 156), TRIM=c(150, 104, 40), SOLE=c(52, 50, 58))

def _(m):      # Spectral Citizen, 10486: a laced grey blouse, ringed bell sleeves, a black corset with a double buckle, rust trousers in cuffed boots
    bust(m, VEST); flares(m, CHAIN_, STRAP, STRAP, w=0.085); lacing(m, BONE, 0.03, 0.1, 0.0, 3); [m.ball(c_ + V((0, -r - 0.018, 0.02 * j)), (0.012, 0.008, 0.012), STRAP, f'upperarm.{x}', g=0.4, seg=6, rings=4) for s, x in SIDES for t in (0.5, 0.75, 0.95) for c_, d, r in (m.on(f'upperarm.{x}', t),) for j in (-1, 1)]
    N.girdle(m.bits, m.btree, m.CH.z - 0.13, 0.0, 0.1, 0.03, STRAP, 'chest', far=0.55); [ring(m.bits, (m.front(0.026 * s, m.CH.z - 0.125) or m.CH) + V((0, -0.04, 0)), V((0, -1, 0)), 0.028, 0.014, 0.012, METAL, 'chest', sides=8) for s in (1, -1)]; m.belt(0.11, 0.05, STRAP, th=0.03)
    [rings(m, f'upperleg.{x}', (0.5, 0.78), 0.012, 0.035, 0.016, SASH, 13) for s, x in SIDES]; topboots(m, CREST, CUFF, foot=SOLE, c1=0.48, rim=STRAP)
GREYB = bodice(c(126, 118, 96), c(48, 44, 44), c(48, 44, 44), -0.12, 0.0)
GHOST('spectralblond', 'human', 'mage', _, c(112, 104, 84), GREYB, trousers(worn(c(150, 84, 44), c(114, 62, 36)), ((0.5, 0.025, c(112, 78, 58)),)), None, hairs=(184, 152, 80), VEST=GREYB, CHAIN_=c(108, 100, 80), BONE=c(70, 60, 48), STRAP=c(44, 42, 46), METAL=shine(150, 146, 140), SASH=c(120, 84, 62), CREST=c(82, 80, 76), CUFF=c(58, 54, 54), SOLE=c(44, 42, 50))

def _(m):      # Ghostly Citizen, 10478: a charcoal waistcoat laced in gold, navy sleeves rolled above the elbow, a great square buckle
    collar(m, VEST, 0.13, 0.07, 0.01); hooks(m, TRIM, 0.028, (0.1, 0.04, -0.03, -0.1), 0.012, TRIM); [(m.cuff(f'lowerarm.{x}', 0.14, 0.5, 0.022, 0.034, CHAIN_, th=0.03, sides=13), rings(m, f'lowerarm.{x}', (0.06,), 0.016, 0.045, 0.02, BONE, 13)) for s, x in SIDES]; [cord(m, [m.HD + V((0.17 * s, 0.1, -0.06)), m.HD + V((0.2 * s, -0.03, -0.07)), (m.front(0.18 * s, m.CH.z + 0.0) or m.CH) + V((0, -0.01, 0))], 0.008, BONE, 'chest', n=9, sides=5) for s in (1, -1)]
    girt(m, STRAP, METAL, 0.1, 0.11, 0.1, FIN); [rings(m, f'lowerleg.{x}', (0.62,), 0.01, 0.03, 0.014, CUFF, 13) for s, x in SIDES]; shoes(m, SOLE, 1.02)
GHOST('ghostlycharcoal', 'human', 'knight', _, sleeve(c(50, 62, 100), 0.12), waistcoat(c(62, 60, 64), c(52, 50, 54), 0.008, 0.25, below=c(48, 46, 52)), trousers(worn(c(78, 76, 92), c(58, 56, 70))), None, hairs=(94, 62, 32), VEST=c(62, 60, 64), CHAIN_=c(46, 58, 98), BONE=c(88, 90, 84), TRIM=GOLDEN, STRAP=c(66, 42, 32), FIN=c(74, 78, 110), METAL=SILVER, CUFF=c(104, 102, 112), SOLE=c(48, 46, 54))

def _(m):      # Ghostly Citizen, 10479: an orange-brown waistcoat over olive, a brown buckled belt, green cuffs to tan boots
    lapels(m, VEST); hooks(m, BONE, 0.075, r=0.014); hems(m, CHAIN_, 0.92, 0.014, 0.13); girt(m, STRAP, TRIM, 0.1, 0.1, 0.08, LEATHER, holes=TRIM); topboots(m, SOLE, CUFF, seam=LEATHER)
RUST = c(148, 86, 38)
GHOST('ghostlyorange', 'human', 'knight', _, sleeve(c(122, 124, 78), 0.0), waistcoat(RUST, c(92, 88, 48), 0.045, 0.35, stitch=c(196, 136, 76)), trousers(worn(c(134, 86, 60), c(104, 64, 46))), None, hairs=(118, 50, 42), VEST=RUST, CHAIN_=c(134, 136, 92), BONE=c(214, 168, 110), STRAP=c(108, 66, 36), TRIM=shine(180, 124, 66), LEATHER=c(96, 58, 28), CUFF=c(36, 96, 44), SOLE=c(150, 96, 34))

def _(m):      # Ghostly Citizen, 10480: a white blouse, a tan band at her waist, a dark buckled belt, a long charcoal skirt with a pale hem
    bust(m, VEST); hems(m, CHAIN_, 0.72, 0.022, 0.26); N.girdle(m.bits, m.btree, m.CH.z - 0.17, 0.0, 0.09, 0.026, SASH, 'spine', far=0.55); longskirt(m); girt(m, STRAP, METAL, 0.12, 0.08, 0.075, FIN); shoes(m, SOLE, 0.95)
WHITE_ = lambda b: (lambda t, o: np.where((t > 0.1) & (b.y < 0) & (b.ax < 0.12), flesh(b), o * (1 - 0.18 * ss(0.05, 0.0, np.abs(b.ax)) * (b.y < 0))))(b.z - b.man.CH.z, cloth(b, c(214, 206, 192)))
GHOST('ghostlyblack', 'human', 'mage', _, sleeve(c(222, 218, 212), -0.09), WHITE_, c(66, 64, 74), None, hairs=(34, 34, 40), CLOTH=lambda b: mix(worn(c(66, 64, 74), c(48, 46, 56))(b), cloth(b, c(124, 122, 130)), band(b, 0.2, 0.018, 0.01)), VEST=WHITE_, CHAIN_=c(228, 224, 218), SASH=c(134, 92, 42), STRAP=c(64, 46, 40), FIN=c(74, 78, 110), METAL=SILVER, SOLE=c(48, 46, 54))

def _(m):      # Ghostly Citizen, 10481: a violet-blue waistcoat laced over long white sleeves, a red belt tied in a bow, a pleated indigo skirt
    bust(m, VEST); [slab_tri(m, m.HD + V((0.07 * s, -0.03, -0.045)), (m.front(0.1 * s, m.CH.z + 0.1) or m.CH) + V((0, -0.03, 0)), (m.front(0.03 * s, m.CH.z + 0.09) or m.CH) + V((0, -0.028, 0)), CHAIN_) for s in (1, -1)]; lacing(m, METAL, 0.03, 0.05, -0.12, 5); hems(m, CHAIN_, 0.98, 0.014, 0.12, 'lowerarm'); longskirt(m, folds=15, wave=0.05); m.belt(0.12, 0.08, SASH, th=0.045); [m.ball(p + q * 0.05, (0.02, 0.012, 0.018), TRIM, 'hips', g=0.95, seg=8, rings=5) for a in (-1.1, -0.75, -0.42, 0.42, 0.75, 1.1) for p, q in (m.at(a, m.HP.z + 0.16),) if p]
    f = (m.front(0, m.HP.z + 0.13) or m.HP) + V((0, -0.06, 0)); m.ball(f, (0.026, 0.024, 0.026), RED2, 'hips', g=0.9); [m.tg(f, (1.0 * s, -0.12, 0.12), 0.11, 0.075, RED2, 'hips', flat=0.4, rings=6, profile=lambda t: 0.5 + 2.4 * t - 2.2 * t ** 2) for s in (1, -1)]; [m.tg(f + V((0.01 * s, 0, 0)), (0.28 * s, -0.1, -1), 0.17, 0.05, RED2, 'hips', flat=0.35, rings=5, profile=lambda t: 0.7 + 0.5 * t) for s in (1, -1)]; shoes(m, SOLE, 0.95)
INDIGO = c(46, 44, 122); WC2 = waistcoat(c(72, 60, 172), c(226, 222, 218), 0.018, 0.3, below=c(222, 220, 220), skin=True)
GHOST('ghostlyindigo', 'human', 'mage', _, c(222, 218, 208), WC2, INDIGO, None, hairs=(116, 50, 42), CLOTH=lambda b: cloth(b, INDIGO) * (1 - 0.4 * ss(0.4, 0.95, np.sin(np.arctan2(b.x, -b.y) * 26))), VEST=WC2, CHAIN_=c(230, 226, 220), SASH=c(148, 66, 44), RED2=c(128, 20, 32), TRIM=c(60, 90, 130), METAL=SILVER, SOLE=c(48, 46, 54))


# ---- Deadwind Pass ----
GREENW, PALEG, BROWNT = c(74, 100, 34), c(134, 144, 98), c(86, 70, 38)
def pitchfork(m):
    hl = m.staff(-0.6, 0.62, 0.024, WOOD); ring(m.bits, hl(0, 0.6, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.03, 0.08, 0.018, METAL, 'hand.r', sides=9); tube(m, [hl(0.12 * math.cos(a), 0.78 - 0.13 * math.sin(a), 0) for a in np.linspace(0, math.pi, 9)], lambda t: 0.017, METAL, 'hand.r', n=11, sides=6); [tube(m, [hl(x, y0, 0), hl(x * 1.05, 0.95, 0.012), hl(x * 0.98, 1.08, 0)], lambda t: 0.017 * (1.1 - 0.85 * t), METAL, 'hand.r', n=7, sides=6) for x, y0 in ((-0.12, 0.77), (0, 0.65), (0.12, 0.77))]
def resident(m, woman):      # a green waistcoat cut short, a sash woven with a diamond, trousers that end in great flared cuffs
    if woman: bust(m, VEST); lacing(m, TRIM, 0.045, 0.0, -0.12, 3, 0.011); lapels(m, GEM, 0.06, 0.12, 0.05)
    else: collar(m, GEM, 0.13, 0.09, 0.02); hooks(m, TRIM, 0.105, (0.09, 0.03, -0.03, -0.09), 0.013); [cord(m, [(m.front(0.02 * s, z) or m.CH) + V((0, -0.022, 0)) for z in np.linspace(m.CH.z + 0.12, m.HP.z + 0.2, 7)], 0.008, TRIM, 'chest', n=14, sides=5) for s in (1, -1)]
    hems(m, CHAIN_, 0.82 if woman else 0.92, 0.014, 0.16); m.belt(0.09, 0.1, SASH, th=0.04); z = m.HP.z + 0.14; [cord(m, [(m.at(a, z + dz)[0] or m.HP) + (m.at(a, z + dz)[1] or V((0, 0, 0))) * 0.042 for a in np.linspace(0, math.tau, 25)], 0.011, TRIM, 'hips', n=48, sides=5) for dz in (0.045, -0.045)]
    f = (m.front(0, z) or m.HP) + V((0, -0.05, 0)); [cord(m, [f + V((x * k, -0.004, u * k)) for x, u in ((0, 0.05), (0.075, 0), (0, -0.05), (-0.075, 0), (0, 0.05))], 0.01, TRIM, 'hips', n=17, sides=5) for k in (1.0, 0.5)]; [cord(m, [(m.at(a0 * s, z - 0.03)[0] or m.HP) + (m.at(a0 * s, z)[1] or V((0, 0, 0))) * 0.045, (m.at((a0 + 0.17) * s, z + 0.03)[0] or m.HP) + (m.at((a0 + 0.17) * s, z)[1] or V((0, 0, 0))) * 0.045, (m.at((a0 + 0.34) * s, z - 0.03)[0] or m.HP) + (m.at((a0 + 0.34) * s, z)[1] or V((0, 0, 0))) * 0.045], 0.008, TRIM, 'hips', n=9, sides=5) for s in (1, -1) for a0 in (0.4, 0.8, 1.2)]
    for s, x in SIDES: m.cuff(f'lowerleg.{x}', -0.02, 0.6, 0.03, 0.098, CUFF, th=0.03, sides=16); rings(m, f'lowerleg.{x}', (-0.01,), 0.028, 0.04, 0.022, TRIM, 14); rings(m, f'lowerleg.{x}', (0.46,), 0.078, 0.026, 0.014, TRIM, 16); rings(m, f'lowerleg.{x}', (0.57,), 0.09, 0.05, 0.018, LEATHER, 16)
    boots(m, SOLE, SOLE, 0.45, 0.02, LEATHER); [laces(m, f'lowerleg.{x}', (0.78, 0.9), 0.034, LEATHER) for s, x in SIDES]; pitchfork(m)
RMAN = lambda b: (lambda t, o: np.where((t < -0.13) | (b.ax < 0.085 + 0.12 * np.clip(-t, 0, 1)) & (b.y < 0), cloth(b, c(40, 58, 30)), o))(b.z - b.man.CH.z, cloth(b, GREENW) * (1 + 0.25 * ss(0.012, 0.004, np.abs(b.ax - 0.1)) * (b.y < 0)))
RWOM = waistcoat(GREENW, c(44, 60, 30), 0.03, 0.4, edge=c(120, 142, 62), skin=True, below=c(40, 56, 28))
RKIT = dict(CHAIN_=c(146, 156, 110), GEM=GREENW, SASH=c(128, 86, 30), TRIM=shine(196, 144, 50), CUFF=c(92, 80, 34), LEATHER=c(74, 48, 28), SOLE=c(74, 54, 38), METAL=shine(142, 140, 142), WOOD=c(112, 78, 46), waist=0.1)
BRT = trousers(worn(BROWNT, c(64, 52, 30), 0.7))
for name, woman, hs, sk in (('residentauburn', 1, (94, 40, 50), None), ('residentspiky', 0, (150, 72, 38), None), ('residentdark', 1, (42, 38, 42), (134, 88, 66)), ('residentlong', 0, (36, 36, 42), (206, 160, 126))):
    GHOST(name, 'human', 'mage' if woman else 'knight', lambda m, w=woman: resident(m, w), sleeve(PALEG, -0.04 if woman else 0.0), RWOM if woman else RMAN, BRT, None, hairs=hs, skin=sk, VEST=RWOM if woman else GREENW, **RKIT)


# ---- Silithus ----
VIOLET, BLACKV, BRONZE = c(116, 50, 150), c(46, 34, 58), shine(142, 126, 92)
def _(m):      # Tortured Sentinel: a horned circlet, a bronze breastplate over violet, spreading shoulder plates, flared black gauntlets, two falchions
    flat(m); longhair(m, 0.42, 11); ring(m.bits, m.hp(0, 0.0, 0.085), V((0, 0.05, 1)), 0.166, 0.045, 0.016, TRIM, 'head', sides=18); m.ball(m.hp(0, -0.17, 0.09), (0.03, 0.016, 0.036), GEM, 'head', g=1); [m.tg(m.hp(0.12 * s, -0.09, 0.1), (0.45 * s, -0.1, 1), 0.23, 0.032, TRIM, 'head', rings=8, sides=6, bend=V((-0.35 * s, 0.4, 1)), bendk=0.8) for s in (1, -1)]; [m.tg(m.hp(0.145 * s, -0.08, 0.075), (0.15 * s, -0.25, -1), 0.15, 0.045, TRIM, 'head', flat=0.4, rings=5) for s in (1, -1)]
    [m.ball((m.front(0.066 * s, m.CH.z - 0.03) or m.CH) + V((0, 0.036, 0)), (0.125, 0.075, 0.1), METAL, 'chest', g=0.85, seg=16, rings=10) for s in (1, -1)]; slab(m, [(-0.05, m.CH.z - 0.07), (0.05, m.CH.z - 0.07), (0.085, m.CH.z - 0.14), (0, m.CH.z - 0.24), (-0.085, m.CH.z - 0.14)], (m.front(0, m.CH.z - 0.14) or m.CH).y - 0.03, (m.front(0, m.CH.z - 0.14) or m.CH).y + 0.02, METAL, 'chest', 0.9); m.ball((m.front(0, m.CH.z + 0.03) or m.CH) + V((0, -0.05, 0)), (0.02, 0.014, 0.045), GEM, 'chest', g=1); [cord(m, [(m.front(0.02 * s, m.CH.z - 0.1) or m.CH) + V((0, -0.045, 0)), (m.front(0.07 * s, m.CH.z - 0.075) or m.CH) + V((0, -0.055, 0)), (m.front(0.15 * s, m.CH.z - 0.02) or m.CH) + V((0, -0.04, 0))], 0.012, TRIM, 'chest', n=9, sides=5) for s in (1, -1)]; collar(m, METAL, 0.13, 0.05, 0.0)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [slab(m, [(u.x + a * s, u.z + c_) for a, c_ in P][::s], u.y - y, u.y + y, q, 'chest', g) for P, y, q, g in ((((-0.08, 0.05), (-0.07, 0.14), (0.08, 0.17), (0.36, 0.08), (0.34, 0.0), (0.12, 0.02)), 0.17, METAL, 0.9), (((-0.02, 0.0), (0.0, 0.06), (0.3, 0.0), (0.29, -0.06), (0.1, -0.05)), 0.15, TRIM, 0.6))]; m.ball(u + V((0.06 * s, 0, 0.08)), (0.13, 0.165, 0.1), METAL, 'chest', g=0.8); cord(m, [u + V((0.06 * s, -0.172, 0.1)), u + V((0.2 * s, -0.175, 0.09)), u + V((0.33 * s, -0.172, 0.05))], 0.01, TRIM, 'chest', n=7, sides=5)
        m.cuff(f'lowerarm.{x}', 0.1, 0.86, 0.1, 0.03, STRAP, th=0.03, sides=13); rings(m, f'lowerarm.{x}', (0.13,), 0.096, 0.05, 0.024, TRIM, 13); rings(m, f'lowerarm.{x}', (0.42,), 0.07, 0.04, 0.02, SASH, 13); m.cuff(f'lowerleg.{x}', 0.05, 0.5, 0.058, 0.04, STRAP, th=0.03, sides=13); [m.tg(bh(f'lowerleg.{x}') + V((0.1 * s * j, -0.1, 0.0)), (0.15 * s * j, -0.1, 0.9), 0.1, 0.06, METAL, f'lowerleg.{x}', flat=0.4, rings=5, bend=V((-0.2 * s * j, 0, 1)), bendk=0.4) for j in (1, -1)]; rings(m, f'lowerleg.{x}', (0.28, 0.74), 0.052, 0.045, 0.02, SASH, 13); m.ball(bh(f'lowerleg.{x}') + V((0, -0.14, 0.01)), (0.06, 0.04, 0.07), METAL, f'lowerleg.{x}', g=0.95)
    m.belt(0.08, 0.055, SASH, th=0.035); slab(m, [(-0.1, m.HP.z + 0.15), (0.1, m.HP.z + 0.15), (0.075, m.HP.z + 0.03), (0, m.HP.z - 0.07), (-0.075, m.HP.z + 0.03)], (m.front(0, m.HP.z + 0.1) or m.HP).y - 0.07, (m.front(0, m.HP.z + 0.1) or m.HP).y, METAL, 'hips', 0.8); boots(m, SOLE, SOLE, 0.5, 0.02, SASH)
    for side in 'rl': hl = N.slot(side); N.haft(m.bits, hl, -0.13, 0.08, 0.022, WOOD, f'hand.{side}'); m.blade(hl, [(-0.1, 0.12, 0.08), (-0.08, 0.1, 0.12)], BONE, side=side, th=0.034); m.blade(hl, [(-0.035, 0.04, 0.12), (-0.035, 0.05, 0.32), (-0.03, 0.075, 0.54), (-0.01, 0.1, 0.7), (0.06, 0.1, 0.8)], CHAIN_, side=side, th=0.022)
def slashes(b): z = b.z; return np.where((np.abs(np.sin(z * 24 + 1.5)) > 0.86) & (b.z > thigh(b, 0.35)) & (b.z < thigh(b, 1.15)) & (b.ax < bh('upperleg.l').x + 0.03), flesh(b), mix(cloth(b, BLACKV) * 1.6, cloth(b, VIOLET) * 1.35, np.clip(ss(0.02, 0.012, np.abs(b.ax - 0.13 - 0.05 * np.sin(z * 9))) + ss(0.016, 0.008, np.abs(b.ax - 0.2 + 0.03 * np.sin(z * 11))) + ss(0.8, 0.95, np.sin(z * 24 - b.ax * 14)), 0, 1)))
GHOST('torturedsentinel', 'nightelf', 'rogue', _, lambda b: np.where(b.ax > bh('lowerarm.l').x + 0.03, cloth(b, BLACKV), flesh(b)), lambda b: (lambda t: np.where(t > -0.1, cloth(b, BRONZE) * (1 - 0.4 * ss(0.012, 0.004, np.abs(t - 0.07 + 0.3 * b.ax))), np.where((t > -0.2) & (t < -0.14 - 0.03 * np.sin(b.x * 40)), flesh(b), cloth(b, VIOLET))))(b.z - b.man.CH.z), slashes, BLACKV, waist=0.08, bald=True, hairs=(170, 178, 214), skin=(198, 110, 168), light=(0.9, 0.9, 1.0), METAL=BRONZE, TRIM=shine(196, 186, 150), SASH=VIOLET, STRAP=BLACKV, GEM=((40, 60, 130), (90, 130, 220), (210, 230, 255)), SOLE=c(58, 40, 74), BONE=shine(170, 140, 84), CHAIN_=shine(176, 180, 190), WOOD=c(70, 48, 34))


# ---- Darrowshire, in the Eastern Plaguelands: the battle fought over again ----
SCALE_, DEEPSC, HIDEBR = c(196, 204, 204), c(74, 84, 88), c(104, 62, 38)
def lozenges(b):      # great pointed scales of steel, each dark at its edge and bright in the middle, rust-brown towards the belt
    u, v = b.x * 11.5, (b.z + 0.03 * np.abs(b.x)) * 7.6; e = np.minimum(np.abs(np.sin(np.pi * (u + v))), np.abs(np.sin(np.pi * (u - v)))); o = mix(cloth(b, DEEPSC) * 0.7, cloth(b, SCALE_), ss(0.12, 0.42, e)); o = np.clip(o * (1 + 0.25 * ss(0.6, 0.95, e)), 0, 1); return mix(o, cloth(b, c(112, 92, 62)), 0.65 * ss(b.man.HP.z + 0.32, b.man.HP.z + 0.12, b.z) * ss(0.9, 0.3, e))
def scalelegs(b):      # small lapped scales, pale on the hips and blue below, hide down the inside of the leg
    k = 40.0; w = np.abs(np.sin(b.z * k)) * 0.6 + 0.4 * np.abs(np.sin(b.x * k + 1.57 * (np.floor(b.z * k / np.pi) % 2))); hi = ss(-0.03, 0.03, b.z - thigh(b, 0.42) - 0.7 * (b.ax - 0.12)); o = mix(cloth(b, c(96, 110, 132)), cloth(b, c(190, 192, 188)), hi); o = np.clip(o * (0.75 + 0.85 * w), 0, 1); o = mix(o, cloth(b, HIDEBR), band(b, thigh(b, 0.46), 0.014) * (b.ax < 0.17)); return mix(o, cloth(b, c(146, 86, 36)), ss(0.012, 0.0, b.ax - 0.055 - 0.12 * np.clip(b.z - thigh(b, 0.2), 0, 0.3)))
def corpse(m, woman):
    if woman: flat(m); bust(m, VEST)
    collar(m, LEATHER, 0.13, 0.05, 0.0); [cord(m, [m.HD + V((0.15 * s, 0.02, -0.06)), (m.front(0.09 * s, m.CH.z + 0.13) or m.CH) + V((0, -0.024, 0)), (m.front(0, m.CH.z + 0.085) or m.CH) + V((0, -0.026, 0))], 0.013, METAL, 'chest', n=9, sides=6) for s in (1, -1)]      # the neck cut to a point, its steel edge
    lapped(m, METAL, FIN, 3, 0.19 if not woman else 0.16, 1.0 if not woman else 0.86); girt(m, LEATHER, METAL, 0.09, 0.115, 0.095, SASH, holes=METAL)
    for s, x in SIDES:
        rings(m, f'upperarm.{x}', (0.62,), 0.014, 0.05, 0.018, STRAP, 13)
        if not woman: c_, d, r = m.on(f'upperarm.{x}', 0.6); [m.tg(c_ + V((0, math.sin(a), math.cos(a))) * (r + 0.012), (1 * s, 0.1 * math.sin(a), 0.1 * math.cos(a)), 0.1 + 0.04 * (j % 2), 0.07, FIN, f'upperarm.{x}', flat=0.3, rings=3) for j, a in enumerate(np.linspace(0, math.tau, 10)[:-1])]
        m.cuff(f'lowerarm.{x}', 0.1, 0.86, 0.085, 0.024, LEATHER, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.4, 0.62), 0.05, 0.03, 0.016, SOLE, 13)
        if not woman: [m.shell(1, x, (0, 0, 0), (0.01, 0.01, 0.01), METAL, 0.1, 0.1) for _ in ()]; c0, d, r = m.on(f'lowerarm.{x}', 0.1); [N.panel(m.bits, [m.on(f'lowerarm.{x}', t)[0] + V((0, 0.03 * j, 1)).normalized() * (r + 0.1 - 0.072 * t) for t in np.linspace(0.12, 0.82, 5)], 0.11, 0.022, METAL, f'lowerarm.{x}', taper=0.25) for j in (0,)]
        m.ball(bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.35) + V((0, 0, 0.055)), (0.07, 0.06, 0.026), METAL, f'hand.{x}', g=0.9)
        m.cuff(f'lowerleg.{x}', 0.3, 0.92, 0.066, 0.022, METAL, th=0.03, sides=15); rings(m, f'lowerleg.{x}', (0.32,), 0.064, 0.035, 0.016, FIN, 15)
        for t in (0.44, 0.62, 0.8): c_, d, r = m.on(f'lowerleg.{x}', t); o = 0.1 - 0.075 * t; cord(m, [c_ + V((0.1 * u, -(r + o) + 0.05 * abs(u), 0.055 * abs(u) - 0.02)) for u in (-1, 0, 1)], 0.009, FIN, f'lowerleg.{x}', n=7, sides=5)      # the greave's chevrons
    shoes(m, SOLE, 1.02 if not woman else 0.95)
CKIT = dict(waist=0.12, VEST=lozenges, METAL=shine(176, 180, 180), FIN=shine(104, 112, 122), LEATHER=HIDEBR, STRAP=c(26, 24, 28), SASH=c(110, 48, 30), SOLE=c(74, 54, 42))
for name, woman, hs, sk in (('corpseman', 0, (166, 128, 54), None), ('corpsewoman', 1, (30, 28, 34), None)):
    GHOST(name, 'human', 'mage' if woman else 'knight', lambda m, w=woman: corpse(m, w), None if woman else lambda b: np.where(b.ax < bh('upperarm.l').x + 0.1, scaled(c(120, 130, 146), c(52, 58, 74), 40.0)(b), flesh(b)), lozenges, scalelegs, c(84, 58, 40), hairs=hs, skin=sk, **CKIT)

REDL, DARKR, YOKE, PLUM = c(176, 34, 24), c(92, 18, 26), c(186, 94, 40), c(86, 30, 62)
def marauds(b):      # an orange yoke laced over a plum breastplate, edged in orange, red under the ribs
    t = b.z - b.man.CH.z; f = b.y < 0; cut = 0.015 + 0.045 * np.cos(np.clip((b.ax - 0.075) / 0.075, -1, 1) * np.pi / 2); o = np.where(t > cut, cloth(b, YOKE), np.clip(cloth(b, PLUM) * (1 + 0.8 * ss(0.07, 0.0, np.hypot(b.ax - 0.07, t + 0.05)) * f), 0, 1)); o = mix(o, cloth(b, c(214, 118, 44)), ss(0.014, 0.007, np.abs(t - cut))); o = np.where(t < -0.17 - 0.03 * np.cos(b.ax * 14), cloth(b, REDL), o); return np.where(f & (t > 0.09) & (b.ax < 0.8 * (t - 0.09)), flesh(b), o)
def marlegs(b): z = thigh(b, 0.38) + 0.018 * np.sin(b.x * 90) + 0.012 * np.sin(b.y * 130); k = bh('lowerleg.l').z + 0.05 + 0.03 * np.sin(b.x * 70); o = np.where(b.z > z, cloth(b, DARKR), np.clip(cloth(b, REDL) * 1.2, 0, 1)); o = o * (1 - 0.5 * ss(0.012, 0.0, np.abs(b.z - z))); o = np.where((b.z < z + 0.05) & (b.z > z - 0.1) & (np.sin(b.x * 60) * np.sin(b.z * 75) > 0.72), cloth(b, c(58, 12, 14)), o); return np.where(b.z < k, flesh(b), o)
def marauder(m, woman):
    if woman: flat(m); bust(m, FIN)
    lacing(m, STRAP, 0.035, 0.09, 0.03, 2, 0.008); k_ = 0.9 if woman else 1.0
    for s, x in SIDES:      # two plates lapped on each shoulder, an orange edge under each (whole lumps, so nothing tears when they're slimmed)
        u = bh(f'upperarm.{x}')
        for j, (dx, dz, rx, ry, rz) in enumerate(((0.1, -0.005, 0.185, 0.2, 0.1), (0.045, 0.06, 0.2, 0.22, 0.105))): m.ball(u + V((s * dx * k_, 0, dz - 0.03)), (rx * k_ + 0.006, ry * k_ + 0.006, rz * 0.8), LEATHER, 'chest', g=0.75, seg=12, rings=6); m.ball(u + V((s * dx * k_, 0, dz)), (rx * k_, ry * k_, rz), REDL_, 'chest', g=0.8, seg=14, rings=8)
    m.belt(0.07, 0.11, SASH, th=0.045); rings_ = [m.HP.z + 0.185]
    [cord(m, [(m.at(a, z)[0] or m.HP) + (m.at(a, z)[1] or V((0, 0, 0))) * 0.05 for a in np.linspace(0, math.tau, 25)], 0.014, STRAP, 'hips', n=40, sides=5) for z in rings_]; [m.ball(p + q * 0.05, (0.026, 0.02, 0.048), BONE, 'hips', g=0.9, seg=8, rings=6) for a in (0, -0.45, 0.45, 1.5, -1.5) for p, q in (m.at(a, m.HP.z + 0.13),) if p]; cord(m, [(m.at(a, m.HP.z + 0.07 - 0.03 * abs(math.sin(a * 2)))[0] or m.HP) + (m.at(a, m.HP.z + 0.07)[1] or V((0, 0, 0))) * 0.045 for a in np.linspace(-1.5, 1.5, 15)], 0.014, LEATHER, 'hips', n=24, sides=5)
    not woman and [cord(m, [m.hp(-0.1 * k, -0.115, 0.085), m.hp(-0.045 * k, -0.165, 0.045), m.hp(0.03 * k, -0.178, 0.0), m.hp(0.08 * k, -0.135, -0.045)], 0.011, SKULL_, 'head', n=13, sides=5) for k in (1, -1)]      # two dark bars crossed over his face
    for s, x in SIDES:
        [m.ball(bh(f'upperarm.{x}') + V((s * (0.2 + 0.0 * j), 0.05 * j, 0.0 - 0.012 * abs(j))), (0.016, 0.014, 0.014), METAL, 'chest', g=1, seg=6, rings=4) for j in (-2, -1, 0, 1, 2)]
        m.cuff(f'lowerarm.{x}', 0.05, 0.4, 0.112, 0.085, CUFF, th=0.036, sides=15); m.cuff(f'lowerarm.{x}', 0.36, 0.8, 0.078, 0.05, REDL_, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.38,), 0.088, 0.035, 0.02, LEATHER, 14); [cord(m, [m.on(f'lowerarm.{x}', t)[0] + V((0, -0.0, 0)) + V((0, -math.cos(a), math.sin(a))) * (m.on(f'lowerarm.{x}', t)[2] + 0.108) for t, a in ((0.14, a0 - 0.2), (0.22, a0), (0.3, a0 - 0.2))], 0.009, LEATHER, f'lowerarm.{x}', n=7, sides=5) for a0 in (-0.5, 0.2, 0.9)]
        rings(m, f'lowerarm.{x}', (0.84, 0.93, 1.0), 0.026, 0.05, 0.024, STRAP, 13); m.claws(0.07, 0.016, n=3, spread=0.06) if s > 0 else None
        m.cuff(f'lowerleg.{x}', 0.12, 0.92, 0.105, 0.045, REDL_, th=0.036, sides=13); rings(m, f'lowerleg.{x}', (0.16,), 0.112, 0.05, 0.022, LEATHER, 13); m.ball(bh(f'lowerleg.{x}') + V((0, -0.05, 0.03)), (0.075, 0.085, 0.07), BONE, f'lowerleg.{x}', g=0.8, seg=10, rings=7); rings(m, f'lowerleg.{x}', (0.88, 0.98), 0.03, 0.055, 0.024, STRAP, 13)
        for j in (-1, 0, 1): cord(m, [m.on(f'lowerleg.{x}', t)[0] + V((0.045 * j, -(0.152 - 0.06 * (t - 0.3)), 0)) for t in (0.34, 0.46, 0.58)], 0.009, LEATHER, f'lowerleg.{x}', n=7, sides=5)
MKIT = dict(barefoot=True, waist=0.1, REDL_=REDL, FIN=PLUM, LEATHER=c(204, 122, 50), CUFF=c(122, 22, 24), SASH=c(150, 28, 24), STRAP=c(104, 84, 52), BONE=c(206, 190, 156), SKULL_=c(40, 36, 44), METAL=SILVER)
for name, woman, sk in (('marauderman', 0, (188, 186, 206)), ('marauderwoman', 1, (132, 184, 156))):
    GHOST(name, 'deathless', 'mage' if woman else 'knight', lambda m, w=woman: marauder(m, w), lambda b: np.where(b.ax < bh('lowerarm.l').x - 0.03 + 0.02 * np.sin(b.y * 60), cloth(b, REDL), flesh(b)), marauds, marlegs, None, hairs=(26, 24, 26), skin=sk, light=(1.0, 0.95, 0.45), bald=not woman, **MKIT)


# ---- Silithus again ----
QUILLB, INDIGOE, MOSS = (c(150, 88, 34), c(34, 24, 22)), c(58, 52, 142), c(40, 140, 52)
def quilled(b):      # lapped feathers, tawny with black hearts, falling to a ragged edge over a bare middle
    t = b.z - b.man.CH.z; k = 17.0; row = np.floor(b.z * k); u = np.mod(b.x * 15 + 0.5 * np.mod(row, 2) + b.y * 9, 1) - 0.5; v = np.mod(b.z * k, 1); o = mix(cloth(b, QUILLB[1]), cloth(b, QUILLB[0]), ss(0.3, 0.16, np.abs(u) + 0.25 * np.abs(v - 0.5)) * (0.45 + 0.55 * v)); return np.where((b.y < 0) & (t > 0.07) & (b.ax < 0.02 + 0.6 * (t - 0.07)), flesh(b), o)
def druidtop(b): t = b.z - b.man.CH.z; e = -0.12 + 0.012 * np.sin(b.x * 60); return np.where(t > e, quilled(b), np.where(t > e - 0.02, cloth(b, QUILLB[1]), flesh(b)))
def druidskirt(b):      # cream, a horseshoe of silver quills before, tawny feathers down the sides
    x, z = b.ax, b.z - b.man.HP.z; o = cloth(b, c(210, 194, 156)) * (1 - 0.12 * ss(0.2, 0.9, np.sin(b.x * 60))); r = np.hypot(b.x / 0.165, (z + 0.2) / 0.3); a = np.arctan2(b.x / 0.165, (z + 0.2) / 0.3); rim = ss(0.62, 0.66, r) * ss(1.04, 1.0, r) * (b.y < 0) * (z < 0.06); o = mix(o, np.clip(cloth(b, c(206, 204, 196)) * (1.15 - 0.7 * ss(0.12, 0.02, np.abs(np.mod(a * 3.2, 1) - 0.5))), 0, 1), rim); o = o * (1 - 0.5 * ss(0.03, 0.0, np.abs(r - 0.63)) * (b.y < 0) * (z < 0.06)); return np.where((b.ax > 0.19) & (b.ax < 0.27) | (b.y > 0.1), quilled(b) * 0.8 + 0.0, o)
def _(m):      # Tortured Druid: a cape of feathers cropped at the ribs, a green jewel at the throat, a great turquoise boss over a long cream skirt, green bracers bound in vine
    longhair(m, 0.2, 9); ring(m.bits, m.hp(0, 0.0, 0.08), V((0, 0.05, 1)), 0.166, 0.05, 0.016, CUFF, 'head', sides=18); m.ball(m.hp(0, -0.175, 0.085), (0.034, 0.018, 0.028), GEM, 'head', g=1); [m.tg(m.hp(0.12 * s, -0.12, 0.09), (0.8 * s, -0.1, 0.35), 0.13, 0.04, CUFF, 'head', flat=0.5, rings=5) for s in (1, -1)]
    [m.tg(m.hp(x, y, z), (0.05 * x, -0.12, -1), L, 0.036, BEARDG, 'head', part=m.hair, flat=0.45, rings=4) for x, y, z, L in [(0.028 * j, -0.158 + 0.012 * abs(j), -0.125 + 0.004 * abs(j), 0.12 - 0.012 * abs(j)) for j in (-2, -1, 0, 1, 2)] + [(k * a, y, z, 0.13) for k in (1, -1) for a, y, z in ((0.124, -0.03, 0.01), (0.122, -0.055, -0.02), (0.108, -0.085, -0.06), (0.085, -0.11, -0.085))]]
    [cord(m, [m.HD + V((0.16 * s, 0.03, -0.05)), (m.front(0.085 * s, m.CH.z + 0.12) or m.CH) + V((0, -0.024, 0)), (m.front(0.0, m.CH.z + 0.05) or m.CH) + V((0, -0.026, 0))], 0.02, SASH, 'chest', n=9, sides=6) for s in (1, -1)]; p = (m.front(0, m.CH.z + 0.04) or m.CH) + V((0, -0.035, 0)); m.ball(p, (0.05, 0.022, 0.05), GEM, 'chest', g=1, seg=14, rings=8); ring(m.bits, p, V((0, -1, 0)), 0.052, 0.022, 0.014, SASH, 'chest', sides=14)
    [m.tg(q_ + n * 0.014, n * 0.25 + V((0, 0, -1)), 0.1 + 0.03 * (j % 2), 0.075, FEATHERS, 'chest', flat=0.3, rings=4) for j, a in enumerate(np.linspace(0, math.tau, 19)[:-1]) for q_, n in (m.at(a, m.CH.z - 0.06),) if q_]
    for s, x in SIDES: hems(m, SASH, 0.84, 0.014, 0.07) if s > 0 else None; m.cuff(f'lowerarm.{x}', 0.22, 0.86, 0.03, 0.026, STRAP, th=0.026, sides=13); rings(m, f'lowerarm.{x}', (0.25, 0.84), 0.028, 0.05, 0.018, CUFF, 13); [cord(m, [m.on(f'lowerarm.{x}', t)[0] + V((0, -math.cos(a), math.sin(a))) * (m.on(f'lowerarm.{x}', t)[2] + 0.034) for t, a in zip(np.linspace(0.25, 0.86, 9), np.linspace(a0, a0 + 4.2, 9))], 0.011, CUFF, f'lowerarm.{x}', n=18, sides=5) for a0 in (0, 3.14)]
    longskirt(m, r0=0.215, r1=0.3, folds=7, wave=0.02); m.belt(0.1, 0.05, TRIM, th=0.03); f = (m.front(0, m.HP.z + 0.12) or m.HP) + V((0, -0.05, 0)); m.ball(f, (0.1, 0.045, 0.1), GEM2, 'hips', g=1, seg=20, rings=12); ring(m.bits, f, V((0, -1, 0)), 0.1, 0.03, 0.02, BONE, 'hips', sides=20); shoes(m, SOLE, 1.05)
GHOST('torturedruid', 'nightelf', 'knight', _, lambda b: np.where(b.ax < bh('upperarm.l').x + 0.2, quilled(b), flesh(b)), druidtop, c(190, 176, 142), None, waist=0.08, bald=True, hairs=(118, 58, 34), skin=(128, 140, 164), light=(1.0, 0.95, 0.4), CLOTH=druidskirt, FEATHERS=lambda b: mix(cloth(b, QUILLB[1]), cloth(b, QUILLB[0]), ss(0.2, 0.7, b.g)), SASH=INDIGOE, CUFF=MOSS, BEARDG=c(36, 130, 92), STRAP=c(44, 40, 44), GEM=((40, 90, 20), (110, 180, 40), (220, 250, 140)), GEM2=((20, 90, 90), (70, 170, 160), (200, 250, 240)), TRIM=shine(196, 160, 92), BONE=shine(206, 200, 184), SOLE=c(28, 92, 34))


# ---- The Wetlands ----
def _(m):      # Cursed Sailor: drowned and rotting, a red bandana, a white beard, a green waistcoat torn open, bones bare at the joints, yellow breeches in rags
    ring(m.bits, m.hp(0, 0.0, 0.085), V((0, 0.08, 1)), 0.156, 0.05, 0.014, RED2, 'head', sides=18); m.ball(m.hp(0.06, 0.165, 0.085), (0.035, 0.03, 0.03), RED2, 'head', g=0.8); [m.tg(m.hp(0.06, 0.18, 0.075), (0.3 * j + 0.2, 0.5, -1), 0.17, 0.06, RED2, 'head', flat=0.35, rings=6) for j in (-1, 1)]
    crop(m, 0.24, 11); straggle(m, [(0.12 * s, 0.0 + 0.05 * i, 0.06 - 0.02 * i, 0.15 * s) for s in (1, -1) for i in range(3)] + [(x, 0.13, 0.05, x) for x in (-0.07, 0.0, 0.07)], 0.27, 0.055)
    jacket(m, VEST); [m.tg((m.at(a, m.SP.z + 0.06)[0] or m.SP) + (m.at(a, m.SP.z + 0.06)[1] or V((0, 0, 0))) * 0.02, (0, 0, -1), 0.13, 0.09, VEST, 'spine', flat=0.3, rings=4) for a in (0.7, 1.3, 2.1, -0.7, -1.4, -2.2)]; m.belt(0.07, 0.12, RED2, th=0.045); [cord(m, [(m.at(a, m.HP.z + 0.13 + 0.03 * math.sin(3 * a + k))[0] or m.HP) + (m.at(a, m.HP.z + 0.13)[1] or V((0, 0, 0))) * 0.05 for a in np.linspace(-2.2, 2.2, 13)], 0.009, SASH, 'hips', n=20, sides=5) for k in (0, 2)]; [m.tg((m.at(-1.0, m.HP.z + 0.1)[0] or m.HP) + V((-0.03, -0.05, 0)), (0.2 * j, -0.1, -1), 0.24, 0.07, RED2, 'hips', flat=0.35, rings=5) for j in (-1, 1)]
    for s, x in SIDES:
        [m.tg(c_ + V((0.09 * math.sin(a), -0.09 * math.cos(a), 0.02)), (0.2 * math.sin(a), -0.2 * math.cos(a), -1), 0.1, 0.075, CLOTH, f'upperleg.{x}', flat=0.35, rings=4) for c_, d, r in (m.on(f'upperleg.{x}', 0.86),) for a in np.linspace(0, math.tau, 8)[:-1]]
    rings(m, 'upperarm.l', (0.72,), 0.02, 0.12, 0.026, TRIM, 13); rings(m, 'upperarm.r', (0.8,), 0.02, 0.1, 0.026, TRIM, 13); [m.ball(c_ + V((0, -r - 0.045, 0.0)), (0.026, 0.016, 0.026), SASH, 'upperarm.l', g=1) for c_, d, r in (m.on('upperarm.l', 0.72),)]
    [m.tg(bh('upperarm.r') + V((-0.02, 0.0, 0.11)), (-0.1, 0, 1), 0.1, 0.07, CREST, 'chest', rings=4), m.tg(bh('upperarm.l') + V((0.1, -0.03, 0.09)), (0.5, -0.1, 1), 0.08, 0.06, CREST, 'chest', rings=4)]      # a shoulder's bone through the skin
    hl = N.slot('r'); N.haft(m.bits, hl, -0.11, 0.07, 0.02, WOOD, 'hand.r'); m.blade(hl, [(-0.07, 0.07, 0.07), (-0.06, 0.06, 0.1)], TRIM, th=0.03); m.blade(hl, [(-0.034, 0.034, 0.1), (-0.036, 0.036, 0.3), (-0.02, 0.028, 0.42), (0.0, 0.004, 0.52)], METAL, th=0.02)
SEAGREEN, YELLOW = c(44, 104, 50), c(176, 144, 44)
man('cursedsailor', 'deathless', 'knight', _, (None, waistcoat(SEAGREEN, lambda b: flesh(b) * (1 - 0.3 * ss(0.3, 0.8, np.sin((b.z + 0.25 * b.ax) * 60))), 0.05, 0.5, stitch=c(110, 160, 90)), lambda b: np.where(b.z < bh('lowerleg.l').z + 0.06, flesh(b), worn(YELLOW, c(130, 100, 28))(b)), None), last=lambda b, m, o: np.where(b.z < bh('lowerleg.l').z + 0.06, flesh(b), np.where(b.z < m.HP.z + 0.1, worn(YELLOW, c(130, 100, 28))(b), np.where((b.z < bh('upperarm.l').z - 0.1) & (b.ax < abs(bh('hand.l').x) - 0.05) & ((b.ax > 0.12) | (b.y > 0)), cloth(b, SEAGREEN), o))), bald=True, barefoot=True, bare=True, skin=(146, 170, 156), hairs=(34, 62, 46), light=(1.0, 0.95, 0.5), CLOTH=YELLOW, VEST=SEAGREEN, RED2=c(176, 24, 26), SASH=c(112, 12, 18), TRIM=shine(156, 122, 58), CREST=c(176, 158, 132), BONE=c(222, 224, 218), WOOD=c(72, 48, 34), METAL=shine(170, 172, 170))


# ---- Purgation Isle (Steve, 2026-12-30: the skipped places): the church's dead, half see-through in WoW itself ----
CNAVY, TEALC, AMBER, SLATE, MOSSG, REDM = c(34, 50, 66), c(22, 128, 142), c(206, 128, 30), c(104, 124, 134), c(74, 112, 58), c(150, 22, 18)
def squareshoulder(m, k=1.0):      # a box of steel plates laid over each shoulder, riveted, a hide strap let into its face
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); y = u.y; X = lambda t, z: (u.x + s * t * k, u.z + z)
        slab(m, [X(-0.03, 0.03), X(0.24, -0.02), X(0.27, 0.17), X(-0.05, 0.19)][::s], y - 0.17, y + 0.17, METAL, 'chest', 0.8)
        for z in (0.04, 0.105): slab(m, [X(-0.03, z), X(0.262, z - 0.03), X(0.266, z - 0.012), X(-0.03, z + 0.018)][::s], y - 0.186, y + 0.186, FIN, 'chest', 0.5)
        slab(m, [X(0.07, 0.03), X(0.19, 0.01), X(0.195, 0.065), X(0.07, 0.085)][::s], y - 0.198, y + 0.198, LEATHER, 'chest', 0.6); [m.ball(V((X(t, z)[0], y - 0.2, X(t, z)[1])), (0.013, 0.012, 0.013), METAL, 'chest', g=1, seg=6, rings=4) for t, z in ((0.09, 0.055), (0.17, 0.04), (0.0, 0.15), (0.12, 0.14), (0.23, 0.12))]
        slab(m, [X(0.225, -0.05), X(0.262, -0.05), X(0.3, 0.2), X(0.255, 0.2)][::s], y - 0.18, y + 0.18, METAL, 'chest', 0.95)      # its upright outer lip
def irongreaves(m):      # brown bracers strapped twice under a scalloped steel plate, gloves, flared steel greaves over brown boots
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.08, 0.84, 0.075, 0.026, LEATHER, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.34, 0.6), 0.05, 0.03, 0.016, SOLE, 13)
        for j in range(4): c_, d, r = m.on(f'lowerarm.{x}', 0.12 + 0.19 * j); m.tg(c_ + V((0, 0.02, r + 0.05 - 0.012 * j)), (-0.45 * s, 0.05, 1), 0.105, 0.085, METAL, f'lowerarm.{x}', flat=0.35, rings=4)
        m.ball(bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.35) + V((0, 0, 0.055)), (0.07, 0.06, 0.026), METAL, f'hand.{x}', g=0.9)
        m.cuff(f'lowerleg.{x}', 0.26, 0.92, 0.07, 0.022, METAL, th=0.03, sides=15); rings(m, f'lowerleg.{x}', (0.27,), 0.072, 0.045, 0.02, LEATHER, 15); [cord(m, [m.on(f'lowerleg.{x}', t)[0] + V((0.1 * u, -(m.on(f'lowerleg.{x}', t)[2] + 0.1 - 0.075 * t) + 0.05 * abs(u), 0.055 * abs(u) - 0.02)) for u in (-1, 0, 1)], 0.009, FIN, f'lowerleg.{x}', n=7, sides=5) for t in (0.44, 0.62, 0.8)]
    shoes(m, SOLE, 1.02)
def wimple(m, pid, tip=0.0, rim=None):      # a hood drawn close: over the brow, down the cheeks and under the chin, its foot lying on the shoulders; `tip`: how far its crown stands up to a point
    Z = [-0.2, -0.14, -0.07, 0.0, 0.05, 0.085, 0.12, 0.155, 0.18, 0.196]; R = [0.176, 0.186, 0.19, 0.19, 0.187, 0.182, 0.17, 0.142, 0.1, 0.045]; O = [0.0, 0.42, 0.66, 0.74, 0.66, 0.42, 0.0, 0.0, 0.0, 0.0]; n = 21; vs = []; g = []
    for k in (1.0, 0.9):
        for z, r, o in zip(Z, R, O):
            for i in range(n):
                a = o + (math.tau - 2 * o) * i / (n - 1); e = max(0, 1 - min(i, n - 1 - i) / 2) * (o > 0); up = tip * ss(0.08, 0.2, z) ** 2; vs.append(m.hp(r * k * (1 + 0.03 * e) * math.sin(a), 0.012 + 0.2 * up - r * k * (1.05 + 0.03 * e) * math.cos(a), z + up)); g.append(0.7 + 0.3 * e if k == 1 else 0.0)
    h = len(Z); N_ = h * n; top = len(vs); vs.append(m.hp(0, 0.012 + 0.3 * tip, 0.2 + 1.35 * tip)); g.append(0.8); fs = [(q * n + i, q * n + i + 1, q * n + n + i + 1, q * n + n + i) for q in range(h - 1) for i in range(n - 1)]; fs += [tuple(v + N_ for v in f[::-1]) for f in fs]; fs += [((h - 1) * n + i, (h - 1) * n + i + 1, top) for i in range(n - 1)]
    fs += [f for q in range(h - 1) for a, d in ((q * n, 1), (q * n + n - 1, -1)) for f in ((a, a + n, a + n + N_, a + N_)[::d],)]; m.bits.add([V(v) for v in vs], fs, pid, g, 'head')
    lathe(m, m.HD + V((0, 0.03, -0.13)), V((0, -0.1, 1)), [(0, 0.265), (0.03, 0.262), (0.09, 0.21), (0.15, 0.172), (0.15, 0.14)], pid, 'chest', 18); rim and ring(m.bits, m.HD + V((0, 0.03, -0.12)), V((0, -0.1, 1)), 0.262, 0.03, 0.016, rim, 'chest', sides=18)
def headband(m, pid, z, h, rx, ry, th=0.012):      # a flat band round thick hair
    n = 24; vs = [m.hp((rx + o) * math.sin(a), 0.005 - (ry + o) * math.cos(a), z + d - 0.06 * math.cos(a) * 0.3) for a in np.linspace(0, math.tau, n + 1)[:-1] for d, o in ((-h / 2, 0), (-h / 2, th), (h / 2, th), (h / 2, 0))]; m.bits.add(vs, [(k * 4 + j, k * 4 + (j + 1) % 4, (k + 1) % n * 4 + (j + 1) % 4, (k + 1) % n * 4 + j) for k in range(n) for j in range(4)], pid, 0.8, 'head')
def coif(m): wimple(m, CLOTH, 0.0, STRAP)
def linked(b): return mix(cloth(b, c(134, 138, 138)), cloth(b, c(58, 62, 68)), ss(0.1, 0.8, np.abs(np.sin(b.z * 105)) * np.abs(np.sin((b.x + b.y) * 90 + 1.57 * (np.floor(b.z * 33.4) % 2)))))
mail = lambda b: lozenges(b) * np.array([0.78, 0.82, 0.8])
PKIT = dict(waist=0.12, VEST=mail, METAL=shine(132, 142, 140), FIN=shine(74, 82, 90), LEATHER=c(104, 62, 38), STRAP=c(30, 24, 24), SASH=c(120, 60, 28), SOLE=c(76, 52, 40), TRIM=shine(190, 184, 160))
MAILARM = lambda b: np.where(b.ax < bh('lowerarm.l').x + 0.03, mail(b), cloth(b, c(76, 52, 40)))
def _(m):      # Cursed Paladin: a mail coif, square steel shoulders, great pointed scales to the elbow, a broad brown belt with a horned buckle, a spiked mace and a dented round shield
    coif(m); squareshoulder(m); girt(m, LEATHER, TRIM, 0.09, 0.115, 0.095, SASH, holes=METAL); [m.tg((m.front(0, m.HP.z + 0.15) or m.HP) + V((0.05 * s, -0.08, 0.02)), (0.6 * s, -0.1, 0.8), 0.07, 0.03, TRIM, 'hips', flat=0.5, rings=4) for s in (1, -1)]; m.tg((m.front(0, m.HP.z + 0.05) or m.HP) + V((0, -0.03, 0.03)), (0, -0.05, -1), 0.17, 0.12, SASH, 'hips', flat=0.3, rings=4); irongreaves(m)
    mace(m, 0.6, 0.95); shield(m, [(0.27 * math.sin(a), 0.27 * math.cos(a)) for a in np.linspace(0, math.tau, 15)[:-1]], METAL, FIN)
GHOST('cursedpaladin', 'human', 'knight', _, MAILARM, mail, scalelegs, c(64, 44, 34), bald=True, hairs=(40, 28, 22), skin=(112, 70, 48), CLOTH=linked, **PKIT)
def _(m):      # Cursed Justicar: the same mail under a slate tabard hung to the shin, chain at his throat, a two-handed sword
    squareshoulder(m); lathe(m, m.HD + V((0, 0.02, -0.12)), V((0, -0.12, 1)), [(0, 0.19), (0.03, 0.175), (0.05, 0.145), (0.05, 0.12)], CHAIN_, 'chest', 16); [N.panel(m.bits, [p + q * (0.03 + 0.05 * t) + V((0, 0, -0.52 * t)) for t in np.linspace(0, 1, 7)], 0.25, 0.024, CLOTH, 'hips', taper=-0.12) for a in (0, math.pi) for p, q in (m.at(a, m.HP.z + 0.1),) if p]
    girt(m, LEATHER, TRIM, 0.09, 0.115, 0.095, SASH, holes=METAL); [m.tg((m.front(0, m.HP.z + 0.15) or m.HP) + V((0.05 * s, -0.09, 0.02)), (0.6 * s, -0.1, 0.8), 0.07, 0.03, TRIM, 'hips', flat=0.5, rings=4) for s in (1, -1)]; [rings(m, f'upperarm.{x}', (0.86,), 0.02, 0.045, 0.018, STRAP, 13) for s, x in SIDES]; irongreaves(m); sword(m, 1.2, 0.075, 0.2)
def slatecloth(b): t = b.z - b.man.CH.z; o = cloth(b, c(122, 122, 142)) * (1 - 0.18 * ss(0.55, 0.95, np.sin(b.z * 26 + 14 * b.ax))); return o * (1 - 0.35 * ss(0.02, 0.008, np.abs(np.hypot(b.x, (t - 0.17)) - 0.13)) * (b.y < 0))
GHOST('cursedjusticar', 'human', 'knight', _, lambda b: np.where(b.ax < bh('lowerarm.l').x - 0.05, mail(b), np.where(b.ax < bh('lowerarm.l').x + 0.03, cloth(b, c(196, 190, 172)), cloth(b, c(76, 52, 40)))), lambda b: (lambda w: np.where(b.ax < w, slatecloth(b) * (1 - 0.45 * ss(w - 0.02, w, b.ax)), mail(b) * (1 - 0.4 * ss(w + 0.03, w, b.ax))))(0.165 + 0.5 * np.clip(b.z - b.man.CH.z - 0.05, 0, 0.1)), scalelegs, c(64, 44, 34), hairs=(28, 24, 28), CLOTH=slatecloth, CHAIN_=linked, **PKIT)
def _(m):      # Condemned Monk: a teal hood tied at the back of the neck, his arms bare, a sleeveless teal habit edged in gold over an amber one, a wide sash with two pairs of gold studs under it, sandals, a wooden staff
    wimple(m, VEST, 0.03); [m.shell(s, x, (-0.02, 0, 0.0), (0.1, 0.17, 0.07), FIN, 0.3, 0.6, bone='chest') for s, x in SIDES]
    [cord(m, [m.HD + V((0.15 * s, 0.0, -0.1)), (m.front(0.075 * s, m.CH.z + 0.13) or m.CH) + V((0, -0.022, 0)), (m.front(0, m.CH.z + 0.075) or m.CH) + V((0, -0.024, 0))], 0.013, TRIM, 'chest', n=9, sides=5) for s in (1, -1)]
    gown_(m, 0.12, 0.33, CLOTH, 0.02, 7, 0.12, 0.225); m.belt(0.09, 0.13, SASH, th=0.045); [cord(m, [(m.at(a, m.HP.z + z)[0] or m.HP) + (m.at(a, m.HP.z + z)[1] or V((0, 0, 0))) * 0.05 for a in np.linspace(-2.6, 2.6, 15)], 0.008, VEST, 'hips', n=22, sides=5) for z in (0.05, 0.1)]
    for s in (1, -1):
        for z in (0.045, -0.03): p, q = m.at(0.42 * s, m.HP.z + z); p and m.ball(p + q * 0.075, (0.026, 0.02, 0.032), TRIM, 'hips', g=1, seg=8, rings=6)
        for z in (0.03, -0.04): p, q = m.at(1.2 * s, m.HP.z + z); cord(m, [(m.at(a * s, m.HP.z + z)[0] or m.HP) + m.at(a * s, m.HP.z + z)[1] * 0.06 for a in (0.8, 1.05, 1.3, 1.55, 1.8)], 0.014, FUR, 'hips', n=9, sides=5)      # the pale lacing at his hips
    shoes(m, SOLE, 0.92); hl = m.staff(-0.95, 0.95, 0.024, WOOD); m.ball(hl(0, 1.0, 0), 0.06, WOOD, 'hand.r', g=0.9, seg=10, rings=8); [ring(m.bits, hl(0, y, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.026, 0.05, 0.014, STRAP, 'hand.r', sides=10) for y in (0.9, 0.3, -0.3, -0.85)]
def habit(b):      # the teal falls to a rounded point before and behind; amber either side, dark at the join, a pale hem
    z = b.z; e = 0.19 + 0.02 * np.clip((0.75 - z) / 0.4, -1, 1) - 0.16 * np.clip((0.3 - z) / 0.2, 0, 1) ** 1.6; o = mix(cloth(b, AMBER) * (1 - 0.3 * ss(0.2, 0.9, np.sin(b.ax * 70))), cloth(b, TEALC) * (1 - 0.16 * ss(0.4, 1, np.sin(b.ax * 55 + 3 * z))), ss(0.008, -0.008, b.ax - e)); o = mix(o, cloth(b, c(120, 52, 14)), ss(0.02, 0.008, np.abs(b.ax - e - 0.012))); return mix(o, cloth(b, c(150, 206, 206)), ss(0.012, 0.005, np.abs(z - 0.15)))
def monktop(b): t = b.z - b.man.CH.z; e = 0.185 + 0.05 * np.clip(-t, -0.1, 0.1); o = np.where(b.ax < e, cloth(b, TEALC) * (1 - 0.2 * ss(0.5, 1, np.sin(t * 34 + 13 * b.ax))), cloth(b, AMBER)); return np.where((b.ax > e - 0.012) & (b.ax < e + 0.006), cloth(b, c(120, 52, 14)), np.where((b.y < 0) & (b.ax < 0.55 * (t - 0.08)), flesh(b), o))
GHOST('condemnedmonk', 'human', 'knight', _, None, monktop, TEALC, None, bald=True, hairs=(206, 128, 30), waist=0.1, last=lambda b, m, o: np.where((b.ax > bh('upperarm.l').x + 0.03) & (b.z > bh('upperarm.l').z - 0.13), flesh(b), np.where(b.z > m.HP.z + 0.1, monktop(b), o)), CLOTH=habit, VEST=c(44, 146, 156), SASH=c(20, 112, 126), FIN=c(150, 156, 150), TRIM=GOLDEN, SOLE=c(26, 26, 40), WOOD=c(112, 72, 42), STRAP=c(66, 40, 26), FUR=c(214, 206, 186))
def vines(b, base, ink, u, v, k=1.0):      # curling stems worked over a cloth
    q = np.abs(np.sin(u * 30 * k + 1.6 * np.sin(v * 40 * k))) * np.abs(np.cos(v * 34 * k + 1.4 * np.sin(u * 28 * k))); return mix(cloth(b, base), cloth(b, ink), ss(0.62, 0.8, q))
def _(m):      # Condemned Cleric: a tall red mitre widening to its crown, ringed in gold with a gold sign before; a slate shirt clasped in green, embroidered collar, armbands and cuffs, a figured dark belt, a pleated green gown with a violet hem, grey shoes, an ornate hammer
    lathe(m, m.hp(0, 0.0, 0.055), V((0, 0.04, 1)), [(0, 0.158), (0.05, 0.16), (0.15, 0.166), (0.26, 0.19), (0.3, 0.2), (0.305, 0.16), (0.29, 0.0)], CLOTH2_, 'head', 20); [ring(m.bits, m.hp(0, 0.002 * i, 0.06 + z), V((0, 0.04, 1)), r, h, 0.014, TRIM, 'head', sides=20) for i, (z, r, h) in enumerate(((0.012, 0.16, 0.03), (0.075, 0.163, 0.018), (0.285, 0.198, 0.03)))]
    P = lambda x, z: m.hp(x, 0.04 * z - (0.16 + 0.13 * max(0, z - 0.03) if z < 0.15 else 0.1665 + 0.22 * (z - 0.15)) * (1 - (x / 0.17) ** 2) ** 0.5, 0.055 + z); [cord(m, q, 0.0085, TRIM, 'head', n=8, sides=5) for q in ([P(0, 0.12), P(0, 0.25)], [P(-0.045, 0.2), P(0, 0.185), P(0.045, 0.2)], [P(-0.035, 0.235), P(0, 0.25), P(0.035, 0.235)], [P(-0.05, 0.13), P(0, 0.15), P(0.05, 0.13)])]
    collar(m, VEST, 0.17, 0.08, 0.05); lapels(m, VEST, 0.085, 0.1, 0.09); m.ball((m.front(0, m.CH.z + 0.09) or m.CH) + V((0, -0.035, 0)), (0.032, 0.016, 0.032), TRIM, 'chest', g=1, seg=8, rings=5); [m.tg((m.front(0, m.CH.z + 0.09) or m.CH) + V((0, -0.035, 0)), (math.sin(a), 0, math.cos(a)), 0.055, 0.016, TRIM, 'chest', rings=3, sides=5) for a in np.linspace(0, math.tau, 7)[:-1]]
    for t in (0.02, -0.05, -0.12): [cord(m, [(m.front(0.0, m.CH.z + t) or m.CH) + V((0, -0.022, 0)), (m.front(0.03 * s, m.CH.z + t + 0.024) or m.CH) + V((0, -0.024, 0)), (m.front(0.055 * s, m.CH.z + t + 0.004) or m.CH) + V((0, -0.022, 0)), (m.front(0.035 * s, m.CH.z + t - 0.012) or m.CH) + V((0, -0.022, 0))], 0.009, FIN, 'chest', n=9, sides=5) for s in (1, -1)]
    gown_(m, 0.1, 0.36, CLOTH, 0.05, 12, 0.12, 0.225); m.belt(0.09, 0.105, SASH, th=0.045); [cord(m, [(m.at(a, m.HP.z + z)[0] or m.HP) + (m.at(a, m.HP.z + z)[1] or V((0, 0, 0))) * 0.05 for a in np.linspace(0, math.tau, 25)], 0.009, STRAP, 'hips', n=36, sides=5) for z in (0.045, 0.135)]
    for s, x in SIDES: m.cuff(f'upperarm.{x}', 0.66, 0.9, 0.012, 0.014, VEST, th=0.02, sides=13); m.cuff(f'lowerarm.{x}', 0.5, 0.94, 0.03, 0.05, VEST, th=0.026, sides=14); rings(m, f'lowerarm.{x}', (0.94,), 0.05, 0.02, 0.016, FIN, 14)
    shoes(m, SOLE, 1.02); hl = N.slot('r'); N.haft(m.bits, hl, -0.16, 0.5, 0.022, WOOD, 'hand.r'); lathe(m, hl(-0.17, 0.5, 0), hl(1, 0, 0) - hl(0, 0, 0), [(0, 0.0), (0, 0.075), (0.03, 0.09), (0.06, 0.062), (0.17, 0.055), (0.28, 0.062), (0.31, 0.09), (0.34, 0.075), (0.34, 0.0)], METAL, 'hand.r', 10); [ring(m.bits, hl(d, 0.5, 0), hl(1, 0, 0) - hl(0, 0, 0), 0.058, 0.03, 0.016, TRIM, 'hand.r', sides=10) for d in (-0.05, 0.05)]; ring(m.bits, hl(0, -0.15, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.024, 0.05, 0.016, TRIM, 'hand.r', sides=10)
def pleats(b): a = np.arctan2(b.x, -b.y); o = mix(cloth(b, MOSSG), cloth(b, c(98, 104, 44)), ss(0.3, 0.8, np.sin(a * 12))); o = o * (1 - 0.4 * ss(0.75, 1, np.sin(a * 24 + 1.0))); return mix(o, cloth(b, c(66, 52, 96)), ss(0.02, 0.012, np.abs(b.z - 0.135)))
EMB = lambda b: vines(b, c(34, 58, 48), c(112, 158, 92), b.x + b.y * 0.6, b.z)
GHOST('condemnedcleric', 'human', 'knight', _, lambda b: np.where(b.ax < bh('lowerarm.l').x + 0.16, cloth(b, SLATE) * (1 - 0.15 * ss(0.5, 1, np.sin(b.ax * 48))), flesh(b)), lambda b: np.where(b.z > b.man.CH.z + 0.1 - 0.25 * np.clip(0.12 - np.abs(b.ax - 0.1), 0, 0.12) * (b.y < 0), EMB(b), cloth(b, SLATE) * (1 - 0.18 * ss(0.5, 1, np.sin(b.z * 30 - 16 * b.ax)))), MOSSG, None, bald=True, hairs=(196, 118, 26), waist=0.1, CLOTH=pleats, CLOTH2_=lambda b: mix(cloth(b, REDM), cloth(b, c(96, 10, 14)), ss(0.4, 0.9, np.sin(np.arctan2(b.x, -b.y) * 9))), VEST=EMB, FIN=c(66, 150, 110), SASH=lambda b: vines(b, c(26, 34, 34), c(150, 168, 146), np.arctan2(b.x, -b.y) * 0.24, b.z, 1.3), STRAP=c(40, 34, 46), TRIM=GOLDEN, METAL=shine(176, 180, 190), SOLE=c(108, 108, 114), WOOD=c(70, 48, 40))
def _(m):      # Condemned Acolyte: a figured headband, winged shoulders of blue between gold rims, a blue tunic buckled down the front with gold bars over grey plates, long tails cut to points over a white skirt hemmed in gold, blue bracers with gold points, dark gloves, a broad dagger
    headband(m, FUR, 0.09, 0.055, 0.164, 0.186)
    for s, x in SIDES:
        u = bh(f'upperarm.{x}')
        for i, (z0, x0, L, w, drop, pid) in enumerate(((0.0, 0.05, 0.25, 0.2, 0.15, VEST), (0.055, 0.03, 0.25, 0.195, 0.09, CREST), (0.11, 0.0, 0.24, 0.18, 0.03, VEST))):      # three lapped, each an arch front to back drawn out to a point
            P = lambda t, v, k=0.0: u + V((s * (x0 + L * t * (1 - 0.32 * abs(v) ** 1.3)), 0.01 + w * v * (1 - 0.18 * t), z0 + 0.075 + 0.05 * math.sin(2.4 * t) - drop * t * t - 0.1 * abs(v) ** 2 + k)); T, U = np.linspace(0, 1, 6), np.linspace(-1, 1, 9); vs = [P(t, v, k) for k in (0.0, -0.022) for t in T for v in U]; q = len(U); h = len(T) * q
            fs = [f for a in range(len(T) - 1) for b_ in range(q - 1) for k in (a * q + b_,) for f in ((k, k + q, k + q + 1, k + 1), (k + h, k + h + 1, k + h + q + 1, k + h + q))]; e = [(a * q, a * q + q) for a in range(len(T) - 1)] + [(a * q + q - 1 + q, a * q + q - 1) for a in range(len(T) - 1)] + [(h - q + b_, h - q + b_ + 1) for b_ in range(q - 1)]; fs += [(a, b_, b_ + h, a + h) for a, b_ in e]
            fs = fs if s > 0 else [f[::-1] for f in fs]; m.bits.add(vs, fs, pid, [0.45 + 0.4 * abs(v) ** 2 + 0.2 * t for k in (0, 1) for t in T for v in U], 'chest'); cord(m, [P(t, -1, 0.004) for t in T] + [P(1, v, 0.004) for v in U[1:-1]] + [P(t, 1, 0.004) for t in T[::-1]], 0.013, TRIM, 'chest', n=34, sides=5); cord(m, [P(t, 0, 0.004) for t in T], 0.008, TRIM, 'chest', n=8, sides=5)
        slab(m, [(u.x + s * a, u.z + z) for a, z in ((-0.045, 0.06), (0.0, 0.05), (0.01, 0.215), (-0.05, 0.225))][::s], u.y - 0.14, u.y + 0.14, TRIM, 'chest', 0.9)      # the gold wall at the neck
        m.cuff(f'lowerarm.{x}', 0.02, 0.72, 0.05, 0.026, CREST, th=0.03, sides=14); rings(m, f'lowerarm.{x}', (0.04, 0.7), 0.045, 0.03, 0.02, TRIM, 14); [cord(m, [m.on(f'lowerarm.{x}', t)[0] + V((0, -math.cos(a) * (m.on(f'lowerarm.{x}', t)[2] + 0.055), math.sin(a) * (m.on(f'lowerarm.{x}', t)[2] + 0.055))) for t, a in ((0.1, -0.6), (0.45, 0.1), (0.1, 0.8))], 0.009, TRIM, f'lowerarm.{x}', n=9, sides=5)]
    F = lambda x, z: (m.front(x, z) or m.CH) + V((0, -0.026, 0)); [cord(m, [F(0.032 * s, z) for z in np.linspace(m.CH.z + 0.14, m.HP.z + 0.2, 8)], 0.014, TRIM, 'chest', n=14, sides=5) for s in (1, -1)]
    for z in np.linspace(m.CH.z + 0.1, m.HP.z + 0.23, 4): slab(m, [(-0.05, z - 0.016), (0.05, z - 0.016), (0.05, z + 0.016), (-0.05, z + 0.016)], F(0, z).y - 0.02, F(0, z).y + 0.02, TRIM, 'chest' if z > m.SP.z + 0.05 else 'spine', 0.95)
    for s in (1, -1): cord(m, [F(0.055 * s, m.CH.z + 0.1), F(0.13 * s, m.CH.z + 0.03), F(0.19 * s, m.CH.z + 0.05)], 0.011, TRIM, 'chest', n=9, sides=5); cord(m, [F(0.05 * s, m.CH.z - 0.14), F(0.13 * s, m.CH.z - 0.16), F(0.19 * s, m.CH.z - 0.12)], 0.01, TRIM, 'chest', n=9, sides=5)
    gown_(m, 0.1, 0.36, CLOTH, 0.05, 11, 0.1, 0.22); girt(m, SASH, TRIM, 0.09, 0.1, 0.1, TRIM); [cord(m, [(m.at(a, m.HP.z + z)[0] or m.HP) + (m.at(a, m.HP.z + z)[1] or V((0, 0, 0))) * 0.05 for a in np.linspace(0, math.tau, 25)], 0.009, TRIM, 'hips', n=36, sides=5) for z in (0.047, 0.133)]
    shoes(m, SOLE, 1.02); hl = N.slot('r'); N.haft(m.bits, hl, -0.08, 0.06, 0.02, STRAP, 'hand.r'); m.blade(hl, [(-0.08, 0.08, 0.06), (-0.075, 0.075, 0.09)], TRIM, th=0.03); m.blade(hl, [(-0.045, 0.045, 0.09), (-0.06, 0.06, 0.2), (-0.045, 0.045, 0.34), (0.0, 0.004, 0.46)], METAL, th=0.022)
def tails(b):      # blue tails parted down the middle to a point each side, a gold band and a dark line round them, over white gathered cloth with a leafed gold hem
    z = b.z - b.man.HP.z; a = np.abs(np.arctan2(b.x, -b.y)); a = np.minimum(a, np.pi - a); low = -0.27 + 0.13 * np.abs(a - 0.85); inn = 0.1 + 1.7 * np.clip(0.06 - z, 0, 1) ** 1.2; d = np.minimum(z - low, (a - inn) * 0.3); w = cloth(b, c(226, 220, 206)) * (1 - 0.3 * ss(0.5, 1, np.sin(np.arctan2(b.x, -b.y) * 26)))
    leaf = np.abs(np.sin(np.arctan2(b.x, -b.y) * 22 + 1.2 * np.sin(b.z * 60))); w = np.where(b.z < 0.17, mix(cloth(b, c(96, 60, 14)), cloth(b, GOLDC), ss(0.35, 0.6, leaf)), w); w = mix(w, cloth(b, GOLDC), ss(0.012, 0.006, np.abs(b.z - 0.17)))
    o = mix(w * (1 - 0.35 * ss(-0.05, 0.0, d)), cloth(b, c(20, 84, 116)), ss(-0.004, 0.004, d)); o = mix(o, cloth(b, GOLDC), ss(0.028, 0.022, d) * ss(-0.004, 0.004, d)); return mix(o, cloth(b, c(150, 90, 20)), ss(0.008, 0.004, np.abs(d - 0.048)))
def sacredtop(b): t = b.z - b.man.CH.z; o = cloth(b, c(18, 88, 122)); o = mix(o, cloth(b, c(12, 48, 74)), ss(0.04, 0.0, np.abs(t + 0.15))); pl = np.minimum(np.minimum(b.ax - 0.05, 0.185 - b.ax), np.minimum(t + 0.135 + 0.12 * (b.ax - 0.05), 0.02 - 0.25 * np.abs(b.ax - 0.12) - t)); o = np.where(b.y < 0, mix(o, cloth(b, c(134, 136, 140)) * (0.8 + 0.5 * np.clip(pl * 12, 0, 1)), ss(-0.002, 0.004, pl)), o); o = mix(o, cloth(b, GOLDC), ss(0.009, 0.005, np.abs(pl)) * (b.y < 0)); return np.where((b.y < 0) & (b.ax < 0.5 * (t - 0.1)), flesh(b), o)
GHOST('condemnedacolyte', 'human', 'knight', _, lambda b: np.where(b.ax < bh('lowerarm.l').x + 0.02, flesh(b), cloth(b, c(70, 46, 34))), sacredtop, c(226, 220, 206), c(64, 42, 32), hairs=(224, 160, 40), waist=0.1, last=lambda b, m, o: np.where((b.ax < bh('upperarm.l').x + 0.05) & (b.z > m.HP.z + 0.1) & (b.z < bh('upperarm.l').z + 0.16) | (b.z > m.HP.z + 0.1) & (b.z < bh('upperarm.l').z - 0.13), sacredtop(b), o), CLOTH=tails, VEST=c(76, 172, 190), CREST=c(24, 74, 124), SASH=c(196, 140, 30), FUR=lambda b: vines(b, c(134, 156, 164), c(190, 206, 212), np.arctan2(b.x, -b.y) * 0.16, b.z, 1.5), TRIM=shine(236, 178, 50), METAL=shine(150, 152, 160), SOLE=c(82, 46, 34), STRAP=c(60, 36, 28))
def _(m):      # Writhing Mage: a pale jewelled band on her brow, an open grey robe with peaked shoulders and a stiff collar over a paler gown, a figured girdle, a pointed clasp, chased hems, an ornate staff
    headband(m, FUR, 0.1, 0.045, 0.155, 0.181); m.ball(m.hp(0, -0.188, 0.083), (0.026, 0.016, 0.026), GEM, 'head', g=1); bust(m, VEST); fr = lambda x, z: (m.front(x, z) or m.CH) + V((0, -0.012, 0))
    for s, x in SIDES:
        u = bh(f'upperarm.{x}'); [m.tg(u + V((-0.05 * s, y, 0.02)), (0.9 * s, 0.25 * q, 0.62), 0.24, 0.15, VEST, 'chest', flat=0.4, rings=6) for y, q in ((0.0, 0),)]; m.ball(u + V((0.01 * s, 0, 0.0)), (0.125, 0.125, 0.09), VEST, 'chest', g=0.6); m.tg(m.HD + V((0.09 * s, 0.05, -0.12)), (0.75 * s, 0.1, 0.62), 0.2, 0.12, VEST, 'chest', flat=0.35, rings=5); cord(m, [u + V((0.02 * s, -0.1, 0.06)), u + V((0.13 * s, -0.03, 0.125)), u + V((0.16 * s, 0, 0.17))], 0.008, FUR, 'chest', n=8, sides=5)
        cord(m, [m.HD + V((0.1 * s, -0.02, -0.09)), fr(0.085 * s, m.CH.z + 0.08), fr(0.04 * s, m.CH.z + 0.02) + V((0, -0.02, 0)), fr(0.032 * s, m.CH.z - 0.04) + V((0, -0.034, 0)), fr(0.034 * s, m.CH.z - 0.09) + V((0, -0.016, 0)), fr(0.04 * s, m.SP.z + 0.06), fr(0.045 * s, m.HP.z + 0.15)], 0.011, FUR, 'chest', n=26, sides=5); m.cuff(f'lowerarm.{x}', 0.62, 0.96, 0.02, 0.032, SASH, th=0.022, sides=13); rings(m, f'lowerarm.{x}', (0.6, 0.96), 0.03, 0.018, 0.014, FUR, 13)
    gown_(m, 0.07, 0.38, CLOTH, 0.025, 8, 0.12, 0.25); m.belt(0.1, 0.085, SASH, th=0.035); [cord(m, [(m.at(a, m.HP.z + z)[0] or m.HP) + (m.at(a, m.HP.z + z)[1] or V((0, 0, 0))) * 0.042 for a in np.linspace(0, math.tau, 25)], 0.008, FUR, 'hips', n=36, sides=5) for z in (0.066, 0.134)]
    f = (m.front(0, m.HP.z + 0.09) or m.HP) + V((0, -0.06, 0)); slab(m, [(-0.05, f.z), (0.0, f.z - 0.1), (0.05, f.z)], f.y - 0.02, f.y + 0.02, FUR, 'hips', 0.9); shoes(m, SOLE, 0.9)
    hl = m.staff(-0.95, 0.72, 0.022, WOOD); T = lambda t: hl(0, t, 0); [cord(m, [hl(0, 0.7, 0), hl(0.13 * math.cos(a), 0.83, 0.13 * math.sin(a)), hl(0.1 * math.cos(a), 1.0, 0.1 * math.sin(a)), hl(0.0, 1.1, 0.0)], 0.016, TRIM, 'hand.r', n=10, sides=5) for a in np.linspace(0, math.tau, 5)[:-1]]; m.ball(T(0.9), 0.065, GEM, 'hand.r', g=1, seg=10, rings=8); [ring(m.bits, T(y), hl(0, 1, 0) - hl(0, 0, 0), 0.024, 0.06, 0.016, TRIM, 'hand.r', sides=10) for y in (0.68, 0.25, -0.35, -0.9)]
def magegown(b):      # a pale panel down the front, narrow at the clasp, chased bands at the foot of the robe either side of it
    z = b.z; w = 0.06 + 0.12 * np.clip((b.man.HP.z - z) / 0.7, 0, 1); f = b.y < 0; o = cloth(b, c(150, 148, 158)) * (1 - 0.18 * ss(0.5, 1, np.sin(b.ax * 60))); chase = vines(b, c(110, 108, 122), c(206, 202, 206), b.x + b.y, z, 1.1); o = np.where((z < 0.27) & (z > 0.13), chase, o); o = mix(o, cloth(b, c(198, 184, 192)), ss(0.01, 0.005, np.minimum(np.abs(z - 0.27), np.abs(z - 0.12)))); p = cloth(b, c(200, 194, 186)) * (1 - 0.16 * ss(0.5, 1, np.sin(b.ax * 90))); return np.where(f & (b.ax < w), p, np.where(f & (b.ax < w + 0.018), cloth(b, c(206, 190, 200)), o))
def magetop(b): t = b.z - b.man.CH.z; v = 0.045 + 0.5 * np.clip(t - 0.04, 0, 0.2); return np.where((b.y < 0) & (b.ax < v), np.where(b.ax < 0.6 * (t - 0.06), flesh(b), cloth(b, c(204, 198, 192))), cloth(b, c(156, 154, 164)))
GHOST('writhingmage', 'human', 'mage', _, lambda b: np.where(b.ax < bh('hand.l').x - 0.02, cloth(b, c(156, 154, 164)), flesh(b)), magetop, c(150, 148, 158), None, hairs=(112, 58, 30), waist=0.1, CLOTH=magegown, CLOTH2_=c(178, 174, 182), VEST=c(170, 168, 178), FUR=c(182, 196, 214), SASH=lambda b: vines(b, c(96, 94, 108), c(202, 198, 202), np.arctan2(b.x, -b.y) * 0.2, b.z, 1.4), SOLE=c(104, 104, 112), TRIM=shine(178, 160, 110), GEM=((50, 90, 130), (120, 180, 220), (230, 245, 255)), WOOD=c(94, 66, 48))


if __name__ == '__main__':
    for f in (sys.argv[-1].split(',') if sys.argv[-1] != 'all' else FORMS): D.__dict__['FORM'] = f; F.__dict__['FORM'] = f; globals()['FORM'] = f; FORMS[f]()
