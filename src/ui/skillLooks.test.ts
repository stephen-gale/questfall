import { expect, test } from 'vitest';
import { CLASS_ABILITIES } from '../engine/tuning';
import { looksOf } from './skillLooks';

// (Steve, 2026-12-24: every ability its own look.) A new one needs its line in LAND (or CAST) in skillLooks.ts, or its place here.
const ELSEWHERE = ['cleave', 'bladeflurry', 'sealcommand', 'swipe', 'marrowcleave', // (SkillLooks.sweep)
  'thunderclap', 'trap', 'nova', 'rainoffire']; // (view.ts and meteors.ts)
test('every ability of every class has its own look', () => {
  for (const [cls, ids] of Object.entries(CLASS_ABILITIES)) for (const id of ids) expect(looksOf(id) || ELSEWHERE.includes(id), `${cls}: ${id}`).toBe(true);
});
