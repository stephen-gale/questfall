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
