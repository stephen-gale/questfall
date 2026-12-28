// @ts-expect-error (vitest runs in Node; the project has no Node types)
import { existsSync } from 'node:fs';
import { describe, expect, it } from 'vitest';
import { BEARDS, STYLES } from './beards';

describe('beards', () => {
  it('are each worn by somebody in the game, in a style there is', () => {
    for (const [k, b] of Object.entries(BEARDS)) { expect(existsSync(`public/models/${k}.glb`), k).toBe(true); expect(STYLES[Array.isArray(b) ? b[0] : b], k).toBeDefined(); }
  });
});
