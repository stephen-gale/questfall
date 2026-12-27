// What mobs do when left alone (habits.ts): who does what is kept as names, so a slip in one would leave a kind standing still unsaid. How it looks: node scripts/habits.mjs.
import { expect, test } from 'vitest';
import { ENEMIES, RESTS, type EnemyType } from '../engine/tuning';
import { HABITUAL, HABIT_IDS, bubbleAt, habitsOf, settles } from './habits';

test('every kind named is one of ours, and every habit is somebody\'s', () => {
  for (const t of HABITUAL) { expect(ENEMIES[t as EnemyType], t).toBeDefined(); expect(habitsOf(t as EnemyType).length, t).toBeGreaterThan(0); }
  const used = new Set(HABITUAL.flatMap(t => habitsOf(t as EnemyType))); expect(HABIT_IDS.filter(h => !used.has(h))).toEqual([]);
});
test('whoever the engine has keep still for a while has a way of resting', () => { expect([...RESTS.who].filter(t => !settles(t))).toEqual([]); });
test('the bubble grows, drifts round and is gone', () => {
  expect(bubbleAt(0.5, 4)).toBeNull(); expect(bubbleAt(1.6, 4)!.r).toBeLessThan(bubbleAt(3, 4)!.r); expect(bubbleAt(1.6, 4)!.z).toBeLessThan(0); expect(bubbleAt(4.5, 4)!.z).toBeGreaterThan(0); expect(bubbleAt(5, 4)).toBeNull();
});
