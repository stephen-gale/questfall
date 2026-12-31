# The bosses' own plate, sheets 111 to 116.
from bosskit import *
from suits_boss_plate2 import tall_boots, core_boots, talon_pads, notched, blessed, dignity
from suits_set_paladin import tilt, around
from suits_set_warrior import edge, scr, flat, fp, dish, ringed, half, leaf, R_

# Shoulders written as they're seen worn, arms down (out, up, forward in metres: see SETS.md), and turned here to how the body is modelled, arms out.
def wn(q, a=21, p=15, k=1.05):
    """Points as they're worn ('out,up,forward ...', or a list of rows), carried back to the shoulder's own: the arm takes them outwards, forward and down, and the head sits lower than it's modelled."""
    if isinstance(q, str): return wn([q], a, p, k)[0]
    lo = [' '.join(f'{x-0.03:.4f},{1.15+(y-1.30)*0.86:.4f},{z:.4f}' for x, y, z in (tuple(map(float, w.split(','))) for w in r.split())) for r in q]
    return [' '.join(f'{0.212+(x-0.212)*k:.3f},{1.107+(y-1.107)*k:.3f},{z:.3f}' for x, y, z in (tuple(map(float, w.split(','))) for w in r.split())) for r in tilt(lo, a, p)]
def wf(*rows, **k): return form(*wn(rows), **k)
def wh(q, r, m, **k): horn(wn(q), r, m, **{**dict(slot='shoulders', on='pad', sides=7, rings=5), **k})
def wr(q, r, m, rm, **k): ringed(wn(q), r, m, rm, **{**dict(slot='shoulders', on='pad', sides=8, rings=11), **k})
def wl(at, r, m, **k): halo(wn(at), r, m, **k)
def wfl(at, h, w, m, lean='0,0,0', **k): flame(wn(at), h, w, m, lean=lean, **k)
def wst(at, d, r, m, **k):
    """A blunt stud standing off a plate at `at`, looking the way `d` goes."""
    a, b = [np.array([float(v) for v in q.split(',')]) for q in (at, d)]; b = b / np.linalg.norm(b); j = lambda p: ','.join(f'{v:.3f}' for v in p); wh(' '.join(j(a + b * t) for t in (-r * .4, r * .5, r * .95)), [r, r * .92, r * .35], m, **{**dict(sides=7, rings=3), **k})
def whole(m, t=5, b=6, **k): P('~-50,-3! 50,-3! 50,83! -50,83!', m, t=t, b=b, **k)
E3 = lambda q, w, m, h=1.5: (I(q, w * 1.45, D(m, 0.3)), I(q, w, m), I(q, w * 0.32, D(m, h)))
E4 = lambda q, w, m, h=1.5: (I2(q, w * 1.45, D(m, 0.3)), I2(q, w, m), I2(q, w * 0.32, D(m, h)))
def drum(c, d, prof, n=9, **k):
    """Discs and hoops on an axle: `c` its middle (out,up,forward, as worn), `d` the way it points, prof (radius, how far along) from the first row to the last; n - 1 sides. Painted, x goes round it from its foot (0; its seam above) and y from the first row to the last."""
    c, d = [np.array([float(v) for v in q.split(',')]) for q in (c, d)]; d = d / np.linalg.norm(d); f = np.array([0, 0, 1.0]); u = np.cross(d, f); u = -u if u[1] > 0 else u; u /= np.linalg.norm(u); w = np.cross(d, u)
    return form(*wn([' '.join(','.join(f'{v:.4f}' for v in c + d * t + r * (u * math.cos(a) + w * math.sin(a))) for a in np.linspace(-math.pi, math.pi, n)) for r, t in prof]), **{**dict(hard=True, thick=0.03, step=(5, 27)), **k})
def cog(n, y, m, gap=0.5, **k):
    """The outline of a toothed wheel on a drum: n teeth standing out to its first row, cut in as far as y."""
    q = []; [q.extend((f'{-50+100*(i+a)/n:.1f},{b}!') for a, b in ((0, y), (gap / 2, 0), (gap / 2 + 0.5 * gap, 0), (gap / 2 + gap * 0.6, y))) for i in range(n)]; P('~' + ' '.join(q) + f' 50,{y}! 50,83! -50,83!', m, **{**dict(t=6, b=5), **k})
def shardof(at, d, l, r, m, **k):
    """A cut crystal in the air: its middle, the way it points, half its length, its girth."""
    a, b = [np.array([float(v) for v in q.split(',')]) for q in (at, d)]; b = b / np.linalg.norm(b) * l; j = lambda p: ','.join(f'{v:.3f}' for v in p); wh(' '.join(j(a + b * t) for t in (-1, -0.15, 0.25, 1)), [0.003, r, r * .9, 0.003], m, **{**dict(sides=5, rings=4, flat=0.6), **k})

def wave_boots(m, cuff, hi, e, sole):
    """Tall, plain above, one lit sweep of leather down the shin with a pale edge (Glider's, Battlescar)."""
    with bt(m, None, cuff, [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 52), sole):
        P('~-16,58! 0,54 20,60! 24,84 10,104 -4,98! -18,80', hi, t=5, b=5, dome=True); l1('~-30,74 -14,96 4,104 22,92 34,68', 4, e); Z('~-6,62 10,62 10,84 -4,84', 1.6, 5); [lame(y, D(m, 0.9 + 0.25 * (i % 2)), 5, 8, 6) for i, y in enumerate((110, 118, 126))]; toe(D(m, 0.55), 134, 5)
def coil_boots(m, hi, e, sole):
    """Tall, a bent plate at the knee with a rounded eye in it, a waist and a second plate below (Valiance, the Resilient)."""
    with bt(m, None, None, [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 42), sole):
        pl('~-34,37! 34,37! 30,52 0,72! -30,52', D(m, 1.3), e, 6, 4, 3); pl('~-12,44! 0,40 12,44! 13,54 0,62 -13,54', hi, D(e, 1.2), 8, 4, 2.2); [ln(q, 2.4, e) for q in ('~32,56 24,74 26,98', '~10,74 14,84 8,100')]; pl('~-10,78! 0,74 10,78! 14,100 -14,100', D(m, 1.35), None, 6, 4); X('boot', 99, 105, D(m, 0.6), t=5, b=2); toe(D(m, 0.5), 134, 5); I('~-46,126 0,118 46,126', 2.4, e)

with suit('plate111', 'knight'):
    # Pauldrons of the Argent Sentinel: one long shield of lilac crystal in a stepped gold frame, a rose stone near its peak shining white, slivers of crystal hanging in the air round it
    CR, GO, GD_ = 'blued:a48cc8', 'gold:c09430', 'gold:8c6420'
    with wf(ar(.40, 1.24, 1.02, .25), ar(.56, 1.10, .96, .29), ar(.655, .93, .87, .25), thick=0.035): P('~-50,0! 50,0! 50,60! 40,72 0,84! -40,72 -50,60!', GD_, t=5, b=5); E3('~-50,58 -40,70 0,81 40,70 50,58', 5, GO); scr(-46, 20, 46, 70, GD_, 16, 3)
    with wf(ar(.225, 1.69, 1.56, .035), ar(.33, 1.61, 1.27, .21), ar(.46, 1.44, 1.09, .285), ar(.585, 1.20, 1.02, .28), ar(.655, 1.00, .95, .235), thick=0.035, rise=0.7):
        P('-50,-3! 50,-3! 50,40! 37,47! 37,82! 0,86! -37,82! -37,47! -50,40!', GO, t=5, b=6); P('~-40,10! 0,6 40,10! 41,37! 29,46! 29,71! 0,76! -29,71! -29,46! -41,37!', CR, t=6, b=6)
        [P2(q, D(CR, k), t=7, b=3) for q, k in (('2,48! 16,46! 12,73! 2,75!', 1.22), ('17,46! 28,48! 28,69! 13,72!', 0.9), ('24,14! 39,14! 40,36! 30,42! 20,34!', 1.1), ('4,46! 19,38! 28,43! 18,46!', 1.3))]
        [I2(q, .8, 'blued:cdbcec') for q in ('~2,47 10,46 18,45 28,46', '~17,45 15,58 12,72', '~24,34 30,26 37,16', '~22,34 30,41', '~6,52 9,62 5,72')]; E3('-50,0 -50,40 -37,47 -37,82 0,85 37,82 37,47 50,40 50,0', 4, GO); I('~-40,10 0,6 40,10 41,37 29,46 29,71 0,76 -29,71 -29,46 -41,37', 1.8, D(GO, 0.45), closed=True)
        P('0,14! 19,30! 0,46! -19,30!', GO, t=11, b=4); P('0,20! 13,31! 0,41! -13,31!', 'gem:c03c84', t=13, b=6); P('0,23! 7,31! 0,37! -7,31!', 'glow:ffe0fa', t=14, b=2); scr(-34, 14, 34, 70, CR, 6, 5)
    for at, d, l, r in (('.44,1.66,.02', '.25,1,.1', .10, .042), ('.62,1.62,.03', '.6,1,0', .12, .085), ('.68,1.44,.16', '1,-.25,.2', .09, .055), ('.60,1.40,-.16', '1,.4,-.4', .10, .055), ('.36,1.74,.05', '.6,1,0', .065, .03), ('.71,1.27,.02', '.7,-1,0', .11, .045), ('.52,1.44,.24', '.3,.5,1', .07, .036), ('.47,1.68,-.10', '-.2,1,-.3', .06, .03)): shardof(at, d, l, r, 'blued:cdb8ec')
    wl('.47,1.47,0', .26, 'x:8070ff', alpha=.75); wl('.45,1.46,0', .11, 'x:ffffff', alpha=.9); [ray(wn('.45,1.46,0'), wn(b), .03, 'x:a090ff', alpha=.45) for b in ('.66,1.80,.05', '.82,1.52,.12', '.74,1.62,-.2', '.42,1.86,-.05')]
    #--
    BD_, BO, TL = 'leather:2c1a12', 'bone:9c7a50', 'glow:1c9c8c'
    with ch(BD_, 'copper:7c4c28', BD_, 'leather:22140e'):   # Chestguard of the Warlord: a rib cage, a skull at its heart
        P2('~2,8! 40,2 78,10! 86,40 74,66 60,96 50,120! 4,124!', 'leather:4a2e1c', t=4, b=4); [ln(f'~4,{y+8} 30,{y+2} 60,{y-6} 82,{y+4}', 5, BO) for y in (20, 32, 46, 82, 94)]; [P(f'~-9,{y} 0,{y-6} 9,{y} 0,{y+7}', 'bone:b8986c', t=9, b=3) for y in (16, 28, 40, 90, 102, 114)]; P2('~14,104! 44,98 58,108! 44,122 18,120', BO, t=6, b=4); P('~-17,52! 0,46 17,52! 20,66 11,74 9,86! -9,86! -11,74 -20,66', 'bone:c4a878', t=11, b=6, dome=True); [O(s * 7, 64, 4, 'black:0a0604', set='bone:8c6c44') for s in (1, -1)]; P('-2.5,71 2.5,71 0,77', 'black', t=5, b=1); [I(f'{x},79 {x},86', 1.4, 'leather:4a2e1c') for x in (-5, 0, 5)]; [P2(q, TL, t=8, b=2) for q in ('~62,24! 74,26 72,40! 64,36!', '~70,46! 80,44 76,58!')]
    sl(BD_, 'copper:5c3820'); co(BD_, 'copper:7c4c28')
    with br('leather:4a3222', 'copper:7c5030', y=(62, 109), w=5):   # Bracers of Justice: a violet stone in crossed bands
        [l1(q, 4.4, 'leather:7c5a3c') for q in ('~-20,66 37,86 73,102', '~73,68 37,86 -10,104')]; [P(f'~{x-12},86 {x},76 {x+12},86 {x},96', 'steel:7c7480', t=5, b=3) for x in (-4, 74, -72)]; gem(37, 86, 8, 'gem:a03cc0', 'copper:8c603c')
    with gl('leather:5c2410', None, 'leather:7c3414', 'black:180804', GCUFF, y=58):   # Gauntlets of Martial Perfection
        rim('hand', 57, 66, 'copper:a04c1c', 8); [P(f'{x},{y-6} {x+5},{y} {x},{y+6} {x-5},{y}', 'glow:0c8c54', t=5, b=2) for x, y in ((20, 78), (54, 78), (37, 72), (28, 90), (46, 90), (-10, 82), (-40, 82))]; rim('hand', 97, 105, 'copper:a04c1c', 7); pl('~12,108! 37,102 62,108! 58,124 37,134! 16,124', 'crystal:30c08c', 'copper:a8541c', 7, 5, 3); [P(f'~{x-6},140! {x},136 {x+6},140! {x},151!', 'crystal:1c9c64', t=5, b=2) for x in (2, 25, 48)]
    with wb('leather:5c4630', 'copper:9c8058', w=5):   # Girdle of Truth
        [l1(q, 4, 'bone:a88c64') for q in ('~10,108 16,121 10,134', '~-10,108 -16,121 -10,134', '~40,112 62,118 90,130', '~-40,112 -62,118 -90,130', '~22,134 40,124 60,132', '~-22,134 -40,124 -60,132')]; pl('~-13,104! 13,104! 11,138 -11,138', 'bone:8c7450', 'bone:c0a478', 8, 3); gem(0, 121, 7, 'gem:7c3cb0', 'bone:c0a478', 11)
    HJ, HL = 'steel:5c4c46', 'cloth:8c549c'
    with hp(HJ, 'copper:a87850', band='copper:906643'):   # Legplates of the Holy Juggernaut
        cod('copper:906643', 'copper:c89868', 128, 172, 24); gem(0, 144, 7, 'gem:ad6bad', 'copper:c89868'); tasset('copper:7c5638', 'copper:c89868'); l1('~50,150 70,146 88,150', 2.4, HL); l1('~52,160 70,156 88,160', 2.4, HL)
    with lg(HJ, 'copper:906643'): pl('~-26,-2! 6,-6 42,0! 44,28 12,44! -22,30', 'copper:7c5638', 'copper:c89868', 5, 5); l1('~-10,8 12,16 32,8', 2.4, HL); l1('~-6,18 12,26 28,18', 2.4, HL); knee('copper:a0744c', 'copper:d8a878', 57, 1.15); gem(0, 56, 4.5, 'gem:ad6bad', 'copper:c89868'); shin('copper:7c5638', 'copper:c89868', 73, 88)
    coil_boots('leather:5c4834', 'steel:7c7484', 'copper:a08058', 'black:141216')   # Boots of Valiance

with suit('plate112', 'knight'):
    # Glimmering Steel Mantle: a bronze beast's head looks out from each shoulder with its mouth open on white fire, a crown of hooks and scrolls on its brow, a ribbed gorget with a curl under its jaw; a great ringed tusk before it and one behind, from beside the wearer's ear down round and out, a violet flap with a sea-green stone hung on each
    BZ, BO_, GR = 'copper:a8581c', 'gold:d89a34', 'crystal:18a48c'; DZ = 'copper:6c2c14'
    with wf(ar(.24, 1.50, 1.12, .20), ar(.36, 1.42, 1.02, .24), ar(.50, 1.22, .94, .23), ar(.56, .98, .86, .17), thick=0.03): whole(DZ); [S(q, 7) for q in ('~-40,20 0,14 40,20', '~-40,44 0,38 40,44')]
    with wf(ar(.31, 1.94, 1.66, .13, .0), ar(.37, 1.86, 1.50, .19), ar(.48, 1.76, 1.42, .205), ar(.60, 1.60, 1.36, .19), ar(.70, 1.42, 1.30, .155), ar(.72, 1.36, 1.29, .15), thick=0.035, rise=0.9):
        P('~-50,-2! -20,-2! 0,8! 20,-2! 50,-2! 50,80! 38,86! 30,79! 20,86! 12,80! 0,87! -12,80! -20,86! -30,79! -38,86! -50,80!', BZ, t=5, b=6); P('~-13,6! 0,12 13,6! 15,40 17,64! 0,72! -17,64! -15,40', D(BZ, 1.2), t=9, b=7, dome=True)
        [E3(f'~-16,{y} 0,{y+5} 16,{y}', 2.4, BO_) for y in (18, 27, 36, 45, 54)]; [(P(f'~{s*20},30! {s*34},22 {s*46},28! {s*46},46! {s*32},50 {s*21},42!', D(BZ, 0.62), t=6, b=3), P(f'~{s*20},24! {s*34},14 {s*49},20! {s*49},30! {s*34},26 {s*22},36!', D(BZ, 1.25), t=11, b=5), O(s * 32, 39, 4.6, 'black:2c0c04', set=BO_), O(s * 32, 39, 2.2, 'glow:ffd070'), E3(f'~{s*20},52 {s*34},58 {s*48},52', 3.2, BO_), E3(f'~{s*19},66 {s*34},72 {s*48},68', 3.4, BO_), P(f'~{s*44},58! {s*50},58! {s*50},68! {s*43},66!', GR, t=8, b=3)) for s in (1, -1)]
        E3('~-24,68 -12,62 0,74 12,62 24,68', 4, BO_); [S2(q, 5) for q in ('~22,60 34,66 46,62', '~22,10 32,4 44,8')]; [E4(q, 2.4, BO_) for q in ('~20,2 28,10 38,8 36,2 30,3',)]
    for z in (-.12, -.08, -.03, .03, .08, .12): wh(f'.69,1.37,{z} .705,1.30,{z*1.04:.3f} .70,1.245,{z*1.05:.3f}', [.026, .024, .004], 'blued:d89838', sides=5, rings=3)
    with wf(half(.56, 1.23, .17, r0=.34), half(.70, 1.20, .20, r0=.36), half(.70, 1.12, .20, r0=.36), half(.66, 1.00, .195, r0=.36), half(.57, .88, .13, r0=.36), thick=0.04, rise=0.8):
        P('~-50,-2! 50,-2! 50,56! 26,72 6,80! 0,86! -6,80! -26,72 -50,56!', BZ, t=5, b=6); E3('~-49,8 0,6 49,8', 5, BO_); E3('~-49,20 0,20 49,20', 3, BO_); [P2(f'~{4},{y}! {18},{y-3} {40-i*5},{y-5}! {38-i*5},{y+1}! {18},{y+4} {5},{y+5}!', 'steel:2c1c30', t=4, b=1) for i, y in enumerate((30, 40, 50, 60))]; E3('0,24 0,82', 4, BO_); E3('~-49,54 -26,70 -6,78 0,84 6,78 26,70 49,54', 4, BO_)
    for z in (-.12, -.075, -.025, .025, .075, .12): wh(f'.67,1.21,{z} .685,1.27,{z:.3f} .68,1.30,{z:.3f}', [.025, .023, .006], 'blued:c87c2c', sides=5, rings=3)
    wh('.60,.93,0 .66,.86,0 .73,.87,0 .73,.94,0 .68,.94,0', [.036, .034, .028, .024, .012], 'blued:c88428', sides=6, rings=8)
    [wh(q, r, 'blued:c88428', sides=6, rings=7) for q, r in (('.53,1.70,.0 .60,1.82,0 .57,1.92,0', [.05, .03, .002]), ('.60,1.58,.0 .68,1.68,0 .67,1.78,0', [.045, .028, .002]))]; [wh(f'.55,1.62,{s*.15} .60,1.72,{s*.18} .575,1.83,{s*.17}', [.045, .032, .002], 'blued:9c6420', sides=6, rings=6) for s in (1, -1)]; [wh(f'.32,1.82,{s*.10} .32,1.93,{s*.12} .39,1.97,{s*.13} .43,1.91,{s*.13} .39,1.88,{s*.13}', [.05, .044, .034, .026, .012], 'blued:c07a24', sides=6, rings=9) for s in (1, -1)]
    for s in (1, -1):
        wr(f'.31,1.95,{s*.19} .29,1.72,{s*.25} .30,1.46,{s*.30} .37,1.26,{s*.32} .50,1.17,{s*.32} .60,1.20,{s*.32} .72,1.34,{s*.31}', [.03, .066, .086, .094, .092, .074, .003], 'blued:a8845c', 'blued:4c2c20', n=8, t0=.10, t1=.46, w=.016, up=.007)
        wr(f'.50,1.17,{s*.32} .55,1.18,{s*.32} .60,1.20,{s*.32}', [.08, .077, .07], 'blued:a8845c', 'blued:189c84', n=1, t0=.72, t1=.72, w=.05, up=.012, rings=3); wr(f'.50,1.17,{s*.32} .55,1.18,{s*.32} .60,1.20,{s*.32}', [.08, .077, .07], 'blued:a8845c', 'blued:d89a34', n=2, t0=.42, t1=1.0, w=.014, up=.017, rings=3)
        with wf(f'.27,1.40,{s*.355} .36,1.32,{s*.385} .47,1.24,{s*.395}', f'.27,1.17,{s*.375} .36,1.13,{s*.405} .47,1.10,{s*.405}', f'.30,.94,{s*.36} .38,.92,{s*.375} .47,.94,{s*.37}', thick=0.022, step=(20, 16)): P('~-50,0! 50,0! 50,62! 0,82! -50,62!', BO_, t=5, b=4); P('~-38,4! 38,4! 38,56! 0,70! -38,56!', 'cloth:704c8c', t=6, b=3); [S(q, 7) for q in ('~-18,6 -14,30 -20,50', '~14,6 18,26 12,44')]; P('0,36! 15,50! 0,64! -15,50!', BO_, t=9, b=3); P('0,40! 11,50! 0,60! -11,50!', GR, t=11, b=5); I('-9,50 0,42 9,50', 1.6, 'crystal:a0ffe8')
    wl('.62,1.27,0', .24, 'x:ffffff', alpha=1); wl('.70,1.27,0', .15, 'x:ffffff', alpha=1); wl('.63,1.27,0', .30, 'x:70b0ff', alpha=.5); wl('.42,1.78,0', .22, 'x:a8d0ff', alpha=.6); [wfl(f'{x},{y},{z}', h, w, m, lean=l, alpha=.6) for x, y, z, h, w, m, l in ((.44, 1.84, .06, .30, .16, 'ff9020', '.05,0,.03'), (.50, 1.76, -.07, .34, .18, 'ff7010', '.08,0,-.04'), (.60, 1.60, 0, .28, .15, 'ff9828', '.08,0,0'))]
    #--
    HB, HG_ = 'leather:4a3018', 'gold:a07c28'
    with ch('leather:6c5a4c', HG_, HB, 'gold:6c4c14'):   # Heroic Judicator's Chestguard
        P2('~0,-4! 60,-4! 40,22 22,40 0,46!', HB, t=5, b=4); [ln(q, 4.4, HG_) for q in ('~62,-2 42,22 22,40 0,46', '~70,2 80,30 72,54 44,64 22,60')]; pl('0,28 12,44 0,64 -12,44', 'gold:8c6418', 'gold:d8b04c', 10, 3); gem(0, 45, 4.4, 'gem:7cc020', 'gold:d8b04c'); P2('~2,66! 30,60 62,70! 74,96 60,120! 4,122!', 'gold:7c5414', t=6, b=6, dome=True); [ln(q, 3.6, 'gold:c09838') for q in ('~2,70 18,84 6,104', '~26,66 40,84 34,104 18,118', '~56,72 60,92 50,114')]; P('~-7,74! 7,74! 5,100 0,112! -5,100', 'gold:c8a040', t=9, b=4); [gem(s * 34, 92, 2.6, 'gem:6cb020', 'gold:c8a040') for s in (1, -1)]
    with sleeves(): X('arm', 6, 54, 'leather:5c4a3c', t=2); pl('~2,8! 37,2 72,8! 66,30 37,42! 8,30', 'gold:9c8030', 'gold:d0b050', 6, 6, 3); [l1(q, 2.6, 'leather:4a3018') for q in ('~20,14 34,22 28,32', '~56,14 42,22 48,32')]; rim('arm', 46, 55, 'gold:6c4c18')
    with collar(lean=0.14, root=8): P('~-200,-20! -40,-18 0,-4 40,-18 200,-20! 200,14! -200,14!', HB, t=4, b=3); I('~-200,-17 -40,-15 0,-1 40,-15 200,-17', 2.8, 'copper:7c4c24')
    with br('crystal:0c7c48', 'leather:6c2c14', w=9):   # Bladespire Warbands: emerald in dark copper
        [l1(q, 5, 'leather:7c3418') for q in ('~-73,102 -20,82 20,72 73,72', '~20,72 50,92 73,102', '~-73,72 -50,90 -20,82')]; [Z(f'~{x-8},{y-4} {x+8},{y-4} {x+4},{y+5} {x-6},{y+5}', 1.7, 3) for x, y in ((44, 80), (10, 90))]; I('-73,97 73,97', 2, 'crystal:20c07c')
    with gl('steel:54546c', None, 'steel:64647c', 'black:141420', GDRUM, y=60):   # Glorious Gauntlets of Crestfall
        rim('hand', 59, 72, 'gold:b8944c', 9); [l1(q, 3, 'gold:c89c4c') for q in ('~14,74 20,84 16,94', '~24,74 30,86 26,96', '~60,74 54,84 58,94')]; rim('hand', 94, 106, 'gold:b08844', 8); P('~10,112 37,107 64,112! 58,126 37,134 16,126', 'gold:a07c3c', t=6, b=4, dome=True); [P(f'~{x-7},138 {x},134 {x+7},138 {x+6},150 {x-6},150', 'steel:70708c', t=5, b=3) for x in (2, 25, 48)]
    with wb('leather:5c2414', 'copper:a05c34', w=5):   # Girdle of the Invulnerable
        [pl(f'~{s*a},113! {s*b},113! {s*(b+5)},129! {s*(a+8)},129!', 'cloth:3c2c44', 'copper:a86034', 6, 3) for a, b in ((28, 64), (76, 108), (120, 152), (164, 190)) for s in (1, -1)]; pl('~-20,109! 20,109! 14,132! -14,132!', 'cloth:4a3858', 'copper:c8784c', 8, 4, 2.6)
    with hp('steel:1e2628', 'steel:5c7c80', band='steel:3c5054'):   # Felfury Legplates: black steel, embers under the edges
        pl('~-9,126! 9,126! 12,140 0,152! -12,140', 'cloth:8c2c18', 'steel:6c9090', 7, 3); [ln(q, 2.6, 'steel:5c8488') for q in ('~12,128 34,142 30,168', '~40,126 60,140 100,134', '~36,170 60,150 104,154')]; plates(['~40,148! 80,142! 84,158 56,170!'], 'steel:2a3436', None, 5, 4); P2('~44,152! 60,148 56,160!', 'cloth:a8381c', t=6, b=2)
    with lg('steel:1e2628', None, 66):
        plates(['~4,4! 30,0! 40,20 22,40 8,24!'], 'cloth:8c2814', 'steel:5c8488', 5, 5, 2.6) if 0 else pl('~-10,2! 14,-2 34,6! 28,24 12,42! -4,24', 'cloth:8c2814', 'steel:5c8488', 5, 5, 2.8); Z('~2,8 20,8 14,28 6,24', 1.6, 4); [ln(q, 2.6, 'steel:5c8488') for q in ('~-40,4 -20,24 -28,46', '~46,6 40,30 50,48', '~-10,46 12,42 34,48')]; [P(f'~{x-3},{66}! {x-2},54 {x},44! {x+2},54 {x+3},66!', 'steel:7cacac', t=6, b=1.5) for x in (-8, 26)]; [ln(q, 2, 'cloth:c4481c') for q in ('~-26,30 -18,42', '~40,36 34,46')]; rim('leg', 60, 68, 'steel:3c5054', 6)
    wave_boots('leather:4a1c18', 'leather:2a1614', 'leather:6c2c20', 'steel:9c7c80', 'leather:1a0e0e')   # Glider's Greaves

with suit('plate113', 'knight'):
    # Pauldrons of Abyssal Fury: black plate in heavy old gold with curling horns worked on it, a gold blade of a collar by the neck, spines along the hem, a black fin rayed with gold standing up at the outside
    AG, AK = 'gold:6c5216', 'steel:241f18'; AH = 'blued:664c14'
    with wf(ar(.17, 1.44, 1.13, .29, .02), ar(.30, 1.42, 1.04, .33, .02), ar(.47, 1.34, 1.02, .33), ar(.59, 1.21, 1.05, .27), ar(.625, 1.12, 1.02, .24), thick=0.045, rise=0.75):
        whole(AG); P('~-41,16! 0,18 41,16! 42,56! 0,60 -42,56!', AK, t=6, b=4); [E3(q, 2.4, AG) for q in ('~-41,16 0,18 41,16', '~-42,56 0,60 42,56')]; E3('~-49,2 0,2 49,2', 4, AG); E3('~-49,78 0,80 49,78', 5, AG); [S2(q, 6) for q in ('~2,68 20,66 46,70',)]
        for s in (1, -1): E3(f'~{s*4},22! {s*14},30 {s*24},26 {s*27},36 {s*19},41 {s*15},35', 4.4, AG); E3(f'~{s*33},52! {s*30},44 {s*36},38 {s*39},28', 4, AG); E3(f'~{s*8},56! {s*12},46 {s*22},50 {s*27},46', 3.6, AG); P(f'~{s*2},20! {s*10},26 {s*6},40 {s*2},54!', D(AG, 0.85), t=9, b=4)
        [I2(f'{x},0 {x+2},12', 1.4, D(AG, 0.4)) for x in (8, 20, 33)]; [I2(f'{x},64 {x-2},76', 1.4, D(AG, 0.4)) for x in (14, 28, 40)]; scr(-46, 60, 46, 80, AG, 20, 3); scr(-46, 0, 46, 14, AG, 14, 4)
    with wf(ar(.27, 1.44, 1.05, .32, -.07, sq=.9), ar(.335, 1.58, 1.12, .28, -.08, sq=1.1), ar(.41, 1.72, 1.30, .15, -.06, sq=1.3), thick=0.05): whole(AG); I('~-48,4 0,6 48,4', 3, D(AG, 0.4)); E3('~-48,76 0,79 48,76', 4, AG); [S2(q, 7) for q in ('~8,10 12,40 6,74', '~26,8 28,40 20,72')]; [I2(f'{x},8 {x*.9:.0f},76', 1.6, D(AG, 0.45)) for x in (18, 36)]; scr(-44, 6, 44, 74, AG, 26, 6)
    f = fp(.42, .78, 1.78, 1.18)
    with form(*wn([' '.join(f'{x+(u-1.35)*.16:.3f},{u:.3f},{-0.02-(x-.42)*.18:.3f}' for x in np.linspace(.42, .78, 4)) for u in np.linspace(1.78, 1.18, 4)]), thick=0.05, step=(17, 14)):
        q = '~.47,1.24! .49,1.45 .52,1.62! .55,1.76! .575,1.65! .645,1.75! .645,1.60! .75,1.63! .70,1.51! .775,1.45! .70,1.41! .75,1.31! .67,1.31! .64,1.20!'; P(f(q), AG, t=6, b=6); P(f('~.50,1.24! .515,1.45 .535,1.57! .60,1.56 .645,1.49 .655,1.40 .63,1.29! .60,1.24!'), AK, t=7, b=3); E3(f('~.535,1.57 .60,1.56 .645,1.49 .655,1.40 .63,1.29'), 3.4, AG); [S(f(q), 5) for q in ('~.52,1.30 .545,1.42 .57,1.52', '~.56,1.28 .585,1.38 .62,1.44')]
    for s in (1, -1): [wh(f'{x},{y},{s*z} {x+dx},{y-.10},{s*(z+dz)}', [.028, .002], AH, sides=5, rings=2) for x, y, z, dx, dz in ((.30, 1.07, .34, -.01, .03), (.40, 1.04, .34, .01, .02), (.50, 1.05, .31, .02, .03), (.62, 1.05, .20, .06, .02))]; wh(f'.36,1.06,{s*.335} .37,.98,{s*.35} .37,.88,{s*.33}', [.055, .04, .002], AH, sides=5, flat=.5); wh(f'.18,1.17,{s*.29} .16,1.06,{s*.32} .13,.97,{s*.31}', [.05, .036, .002], AH, sides=5, flat=.5)
    #--
    ED, EC, ES_ = 'leather:221c22', 'copper:7c5434', 'steel:6c6c7c'
    with ch(ED, EC, 'leather:2a2229', 'steel:3c3a46'):   # Eregos' Ornamented Chestguard: steel plates strapped in crossed bronze
        plates(['~8,14! 40,8 72,16! 78,40 50,52 20,44!', '~4,74! 40,70 60,74! 58,92! 4,92!', '~4,98! 56,96! 52,118! 4,118!'], ES_, 'steel:9898a8', 5, 5); [P(q, EC, t=8, b=3) for q in ('-70,14 -58,6 68,66 60,78', '70,14 58,6 -68,66 -60,78')]; [I(q, 1.6, 'copper:b48458') for q in ('-64,12 62,70', '64,12 -62,70')]; O(0, 42, 11, 'steel:8c8c9c', set='copper:a07040'); O(0, 42, 5, 'copper:a87c4c'); [P(f'~-52,{y}! 52,{y}! 50,{y+9}! -50,{y+9}!', EC, t=7, b=3) for y in (80, 100)]; [O(x, y, 2.4, 'copper:c49c6c') for x in (-40, -14, 14, 40) for y in (84.5, 104.5)]; [O2(x, y, 2.6, 'copper:c49c6c') for x, y in ((50, 18), (30, 28), (50, 62))]
    sl(ED, 'leather:3a2a28', 48); co('steel:3c3a46', 'steel:7c7c8c', y=-14)
    with br('cloth:2c1c30', 'leather:4a2418', w=6):   # Bracers of Eradication: flame curls
        [l1(q, 3, 'copper:9c5424') for x in (37, -20, -68) for q in (f'~{x-16},98 {x-14},84 {x-4},76 {x-6},86 {x},92', f'~{x+2},100 {x+4},88 {x+16},80 {x+13},90 {x+20},96', f'~{x-6},100 {x},94 {x+8},102')]
    with gl('leather:26401c', None, 'leather:2c5428', 'leather:0c1808', GCUFF, y=58):   # Royal Gauntlets of Silvermoon
        X('hand', 108, 173, 'leather:2c5c20', t=2, pat=('drake', 9, 12)); fingers('leather:0c1c08'); rim('hand', 57, 65, 'leather:3c2c28', 8); P('~8,68! 66,68! 58,86 37,94 16,86', 'leather:3c7434', t=5, b=6, dome=True); [ln(q, 4, 'steel:6c5c58') for q in ('~4,72 14,92 34,102', '~70,72 60,92 40,102', '~-60,72 -40,92 -10,98')]; pl('~14,100! 37,92 60,100! 54,112 37,120! 20,112', 'leather:4a3830', 'steel:7c6c64', 7, 4, 2.6)
    with wb('leather:1c1c22', 'steel:44444c', w=4):   # Belt of Seething Fury
        [P(f'{s*x-13},113 {s*x+13},113 {s*x+11},129 {s*x-11},129', 'leather:2a2a32', t=5, b=3) for x in (46, 78, 110, 142, 174) for s in (1, -1)]; pl('~-26,105! 26,105! 20,121 24,137! -24,137! -20,121', 'gold:8c6c1c', 'gold:d0a83c', 8, 4, 2.6); P('~-15,111! 15,111! 12,130! -12,130!', 'leather:2a2210', t=5, b=3); [I(f'-10,{y} 10,{y}', 2.4, 'gold:b8902c') for y in (117, 124)]
    ST, SO = 'leather:4e2a1a', 'steel:a5b4b0'
    with hp(ST, SO, band='steel:7c8886'):   # Staggering Legplates
        pl('~-20,130! 0,136 20,130! 14,158 0,174! -14,158', 'cloth:c04c14', SO, 6, 3); P2('~28,132! 104,126! 104,142! 30,150!', 'steel:88948f', t=5, b=4); P2('~34,150! 104,144! 104,160! 40,168!', 'steel:a5b4b0', t=6, b=4); [O2(x, 139, 2.6, 'cloth:db5718') for x in (44, 66, 88)]
    with lg(ST, SO): P('~-30,0! 6,-6 44,0! 44,14! 6,10 -30,16!', 'steel:a5b4b0', t=6, b=4); P('~-28,20! 6,14 42,18! 40,32! 6,30 -26,36!', 'steel:88948f', t=5, b=4); I('~-28,17 6,11 43,15', 2, 'cloth:db5718'); knee('steel:98a6a2', 'cloth:db5718', 58, 1.1); [rim('leg', y, y + 6, 'steel:88948f', 5) for y in (74, 82)]
    wave_boots('leather:4c1c16', 'leather:301814', 'leather:742c1c', 'steel:9c7074', 'leather:200e0c')   # Battlescar Boots

with suit('plate114', 'knight'):
    # Pauldrons of Sacrifice (item 69573, after WoW's own picture of it worn): a pine cone of dark steel wheels laid one over another out along the shoulder, blocks of pale steel set in a maroon hoop between them, black toothed wheels at the end and on the last a skull in green light with an amber glow round it
    PS_, PK, PM = 'steel:4c524c', 'steel:22242a', 'cloth:4a2028'; PX = '.68,.73,0'
    with drum('.32,1.20,0', PX, ((.335, -.06), (.31, .0), (.24, .06)), n=17, thick=.05): cog(8, 26, D(PS_, .85), gap=.9); [(S(f'{x},8 {x},60', 8), S(f'{x+6},30 {x+5},70', 6)) for x in np.arange(-44, 50, 12.5)]; scr(-48, 4, 48, 76, PS_, 30, 3)
    with drum('.375,1.285,0', PX, ((.325, -.055), (.33, .035), (.28, .07)), n=17, thick=.05):
        whole(PS_); [(P(f'~{x-5.4},2! {x+5.4},2! {x+5},46! {x-5},46!', D(PS_, a), t=9, b=6), I(f'{x-4.6},6 {x+4.6},6', 1.4, D(PS_, 1.9)), S(f'{x-6.2},0 {x-6.2},50', 4, .7)) for i, x in enumerate(np.arange(-43.75, 50, 12.5)) for a in ((1.35, .95)[i % 2],)]; E3('-50,54 50,54', 3, D(PS_, .7)); scr(-48, 2, 48, 78, PS_, 34, 5)
    with drum('.42,1.38,0', PX, ((.27, -.06), (.28, .02), (.24, .07)), n=17, thick=.03):
        whole(PM); [(P(f'~{x-6.5},-2! {x+6.5},-2! {x+6},58! {x-6},58!', D(PS_, 1.5), t=11, b=8), I(f'{x-5},4 {x+5},4', 1.6, D(PS_, 2.3)), scr(x - 5, 4, x + 5, 54, PS_, 4, int(x) + 60)) for x in np.arange(-37.5, 50, 25)]; [S(f'{x},4 {x+2},60', 7) for x in np.arange(-48, 50, 12.5)]; [I(f'{x},6 {x+1},50', 1.2, D(PM, 1.7)) for x in np.arange(-28, 50, 25)]
    with drum('.46,1.455,0', PX, ((.27, 0), (.20, .02), (.10, .04)), n=17, thick=.035): cog(12, 16, D(PS_, .9), gap=.95); [I(f'{x},4 {x},22', 1.4, D(PS_, 1.7)) for x in np.arange(-48, 50, 8.33)]; E3('-50,34 50,34', 3, D(PS_, .6)); scr(-48, 2, 48, 50, PS_, 24, 7)
    with drum('.52,1.51,0', PX, ((.235, 0), (.17, .02), (.05, .03)), n=17, thick=.035): cog(9, 22, PK, gap=.8); [I(f'{x},6 {x},26', 1.2, D(PK, 2.2)) for x in np.arange(-46, 50, 11.1)]; scr(-48, 2, 48, 50, PK, 20, 9)
    with drum('.56,1.565,0', PX, ((.17, 0), (.12, .02), (.04, .03)), n=17, thick=.035): cog(9, 24, D(PK, 1.3), gap=.7); [I(f'{x},6 {x},30', 1.2, D(PK, 2.4)) for x in np.arange(-46, 50, 11.1)]
    wh('.44,1.56,0 .54,1.70,0 .56,1.79,0', [.05, .045, .02], 'blued:4c524c', sides=4, rings=3); [wh(f'.40,1.50,{s*.15} .46,1.62,{s*.22} .48,1.68,{s*.25}', [.045, .04, .018], 'blued:3c423e', sides=4, rings=3) for s in (1, -1)]
    with form(*wn(dish((.60, 1.575, 0), .095, .20, .12, yaw=90, pitch=-14, prof=(.62, 1, .96, .66, .5), dp=(.45, .95, 1, .9, .7))), thick=.03, rise=.9):
        whole('glow:3c7810', t=5); P('~-50,0! 50,0! 50,34 -50,34!', 'glow:58a016', t=6, b=8); [(P(f'~{s*6},34! {s*18},27 {s*34},30! {s*36},42 {s*22},50 {s*9},46!', 'black:0c1a04', t=5, b=2), O(s * 21, 39, 3.6, 'glow:ffc030'), E3(f'~{s*3},30 {s*20},22 {s*40},28', 3.4, 'glow:80c428')) for s in (1, -1)]; P('~0,44! 5,56! 0,53! -5,56!', 'black:0c1a04', t=5, b=1); P('-28,62! 28,62! 24,78! -24,78!', 'black:102006', t=5, b=1); [P(f'{x-3},61! {x+3},61! {x+2.4},{y}! {x-2.4},{y}!', 'glow:9cd040', t=8, b=2) for x in (-21, -14, -7, 0, 7, 14, 21) for y in (70,)]
    wl('.68,1.56,0', .17, 'x:ff9820', alpha=.8); wl('.62,1.62,0', .24, 'x:80e020', alpha=.55); [wfl(f'.62,1.68,{z}', h, .14, 'x:90f030', lean=f'.05,0,{z*.4:.2f}', alpha=.5) for z, h in ((.03, .24), (-.05, .19))]
    #--
    SF, SB, GB = 'steel:241c30', 'steel:4c6078', 'glow:2ca0ff'
    with ch(SF, 'steel:5c7088', SF, 'steel:1c1826'):   # Scourgelord's Frigid Chestplate: a skull on crossed runed straps
        plates(['~6,68! 44,62 58,74! 54,96 44,120! 4,122!'], SB, 'steel:7c94ac', 5, 5); [I(f'{x},74 {x},118', 2, 'steel:2a3444') for x in (-34, -22, -10, 10, 22, 34)]; [(P(q, 'copper:5c4038', t=8, b=3)) for q in ('-72,16 -62,8 66,66 58,76', '72,16 62,8 -66,66 -58,76')]; [I(q, 2.2, GB) for q in ('-60,16 -48,24 -50,18 -38,30', '60,16 48,24 50,18 38,30', '36,52 48,60 46,52 56,64', '-36,52 -48,60 -46,52 -56,64')]; P('~-22,26! 0,18 22,26! 25,44 14,54 11,70! 0,74 -11,70! -14,54 -25,44', 'steel:a0acb8', t=12, b=7, dome=True); [gem(s * 9, 42, 5, 'glow:2c60ff', 'steel:3c4858') for s in (1, -1)]; P('-3,52 3,52 0,59', 'black', t=5, b=1); [I(f'{x},63 {x},71', 1.5, 'steel:3c4858') for x in (-6, -2, 2, 6)]; P('~-40,98! 40,98! 38,107! -38,107!', 'copper:5c4038', t=7, b=3); [P(f'{x-5},100 {x+5},100 {x+3},105 {x-3},105', GB, t=8, b=1) for x in (-24, 0, 24)]; P2('~14,4! 34,2 40,14 22,20!', SB, t=6, b=3)
    sl(SF, 'steel:3a3048', 48); co('steel:3a3a50', 'steel:6c84a0', y=-16)
    with br('steel:28183c', 'cloth:4a2468', w=9):   # Blessed Adamantite Bracers
        [l1(q, 3.4, 'steel:4a3c5c') for q in ('~-73,78 -30,92 8,80', '~-73,92 -30,82 8,96')]; pl('~22,72! 52,72! 56,86 37,102! 18,86', 'cloth:a02c1c', 'cloth:6c3c98', 7, 3, 2.6); P('~30,76! 44,76! 46,84 37,94! 28,84', 'gold:e08c3c', t=8, b=3)
    with gl('leather:221a14', None, 'leather:2c241a', 'black:080604', GCUFF, y=58):   # Gauntlets of Enforcement
        rim('hand', 57, 66, 'copper:4c3828', 8); pl('~14,70! 60,70! 56,92 37,98 18,92', 'copper:6c2c18', 'copper:5c4430', 5, 4); [O(x, y, 2.8, 'glow:d89c18') for x, y in ((-10, 74), (-16, 82), (-10, 90), (72, 78), (72, 88))]; rim('hand', 98, 106, 'leather:3c2c20', 6); pl('~14,110! 37,104 60,110! 54,124 37,132 20,124', 'leather:3a2c20', 'copper:5c4430', 6, 4); O(37, 116, 2.6, 'glow:c07c18')
    with wb('cloth:34246c', 'gold:b88c20', w=5):   # Girdle of Hope
        X('belt', 125, 131, 'steel:c0b8c8', t=4, b=2) if 0 else None; pl('0,140 -19,108 19,108', 'gold:a87c18', 'gold:f0c840', 9, 4, 3); pl('0,131 -9,113 9,113', 'gem:e08c28', None, 11, 2); [(ring(s * 28, 119, 7, 'gold:d8ac2c', 3), ln(f'~{s*38},124 {s*52},112 {s*66},118 {s*80},112', 3.4, 'gold:d8ac2c'), ln(f'~{s*22},130 {s*44},130 {s*62},126', 2.6, 'steel:c4bcd0')) for s in (1, -1)]; [scroll('belt', 121, 5, 'gold:c89c28', 18, 1.6, lo, hi) for lo, hi in ((90, 198), (-198, -90))]
    BV_, BE = 'steel:28203a', 'steel:4a4668'
    with hp(BV_, BE, band='steel:342c48'):   # Bolstered Legplates
        plates(['~14,130! 50,124 104,128! 100,150 50,152 20,144!', '~20,150! 60,156 104,152! 90,178! 30,178!'], 'steel:342c4a', BE, 5, 5); cod('steel:3c3452', BE, 132, 172, 16); O(0, 140, 2.6, 'glow:3c8cf0'); [O2(x, y, 1.8, 'glow:3c8cf0') for x, y in ((92, 136), (94, 144), (30, 164))]
    with lg(BV_, BE): [pl(f'~-34,{y}! 6,{y-6} 46,{y}! 44,{y+16} 6,{y+22} -30,{y+16}!', 'steel:342c4a', BE, 5 + i * 0.4, 5) for i, y in enumerate((2, 18, 34))]; pl('~-22,52! 4,48 28,52! 24,66 4,74! -18,66', 'steel:40385c', BE, 8, 5); ln('~-34,70 4,78 40,70', 3.4, 'copper:c09c6c'); [O(x, 26, 1.8, 'glow:3c8cf0') for x in (48, 52)]; shin('steel:342c4a', BE, 80, 88)
    coil_boots('leather:34202c', 'cloth:9c3c14', 'copper:94542c', 'black:100a10')   # Boots of the Resilient

with suit('plate115', 'knight'):
    # Pauldrons of Perseverance: red iron studded with steel between ragged grey-green rims, a dead bird's head with a hooked beak lying on top, steel horns curling up at its corners, a tall double collar by the neck with a long scalloped blade hung before and behind, two stepped bands on the arm; green fume behind it all
    PR, PG, PB = 'cloth:6e2410', 'steel:5c6a62', 'steel:3c2c2c'; PH = 'blued:5c6660'
    with wf(ar(.44, 1.18, 1.03, .25), ar(.55, 1.10, .98, .265), ar(.61, 1.00, .92, .25), ar(.655, .90, .84, .27), thick=0.035, rise=.8):
        whole('leather:3c1a16'); [E3(f'~-50,{y} 0,{y+3} 50,{y}', w, PG) for y, w in ((8, 8), (52, 9), (74, 11))]; [O(x, 33, 5, D(PB, .6)) for x in (-38, -22, -7, 7, 22, 38)]; [O(x, 33, 3.3, 'steel:8c8c88', ry=4.4) for x in (-38, -22, -7, 7, 22, 38)]; [I(f'{x},70 {x+4},82', 1.4, D(PG, .4)) for x in (-40, -22, -3, 14, 31)]; scr(-46, 50, 46, 80, PG, 18, 3)
    with wf(ar(.25, 1.56, 1.22, .26), ar(.36, 1.62, 1.14, .30), ar(.50, 1.46, 1.09, .30), ar(.60, 1.26, 1.08, .275), ar(.64, 1.16, 1.06, .265), thick=0.035, rise=.8):
        whole(PR); Z('~-24,20 24,20 30,48 -30,48', 1.3, 8); [S2(q, 7) for q in ('~8,56 20,50 34,54', '~30,14 34,34 46,42')]; [Z2(q, .7, 6) for q in ('~40,10 50,10 50,60 40,60',)]; E3('~-50,75 -20,72 0,80 20,72 50,75', 9, PG); [E4(q, 4.5, PG) for q in ('~36,58 25,56 21,45 29,37 40,42',)]; [(O2(x, y, 4.4, D(PR, .4)), O2(x, y, 2.9, 'steel:9c9c98')) for x, y in ((9, 58), (21, 62), (43, 60), (45, 24))]; [I(f'{x},66 {x+3},79', 1.3, D(PG, .4)) for x in (-38, -25, -12, 10, 24, 40)]; scr(-44, 10, 44, 64, PR, 20, 5)
    with wf(ar(.44, 1.77, 1.62, .05), ar(.50, 1.735, 1.50, .10), ar(.575, 1.61, 1.42, .105), ar(.64, 1.47, 1.36, .085), ar(.68, 1.34, 1.26, .045), ar(.685, 1.20, 1.18, .015), thick=0.035, rise=.9):   # (the bird's head)
        whole(D(PG, .8)); P('~-16,0! 16,0! 12,36 8,80! -8,80! -12,36', D(PG, 1.05), t=8, b=6); [S(f'~-12,{y} 0,{y+3} 12,{y}', 4) for y in (12, 20)]; [(P(f'~{s*15},24! {s*30},18 {s*46},24! {s*42},38 {s*24},40!', 'black:0c1408', t=6, b=1), P(f'~{s*20},27! {s*31},23 {s*42},27! {s*37},35 {s*25},36!', 'glow:a8f028', t=7, b=1), P(f'~{s*11},22! {s*30},9 {s*50},16! {s*50},22! {s*30},18 {s*15},29!', D(PG, 1.2), t=11, b=5), E3(f'~{s*46},42 {s*28},48 {s*20},58 {s*26},72', 3, D(PG, .5)), S(f'~{s*40},46 {s*34},58', 5)) for s in (1, -1)]
    wh('.44,1.68,0 .48,1.80,0 .53,1.86,0', [.045, .03, .002], PH, sides=5, flat=1.4)
    with wf(ar(.20, 1.44, 1.18, .27, .02), ar(.255, 1.62, 1.20, .28, .0), ar(.31, 1.78, 1.36, .22, .0, sq=.5), thick=0.045): whole(D(PG, .72)); E3('~-48,75 0,78 48,75', 6, PG); E3('~-50,3 0,4 50,3', 5, PG); [S2(q, 6) for q in ('~10,16 14,56', '~30,14 32,60')]; scr(-44, 8, 44, 70, PG, 18, 8)
    for s in (1, -1):
        with form(*wn([f'.355,1.86,{s*.04} .37,1.86,{s*.075} .385,1.84,{s*.11}', f'.32,1.62,{s*.13} .38,1.62,{s*.20} .45,1.58,{s*.22}', f'.25,1.38,{s*.27} .34,1.36,{s*.335} .44,1.32,{s*.33}', f'.22,1.16,{s*.31} .29,1.12,{s*.355} .38,1.12,{s*.35}', f'.25,.95,{s*.335} .26,.94,{s*.345} .27,.95,{s*.345}']), thick=0.03, step=(17, 9)):
            whole(PG); P('~-26,14! 26,14! 30,40 22,62 0,72! -22,62 -30,40', D(PG, .66), t=6, b=3); [E4(q, 2.6, D(PG, 1.25)) for q in ('~0,22 14,24 9,32', '~0,36 18,38 10,46', '~0,50 14,52 7,59')]; E4('~47,0 47,80', 4, D(PG, 1.1)); scr(-44, 4, 44, 76, PG, 16, 6)
        wh(f'.60,1.10,{s*.24} .68,1.14,{s*.29} .73,1.25,{s*.32} .72,1.40,{s*.32}', [.055, .045, .03, .002], PH, sides=6, rings=6, flat=.7); wh(f'.60,1.08,{s*.10} .67,1.14,{s*.12} .70,1.24,{s*.13} .69,1.34,{s*.125}', [.05, .04, .026, .002], PH, sides=6, rings=6, flat=.7)
    wl('.40,1.80,0', .26, 'x:80e010', alpha=.75); wl('.62,1.48,0', .26, 'x:80e010', alpha=.6); wl('.64,1.60,0', .10, 'x:d8ff60', alpha=.8); [wfl(f'{x},{y},{z}', h, .16, '90f020', lean=l, alpha=.55) for x, y, z, h, l in ((.34, 1.74, .05, .30, '.02,0,.04'), (.36, 1.74, -.07, .34, '.03,0,-.04'), (.55, 1.72, 0, .28, '.06,0,0'))]
    #--
    BL, BZ = 'steel:4c6ca4', 'gold:6c5830'
    with ch(BL, BZ, BL, 'steel:3c5484'):   # Chestpiece of High Treason: blue steel, bronze edged, layer over layer
        [pl(q, 'steel:5a7cb4', BZ, 5 + i * 0.5, 5, 3.4) for i, q in enumerate(('~-56,104! 0,112 56,104! 54,122! 0,128 -54,122!', '~-58,84! 0,94 58,84! 58,102! 0,110 -58,102!', '~-60,66! 0,78 60,66! 60,82! 0,92 -60,82!'))]; plates(['~2,40! 30,30 78,28! 84,52 50,66 4,74!'], 'steel:5a7cb4', BZ, 7, 7, 3.4); P2('~0,14! 36,6 74,-4! 88,10 80,24! 40,26 14,34 0,46!', 'steel:4a6494', t=9, b=5); I2('~0,46 14,34 40,26 80,24 88,10', 3.4, BZ); [S2(q, 5, 0.35, 0.5) for q in ('~10,50 40,44 70,42', '~6,20 36,14 66,6')]
    with sleeves(): X('arm', -4, 52, BL, t=2); pl('~2,-2! 37,-8 72,-2! 68,14 37,24 6,14', 'steel:5a7cb4', BZ, 6, 6, 3.4); pl('~-73,30! 73,30! 73,48! -73,48!', 'steel:5474ac', BZ, 5, 4, 3); [O(x, 39, 2.4, 'steel:a0b8d8') for x in (12, 37, 62)]
    with collar(lean=0.14, root=8): P('~-200,-18! -50,-16 0,-4 50,-16 200,-18! 200,14! -200,14!', 'steel:5a7cb4', t=4, b=3); I('~-200,-15 -50,-13 0,-1 50,-13 200,-15', 3, BZ)
    with br('leather:513924', 'leather:9b896a', w=9):   # Bracers of Hidden Purpose
        lace(37, 74, 100, 9, 'leather:dfdccf', 4); [P(f'~{x-10},76! {x+10},76! {x+6},98! {x-6},98!', 'leather:7c6446', t=5, b=3) for x in (4, -24, -52)]; stitch('-73,72 73,72', 'leather:dfdccf')
    with gl('leather:362414', 'leather:92884e', 'leather:4a3420', 'black:100a06', GDRUM, back='leather:7c7040'):   # Borderland Fortress Grips: a wall and its towers
        [P(f'{x-8},93 {x-8},79 {x-4},79 {x-4},83 {x+4},83 {x+4},79 {x+8},79 {x+8},93', 'leather:92884e', t=6, b=2.5) for x in range(-60, 73, 24)]; [P(f'{x-2},87 {x+2},87 {x+2},93 {x-2},93', 'glow:ba4c12', t=7, b=1) for x in range(-60, 73, 24)]
    with wb('copper:7c5830', 'steel:c6c49c', w=6):   # Flame-Bathed Steel Girdle
        flames('belt', 129, 14, 'gold:d5ba12', 15, seed=3); pl('~-20,107! 20,107! 23,121 0,141! -23,121', 'steel:a8a684', 'steel:e4e2bc', 9, 4); P('~-9,131! -13,120 -4,110! 0,116 6,108! 13,120 9,131!', 'glow:f0a014', t=10, b=2)
    EV, EG = 'steel:4a423c', 'leather:1c2c28'
    with hp(EV, 'steel:7c7064', band=EG):   # Legplates of the Endless Void
        [I(f'{x},117 {x},126', 1.6, 'leather:34504a') for x in range(-196, 200, 9)]; cod('steel:5c5248', 'steel:847868', 130, 174, 24); [l1(q, 1.8, 'black:14100e') for q in ('0,134 0,166', '~0,146 14,138 22,140', '~0,146 -14,138 -22,140')]; tasset('steel:544a42', 'steel:847868')
    with lg(EV, None, 68): pl('~-28,0! 10,-4 42,2! 44,22 10,28! -26,22', 'steel:5c5248', 'steel:847868', 5, 5); pl('~-24,26! 10,32 42,26! 38,44 8,48! -22,42', 'steel:544a42', 'steel:847868', 6, 5); [ring(s, 24, 7, 'steel:948876', 2.6) for s in (46,)]; pl('~-16,48! 8,44 28,48! 24,62! -14,62!', EG, 'steel:847868', 6, 3); rim('leg', 62, 70, 'steel:3a342e', 6)
    with bt('steel:48464e', None, 'steel:5c5a64', [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 46), 'steel:1e1c22'):   # Pearl Inlaid Boots: a pearl in a silver star
        pl('~-30,40! -8,46 0,38 8,46 30,40! 28,64 22,92 0,102! -22,92 -28,64', 'cloth:343468', 'gold:8c7024', 6, 3, 3.4); [P(q, 'steel:a8a8b8', t=8, b=3) for q in ('0,44 7,62 0,72 -7,62', '-22,52 -8,66 -10,72', '22,52 8,66 10,72', '-16,92 -4,76 0,80', '16,92 4,76 0,80')]; O(0, 72, 7.5, 'gold:a08430', ry=9.5); O(0, 72, 4.6, 'crystal:e8e4f4', ry=6.4); rim('boot', 100, 106, 'gold:8c7024', 6); pl('~-20,116! 0,112 20,116! 16,128 -16,128', 'steel:5c5a64', 'gold:8c7024', 6, 3, 2.4); toe('steel:3c3a42', 138, 4)

with suit('plate116', 'knight'):
    # Discarded Silver Hand Spaulders: a dome of blue-grey stone in a thick brass yoke set with rivets, a leather roll strapped over it and five steel spikes standing out of it; under it a brass plate and a padded roll in leather straps with round brass studs, straps hanging in brass shoes over a skirt of dark hide sewn with crosses
    ST_, BR_, LE_, LD = 'stone:62626e', 'gold:86683a', 'leather:42271e', 'leather:2a1814'; SK = 'blued:747a9c'
    with wf(ar(.44, 1.08, .97, .27), ar(.53, .97, .87, .27), ar(.60, .86, .78, .23), thick=0.02): P('~-50,-3! 50,-3! 50,46! 38,64! 22,74! 0,80! -22,74! -38,64! -50,46!', 'leather:5a4a1c', t=4, b=4); E3('~-49,46 -38,63 -22,73 0,79 22,73 38,63 49,46', 3, 'gold:7c661c'); [(I(f'{x-4},{y-4} {x+4},{y+4}', 1.8, 'cloth:c8b060'), I(f'{x+4},{y-4} {x-4},{y+4}', 1.8, 'cloth:c8b060')) for x, y in ((-36, 46), (-13, 58), (13, 58), (36, 46), (0, 38))]
    with wf(ar(.38, 1.28, 1.03, .28), ar(.52, 1.20, .98, .30), ar(.61, 1.04, .92, .28), ar(.62, .95, .88, .26), thick=0.045, rise=.8):
        P('~-50,-3! 50,-3! 50,62! 30,80! -30,80! -50,62!', BR_, t=5, b=6); Z('~-22,0 22,0 22,80 -22,80', .5, 5); [S2(q, 7) for q in ('~32,20 40,40 34,66',)]; E4('~50,60 30,78', 5, BR_); scr(-48, 4, 48, 70, BR_, 26, 4)
        [P(f'~{x-6},-3! {x+6},-3! {x+7},80! {x-7},80!', LD, t=9, b=4) for x in (-30, 30, -11, 11)]; [I2(f'~{x-4.5},0 {x-5},78', 1.2, D(LE_, 1.5)) for x in (30, 11)]
    with wf(ar(.50, 1.27, 1.04, .33), ar(.62, 1.22, 1.01, .345), ar(.67, 1.12, .98, .33), ar(.62, 1.04, .94, .31), thick=0.05, rise=.9): P('~-40,0! 40,0! 42,40 40,80! -40,80! -42,40', LE_, t=6, b=9); [S(q, 9) for q in ('~-36,22 0,16 36,22', '~-36,58 0,64 36,58')]; [P(f'~{x-5.5},-3! {x+5.5},-3! {x+5.5},83! {x-5.5},83!', LD, t=9, b=4) for x in (-29, -12, 12, 29)]; [(O(x, 40, 6, D(BR_, .4)), O(x, 40, 4.6, 'gold:c8842c')) for x in (-29, 29)]; scr(-36, 4, 36, 76, LE_, 14, 5)
    with wf(ar(.20, 1.60, 1.24, .30, .02), ar(.33, 1.62, 1.16, .36, .02), ar(.47, 1.50, 1.12, .36, .01), ar(.56, 1.34, 1.10, .31), thick=0.055, rise=.9):
        P('~-50,-3! 50,-3! 50,62! 34,83! -34,83! -50,62!', BR_, t=6, b=6); P('~-33,12! 33,12! 35,44! 22,62! -22,62! -35,44!', LD, t=5, b=2); P('~-29,16! 29,16! 31,42! 19,58! -19,58! -31,42!', ST_, t=8, b=9, dome=True); [S2(q, 7, .4, .4) for q in ('~8,20 20,30 30,26', '~6,50 18,56 28,48')]; scr(-32, 12, 32, 64, ST_, 26, 7)
        [(O2(x, y, 5, D(BR_, .42)), O2(x, y, 3.7, D(BR_, 1.15))) for x, y in ((42, 6), (42, 30), (41, 53), (28, 71))]; scr(-50, 0, -38, 60, BR_, 10, 8); scr(38, 0, 50, 60, BR_, 10, 9)
    with wf(ar(.40, 1.66, 1.17, .37, .02), ar(.475, 1.64, 1.14, .375, .01), ar(.545, 1.55, 1.12, .355), thick=0.05, rise=.9): P('~-38,0! -20,-3 20,-3 38,0! 38,80! 20,83 -20,83 -38,80!', LE_, t=6, b=8); [S(q, 6) for q in ('~-34,24 -10,18 10,20', '~10,56 24,60 36,54')]; E3('~-36,76 0,79 36,76', 2.4, D(LE_, 1.5)); scr(-34, 4, 34, 76, LE_, 14, 2)
    [wh(q, r, SK, sides=4, rings=3) for q, r in (('.35,1.58,0 .37,1.72,0 .40,1.96,0', [.095, .08, .002]), ('.38,1.48,.20 .41,1.58,.27 .45,1.78,.40', [.085, .07, .002]), ('.38,1.48,-.20 .41,1.58,-.27 .45,1.78,-.40', [.085, .07, .002]), ('.56,1.32,.07 .64,1.40,.09 .74,1.56,.12', [.075, .06, .002]), ('.50,1.40,-.12 .59,1.50,-.15 .69,1.66,-.20', [.075, .06, .002]))]
    for s in (1, -1):
        for x, z, dx, dz, L_ in ((.52, .285, .02, .02, .30), (.65, .15, .05, .04, .26)):
            p = lambda t, o=0: f'{x+dx*t+o:.3f},{1.02-L_*t:.3f},{s*(z+dz*t-(o*.5)):.3f}'
            with wf(f'{p(0,-.045)} {p(0)} {p(0,.045)}', f'{p(.6,-.045)} {p(.6)} {p(.6,.045)}', f'{p(1,-.045)} {p(1)} {p(1,.045)}', thick=0.022, step=(34, 20)): P('~-46,0! 46,0! 50,80! -50,80!', LE_, t=5, b=5); S('~0,4 4,70', 8); E4('43,0 47,80', 3, D(LE_, 1.4))
            with wf(f'{p(.9,-.065)} {p(.9)} {p(.9,.065)}', f'{p(1.15,-.065)} {p(1.15)} {p(1.15,.065)}', f'{p(1.4,-.055)} {p(1.4)} {p(1.4,.055)}', thick=0.028, step=(25, 20)): P('-50,0! 50,0! 50,46! 0,82! -50,46!', 'gold:c8842c', t=6, b=5); P('-22,16! 22,16! 22,38! 0,54! -22,38!', 'black:180c06', t=7, b=1); I('-46,3 46,3 46,45 0,78 -46,45 -46,3', 2, 'gold:f0b858')
    #--
    TF, TP, TC = 'copper:4c2c20', 'copper:8c6a5c', 'copper:b07c5c'
    with ch(TF, TC, 'copper:5c382a', 'copper:3c221a'):   # Chestplate of Titanic Fury: a titan's face in old copper
        plates(['~14,10! 50,2 84,14! 92,44 72,64 40,56 22,34!'], TP, TC, 6, 7, 2.6, dome=True); pl('~-20,14! 0,8 20,14! 24,40 18,70 0,84! -18,70 -24,40', 'copper:9c7868', TC, 9, 6, 2.6); [P2(q, 'copper:3c2018', t=5, b=2) for q in ('~4,34! 18,28 18,36 8,40!',)]; [P2('~6,35 15,31 14,35 8,38', 'glow:f0b060', t=7, b=1)]; P('-3,38 3,38 4,54 -4,54', TP, t=11, b=2); I('~-10,64 0,60 10,64', 2.4, 'copper:3c2018'); [P(f'~{x-4},68! {x+4},68! {x},{92-abs(x)*0.7:.0f}!', TP, t=8, b=2.5) for x in (-12, -4, 4, 12)]; [pl(f'~-58,{y}! 0,{y+8} 58,{y}! 56,{y+12}! 0,{y+20} -56,{y+12}!', D(TP, 0.8), TC, 5, 4) for y in (108, 92)] if 0 else plates([f'~22,{y}! 60,{y-6}! 58,{y+10}! 18,{y+16}!' for y in (88, 104)], D(TP, 0.8), TC, 5, 4)
    sl(TF, TC, 48); co('copper:5c382a', TC)
    with br('steel:262a38', 'steel:9a9ca4', w=8):   # Flamebeard's Bracers: a runed face of dark iron
        pl('~20,74! 54,74! 56,84 46,92 37,103! 28,92 18,84', 'steel:4c505e', 'steel:d0d2d8', 6, 4); [O(37 + s * 8, 81, 2, 'glow:f09030') for s in (1, -1)]; [I(f'~{37+k*4},90 {37+k*5},96 {37+k*3},100', 1.6, 'steel:c0c2ca') for k in (-1.6, 0, 1.6)]; [I(q, 2, 'steel:9a9ca4') for q in ('-60,76 -60,98', '-60,82 -52,76', '-60,90 -52,84', '-38,76 -38,98', '-38,76 -30,86 -38,92', '-16,98 -16,76 -8,98 -8,76')]
    with gl('steel:2e2e2e', 'steel:8a8a88', 'steel:5c5c5b', 'black:0a0a0a', GCUFF, back='steel:737372'):   # Horn-Tipped Gauntlets
        [P(f'~{x-6},98! {x+6},98! {x+2},84 {x},74! {x-3},86', 'bone:d9dacf', t=7, b=3) for x in range(-60, 73, 20)]; [P(f'~{x-5},142! {x+5},142! {x},158!', 'bone:d9dacf', t=6, b=3) for x in (2, 25, 48)]
    with wb('gold:6c4c12', 'gold:cfb850', w=5):   # Girdle of the Pallid Knight
        [pl(f'~{s*x-12},112! {s*x+12},112! {s*x+8},130! {s*x-8},130!', 'bone:bfbc98', 'gold:cfb850', 6, 3) for x in (42, 72, 102, 132, 162, 192) for s in (1, -1)]; pl('~-20,106! 0,101 20,106! 22,122 0,142! -22,122', 'bone:cac7a4', 'gold:e4cc64', 10, 5, 2.6); [O(s * 7, 117, 3.4, 'black:14100a', set='bone:9c9878') for s in (1, -1)]; [I(f'{x},126 {x},133', 1.6, 'gold:4a3410') for x in (-5, 0, 5)]
    DF, DG = 'steel:26262a', 'steel:4c4c54'
    with hp(DF, DG, band='steel:3c3a3a'):   # Deathforged Legplates: hanging black tassets, a gold rune on each
        zig(126, 6, 'leather:4a3828', 24, h=4, t=5, pat=('fur', 6)); P2('~30,130! 104,124! 112,174! 90,166! 74,178! 52,166! 34,176!', 'steel:303034', t=8, b=5, pat=('drake', 12, 16)); I2('~30,130 34,176 52,166 74,178 90,166 112,174 104,124', 2.6, 'steel:5c5c64'); [ln(q, 2.4, 'gold:c09020') for q in ('62,138 74,138 74,156', '62,138 62,150 74,156')]
    with lg(DF, None): X('leg', 6, 48, 'steel:2c2c32', t=3, b=2, pat=('drake', 11, 15)); zig(46, 6, 'steel:34343a', 12, -70, 70, 8, t=4); knee('steel:3c3c44', 'steel:64646c', 58, 1.15); pl('~-24,74! 0,70 24,74! 20,88! -20,88!', 'steel:3a3a42', 'steel:5c5c64', 5, 4); [I(f'{x},74 {x},86', 1.8, 'steel:5c5c64') for x in (-8, 8)]
    with bt('leather:1e1a16', None, None, [(36, 0.03), (48, 0.05), (72, 0.03), (96, 0.006), (150, 0)], (36, 42), 'black:0a0908'):   # Myrmidon's Treads: black plates, light breaking between
        pl('~-34,37! 34,37! 26,66 4,86! -10,66 -30,56', 'steel:2c2824', 'leather:44403a', 6, 4); [l1(q, 1.8, 'glow:e0a01c') for q in ('~30,40 24,56 10,74', '~-12,72 -16,84 -10,98', '~18,76 22,88 16,100', '~28,66 32,80')]; [S(f'{x},38 {x*0.8},64', 4, 0.4, 0.5) for x in (-16, 0, 16)]; X('boot', 100, 105, 'black:0c0a08', t=5, b=2); [lame(y, 'steel:2a2622', 5, 9, 6) for y in (112, 122)]; toe('steel:1c1a18', 132, 5); I('~-30,126 -10,120 8,124', 1.6, 'glow:c08818')
