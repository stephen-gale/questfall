# The old world's beast-folk, made again to WoW's own proportions (Steve, 2026-12-23: every older mob held against a large picture of
# its own): all of them hunched, the hump of the back their highest point and the head thrust out low before it. oldhides.py has the
# tauren, quilboar, ogres, moonkin and murlocs.
#
#   gnoll           Riverpaw Gnoll: cream and spotted, a dark crest, a spiked shoulder, green bracers and breeches, a broad blade
#   gnollmystic     Riverpaw Mystic: a green hood over the eyes, strung teeth, a bone shoulder, a long green cloth, a wand of bone
#   gnollbrute      Redridge Brute: orange crest and mask, a spiked steel shoulder and collar, blue breeches, an iron maul
#   slaveworker     the Slave Workers of the Searing Gorge: orange, a black crest, a buckled strap across a bare chest, empty hands
#   kobold          Kobold Miner: pink snout and whiskers, a ruff, a candle, red gloves and breeches, a great yellow pack, a pick
#   rockcaller      Kobold Geomancer: blue dungarees, dark gloves, a dark beard, a stick
#   furbolg         Thistlefur Avenger: shaggy brown, blue feathers bound at the ears, a necklace of claws, a teal cloth. Coat: deadwood
#   furbolgshaman   Thistlefur Shaman: pale, dark feathers, red cords, a totem staff
#   trogg           Stonesplinter Trogg: crouched, a great scowling face, tufts of dark hair, long arms, a stone-headed club
#   troggcaster     Stonesplinter Geomancer: the same folk in blue-grey and white
#
#   python scripts/blender/oldbeasts.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldtrolls import *
from oldtrolls import FORMS as _C, make, pauldron, wraps, tatters, pal, unpack
from karafolk import muscle, coated, goatlegs
from oldwilds import tailbones, rekey, FORMS as _D
_C.clear(); _D.clear(); FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
NOSE, WAX, FLAME, GEAR, PAW, TOOTH, STONE = 42, 43, 44, 45, 46, 47, 48
one_ = lambda b, *c: rgb(*c) * one(b)
IV = lambda b: b.horn(rgb(170, 146, 100), rgb(238, 226, 192), rgb(255, 252, 238))

def teeth(m, x, y, z, n, L, w, up=True, curve=0.5, pid=TOOTH):      # a row of them round a jaw's front, from (±x, y back) to the middle
    for k in range(n): u = 2 * k / (n - 1) - 1; m.tg(m.hp(x * u, y + curve * x * u * u, z), (0.15 * u, -0.12, 1 if up else -1), L * (1 + 0.5 * (abs(abs(u) - 0.6) < 0.16)) * m.hs, w * m.hs, pid, rings=3, sides=5)
def locks(m, bone, ts, L, w, pid=FUR, n=7, a0=0.0, a1=math.tau, out=0.55, down=0.75, part=None, sink=0.82):      # fur lying down a limb in rows
    for i, t in enumerate(ts):
        c, d, r = m.on(bone, t); u, v = K.frame(d)
        for j in range(n): a = a0 + (a1 - a0) * (j + 0.5 * (i % 2)) / n; q = u * math.cos(a) + v * math.sin(a); m.tg(c + q * r * sink, q * out + d * down, L * (1 + 0.2 * math.sin(3 * j + i)), w, pid, bone, part=part or m.hair, flat=0.45, rings=4)
def shank(m, x, t):      # the shin's own middle at t, knees on and heels back, and the way it runs
    la, le = bh(f'lowerleg.{x}'), bt(f'lowerleg.{x}'); s = 1 if x == 'l' else -1; g = m.digi_; a, b = la + V((0.02 * s, -0.02 - 0.1 * g, 0)), le + V((0, 0.09 * g, 0)); c = a.lerp(b, t); d = (b - a).normalized(); u, v = K.frame(d); far = [(p - c).length for q in np.linspace(0, 6.28, 9)[:-1] for p in (K.hit(m.LT[x], c + (u * math.cos(q) + v * math.sin(q)) * 0.6, -(u * math.cos(q) + v * math.sin(q)))[0],) if p]; return c, d, min(0.2, sorted(far)[len(far) // 2] if far else 0.1)
def shins_(m, x, ts, pid, h=0.07, out=0.012): [ring(m.bits, c, (d + V((0.12 * (-1) ** i, 0.1, 0.05))).normalized(), r + out, h, 0.018, pid, f'lowerleg.{x}', sides=12, bulge=0.008) for i, t in enumerate(ts) for c, d, r in (shank(m, x, t),)]
def spots(b, scale, r=0.3, seed=5):      # round spots, one to a cell of a jittered grid
    P = b.pos * scale; ip = np.floor(P).astype(np.int32); lat = np.random.default_rng(seed).random((16, 16, 16, 3)).astype(np.float32); f = np.full(P.shape[:2], 9.0, np.float32)
    for d in np.ndindex(3, 3, 3): c = ip + np.array(d, np.int32) - 1; f = np.minimum(f, np.sqrt(((c + 0.2 + 0.6 * lat[c[..., 0] % 16, c[..., 1] % 16, c[..., 2] % 16] - P) ** 2).sum(-1)))
    return ss(r + 0.06, r - 0.04, f)[..., None]
def backline(m, n=9, a=0.2, b=1.0):      # points down the middle of the back from nape to waist: (skin, way out)
    out = []
    for i in range(n):
        o = m.HD.lerp(m.SP, a + (b - a) * i / (n - 1)); d = V((0, 0.8, 0.75 - 0.6 * i / (n - 1))).normalized(); p = K.hit(m.btree, o + d * 3, -d)[0]
        if p: out.append((p, d))
    return out


# ---- Gnolls ----
GN = dict(leg=2.35, sh=0.42, arm=1.72, w=1.08, ak=0.98, lk=0.8, hk=1.5, fk=1.75, waist=0.7, toes=3, fingers=3, wide=1.5, digi=0.75, hump=1.5, bend={'spine': 12, 'chest': 30, 'head': -30})
def hyena(m, k=1.45, at=(0, -0.32, -0.12)):
    def sculpt(hb):
        hb(0, 0.05, 0.04, 0.14, 1.0, 1.1, 1.0); hb(0, -0.07, 0.02, 0.1, 1.0, 1.15, 0.8); hb(0, -0.17, -0.01, 0.08, 1.12, 1.2, 0.8); hb(0, -0.26, -0.01, 0.064, 1.25, 0.95, 0.85); hb(0, -0.1, -0.125, 0.08, 1.12, 1.5, 0.5); hb(0, -0.2, -0.142, 0.062, 1.25, 1.25, 0.55); hb(0, 0.0, -0.08, 0.1, 1.1, 1, 0.8)
        for s in (1, -1): hb(0.058 * s, -0.075, 0.075, 0.04, 1.2, 1.0, 0.7); hb(0.06 * s, -0.125, 0.035, 0.024, 1.1, 0.9, 0.9, neg=True); hb(0.1 * s, 0.0, -0.03, 0.06)
        hb(0, -0.2, -0.068, 0.06, 1.7, 1.5, 0.42, neg=True, stiff=4)
    m.head(at, sculpt, k, ratio=0.22, smooth=2); hp = m.hp; m.eyes(0.056, 0.04, (0.021, 0.012, 0.014), -0.35); m.ball(hp(0, -0.3, 0.014), tuple(q * k for q in (0.036, 0.026, 0.024)), NOSE, 'head', g=0.7); m.ball(hp(0, -0.15, -0.068), tuple(q * k for q in (0.066, 0.1, 0.03)), MOUTH, 'head', g=0)
    teeth(m, 0.074, -0.275, -0.038, 9, 0.05, 0.022, False, 0.95); teeth(m, 0.07, -0.25, -0.122, 9, 0.05, 0.022, True, 0.95)
    for s in (1, -1): m.tg(hp(0.088 * s, 0.05, 0.11), (0.75 * s, 0.35, 0.9), 0.19 * k, 0.08 * k, HEAD, flat=0.4, rings=7, sides=8, profile=lambda t: 0.75 + 0.6 * t - 1.3 * t ** 2.4)
def gcrest(m, L=0.36, k0=0.0):      # the mane from brow over nape and hump
    [m.tg(m.hp(0.022 * j, 0.02 + 0.045 * i, 0.15 - 0.012 * i), (0.22 * j, 0.55, 1), L * (0.55 + 0.1 * i), 0.07, HAIR, part=m.hair, flat=0.5, rings=5) for i in range(4) for j in (-1, 0, 1)]
    for i, (p, d) in enumerate(backline(m, 9, k0, 0.8)): [m.tg(p + V((0.045 * j, 0, -0.03)), d + V((0.22 * j, 0.5, 0.15)), L * (1 - 0.06 * i) * (1 - 0.2 * abs(j)), 0.095, HAIR, 'chest' if i < 7 else 'spine', part=m.hair, flat=0.5, rings=5) for j in (-1, 0, 1)]
def gnoll_(name, kind, coat, big=1.0, boss=None, over=None):      # boss, over: what a named one wears, and his colours over these (oldchiefs.py)
    m = make(name, {**GN, 'w': GN['w'] * big, 'ak': GN['ak'] * big}); m.digi_ = GN['digi']; tg, HP, SP, CH, HD = unpack(m); hyena(m); gcrest(m, 0.34 if kind != 'mystic' else 0.3); hp = m.hp; k = m.hs
    m.belt(0.06, 0.08, LEATHER, th=0.035); m.claws(0.13, 0.042, n=3, spread=0.13); m.toeclaws(0.12, 0.055, 3)
    for s, x in SIDES:
        shins_(m, x, (0.4, 0.56, 0.72, 0.88), CORD); locks(m, f'lowerarm.{x}', (0.05, 0.25) if kind != 'mystic' else (0.0,), 0.16, 0.07, n=6); locks(m, f'lowerleg.{x}', (0.1, 0.3), 0.16, 0.075, n=6)
        if kind != 'mystic':
            m.cuff(f'lowerarm.{x}', 0.42, 1.02, 0.03, 0.055, CLOTH, th=0.03); rings(m, f'lowerarm.{x}', (0.45, 0.97), 0.045, 0.055, 0.022, LEATHER, 13); c, d, r = m.on(f'lowerarm.{x}', 0.72); m.ball(c + V((0, -0.35, 0.95)).normalized() * (r + 0.05), (0.07, 0.07, 0.02), TRIM, f'lowerarm.{x}', rot((1, 0, 0), 0.35), 0.8)
            m.cuff(f'upperleg.{x}', 0.1, 0.9, 0.025, 0.06, HIDE, th=0.025); tatters(m, HIDE, 0.9, 'upperleg', L=0.12)
        else: rings(m, f'lowerarm.{x}', (0.45, 0.62, 0.8, 0.96), 0.03, 0.04, 0.022, LEATHER, 13); [tg(c + (u_ * math.cos(a) + v_ * math.sin(a)) * (r + 0.05), d * 0.4 + u_ * math.cos(a) + v_ * math.sin(a), 0.09, 0.032, TOOTH, f'lowerarm.{x}', rings=3, sides=5) for t in (0.5, 0.85) for c, d, r in (m.on(f'lowerarm.{x}', t),) for u_, v_ in (K.frame(d),) for a in np.linspace(0, 6.28, 8)[:-1]]
    if kind == 'mystic':
        # the hood: over brow and eyes to the ears, a fold hanging behind
        m.ball(hp(0, 0.01, 0.075), tuple(q * k for q in (0.142, 0.17, 0.112)), CLOTH, 'head', g=0.45, seg=16); ring(m.bits, hp(0, -0.06, 0.045), V((0, -0.35, 1)), 0.128 * k, 0.05, 0.028, CLOTH, 'head', sides=16); [m.ball(hp(0.055 * s, -0.125, 0.045), tuple(q * k for q in (0.024, 0.014, 0.013)), EYE, 'head', g=1) for s in (1, -1)]
        for s in (1, -1): cord(m, [hp(0.1 * s, -0.05, 0.02), hp(0.12 * s, -0.12, -0.12), hp(0.1 * s, -0.16, -0.24)], 0.012, TRIM, 'head'); m.ball(hp(0.1 * s, -0.16, -0.25), 0.028, TOOTH, 'head', g=0.8)
        for i in range(9): a = -1.35 + 2.7 * i / 8; p, q = m.at(a, CH.z + 0.02); p is not None and abs(p.x) < 0.42 and tg(p + q * 0.02, q * 0.3 + V((0, 0, -1)), 0.17, 0.05, TOOTH, 'chest', rings=4)
        N.girdle(m.bits, m.btree, CH.z + 0.01, 0.0, 0.05, 0.03, LEATHER, 'chest', far=0.6); [m.belt(dz, 0.04, CORD, th=0.045) for dz in (0.12, 0.17)]
        f = m.front(0, HP.z + 0.1) or HP; m.ball(f + V((0, -0.05, 0.02)), (0.1, 0.03, 0.1), TRIM, 'hips', g=0.8, seg=14)
        m.skirt(HP.z + 0.05, HP.z - 0.45, 0.25, 0.4, HIDE, wave=0.06, folds=7, legs=0.85, rows=6, gap=0.35); N.panel(m.bits, [f + V((0, -0.06 - 0.04 * t, -0.04 - 0.85 * t)) for t in np.linspace(0, 1, 7)], 0.2, 0.02, CLOTH, 'hips', taper=-0.25)
        u = bh('upperarm.l'); m.shell(1, 'l', (0.06, -0.02, 0.05), (0.22, 0.24, 0.15), BONE, 0.35, 0.75, seg=14); [m.ball(u + V((0.02 + 0.13 * j, -0.2, 0.13 - 0.05 * j)), (0.045, 0.03, 0.04), MOUTH, 'upperarm.l', g=0) for j in (0, 1)]; [tg(u + V((-0.1 + 0.11 * j, -0.02, 0.23 - 0.05 * j)), (0.2 + 0.3 * j, 0.2, 1), 0.22, 0.05, TOOTH, 'upperarm.l') for j in range(4)]
        hl = m.staff(-0.16, 0.55, 0.026, CORD, wob=0.02); m.ball(hl(0, 0.62, 0), (0.05, 0.05, 0.1), GLOW, 'hand.r', g=0.9); ring(m.bits, hl(0, 0.52, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.03, 0.09, 0.02, LEATHER, 'hand.r')
    else:
        m.cuff('upperarm.r', 0.7, 0.95, 0.02, 0.02, LEATHER, th=0.02); cord(m, [(m.front(x_, CH.z - 0.06 + 0.06 * abs(x_)) or CH) + V((0, -0.02, 0)) for x_ in (-0.26, -0.13, 0, 0.13, 0.26)], 0.03, HIDE, 'chest')
        if boss: boss(m)
        elif kind == 'gnoll':
            m.shell(1, 'l', (0.03, 0, 0.03), (0.2, 0.23, 0.13), LEATHER, 0.3, 0.55); [tg(bh('upperarm.l') + V((-0.12 + 0.12 * i, 0.1 * j, 0.18 - 0.05 * i)), (0.1 + 0.4 * i, 0.4 * j, 1), 0.2, 0.06, TOOTH, 'upperarm.l') for i in range(3) for j in (-1, 1)]
            hl = m.staff(-0.17, 0.12, 0.032, LEATHER); m.blade(hl, [(-0.03, 0.13, 0.12), (-0.05, 0.16, 0.18), (-0.05, 0.15, 0.42), (-0.05, 0.19, 0.66), (-0.05, 0.13, 0.78), (0.01, 0.03, 0.9)], METAL, th=0.032)
        else:
            K.lathe(m.bits, HD + V((0, 0.02, -0.12)), V((0, -0.45, 1)), [(0, 0.3), (0.03, 0.33), (0.13, 0.27), (0.13, 0.22)], METAL, 'chest', sides=18); [tg(HD + V((0.31 * math.sin(a), 0.02 - 0.31 * math.cos(a), -0.05 - 0.13 * math.cos(a))), (math.sin(a), -math.cos(a), 0.4), 0.17, 0.055, METAL, 'chest', rings=4) for a in np.linspace(-1.9, 1.9, 7)]
            for i, (ox, oz, q) in enumerate(((0.02, 0.06, 1.0), (0.13, -0.02, 0.9), (0.22, -0.11, 0.78))): m.shell(1, 'l', (ox, 0, oz), (0.22 * q, 0.27 * q, 0.13 * q), METAL, 0.35 + 0.15 * i, 0.55)
            [tg(bh('upperarm.l') + V((0.02 + 0.13 * i, 0.12 * j, 0.24 - 0.09 * i)), (0.3 + 0.4 * i, 0.35 * j, 1), 0.27, 0.07, METAL, 'upperarm.l') for i in range(3) for j in (-1, 1)]
            hl = m.staff(-0.4, 0.75, 0.034, CORD); d = hl(1, 0, 0) - hl(0, 0, 0); lathe(m, hl(-0.26, 0.72, 0), d, [(0, 0), (0.01, 0.13), (0.05, 0.155), (0.09, 0.13), (0.42, 0.13), (0.46, 0.155), (0.51, 0.13), (0.52, 0)], METAL, 'hand.r', 12); [tg(hl(0.0, 0.72, 0) + (hl(0, math.cos(a), math.sin(a)) - hl(0, 0, 0)) * 0.12, hl(0, math.cos(a), math.sin(a)) - hl(0, 0, 0), 0.1, 0.07, METAL, 'hand.r', rings=3, sides=4) for a in (0, 1.57, 3.14, 4.71)]
    q = dict(coat); fu, sp, pale, mask_ = q['fur'], q['spot'], q['pale'], q.get('mask')
    def paint(b):
        cr = HR3(b, pale); fr = HR3(b, fu); back = np.clip(ss(0.35, -0.25, b.front) + ss(0.05, 0.5, b.up), 0, 1) * (b.z > CH.z - 0.1); arm_ = ss(0.3, 0.42, b.ax); f = mix(cr, fr, np.clip(back + arm_ * 0.35, 0, 1)); f = muscle(b, m, f, rgb(*fu[0]), 0.4)
        s_ = spots(b, 7.5, 0.36) * np.clip(back * 1.1 + arm_ * ss(0.1, 0.5, b.up), 0, 1); f = mix(f, rgb(*sp) * b.occ, s_ * 0.9); f = mix(f, rgb(*fu[0]) * b.occ, ss(bh('hand.l').x - 0.25, bh('hand.l').x - 0.05, b.ax) * 0.75)
        HC, h = m.HC, m.hs; hd = mix(cr, fr, ss(0.03, 0.12, b.z - HC.z) * 0.8); hd = mix(hd, HR3(b, mask_), ss(-0.02, 0.05, b.z - HC.z) * 0.9) if mask_ else hd; hd = mix(hd, rgb(*sp) * b.occ, np.clip(ss(HC.y - 0.2 * h, HC.y - 0.27 * h, b.y) * 0.75 + np.exp(-(((b.ax - 0.058 * h) / 0.034) ** 2 + ((b.z - HC.z - 0.04 * h) / 0.026) ** 2)) * (b.front > 0) * 0.85, 0, 1))
        lg = mix(cr, fr, ss(0.5, 0.2, b.z) * 0.9); lg = np.where((b.z > bt('upperleg.l').z + 0.1) & (kind != 'mystic'), C3(b, q['breech']), lg)
        body = np.where(b.z < HP.z + 0.05, C3(b, q['breech']), f)
        return pal(b, m, body, hair=q['crest'], vest=C3(b, q['cloth']), hide=C3(b, q['breech']), legs=lg, head=hd, eye=q.get('eye', (255, 214, 60)), metal=q.get('metal', ((104, 100, 104), (236, 232, 226))), fur=fu, claw=((20, 18, 24), (52, 46, 54), (110, 102, 108)), leather=q.get('leather', ((44, 24, 14), (104, 62, 40), (164, 112, 78))), trim=C3(b, ((56, 34, 22), (132, 84, 56), (206, 156, 112)))) if False else \
            b.layer(body, ((LEGS, lg), (HEAD, hd), (HAIR, HR3(b, q['crest'])), (FUR, cr if kind == 'mystic' else mix(cr, fr, 0.5)), (CLOTH, C3(b, q['cloth'])), (HIDE, C3(b, q['breech'])), (CORD, C3(b, ((70, 48, 36), (138, 104, 82), (196, 164, 136)))), (LEATHER, C3(b, q.get('leather', ((44, 24, 14), (104, 62, 40), (164, 112, 78))))), (TRIM, C3(b, ((64, 40, 28), (146, 98, 68), (216, 170, 128)))), (METAL, MT(b, *q.get('metal', ((104, 100, 104), (236, 232, 226))))), (BONE, C3(b, ((120, 92, 56), (206, 176, 124), (248, 230, 190)))), (TOOTH, IV(b)), (CLAW, b.horn(rgb(20, 18, 24), rgb(56, 50, 58), rgb(120, 112, 118))), (NOSE, one_(b, 26, 18, 22)), (MOUTH, one_(b, 96, 20, 30)), (GLOW, mix(rgb(230, 130, 30), rgb(255, 230, 140), b.g)), (EYE, one_(b, *q.get('eye', (255, 214, 60))))))
    m.paint(FORM, (lambda b: over(b, paint(b))) if over else paint, glow=[EYE] + ([GLOW] if kind == 'mystic' else []), strength=0.5)

@form
def gnoll(): gnoll_('Gnoll', 'gnoll', dict(fur=((70, 40, 22), (152, 104, 66), (206, 162, 116)), pale=((112, 84, 62), (196, 168, 138), (238, 220, 194)), spot=(52, 26, 16), crest=((26, 12, 10), (74, 34, 24), (130, 72, 48)), cloth=((38, 42, 14), (88, 94, 40), (142, 146, 80)), breech=((52, 48, 24), (112, 104, 60), (166, 156, 104))))
@form
def slaveworker():
    def strap(m):      # no plate and no blade: a strap over the left shoulder, buckled at the breast, and the belt's own great buckle
        CH, HP = m.CH, m.HP
        for y, sg in ((-4, 1), (4, -1)):
            pts = [K.hit(m.btree, V((0.3 - 0.62 * t, y, CH.z + 0.2 - 0.5 * t)), V((0, sg, 0)))[0] for t in np.linspace(0, 1, 9)]; pts = [p + V((0, -0.025 * sg, 0)) for p in pts if p is not None]; len(pts) > 2 and cord(m, pts, 0.036, LEATHER, 'chest')
        for x_, z_ in ((0.12, 0.06), (-0.04, -0.07)): p = m.front(x_, CH.z + z_); p is not None and m.ball(p + V((0, -0.05, 0)), (0.04, 0.02, 0.04), METAL, 'chest', g=0.9, seg=8, rings=5)
        f = m.front(0, HP.z + 0.1) or HP; ring(m.bits, f + V((0, -0.06, 0)), V((0, 1, 0)), 0.075, 0.03, 0.022, METAL, 'hips', sides=8)
    gnoll_('Slaveworker', 'gnoll', dict(fur=((84, 36, 8), (196, 104, 34), (244, 164, 78)), pale=((104, 70, 40), (190, 142, 94), (236, 202, 154)), spot=(44, 18, 8), crest=((14, 12, 14), (44, 42, 46), (112, 110, 114)), cloth=((100, 84, 64), (190, 174, 148), (238, 228, 206)), breech=((44, 36, 8), (108, 92, 30), (168, 150, 70)), leather=((52, 16, 8), (120, 50, 28), (180, 96, 62))), boss=strap)
@form
def gnollmystic(): gnoll_('Gnollmystic', 'mystic', dict(fur=((60, 38, 26), (138, 102, 74), (194, 160, 126)), pale=((104, 88, 74), (184, 168, 148), (232, 220, 202)), spot=(50, 28, 20), crest=((30, 14, 8), (84, 40, 22), (150, 82, 44)), cloth=((36, 62, 18), (92, 134, 52), (160, 192, 104)), breech=((50, 44, 28), (106, 94, 64), (158, 144, 106)), leather=((40, 34, 16), (96, 84, 48), (156, 140, 92))))
@form
def gnollbrute(): gnoll_('Gnollbrute', 'brute', dict(fur=((92, 34, 12), (190, 92, 42), (238, 150, 88)), pale=((116, 78, 56), (204, 164, 132), (244, 218, 190)), spot=(56, 24, 14), crest=((84, 20, 8), (196, 66, 26), (246, 132, 64)), mask=((120, 40, 10), (222, 104, 40), (252, 172, 100)), cloth=((58, 36, 26), (120, 84, 64), (178, 138, 110)), breech=((18, 40, 62), (54, 92, 124), (110, 150, 180)), metal=((92, 92, 104), (226, 228, 236)), eye=(110, 220, 255)), 1.1)


# ---- Kobolds ----
KB = dict(leg=1.35, sh=0.34, arm=1.5, w=0.96, ak=0.74, lk=0.95, hk=1.65, fk=1.75, waist=1.0, toes=2, fingers=3, wide=1.5, digi=0.5, hump=0.7, belly=0.55, bend={'spine': 14, 'chest': 30, 'head': -26})
def kobold_(name, cloth, glove, pack, ruff, caster):
    TL = [(0, 0.16, 1.0), (0.05, 0.42, 0.72), (0.18, 0.64, 0.75), (0.3, 0.78, 1.2), (0.34, 0.86, 1.8)]
    m = make(name, KB, bones=tailbones(TL)); m.digi_ = KB['digi']; tg, HP, SP, CH, HD = unpack(m); k = 1.72
    def sculpt(hb):      # long from brow to nose and drooping, the nose broad and flared, the jaw full of teeth under it
        hb(0, 0.06, 0.07, 0.12, 1.0, 1.1, 1.0); hb(0, -0.05, 0.04, 0.095, 0.95, 1.2, 0.95); hb(0, -0.14, -0.02, 0.09, 0.98, 1.1, 0.95); hb(0, -0.21, -0.06, 0.082, 1.25, 1.0, 0.95); hb(0, -0.12, -0.125, 0.07, 1.1, 1.4, 0.55); hb(0, -0.2, -0.155, 0.058, 1.35, 1.1, 0.5)
        for s in (1, -1): hb(0.056 * s, -0.27, -0.045, 0.044, 1.1, 0.9, 1.05); hb(0.066 * s, -0.045, 0.095, 0.036, 1.1, 1, 0.8); hb(0.07 * s, -0.095, 0.055, 0.024, neg=True); hb(0.085 * s, 0.0, -0.03, 0.055)
        hb(0, -0.2, -0.125, 0.055, 1.6, 1.2, 0.35, neg=True, stiff=4)
    m.head((0, -0.26, -0.08), sculpt, k, ratio=0.2, smooth=2); hp = m.hp; m.eyes(0.066, 0.06, (0.02, 0.012, 0.018), -0.2)
    for s in (1, -1):
        m.ball(hp(0.06 * s, -0.309, -0.048), tuple(q * k for q in (0.014, 0.01, 0.02)), MOUTH, 'head', g=0); tg(hp(0.09 * s, 0.05, 0.1), (1.0 * s, 0.45, 0.3), 0.17 * k, 0.1 * k, HEAD, flat=0.35, rings=7, sides=8, profile=lambda t: 0.8 + 0.7 * t - 1.45 * t ** 2.4); tg(hp(0.105 * s, 0.032, 0.115), (1.0 * s, 0.4, 0.3), 0.12 * k, 0.06 * k, MOUTH + 40, flat=0.35, rings=6, profile=lambda t: 0.8 + 0.7 * t - 1.45 * t ** 2.4)
        [tg(hp(0.06 * s, -0.22, -0.06 - 0.015 * j), (1 * s, -0.1 + 0.12 * j, 0.32 - 0.22 * j), 0.27 * k, 0.012 * k, CORD, rings=6, sides=4, bend=V((0, 0, -1)), bendk=0.4) for j in range(4)]
    m.ball(hp(0, -0.19, -0.125), tuple(q * k for q in (0.075, 0.07, 0.02)), MOUTH, 'head', g=0); teeth(m, 0.07, -0.26, -0.108, 8, 0.036, 0.022, False, 0.6); teeth(m, 0.066, -0.245, -0.145, 8, 0.032, 0.022, True, 0.6)
    [tg(hp(0.026 * j, -0.17 + 0.012 * j * j * 0.5, -0.165), (0.15 * j, -0.15 if i == 0 else 0.25, -1), (0.23 - 0.02 * abs(j)) * k, 0.042 * k, HAIR, part=m.hair, flat=0.5, rings=5) for i in (0, 1) for j in (-4, -3, -2, -1, 0, 1, 2, 3, 4)]
    # the candle on its melted foot
    c = hp(0, 0.02, 0.18); lathe(m, c, V((0, -0.05, 1)), [(0, 0.1), (0.03, 0.09), (0.05, 0.05), (0.19, 0.045), (0.21, 0.03), (0.19, 0.0)], WAX, 'head', 10); [tg(c + V((0.045 * math.sin(a), -0.045 * math.cos(a), 0.17)), (0.1 * math.sin(a), -0.1 * math.cos(a), -1), 0.13, 0.03, WAX, rings=4, sides=5) for a in (0.4, 2.3, 4.4)]; tg(c + V((0, 0, 0.2)), (0, 0, 1), 0.17, 0.06, FLAME, rings=6, profile=lambda t: 0.4 + 2.2 * t - 2.6 * t * t)
    # the pack: as big as he is, humped over his back, strapped and patched
    p0 = backline(m, 5, 0.0, 1.0); o = CH.lerp(HD, 0.5) + V((0, 0.33, 0.12)); m.ball(o, (0.33, 0.27, 0.36), GEAR, 'chest', rot((1, 0, 0), 0.45), 0.5, 18, 12, lump=0.05); ring(m.bits, o + V((0, 0.02, 0.15)), V((0, 0.42, 1)), 0.3, 0.06, 0.03, LEATHER, 'chest', sides=18); [ring(m.bits, o + V((0.14 * s, 0, 0)), V((1, 0, 0)), 0.31, 0.05, 0.03, LEATHER, 'chest', sides=18) for s in (1, -1)]; m.ball(o + V((0.0, 0.15, 0.24)), (0.13, 0.07, 0.1), LEATHER, 'chest', g=0.6)
    for s, x in SIDES:
        cord(m, [HD + V((0.17 * s, 0.14, 0.08)), HD + V((0.2 * s, -0.04, 0.06)), (m.front(0.18 * s, CH.z) or CH) + V((0, -0.03, 0)), (m.front(0.15 * s, SP.z + 0.05) or SP) + V((0, -0.03, 0))], 0.036, cloth and CLOTH, 'chest')
        m.cuff(f'lowerarm.{x}', 0.35, 1.0, 0.09, 0.02, TEAL, th=0.03, sides=13); m.cuff(f'lowerarm.{x}', 0.28, 0.44, 0.1, 0.1, TEAL, th=0.045, sides=13); h, e = bh(f'hand.{x}'), bt(f'hand.{x}'); m.claws(0.06, 0.045, n=3, spread=0.12) if s > 0 else None
        tatters(m, CLOTH, 0.1 if not caster else 0.5, 'lowerleg' if caster else 'lowerleg', L=0.1); f = bh(f'foot.{x}'); [m.ball((f.x + 0.13 * j, f.y - 0.36, 0.085), (0.1, 0.08, 0.07), CLAW, f'toes.{x}', g=0.6) for j in (-0.5, 0.5)]; shins_(m, x, (0.7, 0.86), LEATHER)
    m.belt(0.02, 0.07, LEATHER, th=0.035); [m.ball(p + q * 0.03, 0.035, METAL, 'spine', g=1) for a in (-0.42, 0.42) for p, q in (m.at(a, SP.z + 0.07),) if p is not None]
    P = [HP + V((TL[i][0], TL[i][1], (TL[i][2] - 1) * HP.z)) for i in range(5)]; pipe(m, [curve_(P, i / 19) for i in range(20)], lambda t: 0.042 * (1 - 0.65 * t) * (1 + 0.1 * (i_ % 2 if False else math.sin(t * 90) > 0)), PAW, [f'tail_{i}' for i in range(4)], sides=7)
    for c_, a, k_ in (('Idle', 9, 1), ('Running_A', 16, 1), ('Hit_A', 14, 0.5), ('Death_A', 6, 0.5)): O.key(c_, lambda t, a=a, k=k_: {f'tail_{i}': ((0, 0, 1), a * (0.5 + 0.3 * i) * O.S(t, k, -0.12 * i)) for i in range(4)})
    if caster: m.staff(-0.45, 0.62, 0.032, CORD, wob=0.05); hl = N.slot('r'); m.ball(hl(0, 0.68, 0), (0.07, 0.07, 0.1), GLOW, 'hand.r', g=0.9); [tg(hl(0, 0.58, 0) , (hl(0.6 * math.cos(a), 1, 0.6 * math.sin(a)) - hl(0, 0, 0)), 0.2, 0.035, CORD, 'hand.r', rings=5) for a in (0, 2.1, 4.2)]
    else: hl = m.staff(-0.2, 0.62, 0.032, CORD); [m.blade(hl, [(0.0, 0.03 * s_, 0.5), (0.02 * s_, 0.16 * s_, 0.5), (0.16 * s_, 0.3 * s_, 0.47), (0.44 * s_, 0.445 * s_, 0.36)][:0] or [(-0.03, 0.03, 0.45), (-0.04, 0.04, 0.6)], METAL, th=0.03) for s_ in (1,)]; [m.tg(hl(0.0, 0.55, 0), hl(s_, -0.22, 0) - hl(0, 0, 0), 0.42, 0.085, METAL, 'hand.r', sides=4, rings=5, bend=hl(0, -1, 0) - hl(0, 0, 0), bendk=0.5) for s_ in (1, -1)]
    def paint(b):
        pk = C3(b, ((124, 54, 62), (192, 106, 112), (232, 162, 160)), 6.0); sk = C3(b, ((104, 62, 62), (182, 128, 122), (228, 184, 172)), 5.0); cl = C3(b, cloth); HC = m.HC; cl = mix(cl, rgb(*cloth[0]), ss(0.55, 0.65, b.noise(6.0, 2, 3)) * 0.4)
        body = np.where((b.z < CH.z - 0.03) & (b.ax < 0.3), cl, sk); body = muscle(b, m, body, rgb(96, 50, 54), 0.35); wr = 0.5 + 0.5 * np.sin((b.z * 0.8 + b.y) * 85); on = (b.front > 0.1) & (b.y < HC.y - 0.05); hd = mix(pk, rgb(160, 66, 82), wr * on * ss(0.0, 0.05, b.z - HC.z + 0.12) * 0.3); hd = mix(hd, rgb(120, 40, 56), np.exp(-(((b.ax - 0.066 * k) / 0.05) ** 2 + ((b.z - HC.z - 0.06 * k) / 0.04) ** 2)) * (b.front > 0) * 0.7)
        return b.layer(body, ((LEGS, np.where(b.z > bh('foot.l').z + 0.14, cl, C3(b, ((92, 48, 20), (168, 100, 54), (218, 156, 100))))), (HEAD, hd), (MOUTH + 40, C3(b, ((130, 30, 44), (198, 74, 86), (238, 130, 134)))), (HAIR, HR3(b, ruff)), (CLOTH, cl), (TEAL, C3(b, glove)), (GEAR, C3(b, pack, 4.0)), (LEATHER, C3(b, ((58, 30, 12), (128, 76, 38), (190, 130, 78)))), (CLAW, C3(b, ((50, 30, 24), (112, 80, 66), (176, 142, 122)))), (PAW, pk), (CORD, C3(b, ((70, 44, 22), (150, 104, 60), (208, 164, 110)))), (METAL, MT(b, (92, 94, 104), (226, 228, 232))), (WAX, C3(b, ((40, 104, 44), (98, 186, 92), (176, 236, 156)))), (TOOTH, IV(b)), (MOUTH, one_(b, 74, 14, 24)), (FLAME, mix(rgb(255, 140, 30), rgb(255, 244, 170), b.g)), (GLOW, mix(rgb(60, 190, 70), rgb(200, 255, 170), b.g)), (EYE, one_(b, 214, 60, 30))))
    m.paint(FORM, paint, glow=[EYE, FLAME] + ([GLOW] if caster else []), strength=0.9)

@form
def kobold(): kobold_('Kobold', ((70, 16, 10), (138, 44, 28), (190, 92, 64)), ((66, 12, 8), (130, 32, 24), (188, 78, 60)), ((132, 70, 14), (220, 150, 50), (252, 210, 120)), ((120, 84, 50), (214, 178, 134), (250, 232, 204)), False)
@form
def rockcaller(): kobold_('Rockcaller', ((14, 34, 100), (40, 82, 176), (98, 146, 224)), ((22, 26, 40), (62, 70, 92), (118, 128, 150)), ((120, 58, 14), (206, 128, 46), (246, 190, 110)), ((36, 16, 12), (92, 46, 34), (150, 88, 66)), True)


# ---- Furbolgs ----
FB = dict(leg=1.9, spine=1.3, sh=0.42, arm=1.9, w=1.4, ak=1.45, lk=1.5, hk=1.75, fk=1.85, waist=1.0, toes=4, fingers=4, wide=1.75, digi=0.4, hump=2.1, belly=0.9, bend={'spine': 12, 'chest': 32, 'head': -32})
def furbolg_(name, C, caster, coats=None):
    m = make(name, FB); tg, HP, SP, CH, HD = unpack(m); k = 1.45
    def sculpt(hb):      # a bear's: broad across the cheeks, a short square muzzle, the mouth open on a red throat
        hb(0, 0.05, 0.05, 0.16, 1.08, 1.0, 0.95); hb(0, -0.1, -0.005, 0.082, 1.05, 1.3, 0.85); hb(0, -0.195, 0.0, 0.06, 1.15, 1.0, 0.85); hb(0, -0.08, -0.13, 0.075, 1.05, 1.4, 0.5); hb(0, -0.15, -0.15, 0.055, 1.2, 1.1, 0.55)
        for s in (1, -1): hb(0.062 * s, -0.09, 0.075, 0.042, 1.3, 1, 0.65); hb(0.062 * s, -0.142, 0.038, 0.024, 1.1, 0.9, 0.8, neg=True); hb(0.12 * s, 0.0, -0.045, 0.085, 0.9, 1, 1.1)
        hb(0, -0.17, -0.078, 0.06, 1.35, 1.4, 0.45, neg=True, stiff=4)
    m.head((0, -0.4, -0.12), sculpt, k, ratio=0.2, smooth=2); hp = m.hp; m.eyes(0.06, 0.04, (0.021, 0.011, 0.012), -0.35); m.ball(hp(0, -0.248, 0.022), tuple(q * k for q in (0.044, 0.028, 0.028)), NOSE, 'head', g=0.7); m.ball(hp(0, -0.125, -0.08), tuple(q * k for q in (0.062, 0.085, 0.032)), MOUTH, 'head', g=0.2)
    teeth(m, 0.052, -0.215, -0.045, 6, 0.045, 0.024, False, 0.7); teeth(m, 0.052, -0.19, -0.122, 6, 0.045, 0.024, True, 0.7)
    for s, x in SIDES:
        # two long feathers bound behind each ear, held out wide; fur ears under them
        for j, (dz, L, a) in enumerate(((0.0, 0.72, 0.0), (-0.04, 0.56, 0.14), (0.04, 0.5, -0.14))): tg(hp(0.13 * s, 0.03, 0.1 + dz * 0.4), (1.0 * s, 0.2, 0.72 - a), L, 0.15, QUILL_, flat=0.25, rings=8, sides=8, profile=lambda t: 0.45 + 2.0 * t - 1.3 * t ** 2 if t < 0.8 else 1.22 - (t - 0.8) * 5.2, bend=V((0, 0, 1)), bendk=0.15)
        m.ball(hp(0.13 * s, 0.03, 0.09), (0.075, 0.07, 0.08), HEAD, 'head', g=0.4); cord(m, [hp(0.12 * s, -0.02, 0.04), hp(0.14 * s, -0.08, -0.1), hp(0.13 * s, -0.11, -0.2)], 0.014, TRIM, 'head'); [m.ball(hp(0.13 * s, -0.11 , -0.2 - 0.03 * i), 0.024, (TRIM, TOOTH)[i % 2], 'head', g=0.8, seg=7, rings=5) for i in range(4)]
        locks(m, f'lowerarm.{x}', (0.05, 0.3, 0.55), 0.24, 0.12, n=8, out=0.25, down=0.97); locks(m, f'upperarm.{x}', (0.75,), 0.24, 0.13, n=8, out=0.22, down=0.97); locks(m, f'lowerleg.{x}', (0.0, 0.35), 0.2, 0.12, n=8, out=0.25, down=0.97)
        c, d, r = m.on(f'upperarm.{x}', 0.62); ring(m.bits, c, d, r + 0.015, 0.05, 0.03, TRIM, f'upperarm.{x}', sides=15); [tg(c + (u_ * math.cos(a) + v_ * math.sin(a)) * (r + 0.02), d * 0.9 + (u_ * math.cos(a) + v_ * math.sin(a)) * 0.4, 0.13, 0.045, TOOTH, f'upperarm.{x}', rings=4) for u_, v_ in (K.frame(d),) for a in np.linspace(0, 6.28, 8)[:-1]]
    m.claws(0.2, 0.055, n=4, spread=0.17); m.toeclaws(0.16, 0.06, 4)
    pts = [m.at(a, HD.z - 0.12 - 0.16 * math.cos(a)) for a in np.linspace(-0.9, 0.9, 9)]; pts = [p + q * 0.035 for p, q in pts if p is not None and abs(p.x) < 0.36]; cord(m, pts, 0.02, TRIM, 'chest'); [tg(p, (0.15 * p.x, -0.35, -1), 0.17 if i % 2 else 0.22, 0.05, TOOTH, 'chest', rings=5) for i, p in enumerate(pts)]
    # shag lying down the flanks and breast, close to the body
    for z, L in ((SP.z + 0.03, 0.2),):
        for i in range(14): a = math.tau * (i + 0.5 * (L < 0.25)) / 14; p, q = m.at(a, z); p is not None and abs(p.x) < 0.45 and tg(p - q * 0.03, q * 0.3 + V((0, 0, -1)), L, 0.14, FUR, 'chest' if z > CH.z - 0.1 else 'spine', part=m.hair, flat=0.4, rings=4)
    m.belt(0.04, 0.05, TRIM, th=0.03); f = m.front(0, HP.z + 0.05) or HP; [tg(f + V((0.1 * j, -0.03 + 0.03 * abs(j), 0.0)), (0.12 * j, -0.12, -1), 0.44 - 0.08 * abs(j), 0.15, CLOTH, 'hips', flat=0.22, rings=6, sides=8, profile=lambda t: 0.6 + 1.6 * t - 2.0 * t ** 2.2) for j in (-1, 0, 1)]
    if caster:
        hl = m.staff(-0.75, 0.8, 0.04, CORD, wob=0.03); y = hl(0, 1, 0) - hl(0, 0, 0); m.ball(hl(0, 0.9, 0), (0.08, 0.08, 0.13), GLOW, 'hand.r', g=0.9, seg=7, rings=5); [tg(hl(0, 0.74, 0), hl(0.8 * math.cos(a), 1, 0.8 * math.sin(a)) - hl(0, 0, 0), 0.26, 0.05, CORD, 'hand.r', bend=y, bendk=0.7) for a in (0, 1.57, 3.14, 4.71)]; [tg(hl(0.03 * s_, 0.66, 0), hl(0.4 * s_, -1, 0.1) - hl(0, 0, 0), 0.34, 0.1, QUILL_, 'hand.r', flat=0.22, rings=6) for s_ in (1, -1)]; ring(m.bits, hl(0, 0.68, 0), y, 0.045, 0.1, 0.02, TRIM, 'hand.r')
    else:
        hl = m.staff(-0.22, 0.75, 0.042, CORD, r1=0.05); ring(m.bits, hl(0, 0.55, 0), hl(0, 1, 0) - hl(0, 0, 0), 0.05, 0.2, 0.025, LEATHER, 'hand.r'); m.blade(hl, [(0.0, 0.12, 0.4), (0.0, 0.36, 0.34), (0.0, 0.42, 0.5), (0.0, 0.34, 0.76), (0.0, 0.1, 0.68)], BONE, th=0.035)
    def paint(b, C):
        fr = HR3(b, C['fur']); st = 0.5 + 0.5 * np.sin(np.arctan2(b.x, -b.y) * 26 + 5 * b.noise(3.0, 2, 1)); fr = mix(fr, rgb(*C['fur'][0]), ss(0.7, 1.0, st) * 0.4); lt = HR3(b, C['light']); f = mix(fr, lt, ss(0.24, 0.1, b.ax) * ss(0.2, 0.7, b.front) * (b.z < HD.z) * 0.6); f = mix(f, lt, ss(bh('hand.l').x - 0.12, bh('hand.l').x + 0.02, b.ax)); f = muscle(b, m, f, rgb(*C['fur'][0]), 0.25)
        HC = m.HC; hd = mix(fr, lt, np.clip(ss(HC.y - 0.12 * k, HC.y - 0.2 * k, b.y) + ss(0.02, -0.08, b.z - HC.z) * 0.6, 0, 1)); hd = mix(hd, rgb(*C['fur'][0]) * 0.6, np.exp(-(((b.ax - 0.062 * k) / 0.05) ** 2 + ((b.z - HC.z - 0.04 * k) / 0.035) ** 2)) * (b.front > 0) * 0.85); hd = mix(hd, rgb(*C['fur'][0]), ss(0.03, 0.01, b.ax) * ss(0.05, 0.1, b.z - HC.z) * 0.6)
        te = HR3(b, C['feather']); te = mix(te, rgb(*C['tip']), ss(0.78, 0.95, b.g) * 0.7)
        return b.layer(f, ((LEGS, mix(fr, lt, ss(0.32, 0.16, b.z))), (HEAD, hd), (FUR, mix(fr, lt, ss(0.6, 1.0, b.g) * 0.35)), (QUILL_, te), (CLOTH, mix(C3(b, C['cloth']), rgb(*C['cloth'][2]), ss(0.7, 1.0, b.g) * 0.5)), (TRIM, C3(b, C['cord'])), (TOOTH, IV(b)), (CLAW, b.horn(rgb(120, 100, 74), rgb(226, 210, 176), rgb(255, 252, 238))), (BONE, MT(b, (120, 116, 104), (244, 238, 220))), (CORD, C3(b, ((60, 36, 20), (130, 86, 50), (190, 142, 92)))), (LEATHER, C3(b, ((50, 26, 14), (116, 68, 38), (176, 120, 76)))), (NOSE, one_(b, 28, 20, 22)), (MOUTH, one_(b, 150, 26, 24)), (GLOW, mix(rgb(40, 170, 120), rgb(200, 255, 230), b.g)), (EYE, one_(b, *C.get('eye', (255, 200, 60))))))
    if coats: coated(m, paint, {'base': C, **coats}, 'base', glow=[EYE] + ([GLOW] if caster else []), strength=0.6)
    else: m.paint(FORM, lambda b: paint(b, C), glow=[EYE] + ([GLOW] if caster else []), strength=0.6)
QUILL_ = 49
TEALS = ((6, 50, 62), (20, 122, 134), (92, 200, 200))
@form
def furbolg(): furbolg_('Furbolg', dict(fur=((46, 28, 12), (108, 74, 38), (166, 126, 76)), light=((92, 64, 34), (174, 138, 88), (222, 192, 142)), feather=((14, 26, 38), (44, 78, 104), (120, 164, 186)), tip=(20, 24, 34), cloth=TEALS, cord=((40, 22, 14), (96, 58, 36), (150, 100, 68))), False,
    {'deadwood': dict(fur=((44, 38, 10), (112, 98, 34), (172, 156, 72)), light=((84, 78, 26), (164, 156, 70), (216, 212, 122)), feather=((80, 18, 8), (180, 62, 24), (232, 150, 72)), tip=(236, 200, 120), cloth=((20, 60, 12), (58, 128, 34), (136, 206, 82)), cord=((60, 14, 10), (138, 40, 28), (200, 92, 66)), eye=(190, 255, 90))})
@form
def furbolgshaman(): furbolg_('Furbolgshaman', dict(fur=((104, 82, 50), (188, 162, 116), (236, 218, 174)), light=((130, 104, 66), (218, 196, 148), (252, 240, 206)), feather=((16, 14, 20), (48, 46, 62), (112, 112, 140)), tip=(170, 176, 200), cloth=TEALS, cord=((84, 14, 10), (170, 40, 30), (226, 100, 78))), True)


# ---- Troggs ----
TR = dict(leg=1.5, sh=0.4, arm=1.95, w=1.08, ak=0.95, lk=1.12, hk=1.75, fk=1.9, waist=1.0, toes=3, fingers=3, wide=2.0, digi=1.3, hump=1.0, belly=0.65, bend={'spine': 14, 'chest': 32, 'head': -34})
def trogg_(name, sk, hair, cloth, caster):
    m = make(name, TR); tg, HP, SP, CH, HD = unpack(m); k = 1.72
    def sculpt(hb):      # a man's face grown heavy: a shelf of brow, a long hooked nose, a wide underbite
        hb(0, 0.05, 0.05, 0.14, 1.0, 1.1, 1.05); hb(0, -0.045, -0.05, 0.105, 1.05, 1.05, 1.1); hb(0, -0.085, -0.15, 0.078, 1.3, 1.1, 0.75); hb(0, -0.115, 0.06, 0.05, 2.0, 0.85, 0.65); hb(0, -0.175, 0.0, 0.036, 0.9, 1.0, 1.9); hb(0, -0.225, -0.055, 0.044, 1.0, 1.15, 0.95)
        for s in (1, -1): hb(0.058 * s, -0.13, 0.012, 0.036, 1.1, 0.9, 0.75, neg=True); hb(0.085 * s, -0.08, -0.045, 0.05); hb(0.034 * s, -0.18, -0.055, 0.026)
        hb(0, -0.165, -0.115, 0.05, 1.9, 1.1, 0.4, neg=True, stiff=4)
    m.head((0, -0.28, -0.04), sculpt, k, ratio=0.22, smooth=2); hp = m.hp; m.eyes(0.055, 0.014, (0.02, 0.011, 0.012), -0.3); m.ball(hp(0, -0.125, -0.115), tuple(q * k for q in (0.088, 0.05, 0.024)), MOUTH, 'head', g=0); teeth(m, 0.08, -0.165, -0.095, 8, 0.026, 0.018, False, 0.6); teeth(m, 0.08, -0.17, -0.135, 9, 0.034, 0.02, True, 0.6)
    for s in (1, -1):
        tg(hp(0.115 * s, 0.03, 0.02), (0.9 * s, 0.35, 0.55), 0.17 * k, 0.07 * k, HEAD, flat=0.4, rings=6, profile=lambda t: 0.8 + 0.6 * t - 1.35 * t ** 2.2); [tg(hp(0.02 * s + 0.03 * s * i, -0.165 + 0.012 * i, 0.075 + 0.006 * i), (0.7 * s, -0.25, 0.8), 0.07 * k, 0.03 * k, HAIR, rings=4) for i in range(3)]
        [tg(hp(0.115 * s, -0.04 + 0.03 * i, -0.03 - 0.05 * i), (0.55 * s, -0.25, -0.8), 0.13 * k, 0.045 * k, HAIR, part=m.hair, flat=0.5, rings=4) for i in range(3)]
    [tg(hp(0.085 * math.sin(a), 0.03 + 0.09 * i, 0.15 - 0.03 * i - 0.05 * abs(math.sin(a))), (0.7 * math.sin(a), 0.1 + 0.4 * i, 1), 0.15 * k, 0.055 * k, HAIR, part=m.hair, flat=0.55, rings=4) for i in range(3) for a in np.linspace(-1.4, 1.4, 5)]; [tg(hp(0.028 * j, -0.145, -0.195), (0.2 * j, -0.35, -1), (0.1 - 0.012 * abs(j)) * k, 0.036 * k, HAIR, part=m.hair, flat=0.55, rings=4) for j in (-2, -1, 0, 1, 2)]
    for i, (p, d) in enumerate(backline(m, 6, 0.0, 0.7)): [tg(p + V((0.08 * j, 0, -0.03)), d + V((0.3 * j, 0.3, 0)), 0.22, 0.1, HAIR, 'chest', part=m.hair, flat=0.5, rings=4) for j in (-1, 0, 1)]
    for s, x in SIDES:
        locks(m, f'lowerarm.{x}', (0.25, 0.5, 0.72), 0.24, 0.1, HAIR, n=4, a0=-0.3, a1=2.2, out=0.6, down=-0.6); locks(m, f'upperleg.{x}', (0.6, 0.85), 0.18, 0.09, FUR, n=7, out=0.35, down=0.9); locks(m, f'lowerleg.{x}', (0.1, 0.4), 0.18, 0.09, FUR, n=7, out=0.35, down=0.9)
        u = bh(f'upperarm.{x}'); [m.ball(c_, r_, STONE, f'upperarm.{x}', g=0.8, seg=8, rings=6) for a, t, r_ in ((0.3, 0.1, 0.055), (0.9, 0.32, 0.045), (-0.3, 0.38, 0.04), (0.2, 0.55, 0.035)) for c, d, r in (m.on(f'upperarm.{x}', t),) for c_ in (c + V((0, -math.sin(a), math.cos(a))) * r * 1.0,)]
    m.claws(0.09, 0.06, n=3, spread=0.14); m.toeclaws(0.12, 0.085, 3); m.belt(0.03, 0.1, LEATHER, th=0.04); f = m.front(0, HP.z + 0.08) or HP; m.ball(f + V((0, -0.05, 0)), (0.12, 0.03, 0.08), METAL, 'hips', g=0.9, seg=6, rings=5); m.ball(f + V((0, -0.07, 0)), (0.07, 0.02, 0.04), LEATHER, 'hips', g=0.3, seg=6)
    m.skirt(HP.z + 0.02, HP.z - 0.26, 0.23, 0.3, CLOTH, wave=0.05, folds=7, legs=0.85, rows=4); N.panel(m.bits, [f + V((0, -0.03 - 0.06 * t, -0.02 - 0.42 * t)) for t in np.linspace(0, 1, 6)], 0.17, 0.02, CLOTH, 'hips', taper=0.3)
    if caster: hl = m.staff(-0.2, 0.55, 0.03, CORD, wob=0.05); [m.ball(hl(0.02 * i, 0.6 + 0.1 * i, 0.0), (0.085 - 0.018 * i,) * 3, GLOW if i == 1 else STONE, 'hand.r', g=0.8, seg=7, rings=5) for i in range(3)]
    else:
        hl = m.staff(-0.2, 0.55, 0.034, CORD); d = hl(1, 0, 0) - hl(0, 0, 0); lathe(m, hl(-0.2, 0.58, 0), d, [(0, 0), (0.0, 0.13), (0.4, 0.13), (0.4, 0)], WOOD, 'hand.r', 12); [ring(m.bits, hl(q, 0.58, 0), d, 0.13, 0.05, 0.022, METAL, 'hand.r', sides=13) for q in (-0.1, 0.1)]
    def paint(b):
        s0 = muscle(b, m, C3(b, sk, 4.0), rgb(*sk[0]), 0.5); s0 = mix(s0, rgb(*sk[0]), ss(0.56, 0.68, b.noise(7.0, 2, 5)) * 0.3); body = mix(s0, rgb(*sk[2]) * b.occ, ss(0.24, 0.08, b.ax) * ss(0.2, 0.7, b.front) * (b.z < HD.z) * 0.4); body = mix(body, rgb(*(np.array(sk[0]) * 0.6 + np.array(sk[1]) * 0.3)) * b.occ, np.clip(ss(bh('lowerarm.l').x + 0.1, bh('hand.l').x, b.ax) * 0.7 + ss(CH.z + 0.02, SP.z + 0.05, b.z) * 0.6, 0, 1))
        hd = facepaint(b, m, mix(s0, rgb(*sk[2]) * b.occ, 0.55), rgb(*sk[0]) * 0.7, rgb(*sk[0])); hd = mix(hd, rgb(*sk[0]) * 0.5, np.exp(-(((b.ax - 0.056 * k) / 0.05) ** 2 + ((b.z - m.HC.z - 0.014 * k) / 0.035) ** 2)) * (b.front > 0) * 0.75); fu = HR3(b, hair)
        return b.layer(body, ((LEGS, mix(mix(s0, fu, 0.6), rgb(*sk[0]) * b.occ, ss(0.3, 0.1, b.z) * 0.6)), (HEAD, hd), (HAIR, fu), (FUR, mix(fu, s0, 0.3)), (STONE, C3(b, ((90, 84, 80), (164, 158, 150), (222, 216, 208)))), (CLOTH, C3(b, cloth)), (LEATHER, C3(b, ((40, 26, 18), (96, 70, 48), (156, 122, 88)))), (METAL, MT(b, (84, 84, 92), (208, 210, 216))), (WOOD, C3(b, ((84, 54, 30), (164, 118, 72), (216, 176, 122)))), (CORD, C3(b, ((60, 38, 22), (126, 86, 52), (184, 140, 92)))), (CLAW, b.horn(rgb(50, 36, 32), rgb(122, 98, 84), rgb(196, 174, 152))), (TOOTH, IV(b)), (MOUTH, one_(b, 70, 14, 20)), (GLOW, mix(rgb(220, 130, 30), rgb(255, 230, 140), b.g)), (EYE, one_(b, 255, 190, 60))))
    m.paint(FORM, paint, glow=[EYE] + ([GLOW] if caster else []), strength=0.6)
@form
def trogg(): trogg_('Trogg', ((58, 36, 28), (130, 92, 72), (194, 154, 126)), ((18, 10, 8), (52, 30, 24), (104, 68, 54)), ((60, 24, 12), (116, 54, 32), (192, 110, 72)), False)
@form
def troggcaster(): trogg_('Troggcaster', ((46, 58, 88), (112, 130, 162), (178, 194, 214)), ((104, 112, 130), (188, 196, 208), (240, 244, 250)), ((16, 18, 44), (46, 52, 96), (94, 102, 150)), True)


if __name__ == '__main__': FORMS[sys.argv[-1]]()
