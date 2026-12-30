import type { ClassId } from '../engine/loot';
import { CLASS_COLOUR } from './classes';
import { CLASS_SHAPE } from './classShapes';

let n = 0; // (each drawing's gradient and clip need ids of their own)

/** A class's symbol, after WoW's class icon, in the class's colour: lit from the upper left, with a bevelled edge and a thin shadow. */
export const classMark = (c: ClassId): string => {
  const id = `cm${n++}`, d = CLASS_SHAPE[c], mix = (to: string, much: number) => `color-mix(in oklab,${CLASS_COLOUR[c]},${to} ${much}%)`;
  return `<svg class="clsicon" viewBox="0 0 512 512" fill-rule="evenodd" aria-hidden="true"><defs>
<linearGradient id="${id}" gradientUnits="userSpaceOnUse" x1="150" y1="0" x2="360" y2="512"><stop style="stop-color:${mix('#fff', 34)}"/><stop offset=".45" style="stop-color:${CLASS_COLOUR[c]}"/><stop offset="1" style="stop-color:${mix('#000', 42)}"/></linearGradient>
<clipPath id="${id}c"><path clip-rule="evenodd" d="${d}"/></clipPath></defs>
<path transform="translate(5 12)" style="fill:${mix('#000', 80)}" d="${d}"/><path fill="url(#${id})" d="${d}"/>
<g clip-path="url(#${id}c)" fill="none" stroke-width="15"><path transform="translate(-5 -7)" stroke="#000" stroke-opacity=".34" d="${d}"/><path transform="translate(5 7)" stroke="#fff" stroke-opacity=".5" d="${d}"/></g></svg>`;
};
