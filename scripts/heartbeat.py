#!/usr/bin/env python3
"""The heartbeat below a fifth of health: public/sounds/heartbeat.ogg (Steve 2027-01-02), a file by itself so the sprite needn't be built again.

Usage: python3 scripts/heartbeat.py SRC   (SRC: questfall-sound-src, or a folder holding its Airborne Sound heartbeat, GDC2018-Part1)

One lub-dub, its two beats set on the red edge's (`@keyframes beat`, style.css: 12% and 46% of 0.95 s). A heart is all below
120 Hz, which a phone's speaker can't play, so it's driven hard: its overtones, 200 to 900 Hz, are what's heard there."""
import glob, os, subprocess, sys
import numpy as np
SR, AT, GAP = 44100, 3.3, 0.38  # (the recording's own pair of beats)
LUB, DUB, LEN = 0.114, 0.437, 0.8
src = [f for f in glob.glob(os.path.join(sys.argv[1], '**', '*.ogg'), recursive=True) if 'Heartbeat,Sound Design' in f][0]
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', src, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
rate = GAP / (DUB - LUB)
x = x[int((AT - LUB * rate) * SR):][:int(LEN * rate * SR) + 2]
x = np.interp(np.arange(int(LEN * SR)) * rate, np.arange(len(x)), x)
def band(y, lo, hi):
    F, f = np.fft.rfft(y), np.fft.rfftfreq(len(y), 1 / SR)
    return np.fft.irfft(F * np.clip(np.log2(np.maximum(f, 1) / (lo / 2)), 0, 1) / (1 + (f / hi) ** 4), len(y))
env = np.convolve(np.abs(x), np.hanning(1764) / np.hanning(1764).sum(), 'same'); env /= env.max()
over = band(np.tanh(8 * x / np.abs(x).max() + 0.8), 180, 900) * env  # (off centre: even overtones too, so it's a thud, not a buzz)
y = 0.3 * x / np.abs(x).max() + 0.9 * over / np.abs(over).max()
k = int(0.01 * SR); y[:k] *= np.linspace(0, 1, k); k = int(0.12 * SR); y[-k:] *= np.linspace(1, 0, k) ** 2
y *= 0.89 / np.abs(y).max()
out = os.path.join(os.path.dirname(__file__), '..', 'public', 'sounds', 'heartbeat.ogg')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'libvorbis', '-q:a', '3', out], input=y.astype(np.float32).tobytes(), check=True)
