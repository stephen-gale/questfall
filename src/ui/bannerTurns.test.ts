import { describe, expect, it } from 'vitest';
import { BannerTurns, type BannerKind } from './bannerTurns';

/** A clock of our own, and what the banner said when. */
function stand() {
  let t = 0, busy = false; const due: { at: number; f: () => void }[] = [], said: [number, string][] = [];
  const b = new BannerTurns(() => busy, () => t, (f, ms) => { const j = { at: t + ms, f }; due.push(j); return j; }, j => { const i = due.indexOf(j as never); if (i >= 0) due.splice(i, 1); });
  const to = (end: number) => { for (;;) { due.sort((x, y) => x.at - y.at); if (!due.length || due[0].at > end) break; const j = due.shift()!; t = j.at; j.f(); } t = end; };
  return { b, said, to, busy: (on: boolean) => { busy = on; }, say: (kind: BannerKind, what: string) => b.say(kind, () => said.push([t, what])) };
}

describe('whose turn the banner is', () => {
  it('shows the place found, then the achievement it earned, whichever is said first', () => {
    for (const order of [['achieve', 'plain'], ['plain', 'achieve']] as const) {
      const s = stand(); for (const k of order) s.say(k, k); s.to(20000);
      expect(s.said.map(x => x[1])).toEqual(['plain', 'achieve']);
      expect(s.said[1][0]).toBeGreaterThanOrEqual(1800);
    }
  });
  it('never puts a line over an achievement, a standing or a level till it has been read', () => {
    for (const [kind, ms] of [['achieve', 5200], ['standing', 3000], ['level', 3800]] as const) {
      const s = stand(); s.say(kind, kind); s.to(kind === 'standing' ? 4300 : 100); const at = s.said[0][0];
      s.say('plain', 'later'); s.to(20000);
      expect(s.said.map(x => x[1])).toEqual([kind, 'later']); expect(s.said[1][0] - at).toBeGreaterThanOrEqual(ms);
    }
  });
  it('says a rare elite or a villain is near though a place is discovered in the same breath', () => {
    for (const order of [['near', 'plain'], ['plain', 'near']] as const) {
      const s = stand(); for (const k of order) s.say(k, k); s.to(20000);
      expect(s.said.map(x => x[1])).toEqual([...order]); expect(s.said[1][0]).toBeGreaterThanOrEqual(1800);
    }
  });
  it('lets a level cut in at once, and an achievement it cut off comes again', () => {
    const s = stand(); s.say('achieve', 'ach'); s.to(500); s.say('level', '20'); expect(s.said[1]).toEqual([500, '20']);
    s.to(20000); expect(s.said.map(x => x[1])).toEqual(['ach', '20', 'ach']);
  });
  it('gives a newer line the place of an older one at once', () => {
    const s = stand(); s.say('plain', 'a'); s.to(200); s.say('plain', 'b'); expect(s.said).toEqual([[0, 'a'], [200, 'b']]);
  });
  it('waits while a card or screen is up, and shows several one after another', () => {
    const s = stand(); s.busy(true); s.say('achieve', '1'); s.say('achieve', '2'); s.to(5000); expect(s.said).toEqual([]);
    s.busy(false); s.to(20000); expect(s.said.map(x => x[1])).toEqual(['1', '2']); expect(s.said[1][0] - s.said[0][0]).toBeGreaterThanOrEqual(5200);
  });
  it('says nothing more once cleared', () => { const s = stand(); s.say('achieve', '1'); s.b.clear(); s.to(20000); expect(s.said).toEqual([]); });
});
