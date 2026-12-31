# The bosses' own cloth, sheets 118 to 122.
from bosshide import *
from suits_boss_cloth3 import set_down, sf, sh, shine, blaze, full, bar, bar2, rib, pan, side, bowl, peak, mir, nicks, folds
from suits_set_warrior import fp, scr, BL
from suits_set_paladin import around, SHO, HEA

with suit('cloth118', 'mage'):
    # Bloodstained Surgeon's Shoulderguards: a peaked collar of grey-green steel by the neck; a strap bound in violet down before and behind, green light let into it, a green diamond at each end; a plate standing straight out over the arm, its edge a violet chevron, another under it with a studded tab; a green crystal on top in smoke and orange fire
    SS, SD_, VT, SK_, GG = 'steel:6c7468', 'steel:4c4c44', 'leather:40304c', 'steel:4a4044', 'glow:68e818'
    with sf(*bowl((0.40, 0.28, 0.24, 1.18, 1.26), (0.40, 0.42, 0.30, 1.00, 1.00), (0.40, 0.48, 0.31, 0.88, 0.80)), thick=0.018):   # (the lower plate)
        full(SK_); Z('~-50,-3 50,-3 50,24 -50,24', 0.7, 8); P('-50,62! 50,62! 50,83! -50,83!', SS, t=6, b=4); I('-50,61 50,61', 2, D(SS, 0.35)); nicks(-46, 46, 8, 76, SK_, 26, 4); P('~-7,83! -7,44! 0,34! 7,44! 7,83!', VT, t=8, b=4); I('~-6,83 -6,45 0,36 6,45 6,83', 1.6, D(VT, 1.6)); O(0, 64, 3, D(SS, 0.4)); O(0, 63.5, 2.2, 'silver:d0d0d0')
    with sf(peak(0.38, '0.28,1.00', '0.29,1.16', '0.22,1.32', '0,1.42'), peak(0.60, '0.32,0.96', '0.33,1.08', '0.24,1.24', '0,1.34'), peak([0.84, 0.86, 0.90, 0.92], '0.34,0.94', '0.335,1.02', '0.22,1.17', '0,1.31'), thick=0.022, hard=True):   # (the plate over the arm)
        full(SK_); P('~-50,-3! 50,-3! 50,20! 40,30 35,52! 31,30 24,34 20,54! 15,32 0,40 -15,32 -20,54! -24,34 -31,30 -35,52! -40,30 -50,20!', SS, t=7, b=4); [P(f'{s*50},-3! {s*42},-3! {s*42},83! {s*50},83!', SS, t=7, b=3) for s in (1, -1)]; I('~42,20 38,30 35,50', 1.5, D(SS, 1.4)); nicks(-44, 44, 2, 72, SS, 26, 6); bar('-50,75 50,75', 10, VT); I('-50,68 50,68', 1.6, D(SK_, 0.35))
        [O(s * 28, 24, 2.2, D(SS, 1.5)) for s in (1, -1)]
    with sf(peak([0.18, 0.15, 0.17, 0.20], '0.30,1.00', '0.285,1.24', '0.17,1.46', '0,1.66'), peak([0.32, 0.25, 0.28, 0.31], '0.315,0.98', '0.32,1.24', '0.19,1.43', '0,1.60'), thick=0.03, hard=True):   # (the collar)
        full(SS); I('-50,40 50,40', 2, D(SS, 0.4)); I('-50,46 50,46', 1.6, D(SS, 1.4)); nicks(-48, 48, 4, 76, SS, 26, 2)
    with sf(*[' '.join(f'{o:.3f},{u:.3f},{z:.3f}' for o, u, z in [(a, 0.68, 0.36), (a, 0.85, 0.352), (a, 1.01, 0.345), (a, 1.16, 0.33), (a - 0.01, 1.33, 0.25), (a - 0.01, 1.44, 0.13), (a - 0.01, 1.485, 0), (a - 0.01, 1.44, -0.13), (a - 0.01, 1.33, -0.25), (a, 1.16, -0.33), (a, 1.01, -0.345), (a, 0.85, -0.352), (a, 0.68, -0.36)]) for a in (0.29, 0.38, 0.47)], thick=0.016):   # (the strap)
        P('~-51,40! -42,-3! -37,9! 37,9! 42,-3! 51,40! 42,83! 37,71! -37,71! -42,83!', SS, t=7, b=4); P('-39,14! 39,14! 39,66! -39,66!', VT, t=8, b=3)
        for s in (1, -1): P(mir('49.4,40! 42,8! 34.8,40! 42,72!', s), GG, t=10, b=6); F(mir('49.4,40 42,8 42,40', s), 'glow:b0ff50'); F(mir('42,40 42,72 34.8,40', s), 'glow:2c9c10'); [I(mir(q, s), 1.0, 'glow:e0ffa0') for q in ('49,40 35,40', '42,10 42,70')]; [P(mir(q, s), GG, t=9, b=2) for q in ('~33,22! 28,18 25,40! 28,62 33,58! 29.5,40', '~25,20! 21,20 17,40 21,60! 24,60 20.5,40', '~17,22! 12,16 7,32 9,52! 13,60 15,46! 11,42 12,30', '~6,20! 2,22 1,44 4,58! 5,42')]
    for s in (1, -1): shine(f'0.38,0.72,{s*0.37}', 0.18, '58e81c', 0.4)
    sh('0.50,1.42,0 0.62,1.37,0 0.78,1.30,0', [0.07, 0.10, 0.03], 'glow:34a010', sides=4, flat=1.6); sh('0.52,1.455,0 0.62,1.42,0 0.70,1.36,0', [0.02, 0.06, 0.01], 'glow:a0f040', sides=4, flat=1.5); shine('0.62,1.42,0', 0.22, '70f020', 0.5)
    for q, h, w, c, a in (('0.60,1.40,0.05', 0.27, 0.44, 'd06010', 0.6), ('0.70,1.38,-0.07', 0.24, 0.40, 'd06010', 0.55), ('0.62,1.40,0', 0.17, 0.28, 'ffb840', 0.7), ('0.54,1.42,-0.04', 0.34, 0.40, '704020', 0.4)): blaze(q, h, w, c, a)
    shine('0.64,1.50,0', 0.24, 'f08018', 0.5)
    SB, SO, SOD, SC = 'cloth:14285c', 'copper:9c6434', 'copper:5c3018', 'crystal:58c8e0'
    with ch(SB, SO, SB, SB):   # Gown of the Spell-Weaver: bronze bands over blue
        P('~-46,10! 0,2 46,10! 52,40 0,50! -52,40', SO, t=6, b=6, dome=True); [P(f'~{-50+i*3},{y}! 0,{y+8} {50-i*3},{y}! {47-i*3},{y+15}! 0,{y+22} {-47+i*3},{y+15}!', SO if i % 2 else SOD, t=7, b=4) for i, y in enumerate((42, 58, 74, 90))]; [O(x, 52 + abs(x) * -0.06, 2.4, SC) for x in (-30, -10, 10, 30)]; [ln(q, 2.4, 'copper:d8a060') for q in ('~-40,16 0,8 40,16', '~-30,30 0,36 30,30')]; P2('~56,-4! 84,-4! 80,30! 62,24!', SOD, t=4, b=3); [I2(q, 2, SO) for q in ('~60,4 70,14 80,4', '~62,16 70,24 78,16')]; O(0, 26, 6, SC, set=SO)
    with sleeves(): X('arm', 6, 44, SB, t=2); X('arm', 14, 24, SOD, t=5, b=3); rim('arm', 38, 46, SO, 5); [ln(f'~{x-8},33 {x},27 {x+8},33', 2.2, SO) for x in range(-60, 73, 20)]
    co(SOD, SO)
    with robe(wide=0.085): X('skirt', -4, 134, SB, t=2); [P(f'~{-40+i*4},{y}! 0,{y+8} {40-i*4},{y}! {37-i*4},{y+13}! 0,{y+20} {-37+i*4},{y+13}!', SO if i % 2 else SOD, t=7, b=4) for i, y in enumerate((-6, 6))]; [P(f'~{x-2.5},{26 - abs(x)*0.2}! {x+2.5},{26 - abs(x)*0.2}! {x+1.5},{58-abs(x)}! {x},{64-abs(x)}! {x-1.5},{58-abs(x)}!', SC, t=5, b=1) for x in (-20, -12, -4, 4, 12, 20)]; P2('~32,20! 50,16! 62,134! 40,134!', SOD, t=5, b=3); [ln(q, 2.4, SO) for q in ('32,20 40,134', '50,16 62,134')]; [I2(f'~{38+y*0.07},{y} {46+y*0.09},{y+6} {40+y*0.07},{y+12}', 2, SO) for y in range(26, 110, 14)]; folds_((0, 14, 80, 104, 130, 156, 184), 66); [P2(f'~{x},40! {x+4},52 {x},66! {x-4},52', SC, t=5, b=1) for x in (76, 92, 110)]; X('skirt', 116, 134, SOD, t=4, b=3); [ln(f'~{x-12},128 {x},119 {x+12},128', 2.4, SO) for x in range(-190, 200, 26)]; I('-200,132 200,132', 2.6, SO)
    with br('leather:241c30', None, y=(66, 110)): [ln(q, 3.4, 'steel:4c4454') for x in (37, -36) for q in (f'~{x-28},72 {x-10},68 {x},76 {x+10},68 {x+28},72', f'~{x-28},106 {x-10},98 {x},106 {x+10},98 {x+28},106')]; [P(q, 'glow:ff9088', t=7, b=1.5) for x in (37, -36) for q in (f'~{x},74! {x+4},80 {x},87! {x-4},80', f'~{x-11},84! {x-6},90 {x-8},97! {x-13},91', f'~{x+11},84! {x+6},90 {x+8},97! {x+13},91')]   # Bracers of Unleashed Magic
    with gl('cloth:2d4257', None, 'cloth:2d4257', 'cloth:1c2c3c', GDRUM, y=56): rim('hand', 54, 62, 'cloth:5bc3cb', 5); rim('hand', 96, 104, 'cloth:5bc3cb', 5); [P(f'~{x-5},95! {x-3},74 {x},66! {x+3},74 {x+5},95!', 'cloth:5bc3cb', t=5, b=2) for x in (37, 5, 69, -28, -60)]; [P(f'~{x},60! {x+4},66 {x},72! {x-4},66', 'glow:37b0cf', t=7, b=1) for x in (37, 5, 69, -28, -60)]; [I(f'~{x},66 {x-20},86', 1.6, 'glow:37b0cf') for x in (37, 5, 69)]   # Pharos Gloves: a beacon on each wrist
    with wb('cloth:621973', 'silver:b2aab4', w=4): [ln(q, 4, 'cloth:b68abd') for q in ('~-200,118 -150,124 -100,118 -50,124 0,118 50,124 100,118 150,124 200,118', '~-200,124 -150,118 -100,124 -50,118 0,124 50,118 100,124 150,118 200,124')]; pl('~-14,109! 0,105 14,109! 14,133! 0,138 -14,133!', 'silver:b2aab4', 'silver:dcd4dc', 7, 4); O(0, 121, 7, 'gem:b68abd', set='cloth:621973', ry=9)   # Charmed Silken Cord
    with bt('leather:241f20', None, None, [(38, 0.012), (90, 0.004), (150, 0)], (38, 42), 'leather:1c1412'): X('boot', 38, 54, 'cloth:1c2030', t=3, b=3); [ln(q, 4, 'steel:303c50') for q in ('~-40,46 -26,74 -30,98', '~40,46 26,74 30,98', '~-30,78 0,70 30,78')]; P2('~38,50! 48,48! 44,84! 38,80!', 'glow:d84020', t=6, b=1.5); P('~-20,92! 0,84 20,92! 26,124 0,144! -26,124', 'cloth:24304c', t=5, b=4); ln('~0,88 4,110 0,140', 2, 'steel:4c5c78'); toe('leather:241814', 134, 3)   # Boots of the Servant

with suit('cloth119', 'mage'):
    # Shoulders of Ruinous Senility: a great dark steel ring by the neck, inside it a peaked arch of old gold; a dome of violet stone cut with runes, gold talons curled over it before and behind; an ember on top in yellow fire, a gold spine down to a long claw over the arm, and a second claw from the rim beneath
    DK_, OG, RV, RUN = 'steel:54505a', 'gold:8c7030', 'crystal:503484', 'crystal:9478cc'
    def runes(ys, n, seed=1):
        g = np.random.default_rng(seed)
        for j, y in enumerate(ys):
            I(f'-50,{y-7} 50,{y-7}', 1.6, 'crystal:241440')
            for i in range(n):
                x = -46 + 92 * (i + 0.5 * (j % 2)) / (n - 0.5); I(f'{x+92/n/2:.1f},{y-7} {x+92/n/2:.1f},{y+7}', 1.2, 'crystal:241440'); s = 1 if g.random() < 0.5 else -1; k = g.uniform(-1, 1); I(f'~{x-2.6*s:.1f},{y+4} {x-3*s:.1f},{y-3} {x+0.6*s:.1f},{y-4+k:.1f} {x+2.6*s:.1f},{y-1} {x+0.4*s:.1f},{y+1} {x+1.6*s:.1f},{y+5}', 1.15, RUN)
    with sf(*bowl((0.38, 0.34, 0.27, 1.08, 1.08), (0.38, 0.42, 0.31, 1.00, 0.98), (0.38, 0.44, 0.32, 0.93, 0.86)), thick=0.024): full(RV); runes((14, 34), 9, 3); P('-50,48! 50,48! 50,83! -50,83!', DK_, t=8, b=5); I('-50,48 50,48', 2.2, D(DK_, 0.3)); I('-50,56 50,56', 1.6, D(DK_, 1.5)); nicks(-48, 48, 50, 78, DK_, 26, 3)
    with sf(ar(0.28, 1.50, 1.10, 0.29, 0.0, sq=0.9), ar(0.48, 1.47, 1.06, 0.325, 0.0, sq=0.85), ar(0.68, 1.36, 1.04, 0.32, 0.0, sq=0.8), ar(0.86, 1.10, 1.02, 0.27, -0.06, sq=0.9), thick=0.022):
        full(RV); runes((10, 24, 38, 52), 10, 5); P('-50,64! 50,64! 50,83! -50,83!', DK_, t=8, b=5); I('-50,64 50,64', 2.2, D(DK_, 0.3)); [P(f'{s*50},-3! {s*43},-3! {s*43},83! {s*50},83!', DK_, t=8, b=4) for s in (1, -1)]; nicks(-48, 48, 66, 78, DK_, 14, 8); P('~-6,83! -5,30 0,10! 5,30 6,83!', OG, t=8, b=5); I('~0,14 0,80', 1.6, D(OG, 1.5))
    with sf(peak([0.18, 0.15, 0.14, 0.14], '0.26,0.95', '0.33,1.16', '0.24,1.42', '0,1.55'), peak([0.28, 0.25, 0.25, 0.25], '0.28,0.92', '0.35,1.16', '0.255,1.44', '0,1.56'), thick=0.026): full(DK_); I('-50,36 50,36', 2.4, D(DK_, 0.35)); I('-50,42 50,42', 1.4, D(DK_, 1.5)); nicks(-48, 48, 6, 74, DK_, 24, 6)
    with sf(peak([0.27, 0.27, 0.32, 0.35], '0.30,1.02', '0.325,1.20', '0.21,1.46', '0,1.68'), peak([0.36, 0.36, 0.42, 0.46], '0.32,1.02', '0.335,1.20', '0.21,1.41', '0,1.54'), thick=0.026): P('-50,-3! 50,-3! 50,83! -50,83!', OG, t=6, b=6); [P(f'{s*50},-3! {s*40},-3! {s*37},83! {s*50},83!', DK_, t=7, b=2) for s in (1, -1)]; I('-50,44 50,44', 2, D(OG, 0.45)); I('-50,50 50,50', 1.4, D(OG, 1.5)); nicks(-48, 48, 6, 74, OG, 22, 9)
    G_, D_ = BL(OG), BL(DK_)
    for s in (1, -1):   # (the talons, before and behind)
        sh(f'0.40,1.05,{s*0.325} 0.56,1.09,{s*0.35} 0.66,1.19,{s*0.345} 0.60,1.30,{s*0.32} 0.50,1.29,{s*0.325} 0.47,1.21,{s*0.345}', [0.05, 0.05, 0.045, 0.036, 0.026, 0.003], G_, sides=5, flat=0.7)
        sh(f'0.60,1.44,{s*0.10} 0.50,1.42,{s*0.24} 0.40,1.37,{s*0.31} 0.39,1.26,{s*0.34}', [0.05, 0.045, 0.034, 0.003], G_, sides=5, flat=0.7); sh(f'0.66,1.42,{s*0.08} 0.76,1.34,{s*0.23} 0.80,1.22,{s*0.30} 0.71,1.13,{s*0.345}', [0.05, 0.045, 0.036, 0.003], G_, sides=5, flat=0.7)
    sh('0.60,1.47,0 0.76,1.40,0 0.90,1.24,0', [0.05, 0.06, 0.06], G_, sides=4); sh('0.84,1.34,0 0.93,1.40,0 0.99,1.24,0 0.98,1.06,0 0.94,0.90,0', [0.05, 0.075, 0.07, 0.045, 0.003], G_, sides=4); sh('0.80,1.02,0 0.89,1.00,0 0.91,0.84,0 0.87,0.64,0', [0.05, 0.07, 0.055, 0.003], D_, sides=4)
    sh('0.60,1.42,0 0.61,1.50,0 0.62,1.57,0', [0.11, 0.10, 0.003], 'glow:f08020', sides=4); [blaze(q, h, w, c, a) for q, h, w, c, a in (('0.62,1.46,0.05', 0.32, 0.46, 'd89800', 0.6), ('0.70,1.44,-0.08', 0.27, 0.42, 'd89800', 0.55), ('0.56,1.46,-0.05', 0.30, 0.40, 'b87800', 0.5), ('0.62,1.47,0', 0.20, 0.28, 'fff080', 0.7))]; shine('0.62,1.56,0', 0.32, 'f0b000', 0.6)
    councilrobe('cloth:4c4870', 'silver:8c889c', 'cloth:6c6890', 'leather:241f24', 'gem:9060c8')   # Raiments of the Iron Council
    def spark():
        with br('leather:382e33', 'bone:a08569', y=(66, 110), w=5): X('fore', 80, 96, 'cloth:54a0a4', t=4, b=3); [P(f'~{x-8},88! {x},80 {x+8},88! {x},96', 'bone:a08569', t=6, b=3) for x in (37, 5, 69, -28, -60)]; [P(f'~{x},84! {x+3},88 {x},92! {x-3},88', 'glow:78e0e0', t=8, b=1) for x in (37, 5, 69, -28, -60)]
    spark()   # Felspark Bindings
    with gl('leather:201c20', None, 'steel:4c4848', 'black:0c0a0c', GDRUM, y=54): rim('hand', 54, 66, 'steel:6c6468', 5); X('hand', 68, 90, 'leather:1c1c1e', t=6, b=4); [O(x, y, 2.4, 'steel:5c5c60') for x in range(-66, 73, 18) for y in (73, 85)]; rim('hand', 90, 104, 'steel:6c6468', 5); [ln(f'~{x-8},104 {x},92 {x+8},104', 3, 'steel:948c90') for x in (37, -10, -56)]; [P(f'~{x},52! {x+8},60! {x+3},76! {x-3},72!', 'copper:a8543c', t=7, b=2) for x in (-34,)]; [S(f'~10,{y} 37,{y+6} 64,{y}', 6) for y in (112, 124)]   # Handwraps of Resonance
    with wb('leather:2c3028', 'steel:4c5448', w=5): [P2(f'~{x-4},114! {x+4},112! {x+3},130! {x-3},128!', 'glow:48c020', t=5, b=1.5) for x in (38, 62, 90, 118, 146, 174)]; [ln(f'~{s*26},108 {s*34},121 {s*26},134', 4, 'steel:8c9484') for s in (1, -1)]; pl('~0,104! 26,121 0,139! -26,121', 'steel:6c7864', 'steel:a8b498', 8, 4); P('~0,109! 17,121 0,133! -17,121', 'glow:58e828', t=10, b=2)   # Cord of the Patronizing Practitioner
    with bt('cloth:273033', 'silver:99a4af', 'cloth:39464a', DRUM, (40, 48)): [ln(q, 3, 'silver:9892a2') for q in ('~-20,56 0,66 20,56', '~-26,80 0,90 26,80', '~-24,92 0,102 24,92')]; pl('~0,50! 8,62 0,76! -8,62', 'crystal:9892a2', 'silver:99a4af', 7, 3); [P(f'~{x-6},112! {x+6},112! {x},128!', 'silver:99a4af', t=6, b=3) for x in (-16, 0, 16)]; toe('silver:848e98', 138, 4)   # Treads of the Dragon Council

with suit('cloth120', 'mage'):
    councilrobe('cloth:28242a', 'silver:948c8c', 'steel:746c70', 'leather:1c1a1c', 'gem:e85830')   # Vestments of the Piercing Light
    spark()   # Bindings of Dark Essence
    with gl('cloth:403b57', 'cloth:e0d7c6', 'cloth:403b57', 'cloth:2c2840'): [ln(q, 2.6, 'glow:8c70ff') for q in ('~-73,80 -50,88 -40,76 -14,92 0,78 20,90 37,74 52,90 73,80',)]; [ln(q, 2.4, 'cloth:e0d7c6') for q in ('~12,110 37,120 62,110', '~16,122 37,132 58,122')]; O(37, 104, 4, 'glow:a890ff', set='cloth:634cac')   # Static Charge Handwraps
    with bt('cloth:281c38', None, None, [(36, 0.02), (90, 0.004), (150, 0)], (36, 48), 'black:140f10'): X('boot', 36, 48, 'cloth:2c305c', t=4, b=3); P('~-50,50! 0,58 50,50! 48,60! 18,70 8,100! 0,106 -8,100! -18,70 -48,60!', 'copper:7c4838', t=5, b=4); pl('~-9,62! 0,58 9,62! 7,76 0,84! -7,76', 'gem:50c030', 'copper:b07858', 8, 3, 2.6); [ln(q, 3.2, 'cloth:4c3c6c') for q in ('~-24,72 -36,82 -30,98', '~24,72 36,82 30,98', '~-46,66 -52,84', '~46,66 52,84')]; [ln(q, 3, 'copper:8c5040') for q in ('~-20,104 0,92 20,104',)]; X('boot', 104, 112, 'leather:4c1c18', t=5, b=3); X('boot', 112, 156, 'leather:1c1a1c', t=3, b=3); toe('leather:141214', 138, 2)   # Sandals of the Silver Magus

with suit('cloth121', 'mage'):
    nightmare('cloth:5c1c1c', 'copper:7c3820', 'bone:8c9468', 'steel:5c5c5c', 'glow:78e81c')   # Robe of the Waking Nightmare
    with br('cloth:2c1454', None, y=(68, 110)): [P(f'~{x-20},90! {x-14},72 {x-8},84 {x},58! {x+8},84 {x+14},72 {x+20},90! {x+20},104! {x-20},104!', 'steel:302c30', t=6, b=4) for x in (37, -36)]; rim('fore', 97, 110, 'leather:1c181c', 5); [ln(f'~-73,{y} 0,{y+3} 73,{y}', 3.4, 'bone:7c7458') for y in (96, 104)]; [O(x, 88, 3, 'bone:948c64') for x in (37, -36)]   # Ether-Soaked Bracers
    with gl('cloth:2c1840', None, 'cloth:3c1c4c', 'leather:140c1c', GCUFF, y=52, back=None): X('hand', 60, 88, 'cloth:3c1c4c', t=4, b=3, pat=('scales', 7)); rim('hand', 52, 62, 'steel:3c3c3c', 5); studs('hand', 57, 18, 2.4, 'steel:8c8c84'); [P(f'~{x-12},62! {x+12},62! {x},84!', 'steel:3c3a40', t=6, b=3) for x in (37, -10, -56)]; [ring(x, 90 + (i % 2) * 4, 5, 'steel:7c7c70', 2.4, 3.6) for i, x in enumerate(range(-66, 73, 9))]; ln('-73,99 73,99', 2.6, 'steel:4c4c48')   # Sister's Handshrouds
    with bt('cloth:2c143c', None, None, [(38, 0.02), (90, 0.004), (150, 0)], (38, 48), 'leather:2c2424'): X('boot', 38, 48, 'steel:4c4444', t=5, b=4); X('boot', 50, 86, 'cloth:3c2048', t=3, b=2, pat=('scales', 8)); P('~-20,48! 20,48! 0,72!', 'steel:4c4040', t=6, b=3); ln('~-21,48 0,73 21,48', 3, 'gold:8c7838'); X('boot', 84, 96, 'leather:2c2024', t=5, b=3); ln('~-60,86 0,80 60,86', 2.6, 'gold:8c7838'); pl('~0,80! 6,88 0,97! -6,88', 'glow:f08c10', 'gold:8c7838', 8, 2); [S(f'~-40,{y} 0,{y+5} 40,{y}', 7) for y in (102, 112)]; [ln(f'~{x*0.5},114 {x*1.1},124 {x},146', 3.2, 'gold:7c7038') for x in (-34, -18, 0, 18, 34)]; toe('leather:2c2222', 140, 3)   # Icecrown Spire Sandals

with suit('cloth122', 'mage'):
    nightmare('cloth:2c1844', 'cloth:4c2c5c', 'gold:8c8038', 'steel:3c3a40', 'glow:f0a810')   # Robes of Azure Downfall
    with gl('cloth:241448', None, 'cloth:241448', 'cloth:180c30', GCUFF, y=54): rim('hand', 54, 60, 'steel:6c5c5c', 5); X('hand', 72, 98, 'gold:b0701c', t=3, b=2); flames('hand', 98, 20, 'cloth:3c1c3c', 13, seed=6); [P(q, 'leather:4c2830', t=6, b=4) for q in ('~-4,60! 20,60! 73,84! 73,96! 56,92', '~-73,60! -60,60! -10,86! -10,96! -30,92')]; [ln(q, 2.6, 'steel:948478') for q in ('~20,60 73,84', '~-4,60 56,92', '~-60,60 -10,86')]; [O(x, y, 2.8, 'steel:a89c94') for x, y in ((26, 72), (48, 82), (-40, 76))]; X('hand', 99, 104, 'steel:6c5c5c', t=5, b=2); [S(f'~10,{y} 37,{y+6} 64,{y}', 6) for y in (112, 124)]   # San'layn Ritualist Gloves

# -- Pieces that stand alone, each after WoW's own model of it (2026-12-31): a helm, a pair of shoulders, or one of each, to a sheet
def hr(up, rx, rz, cz=0.0, f=0.0, b=0.0, s=0.0, n=25, x=0.0):
    """A ring of a hat: how far its front, back and sides dip (under 0: rise)."""
    return ' '.join(f'{x+rx*math.sin(q):.3f},{up-(f if math.cos(q)>0 else b)*math.cos(q)**2-s*math.sin(q)**2:.3f},{cz+rz*math.cos(q):.3f}' for q in np.radians(np.linspace(-180, 180, n)))
def fullh(m, t=5, b=5):
    """A ring painted whole, past the seam behind so none shows."""
    P('-55,-3! 55,-3! 55,80! -55,80!', m, t=t, b=b)
def hf(*rows, **k): return form(*rows, **{**HEA, 'both': False, 'thick': 0.016, **k})
def pinched(m, un, edge, band, side_):
    """A felt hat, its crown pinched to a ridge, high before and lower behind, over a broad brim cut in flats that dips fore and aft."""
    B = ((1.91, 0.37, 0.40, -0.01, 0.0, 0.0, 0.0), (1.90, 0.60, 0.61, -0.015, 0.05, 0.07, 0.02), (1.865, 0.94, 0.90, -0.02, 0.15, 0.25, 0.07))
    with hf(*[hr(*q, n=13) for q in B], hard=True): fullh(m); [S(f'~{x},6 {x+2},40 {x-1},74', 7, 0.3, 0.4) for x in range(-46, 50, 9)]; [S(f'~{a},50 {a+12},44 {a+24},52', 9, 0.3, 0.4) for a in (-48, -12, 24)]; P('-55,73! 55,73! 55,80! -55,80!', edge, t=5, b=2); I('-50,72 50,72', 1.6, D(m, 0.45)); I('-50,79 50,79', 1.2, D(edge, 1.4)); Z('-50,-3 50,-3 50,18 -50,18', 0.7, 8)
    with hf(*[hr(u - 0.018, a, b, *r, n=13) for u, a, b, *r in B], hard=True, thick=0.008): fullh(un); [S(f'~{x},6 {x+3},40 {x-2},70', 8, 0.45, 0.4) for x in range(-46, 50, 11)]; I('-50,68 50,68', 3, D(un, 0.55)); P('-55,74! 55,74! 55,80! -55,80!', edge, t=4, b=2)
    with hf(hr(1.875, 0.43, 0.46, -0.01), hr(2.00, 0.42, 0.45, -0.01), hr(2.15, 0.43, 0.46, -0.01, -0.05, 0.03), hr(2.34, 0.012, 0.45, -0.01, -0.09, 0.05), hard=True, thick=0.02):
        fullh(m); [S(f'~{x},56 {x+3},66 {x+1},78', 7, 0.35, 0.4) for x in range(-44, 50, 11)]; I('-50,53 50,53', 1.4, D(m, 1.3)); side_(); band()
def flames_():
    A, H = 'cloth:e87818', 'cloth:ffb040'
    for s in (1, -1):
        for d in (1, -1): f = lambda w: '~' + ' '.join(f'{s*(25+d*float(a.split(",")[0])*1.0):.1f},{a.split(",")[1]}' for a in w.split()); P(f('0,50! 5,51 9,46 12,37! 14,30 18,28! 16,34 18.5,37! 15,41 17.5,47! 13,47 11,54 6,57! 3,56 0,55!'), A, t=5, b=2); I(f('1,53 6,54 10,50 13,42 16,33'), 1.3, H); P(f('4,56! 6,61 4,67! 2,60'), A, t=5, b=2)
        O(s * 25, 45, 4.4, A, ry=9); O(s * 25, 47, 2.6, 'cloth:c02410', ry=5); I(f'~{s*21.5},46 {s*25},37 {s*28.5},46', 1.2, H)
def blueband(): P('~-55,-3! 55,-3! 55,22! 50,22 25,24 0,20! -25,24 -50,22 -55,22!', 'cloth:3c4c74', t=7, b=4); [S(q, 5, 0.4, 0.5) for q in ('~-46,8 -20,13 4,7', '~6,14 24,10 46,15')]; I('~-50,21 -25,23 0,19 25,23 50,21', 5, 'cloth:e0e4f0'); I('~-50,26 -25,28 0,24 25,28 50,26', 1.6, 'black:2c0c10')
def goldband():
    GD, BR_ = 'gold:e0b818', 'cloth:3c2010'; P('-55,-3! 55,-3! 55,28! -55,28!', BR_, t=6, b=4); I('-50,1 50,1', 3.4, GD); I('-50,26 50,26', 4.6, GD); I('-50,27 50,27', 1.4, 'gold:fff0a0'); I('-50,6 50,6', 1.4, GD)
    for x in np.arange(-43.75, 50, 12.5): [I(q, 1.25, GD) for q in (f'~{x-5.6},21 {x-5},11 {x-3},10 {x-2},14 {x-3.2},17 {x-4},15', f'~{x+5.6},21 {x+5},11 {x+3},10 {x+2},14 {x+3.2},17 {x+4},15', f'~{x-2.6},21 {x},11 {x+2.6},21')]; O(x, 18, 0.9, 'gold:f0d050', ry=2)
def witchhat(m, under, band, hi, dip=0.0):
    """A pointed hat, its tip bent over, a broad brim cut in flats that slopes to the back."""
    tl = lambda r, q: r * math.cos(q) * 0.13
    cone = [(1.82, 0, 0.0, 0.43), (1.98, 0.0, -0.01, 0.375), (2.14, 0.01, -0.03, 0.30), (2.32, 0.0, -0.05, 0.225), (2.47, 0.01, -0.09, 0.155), (2.59, 0.05, -0.16, 0.095), (2.67, 0.12, -0.24, 0.042), (2.71, 0.18, -0.31, 0.004)]
    with hf(*[' '.join(f'{x+r*math.sin(q):.3f},{u+tl(r, q):.3f},{z+r*1.06*math.cos(q):.3f}' for q in np.linspace(-math.pi, math.pi, 17)) for u, x, z, r in cone], thick=0.02, step=(6.25, 5)):
        fullh(m); [S(q, 7, 0.4, 0.45) for q in ('~-34,24 -28,44 -30,74', '~-12,22 -10,44 -18,72', '~12,22 16,40 8,70', '~34,24 32,42 38,72', '~-48,26 -44,50 -48,70', '~22,30 26,50 22,66')]; [I(q, 1.2, D(m, 1.7)) for q in ('~4,24 7,44 4,66', '~26,26 23,46 27,64', '~-22,26 -20,46 -24,64')]
        P('~-55,-3! 55,-3! 55,16! 50,16 25,17 0,19! -25,17 -50,16 -55,16!', band, t=6, b=4); Z('~-50,-3 50,-3 50,5 -50,5', 0.6, 5); I('~-50,16.5 -25,17.5 0,19.5 25,17.5 50,16.5', 1.8, D(m, 0.4))
        for x in range(-45, 50, 10): [I(q, 0.9, hi) for q in (f'~{x-4.4},14 {x-2.4},12.5 {x-1},9 {x-2.6},8 {x-3},10.5', f'~{x+4.4},14 {x+2.4},12.5 {x+1},9 {x+2.6},8 {x+3},10.5', f'~{x-5},6 {x-3},3.5 {x},6.5 {x+3},3.5 {x+5},6')]; S(f'~{x-4},11 {x},12.5 {x+4},11', 4, 0.05, 0.6); O(x, 14, 0.9, hi, ry=1.4)
    B = ((0.36, 0.0), (0.54, 0.02), (0.74, 0.055), (0.92, 0.10))
    for k, (c, th) in enumerate(((m, 0.016), (under, 0.008))):
        with hf(*[' '.join(f'{r*math.sin(q):.3f},{1.845+tl(r, q)*1.15-d-dip*(r/0.92)**2*math.sin(q)**2-k*0.018:.3f},{r*0.98*math.cos(q)-0.01:.3f}' for q in np.linspace(-math.pi, math.pi, 13)) for r, d in B], hard=True, thick=th): fullh(c); [S(f'~{x},6 {x+2},40 {x-1},68', 8, 0.45, 0.45) for x in range(-46, 50, 9)]; P('-55,72! 55,72! 55,80! -55,80!', D(c, 1.2), t=5, b=2); I('-50,71 50,71', 2, D(c, 0.45))
def mitre(m, e, band, gem, hi):
    """A mitre that flares from a chained band to a gilt rim, two peaks before with a cleft between them, its cap domed inside."""
    lines = lambda q, w=1.6: (I(q, w + 1.4, 'black:1c0c08'), I(q, w, e))
    with hf(around(2.04, 0.40, 0.43, -0.01), around(2.24, 0.45, 0.48, -0.01), around(2.33, 0.26, 0.28, -0.01), around(2.35, 0.01, 0.01, -0.01), thick=0.01, step=(10, 12)): fullh(m); [S(f'~{x},20 {x+2},50 {x},76', 8, 0.4, 0.4) for x in range(-44, 50, 14)]
    with hf(hr(1.86, 0.425, 0.455, 0.0, -0.03, 0.08), hr(2.02, 0.43, 0.465, 0.0, -0.05, 0.08), hr(2.17, 0.54, 0.58, 0.0, -0.12, 0.08), hr(2.31, 0.66, 0.70, 0.0, -0.20, 0.09), thick=0.014):
        P('-55,-3! 55,-3! 55,81! 4.2,81! 2.6,60! 0,50! -2.6,60! -4.2,81! -55,81!', m, t=4, b=5); [S(q, 8, 0.4, 0.4) for q in ('~14,40 17,60 14,76', '~-14,40 -17,60 -14,76', '~36,40 38,60 35,76', '~-36,40 -38,60 -35,76')]
        P('~-55,-3! 55,-3! 55,30! 50,30 38,25 26,34! 14,27 0,36! -14,27 -26,34! -38,25 -50,30 -55,30!', band, t=6, b=3); [lines(q, w) for q, w in (('-50,1 50,1', 2.2), ('~-50,17 -38,14 -26,18 -12,15 0,20 12,15 26,18 38,14 50,17', 1.8), ('~-50,23 -38,19 -26,26 -13,21 0,28 13,21 26,26 38,19 50,23', 1.6), ('~-50,29 -38,24 -26,33 -14,26 0,35 14,26 26,33 38,24 50,29', 2.2))]
        for x in range(-48, 50, 6): I(f'~{x-2.6},10 {x-1},6 {x+1},6 {x+1},11 {x-0.4},10', 1.4, e); O(x + 2.6, 8.5, 0.9, hi)
        for s in (1, -1):
            [lines(mir(q, s), 1.6) for q in ('~14.5,78 17,54 23,33', '~17.5,78 20,54 25,35', '~35,78 32,54 27,33', '~32,78 29.5,54 25,35', '~40,78 44,54 50,33', '~43.5,78 46.5,58 50,42')]
            [I(mir(q, s), 1.1, e) for q in ('~4,42 8,48 7,56 11,52 14,58 11,64', '~6,46 10,44 15,48 13,41', '~9,50 6,62 9,68', '~11,64 8,71 10,76', '~3.4,50 5,58 4.5,66')]; [O(s * x, y, 1.1, hi) for x, y in ((14, 58), (13, 41), (9, 68))]
            bar(mir('0.3,51 2.9,60 4.6,81', s), 1.7, e)
        bar('5,79 50,79', 4, e); bar('-50,79 -5,79', 4, e)
        O(0, 17, 5.4, 'black:1c0c08', ry=16); O(0, 17, 4.8, e, ry=14); O(0, 17, 3.7, gem, ry=11); O(-1, 12, 1.4, hi, ry=3); O(1, 23, 1.6, D(gem, 1.5), ry=2)

with suit('cloth123', 'mage'):
    # Captain's Tricorne: black felt turned up all round, its edge rolled dark and stitched in gold; a skull over two crossed cutlasses
    BK, GO, BO, ST_ = 'cloth:26222a', 'gold:d09430', 'bone:ece4d4', 'silver:c0c4cc'; g_ = lambda c: ' '.join(f'{x:.3f},{u:.3f},{z:.3f}' for x, u, z in c); t_ = np.linspace(-1, 1, 11)
    with hf(around(1.84, 0.375, 0.41, 0.01), around(2.02, 0.37, 0.40, 0.0), around(2.16, 0.29, 0.31, 0.0), around(2.22, 0.03, 0.03, 0.0), step=(10, 14)): full(BK, t=3); [S(f'~{x},4 {x+3},40 {x},76', 8, 0.4, 0.5) for x in (-36, -12, 14, 38)]
    def turned(sd):
        full(BK, t=4); [S(q, 12, 0.35, 0.5) for q in ('~-40,50 -10,60 30,46', '~-46,70 0,74 44,66', '~-30,30 0,36 34,28')]; nicks(-44, 44, 22, 74, D(BK, 1.5), 16, sd); P('-50,-3! 50,-3! 50,13! -50,13!', 'leather:4c3428', t=8, b=5); I('-50,14 50,14', 2, 'black:0c080c'); I('-50,1 50,1', 1.6, 'leather:8c6048'); [I(f'{x},4 {x+1.6},11', 1.7, GO) for x in np.arange(-48, 49, 4.4)]; I('-50,20 50,20', 1.5, GO)
    with hf(g_((0.62 * q, 1.93 + 0.20 * (1 - abs(q) ** 1.6), -0.02 - 0.50 * (1 - q * q)) for q in t_), g_((0.62 * q, 1.87 + 0.13 * (1 - q * q), -0.02 - 0.485 * (1 - q * q)) for q in t_), g_((0.61 * q, 1.80 + 0.06 * (1 - q * q), -0.45 * (1 - q * q)) for q in t_), thick=0.024): turned(3)
    with hf(g_((0.64 * q, 1.76 + 0.66 * (1 - abs(q) ** 1.35), 0.05 + 0.33 * (1 - q * q)) for q in t_), g_((0.64 * q, 1.74 + 0.46 * (1 - abs(q) ** 1.6), 0.05 + 0.40 * (1 - q * q)) for q in t_), g_((0.64 * q, 1.72 + 0.27 * (1 - abs(q) ** 2), 0.05 + 0.42 * (1 - q * q)) for q in t_), g_((0.63 * q, 1.70 + 0.12 * (1 - q * q), 0.05 + 0.42 * (1 - q * q)) for q in t_), thick=0.024):
        turned(5); Z('~-18,24 18,24 18,68 -18,68', 1.5, 9)
        for s in (1, -1):
            P(mir('~-13,29! -10.5,28! 2,44 10,58 14,69! 7,63 -4,50 -11,37!', s), 'black:100c10', t=6, b=1); P(mir('~-11.8,31! 2,46 9,58 12.6,66.5! 6,61 -4,49 -11.4,35!', s), ST_, t=7, b=2); I(mir('~-9,33 2,46 10,61', s), 0.9, 'silver:f4f8ff')
            I(mir('~-15.4,34 -11.5,35 -9,28', s), 2.6, GO); I(mir('-13,31 -16.4,25', s), 3, 'leather:7c3820'); O(s * -16.8, 24, 1.8, GO, ry=2.6)
        P('~0,30! 7,31 10,39 9,47! 5.5,50 5.5,58! 0,60 -5.5,58! -5.5,50 -9,47! -10,39 -7,31', D(BO, 0.25), t=8, b=1); P('~0,32 6,33 8.6,40 7.6,46! 4.4,49 4.4,56.5! 0,58 -4.4,56.5! -4.4,49 -7.6,46! -8.6,40 -6,33', BO, t=9, b=3); [F(G.circle(s * 3.8, 43, 2.5, 3.6), 'black:0c0a14') for s in (1, -1)]; F('0,47 1.4,51 -1.4,51', 'black:0c0a14'); [I(f'{x},53.5 {x},57', 0.8, 'black:0c0a14') for x in (-2, 0, 2)]
    # Bloodmage Mantle: a smooth plate of mauve grey drawn to a point over the arm, edged in rose; a kite of deep red on top, a crimson band along its foot with white fire and small green stones; a second under it, all band
    MV, RO, CR, WF, GN = 'steel:7c6c80', 'copper:a4686c', 'cloth:8c2434', 'bone:ecd0cc', 'gem:3c9c5c'
    def fireband(y0, y1, n):
        P(f'-50,{y0}! 50,{y0}! 50,{y1}! -50,{y1}!', CR, t=6, b=3); h = y1 - y0; I(f'-50,{y0} 50,{y0}', 2, D(MV, 0.4))
        for i in range(n):
            x = -46 + 92 * i / (n - 1); O(x, y0 + h * 0.45, 2.2, 'black:2c1014', ry=4); O(x, y0 + h * 0.45, 1.5, GN, ry=2.8)
            for s in (1, -1): P(f'~{x+s*2.6:.1f},{y0+h*0.35:.1f}! {x+s*5:.1f},{y0+h*0.62:.1f} {x+s*3:.1f},{y1-2}! {x+s*8:.1f},{y0+h*0.75:.1f} {x+s*7:.1f},{y0+h*0.12:.1f}! {x+s*5:.1f},{y0+h*0.4:.1f}', WF, t=7, b=1.5)
    with sf(ar(0.44, 1.16, 1.00, 0.26, 0.0, sq=1.0), ar(0.62, 1.09, 0.95, 0.29, 0.0, sq=1.0), ar(0.84, 0.97, 0.91, 0.27, 0.0, sq=1.2), thick=0.02): full(MV); fireband(30, 72, 7); bar('-50,76 50,76', 7, RO); [bar(f'{s*48},0 {s*48},80', 4, RO) for s in (1, -1)]
    with sf(ar(0.18, 1.46, 1.10, 0.25, 0.0, sq=1.25), ar(0.38, 1.41, 1.06, 0.30, 0.0, sq=1.15), ar(0.62, 1.30, 1.04, 0.32, 0.0, sq=1.1), ar(0.92, 1.13, 1.02, 0.28, 0.0, sq=1.2), thick=0.022):
        full(MV, t=6, b=6); [S(q, 12, 0.35, 0.45) for q in ('~-36,12 -34,30 -28,44', '~36,12 34,30 28,44')]; fireband(50, 72, 9); bar('-50,76 50,76', 7, RO); bar('~-50,48 -36,46 -28,38 -20,46 0,48 20,46 28,38 36,46 50,48', 2.6, RO)
        P('~-16,-3! 16,-3! 11,18 16,20! 6,30 0,42! -6,30 -16,20! -11,18', CR, t=7, b=3); I('~-15,0 -10,17 -15,20 -6,29 0,40 6,29 15,20 10,17 15,0', 2.6, RO); P('~-7,0! 7,0! 4,14 0,26! -4,14', 'cloth:5c1420', t=6, b=2); bar('-50,3 50,3', 7, RO); [bar(f'{s*47.5},0 {s*47.5},80', 6, RO) for s in (1, -1)]

with suit('cloth124', 'mage'):
    # Electromagnetic Gigaflux Reactivator: a slate cap in a band of pale steel, great rivets round it, a red button by his right brow; a brass grille behind; two coils in copper standing up at the back, and a dish on a stalk
    GS, SLT, CU, SV_ = 'steel:8c9c98', 'steel:5c5868', 'copper:9c6840', 'silver:b8bcd0'
    with hf(around(1.80, 0.435, 0.465, 0.0, dip=0.035), around(1.96, 0.43, 0.46, 0.0, dip=0.03), around(2.11, 0.36, 0.385, 0.0, dip=0.01), around(2.20, 0.20, 0.21, 0.0), around(2.22, 0.01, 0.01, 0.0), thick=0.024, step=(5, 6)):
        full(SLT, t=4); [S(q, 10, 0.4, 0.45) for q in ('~-40,34 -20,40 0,34', '~4,40 24,36 44,42')]; P('-55,-3! 55,-3! 55,24! -55,24!', GS, t=8, b=5); I('-50,25 50,25', 2, D(SLT, 0.35)); I('-50,22 50,22', 1.6, D(GS, 1.4)); I('-50,2 50,2', 1.8, D(GS, 0.55)); nicks(-48, 48, 2, 22, GS, 20, 5)
        for s in (1, -1): P(mir('22,83! 22.5,22! 27.5,22! 28,83!', s), GS, t=9, b=3); O(s * 25, 34, 1.4, SV_, ry=2.6); [(O(s * x, 13, 2.7, D(SLT, 0.45), ry=6.6), O(s * x, 12.4, 2.2, 'steel:50506c', ry=5.4)) for x in (6.5, 19, 30) if not (s < 0 and x == 19)]
        P('~-55,-3! -38,-3! -38,14 -41,32 -50,40! -55,40!', CU, t=11, b=4); P('~55,-3! 38,-3! 38,14 41,32 50,40! 55,40!', CU, t=11, b=4); [P(f'{s*x-0.8},5! {s*x+0.8},5! {s*x+0.8},{h}! {s*x-0.8},{h}!', 'black:1c100c', t=7, b=0.6) for s in (1, -1) for x, h in ((49.4, 34), (46.4, 32), (43.4, 26), (40.8, 17))]
    horn('-0.40,1.90,0.215 -0.455,1.90,0.245 -0.485,1.90,0.26', [0.055, 0.05, 0.035], 'gem:d01810', both=False, sides=6)
    for a in (0,):
        p0, p1 = np.array((0.20, 2.04, -0.20)), np.array((0.50, 2.38, -0.44)); at = lambda k: ','.join(f'{v:.3f}' for v in p0 + (p1 - p0) * k); seg = lambda a_, b_, r, m, **k: horn(f'{at(a_)} {at((a_+b_)/2)} {at(b_)}', r, m, sides=6, **k)
        seg(0, 0.42, [0.14, 0.125, 0.12], SLT); seg(0.38, 0.80, [0.112, 0.112, 0.112], 'copper:4c2818'); [seg(k, k + 0.075, [0.12, 0.132, 0.12], 'copper:b07038') for k in (0.40, 0.505, 0.61, 0.715)]; seg(0.79, 1.0, [0.138, 0.142, 0.13], SV_); seg(0.98, 1.05, [0.13, 0.10, 0.004], SV_)
    horn('0,2.16,0 0,2.26,0 0,2.42,0', [0.075, 0.05, 0.018], GS, both=False, sides=7)
    n_ = np.array((-0.34, 0.30, 0.89)); n_ /= np.linalg.norm(n_); u_ = np.cross((0, 1, 0), n_); u_ /= np.linalg.norm(u_); v_ = np.cross(n_, u_); C_ = np.array((0, 2.47, 0.02))
    with hf(*[' '.join('{:.3f},{:.3f},{:.3f}'.format(*(C_ + u_ * r * math.sin(q) + v_ * r * math.cos(q) + n_ * (r * r * 1.1 - 0.03))) for q in np.linspace(-math.pi, math.pi, 17)) for r in (0.01, 0.10, 0.19, 0.26)], thick=0.014, step=(6.25, 14)): full('gold:b0a86c', t=4); Z('-50,-3 50,-3 50,24 -50,24', 0.7, 8); [I(f'-50,{y} 50,{y}', 1.4, 'gold:7c7440') for y in (26, 52)]; I('-50,77 50,77', 5, 'gold:e0dca0'); [I(f'{x},8 {x},74', 0.8, 'gold:8c8450') for x in range(-50, 51, 10)]
    horn(' '.join('{:.3f},{:.3f},{:.3f}'.format(*(C_ + n_ * k)) for k in (-0.05, 0.06, 0.17)), [0.035, 0.018, 0.012], SV_, both=False, sides=5)
    # Soulstealer Mantle: charcoal and violet plates in bright steel borders, three deep, each ending in an upturned barb
    SO, SG_, BR = 'cloth:3c3050', 'steel:3c4040', 'silver:a4a8ac'
    def soul(w=6): bar('-50,75 50,75', w + 4, BR); [bar(f'{s*46.5},0 {s*46.5},80', w + 3, BR) for s in (1, -1)]
    with sf(ar(0.46, 1.10, 0.98, 0.25, 0.0, sq=0.9), ar(0.62, 1.05, 0.93, 0.28, 0.0, sq=0.9), ar(0.82, 0.96, 0.90, 0.26, 0.0, sq=1.0), thick=0.018): full(SG_); [P(f'~{x-5},20! {x+5},20! {x+3},50 {x},64! {x-3},50', SO, t=6, b=2) for x in (-28, 0, 28)]; [bar(f'~{x-6},18 {x-3},50 {x},66 {x+3},50 {x+6},18', 2.4, BR) for x in (-28, 0, 28)]; soul(5)
    with sf(ar(0.44, 1.28, 1.08, 0.27, 0.0, sq=0.85), ar(0.64, 1.23, 1.02, 0.31, 0.0, sq=0.85), ar(0.88, 1.14, 1.02, 0.28, 0.0, sq=1.0), thick=0.018): full(SG_); [P(f'~{x-6},16! {x+6},16! {x+4},50 {x},66! {x-4},50', SO, t=6, b=2) for x in (-28, 0, 28)]; [bar(f'~{x-7},14 {x-4},50 {x},68 {x+4},50 {x+7},14', 2.4, BR) for x in (-28, 0, 28)]; soul(6)
    with sf(ar(0.18, 1.44, 1.22, 0.25, 0.0, sq=0.9), ar(0.42, 1.45, 1.00, 0.33, 0.0, sq=0.8), ar(0.64, 1.42, 1.10, 0.325, 0.0, sq=0.75), ar(0.84, 1.40, 1.20, 0.28, 0.0, sq=0.75), thick=0.022):
        full(SG_); P('-50,20! 50,20! 50,44! -50,44!', SO, t=5, b=3); [P(f'~{x-7},50! {x+7},50! {x+6},64 {x},69! {x-6},64', D(SG_, 1.4), t=6, b=4) for x in (-30, -10, 10, 30)]; bar('~-50,46 -40,42 -30,52 -20,42 0,50 20,42 30,52 40,42 50,46', 3.4, BR); bar('~-50,20 -38,18 -32,27 -24,18 0,22 24,18 32,27 38,18 50,20', 3, BR)
        for s in (1, -1): [ln(mir(q, s), 2, BR) for q in ('~40,10 34,6 28,12 33,14', '~10,14 16,8 22,12', '~4,6 10,4')]
        nicks(-44, 44, 4, 70, SG_, 18, 4); bar('-50,3 50,3', 7, BR); soul(7)
    W_ = BL(BR)
    for s in (1, -1):   # (the barbs: each border's own corner drawn up)
        [sh(q, r_, W_, sides=4, flat=0.45) for q, r_ in ((f'0.74,1.24,{s*0.29} 0.88,1.36,{s*0.285} 0.99,1.62,{s*0.25}', [0.05, 0.075, 0.003]), (f'0.80,1.07,{s*0.27} 0.93,1.12,{s*0.27} 1.03,1.26,{s*0.24}', [0.04, 0.055, 0.003]), (f'0.74,0.93,{s*0.25} 0.86,0.94,{s*0.25} 0.95,1.03,{s*0.22}', [0.035, 0.045, 0.003]), (f'0.24,1.22,{s*0.27} 0.19,1.40,{s*0.29} 0.13,1.56,{s*0.27}', [0.05, 0.06, 0.003]))]
    [sh(q, [0.05, 0.06, 0.003], W_, sides=4, flat=0.5) for q in ('0.78,1.36,0 0.89,1.42,0 0.98,1.58,0', '0.84,1.12,0 0.94,1.15,0 1.02,1.24,0')]

with suit('cloth125', 'mage'):
    mitre('cloth:a41410', 'gold:d8a838', 'black:2c1810', 'gem:c01408', 'gold:fff0a0')   # Whitemane's Chapeau
    # Mantle of Tattered Feathers: a frame of grey-green steel over ovals of plum hide, a tall spike by the neck and one at each corner; a rose stone on top, a ridge down from it to a point with two hooks turned up
    GS, PM, RS = 'steel:707c6c', 'leather:5c2c48', 'glow:e048c8'
    with sf(ar(0.20, 1.46, 1.16, 0.27, 0.0, sq=0.95), ar(0.42, 1.47, 1.08, 0.325, 0.0, sq=0.85), ar(0.64, 1.38, 1.00, 0.33, 0.0, sq=0.85), ar(0.82, 1.16, 0.95, 0.23, 0.0, sq=0.9), ar(0.93, 0.92, 0.86, 0.09, 0.0, sq=1.0), thick=0.022):
        full(GS, t=6, b=6); nicks(-46, 46, 4, 74, GS, 40, 3)
        for s in (1, -1): f = lambda w: mir(w, s); P(f('~38,16! 14,16! 12,26 24,31 39,28!'), PM, t=5, b=3, lift=-1.0); P(f('~42,36! 30,36 14,34 8,44 14,58 26,62 34,54 30,48! 36,46 41,50!'), PM, t=5, b=3, lift=-1.0); [I(f(q), 2, D(GS, 0.35)) for q in ('~38,15 14,15 11,27 24,32 39,29 38,15', '~42,35 30,35 14,33 7,44 14,59 26,63 35,54 30,48 36,46 41,50 42,35')]; [S(f(q), 6, 0.45, 0.4) for q in ('~18,38 16,46 22,56', '~28,38 26,46 28,58', '~20,18 24,28')]; P(f('~22,36! 25,34 28,36! 25,50!'), D(GS, 1.3), t=8, b=2); P(f('~29,62! 32,62! 32,42!'), D(GS, 1.3), t=8, b=2); bar(f('~50,33 30,32 12,30 2,20'), 4, GS, 1.1); bar(f('46,0 46,60'), 7, GS, 1.1)
        P('~-5,22! 5,22! 4,60 3,83! -3,83! -4,60', D(GS, 0.85), t=10, b=4); I('0,24 0,80', 1.6, D(GS, 1.6)); bar('-50,4 50,4', 9, GS, 1.1); bar('-50,77 50,77', 6, GS, 1.1)
    G2 = BL(GS); sh('0.20,1.40,0 0.21,1.55,0 0.19,1.80,0', [0.13, 0.08, 0.003], G2, sides=4, flat=1.1); [sh(f'0.22,1.24,{s*0.26} 0.21,1.40,{s*0.32} 0.17,1.56,{s*0.38}', [0.09, 0.07, 0.003], G2, sides=4, flat=0.6) for s in (1, -1)]; [sh(f'0.24,1.30,{s*0.20} 0.13,1.38,{s*0.21} 0.05,1.50,{s*0.20}', [0.07, 0.05, 0.003], G2, sides=4) for s in (1, -1)]; [sh(f'0.76,1.20,{s*0.24} 0.86,1.23,{s*0.30} 0.92,1.34,{s*0.33}', [0.05, 0.045, 0.003], G2, sides=4) for s in (1, -1)]; [sh(f'0.90,0.94,{s*0.05} 1.0,0.94,{s*0.11} 1.03,1.10,{s*0.13}', [0.05, 0.045, 0.003], G2, sides=4) for s in (1, -1)]
    sh('0.60,1.33,0 0.71,1.33,0 0.79,1.28,0', [0.14, 0.125, 0.05], G2, sides=4); sh('0.70,1.36,0 0.76,1.34,0 0.83,1.30,0', [0.10, 0.09, 0.02], RS, sides=4); shine('0.80,1.35,0', 0.18, 'f060d8', 0.45)

with suit('cloth126', 'mage'):   # Crown of the Ogre King: one plain pale circlet, a small peak before
    CG = 'gold:d8cc90'
    with hf(around(1.76, 0.42, 0.45, 0.0), around(1.84, 0.428, 0.458, 0.0), around(1.92, 0.426, 0.456, 0.0), around(2.04, 0.42, 0.46, 0.0), thick=0.022, step=(4, 6)): P('~-55,-3! 55,-3! 55,50! 9,50! 4,58 0,72! -4,58 -9,50! -55,50!', CG, t=6, b=6); I('-50,2 50,2', 3, 'gold:a08c48'); I('-50,9 50,9', 1.8, 'gold:fff8d0'); I('~-50,48 -9,48 -4,56 0,69 4,56 9,48 50,48', 3, 'gold:b8a458'); I('~-50,42 -9,42 -3,51 0,60 3,51 9,42 50,42', 1.6, 'gold:fff8d0'); P('~0,12! 4,30 0,58! -4,30', 'gold:f4ecc0', t=8, b=4); nicks(-46, 46, 12, 40, CG, 22, 4); [S(f'~{x},12 {x+1},28 {x},40', 7, 0.3, 0.4) for x in (-40, -22, 22, 40)]

with suit('cloth127', 'mage'): pinched('cloth:b8220c', 'cloth:f07028', 'cloth:d06820', blueband, flames_)   # Crimson Felt Hat
with suit('cloth128', 'mage'): pinched('cloth:2c2448', 'cloth:7058b0', 'cloth:4c4074', goldband, lambda: [S(q, 10, 0.4, 0.4) for q in ('~-40,34 -22,40 -4,34', '~4,40 24,34 44,42')])   # Don Rigoberto's Lost Hat
with suit('cloth129', 'mage'): witchhat('leather:2c2024', 'leather:6c5450', 'cloth:502898', 'cloth:9c80cc')   # Preceptor's Hat
with suit('cloth130', 'mage'): witchhat('leather:221c26', 'leather:4c3c44', 'cloth:5c34a0', 'cloth:a888d0', dip=0.20)   # Wicked Witch's Hat

with suit('cloth131', 'mage'):   # Uni-Mind Headdress: a hood of dark violet in maroon edges, a red cap drawn to a point, a grey band round it that falls to a point behind; a horned plate of silver over the brow
    HV, MR, RC, SB_, HP = 'cloth:342c48', 'leather:6c3454', 'cloth:a82410', 'cloth:8c8c90', 'silver:b8b098'
    with helm(off=0.03, bulge=lambda x, y: HOODB(x, y) + 0.09 * np.exp(-(y / 22) ** 2), thick=0.02):
        P('~-304,-4! 304,-4! 304,96! 108,86! 50,86 0,76! -50,86 -108,86! -304,96!', RC, t=3, b=2); P2('~0,72! 50,80 94,106! 110,150 100,200 64,240! 40,276! 130,276! 170,252! 304,252! 304,90! 100,78!', HV, t=3, b=2); [S2(q, 12, 0.45, 0.45) for q in ('~130,130 150,180 136,250', '~180,120 206,170 190,260', '~250,150 262,200 244,262')]
        P2('~0,74! 50,82 96,108! 114,152 104,202 68,246! 54,240! 88,198 98,152 82,118! 44,95 0,88!', MR, t=6, b=3); P2('~0,48! 30,60 70,60 110,72! 112,100! 92,108 50,84 0,74!', MR, t=5, b=3)
        P2('~98,72! 160,60 230,74 304,112! 304,182! 240,126 170,102 114,102! 88,88', SB_, t=5, b=4); [S2(q, 10, 0.2, 0.25) for q in ('~130,82 190,78 260,108',)]; I2('~98,71 160,59 230,73 304,111', 3.4, D(MR, 0.75)); I2('~114,103 170,103 240,127 304,183', 3.4, D(HV, 0.45))
        [I2(q, 4, MR) for q in ('~112,170 128,166 144,150', '~112,120 126,130 130,160 116,178')]; [S2(q, 9, 0.4, 0.5) for q in ('~20,20 60,34 110,34', '~150,10 190,28 260,40')]
    with hf(' '.join(f'{x:.3f},{u:.3f},{z:.3f}' for x, u, z in ((-0.20, 2.02, 0.365), (-0.10, 2.01, 0.435), (0, 1.99, 0.465), (0.10, 2.01, 0.435), (0.20, 2.02, 0.365))), ' '.join(f'{x:.3f},{u:.3f},{z:.3f}' for x, u, z in ((-0.20, 1.94, 0.385), (-0.10, 1.92, 0.460), (0, 1.90, 0.495), (0.10, 1.92, 0.460), (0.20, 1.94, 0.385))), ' '.join(f'{x:.3f},{u:.3f},{z:.3f}' for x, u, z in ((-0.20, 1.86, 0.395), (-0.10, 1.84, 0.475), (0, 1.82, 0.525), (0.10, 1.84, 0.475), (0.20, 1.86, 0.395))), thick=0.014): P('~0,28! 12,8 24,14 40,2! 38,34 44,52! 22,54 8,62 0,80! -8,62 -22,54 -44,52! -38,34 -40,2! -24,14 -12,8', D(HP, 0.35), t=6, b=3); P('~0,33! 12,14 24,19 37,8! 34,34 39,47! 20,49 7,57 0,72! -7,57 -20,49 -39,47! -34,34 -37,8! -24,19 -12,14', HP, t=8, b=3); [I(q, 1.8, 'silver:f0ecd8') for q in ('~2,40 14,26 32,18', '~-2,40 -14,26 -32,18', '0,40 0,66')]

with suit('cloth132', 'mage'): mitre('cloth:40444c', 'silver:9c9ca0', 'black:18181c', 'gem:b8d8ec', 'silver:f0f4f8')   # Mish'undar, Circlet of the Mind Flayer
