import { readFileSync } from 'node:fs';
import { describe, expect, it } from 'vitest';

/** Parses CSV text (quoted fields, doubled quotes, commas and newlines inside quotes) into objects keyed by header. */
function parseCsv(text) {
  const rows = [];
  let row = [], field = '', quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') { field += '"'; i++; }
      else if (c === '"') quoted = false;
      else field += c;
    } else if (c === '"') quoted = true;
    else if (c === ',') { row.push(field); field = ''; }
    else if (c === '\n' || c === '\r') {
      if (c === '\r' && text[i + 1] === '\n') i++;
      row.push(field); field = '';
      if (row.some(f => f !== '')) rows.push(row);
      row = [];
    } else field += c;
  }
  row.push(field);
  if (row.some(f => f !== '')) rows.push(row);
  const [head, ...body] = rows;
  return body.map(r => Object.fromEntries(head.map((h, i) => [h.trim(), (r[i] ?? '').trim()])));
}

/** Groups the rows by rank into families. A family with more than one form (its rows named "Family (role)", the
 *  base form included, e.g. Naga (tidewarden) and Naga (caster)) shows as a header over its forms. */
function families(rows) {
  const out = [];
  for (const r of rows) {
    const last = out[out.length - 1];
    if (last && r['Iconic rank'] !== '' && last.forms[0]['Iconic rank'] === r['Iconic rank']) last.forms.push(r);
    else out.push({ forms: [r] });
  }
  for (const f of out) f.name = f.forms.length > 1 ? f.forms[0]['Mob family'].replace(/\s*\(.*$/, '') : f.forms[0]['Mob family'];
  return out;
}

describe('mob list', () => {
  const csv = readFileSync('docs/mobs.csv', 'utf8');
  it('parses every row with a status', () => {
    const rows = parseCsv(csv);
    expect(rows.length).toBeGreaterThan(100);
    for (const r of rows) expect(r.Status, r['Mob family']).toMatch(/^(done|have \(basic\)|to do|later\b.*)$/);
  });
  it('groups every form of a mob, the base included', () => {
    const kobold = families(parseCsv(csv)).find(f => f.name === 'Kobold');
    expect(kobold?.forms.map(v => v['Mob family'])).toEqual(expect.arrayContaining(['Kobold (digger)', 'Kobold (taskmaster)']));
  });
  it('marks each form of a family core or extra, with the first form core', () => {
    for (const f of families(parseCsv(csv)).filter(f => f.forms.length > 1)) {
      for (const r of f.forms) expect(r.Form, r['Mob family']).toMatch(/^(core|extra)$/);
      expect(f.forms[0].Form, f.name).toBe('core');
    }
  });
  it('lists what the new zones lack, in build order, each with its reason', () => {
    const need = parseCsv(csv).filter(r => r['Zone need']);
    expect(new Set(need.map(r => r['Zone need'])).size).toBe(need.length);
    for (const r of need) expect(r['Zone need why'], r['Mob family']).not.toBe('');
  });
});
