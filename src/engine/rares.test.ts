import { describe, expect, it } from 'vitest';
import mechanics from '../../docs/mechanics.md?raw';
import { RARE_FORMS, RARE_IDS, type RareForm, rareForm } from './rares';
import { ENEMIES, isBoss } from './tuning';

describe("rare elites' own forms", () => {
  it.each(RARE_IDS)('%s: of ordinary mobs, each in one form only, and in the guide', id => {
    const f = RARE_FORMS[id] as RareForm;
    for (const t of f.of) { expect(ENEMIES[t]).toBeDefined(); expect(isBoss(t)).toBe(false); expect(rareForm(t)).toBe(id); }
    expect(mechanics).toContain(`| \`${id}\` | ${f.of.join(', ')} | ${f.names.join(', ')} | ${f.moves.map(m => m.name).join(', ')} |`);
  });
});
