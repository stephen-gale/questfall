import { afterEach, expect, it, vi } from 'vitest';
import { b64, getFile, putFile } from './github';

/** GitHub as it answers for one file on the saves branch, which isn't there at first. */
function github() {
  const it = { branch: false, text: null as string | null, n: 0 };
  vi.stubGlobal('fetch', async (url: string, init: RequestInit = {}) => {
    const path = url.replace('https://api.github.com/repos/stephen-gale/questfall', ''), say = (o: unknown, status = 200) => new Response(JSON.stringify(o), { status });
    if (path === '/git/ref/heads/main') return say({ object: { sha: 'main' } });
    if (path === '/git/refs') { it.branch = true; return say({}, 201); }
    if (path.startsWith('/git/blobs/')) return new Response(it.text);
    if (init.method === 'PUT') {
      const { content, sha } = JSON.parse(init.body as string) as { content: string; sha?: string };
      if (!it.branch) return say({}, 404);
      if (it.text !== null && sha !== `s${it.n}`) return say({}, 409);
      it.text = new TextDecoder().decode(Uint8Array.from(atob(content), c => c.charCodeAt(0))); it.n++;
      return say({ content: { sha: `s${it.n}` } });
    }
    if (it.text === null) return say({}, 404);
    const big = it.text.length > 1e6;
    return say({ content: big ? '' : b64(it.text), encoding: big ? 'none' : 'base64', sha: `s${it.n}` });
  });
  return it;
}
afterEach(() => vi.unstubAllGlobals());

it('makes the saves branch the first time, and a save comes back as it went, however big', async () => {
  const hub = github();
  for (const text of ['{"name":"Brànn"}', JSON.stringify({ run: 'é'.repeat(1_200_000) })]) {
    await putFile('t', 'progress.json', text, 'Save');
    expect((await getFile('t', 'progress.json'))!.text === text).toBe(true);
  }
  expect(hub.branch).toBe(true);
}, 120000);
