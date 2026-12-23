/** A deep copy of plain data (objects, arrays and values: what the State is made of, as it's saved as JSON). step() copies
 *  the whole State every tick, and this takes about a fifth of the time structuredClone does. */
export function clone<T>(v: T): T {
  if (typeof v !== 'object' || v === null) return v;
  if (Array.isArray(v)) { const a: unknown[] = []; for (let i = 0; i < v.length; i++) a.push(clone(v[i])); return a as T; }
  const o: Record<string, unknown> = {};
  for (const k in v) o[k] = clone(v[k]);
  return o as T;
}
