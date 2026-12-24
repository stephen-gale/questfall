// A body made with only a few clips given more from another model on the same rig, and a coat of its own:
//   node scripts/graft-clips.mjs <body.glb> <clips.glb> <out.glb> <clip,clip...> [atlas.png] [ghost]
// (The stables' Spectral Charger is the skeletal mount's body with the zhevra's clips: both are Quaternius's horse.)
import { NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { readFileSync } from 'node:fs';
import { save } from './pack.mjs';

const [body, from, out, clips, atlas, ghost] = process.argv.slice(2);
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS), a = await io.read(body), b = await io.read(from), root = a.getRoot(), buffer = root.listBuffers()[0];
const nodes = new Map(root.listNodes().map(n => [n.getName(), n]));
for (const src of b.getRoot().listAnimations().filter(x => clips.split(',').includes(x.getName()))) {
  root.listAnimations().find(x => x.getName() === src.getName())?.dispose();
  const to = a.createAnimation(src.getName()), copy = x => a.createAccessor().setType(x.getType()).setArray(x.getArray().slice()).setBuffer(buffer);
  for (const c of src.listChannels()) {
    const node = nodes.get(c.getTargetNode()?.getName()); if (!node) continue;
    const s = c.getSampler(), t = a.createAnimationSampler().setInput(copy(s.getInput())).setOutput(copy(s.getOutput())).setInterpolation(s.getInterpolation());
    to.addSampler(t).addChannel(a.createAnimationChannel().setTargetNode(node).setTargetPath(c.getTargetPath()).setSampler(t));
  }
}
if (atlas) for (const m of root.listMaterials()) m.getBaseColorTexture()?.setImage(readFileSync(atlas)).setMimeType('image/png');
if (ghost) for (const m of root.listMaterials()) m.setName(`${m.getName()}_ghost`);
await save(out, a);
