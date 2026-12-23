// Relief carved into the painted tiles (the premium look's second step, Steve 2026-12-23): each tile's light parts are
// taken to stand proud and its dark ones to be sunk, and it's lit from up and to the left, so cobbles, planks, shingles,
// bark, blades and ripples look raised. Done once as a tile is painted, so it costs nothing in the game, and it shrinks
// with the tile when far off (worked out per pixel on screen it was grainy, and would have shimmered as you walked).

/** Light a seamless S px square of heights (0 .. 255): how much lighter (+) or darker (-) each pixel is, about -1 .. 1.
 *  `size`: how broad the bumps it picks out are (px), so they still show at the size the tile is seen. (Lit from the
 *  bottom left of the canvas, which is up on the screen: tiles are laid with their first row lowest or nearest.) */
export function reliefOf(h: ArrayLike<number>, S: number, size: number): Float32Array {
  // Soften first (a box each way, wrapping), so single specks don't turn to grit.
  const soften = (src: ArrayLike<number>, along: number, across: number) => {
    const out = new Float32Array(S * S), n = size * 2 + 1;
    for (let j = 0; j < S; j++) {
      let sum = 0;
      for (let k = -size; k <= size; k++) sum += src[j * across + ((k + S) % S) * along];
      for (let i = 0; i < S; i++) { out[j * across + i * along] = sum / n; sum += src[j * across + ((i + size + 1) % S) * along] - src[j * across + ((i - size + S) % S) * along]; }
    }
    return out;
  };
  const soft = soften(soften(h, 1, S), S, 1), out = new Float32Array(S * S);
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) {
    const far = soft[((y - size + S) % S) * S + (x + size) % S], near = soft[((y + size) % S) * S + (x - size + S) % S];
    out[y * S + x] = (far - near) / 64;
  }
  return out;
}
