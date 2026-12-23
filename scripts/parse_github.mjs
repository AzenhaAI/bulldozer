/**
 * GitHub Innovation Graph → developer accounts by country: the count and the
 * count per 1,000 people.
 *
 *   node scripts/parse_github.mjs
 *
 * Source: https://github.com/github/innovationgraph (data/developers.csv),
 * published quarterly by GitHub under CC0-1.0. A developer is an account
 * placed in an economy by its most frequent daily location (from the IP
 * address) as of the last day of the quarter; bots and accounts flagged as
 * spam are left out, and an economy is reported only with 100 or more
 * developers.
 *
 * Yearly value = the year's last published quarter: year-end for a finished
 * year, the latest quarter for the running one. Per 1,000 people uses the
 * IMF WEO population of the same year, already in the repo (imf-population),
 * so economies the IMF does not cover have a count but no rate.
 */
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { parseCsvObjects } from './lib/csv.mjs';
import { ROOT, writeDataset, round } from './lib/datasets.mjs';
import { countryLookup, fetchText } from './lib/geo.mjs';

const PARSED = new Date().toISOString().slice(0, 10);
const text = await fetchText('https://raw.githubusercontent.com/github/innovationgraph/main/data/developers.csv');
if (!text || !text.startsWith('developers,iso2_code,year,quarter')) throw new Error('GitHub Innovation Graph: developers.csv changed its columns');

const geo = await countryLookup();
const last = new Map(); // iso → year → [quarter, developers]
for (const r of parseCsvObjects(text)) {
  const iso = geo.iso3(r.iso2_code); // drops "EU"
  const n = Number(r.developers), q = Number(r.quarter);
  if (!iso || !(n > 0) || !(q >= 1 && q <= 4)) continue;
  const byYear = last.get(iso) ?? new Map();
  if (!byYear.has(r.year) || q > byYear.get(r.year)[0]) byYear.set(r.year, [q, n]);
  last.set(iso, byYear);
}

const pop = new Map(); // "ISO year" → people
for (const r of JSON.parse(await readFile(join(ROOT, 'src', 'data', 'macro', 'imf-population.json'), 'utf8')).data) {
  if (r.iso && r.value > 0) pop.set(`${r.iso} ${r.period}`, r.value * 1e6);
}

const counts = [], rates = [];
let newest = '0', newestQ = 0, noPop = 0;
for (const [iso, byYear] of last) {
  for (const [year, [q, n]] of byYear) {
    if (year > newest) { newest = year; newestQ = q; } else if (year === newest && q > newestQ) newestQ = q;
    const base = { ...geo.describe(iso), period: year, iso };
    counts.push({ ...base, value: round(n / 1000, 1) });
    const p = pop.get(`${iso} ${year}`);
    if (p) rates.push({ ...base, value: round((n / p) * 1000, 1) }); else noPop++;
  }
}
const order = (a, b) => a.entity.localeCompare(b.entity) || a.period.localeCompare(b.period);
counts.sort(order); rates.sort(order);
const first = counts.map((r) => r.period).sort()[0];
console.log(`GitHub Innovation Graph: ${counts.length} country-years to ${newest}-Q${newestQ}; ${rates.length} with a population (${noPop} without)`);

const common = {
  changeMode: 'pct',
  topic: 'connectivity',
  source: 'GitHub Innovation Graph',
  license: 'CC0 1.0',
  url: 'https://innovationgraph.github.com/',
  parsedAt: PARSED,
};
const caveat = `An account is placed where it is most often seen from, by IP address, on the last day of the quarter; bots and spam accounts are left out. It counts accounts, not people or professional programmers: students, hobbyists and second accounts are in, and anyone working only on other platforms is out, so countries where developers use domestic code hosts (China most of all) read low, and places that much VPN and cloud traffic passes through (Hong Kong, Singapore, the Seychelles) read far above what their own residents could account for. A year is its year-end count; ${newest} stands at Q${newestQ}.`;

await writeDataset('macro', 'github-developers-per-1000', {
  title: 'GitHub Developers per 1,000 People',
  valueLabel: 'GitHub developer accounts per 1,000 people',
  unit: 'per 1,000 people',
  summary: `Developer accounts on GitHub, the largest code-hosting platform, for every 1,000 residents, ${first}–${newest}. ${caveat}`,
  method: 'Developers in the year\'s last published quarter (GitHub Innovation Graph) divided by the IMF World Economic Outlook population of the same year, times 1,000.',
  ...common,
}, rates);

await writeDataset('macro', 'github-developers', {
  title: 'GitHub Developers',
  valueLabel: 'GitHub developer accounts',
  unit: 'thousand',
  summary: `Developer accounts on GitHub, the largest code-hosting platform, by country, in thousands, ${first}–${newest}. ${caveat}`,
  method: 'Developers in the year\'s last published quarter, from GitHub Innovation Graph (developers.csv), in thousands.',
  ...common,
}, counts);
