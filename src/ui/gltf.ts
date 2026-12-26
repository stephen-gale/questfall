import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { MeshoptDecoder } from 'three/addons/libs/meshopt_decoder.module.js';

const gzipped = (b: ArrayBuffer) => { const h = new Uint8Array(b, 0, Math.min(2, b.byteLength)); return h[0] === 0x1f && h[1] === 0x8b; };

/** Loads the game's models. The published ones are gzipped (`squeeze` in vite.config.ts), told by their first two bytes, so
 *  plain ones (while developing, or kept on the phone from an older version) load as they are. */
class ModelLoader extends GLTFLoader {
  override parse(...[data, path, done, failed]: Parameters<GLTFLoader['parse']>) {
    if (!(data instanceof ArrayBuffer) || !gzipped(data)) return super.parse(data, path, done, failed);
    new Response(new Blob([data]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer()
      .then(b => super.parse(b, path, done, failed)).catch(e => failed?.(e));
  }
}
export const modelLoader = () => new ModelLoader().setMeshoptDecoder(MeshoptDecoder);
