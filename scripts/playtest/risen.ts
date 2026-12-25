import { Play, QUESTS, SIDE, STYLES, TICK, gear } from './lib';
import { newGame } from '../../src/engine/sim';
import { zoneSeed } from '../../src/engine/world';
import { seedFor } from '../../src/engine/sides';
import { WAKING, risenGear } from '../../src/engine/risen';
import { kitOf, type ClassId } from '../../src/engine/loot';
import { appendFileSync } from 'fs';
// The Death Knight's opening (risen.ts), its three quests played as they come, no talents spent. CL= the same with other classes, for a yardstick (in greens of the level), SEED=, OUT=.
const E = process.env;
for (const cls of (E.CL ?? 'dreadknight').split(',') as ClassId[]) {
  const seed = +(E.SEED ?? 3), style = STYLES[cls]?.includes('two') ? 'two' : 'shield';
  const P = new Play(newGame(seed, zoneSeed(seedFor(7, SIDE), 'town'), { bounty: true, risen: true, cls, level: WAKING.level, xp: 0, style: style as any, kit: cls === 'dreadknight' ? kitOf(risenGear(), cls, WAKING.level) : gear(cls, WAKING.level, style, 'green') }));
  const quests: string[] = [];
  while (P.s.risen !== undefined) {
    const at = P.s.risen, q = QUESTS.find(q => q.id === WAKING.quests[at])!, a = P.ticks, k = P.kills, d = P.deaths;
    const ok = P.play(900, () => P.s.risen !== at, undefined, e => (q.from as string[]).includes(e.type));
    quests.push(`${q.id} ${((P.ticks - a) * TICK / 60).toFixed(1)} min, ${P.kills - k} kills, ${P.deaths - d} deaths${ok ? '' : ', NEVER DONE'}`);
    if (!ok) break;
  }
  appendFileSync(E.OUT ?? '/tmp/risen.jsonl', JSON.stringify({ cls, seed, level: P.s.level, quests, next: P.s.givers.map(g => g.quest), killers: P.killers, notes: P.notes }) + '\n');
}
