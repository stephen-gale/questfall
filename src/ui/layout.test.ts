import { describe, expect, it } from 'vitest';
import { PROCS, procRow, ARC_IDS, ARCHER_ARC, ARCHER_POPUPS, CLUSTER, FAN, POPUPS, REACH, SLOTS, SLOT_SIZE, STRIKE, STYLE_BTN, fan, PAD, PAD_PHONE, EDGE, padArc, isTablet, ARROW_KEYS, ARROW_KEYS_TABLET, arrowSpots } from './layout';
import { ABILITY_IDS, ARCHER_IDS } from '../engine/tuning';

describe('tablet joystick', () => {
  it('its buttons sit round it in an arc, clear of it and of each other, on screen', () => {
    const arc = Object.values(padArc()), r = REACH(54);
    for (const b of arc) {
      expect(Math.hypot(b.x - PAD.x, b.y - PAD.y) - PAD.size / 2 - r).toBeGreaterThanOrEqual(8);
      expect(Math.min(b.x, b.y)).toBeGreaterThan(r);
    }
    for (let i = 1; i < arc.length; i++) expect(Math.hypot(arc[i].x - arc[i - 1].x, arc[i].y - arc[i - 1].y)).toBeGreaterThanOrEqual(2 * r + 8);
  });
  it('only on a tablet-sized screen', () => {
    expect(isTablet(393, 744)).toBe(false); expect(isTablet(744, 393)).toBe(false);
    expect(isTablet(800, 1280)).toBe(true); expect(isTablet(1280, 800)).toBe(true);
  });
});

describe('arrow keys', () => {
  it('sit clear of each other, of the style button and of the fullest fan (the cluster in the corner of Steve’s 393 px wide phone)', () => {
    for (const a of [ARROW_KEYS, ARROW_KEYS_TABLET]) {
      const s = arrowSpots(a), all = Object.entries(s), half = (k: string) => (k === 'autorun' ? 26 : k === 'hearth' || k === 'bagbtn' ? 27 : a.key / 2);
      for (const [i, [k, p]] of all.entries()) for (const [k2, q] of all.slice(i + 1)) expect(Math.max(Math.abs(p.x - q.x), Math.abs(p.y - q.y)) - half(k) - half(k2), `${k} ${k2}`).toBeGreaterThanOrEqual(2);
    }
    const s = arrowSpots(), right = Math.max(...Object.values(s).map(p => p.x)) + ARROW_KEYS.key / 2, top = Math.max(...Object.values(s).map(p => p.y)) + 27;
    const left = 393 - 300; // (the cluster's left edge, its positions measured from there)
    for (const p of Object.values(fan(ARC_IDS))) if (p.y - SLOT_SIZE / 2 < top) expect(left + p.x - REACH(SLOT_SIZE)).toBeGreaterThan(right + 8);
    expect(Math.hypot(left + STYLE_BTN.x - s.autorun.x, STYLE_BTN.y - s.autorun.y)).toBeGreaterThan(STYLE_BTN.size / 2 + 26);
  });
});

describe('button layout', () => {
  it('however many abilities you have, they fan out evenly round 135°, inside the cluster, clear of each other', () => {
    for (const ids of [ARC_IDS, ARCHER_ARC]) for (let n = 1; n <= ids.length; n++) {
      const pos = Object.values(fan(ids.slice(0, n)));
      const angles = pos.map(p => (Math.atan2(p.y - STRIKE.y, p.x - STRIKE.x) * 180 / Math.PI + 360) % 360);
      expect((Math.max(...angles) + Math.min(...angles)) / 2).toBeCloseTo(135, 0);
      for (const p of pos) { expect(p.x - SLOT_SIZE / 2).toBeGreaterThanOrEqual(0); expect(p.y + SLOT_SIZE / 2).toBeLessThanOrEqual(CLUSTER.h); }
      for (const p of pos) expect(Math.hypot(p.x - STRIKE.x, p.y - STRIKE.y)).toBeLessThanOrEqual(REACH(STRIKE.size) + REACH(SLOT_SIZE) + FAN.gap + 1); // (hugging Charge)
      for (let i = 1; i < pos.length; i++) expect(Math.hypot(pos[i].x - pos[i - 1].x, pos[i].y - pos[i - 1].y)).toBeGreaterThan(REACH(SLOT_SIZE) * 2 + 6); // (rims a clear gap apart)
    }
  });

  it('every ability has a slot in the cluster, or pops up under the warrior', () => {
    expect(Object.keys(SLOTS).sort()).toEqual([...ARC_IDS].sort());
    expect([...ARC_IDS, ...POPUPS, 'charge'].sort()).toEqual([...ABILITY_IDS].sort()); // (Charge: the big button)
    expect([...ARCHER_ARC, ...ARCHER_POPUPS, 'concussive'].sort()).toEqual([...ARCHER_IDS].sort()); // (the Archer's: Concussive Shot)
  });

  it('every button fits in the cluster and clears Strike and every other by 8 px, all at least 44 px', () => {
    const all = [...Object.values(SLOTS).map(p => ({ ...p, r: SLOT_SIZE / 2 })), { ...STYLE_BTN, r: STYLE_BTN.size / 2 }];
    all.forEach((p, i) => {
      expect(p.x - p.r).toBeGreaterThanOrEqual(0);
      expect(p.x + p.r).toBeLessThanOrEqual(CLUSTER.w);
      expect(p.y - p.r).toBeGreaterThanOrEqual(0);
      expect(p.y + p.r).toBeLessThanOrEqual(CLUSTER.h);
      expect(p.r * 2).toBeGreaterThanOrEqual(44);
      expect(Math.hypot(p.x - STRIKE.x, p.y - STRIKE.y)).toBeGreaterThanOrEqual(REACH(STRIKE.size) + REACH(p.r * 2));
      for (const q of all.slice(i + 1)) expect(Math.hypot(p.x - q.x, p.y - q.y)).toBeGreaterThanOrEqual(p.r + q.r + 8);
    });
  });
});

describe('the padding round the screen', () => {
  it('the joystick, the arrow keys and the full fan all start at it', () => {
    for (const p of [PAD, PAD_PHONE]) { expect(p.x - p.size / 2 - EDGE.rim).toBe(EDGE.pad); expect(p.y - p.size / 2 - EDGE.rim).toBe(EDGE.floor); }
    for (const a of [ARROW_KEYS, ARROW_KEYS_TABLET]) { expect(a.x - EDGE.rim).toBe(EDGE.pad); expect(a.y - EDGE.rim).toBe(EDGE.floor); }
    const all = Object.values(SLOTS), rim = SLOT_SIZE / 2 + EDGE.rim; // (the cluster's box is 5 px outside the padding, 7 px under the floor: #buttons)
    expect(CLUSTER.w - Math.max(...all.map(p => p.x)) - rim).toBe(5);
    expect(Math.min(...all.map(p => p.y)) - rim).toBe(7);
  });
});

describe('the pop-ups', () => {
  it('fit between his frame and his target\'s, big enough to tap', () => {
    for (const w of [360, 393, 412, 450, 571]) {
      const { size, across } = procRow(w), wide = across * size + (across - 1) * PROCS.gap + 2 * PROCS.rim;
      expect(size).toBeGreaterThanOrEqual(44);
      expect(wide).toBeLessThanOrEqual(w - 2 * PROCS.frame);
    }
    expect(procRow(393).across).toBe(2);
  });
});
