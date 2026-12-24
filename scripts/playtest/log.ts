// The playtest's log. `due`: only what has changed since it was last tested. `add <check> <results.jsonl ...>`: write results in.
import { execSync } from 'node:child_process';
import { readFileSync, writeFileSync } from 'node:fs';
import { QUESTS } from '../../src/engine/talents';
import { CHECKS, namesOf, SHARED, sharedPrint } from './prints';

type Row = { print: string; day: string; commit: string; runs: number; found?: string };
type Log = { checks: Record<string, Record<string, Row>>; shared: Record<string, { print: string; day: string; commit: string }> };
const FILE = 'scripts/playtest/log.json', log = JSON.parse(readFileSync(FILE, 'utf8')) as Log;
const [cmd, check, ...files] = process.argv.slice(2);
const git = (c: string) => execSync(`git ${c}`).toString().trim();

if (cmd === 'due') {
  let n = 0;
  for (const [c, { print }] of Object.entries(CHECKS)) {
    if (check && check !== c) continue;
    const rows = log.checks[c] ?? {}, never = namesOf(c).filter(k => !rows[k]), changed = namesOf(c).filter(k => rows[k] && rows[k].print !== print(k));
    n += never.length + changed.length;
    console.log(`${c}: ${namesOf(c).length - never.length - changed.length} of ${namesOf(c).length} still good`);
    if (changed.length) console.log(`  changed: ${changed.join(',')}`);
    if (never.length) console.log(`  never tested: ${never.join(',')}`);
  }
  for (const [c, f] of Object.entries(SHARED)) if (log.shared[c]?.print !== sharedPrint(f)) console.log(`shared ${c} code changed since ${log.shared[c]?.commit ?? 'never'} (git diff --stat ${log.shared[c]?.commit ?? ''} -- ${f.join(' ')}): test what the change touches, or a sample of three zones with every class`);
  if (!n) console.log('Nothing due by zone or class.');
} else if (cmd === 'add') {
  const { by, print } = CHECKS[check], rows = files.flatMap(f => readFileSync(f, 'utf8').trim().split('\n').map(l => JSON.parse(l)));
  const to = log.checks[check] ??= {}, day = new Date().toISOString().slice(0, 10), commit = process.env.COMMIT ?? git('rev-parse --short HEAD'); // (COMMIT: results from an earlier build, when the prints haven't changed since)
  for (const k of new Set(rows.map(r => by === 'zone' ? r.k : r.c) as string[])) {
    if (!namesOf(check).includes(k)) continue;
    const mine = rows.filter(r => (by === 'zone' ? r.k : r.c) === k), found: string[] = [];
    for (const r of mine) {
      if (r.error) found.push(`${r.c ?? ''} ${String(r.error).split('\n')[0]}`.trim());
      if (r.quest && !r.quest.ok) found.push(`${r.c} ${r.quest.id} not finished`);
      if (r.boss && r.boss.ok === false) found.push(`${r.c} lost to ${r.boss.boss}`);
      for (const b of [...(r.bad ?? []), ...(r.errs ?? [])]) found.push(String(b).split('\n')[0].slice(0, 90));
      if (r.boss && r.boss.won === false) found.push(`${r.id ?? r.tier} lost`);
    }
    to[k] = { print: print(k), day, commit, runs: mine.length, ...(found.length ? { found: [...new Set(found)].slice(0, 6).join('; ') } : {}) };
  }
  if (SHARED[check as 'play']) log.shared[check] = { print: sharedPrint(SHARED[check as 'play']), day, commit };
  // (a row a line, so two threads' tests merge)
  const table = (t: Record<string, unknown>) => `{\n${Object.keys(t).sort().map(k => `      ${JSON.stringify(k)}: ${JSON.stringify(t[k])}`).join(',\n')}\n    }`;
  writeFileSync(FILE, `{\n  "checks": {\n${Object.keys(CHECKS).filter(c => log.checks[c]).map(c => `    "${c}": ${table(log.checks[c])}`).join(',\n')}\n  },\n  "shared": ${JSON.stringify(log.shared)}\n}\n`);
  console.log(`${check}: ${Object.keys(to).length} logged`);
} else if (cmd === 'prints') console.log(JSON.stringify(Object.fromEntries(Object.entries(CHECKS).map(([c, { print }]) => [c, Object.fromEntries(namesOf(c).map(k => [k, print(k)]))]))));
else if (cmd === 'bosses') console.log(JSON.stringify(Object.fromEntries(namesOf('walk').map(k => [k, QUESTS.find(q => q.kind === 'boss' && q.in === k)?.id])))); // (for screen.cjs)
else console.log('due [check] | add <check> <results.jsonl ...> | prints');
