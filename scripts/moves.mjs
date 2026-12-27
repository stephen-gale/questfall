// The moves every KayKit-rig figure can share (public/models/moves.glb: bones and clips, no body), so that a mob isn't
// limited to the few clips in its own GLB: src/ui/moves.ts fits them to each figure's own stance as they're first played.
//   node scripts/moves.mjs <knight.glb> <Rig_Medium folder>
// (mobs/knight/knight.glb and KayKit_Character_Animations_1.1.zip's Animations/gltf/Rig_Medium, both on the models branch)
import { Document, NodeIO } from '@gltf-transform/core';
import { ALL_EXTENSIONS } from '@gltf-transform/extensions';
import { dedup, meshopt, resample } from '@gltf-transform/functions';
import { MeshoptDecoder, MeshoptEncoder } from 'meshoptimizer';
import { save } from './pack.mjs';

const [knight, rig] = process.argv.slice(2);
/** File → its clips, as they're to be called. Hit_A is the stance they're all fitted by: keep it. */
const TAKE = [
  [knight, ['Hit_A', 'Idle', 'Walking_A', 'Walking_C', '1H_Melee_Attack_Chop', '1H_Melee_Attack_Slice_Diagonal', '1H_Melee_Attack_Slice_Horizontal', '1H_Melee_Attack_Stab',
    '2H_Melee_Attack_Chop', '2H_Melee_Attack_Slice', '2H_Melee_Attack_Stab', '2H_Melee_Attack_Spin', '2H_Melee_Attack_Spinning', 'Dualwield_Melee_Attack_Chop', 'Dualwield_Melee_Attack_Slice', 'Dualwield_Melee_Attack_Stab',
    'Unarmed_Melee_Attack_Punch_A', 'Unarmed_Melee_Attack_Punch_B', 'Unarmed_Melee_Attack_Kick', 'Block_Attack', 'Blocking', 'Dodge_Backward', 'Spellcast_Raise', 'Spellcast_Long', 'Spellcast_Shoot', 'Spellcasting', 'Throw', 'Cheer', 'Use_Item', 'Jump_Idle']],
  [`${rig}/Rig_Medium_CombatMelee.glb`, { Melee_1H_Attack_Jump_Chop: '1H_Melee_Attack_Jump_Chop' }],
  [`${rig}/Rig_Medium_CombatRanged.glb`, { Ranged_Magic_Summon: 'Summon', Ranged_Bow_Aiming_Idle: 'Bow_Aim', Ranged_Bow_Draw: 'Bow_Draw', Ranged_Bow_Release: 'Bow_Release' }],
  [`${rig}/Rig_Medium_Special.glb`, { Skeletons_Taunt: 'Taunt' }],
  // (The townsfolk's work and rest: src/ui/folkLife.ts.)
  [`${rig}/Rig_Medium_Tools.glb`, ['Hammering', 'Chopping', 'Working_C', 'Holding_A']],
  [`${rig}/Rig_Medium_Simulation.glb`, ['Sit_Chair_Idle']],
  [`${rig}/Rig_Medium_General.glb`, ['Interact']],
];
const BONE = /^(root|hips|spine|chest|head|(upperarm|lowerarm|wrist|hand|handslot|upperleg|lowerleg|foot|toes)\.[lr])$/;

await MeshoptDecoder.ready; await MeshoptEncoder.ready;
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS).registerDependencies({ 'meshopt.decoder': MeshoptDecoder, 'meshopt.encoder': MeshoptEncoder });
/** Between two turns (the short way round) or two places. */
const mix = (a, b, f) => { const s = a.length === 4 && a.reduce((t, x, i) => t + x * b[i], 0) < 0 ? -1 : 1, v = a.map((x, i) => x * (1 - f) + b[i] * s * f), l = a.length === 4 ? Math.hypot(...v) : 1; return v.map(x => x / l); };
let runs; // (the file the run's in)
const doc = new Document(), buffer = doc.createBuffer(), scene = doc.createScene('moves'), bones = new Map();
for (const [file, names] of TAKE) {
  const src = (await io.read(file)).getRoot();
  runs ??= src;
  if (!bones.size) {
    const copy = (n, to) => { const b = BONE.test(n.getName()) ? doc.createNode(n.getName()).setTranslation(n.getTranslation()).setRotation(n.getRotation()).setScale(n.getScale()) : null; if (b) { bones.set(n.getName(), b); to.addChild(b); } n.listChildren().forEach(c => copy(c, b ?? to)); };
    src.listNodes().filter(n => n.getName() === 'root').forEach(n => copy(n, scene));
  }
  for (const [was, name] of Array.isArray(names) ? names.map(n => [n, n]) : Object.entries(names)) {
    const a = src.listAnimations().find(x => x.getName() === was);
    if (!a) throw new Error(`${file}: no clip ${was}`);
    const out = doc.createAnimation(name), acc = x => doc.createAccessor().setType(x.getType()).setArray(x.getArray().slice()).setNormalized(x.getNormalized()).setBuffer(buffer);
    for (const ch of a.listChannels()) {
      const bone = ch.getTargetNode()?.getName(), path = ch.getTargetPath(), node = bones.get(bone);
      if (!node || !(path === 'rotation' || (path === 'translation' && bone === 'hips'))) continue; // (the hips alone move about: every other bone only turns)
      const s = ch.getSampler(), smp = doc.createAnimationSampler().setInput(acc(s.getInput())).setOutput(acc(s.getOutput())).setInterpolation(s.getInterpolation());
      out.addSampler(smp).addChannel(doc.createAnimationChannel().setTargetNode(node).setTargetPath(path).setSampler(smp));
    }
  }
}
// A jog, for the paces between the walk and the run (either would have to be played far too fast or slow): the two halfway
// into each other, in step.
{
  const [walk, run] = ['Walking_A', 'Running_A'].map((n, i) => (i ? runs : doc.getRoot()).listAnimations().find(a => a.getName() === n));
  const N = 20, len = 0.88, at = (ch, u) => {
    const s = ch.getSampler(), t = s.getInput().getArray(), out = s.getOutput(), x = u * t[t.length - 1]; let i = 0; while (i < t.length - 2 && t[i + 1] <= x) i++;
    const a = [], b = []; out.getElement(i, a); out.getElement(Math.min(i + 1, t.length - 1), b); return mix(a, b, t.length > 1 ? Math.min(1, Math.max(0, (x - t[i]) / (t[i + 1] - t[i]))) : 0);
  };
  const jog = doc.createAnimation('Jogging'), times = doc.createAccessor().setType('SCALAR').setArray(Float32Array.from({ length: N + 1 }, (_, k) => k / N * len)).setBuffer(buffer);
  for (const ch of walk.listChannels()) {
    const bone = ch.getTargetNode().getName(), path = ch.getTargetPath(), other = run.listChannels().find(c => c.getTargetNode()?.getName() === bone && c.getTargetPath() === path);
    if (!other) continue;
    const v = Float32Array.from(Array.from({ length: N + 1 }, (_, k) => mix(at(ch, k / N), at(other, k / N), 0.5)).flat());
    const smp = doc.createAnimationSampler().setInput(times).setOutput(doc.createAccessor().setType(path === 'rotation' ? 'VEC4' : 'VEC3').setArray(v).setBuffer(buffer));
    jog.addSampler(smp).addChannel(doc.createAnimationChannel().setTargetNode(ch.getTargetNode()).setTargetPath(path).setSampler(smp));
  }
}
await doc.transform(resample(), dedup(), meshopt({ encoder: MeshoptEncoder }));
await save('public/models/moves.glb', doc);
console.log(doc.getRoot().listAnimations().map(a => `${a.getName()} ${a.listChannels().length}`).join('\n'));
