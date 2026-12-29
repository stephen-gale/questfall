"""Designs shared among the bosses' own mail (suits_boss_mail*.py)."""
from bosshide import *
SCM = lambda n=9: ('scales', n)
def winghelm(m, e, dk):
    """A circlet with a nose guard and long cheek pieces, a wing at each temple, the crown bare (of the Lifegiver, Bloodstained Coif)."""
    with helm(off=0.03, snug=0.008):
        X('head', 74, 104, m, t=4, b=4); P2('~0,112! 30,102 92,112! 110,76! 60,60 0,66!', m, t=5, b=4); [ln(q, 3, e) for q in ('~0,113 30,103 92,113', '~0,66 60,60 110,76')]; [ln(q, 2.6, D(m, 1.4)) for q in ('~4,86 40,78 92,92',)]
        P('~-9,104! 0,100 9,104! 11,150 7,184! -7,184! -11,150', m, t=6, b=4, dome=True); I('0,104 0,180', 2, D(m, 1.4)); P2('~80,106! 104,106! 106,180 84,252! 74,240 86,170', m, t=5, b=4); I2('~82,110 88,170 76,238', 2.6, e); I2('~103,110 104,178 86,248', 2, dk)
    horn('0.31,1.86,0.12 0.40,2.00,0.06 0.42,2.22,0.0', [0.09, 0.10, 0.004], e, sides=5, flat=0.35); horn('0.33,1.90,0.02 0.40,2.02,-0.05 0.41,2.16,-0.12', [0.07, 0.07, 0.004], m, sides=5, flat=0.35)
def banded(m, e, dk):
    """Smooth plates bent over the shoulder, each with its groove (Windshrieker, Barrage)."""
    with pads(at=(0.17, 1.30, 0), start=26, end=-70, long=0.36, wide=0.40):
        [P(f'~{-50+i},{y}! 0,{y-8} {50-i},{y}! {52-i},{y+26}! 0,{y+18} {-52+i},{y+26}!', D(m, 1 - i * 0.05), t=8 - i, b=6, dome=True) for i, y in enumerate((-2, 20, 42, 62))]; [ln(f'~{-50+i},{y+24} 0,{y+16} {50-i},{y+24}', 2.4, dk) for i, y in enumerate((-2, 20, 42, 62))]; [ln(f'~{s*50},0 {s*52},84', 4, e) for s in (1, -1)]; Z('~-24,2 14,-2 14,70 -24,70', 1.2, 8)
def bandbracer(m, sc, e):
    """Scales let into bright bands that rise to a point (of True Flight, Sand Reaver)."""
    with br(sc, None, y=(66, 110), pat=SCM(8)): zig(66, 9, m, 40, -73, 73, 9, t=6, b=4); [ln(q, 2, e) for q in ('-73,76 73,76', '-73,99 73,99')]; X('fore', 99, 110, m, t=6, b=4); [P(f'~{x-4},70! {x+4},70! {x+3},104! {x-3},104!', m, t=5, b=3) for x in (0, 72, -72)]
def skirted(m, e, sc, foot, line, fl=None):
    """Boots with a great stiff cuff standing out over a shin of scales (Seafury, Bloodstained)."""
    with bt(foot, None, None, fl or [(28, 0.04), (60, 0.10), (72, 0.105), (76, 0.008), (100, 0.002), (150, 0)], (28, 76), D(foot, 0.6)):
        X('boot', 28, 38, D(m, 1.2), t=5, b=3); P('~-36,44! 36,44! 20,58 0,64 -20,58', e, t=5, b=3); [ln(q, 3, line) for q in ('~-40,42 -14,60 -10,72', '~40,42 14,60 10,72', '~-36,42 0,46 36,42')]; ln('-66,68 66,68', 2.6, line); X('boot', 76, 110, sc, t=3, b=2, pat=SCM(8)); [ln(q, 3, line) for q in ('~-40,114 0,106 40,114', '~-20,130 0,120 20,130')]; toe(D(foot, 1.25), 138, 4)
def gauntlet(m, cuff, e, lines=True):
    """Fluted cuffs standing wide of the wrist (of Kalimdor, Vek'lor's)."""
    with gl(m, None, cuff, D(m, 0.7), GCUFF, y=54):
        rim('hand', 54, 62, e, 6); [ln(f'~{x},64 {x*0.96+1},82 {x},100', 2.4, D(cuff, 0.45)) for x in range(-66, 73, 13)] if lines else 0; ln('~14,64 37,92 60,64', 2.6, D(cuff, 1.6)); X('hand', 101, 107, e, t=5, b=2); [S(f'~8,{y} 37,{y+6} 66,{y}', 7) for y in (114, 126)]; ln('~10,136 37,142 64,136', 2, e)
def pebble(m, m2, bone):
    """Three pale stones on a banded belt (Primalist's Linked, Ossirian's, Lurker's)."""
    with wb(m, None, (105, 137)): [X('belt', y, y + 6, m2, t=5, b=3) for y in (107, 118, 129)]; [O2(x, 121, 2, D(bone, 0.8)) for x in (56, 80, 104, 128, 152, 176)]; O(0, 121, 17, D(bone, 0.85), ry=15); O(0, 121, 12, bone, ry=10); [P2(q, D(bone, 0.95), t=7, b=3) for q in ('~22,114! 34,110 38,120 28,130! 21,126',)]
def scalelegs(m, e, hi, se=None):
    """Broad scales down the leg between shaped bands (Emberweave, Obsidian Scaled, of Qiraji Fury, Sand Reaver)."""
    with hp(m, None, band=se or e, se=se or e): X('torso', 126, 178, m, t=3, b=1, pat=SCM(11)); P('~-30,124! 30,124! 22,160 0,180! -22,160', se or e, t=5, b=3); ln('-200,130 200,130', 3, D(se or e, 1.4)); [ln(q, 5, se or e) for q in ('~30,132 40,150 44,178', '~104,128 96,150 96,178')]
    with lg(m): X('leg', -4, 88, m, t=3, b=1, pat=SCM(11)); ln('4,-4 4,40', 5, se or e); [(ln(f'~-28,{y} -8,{y-6} 4,{y+6} 16,{y-6} 38,{y}', 5, e), I(f'~-28,{y-1} -8,{y-7} 4,{y+5} 16,{y-7} 38,{y-1}', 1.6, hi)) for y in (44, 66)]; X('leg', 82, 90, e, t=5, b=2)
def havoc(m, sc, fur, sp):
    """Scaled plate with a wall by the neck, spikes over it, fur below (of Havoc, of the Abandoned)."""
    with pads(at=(0.18, 1.31, 0), start=24, end=-60, long=0.36, wide=0.40): P('~-50,-4! 0,-10 50,-4! 54,60! 0,68 -54,60!', sc, t=6, b=6, pat=('drake', 14, 14)); [ln(q, 7, m) for q in ('~-50,-4 -54,60 0,68 54,60 50,-4',)]; [O(x, y, 2.8, D(sp, 1.2)) for x, y in ((-51, 14), (-53, 40), (51, 14), (53, 40), (-28, 66), (0, 68), (28, 66))]; P('~-16,-6! 16,-6! 12,28 0,40! -12,28', m, t=8, b=4); O(0, 10, 7, D(sc, 0.5), set=sp); zig(70, 14, fur, 8, -54, 54, 10, t=4, pat=('fur', 7))
    blade('-0.17,1.24 0.17,1.24 0.17,1.44 0.06,1.60 -0.10,1.56 -0.16,1.42', m, slot='shoulders', on='upperarm.l', both=True, x=0.20, thick=0.035)
    [horn(q, r, sp, slot='shoulders', on='upperarm.l') for q, r in (('0.38,1.40,0.06 0.42,1.54,0.07 0.50,1.68,0.08', [0.07, 0.05, 0.004]), ('0.40,1.38,-0.10 0.46,1.50,-0.12 0.54,1.62,-0.13', [0.06, 0.045, 0.004]), ('0.52,1.24,0.0 0.62,1.28,0.0 0.64,1.38,0.0', [0.035, 0.03, 0.004]))]
def furred(m, fur, palm, stone, set_):
    """A stone on a painted cuff between two rolls of fur (Wrath Infused, Fathomheart)."""
    with gl(palm, None, m, D(palm, 0.8), [(54, 0.03), (62, 0.045), (70, 0.02), (94, 0.016), (102, 0.03), (110, 0.004), (170, 0)], y=52): [X('hand', a, b, fur, t=8, b=7, pat=('fur', 8)) for a, b in ((50, 70), (94, 110))]; [pl(f'~{x},73! {x+9},82 {x},92! {x-9},82', stone, set_, 6, 3, 2.6) for x in (37, -36)]; [I(q, 2, D(m, 1.6)) for q in ('~-73,76 -50,74 -36,72', '~-73,90 -50,92 0,88', '~0,76 20,74 28,82')]
def drakeboots(m, plate, e, foot):
    """High boots, a long glossy plate on the shin under looped edges (Outland Striders and theirs)."""
    with bt(m, None, None, [(26, 0.05), (40, 0.055), (100, 0.012), (150, 0)], (26, 106), D(foot, 0.6)):
        X('boot', 26, 32, e, t=6, b=3); P('~-22,30! 22,30! 24,56 0,82! -24,56', plate, t=6, b=6, dome=True); Z('~-8,36 8,36 6,66 -6,66', 1.6, 7); [ln(q, 3.6, e) for q in ('~-30,32 -32,64 0,92 32,64 30,32', '~-46,34 -46,76 0,102 46,76 46,34')]; X('boot', 100, 107, D(m, 0.7), t=5, b=3); X('boot', 107, 156, foot, t=3, b=2); [S(f'~-40,{y} 0,{y+5} 40,{y}', 7) for y in (116, 126)]; toe(D(foot, 1.2), 138, 3)
def firebracers(m, rock, hot):
    """Rock cracked with fire between clay bands (Blackfathom Warbands; the Fire Crest's own cuffs)."""
    with br(rock, None, y=(62, 112)): [X('fore', a, b, m, t=6, b=5) for a, b in ((62, 74), (100, 112))]; [P(q, m, t=5, b=4) for q in ('~4,100! 20,92 40,100!', '~-60,74! -40,84 -20,74!')]; [ln(q, 3, hot) for x in (37, -36) for q in (f'~{x-20},84 {x-6},88 {x+4},78 {x+20},84', f'~{x-6},88 {x-2},98', f'~{x+4},78 {x+10},94')]
def lasher(m, e, hot):
    """Ribs of dark shell to a glowing sternum, a skull at the belt (Chestguard of the Lasher, of Insidious Intent)."""
    with ch(m, e, m, m):
        P('~-10,6! 10,6! 16,60 0,80! -16,60', D(e, 1.1), t=5, b=3); [P(f'~0,{y}! 5,{y+7} 0,{y+14}! -5,{y+7}', hot, t=8, b=1) for y in (14, 34, 52)]
        [P2(f'~4,{y+10}! 34,{y} 74,{y-8}! 100,{y-4}! 98,{y+8} 60,{y+10} 28,{y+18}! 6,{y+18}!', m, t=6 - i * 0.3, b=5) for i, y in enumerate((6, 24, 42, 60))]; [I2(f'~4,{y+10} 34,{y} 74,{y-8} 100,{y-4}', 1.8, e) for y in (6, 24, 42, 60)]; [P2(q, D(e, 0.8), t=8, b=3) for q in ('~34,4! 42,-4! 40,14!', '~70,20! 80,8! 78,26!', '~84,44! 94,34! 90,52!')]
        zig(82, 14, D(m, 0.7), 11, h=10, t=6, b=3); X('torso', 104, 126, m, t=6, b=4); ln('-200,105 200,105', 3, e); P('~-14,100! 0,94 14,100! 15,114 7,122! 6,128! -6,128! -7,122! -15,114', e, t=9, b=5, dome=True); [P(f'~{s*3},110! {s*11},105 {s*11},114! {s*5},116!', hot, t=11, b=1) for s in (1, -1)]; P2('~22,108! 50,106! 44,122! 24,120!', D(m, 1.5), t=8, b=3)
    with sleeves(): X('arm', -4, 44, m, t=2, pat=SCM(9)); [P(f'~{4+i*3},{y}! 37,{y-6} {70-i*3},{y}! {66-i*3},{y+14}! 37,{y+20} {8+i*3},{y+14}!', D(m, 1.3), t=6 - i * 0.5, b=4) for i, y in enumerate((2, 16))]; [ln(f'~{8+i*3},{y+14} 37,{y+20} {66-i*3},{y+14}', 2, e) for i, y in enumerate((2, 16))]; zig(42, 10, m, 9, -73, 73, 7, t=4, b=2)
def starlegs(red, e, sc, shin_):
    """Copper vines over scales, a wrapped knee, a plain shin (Starstalker, Tumultuous Storm)."""
    with hp(red, None, band=D(red, 0.8)): X('torso', 134, 178, red, t=2.4, b=1); P2('~34,150! 70,140! 90,178! 40,178!', sc, t=4, b=2, pat=SCM(8)); P('~-10,124! 0,130 10,124! 6,146 0,156! -6,146', e, t=8, b=3); [ln(q, 5, e) for q in ('~4,130 24,140 30,166', '~22,126 40,146 34,176', '~60,126 52,146 70,162 66,178', '~100,130 80,142 92,166')]; [P2(q, e, t=7, b=3) for q in ('~48,132! 58,130 54,150!', '~62,150! 72,148 66,168!')]; ring(0, 0, 0.1, e, 0.1) if 0 else [ring(s * 84, 134, 5, 'steel:3c4c64', 3) for s in (1, -1)]
    with lg(red): X('leg', -4, 24, sc, t=3, b=2, pat=SCM(9)); [ln(q, 4, e) for q in ('~-20,-4 -6,14 -16,30', '~28,-4 14,14 24,30')]; P('~-34,24! 0,30 44,18! 46,38! 0,48 -34,42!', 'leather:5c3420', t=6, b=4); [S(q, 6) for q in ('~-30,32 0,38 42,28',)]; X('leg', 44, 60, sc, t=3, b=2, pat=SCM(8)); [ln(q, 3.4, e) for q in ('~-20,46 4,64 28,46',)]; X('leg', 60, 90, shin_, t=4, b=3); [Z(q, 1.5, 7) for q in ('0,64 10,64 8,88 2,88',)]; ln('~-34,60 4,68 40,60', 3, e)
def watch(arc):
    """A black iron bulwark, a chain over it, fire caught behind a runed hoop (Observer's Mantle, Amice of the Stoic Watch)."""
    IR = 'steel:2c3032'
    with pads(at=(0.18, 1.31, 0), start=18, end=-56, long=0.34, wide=0.38): P('~-50,-6! 0,-12 50,-6! 52,64! 0,72 -52,64!', IR, t=6, b=6); [P(f'~{x-7},{y}! {x+7},{y}! {x+7},{y+14}! {x-7},{y+14}!', 'steel:484e50', t=8, b=3) for x, y in ((-36, 4), (36, 4), (-36, 44), (36, 44))]; O(0, 26, 15, 'steel:4c5456'); O(0, 26, 9, IR); O(0, 26, 4.5, arc, set='steel:5c6466'); [ln(f'~{s*50},{62} {s*30},{76}', 7, 'steel:3c4244') for s in (1, -1)]
    blade('-0.19,1.20 0.19,1.20 0.24,1.40 0.17,1.44 0.18,1.58 0.05,1.70 -0.06,1.66 -0.16,1.56 -0.21,1.40', IR, slot='shoulders', on='upperarm.l', both=True, x=0.205, thick=0.045)
    horn('0.38,1.38,0.0 0.44,1.56,0.0 0.50,1.82,0.0', [0.09, 0.09, 0.003], 'glow:f8a820', slot='shoulders', on='upperarm.l', sides=6, flat=0.6); horn('0.44,1.36,0.03 0.52,1.48,0.03 0.56,1.62,0.03', [0.06, 0.05, 0.003], 'glow:f05810', slot='shoulders', on='upperarm.l', sides=5)
    horn('0.58,1.24,0.0 0.72,1.36,0.0 0.74,1.52,0.0 0.62,1.64,0.0', [0.05, 0.06, 0.055, 0.01], 'steel:4c4844', slot='shoulders', on='upperarm.l', sides=6, rings=9); [horn(f'{x},{y},{z} {x+0.02},{y+0.04},{z}', [0.02, 0.012], arc, slot='shoulders', on='upperarm.l', sides=5) for x, y in ((0.70, 1.38), (0.74, 1.48)) for z in (0.055, -0.055)]
    [horn(f'{0.30+i*0.055},{1.42-i*0.012},{0.16-i*0.012} {0.35+i*0.055},{1.42-i*0.012},{0.16-i*0.012}', [0.026, 0.026], 'steel:6c7476' if i % 2 else 'steel:50585a', slot='shoulders', on='upperarm.l', sides=6, flat=0.5 if i % 2 else 1.0) for i in range(6)]
def toggled(m, band, slv):
    """Buttoned with wooden pegs, bands swept to a point (of a Thousand Cuts, of Forgotten Kings)."""
    with ch(m, band, m, D(m, 0.7)):
        ln('0,-4 0,60', 2.4, D(m, 0.4)); [P(f'-13,{y} 13,{y} 13,{y+6} -13,{y+6}', 'copper:6c3c20', t=8, b=3) for y in (10, 22, 40)]; [ln(f'~{s*13},{y+3} {s*20},{y+1}', 2.6, 'copper:8c5430') for y in (10, 22, 40) for s in (1, -1)]; [P2(q, band, t=6, b=4) for q in ('~0,66! 28,48 84,44! 84,52! 32,60 0,80!', '~0,96! 28,82 74,82! 74,89! 30,93 0,108!')]; [I2(q, 1.8, D(band, 1.4)) for q in ('~0,66 28,48 84,44', '~0,96 28,82 74,82')]; P('~-10,56! 0,50 10,56! 0,70!', 'copper:6c3c20', t=7, b=3); [S2(q, 8, 0.5, 0.45) for q in ('~24,8 30,24 26,42', '~50,6 54,24 50,40', '~20,112 40,116 60,110')]; X('torso', 116, 126, D(m, 0.6), t=5, b=3)
    with sleeves(): X('arm', -4, 28, slv, t=5, b=5); [ln(q, 3, D(slv, 0.5)) for q in ('~14,2 30,10 26,24', '~60,2 44,10 48,24')]; ln('~-73,28 0,28 37,34 73,28', 4, band); X('arm', 30, 48, D(m, 0.7), t=2, b=2); rim('arm', 40, 48, 'black:18161a', 4)
def stonebands(m, gmm):
    """Basket-woven leather under a stone plate lit from within (Interwoven Scale, Limb Regeneration)."""
    with br(m, D(m, 1.4), y=(64, 111), w=6): [P(f'{x},{y} {x+7},{y} {x+7},{y+5} {x},{y+5}', D(m, 1.25), t=4, b=2) for i, y in enumerate(range(73, 102, 7)) for x in range(-70 + (i % 2) * 5, 70, 11)]; [pl(f'~{x-14},76! {x},70 {x+14},76! {x+10},98 {x},104! {x-10},98', 'steel:3c403c', D(m, 1.6), 7, 4) for x in (37, -36)]; [P(f'~{x+d},84! {x+d+4},88 {x+d},93! {x+d-4},88', gmm, t=9, b=1) for x in (37, -36) for d in (-6, 5)]
