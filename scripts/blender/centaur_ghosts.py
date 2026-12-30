# The ghosts of Desolace's Valley of Bones: centaurs in WoW, not people (Steve, 2026-12-30: "Yes, all of them"). On the Centaur's one body
# (oldhoof.py: horse, trunk, legs, gait), dressed after WoW's own model of each (display ids 11638, 11639), checked large.
#
#   centaurraider     Ghostly Raider: a mohawk in a violet band, long black moustaches, white spirals on a bare breast, russet bracers with
#                     gold studs, violet bands with gold over the knees, a black bow
#   centaurmarauder   Ghostly Marauder: the same man in a breastplate of lapped rose and violet scales, armbands, long bracers, gloves, a belt
#                     of teeth and lapped greaves down his forelegs, a hatchet in each hand
#
#   python scripts/blender/centaur_ghosts.py <KayKit Adventurers dir> <out dir> <form>
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from oldhoof import *
from oldtrolls import hatchet, CORD
from garrison import bow, WOOD, STRAP
from oldhoof import FORMS as _H
FORMS = {}
def form(f): FORMS[f.__name__] = f; return f
BAND, GOLD, TOOTH, MITT = 50, 51, 52, 53

def ghost(name):
    q = HORSE; m = make(name, TRUNK, **BRUTE); tg, HP, SP, CH, HD = unpack(m)
    visage(m, 1.2, at=(0, -0.08, 0.17), brow=1.4, jaw=1.4, eye=(0.024, 0.022, 0.013), nose=1.5); hp = m.hp; ears_(m, 0.3)
    # a mohawk from the brow over the crown to the nape, a violet band round its foot
    for i in range(6):
        t = i / 5; a = -0.75 + 1.95 * t; o = hp(0, 0.03 + 0.135 * math.sin(a), 0.045 + 0.135 * math.cos(a)); [tg(o, (0.1 * j, math.sin(a) + 0.35, 0.3 + math.cos(a)), 0.27 - 0.05 * t, 0.07, HAIR, part=m.hair, flat=0.55, rings=5, bend=V((0, 1, -0.2)), bendk=0.3) for j in (-1, 1)]
    ring(m.bits, hp(0, 0.045, 0.185), V((0, 0.35, 1)), 0.075, 0.06, 0.022, BAND, 'head', sides=12)
    for s in (1, -1):      # the moustaches, long and thin past his chin; tusks
        cord(m, [hp(0.02 * s, -0.175, -0.055), hp(0.075 * s, -0.185, -0.085), hp(0.1 * s, -0.17, -0.2), hp(0.105 * s, -0.19, -0.36), hp(0.09 * s, -0.2, -0.4)], 0.016, HAIR, 'head', n=14, sides=6); tg(hp(0.09 * s, -0.17, -0.12), (0.1 * s, -0.12, -1), 0.4, 0.042, HAIR, part=m.hair, rings=4)
        tg(hp(0.05 * s, -0.165, -0.115), (0.25 * s, -0.35, 1), 0.085, 0.022, TOOTH, rings=4)
    horse(m, q); ruff(m, q, FUR, L=0.26)
    for nme, J in steed(q).items():      # the bands over the knees, their gold edge dipping to a point in front
        if nme[0] != 'f': continue
        a, k, f, _ = J; c = q['cannon']; lap(m, f'leg_{nme}_0', a.lerp(k, 0.62), a.lerp(k, 0.84), c * 1.9 + 0.05, c * 1.6 + 0.045, BAND)
        lap(m, f'leg_{nme}_0', a.lerp(k, 0.82), a.lerp(k, 0.9), c * 1.6 + 0.055, c * 1.55 + 0.05, GOLD)
        for j in range(5): t = -1.1 + 0.55 * j; m.ball(a.lerp(k, 0.73) + V((math.sin(t), -math.cos(t), 0)) * (c * 1.75 + 0.05), (0.03, 0.03, 0.034), GOLD, f'leg_{nme}_0', g=0.9)
    return q, m

def coat(b, m, q):
    HD, CH, SP = m.HD, m.CH, m.SP
    sk = C3(b, ((24, 24, 18), (66, 64, 48), (122, 118, 94)), 4.0); pale = C3(b, ((70, 66, 50), (142, 134, 106), (204, 196, 166)), 4.0); w = m.w_
    # dark down the breast and belly, pale over the shoulders and up the neck; russet hair on the points of the shoulders
    sh = ss(0.2 * w, 0.32 * w, b.ax) * ss(CH.z - 0.12, CH.z + 0.1, b.z); sk = mix(sk, pale, np.maximum(sh, ss(CH.z + 0.1, HD.z, b.z) * 0.45))
    ab = np.abs(np.sin((b.z - SP.z) * 21)); sk = mix(sk, rgb(26, 26, 20) * b.occ, ss(0.22, 0.04, ab) * ss(0.2, 0.14, b.ax) * (b.z < CH.z - 0.1) * ss(0.0, 0.3, b.front) * 0.55)
    for s in (1, -1):      # the white spirals, one on each side of the breast and one on each upper arm
        dx, dz = (b.x - 0.15 * w * s) * s, b.z - (CH.z + 0.05); r = np.hypot(dx, dz); th = np.arctan2(dz, dx); arm = np.abs(np.mod(r / 0.056 - th / math.tau, 1) - 0.5); on = ss(-0.1, 0.1, b.front); sk = mix(sk, rgb(40, 38, 28), ss(0.17, 0.12, r) * on * 0.8)
        sk = mix(sk, rgb(246, 242, 226), ss(0.2, 0.13, arm) * ss(0.125, 0.115, r) * on)
        c, d, r0 = m.on('upperarm.' + ('l' if s > 0 else 'r'), 0.62); dx, dz = b.x - c.x, b.z - c.z; r = np.hypot(dx, dz); th = np.arctan2(dz, dx * s); arm = np.abs(np.mod(r / 0.032 - th / math.tau, 1) - 0.5); sk = mix(sk, rgb(236, 232, 214), ss(0.24, 0.12, arm) * ss(0.07, 0.06, r) * 0.9)
        u = bh('upperarm.' + ('l' if s > 0 else 'r')); r = np.sqrt((b.x - u.x - 0.07 * s) ** 2 + (b.y - u.y) ** 2 + (b.z - u.z - 0.05) ** 2); sk = mix(sk, C3(b, ((34, 14, 14), (74, 34, 32), (120, 66, 56)), 9.0), ss(0.24, 0.17, r + 0.06 * (b.noise(9.0, 2, 5) - 0.5)) * 0.92)
    return sk
def layers(b, m, q, sk, cloth):
    hd = HR3(b, ((10, 14, 16), (32, 42, 42), (74, 88, 84))); grey = HR3(b, ((40, 40, 42), (104, 104, 106), (176, 176, 174))); pu = C3(b, ((40, 18, 62), (102, 60, 132), (172, 124, 196)))
    hide = mix(hd, grey, ss(0.075, 0.035, b.ax + 0.03 * (b.noise(8.0, 2, 3) - 0.5)) * ss(0.05, -0.1, b.y) * 0.9)      # the grey mane down his chest
    return ((LEGS, hd), (HIDE, hide), (HEAD, facepaint(b, m, sk, rgb(32, 28, 22), rgb(150, 74, 50))), (HAIR, HR3(b, ((8, 8, 12), (26, 24, 32), (66, 62, 78)))), (FUR, hd), (LOCK, grey), (HOOF, C3(b, ((62, 42, 20), (128, 92, 44), (184, 140, 80)))), (EYE, rgb(255, 246, 210) * one(b)),
            (BAND, pu), (GOLD, MT(b, (120, 66, 20), (250, 196, 104))), (TOOTH, C3(b, ((120, 104, 80), (214, 200, 170), (250, 244, 224))))) + cloth

@form
def centaurraider():
    q, m = ghost('Centaurraider')
    for s, x in SIDES:
        m.cuff(f'lowerarm.{x}', 0.18, 0.95, 0.045, 0.06, LEATHER, sides=14); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.05, 0.02, LEATHER, f'lowerarm.{x}', sides=14) for t, o in ((0.2, 0.055), (0.92, 0.068))]
        for t in (0.36, 0.74):
            c, d, r = m.on(f'lowerarm.{x}', t); A = d.cross(V((0, 0, 1))).normalized(); B = d.cross(A).normalized(); [m.ball(c + (A * math.sin(a) + B * math.cos(a)) * (r + 0.056), 0.03, GOLD, f'lowerarm.{x}', g=0.95) for a in np.linspace(0, math.tau, 6)[:-1] + (0.6 if t > 0.5 else 0)]
    m.claws(0.05, 0.022, n=3, spread=0.08) if False else None
    bow(m); gallop(m, q, [('1H_Melee_Attack_Chop', 1)])
    def paint(b):
        sk = coat(b, m, q); lt = C3(b, ((62, 24, 30), (134, 66, 72), (198, 124, 118)))
        return b.layer(sk, layers(b, m, q, sk, ((LEATHER, lt), (WOOD, C3(b, ((14, 12, 16), (42, 38, 48), (98, 92, 108)))), (STRAP, rgb(206, 200, 186) * b.occ), (TRIM, MT(b, (90, 60, 30), (220, 170, 96))))))
    m.paint(FORM, paint, strength=0.45)
@form
def centaurmarauder():
    q, m = ghost('Centaurmarauder'); tg, HP, SP, CH, HD = unpack(m)
    N.girdle(m.bits, m.btree, SP.z - 0.12, 0.0, CH.z - SP.z + 0.32, 0.028, LEATHER, 'chest', far=0.6)
    for i, (z, h) in enumerate(((SP.z - 0.02, 0.17), (SP.z + 0.12, 0.17), (CH.z - 0.02, 0.17))): m.band(z, h, LEATHER, 'spine' if i < 2 else 'chest', off=0.026 + 0.01 * i, th=0.03, most=0.3)
    for s in (1, -1): m.ball((m.front(0.1 * s, CH.z + 0.03) or CH) + V((0, -0.035, 0)), (0.115, 0.05, 0.09), LEATHER, 'chest', g=0.9, seg=14)
    m.belt(0.02, 0.1, SHIN, th=0.05); [tg(p + d * 0.05, d * 0.25 + V((0, 0, -1)), 0.12, 0.05, TOOTH, 'hips', rings=4) for a in np.linspace(-1.5, 1.5, 11) for p, d in (m.at(a, HP.z + 0.1),) if p is not None]
    for s, x in SIDES:
        cord(m, [HD + V((0.13 * s, 0.14, -0.02)), HD + V((0.21 * s, 0.0, 0.03)), (m.front(0.17 * s, CH.z + 0.16) or CH) + V((0, -0.02, 0))], 0.05, SHIN, 'chest', n=10, sides=6, flat=0.6); [m.ball(HD + V((0.2 * s, -0.03 - 0.045 * i, 0.0 - 0.055 * i)), 0.02, TOOTH, 'chest', g=0.9) for i in range(3)]
        [m.cuff(f'upperarm.{x}', t, t + 0.13, 0.018, 0.024, SHIN, sides=13) for t in (0.55, 0.74)]
        m.cuff(f'lowerarm.{x}', 0.12, 0.98, 0.04, 0.055, LEATHER, sides=14); [ring(m.bits, *m.on(f'lowerarm.{x}', t)[:2], m.on(f'lowerarm.{x}', t)[2] + o, 0.05, 0.022, SHIN, f'lowerarm.{x}', sides=14) for t, o in ((0.13, 0.052), (0.95, 0.064))]; m.ball(bh(f'hand.{x}').lerp(bt(f'hand.{x}'), 0.5) + V((0, 0, 0.045)), (0.1, 0.11, 0.05), MITT, f'hand.{x}')
        J = steed(q)[f'f{x}']; k, f = J[1], J[2]; c = q['cannon']; nm = f'leg_f{x}_1'      # the greaves: four lapped plates, a cop on the knee
        for i in range(4): t0, t1 = i * 0.235 + 0.04, i * 0.235 + 0.3; lap(m, nm, k.lerp(f, t0), k.lerp(f, t1), c * 1.2 + 0.035, c * 1.15 + 0.06 + 0.012 * i, LEATHER)
        m.ball(k + V((0, -0.115, 0.03)), (0.095, 0.06, 0.12), LEATHER, nm, g=0.9)
        hatchet(m, 1.05, x)
    gallop(m, q, [('1H_Melee_Attack_Chop', 1)])
    def paint(b):
        sk = coat(b, m, q); ro = C3(b, ((92, 44, 84), (178, 118, 150), (238, 196, 208))); vi = C3(b, ((44, 14, 66), (104, 48, 134), (166, 104, 190)))
        z = np.where(b.z > q['z'] - 0.1, ss(SP.z - 0.05, CH.z + 0.02, b.z), ss(q['fet'] + 0.05, q['knee'] + 0.05, b.z)); lm = mix(vi, ro, z * ss(-0.3, 0.6, b.front) * 0.95)
        arms = b.ax > 0.36; lm = np.where(arms[..., None] if np.ndim(arms) < np.ndim(lm) else arms, mix(vi, ro, ss(0.45, 0.7, b.noise(4.0, 2, 3)) * 0.6), lm)
        sc = np.abs(np.mod(b.z * 13 + 0.35 * np.abs(np.sin(b.x * 34)), 1) - 0.5); lm = mix(lm, rgb(48, 14, 58) * b.occ, ss(0.36, 0.46, sc) * 0.85)      # the scales' dark edges
        return b.layer(np.where((b.z < HD.z - 0.12) & (b.ax < 0.3), lm, sk), layers(b, m, q, sk, ((LEATHER, lm), (SHIN, vi), (MITT, vi), (METAL, MT(b, (66, 70, 84), (204, 210, 222))), (CORD, MT(b, (90, 54, 30), (206, 150, 96))))))
    m.paint(FORM, paint, strength=0.45)

if __name__ == '__main__': FORMS[sys.argv[-1]]()
