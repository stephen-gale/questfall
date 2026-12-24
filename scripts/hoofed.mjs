// A draenei's boots end at the ankle, as WoW's do: what of a set's boots is hung on the foot is cut away, and the hoof
// (scripts/blender/race.py, draenei_after) stands bare under them. Used as the heroes and the tiers are built.
export const HOOFED = new Set(['draenei']);
export function bareHooves(doc, named = /_feet$/) {
  for (const n of doc.getRoot().listNodes()) {
    if (!n.getSkin() || !n.getMesh() || !named.test(n.getName())) continue;
    const foot = n.getSkin().listJoints().map(j => /^(foot|toes)\.?[lr]$/.test(j.getName()));
    for (const p of n.getMesh().listPrimitives()) {
      const js = p.getAttribute('JOINTS_0'), ws = p.getAttribute('WEIGHTS_0'), idx = p.getIndices(), all = idx.getArray(), j = [], w = [];
      const onFoot = i => { js.getElement(i, j); ws.getElement(i, w); return w.reduce((s, x, k) => s + (foot[j[k]] ? x : 0), 0) > 0.6; };
      const kept = []; for (let t = 0; t < all.length; t += 3) if (![0, 1, 2].every(k => onFoot(all[t + k]))) kept.push(all[t], all[t + 1], all[t + 2]);
      if (kept.length) idx.setArray(new all.constructor(kept)); else { p.dispose(); if (!n.getMesh().listPrimitives().length) { n.setMesh(null); break; } }
    }
  }
}
