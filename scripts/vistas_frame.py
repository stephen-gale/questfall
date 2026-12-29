"""How a loading screen's picture is framed (Steve 2026-12-29, of Stormwind's: "mostly sky with the statues looking small"): from
how far off everything is, the sight's top and foot are found, and the camera closes in and tilts until it fills the picture.
    python3 scripts/vistas_frame.py <id>-far.png      prints [lens, tilt] (degrees; the lens the picture was taken with is 44)"""
import json
import sys
import numpy as np
from PIL import Image

LENS = 44
TOP, FOOT = .17, .75    # where the sight's top and foot should come, down the picture
WIDEST = .80            # how much of the picture's width it may take (a phone shows about .81 of it at once, and it drifts)
CLOSEST = 24            # no longer a lens than this


def frame(path):
    far = (np.asarray(Image.open(path).convert('L'), np.float32) / 255) ** 2 * 80
    h, w = far.shape
    mid = far[int(h * .4):int(h * .64), int(w * .3):int(w * .7)]
    mid = mid[mid < 60]
    if mid.size < 200:
        return LENS, 0
    at = float(np.percentile(mid, 22))
    sight = (far > at * .8) & (far < at * 1.5 + 2)
    foot = np.flatnonzero((far[:, int(w * .35):int(w * .65)] < at * .92).mean(1) < .5).max() / h  # (nearer than it: the ground before it)
    rows = np.flatnonzero(sight[:, int(w * .2):int(w * .8)].mean(1) > .05)
    top = rows.min() / h
    foot = min(max(foot, top + .1), .95)
    cols = np.flatnonzero(sight[int(h * top):int(h * (top + (foot - top) * .8))].mean(0) > .25)
    wide = (cols.max() - cols.min()) / w if cols.size else .5
    k = min((FOOT - TOP) / (foot - top), max(1, WIDEST / max(wide, .1)), np.tan(np.radians(LENS / 2)) / np.tan(np.radians(CLOSEST / 2)))
    k = max(k, 1)
    half = np.tan(np.radians(LENS / 2))
    up = lambda y, k: np.degrees(np.arctan((.5 - y) * 2 * half / k))
    lens = float(np.degrees(np.arctan(half / k)) * 2)
    # (The middle of the sight goes to the middle of where it should be.)
    tilt = float(up((top + foot) / 2, 1) - up((TOP + FOOT) / 2, k))
    return round(lens, 1), round(tilt, 1)


if __name__ == '__main__':
    print(json.dumps(frame(sys.argv[1])))
