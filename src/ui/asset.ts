import HASHES, { ELSEWHERE } from 'virtual:asset-hashes';

/** A file in public/ by its path there (`models/knight.glb`), with its contents' hash on the end (`?v=…`, from the
 *  build: vite.config.ts) so the service worker keeps it cached until it changes, and never serves an old copy after a
 *  deploy (public/sw.js). Armour is mostly on a site of its own beside this one (`ELSEWHERE`, vite.config.ts). */
export const asset = (path: string) => {
  const h = HASHES[path];
  return `${ELSEWHERE.has(path) ? '../questfall-armour/' : import.meta.env.BASE_URL}${path}${h ? `?v=${h}` : ''}`;
};
