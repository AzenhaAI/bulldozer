/**
 * Runs every data parser and reports once at the end.
 *
 * Replaces the old `a.mjs && b.mjs && ...` chain, where a single flaky upstream
 * cancelled everything downstream: when the World Bank returned 502 for Findex,
 * the seven parsers after it never ran at all, so unrelated datasets went stale
 * for a week over someone else's bad minute.
 *
 * Each parser is independent, so each gets to run. Failures are collected and
 * printed as a summary; the process exits non-zero if anything failed, which
 * keeps CI honest without letting one source hold the rest hostage.
 *
 *   node scripts/run_parsers.mjs            # all of them
 *   node scripts/run_parsers.mjs owid cpi   # only matching ones
 */
import { spawn } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';

const SCRIPTS = dirname(fileURLToPath(import.meta.url));

// Order matters only for readability — no parser depends on another's output.
const PARSERS = [
  'parse_macro.mjs', 'parse_surveys.mjs', 'parse_tidy.mjs', 'parse_lits.mjs',
  'parse_risk.mjs', 'parse_owid.mjs', 'parse_maddison.mjs', 'parse_eurostat.mjs',
  'parse_findex.mjs', 'parse_bigmac.mjs', 'parse_cpi.mjs', 'parse_pisa.mjs', 'parse_cbr.mjs',
  'parse_qog_originals.mjs', 'merge_cpi_latest.mjs', 'parse_vdem_media.mjs', 'parse_fiw.mjs', 'parse_unhcr.mjs', 'parse_eu_cities.mjs',
  // Read from their producers' open endpoints since Dec 2026 (were hand-made
  // extracts on one laptop, so the weekly run could not refresh them).
  'parse_oecd_taxwedge.mjs', 'parse_pwt.mjs', 'parse_bis.mjs', 'parse_github.mjs',
  'parse_wb_digital.mjs', 'parse_time_machine.mjs', 'parse_wb_homicide.mjs', 'parse_apnic.mjs', 'parse_mlab.mjs', 'parse_majestic.mjs',
  'parse_who.mjs', 'parse_who_ghe.mjs', 'parse_cses.mjs', 'parse_afrobarometer.mjs', 'parse_iea.mjs', 'parse_lapop.mjs', 'parse_pew.mjs', 'parse_gesis_aggregates.mjs',
  // SEC EDGAR earnings releases: fetches only filings not yet in
  // data/raw/company-metrics/, so the weekly run adds the new quarter.
  'parse_company_metrics.mjs',
  // Read committed per-country CSVs written by scripts/tools/*_aggregate.py.
  'parse_caucasus.mjs', 'parse_wrp_extra.mjs', 'parse_wellcome.mjs', 'parse_sdr2.mjs',
  // The one exception to the note above: women/men splits are matched to each
  // country's headline year in the datasets, so they run after those are written.
  'parse_weekly.mjs', 'parse_alfacat_links.mjs', 'parse_splits.mjs',
];

const filter = process.argv.slice(2);
const todo = filter.length ? PARSERS.filter((p) => filter.some((f) => p.includes(f))) : PARSERS;

const run = (script) => new Promise((resolve) => {
  const started = process.hrtime.bigint();
  const child = spawn(process.execPath, [join(SCRIPTS, script)], { stdio: 'inherit' });
  child.on('close', (code) => resolve({
    script,
    code: code ?? 1,
    secs: Number((process.hrtime.bigint() - started) / 1_000_000n) / 1000,
  }));
});

const results = [];
for (const script of todo) results.push(await run(script));

const failed = results.filter((r) => r.code !== 0);
console.log('\n' + '─'.repeat(58));
for (const r of results) {
  console.log(`${r.code === 0 ? '  ok  ' : ' FAIL '} ${r.script.padEnd(24)} ${r.secs.toFixed(1)}s`);
}
console.log('─'.repeat(58));
console.log(`${results.length - failed.length}/${results.length} parsers ok`);

if (failed.length) {
  console.error(`\n✗ failed: ${failed.map((f) => f.script).join(', ')}`);
  console.error('  Datasets they own were left untouched — nothing was overwritten.');
  console.error('  A refused write means the guard rejected suspicious data (lib/guard.mjs);');
  console.error('  an upstream error usually just means try again later.');
  process.exit(1);
}
