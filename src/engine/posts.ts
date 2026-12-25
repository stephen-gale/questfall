/** Posts over a rectangle (x0 to x1, z0 to z1, m), each r across, for what a building that no circle fits is solid by. */
export const grid = (x0: number, x1: number, z0: number, z1: number, r: number): [number, number, number][] => {
  const n = Math.max(1, Math.ceil((x1 - x0 - 2 * r) / r / 1.2) + 1), m = Math.max(1, Math.ceil((z1 - z0 - 2 * r) / r / 1.2) + 1), at = (a: number, b: number, k: number, of: number) => (of === 1 ? (a + b) / 2 : a + r + (b - a - 2 * r) * k / (of - 1));
  return Array.from({ length: n * m }, (_, k) => [at(x0, x1, k % n, n), at(z0, z1, Math.floor(k / n), m), r]);
};
