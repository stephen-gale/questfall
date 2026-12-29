# What the bosses' leather, cloth and mail have in common, over bosskit: the shapes WoW itself gives more than one of them (a crested mask, a winged shoulder, a leaf).
from bosskit import *
HOODB = lambda x, y: 0.025 * np.exp(-((y - 25) / 35) ** 2) + 0.04 * np.exp(-((y - 50) / 45) ** 2 - ((np.abs(x) - 294) / 90) ** 2) + 0.03 * np.clip((y - 200) / 60, 0, 1)
def hood(m, e, line=None, mask=None, eyes=None):
    """A hood over the collar bone, its edge a band of another stuff, a line along it, and a mask below the eyes."""
    with helm(off=0.03, bulge=HOODB, thick=0.02) as p:
        X('head', -4, 80, m, t=2, b=2)
        if eyes: P('~-104,96! 0,84 104,96! 106,190! 70,244 0,280! -70,244 -106,190!', 'black:0c0a0c', t=1, b=1)
        if mask: P('~-92,160! -50,172 0,164 50,172 92,160! 90,210 50,240! 0,262! -50,240! -90,210', mask, t=1, b=1); [S2(q, 7, 0.4, 0.4) for q in ('~4,186 40,190 84,180', '~4,212 40,214 76,206')]; I('~-90,163 -50,174 0,166 50,174 90,163', 2, D(mask, 1.6))
        P2('~0,72! 50,80 94,106! 110,150 100,200 64,240! 40,276! 304,276! 304,60! 100,60!', m, t=3, b=2); P2('~0,74! 50,82 96,108! 114,152 104,202 68,246! 54,240! 88,198 98,152 82,118! 44,95 0,88!', e, t=6, b=3)
        if line: [I2(q, 2.6, line) for q in ('~0,73 50,81 97,107 115,152 105,203 69,246', '~0,89 44,96 82,119 97,152 87,197 53,239')]
        if eyes: [P(f'~{s*16},152! {s*44},138 {s*76},136! {s*64},152 {s*30},160!', eyes, t=3, b=1) for s in (1, -1)]
        [S2(q, 11, 0.4, 0.45) for q in ('~20,20 80,40 140,90', '~130,120 146,170 130,240', '~180,60 206,140 190,250', '~250,40 260,150 240,260')]; P2('96,264 304,264 304,276 96,276', e, t=4, b=2)
def spartan(m, e, eyes='glow:6cb8ff', plume_='steel:8c8880'):
    """A crested mask of a helm: eyes alight, one slit down to a pointed chin, a knot of hair on the crown (Cover of Silence, the Vast Legions)."""
    with helm(bulge=lambda x, y: 0.03 * np.exp(-((y - 30) / 45) ** 2) + 0.03 * np.exp(-(x / 20) ** 2 - ((y - 176) / 40) ** 2)):
        X('head', -4, 128, m, t=2, b=2); P2('~5,170! 40,172 84,160! 100,146 96,124! 100,100! 304,100! 304,236! 200,236 128,240 70,252 5,288!', m, t=2, b=2); P2('~96,172! 104,240! 84,250! 88,200', 'leather:14100e', t=1, b=1)
        P2('~0,112! 100,112! 100,176! 0,180!', 'black:0c0a0c', t=1, b=1); [P(f'~{s*12},158! {s*40},148 {s*84},130! {s*78},148 {s*44},160 {s*14},166!', eyes, t=3, b=1) for s in (1, -1)]; P2('~5,170! 14,172! 16,240 7,280! 5,280!', e, t=7, b=2); I2('~88,124 60,142 8,152', 5, e); I2('~5,287 70,251 128,239 200,235 300,235', 4, e); P('~-8,152! -14,60 0,20 14,60 8,152!', D(m, 1.25), t=9, b=5, dome=True)
        pl('~-16,84 0,64 16,84 0,106', D(m, 1.3), e, 10, 3); [l1(f'~{s*20},{y} {s*70},{y-10} {s*120},{y+4} {s*200},{y+6}', 2, e) for y in (56, 100) for s in (1, -1)]; S2('~40,190 60,214 46,244', 7, 0.4, 0.4); S2('~60,176 86,196 80,232', 7, 0.4, 0.4)
    horn('0,2.06,0.02 0,2.20,0.01 0,2.24,0.0', [0.06, 0.045, 0.05], e, both=False); [horn(f'0,2.22,{z*0.3} {x},2.36,{z*0.8} {x*1.8},{h},{z*1.6-0.06}', [0.04, 0.055, 0.006], plume_ if i % 2 else D(plume_, 0.7), both=False, sides=5) for i, (x, z, h) in enumerate(((0, 0.05, 2.50), (0.04, 0, 2.52), (-0.04, 0, 2.52), (0, -0.05, 2.50), (0, 0, 2.54)))]
def winged(m, fil, e):
    """Wyrmtongue and the Animist: filigree on dark hide in a broad border, one blade upright by the neck, a turned-up tip."""
    with pads(at=(0.19, 1.30, 0), start=8, end=-34, long=0.38, wide=0.40, spread=1.15):
        P('~-50,0 0,-8 50,0! 52,40 50,70! 20,78 0,92! -20,78 -50,70! -52,40', e, t=5, b=4); P('~-39,10 0,4 39,10! 40,40 38,58! 14,64 0,74! -14,64 -38,58! -40,40', m, t=7, b=3); [ln(q, 3, fil) for q in ('~2,68 6,40 2,14', '~5,50 20,54 30,44 22,34 14,40', '~4,30 16,26 26,14', '~18,26 32,28 34,18')]; [O2(x, y, 2.6, D(e, 1.4)) for x, y in ((45, 18), (45, 44), (34, 68))]
    blade('-0.17,1.24 0.17,1.24 0.15,1.44 0.06,1.60 -0.02,1.52 -0.14,1.46', e, slot='shoulders', on='upperarm.l', both=True, x=0.20, thick=0.02); horn('0.52,1.20,0 0.60,1.22,0 0.68,1.28,0', [0.09, 0.06, 0.004], e, slot='shoulders', on='upperarm.l', flat=0.3)
def flaps(m, e, stud=None, n=2):
    """Plain pointed flaps, one over another (Revelosh's, Taut Dragonhide)."""
    with pads(start=26, end=-60, long=0.34, wide=0.36):
        for i in range(n, -1, -1): y = i * 23; P(f'~-46,{y}! 0,{y-6} 46,{y}! 50,{y+26}! 8,{y+38}! -50,{y+26}!', D(m, 1.0 if i % 2 else 1.25), t=4 + (n - i), b=5); I(f'~50,{y+26} 8,{y+38} -50,{y+26}', 2, e)
        if stud: [O(x, y, 5, stud, ry=6.6) for x, y in ((-26, 16), (0, 12), (26, 16), (-28, 44), (28, 44), (0, 66))]
        Z('~-30,4 30,4 30,18 -30,18', 1.4, 7)
    blade('-0.15,1.26 0.15,1.26 0.13,1.40 0.0,1.47 -0.12,1.40', m, slot='shoulders', on='upperarm.l', both=True, x=0.19, thick=0.02)
def mask(m, e, marks=None):
    """A cloth or hide over the nose and mouth, tied behind."""
    with helm(off=0.018, tight=True, bulge=NOSE):
        P2('~0,160! 40,164 80,160 110,150! 150,146! 304,140! 304,176! 200,180 140,200 90,232 44,262! 0,280!', m, t=3, b=2); I2('~0,163 40,167 80,163 110,153 150,149 294,143', 3, e); I2('~0,277 44,260 90,230 140,198', 2.2, e); [S2(q, 9, 0.45, 0.5) for q in ('~10,184 40,188 90,178 140,168', '~10,204 40,208 90,198', '~10,226 34,228 70,218', '~150,170 210,160 290,158')]; P2('~294,150! 270,146 262,200 250,240! 284,236! 290,190', m, t=5, b=3); marks and marks()
def ribs3(m, h):
    """Hooked ribs out from the middle (Thick Qirajihide, Never-Ending Agony)."""
    P('~-9,134! -18,122 -13,110! 0,108 13,110! 18,122 9,134! 10,122 4,115! 2,130! -2,130! -4,115! -10,122', h, t=8, b=3); [P2(f'~{x},{112}! {x+7},110! {x+4},122 {x-6},134! {x-3},122', h if i % 2 == 0 else D(h, 0.7), t=7, b=2.5) for i, x in enumerate((30, 46, 64, 84, 104, 126, 148, 170, 190))]
TALL = [(30, 0.05), (40, 0.055), (60, 0.03), (90, 0.006), (150, 0)]
WIDE = [(34, 0.03), (56, 0.085), (66, 0.09), (70, 0.01), (100, 0.002), (150, 0)]
def trews(m, band, kn, sh=None, e=None, to=88):
    """Plain breeches: waistband, seams, knee pads and the lower leg."""
    with hp(m, None, band=band): stitch('0,128 0,170', D(m, 1.7), 6, 1.4); [S2(q, 7) for q in ('~10,134 40,140 60,134', '~20,170 50,160 80,164')]; I2('~60,128 78,150 80,178', 1.8, D(m, 0.6))
    with lg(m, e, to):
        if sh: X('leg', 62, to, sh, t=4, b=3); [S(q, 6, 0.4, 0.4) for q in ('~-30,70 0,74 30,70', '~-30,80 0,84 30,80')]
        if kn: pl('~-26,46! 0,40 26,46! 28,60 0,74! -28,60', kn, D(kn, 1.5), 5, 5, dome=True)
        [S(q, 7) for q in ('~-20,6 4,16 30,8', '~-24,26 4,34 32,26')]; I('33,-4 33,60', 1.6, D(m, 0.6))

class kilt(robe):
    """A long skirt that is the leggings, not the chest."""
    def __init__(s, **k): super().__init__(**k); s.slot = 'legs'
def folds_(xs, y0=4, y1=124, w=9): [S2(f'~{x},{y0} {x+5},{(y0+y1)/2} {x},{y1}', w, 0.42, 0.45) for x in xs]
def leaves(m, hot, e, hot2=None):
    """Two broad leaves, one over the other, veined in fire or violet (Fireguard, the Dusk-Dweller)."""
    with pads(start=26, end=-70, long=0.36, wide=0.42):
        for y, c in ((44, D(m, 0.88)), (0, m)): pl(f'~-48,{y}! 0,{y-6} 48,{y}! 50,{y+30}! 24,{y+42} 0,{y+48}! -24,{y+42} -50,{y+30}!', c, e, 6, 7, 5, dome=True); [P(f'~{x-7},{y+8}! {x+5},{y+6}! {x+8},{y+24} {x},{y+36}! {x-4},{y+22}', hot, t=8, b=2) for x in (-24, 2, 26)]
    blade('-0.13,1.28 0.13,1.28 0.08,1.44 0.02,1.52 -0.06,1.42', e, slot='shoulders', on='upperarm.l', both=True, x=0.20, thick=0.02)
def shellcuff(strap, shell, e):
    """A shell on the outside of the arm, buckled on by three straps (of the Gorger, of Finesse)."""
    with bracers(off=0.02, flare=[(60, 0.02), (90, 0.006), (112, 0)]): [X('fore', y, y + 7, strap, t=4, b=2.5) for y in (72, 85, 98)]; [buckle(-20, y + 3.5, 6, 5) for y in (72, 85, 98)]; [pl(f'~8,{y}! 37,{y-6} 66,{y}! 60,{y+17}! 37,{y+22} 14,{y+17}!', shell, e, 7 - i * 0.5, 5, 2.6) for i, y in ((2, 92), (1, 78), (0, 64))]
def drums(m, inner, e):
    """The Monstrosity's: a great strapped drum, spiked balls outside, fur under it."""
    with pads(at=(0.18, 1.30, 0), start=36, end=-74, long=0.38, wide=0.42):
        P('~-50,0 0,-6 50,0! 52,80! -52,80!', inner, t=4, b=3); [pl(f'{x-7},-4 {x+7},-4 {x+8},80 {x-8},80', m, e, 7, 4, 1.8) for x in (-42, 0, 42)]; [rim('pad', y, y + 9, m, 8) if 'pad' in W else P(f'-52,{y} 52,{y} 52,{y+9} -52,{y+9}', m, t=8, b=3) for y in (0, 34, 68)]; [O(x, y, 3, D(e, 1.5)) for x in (-42, 0, 42) for y in (5, 39, 73)]
        P('~-50,78! 50,78! 46,88 36,82 24,90 12,82 0,90 -12,82 -24,90 -36,82 -46,88', 'leather:3a3436', t=5, b=2, pat=('fur', 6))
    for z in (0.10, -0.10): horn(f'0.46,1.33,{z} 0.54,1.38,{z*1.15} 0.64,1.44,{z*1.4}', [0.075, 0.06, 0.003], 'steel:8c8894', slot='shoulders', on='upperarm.l', sides=6)
    horn('0.52,1.22,0 0.62,1.22,0 0.72,1.22,0', [0.075, 0.06, 0.003], 'steel:8c8894', slot='shoulders', on='upperarm.l', sides=6); blade('-0.18,1.26 0.18,1.26 0.16,1.46 0.0,1.54 -0.16,1.46', m, slot='shoulders', on='upperarm.l', both=True, x=0.18, thick=0.03)
def tribal(w, y, m, step=36, x0=0):
    """Hooked, thorny strokes tangled right round."""
    for i in range(-int(W[w] // step) - 1, int(W[w] // step) + 2):
        x = x0 + i * step; [l1(q, 2.4, m) for q in (f'~{x-18},{y+8} {x-6},{y-9} {x+8},{y-2} {x+2},{y+8}', f'~{x-10},{y-10} {x+2},{y+2} {x+16},{y+9}', f'~{x+4},{y-11} {x+12},{y-3} {x+20},{y-8}')]
def swirlboots(m, dk, foot, toe_):
    """Tall and wide, a dark curl on the shin (the Follower's, Septic Wounds)."""
    with bt(m, None, None, TALL, (30, 34), D(toe_, 0.5)):
        [S(f'~-60,{y} 0,{y+4} 60,{y}', 9, 0.4, 0.5) for y in (40, 48)]; I('~-66,56 0,60 66,56', 2, D(m, 1.4)); [P2(q, dk, t=2, b=1) for q in ('~4,64! 40,60! 58,70! 40,72 22,82! 18,72', '~30,84! 56,78! 44,100! 26,100!')]; [ln(q, 3.4, m) for q in ('~4,98 24,96 34,84 28,72 16,76 20,86 28,84', '~2,66 14,60 34,66 50,62')]
        X('boot', 97, 104, D(m, 0.8), t=5, b=2.5); X('boot', 104, 156, foot, t=2, b=2); toe(toe_, 130, 4)
def hornedmask(m, m2, e, hn, fur):
    """A cap of plates with two horns and a spike, goggled mask, and a beard of fur (the Furtive Assassin, the Watcher)."""
    with helm(bulge=lambda x, y: CAP(0.03, 20)(x, y) + 0.03 * np.exp(-(x / 40) ** 2 - ((y - 190) / 40) ** 2)):
        X('head', -4, 118, m2, t=2, b=2); P2('~0,166! 40,168 82,158! 100,146 98,110! 304,110! 304,240! 200,236 130,240 60,262 0,272!', m2, t=2, b=2); zig(238, 34, fur, 22, -304, 304, 14, t=3, pat=('fur', 8))
        [P(f'~{x-22},{16}! {x+22},{16}! {x+24},112! {x-24},112!', m, t=6, b=4) for x in (0, 100, -100, 200, -200)]; P2('~0,96! 40,98 100,90! 104,110! 90,118 48,124 20,140! 0,150!', m, t=7, b=3); I2('~2,150 20,140 48,124 90,118 104,110', 2.2, e)
        P2('~0,160! 26,172 84,162! 96,200 60,236 0,246!', m, t=6, b=4, dome=True); I2('~2,162 26,174 84,164 94,200 60,234 0,244', 2.6, e); I2('~0,190 30,200 70,186', 3, e); [O2(x, y, 3, D(e, 1.4)) for x, y in ((78, 176), (50, 222), (90, 100), (130, 80))]; [P(f'~{x-7},208! {x+7},208! {x},220!', e, t=8, b=2) for x in (-20, 0, 20)]
        P2('~100,60! 170,60! 170,112! 100,112!', D(hn, 0.8), t=9, b=5, dome=True)
    horn('0.34,1.86,0.02 0.52,1.92,0.02 0.56,2.10,0.03 0.42,2.32,0.05 0.36,2.52,0.06', [0.10, 0.10, 0.08, 0.05, 0.004], hn); horn('0,2.02,0.18 0,2.20,0.20 0,2.36,0.22', [0.06, 0.045, 0.003], hn, both=False)
def thorns(m, m2):
    """Long dark thorns fanned from a low plate (the Unforgiven, Forest Wind)."""
    with pd(m, D(m, 1.5), 1, 2.4, m2, long=0.32, wide=0.34): [ln(q, 2, D(m2, 1.5)) for q in ('~-30,10 0,24 30,10', '~-34,30 0,46 34,30')]
    for q, r, c in (('0.26,1.34,0.02 0.34,1.52,0.02 0.34,1.74,0.0', 0.075, m), ('0.36,1.34,0.10 0.46,1.46,0.12 0.54,1.62,0.12', 0.06, m2), ('0.38,1.34,-0.10 0.48,1.46,-0.12 0.54,1.60,-0.14', 0.06, m2), ('0.46,1.28,0.05 0.62,1.30,0.06 0.78,1.24,0.06', 0.07, m), ('0.46,1.20,0.0 0.60,1.14,0.0 0.72,1.02,0.0', 0.06, m2)): horn(q, [r, r * 0.8, 0.003], c, slot='shoulders', on='upperarm.l', sides=5, flat=0.6)
def thornchest(m, red, line, hi, stone):
    """Thorned scrollwork over dark hide, a carved plate at the throat (Midnight, Nether Shadow)."""
    with ch(m, line, m, m):
        P2('~14,16! 44,4 80,10! 84,46 56,64 20,50!', red, t=4, b=4); P2('~8,74! 50,66 82,74! 74,120! 10,122!', red, t=3, b=3); [ln(q, 3.4, line) for q in ('~16,18 24,44 56,62 84,46', '~4,58 30,66 60,76 84,66', '~6,122 12,100 34,92 60,98 78,88', '~10,96 24,82 52,84', '~40,120 44,106 66,106')]; [ln(q, 3, hi) for q in ('~26,26 34,46 50,40 44,28 36,34', '~58,14 70,24 64,40 76,34')]
        [P2(q, line, t=7, b=2) for q in ('~4,72! 16,76 10,88! 4,84!', '~24,90! 34,94 24,106!', '~48,74! 60,80 46,88!')]; P('0,66 6,82 0,116 -6,82', line, t=8, b=2); pl('0,2 17,10 14,34 0,46 -14,34 -17,10', stone, D(stone, 1.6), 9, 4, 2.6); [ln(q, 1.6, D(stone, 1.6)) for q in ('0,8 0,40', '~-8,14 0,24 8,14')]
    with sleeves(): X('arm', -4, 50, m, t=2); pl('~4,0! 37,-6 70,0! 70,24 50,48! 24,48! 4,24', red, line, 5, 5, 3.2); [ln(q, 2.8, hi) for q in ('~22,14 40,20 34,34 26,28', '~52,12 58,28 46,40')]; zig(48, 6, line, 7, -73, 73, 4, t=4)
    co(m, line)
def tongued(m, st, scr, big):
    """Scrolled cuffs between two bands of steel, the fingers bare in WoW (the Treemender, Liar's Tongue)."""
    with gl(m, None, m, D(m, 0.4), GDRUM if big else GCUFF, y=58): X('hand', 58, 71, st, t=7, b=4); [I(f'-73,{y} 73,{y}', 1.6, D(st, 0.5)) for y in (62, 67)]; [ln(q, 1.9, scr) for x in range(-54, 73, 30) for q in (f'~{x-10},88 {x-4},77 {x+3},82 {x-2},88', f'~{x+4},76 {x+12},80 {x+8},89')]; X('hand', 93, 106, st, t=6, b=4); I('-73,99 73,99', 1.6, D(st, 0.5)); [P(f'~{x-6},148! {x+6},148! {x+5},158! {x-5},158!', D(m, 1.5), t=4, b=2) for x in (2, 25, 48)]
def watcherface(m, cloth, eyes, lips=None):
    """A pale, long-skulled mask with lidless eyes, in a great stiff collar (the Midgard Serpent, Garona's)."""
    with helm(off=0.03, bulge=lambda x, y: 0.03 * np.exp(-((y - 30) / 50) ** 2) + 0.05 * np.exp(-(x / 40) ** 2 - ((y - 200) / 26) ** 2)):
        X('head', -4, 236, m, t=2, b=3); [O(s * 42, 146, 22, D(m, 1.4), ry=20) for s in (1, -1)]; [O(s * 42, 146, 15, eyes, ry=14, set='black:0c0a10') for s in (1, -1)]; P('~-14,170! 0,130 14,170! 10,182 -10,182', D(m, 1.3), t=8, b=4, dome=True); [I(f'{s*5},176 {s*6},182', 2, 'black') for s in (1, -1)]; P('~-28,200! 0,192 28,200! 22,212 0,216 -22,212', D(m, 1.35), t=9, b=4, dome=True); I('~-26,204 0,206 26,204', 3, lips or 'black:0c0a10'); [S2(q, 8, 0.4, 0.4) for q in ('~10,110 50,100 100,116', '~10,90 50,80 110,96', '~70,170 90,190 80,214', '~16,60 60,50 120,70')]; [O2(x, y, 4, D(m, 1.25)) for x, y in ((90, 60), (120, 90), (60, 40), (150, 120))]
        P2('~0,226! 60,220 120,210! 304,206! 304,276! 60,276 0,288!', cloth, t=4, b=3); [S2(q, 9, 0.45, 0.45) for q in ('~0,240 50,240 110,226', '~0,258 50,262 110,250', '~0,272 30,274 80,270')]
    blade('0.30,1.36 -0.36,1.36 -0.46,1.74 -0.20,1.86 0.10,1.76 0.36,1.60', cloth, both=True, x=0.42, thick=0.03); [horn(f'{x},1.42,-0.30 {x*1.25},1.62,-0.40 {x*1.4},{1.84 if x else 1.9},-0.46', [0.13, 0.17, 0.06], cloth, both=bool(x), flat=0.3, sides=6) for x in (0.24, 0)]
def featherguard(m, strap, edge):
    """A dark winged shell over brown straps (Forestheart, Eversong)."""
    with br(m, None, y=(72, 109)): [X('fore', y, y + 6, strap, t=4, b=2) for y in (76, 92)]; pl('~4,68! 37,62 72,68! 66,88 50,96! 54,110! 26,110! 20,94 8,86', m, edge, 7, 5, 2.6); [ln(q, 2, edge) for q in ('~18,74 36,84 34,104', '~56,74 46,86 44,104')]

def wavecuffs(m, m2, line):
    """Tall, wide, waves lit round the shin (the Unjust's, the Edgewalker's)."""
    with bt(m, None, None, TALL, (30, 34), D(m, 0.5)):
        X('boot', 32, 48, m2, t=4, b=4); [ln(q, 3.4, line) for q in ('~-66,50 -30,54 0,48 30,54 66,50', '~2,54 8,70 2,84', '~26,56 14,72 24,86', '~40,54 48,74 40,88', '~-20,56 -10,72 -20,86', '~-46,56 -38,72 -46,88')]; I('~-66,88 0,92 66,88', 3, line); X('boot', 94, 100, m2, t=5, b=2); [ln(q, 3, D(line, 0.8)) for q in ('~-40,110 0,120 40,110', '~-36,128 0,118 36,128')]; toe(m2, 138, 3)
def barbs(m, th, e):
    """A thorn hedge of a belt (Primal Majesty, the Sharp-Barbed)."""
    with wb(m, D(m, 1.5)): ln('~' + ' '.join(f'{-200+i*13},{121+(4 if i%2 else -4)}' for i in range(32)), 4, D(e, 0.7)); [P(f'~{x-4},121! {x+4},121! {x+d},{121-13*d2}!', th, t=8, b=2) for i, x in enumerate(range(-190, 200, 15)) if abs(x) > 14 for d, d2 in ((3, 1 if i % 2 else -1),)]; pl('~-16,107! 0,112 16,107! 13,122 18,136! 0,131 -18,136! -13,122', e, th, 9, 4); O(0, 121, 4, 'gem:4c7c1c', set='leather:20180c')
def petalrobe(m, leaf, vein, sash, hem, gm):
    """Deathwhisper's and the Failed Experiment's: veined leaves over the shoulders, a dark sash, long petals down the skirt."""
    with ch(m, vein, m, sash):
        P2('~2,10! 30,2 60,-4! 88,10 90,40! 60,58 20,64 2,44!', leaf, t=6, b=5, dome=True); [ln(q, 2, vein) for q in ('~4,16 30,24 70,6', '~4,28 34,38 84,20', '~10,44 40,50 80,36', '~20,60 34,38 30,10', '~60,56 62,30 54,0')]; pl('~-12,20! 0,14 12,20! 16,40 0,62! -16,40', D(leaf, 0.7), vein, 8, 4); X('torso', 66, 126, sash, t=3, b=3); [S(q, 9) for q in ('~-70,76 0,82 70,76', '~-70,92 0,98 70,92', '~-70,108 0,112 70,108')]; I('~-80,66 0,72 80,66', 3, vein)
    with sleeves(): X('arm', -4, 44, leaf, t=4, b=5); [ln(q, 2, vein) for q in ('~4,4 37,16 70,4', '~4,18 37,30 70,18', '~37,-4 37,40')]; rim('arm', 40, 47, D(leaf, 0.6))
    co(D(leaf, 0.7), vein)
    with robe(wide=0.075):
        X('skirt', -4, 134, sash, t=2); folds_((80, 100, 122, 144, 166, 186)); X('skirt', -4, 12, leaf, t=6, b=3); [P2(f'~{x-9},10! {x+9},10! {x+12},50 {x},{92+k}! {x-12},50', leaf, t=5, b=3) for x, k in ((46, 0), (92, 10), (138, 0), (182, 10))]; [ln(f'~{s*x},14 {s*x},80', 2, vein) for x in (46, 92, 138, 182) for s in (1, -1)]
        pl('~-14,8! 14,8! 26,40 16,76 0,96! -16,76 -26,40', leaf, vein, 7, 4, 2.4); [ln(q, 2, vein) for q in ('~0,12 0,90', '~0,30 14,22', '~0,30 -14,22', '~0,52 18,40', '~0,52 -18,40')]; P2('~4,12! 26,8! 22,20! 8,26!', gm, t=8, b=2); pl('~0,84! 16,104 0,132! -16,104', D(leaf, 0.8), vein, 6, 3); X('skirt', 116, 134, hem, t=4, b=2, pat=('drake', 16, 14)); I('-200,117 200,117', 2.6, vein)
def bloom(m, cuff, mid, gold, hot):
    """Potent Cures and the Frozen Glade: a pale padded cuff, a scrolled band, a flower on the hand."""
    with gl(m, None, mid, D(m, 0.4), GDRUM, y=59):
        X('hand', 58, 72, cuff, t=7, b=4); I('-73,60 73,60', 2, D(cuff, 1.4)); [ln(f'~{x-8},82 {x},76 {x+8},82 {x},88', 2, gold) for x in range(-58, 73, 22)]; X('hand', 90, 97, gold, t=5, b=2); flower(37, 114, hot, gold)
def flower(x, y, m, c, r=18):
    for k in range(6): a = k * math.pi / 3; C, S_ = math.cos(a), math.sin(a); P(f'~{x+C*r*0.7-5*S_:.1f},{y+S_*r*0.7+5*C:.1f} {x+C*r:.1f},{y+S_*r:.1f} {x+C*r*0.7+5*S_:.1f},{y+S_*r*0.7-5*C:.1f} {x+C*r*0.3:.1f},{y+S_*r*0.3:.1f}', m, t=7, b=2)
    O(x, y, r * 0.28, c)
def haunted(m, m2, eyes, flame, rag):
    """A wailing face at the front of a scaled drum, flame along its top, rags below (Treacherous, the Monolith)."""
    with pads(at=(0.18, 1.29, 0), start=36, end=-74, long=0.36, wide=0.42):
        P('~-50,0 0,-6 50,0! 52,80! -52,80!', m, t=5, b=5, pat=('drake', 17, 16)); P('~-52,-6 0,-12 52,-6! 52,10! 0,4 -52,10!', D(m2, 1.2), t=9, b=4); [I(f'{x},-6 {x},6', 2, D(m2, 0.5)) for x in range(-44, 50, 11)]; [P(f'~{x-4},34! {x+4},34! {x+2},20 {x},8!', flame, t=8, b=1.5) for x in (-20, -4, 12, 28)]
    horn('0.26,1.44,0.17 0.26,1.34,0.23 0.26,1.16,0.23', [0.08, 0.095, 0.045], m2, slot='shoulders', on='upperarm.l', flat=0.7, sides=8); [horn(f'{x},1.36,0.27 {x},1.355,0.305', [0.026, 0.018], eyes, slot='shoulders', on='upperarm.l', sides=6) for x in (0.225, 0.295)]; horn('0.26,1.27,0.27 0.26,1.25,0.30', [0.036, 0.024], eyes, slot='shoulders', on='upperarm.l', sides=6)
    [horn(f'{x},{y},{z} {x+0.05},{y+0.13},{z} {x+0.03},{y+0.26},{z*1.1}', [0.05, 0.04, 0.003], flame, slot='shoulders', on='upperarm.l', sides=5) for x, y, z in ((0.40, 1.40, 0.06), (0.46, 1.36, -0.04), (0.38, 1.42, -0.10))]; [horn(f'{x},1.10,{z} {x},0.98,{z*1.05}', [0.055, 0.004], rag, slot='shoulders', on='upperarm.l', sides=4, flat=0.3) for x, z in ((0.26, 0.18), (0.36, 0.17), (0.46, 0.10))]
def turban(m, inner, feather, stone):
    """Wound cloth, a stone at the brow, one tall feather."""
    with helm(off=0.035, bulge=lambda x, y: 0.075 * np.exp(-((y - 52) / 34) ** 2) + 0.12 * np.exp(-((y - 4) / 40) ** 2)):
        X('head', -4, 104, m, t=3, b=4); [P(q, D(m, k), t=6, b=5) for q, k in (('~-300,96! -100,92 0,60 60,20! 80,34 20,84 -90,112 -300,112!', 1.15), ('~300,96! 100,92 0,60 -60,20! -80,34 -20,84 90,112 300,112!', 1.05))]; [S2(q, 9, 0.45, 0.45) for q in ('~10,50 70,30 160,40', '~14,64 90,52 200,60', '~16,78 100,72 294,78', '~20,40 90,12 180,14')]; P('~-46,112! -20,84 0,72 20,84 46,112! 0,104', inner, t=5, b=3); O(0, 74, 12, stone, set='gold:a8782c', ry=15)
    horn('0,2.08,0.34 0,2.24,0.36 0,2.44,0.33 0,2.62,0.25', [0.03, 0.10, 0.09, 0.006], feather, both=False, flat=0.3, sides=6); horn('0,2.08,0.35 0,2.30,0.38 0,2.54,0.30', [0.016, 0.014, 0.003], D(feather, 1.5), both=False, sides=5)
def petals(m, g, gold):
    """Gold-edged petals, violet and grey, one row over another (Maz'Nadir, Phrenic Power)."""
    with pads(start=22, end=-60, long=0.34, wide=0.42):
        for i, (y, c) in enumerate(((44, D(g, 0.8)), (22, D(m, 0.8)), (0, g))): [pl(f'~{x-15},{y}! {x+15},{y}! {x+17},{y+22} {x},{y+40}! {x-17},{y+22}', c if (k + i) % 2 else (m if c == g else c), gold, 4 + (2 - i), 4, 3) for k, x in enumerate((-34, 0, 34) if i != 1 else (-46, -17, 17, 46))]
        P('~-52,-6 0,-12 52,-6! 52,6! 0,0 -52,6!', gold, t=9, b=3)
    [horn(f'0.46,1.32,{z} 0.56,1.40,{z*1.2} 0.62,1.50,{z*1.3}', [0.05, 0.035, 0.003], gold, slot='shoulders', on='upperarm.l', flat=0.4, sides=5) for z in (0.10, 0.0, -0.10)]
def lacerim(w, y0, y1, m, m2):
    """Lace: roses in a band."""
    X(w, y0, y1, m, t=5, b=2); y, r = (y0 + y1) / 2, (y1 - y0) * 0.3; [(ring(x, y, r, m2, 1.8), O(x, y, r * 0.35, m2)) for x in range(-int(W[w]) + 8, int(W[w]), int(r * 3.2))]

def locust(m, st, cr, fur):
    """Cloth hung over a studded frame, crystals at its foot, fur below (of the Locusts, the Extensive Mind)."""
    with pads(at=(0.17, 1.30, 0), start=40, end=-76, long=0.36, wide=0.42): P('~-50,0 0,-6 50,0! 52,60! 0,70 -52,60!', m, t=4, b=5); [S(q, 9, 0.5, 0.5) for q in ('~-30,2 -26,30 -34,56', '~-6,0 0,30 -4,60', '~22,2 26,30 20,58')]; P('~-52,-4 -36,-6 -34,60! -52,60!', st, t=8, b=3); P('~52,-4 36,-6 34,60! 52,60!', st, t=8, b=3); [O(s * 43, y, 3.4, D(st, 1.35)) for s in (1, -1) for y in (8, 26, 44)]; P('~-50,56! 0,66 50,56! 50,66! 0,76 -50,66!', D(st, 1.2), t=9, b=3); zig(74, 14, fur, 9, -52, 52, 8, t=5, pat=('fur', 7))
    [horn(f'{x},{y},{z} {x+0.05},{y+0.10},{z*1.1} {x+0.07},{y+0.20},{z*1.1}', [0.05, 0.045, 0.004], cr, slot='shoulders', on='upperarm.l', sides=5) for x, y, z in ((0.50, 1.22, 0.10), (0.54, 1.22, 0.0), (0.50, 1.22, -0.10))]; horn('0.26,1.30,0.0 0.24,1.54,0.0 0.30,1.76,0.02', [0.12, 0.08, 0.004], D(st, 0.85), slot='shoulders', on='upperarm.l', flat=0.5)

def faceplate(m, m2, st, glow, hot):
    """A tall, faceless plate of a helm, stones set up its brow, light over the eyes, shards adrift (the Absolute, Icy Breaths)."""
    with helm(off=0.035, bulge=lambda x, y: 0.05 * np.exp(-(x / 40) ** 2 - ((y - 180) / 50) ** 2) + CAP(0.05, 10)(x, y)):
        X('head', -4, 236, m, t=2, b=3); P2('~100,100! 304,100! 304,246! 200,246 120,254 90,250!', m2, t=3, b=3); P('~-92,60! 0,40 92,60! 100,150 70,236! 0,284! -70,236! -100,150', D(m, 1.15), t=5, b=6, dome=True); P('~-22,186! 0,166 22,186! 14,224 0,248! -14,224', 'black:1c0c14', t=6, b=2); [ln(q, 3.4, D(m, 1.5)) for q in ('~-92,64 -60,130 -70,234', '~92,64 60,130 70,234', '~-70,234 0,280 70,234')]
        [P(f'~{s*8},132! {s*40},112 {s*84},118! {s*56},130 {s*60},176! {s*34},140 {s*12},146!', glow, t=8, b=1.5) for s in (1, -1)]; P('~-8,120! 8,120! 5,160 0,206! -5,160', glow, t=9, b=1.5); [P(f'~{x-7},{y}! {x},{y-14} {x+7},{y}! {x},{y+22}!', st, t=9, b=3) for x, y in ((-62, 190), (62, 190))]; P('0,26 22,84 0,104 -22,84', st, t=10, b=5); [P2(f'~{x},20! {x+30},30! {x+34},90! {x+6},96!', D(m, 0.9), t=5, b=4) for x in (110, 180, 246)]
    horn('0,2.06,0.22 0,2.22,0.20 0,2.40,0.14', [0.08, 0.09, 0.004], m, both=False, sides=4, flat=0.5); horn('0,2.12,0.28 0,2.22,0.28 0,2.32,0.23', [0.004, 0.05, 0.004], st, both=False, sides=4); horn('0.50,1.60,0.10 0.50,1.72,0.10 0.50,1.86,0.10', [0.004, 0.045, 0.004], st, sides=4)

def gildcuff(m, gold, plate, band, f='leather:241c2c', fl=GTUBE):
    """Gold tracery between gilt bands over the wrist (of Saintly Blessings, Soul-Eater's)."""
    with gl(f, None, m, 'black:0a080c', fl, y=56):
        X('hand', 62, 76, plate, t=4, b=3); [rim('hand', a, b, gold, 6) for a, b in ((55, 62), (100, 108))]; X('hand', 95, 99, band, t=5, b=2)
        for x in (37, -10, -56): [ln(q, 2.6, gold) for q in (f'~{x-16},92 {x-18},80 {x-8},76 {x-4},84 {x-11},86', f'~{x+16},92 {x+18},80 {x+8},76 {x+4},84 {x+11},86')]; P(f'~{x-7},74! {x},64 {x+7},74! {x+3},86 {x},94! {x-3},86', gold, t=7, b=3)
        [P(f'~{x-6},150! {x+6},150! {x+5},160! {x-5},160!', 'bone:a89880', t=4, b=2) for x in (2, 25, 48)]; ln('~14,110 28,126 30,144', 3, 'steel:5c5868'); ln('~60,110 46,126 44,144', 3, 'steel:5c5868')
def maw(m, m2, e, hot):
    """A belt painted with a snarling mouth between horned brows (Anetheron's Noose, Waistwrap of Infinity)."""
    with wb(m, None, w=4): X('belt', 107, 112, e, t=4, b=2); X('belt', 131, 135, e, t=4, b=2); pl('~-44,110! 0,116 44,110! 30,128 12,138! -12,138! -30,128', m2, e, 6, 4, 2.6); [ln(f'~{s*40},113 {s*24},120 {s*12},118', 3, hot) for s in (1, -1)]; P('~-9,117! 9,117! 11,126 7,136! -7,136! -11,126', 'black:140808', t=8, b=2); [P(q, 'bone:f0e4d0', t=9, b=1) for q in ('-7,118 -2,118 -4.5,125', '7,118 2,118 4.5,125', '-6,135 -2,135 -4,129', '6,135 2,135 4,129')]; [ln(q, 2.2, hot) for q in ('~54,116 90,122 130,118', '~54,128 90,124 130,130', '~-54,116 -90,122 -130,118', '~-54,128 -90,124 -130,130')]
def councilrobe(m, plate, inlay, dk, stone):
    """Swept plates to a stone at the heart, a strap at each side, a long plated front (of the Iron Council, of the Piercing Light)."""
    with ch(m, plate, m, m):
        P2('~0,14! 24,2 40,-4! 80,-4! 76,18 50,42! 30,46 0,60!', inlay, t=4, b=4); [ln(q, 4.4, plate) for q in ('~40,-4 26,16 30,44', '~80,-4 74,20 50,44 30,48', '~0,20 14,30 28,46')]
        P2('~0,96! 0,122! 18,112 40,82! 44,62 34,72 24,56!', plate, t=6, b=5); P2('~46,60! 58,74 46,100! 20,122! 34,96', D(plate, 0.75), t=5, b=4); P('~-20,64! 0,40 20,64! 14,90 0,104! -14,90', inlay, t=7, b=4); pl('~-10,66! 0,50 10,66! 8,82 0,92! -8,82', stone, plate, 9, 4, 2.4)
        [P2(q, dk, t=4, b=3) for q in ('~66,60! 104,54! 104,62! 66,68!', '~66,82! 104,78! 104,86! 66,90!')]; [P2(f'{x-5},{y-6} {x+5},{y-6} {x+5},{y+6} {x-5},{y+6}', D(plate, 0.8), t=6, b=2) for x, y in ((74, 63), (74, 85))]; [S2(q, 7) for q in ('~90,-2 92,24 88,44',)]
    with sleeves(): X('arm', -4, 40, dk, t=2); P('~4,-4! 70,-4! 68,14 37,38! 6,14', inlay, t=4, b=4); [ln(q, 4, plate) for q in ('~4,-4 6,14 37,39 68,14 70,-4', '~37,-4 34,14 37,36')]; [I(f'~-73,{y} 0,{y+3} 73,{y}', 1.6, D(dk, 1.6)) for y in (26, 33)]
    co(inlay, plate)
    with robe(wide=0.085):
        X('skirt', -4, 134, m, t=2); folds_((66, 88, 110, 134, 158, 184)); P('~-30,-4! 30,-4! 38,134! -38,134!', inlay, t=4, b=3); [ln(q, 4, plate) for q in ('~30,-4 38,134', '~-30,-4 -38,134', '~0,10 20,30 10,60 26,90 0,122', '~0,10 -20,30 -10,60 -26,90 0,122')]
        P('~-24,-4! 24,-4! 14,10 0,20! -14,10', plate, t=6, b=4); P('~-12,-2! 0,3 12,-2! 0,13!', stone, t=8, b=2); pl('~0,92! 9,104 0,122! -9,104', stone, plate, 8, 3, 3); [O(0, y, 3.4, stone, set=plate) for y in (34, 50, 66)]; [P2(f'~{40},{y}! 70,{y+6} 100,{y+2} 100,{y+9} 70,{y+13} 40,{y+7}!', dk, t=5, b=3) for y in (6, 24)]; X('skirt', 126, 134, plate, t=5, b=2)
def nightmare(m, sc, e, st, hot):
    """Scaled breast behind horns, a stone at its heart, chains, a glowing mouth of a buckle, a long pointed apron (of the Waking Nightmare, of Azure Downfall)."""
    with ch(m, e, m, m):
        P2('~2,8! 40,-4! 74,-4! 72,30 56,56! 26,52! 8,60!', sc, t=4, b=4, pat=('scales', 9)); [ln(q, 4.6, e) for q in ('~40,-4 22,18 6,36', '~74,-4 74,30 56,58 28,54 2,68')]; [P2(q, e, t=8, b=4) for q in ('~24,52! 18,34 24,16! 30,36 32,50!', '~40,54! 46,38 60,26! 54,44 50,58!')]
        pl('~-13,28! 0,6 13,28! 8,50 0,66! -8,50', hot, st, 9, 4, 3.6); [ring(30 + i * 8, 70 - i * 0.4 + (i % 2), 4.2, st, 2.2, 3) for i in range(7)]; [S2(q, 8) for q in ('~6,82 24,100 50,112', '~20,78 44,92 78,98', '~4,96 12,112 16,124')]
        P2('~78,-4! 104,-4! 104,24 88,34!', st, t=5, b=4)
    with sleeves(): X('arm', -4, 44, m, t=2); [S(q, 9) for q in ('~4,24 37,36 70,24', '~10,34 40,42 64,34')]; P('~-20,-4! 73,-4! 70,14 50,28! 46,14 37,34! 28,14 12,26! 0,12', st, t=5, b=4); rim('arm', 41, 47, D(m, 0.6), 4)
    co(m, e, lean=0.05)
    with robe(wide=0.085):
        X('skirt', -4, 134, m, t=2); folds_((70, 92, 114, 138, 162, 186)); P2('~10,-4! 60,-4! 74,60 60,134! 40,134! 34,60', D(m, 0.75), t=3, b=3)
        for y, w in ((78, 34), (36, 30), (-4, 26)): P(f'~{-w},{y}! {w},{y}! {w*0.8},{y+24} 0,{y+44}! {-w*0.8},{y+24}', sc, t=5, b=4, pat=('scales', 9)); [ln(f'~{s*w},{y} {s*w*0.8},{y+24} 0,{y+45}', 4.6, e) for s in (1, -1)]; pl(f'~0,{y+24}! 7,{y+33} 0,{y+42}! -7,{y+33}', hot, st, 8, 3, 2.6)
        [ln(q, 4.4, e) for q in ('~30,-4 60,10 100,16 200,14', '~-30,-4 -60,10 -100,16 -200,14')]; X('skirt', 124, 134, e, t=5, b=3)
def vband(m, e, flat, trim, y=(76, 109)):
    """Lady Anacondra's Satin Cuffs and the Decaying Flesh Bands."""
    with br(m, e, y=y): [ln(q, 3, flat) for q in ('~-73,92 -50,84 -26,98 0,84 26,98 50,84 73,92',)]; [O(x, 92, 3, trim) for x in (37, -12, -62)]
