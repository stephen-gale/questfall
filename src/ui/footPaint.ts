// The ground's colour on the feet of what stands on it (feet.ts says why). By itself, as the paint (paint.ts) is read by tests with no page.
import * as THREE from 'three';

/** The ground's colour here, and how much of it climbs things (none on a city's or a hall's paving): set as a zone comes in (world.ts). */
export const GROUND_OF = { uFootGround: { value: new THREE.Color() }, uFootClimb: { value: 1 } };
/** How much of the ground's colour the foot takes and how high it climbs (m). */
const FEET = { take: 0.72, climb: 0.62 };

/** The ground's colour climbing the foot of what stands on it: the end of the painted detail (paint.ts). */
export const FOOT_GLSL = `{
  float hf = vFoot, nf = d * 0.7 + m * 0.6 - 0.65;
  float climb = uFootClimb * uFootThis * (1.0 - smoothstep(0.0, ${FEET.climb}, hf + nf * 0.7));
  diffuseColor.rgb = mix(diffuseColor.rgb, uFootGround * (0.65 + d * 0.7), climb * ${FEET.take});
  diffuseColor.rgb *= mix(1.0, mix(0.5, 1.0, smoothstep(-0.02, 0.3, hf)), uFootThis);
}`;
