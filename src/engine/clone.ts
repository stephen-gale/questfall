/** A deep copy of plain data (objects, arrays and values: what the State is made of, as it's saved as JSON). step() copies
 *  the whole State every tick, and this takes about a fifth of the time structuredClone does. */
export function clone<T>(v: T): T {
  if (typeof v !== 'object' || v === null) return v;
  // (Copied whole first, then only what's an object or array gone into: twice as quick as a field at a time.)
  if (Array.isArray(v)) { const a: unknown[] = v.slice(); for (let i = 0; i < a.length; i++) { const x = a[i]; if (typeof x === 'object' && x !== null) a[i] = clone(x); } return a as T; }
  const o = { ...v } as Record<string, unknown>;
  for (const k in o) { const x = o[k]; if (typeof x === 'object' && x !== null) o[k] = clone(x); }
  return o as T;
}
