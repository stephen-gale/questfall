// Bundles walls.ts to run in node (the page's own list of asset names isn't needed there).
// (Nor is a page: what the view's files draw as they load goes nowhere.)
const STANDIN = `const nothing = new Proxy(function () {}, { get: (_, k) => (k === Symbol.toPrimitive ? () => 0 : k === Symbol.iterator ? undefined : nothing), set: () => true, apply: () => nothing, construct: () => nothing });
for (const k of ['document', 'window', 'localStorage', 'matchMedia', 'Image', 'ImageData', 'AudioContext']) if (!(k in globalThis)) globalThis[k] = nothing;`;
export default {
  input: 'scripts/playtest/walls.ts', platform: 'node', logLevel: 'silent', output: { file: '/tmp/playtest/walls.mjs', format: 'esm', banner: STANDIN },
  plugins: [{ name: 'no-hashes', resolveId: id => (id === 'virtual:asset-hashes' ? '\0hashes' : null), load: id => (id === '\0hashes' ? 'export default {}; export const ELSEWHERE = new Set()' : null) }],
};
