// Mobs, bosses and townsfolk who wear one of WoW's own hairstyles or beards, as the players choose theirs (Steve 2026-12-29, of the lords of
// Wailing Caverns: "The facial hair still looks off here"): what each has in his own picture, by the players' names for it (hairStyles.ts,
// facialStyles.ts), in place of whatever he was modelled with. One whose beard is none of those has a row in `BEARDS` (beards.ts) instead.
import * as THREE from 'three';
import { hairMap, hairOf, locks, onHeadOnly, shave } from './beards';
import { browOn, coloursAt, headOf, onHead, partsOf, toHead } from './faces';
import { facialMade } from './facial';
import { FACIAL } from './facialStyles';
import { made, scalp, skullOf, underScalp, type Made, type Skull } from './hairdo';
import { HAIRSTYLES } from './hairStyles';

/** `who`: whose styles (`nightelf_m`); `hair` and `face`: which (left out: as modelled); `colour`: his hair's, if not that of the hair he was modelled with
 *  (a bald man's has to be said); `worn`: he has something on his head besides, a band or a gem, that stays if it's no wider than this (one that went round his thick hair would hang in the air);
 *  `plaits`: he was modelled with plaits or a great beard hung down his breast, which go. */
export interface Barbered { who: string; hair?: string; face?: string; colour?: number; worn?: number; plaits?: boolean }
export const BARBERED: Record<string, Barbered> = {
  pythas: { who: 'nightelf_m', hair: 'Chonmage Braids', face: 'Chops' }, cobrahn: { who: 'nightelf_m', hair: 'Tail', face: 'Mustachioed' }, serpentis: { who: 'nightelf_m', hair: 'Windswept', face: 'Chops', colour: 0x18b48c },
  silverlaine: { who: 'human_m', hair: 'Monk', face: 'Duelist', colour: 0xb4aca4 }, springvale: { who: 'human_m', hair: 'Prince', face: 'Bearded' }, eadric: { who: 'human_m', hair: 'Peasant', face: 'Mustachioed', colour: 0x9a968e }, spellscribe: { who: 'human_m', hair: 'Monk', face: 'Bearded', colour: 0x4a3428 }, galford: { who: 'human_m', hair: 'Scholar', face: 'Colonel', colour: 0x5e3c22 }, loksey: { who: 'human_m', hair: 'Scholar', face: 'Mustachioed', colour: 0x6a3c1c }, willey: { who: 'human_m', hair: 'Scholar', face: 'Mustachioed', colour: 0x3a2820 }, naxcult: { who: 'human_m', hair: 'Scholar', face: 'Van Dyke', colour: 0xd8702a }, doane: { who: 'human_m', hair: 'Bald', face: 'Bearded', colour: 0x8a4e24 }, forgottenpeasant: { who: 'human_m', hair: 'Peasant', face: 'Mustachioed' }, skarloc: { who: 'human_m', hair: 'Scholar', face: 'Bearded' }, caliph: { who: 'human_m', hair: 'Loose', face: 'Bearded' }, shadearan: { who: 'human_m', hair: 'Barbarian', face: 'Van Dyke' }, azshir: { who: 'human_m', hair: 'Samson', face: 'Colonel' }, forresten: { who: 'human_m', hair: 'Barbarian', face: 'Van Dyke', plaits: true }, tirisfalfarmer: { who: 'human_m', hair: 'Prince', face: 'Goatee' }, deserter: { who: 'human_m', hair: 'Loose', face: 'Bearded', colour: 0x5a4632 }, dalaranworker: { who: 'human_m', hair: 'Peasant', face: 'Van Dyke' }, deathsworn: { who: 'human_m', hair: 'Samson', face: 'Bearded', colour: 0x5a3a24 }, lorgusjett: { who: 'human_m', hair: 'Samson', face: 'Wizard' }, alexei: { who: 'human_m', hair: 'Loose', face: 'Bearded' }, folk_shaw_human: { who: 'human_m', hair: 'Swept', face: 'Chops' }, folk_topper_human: { who: 'human_m', hair: 'Loose', face: 'Bearded' }, folk_trias_human: { who: 'human_m', hair: 'Slicked', face: 'Van Dyke' }, folk_rhonin_human: { who: 'human_m', hair: 'Slicked', face: 'Goatee' }, minerjohnson: { who: 'human_m', face: 'Colonel' },
  galgann: { who: 'dwarf_m', hair: 'Receding', face: 'Double-Braided', colour: 0xb83c1a }, deepfury: { who: 'dwarf_m', hair: 'Chonmage', face: 'Pointed' }, grebmar: { who: 'dwarf_m', hair: 'Chonmage', face: 'Full' }, stilgiss: { who: 'dwarf_m', face: 'Groomed', colour: 0xd8b878 }, fineous: { who: 'dwarf_m', hair: 'Swept', face: 'Short' }, angerforge: { who: 'dwarf_m', hair: 'Chonmage', face: 'Double-Braided' }, argelmach: { who: 'dwarf_m', hair: 'Swept', face: 'Full', colour: 0xc0bcc0, worn: 0.42 }, hurley: { who: 'dwarf_m', hair: 'Long', face: 'Pointed' }, bruegal: { who: 'dwarf_m', hair: 'Bald', face: 'Braided Mustache', colour: 0x23234e }, folk_rohan_dwarf: { who: 'dwarf_m', hair: 'Chonmage', face: 'Braided', colour: 0x8f8d9a, plaits: true }, folk_magni_dwarf: { who: 'dwarf_m', hair: 'Long', face: 'Braided', colour: 0xe08a34, worn: 0.37, plaits: true }, doomrel: { who: 'dwarf_m', hair: 'Bald', face: 'Full', worn: 0.37 }, guarddwarf: { who: 'dwarf_m', face: 'Full', colour: 0xc8642a },
  mokra: { who: 'orc_m', hair: 'Topknot', face: 'Cropped Beard' }, jergosh: { who: 'orc_m', hair: 'Topknot', face: 'Thin Braid' }, kelris: { who: 'orc_m', hair: 'Braided', face: 'Clean', colour: 0x3c2466 }, vorpil: { who: 'orc_m', hair: 'Bald', face: 'Thick Braid' }, folk_eitrigg_orc: { who: 'orc_m', hair: 'Topknot', face: 'Thick Braid' }, folk_neeru_orc: { who: 'orc_m', hair: 'Mohawk', face: 'Wild Beard', colour: 0x6e2e1c }, folk_runthak_orc: { who: 'orc_m', hair: 'Topknot', face: 'Cropped Beard' },
  cursedpaladin: { who: 'human_m', face: 'Mustachioed', colour: 0x281c16 }, cursedjusticar: { who: 'human_m', hair: 'Spikes', face: 'Van Dyke', colour: 0x1e1a1e }, condemnedmonk: { who: 'human_m', face: 'Van Dyke', colour: 0xce801e }, condemnedcleric: { who: 'human_m', face: 'Van Dyke', colour: 0xc4761a }, condemnedacolyte: { who: 'human_m', hair: 'Prince', face: 'Van Dyke', colour: 0xe0a028, worn: 0.9 }, writhingmage: { who: 'human_f', hair: 'Loose', colour: 0x703a1e, worn: 0.9 },
  corpseman: { who: 'human_m', hair: 'Prince', face: 'Mustachioed', colour: 0xa6803a }, corpsewoman: { who: 'human_f', hair: 'Straight', colour: 0x1e1c22 },
  servitor: { who: 'human_m', face: 'Van Dyke', colour: 0x5a3826 }, guardsman: { who: 'human_m', hair: 'Peasant', face: 'Mustachioed', colour: 0x77767a }, spectralcoat: { who: 'human_m', hair: 'Prince', face: 'Bearded', colour: 0xb45a22 }, spectralgent: { who: 'human_m', hair: 'Prince', face: 'Clean', colour: 0x8a7462 },
  ghostlycharcoal: { who: 'human_m', hair: 'Peasant', face: 'Duelist', colour: 0x5c3c1e }, ghostlyorange: { who: 'human_m', hair: 'Prince', face: 'Mustachioed', colour: 0x74302a }, residentspiky: { who: 'human_m', hair: 'Spikes', face: 'Chops', colour: 0x9a4a26 }, residentlong: { who: 'human_m', hair: 'Prince', face: 'Duelist', colour: 0x24242a },
  servitress: { who: 'human_f', hair: 'Bangs', colour: 0x6a2c30 }, spectralblouse: { who: 'human_f', hair: 'Bangs', colour: 0xb2401c }, spectralblond: { who: 'human_f', hair: 'Rushed', colour: 0xb89850 }, ghostlyblack: { who: 'human_f', hair: 'Straight', colour: 0x26262c }, ghostlyindigo: { who: 'human_f', hair: 'Loose', colour: 0x74322a },
  residentauburn: { who: 'human_f', hair: 'Bangs', colour: 0x5e2832 }, residentdark: { who: 'human_f', hair: 'Tomboy', colour: 0x2a2628 },
  folk_mordent_nightelf: { who: 'nightelf_m', hair: 'Mane', face: 'Bearded' }, kalendris: { who: 'nightelf_m', hair: 'Windswept', face: 'Clean' },
};

/** Give one his own, as he loads: before his parts are joined. */
export async function barbered(k: string, body: THREE.Object3D) {
  const b = BARBERED[k]; if (!b) return;
  const img = await locks().catch(() => null), face = body.getObjectByName('Face') as THREE.SkinnedMesh | undefined; if (!img || !face) return;
  const [race, sex] = b.who.split('_'), woman = sex === 'f', skins: THREE.SkinnedMesh[] = []; body.traverse(o => { const m = o as THREE.SkinnedMesh; if (m.isSkinnedMesh && m !== face && headOf(m) >= 0) skins.push(m); });
  const main = skins.find(m => m.material === face.userData.on) ?? skins[0]; if (!main) return;
  let his: { colour: THREE.Color; at: number[] } | undefined; const map = (main.material as THREE.MeshStandardMaterial).map;
  if (b.face !== undefined) for (const m of skins) his = shave(m, true, /^(orc|troll)$/.test(race)) ?? his;
  const skinAt = (face.material as THREE.Material).userData.face.at as number[], skin = hairOf(map, skinAt) ?? new THREE.Color(0xc89878);
  if (b.hair !== undefined) { const was = shorn(main, skin, /^(orc|troll|tauren)$/.test(race) ? undefined : skullOf(race, woman), b); if (was) his = was; }
  const colour = b.colour === undefined ? his?.colour ?? new THREE.Color(0x4a3020) : new THREE.Color(b.colour), at = b.colour === undefined ? his?.at : undefined;
  const lay = (g: THREE.BufferGeometry, mat: THREE.Material, name: string) => {
    const m = new THREE.SkinnedMesh(g, mat); m.name = name; m.bind(main.skeleton, main.bindMatrix); m.position.copy(main.position); m.quaternion.copy(main.quaternion); m.scale.copy(main.scale); main.parent!.add(m);
  };
  if (!/^(draenei|tauren)$/.test(race)) (face.material as THREE.Material).userData.face.brow = colour.toArray(); // (his brows are his hair's colour: a grey man's aren't brown)
  const hair = new THREE.MeshStandardMaterial({ map: hairMap(img), color: colour, roughness: 0.9, side: THREE.DoubleSide }); hair.name = 'beard_mane'; if (at) hair.userData.beardAt = at; // (a coat brings its own: models.ts)
  const kit = new THREE.MeshStandardMaterial({ vertexColors: true, roughness: 0.8, side: THREE.DoubleSide }); kit.name = 'hair_ties';
  const put = (m: Made | undefined, name: string) => { if (!m?.index.length) return; const { locks: l, rest } = split(m); if (l.index.length) lay(run(onHead(main, 1, l.pos, l.uv, l.index), l.uv), hair, name); if (rest.index.length) lay(tinted(onHead(main, 1, rest.pos, rest.uv, rest.index), rest.colour), kit, `${name}_Ties`); };
  if (b.hair !== undefined) {
    const style = HAIRSTYLES[b.who][b.hair], skull = skullOf(race, woman);
    if (!/^(orc|troll|tauren)$/.test(race)) { const s = scalp(skull, face), bare = new THREE.MeshStandardMaterial({ color: skin, roughness: 0.9 }); bare.name = 'scalp_mane'; bare.userData.beardAt = skinAt; lay(onHead(main, 1, s.pos, s.uv, s.index), bare, 'Scalp'); }
    if (style) put(made(skull, style), 'Hairdo');
  }
  if (b.face !== undefined) put(facialMade(face, race, woman, FACIAL[b.who][b.face]), 'Beard');
  if (race === 'nightelf') for (const side of [1, -1]) { const g = browOn(main, (face.material as THREE.Material).userData.face.of, side, woman, false); if (!g) continue; const uv = g.getAttribute('uv'), on: number[] = []; for (let i = 0; i < uv.count; i++) on.push((uv.getX(i) - 0.13) * 4, (uv.getY(i) - 0.02) * 6); lay(run(g, on), hair, 'Brow'); }
}

/** The hair of his head taken off him: what's of its colour on the head, and plaits of it down his breast. Gives its colour. */
function shorn(m: THREE.SkinnedMesh, skin: THREE.Color, skull?: Skull, b?: Barbered): { colour: THREE.Color; at: number[] } | undefined {
  const g = m.geometry, x = g.getIndex(), p = g.getAttribute('position'), uv = g.getAttribute('uv'); if (!x || !uv) return;
  const by = toHead(m), held = onHeadOnly(m), at = Array.from({ length: p.count }, (_, i) => new THREE.Vector3().fromBufferAttribute(p, i).applyMatrix4(by)), map = (m.material as THREE.MeshStandardMaterial).map, n = x.count / 3;
  const uvs: number[] = []; for (let t = 0; t < n; t++) { const [a, b, c] = [0, 1, 2].map(k => x.getX(t * 3 + k)); uvs.push((uv.getX(a) + uv.getX(b) + uv.getX(c)) / 3, (uv.getY(a) + uv.getY(b) + uv.getY(c)) / 3); }
  const seen = coloursAt(map, uvs), top: number[] = []; if (!seen.length) return;
  for (let t = 0; t < n; t++) if ([0, 1, 2].every(k => { const i = x.getX(t * 3 + k); return held(i) && at[i].y > 0.6 && Math.abs(at[i].x) < 0.4; })) top.push(uvs[t * 2], uvs[t * 2 + 1]);
  const colour = b?.colour === undefined ? hairOf(map, top) : new THREE.Color(b.colour); if (!colour) return;
  // (hair or skin: whichever its shade is nearer, light and dark apart)
  const pure = (r: number, g: number, b: number) => { const s = Math.max(1, r + g + b); return [r / s, g / s, b / s]; }, hue = (c: THREE.Color) => { const q = c.clone().convertLinearToSRGB(); return pure(q.r * 255, q.g * 255, q.b * 255); }, H = hue(colour), S = hue(skin), off = (a: number[], b: number[]) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]), all = !b?.worn, isHair = seen.map(([r, g, b]) => { const c = pure(r, g, b); return off(c, H) < off(c, S) && off(c, H) < 0.2; });
  const lit = skin.clone().convertLinearToSRGB(), light = (lit.r + lit.g + lit.b) * 255;
  const dark = (t: number) => seen[t][0] + seen[t][1] + seen[t][2] < 110, tusked = !!b && /^(orc|troll)_/.test(b.who), front = (i: number) => at[i].y < 0.25 && at[i].z > 0.1; // (his tusks stay)
  const isHis = (t: number) => { const [r, g, b] = seen[t], k = (r + g + b) / light; return k > 0.55 && k < 1.7 && off(pure(r, g, b), S) < 0.07; }; // (his skin and nothing else)
  const isSkin = (t: number) => { const c = pure(...seen[t] as [number, number, number]); return off(c, S) < off(c, H) && off(c, S) < 0.12; }, v = new THREE.Vector3();
  const gone = new Set<number>(), hung = new Set<number>(), high = new Set<number>(), /* (a topknot's own part, whatever its colour) */ box = new THREE.Box3(), part = new Map<number, number>(); [...partsOf(at, x)].forEach((l, j) => { for (const i of l) part.set(i, j); box.makeEmpty(); for (const i of l) box.expandByPoint(at[i]); if (l.length > 40 && box.max.y > 0 && box.max.y < 0.6 && box.min.y < -0.3 && Math.max(-box.min.x, box.max.x) < 0.6 && box.max.x - box.min.x < 0.35) gone.add(j); if (l.length > 20 && box.max.y > 0.55 && Math.max(-box.min.x, box.max.x) < 0.24 && (box.min.y > 0.36 || box.min.y > 0.1 && box.max.z < -0.1) || box.min.y > 0 && box.max.z < -0.25) high.add(j); if (b?.worn && box.min.y > 0 && Math.max(-box.min.x, box.max.x) > b.worn) hung.add(j); /* (a band that went round his thick hair) */ if (b?.plaits && l.length > 25 && box.min.z > 0.05 && box.max.y < 0.2 && box.max.y > -0.32 && Math.max(-box.min.x, box.max.x) < 0.22) hung.add(j); });
  if (!all) { const of = new Map<number, number[]>(); for (let t = 0; t < n; t++) { const c = of.get(part.get(x.getX(t * 3))!) ?? [0, 0]; c[0]++; if (isHair[t] || dark(t)) c[1]++; of.set(part.get(x.getX(t * 3))!, c); } for (let t = 0; t < n; t++) { const c = of.get(part.get(x.getX(t * 3))!)!; isHair[t] = c[1] > c[0] * 0.4; } } // (whole locks, or a whole band stays)
  const keep: number[] = []; for (let t = 0; t < n; t++) { const i = x.getX(t * 3); const on = [0, 1, 2].every(k => held(x.getX(t * 3 + k))); if (!(tusked && front(i)) && (hung.has(part.get(i)!) || all && high.has(part.get(i)!) || isHair[t] &&  (on || gone.has(part.get(i)!)) || all && on && (!isHis(t) || high.has(part.get(i)!)) || skull && on && isSkin(t) && [0, 1, 2].every(k => underScalp(skull, v.copy(at[x.getX(t * 3 + k)]))))) continue; keep.push(i, x.getX(t * 3 + 1), x.getX(t * 3 + 2)); }
  m.geometry = g.clone(); m.geometry.setIndex(keep); return { colour, at: top };
}

/** What's hair of a style, with where each corner is on the tile of locks (round a lock it's the same place twice over, so its seam is cut); and its ties. */
function split(m: Made) {
  const locks = { pos: [] as number[], uv: [] as number[], index: [] as number[] }, rest = { pos: [] as number[], uv: [] as number[], index: [] as number[], colour: [] as number[] }, as = new Map<string, number>(), dye = new Map<number, number>(), isHair = (i: number) => Math.floor(m.uv[i * 2] * 8) === 1 && Math.floor(m.uv[i * 2 + 1] * 4) === 0;
  for (const [a, b, c] of m.dyes) for (let i = a; i < b; i++) dye.set(i, c);
  const turn = (i: number) => Math.atan2(m.run[i * 4], m.run[i * 4 + 1]) / (Math.PI * 2), c = new THREE.Color();
  for (let t = 0; t < m.index.length; t += 3) {
    const tri = m.index.slice(t, t + 3), hair = tri.every(isHair), turns = tri.map(turn), most = Math.max(...turns);
    tri.forEach((i, k) => {
      const over = hair && most - turns[k] > 0.5 ? 1 : 0, key = `${hair}${i}${over}`, to = hair ? locks : rest; let j = as.get(key);
      if (j === undefined) { as.set(key, j = to.pos.length / 3); to.pos.push(m.pos[i * 3], m.pos[i * 3 + 1], m.pos[i * 3 + 2]); if (hair) to.uv.push((turns[k] + over) * m.run[i * 4 + 3], m.run[i * 4 + 2]); else { to.uv.push(0, 0); rest.colour.push(...c.set(dye.get(i) ?? TIE).toArray()); } }
      to.index.push(j);
    });
  }
  return { locks, rest };
}
const TIE = 0xb8b2a4;
const run = (g: THREE.BufferGeometry, uv: number[]) => { g.setAttribute('uv', new THREE.BufferAttribute(new Float32Array(uv), 2)); g.computeVertexNormals(); return g; };
const tinted = (g: THREE.BufferGeometry, colour: number[]) => { g.setAttribute('color', new THREE.BufferAttribute(new Float32Array(colour), 3)); return g; };
