# The hand-painted colours, worked out texel by texel from what build.py laid out on the atlas:  python paintwork.py <out> <outfit>
import sys, json, numpy as np
from PIL import Image, ImageDraw
import scipy.ndimage as nd
def ss(a, b, x): t = np.clip((np.asarray(x, float) - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
C = lambda *c: np.array(c, float) / 255
def mix(a, b, t): t = np.clip(t, 0, 1)[..., None]; return a * (1 - t) + b * t
def ramp(t, *cs):      # (from dark to light through the colours given)
    t = np.clip(t, 0, 1) * (len(cs) - 1); i = np.minimum(t.astype(int), len(cs) - 2); fr = (t - i)[..., None]; c = np.array(cs); return c[i] * (1 - fr) + c[i + 1] * fr
def noise(shape, cell, seed):
    r = np.random.default_rng(seed); g = r.random((shape[0] // cell + 3, shape[1] // cell + 3)); return nd.zoom(g, cell, order=3)[:shape[0], :shape[1]]
def main(OUT, WHICH):
    Z = np.load(f'{OUT}/{WHICH}_bake.npz'); B = {k: Z[k].astype(np.float32) for k in ('pos', 'nrm', 'w1', 'w2', 'part', 'cav', 'ao')}; J = {k: np.array(v) for k, v in json.loads(str(Z['joints'])).items()}; eye, mouth, eu = Z['eye'], Z['mouth'], Z['eyeuv']
    p, N = B['pos'], B['nrm']; N = N / np.maximum(np.linalg.norm(N, axis=2, keepdims=True), 1e-6); x, y, z = p[..., 0], p[..., 1], p[..., 2]; ax = np.abs(x); H, Wd = x.shape
    pu, pv, pid = [B['part'][..., i] for i in range(3)]; pid = np.round(pid); ao = np.clip(B['ao'][..., 0], 0, 1); fine, broad, head = [B['cav'][..., i] for i in range(3)]
    arm, fore, hand = [B['w1'][..., i] for i in range(3)]; thigh, calf, foot = [B['w2'][..., i] for i in range(3)]; limb = arm + fore + hand
    fine, broad = np.clip(fine / .0016, -1, 1), np.clip(broad / .007, -1, 1); n1, n2 = noise((H, Wd), 24, 1), noise((H, Wd), 7, 2)
    sky = N[..., 1] * .5 + .5; key = np.clip(N @ np.array([-.25, .62, .74]), 0, 1)      # (WoW's paint has its own light: from above and in front)
    form = -.02 + .38 * key + .13 * sky + .26 * (ao - .5) + .20 * fine + .35 * broad + .05 * (n1 - .5) + .04 * (n2 - .5) + .10
    form = np.where(pid > 0, .5 + (form - .5) * .60 + .05, form)
    def edge(d, w=.004): return 1 - ss(0, w, np.abs(d))
    seg = lambda s, a, b: ((p - J[f'{a}_{s}']) @ (J[f'{b}_{s}'] - J[f'{a}_{s}'])) / ((J[f'{b}_{s}'] - J[f'{a}_{s}']) @ (J[f'{b}_{s}'] - J[f'{a}_{s}'])); left = x > 0
    tarm = np.where(left, seg('l', 'upperarm', 'lowerarm'), seg('r', 'upperarm', 'lowerarm')); tfo = np.where(left, seg('l', 'lowerarm', 'hand'), seg('r', 'lowerarm', 'hand'))
    # ---- Skin ----
    skin = ramp(np.maximum(form * .92 + .10, head * (.50 + .42 * form)) + head * .04, C(98, 56, 42), C(148, 94, 68), C(186, 128, 92), C(214, 160, 118), C(238, 194, 152))
    fx, fy = ax - eye[0], y - eye[1]; face = head * (z > .05)
    red = np.exp(-((ax - .052) ** 2 + (fy + .048) ** 2) / .0007) * .35 * face + np.exp(-((ax) ** 2 + (fy + .040) ** 2) / .00022) * .4 * face + ss(.5, 1, hand) * .16 + ss(.6, 1, foot) * .16
    skin = mix(skin, skin * C(255, 176, 158), red)
    if WHICH == 'bare':
        for s in (1, -1): d = np.hypot(x - s * .118, (y - 1.345)); skin = mix(skin, skin * C(196, 128, 118), (1 - ss(.012, .018, d)) * (z > .05) * (limb < .5))
        chest = np.exp(-(x ** 2 / .0045 + (y - 1.37) ** 2 / .006)) * (z > .08) * (n2 > .5); skin = mix(skin, skin * C(190, 150, 126), chest * .5)
    lips = (1 - ss(.7, 1.05, np.hypot(ax / .032, (y - mouth[1] + .001) / .0125))) * face * (z > .13); skin = mix(skin, skin * C(214, 140, 128), lips); line = edge(y - mouth[1] - .0005 + ax * .07, .0022) * (ax < .033) * (z > .12) * face; skin = mix(skin, C(74, 30, 24), line * .85)
    jaw = face * ss(-.045, -.085, fy + .5 * np.maximum(ax - .045, 0) * -1) * ss(1.58, 1.62, y); jaw = np.clip(jaw, 0, 1) * (1 - lips); skin = mix(skin, skin * C(168, 158, 156), jaw * (.32 + .2 * n2))
    er = np.hypot(fx / .0235, (fy) / .0145); skin = mix(skin, skin * C(150, 104, 92), (1 - ss(.9, 1.9, er)) * face * .8); skin = mix(skin, C(38, 20, 16), (1 - ss(.78, 1.02, er)) * face * (fy > -.006) * .9)
    skin = mix(skin, skin * C(120, 84, 70), np.exp(-((fx + .002) ** 2 / .0012 + (fy - .024) ** 2 / .00005)) * face * .6)
    skin = skin * (.72 + .28 * np.maximum(ss(.15, .75, ao), head * .75))[..., None]
    out = skin
    if WHICH == 'bare':
        cloth = (y < 1.068) & (limb < .4) & (y > .712) & (pid == 0); b = (y > 1.018)
        fold = .5 + .5 * np.sin((ax * 60 + y * 38) + 3 * n1) * .35; c = ramp(form * .9 + .16 * (fold - .5), C(48, 28, 8), C(104, 68, 20), C(158, 112, 40), C(198, 152, 72))
        c = mix(c, C(52, 30, 12), np.maximum(edge(y - .730, .003), edge(y - .722, .012) * .25)); c = mix(c, C(56, 34, 12), edge(x, .0025) * (z > 0) * (y > .9) * .7)
        bc = ramp(form, C(30, 14, 10), C(74, 40, 26), C(120, 72, 46), C(160, 104, 70)); bc = mix(bc, C(24, 12, 8), np.maximum(edge(y - 1.018, .004), edge(y - 1.066, .004)))
        out = np.where(cloth[..., None], np.where(b[..., None], bc, c), out)
    else:
        def cloth(k, *cs): return ramp(form * k + .10 * (n1 - .5), *cs)
        RED = (C(62, 6, 6), C(128, 22, 10), C(172, 38, 18), C(204, 62, 32), C(230, 104, 66)); WHITE = (C(92, 72, 62), C(158, 138, 120), C(208, 194, 174), C(240, 230, 212), C(255, 250, 240)); MAROON = (C(40, 4, 10), C(86, 14, 22), C(132, 28, 34), C(176, 52, 52), C(214, 98, 84)); GOLD = (C(78, 40, 8), C(142, 90, 24), C(178, 122, 36), C(214, 164, 66), C(246, 210, 124)); STEEL = (C(40, 38, 40), C(96, 92, 92), C(156, 152, 148), C(214, 210, 202), C(255, 252, 244)); ORANGE = (C(88, 24, 8), C(156, 58, 24), C(192, 92, 50), C(216, 124, 76), C(240, 172, 122))
        dark = C(44, 8, 6); torso = (limb < .5) & (y > 1.03) & (head < .5)
        # (the tabard: a white panel, waisted, between two red bands)
        pw = np.interp(y, [1.08, 1.2, 1.32, 1.42, 1.5, 1.6], [.088, .108, .142, .150, .128, .085]); d = ax - pw; t = cloth(1.05, *WHITE); band = (d > 0) & (d < .038); t = np.where(band[..., None], cloth(1.0, *RED) * C(236, 210, 214), t); t = mix(t, dark, np.maximum(edge(d, .0028), edge(d - .038, .0028)) * .85)
        side_ = d > .045; t = np.where(side_[..., None], t * C(214, 204, 200), t); yoke = (y - 1.545 + ax * .10 - (.0 if True else 0)) ; yoke = np.where(z > .02, y - 1.492 - .9 * ax ** 1.5, y - 1.53); t = np.where((yoke > 0)[..., None], cloth(1.0, *RED), t); t = mix(t, dark, edge(yoke, .003) * .85); t = mix(t, C(240, 150, 100), edge(yoke - .008, .002) * .6)
        # (the flame, ours: drawn large, laid on his chest from the front)
        S_ = 1024; im = Image.new('L', (S_, S_), 0); D = ImageDraw.Draw(im)
        half = [(0, 1.08), (.07, .84), (.20, .60), (.25, .34), (.32, .30), (.44, .46), (.52, .76), (.66, .50), (.76, .20), (.76, -.10), (.62, -.36), (.36, -.54), (0, -.62)]
        def curve(q):
            q = np.array(q, float)
            for _ in range(2): q = np.concatenate([[q[0]], np.stack([q[:-1] * .8 + q[1:] * .2, q[:-1] * .2 + q[1:] * .8], 1).reshape(-1, 2), [q[-1]]])
            return q
        h = curve(half); pts = np.r_[h, h[::-1] * [-1, 1]]; D.polygon([(S_ / 2 + a * 380, S_ * .56 - b * 420) for a, b in pts], fill=255); m = np.asarray(im.resize((512, 512), 1), float) / 255
        u_, v_ = (x / .115) * 380 / S_ + .5, .56 - ((y - 1.335) / .115) * 420 / S_; ok = (z > .03) & (limb < .5) & (pid == 0); fl = np.where(ok, nd.map_coordinates(m, [np.clip(v_ * 512, 0, 511), np.clip(u_ * 512, 0, 511)], order=1), 0); fat = np.where(ok, nd.map_coordinates(nd.gaussian_filter(m, 7), [np.clip(v_ * 512, 0, 511), np.clip(u_ * 512, 0, 511)], order=1), 0)
        t = mix(t, dark, ss(.10, .5, fat) * .8 * (fl < .5)); t = mix(t, cloth(1.0, *RED) * C(255, 200, 190), fl)
        rump = cloth(1, *RED); out = np.where(torso[..., None], t, out)
        # (sleeves: red cloth, gathered; orange plates down the outside, scalloped, with steel studs)
        sl = (limb >= .5); gather = .5 + .5 * np.sin(tarm * 46 + 2.5 * n1); c = cloth(1.0, *RED); c = mix(c, c * .55, ss(.72, 1, gather) * ss(.45, .6, tarm) * .8)
        ua, ub = J['upperarm_l'], J['lowerarm_l']; ax_ = (ub - ua) / np.linalg.norm(ub - ua); outw = np.array([ax_[1] * -1, ax_[0], 0]); outw /= np.linalg.norm(outw); q = np.stack([ax, y, z], -1); rel = q - ua; o_ = (np.stack([np.abs(N[..., 0]) * np.sign(N[..., 0]) * np.sign(x), N[..., 1], N[..., 2]], -1)) @ outw; w_ = .16 - .16 * np.abs(np.sin((tarm * 3.1) * np.pi)) ; pl = (o_ > .42 + w_ * 1.5) & (tarm < .72) & (tarm > -.35)
        c = np.where(pl[..., None], cloth(1.0, *ORANGE), c); ln = np.maximum(edge(o_ - .42 - w_ * 1.5, .05) * (tarm < .74) * (tarm > -.35), edge(tarm - .72, .012) * (o_ > .42 + w_ * 1.5)); c = mix(c, dark, ln * .9)
        for tc in (-.02, .30, .60):
            g = rel - ax_ * (tc * np.linalg.norm(ub - ua)); r_ = np.hypot(g @ ax_, g @ np.cross(ax_, outw)) / .017; c = np.where(((r_ < 1) & (o_ > .4))[..., None], ramp(.35 + .6 * (1 - r_) + .2 * sky, *STEEL), c); c = mix(c, dark, edge(r_ - 1, .22) * (o_ > .4))
        g_ = (tfo > .52) | (hand > .5); gl = cloth(1.05, *MAROON); c = np.where(g_[..., None], gl, c); c = mix(c, C(26, 2, 6), edge(tfo - .52, .02) * (hand < .5)); out = np.where((sl & (pid == 0))[..., None], c, out)
        # (trousers: red leather over the hips and down the outside, a gold-piped seam across, mail inside it)
        tr = (y <= 1.055) & (limb < .5); a_ = np.arctan2(z, np.maximum(ax - .13, -.2) + .0); c = cloth(1.02, *RED) * C(255, 236, 214); front = z > J['thigh_l'][2] - .01
        cut = y - (.70 + (ax - .02) * 1.05 * -1 + .16 + .0); cut = y - (.90 - (ax - .035) * 1.25); mail = (cut < 0) & (y < .93)
        dg = 2 * np.pi / .034; l1 = np.abs(((ax + y) / .030) % 1 - .5) * 2; l2 = np.abs(((ax - y) / .030) % 1 - .5) * 2; sd = np.abs(N[..., 0]) > .75; l1 = np.where(sd, np.abs(((z + y) / .030) % 1 - .5) * 2, l1); l2 = np.where(sd, np.abs(((z - y) / .030) % 1 - .5) * 2, l2); wire = np.maximum(ss(.62, .82, l1), ss(.62, .82, l2)); mm = mix(C(24, 22, 20), ramp(form * 1.0, C(40, 38, 34), C(98, 94, 84), C(150, 146, 132), C(206, 202, 186)), wire)
        c = np.where(mail[..., None], mm, c); c = mix(c, C(20, 4, 2), edge(cut + .004, .010)); c = mix(c, ramp(form + .15, *GOLD) * C(255, 200, 160), edge(cut - .014, .008)); c = mix(c, C(50, 8, 4), edge(cut - .026, .005) * .9); c = mix(c, C(70, 14, 6), edge(cut - .06, .006) * .5); c = mix(c, C(60, 10, 6), edge(x, .003) * .8 * (y < 1.0))
        out = np.where((tr & (pid == 0))[..., None], c, out)
        # (boots)
        ROSE = (C(56, 4, 10), C(116, 14, 24), C(168, 34, 42), C(214, 74, 76), C(248, 146, 132)); bt = (y < .47) & (thigh < .6) & (limb < .5); c = cloth(1.06, *ROSE); by = y - .225 ; gb = np.abs(by) < .024; c = np.where(gb[..., None], cloth(1.05, *GOLD), c); c = mix(c, C(40, 4, 8), np.maximum(edge(by - .024, .004), edge(by + .024, .004)) * .9); c = mix(c, C(40, 4, 8), edge(y - .135 - .02 * (z > .04), .004) * .7); sole = y < .022; c = np.where(sole[..., None], c * .45, c); out = np.where((bt & (pid == 0))[..., None], c, out)
        # ---- What's modelled ----
        c = cloth(1.1, *MAROON); pat = (np.abs(((pu * 4) % 1) - .5) < .32); tv = pv * 6; rim = (tv < 1.35) | ((tv > 3.1)); c = np.where(rim[..., None], cloth(1.1, *GOLD), c); c = mix(c, C(36, 8, 6), np.maximum(edge(tv - 1.35, .14), edge(tv - 3.1, .14))); c = np.where((tv > 4.6)[..., None], c * .45, c); st = np.abs(((pu * 4) % 1) - .0); st = np.minimum(st, 1 - st); c = np.where(((st < .10) & ~rim)[..., None], cloth(1.15, *GOLD), c); out = np.where((pid == 1)[..., None], c, out)
        c = cloth(1.08, *ROSE); tv = pv * 8; hem = (tv > 5.3); c = np.where(hem[..., None], cloth(1.2, *ROSE) * C(255, 236, 230), c); c = mix(c, C(48, 4, 10), np.maximum(edge(tv - 5.25, .12), edge(tv - 2.8, .18)) * .9); c = mix(c, C(80, 8, 16), edge(((pu + .0) % .5) - .25, .008) * .5); c = np.where((tv > 6.6)[..., None], c * .42, c); out = np.where((pid == 2)[..., None], c, out)
        c = cloth(1.1, *RED) * C(210, 160, 160); tv = pv * 5; c = np.where(((tv < 1.4) | (tv > 3.6))[..., None], cloth(1.1, *MAROON) * .8, c); c = mix(c, C(30, 4, 4), np.maximum(edge(tv - 1.4, .12), edge(tv - 3.6, .12))); out = np.where((pid == 3)[..., None], c, out)
        c = cloth(1.15, *ORANGE); tv = pv * 4; c = np.where((tv < 1.9)[..., None], cloth(1.15, *GOLD), c); c = mix(c, C(70, 20, 6), edge(tv - 2.05, .12)); sh = cloth(1.06, *ROSE); sh = np.where((y < .02)[..., None], sh * .4, sh); sh = mix(sh, C(40, 4, 8), np.maximum(edge(y - .021, .004), edge(pv - .66, .012) * (y > .02)) * .85); out = np.where((pid == 9)[..., None], sh, out)
        out = np.where((pid == 4)[..., None], c, out)
        out = np.where((pid == 5)[..., None], ramp(form * 1.25 + .1, *STEEL), out)
    HAIR = (C(6, 5, 6), C(16, 12, 13), C(30, 23, 22), C(56, 43, 38), C(104, 84, 72)); dh = p - Z['HC']; f1 = np.arctan2(dh[..., 0], np.maximum(dh[..., 1], -.02) + .02); f2 = np.arctan2(dh[..., 0], -dh[..., 2]); bk = ss(.02, -.07, dh[..., 2]); strand = (.5 + .5 * np.sin(f1 * 46 + 3 * n1)) * (1 - bk) + (.5 + .5 * np.sin(f2 * 40 + 3 * n1)) * bk; h_ = ramp(form * .95 + .10 * (strand - .5) , *HAIR); out = np.where(((pid == 6) | (pid == 7))[..., None], h_, out); out = np.where((pid == 8)[..., None], ramp(form * .7, *HAIR), out)
    # ---- Eyes: on the figure's own eyeballs ----
    X_, Y_ = np.meshgrid((np.arange(Wd) + .5) / Wd / .5, (np.arange(H) + .5) / H); e = (X_ > eu[0] - .003) & (X_ < eu[2] + .003) & (Y_ > eu[1] - .003) & (Y_ < eu[3] + .003) & (X_ < 1)
    r_ = np.hypot(ax - eye[0] + .0006, y - eye[1] - .0005); ey = mix(C(226, 214, 200), C(150, 120, 108), ss(.004, .015, r_) * .6 + ss(.001, .009, y - eye[1]) * .6); ey = np.where((r_ < .0072)[..., None], ramp((r_ / .0072) * .3 + .5 - (y - eye[1]) * 40, C(10, 30, 56), C(36, 86, 126), C(84, 146, 184)), ey); ey = mix(ey, C(12, 14, 22), edge(r_ - .0074, .0016) * .9); ey = np.where((r_ < .0036)[..., None], C(6, 6, 8), ey); ey = np.where((np.hypot(ax - eye[0] - .002, y - eye[1] - .003) < .0016)[..., None], C(255, 255, 255), ey); out = np.where(e[..., None], ey, out)
    # (clear texels take their neighbour's colour, so nothing bleeds in at a seam)
    bare_ = (np.abs(B['pos']).sum(2) == 0); i = nd.distance_transform_edt(bare_, return_distances=False, return_indices=True); out = np.clip(out[tuple(i)], 0, 1) ** 1.16 * .92
    im = Image.fromarray((np.clip(out, 0, 1)[::-1] * 255).astype(np.uint8)); im.save(f'{OUT}/{WHICH}.png'); print('painted', im.size)
if __name__ == '__main__': main(sys.argv[1], sys.argv[2])
