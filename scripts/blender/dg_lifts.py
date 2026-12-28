# The dungeons' lifts and Ulduar's tram (2026-12-28; the census, with WoW's pictures of each: docs/wayside.md). You walk over a lift's floor, so it lies almost flat; only its rails and posts
# are solid. Set down by hand: `lifts` in IN_DUNGEONS, src/engine/wayside.ts.
from walkkit import *
from dg_walk import put

def spokes(k, n, r0, r1, z, w, paint, off=0.0, h=0.06):
    for c, s, i in ring(n, off): m = (r0 + r1) / 2; k.box((r1 - r0, w, h), (c * m, s * m, z), rot=(0, 0, math.degrees(math.atan2(s, c))), paint=paint)
def arcrail(k, r, a0, a1, paint, post, h=1.05, n=9, t=0.13):
    """A rail round part of a rim, on uprights."""
    A = [math.radians(a0 + (a1 - a0) * i / (n - 1)) for i in range(n)]
    k.tube([(C(a) * r, S(a) * r, h) for a in A], t, paint, n=6)
    for a in A[::2]: k.cyl(0.08, 0.08, h, (C(a) * r, S(a) * r, 0), n=6, paint=post)

# ---- Serpentshrine Cavern: a deck of dark crimson ribs swirled round its middle, in a frame of rust-brown petals, four dark curled horns at its rim, each with a teal lamp ----
CRIM = P('#7a2836', top='#a83e4e', blotch=0.35, var='#64202c'); CRIML = P('#9a3a48', top='#c85c68', blotch=0.3); FRAME = P('#84452c', top='#a85c3c', blotch=0.35, var='#6c3622'); FRAMEL = P('#a4633e', top='#c88050'); HORN = P('#1e2426', top='#3e4a4c')
def ssc_lift(k, r=6.0):
    k.cyl(r, r * 0.985, 0.1, n=32, paint=FRAME); k.disc(r * 0.68, (0, 0, 0.115), n=28, paint=CRIM); k.hoop(r * 0.69, 0.16, FRAMEL, z=0.1, n=32); k.hoop(r * 0.97, 0.2, FRAMEL, z=0.1, n=36)
    for c, s, i in ring(16):  # (the folds, each curling the same way)
        a = i / 16 * math.tau; k.tube([(C(a + q * 0.75) * r * (0.12 + 0.54 * q), S(a + q * 0.75) * r * (0.12 + 0.54 * q), 0.1) for q in (0, 0.33, 0.66, 1)], [0.05, 0.11, 0.15, 0.1], CRIML if i % 2 else CRIM, n=5)
    spokes(k, 8, r * 0.7, r * 0.96, 0.1, 0.3, FRAMEL)
    k.cyl(0.6, 0.45, 0.12, (0, 0, 0.1), n=12, paint=FRAMEL)
    for c, s, i in ring(4, math.pi / 4):
        q = r * 1.03; k.cyl(0.62, 0.45, 0.5, (c * q, s * q, 0), n=9, paint=FRAME)
        k.tube([(c * q, s * q, 0.3), (c * (q + 0.35), s * (q + 0.35), 1.4), (c * (q + 0.2), s * (q + 0.2), 2.5), (c * (q - 0.55), s * (q - 0.55), 3.0), (c * (q - 0.75), s * (q - 0.75), 2.55)], [0.34, 0.27, 0.2, 0.14, 0.05], HORN, n=7)
        k.cyl(0.05, 0.05, 0.3, (c * (q - 0.55), s * (q - 0.55), 2.35), n=5, paint=HORN); k.ball(0.26, (c * (q - 0.55), s * (q - 0.55), 2.2), scale=(1, 1, 1.25), paint=G('#58e8d8', 0.6), sub=2); k.lamp(c * (q - 0.55), s * (q - 0.55), 5, '#58e0d0')
put('ssc', lift=ssc_lift)

# ---- Gnomeregan: a round of stamped steel plates, an orange brass rail on thin steel uprights along both sides, a yellow and black lip, and the great screw it rides on at the back ----
PLATE = P('#6c767a', top='#8c989c', blotch=0.35, var='#5e666c'); PLATED = P('#3a4248', top='#58626a'); ORG = P('#8a4c14', top='#d08030', up=0.35); YEL = P('#8a6c14', top='#c89c28'); BLK = P('#1c1c20', top='#34343a')
def gno_lift(k, r=5.0):
    k.cyl(r, r, 0.08, n=28, paint=PLATED)
    for i in range(-3, 4):  # (the plates, a dark seam between each two)
        for j in range(-3, 4):
            x, y = i * 1.42 + (0.71 if j % 2 else 0), j * 1.42
            if math.hypot(x, y) < r - 0.95: k.box((1.32, 1.32, 0.05), (x, y, 0.07), paint=PLATE if (i + j) % 3 else tone(PLATE, 0.82)); [k.box((0.5, 0.09, 0.03), (x + q * 0.2, y + q * 0.25, 0.115), rot=(0, 0, 45 * q), paint=PLATED) for q in (-1, 1)]
    for c, s, i in ring(28): k.box((0.42, 1.06 * r / 5.0, 0.12), (c * (r - 0.12), s * (r - 0.12), 0), rot=(0, 0, math.degrees(math.atan2(s, c))), paint=YEL if i % 2 else BLK)
    for a in (48, 228): arcrail(k, r - 0.3, a, a + 84, ORG, STEEL)
    for a in (48, 132, 228, 312): q = math.radians(a); k.cyl(0.24, 0.2, 1.3, (C(q) * (r - 0.3), S(q) * (r - 0.3), 0), n=8, paint=ORG); k.ball(0.24, (C(q) * (r - 0.3), S(q) * (r - 0.3), 1.35), paint=ORG, sub=1)
    y = r + 0.7; k.cyl(1.0, 0.85, 0.6, (0, y, 0), n=10, paint=ORG); k.cyl(0.42, 0.42, 5.2, (0, y, 0.5), n=10, paint=STEEL); [k.cyl(0.56, 0.56, 0.12, (0, y, 0.9 + i * 0.42), rot=(7, 0, 0), n=10, paint=PLATED) for i in range(11)]; k.cyl(0.75, 0.9, 0.5, (0, y, 5.6), n=10, paint=ORG)
    k.gear(0, y - 0.1, 0.62, 1.25, 0.18, BRASS, teeth=12)
    k.cyl(0.18, 0.18, 0.5, (1.6, y - 0.2, 0), n=7, paint=STEEL); k.ball(0.24, (1.6, y - 0.2, 0.62), paint=G('#ffc850', 0.6), sub=1); k.lamp(1.6, y - 0.2, 6, '#ffc860')
put('gno', lift=gno_lift)

# ---- Icecrown Citadel (down to Sindragosa): a round of blue-black iron, scales carved close all over it between bright bands, a heavy raised lip open front and back, skulled spikes on it ----
ICI = P('#4c606c', top='#6c848f', blotch=0.35, var='#40525c'); ICD = P('#2a3842', top='#4a5d69'); ICL = P('#6e8590', top='#94abb4', up=0.35)
def icc_lift(k, r=5.6):
    k.cyl(r, r, 0.07, n=32, paint=ICD); k.disc(r * 0.97, (0, 0, 0.085), n=32, paint=ICI)
    for q, n in ((0.42, 12), (0.56, 16), (0.7, 20), (0.84, 24)):
        for c, s, i in ring(n, q * 9): k.cyl(0.52, 0.4, 0.05, (c * r * q, s * r * q, 0.07), n=6, rot=(0, 0, math.degrees(math.atan2(s, c))), paint=ICL if (i * 7) % 5 == 0 else ICI)
    for q in (0.3, 0.94): k.hoop(r * q, 0.12, ICL, z=0.08, n=32)
    spokes(k, 4, r * 0.3, r * 0.94, 0.07, 0.42, ICL, math.pi / 4, 0.08)
    for c, s, i in ring(8): k.tube([(0, 0, 0.1), (c * r * 0.14, s * r * 0.14, 0.12), (c * r * 0.28, s * r * 0.28, 0.1)], [0.1, 0.16, 0.03], ICL, n=5)
    for a in (-52, 128):
        A = [math.radians(a + 104 * i / 9) for i in range(10)]; k.tube([(C(t) * (r + 0.2), S(t) * (r + 0.2), 0.3) for t in A], 0.38, ICD, n=6); k.tube([(C(t) * (r + 0.2), S(t) * (r + 0.2), 0.66) for t in A], 0.12, ICL, n=5)
        for j, t in enumerate(A[::3]):
            x, y = C(t) * (r + 0.2), S(t) * (r + 0.2); k.cyl(0.42, 0.3, 0.9, (x, y, 0), n=6, paint=ICI); k.cyl(0.24, 0.02, 1.5, (x, y, 0.9), n=5, paint=ICD)
            if j in (0, 3): k.ball(0.17, (x * 0.93, y * 0.93, 0.95), paint=G('#48c8ff', 0.6), sub=1); k.lamp(x * 0.93, y * 0.93, 4, '#50b8f0')
put('icc', lift=icc_lift)

# ---- Ulduar, to the Spark of Imagination: a long carriage of pale brass ribs open to the air, a ringed copper nose with a white lamp, swept fins behind it, on its one dark rail ----
RIB = P('#8a8058', top='#d0c698', up=0.35, var='#766c48'); NOSE = P('#8a4e1c', top='#c88438', up=0.35); TBR = P('#5a4420', top='#94743a'); TRD = P('#1c1c26', top='#3a3a4a')
def ulr_tram(k, L=11.0, w=1.75):
    k.box((0.9, L + 5, 0.34), (0, 0, 0), paint=TRD); [k.box((2.6, 0.5, 0.2), (0, -L / 2 - 2 + i * 2.0, 0), paint=TBR) for i in range(8)]
    k.box((2 * w, L, 0.4), (0, 0, 0.42), paint=TBR); k.box((2 * w - 0.5, L - 0.4, 0.06), (0, 0, 0.82), paint=TRD)
    for q in (-1, 1): k.tube([(q * w, -L / 2, 0.75), (q * (w + 0.12), 0, 0.75), (q * w, L / 2, 0.75)], 0.3, RIB, n=7); k.box((0.16, L - 1.2, 0.5), (q * (w + 0.02), 0, 0.95), paint=RIB); k.tube([(q * w * 0.92, -L / 2 + 0.3, 1.95), (q * w * 0.92, L / 2 - 0.3, 1.95)], 0.09, TBR, n=5)
    for i in range(9):
        y = -L / 2 + 0.7 + i * (L - 1.4) / 8; k.tube([(C(a) * w * 1.04, y, 0.9 + S(a) * 2.3) for a in [math.pi * j / 8 for j in range(9)]], 0.17, RIB, n=6)
    k.tube([(0, -L / 2 + 0.5, 3.22), (0, L / 2 - 0.5, 3.22)], 0.16, TBR, n=6)
    k.cyl(1.72, 1.45, 0.9, (0, -L / 2 + 0.35, 1.75), rot=(90, 0, 0), n=18, paint=NOSE)
    m = k.mark(); k.hoop(1.45, 0.2, RIB, n=20); k.group(m, (0, -L / 2 - 0.55, 1.75), (90, 0, 0), 1.0)
    k.cyl(1.05, 0.95, 0.12, (0, -L / 2 - 0.55, 1.75), rot=(90, 0, 0), n=16, paint=TRD); k.cyl(0.55, 0.5, 0.14, (0, -L / 2 - 0.64, 1.75), rot=(90, 0, 0), n=12, paint=G('#e8f0ff', 0.75)); k.lamp(0, -L / 2 - 2.0, 7, '#c8d8ff')
    for q in (-1, 1):
        for j in range(3): k.tube([(q * w * 0.8, L / 2 - 0.4 - j * 0.5, 2.0 - j * 0.5), (q * (w + 0.7), L / 2 + 0.7 - j * 0.3, 2.9 - j * 0.7), (q * (w + 0.9), L / 2 + 2.2 - j * 0.4, 3.9 - j * 0.9)], [0.24, 0.2, 0.03], RIB, n=5, flat=(0.5, 1))
    for y in (-2.6, 2.6): k.ball(0.3, (0, y, 2.95), paint=G('#ffe0a0', 0.6), sub=1); k.lamp(0, y, 5, '#ffd890')
    k.solid = [[0, round(-L / 2 + 0.4 + i * (L - 0.4) / 9, 2), 1.95] for i in range(10)]
put('ulr', tramcar=ulr_tram)
