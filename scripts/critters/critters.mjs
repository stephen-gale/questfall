// The critters' shapes (critters.py) -> public/models/critters.glb, one mesh each: its corners' colours by slot (`_INK`: two slots, how much of the second, how far a pattern lies on it) and
// their joints (`_PART`: which, how much), the joints themselves in the mesh's extras (src/ui/critters.ts).   node scripts/critters/critters.mjs <critters.json>
import { Document } from '@gltf-transform/core';
import { EXTMeshoptCompression } from '@gltf-transform/extensions';
import { readFileSync } from 'node:fs';
import { save } from '../pack.mjs';

const doc = new Document(), buf = doc.createBuffer(), scene = doc.createScene(), mat = doc.createMaterial('critter');
doc.createExtension(EXTMeshoptCompression).setRequired(true).setEncoderOptions({ method: EXTMeshoptCompression.EncoderMethod.FILTER });
for (const m of JSON.parse(readFileSync(process.argv[2], 'utf8'))) {
  const a = (type, array) => doc.createAccessor().setType(type).setArray(array).setBuffer(buf);
  const prim = doc.createPrimitive().setMaterial(mat).setIndices(a('SCALAR', new Uint16Array(m.index))).setAttribute('POSITION', a('VEC3', new Float32Array(m.position))).setAttribute('NORMAL', a('VEC3', new Float32Array(m.normal)))
    .setAttribute('_INK', a('VEC4', new Uint8Array(m.ink))).setAttribute('_PART', a('VEC4', new Uint8Array(m.part)));
  const mesh = doc.createMesh(m.name).addPrimitive(prim).setExtras({ parts: m.parts, slither: m.slither });
  scene.addChild(doc.createNode(m.name).setMesh(mesh));
}
await save('public/models/critters.glb', doc);
