/**
 * Long annual series for the globe's "watch it change" mode (GlobeExplorer
 * with `timeline`): public/data/tm/<key>.json, one file per indicator, loaded
 * only when the reader picks it.
 *
 *   node scripts/parse_time_machine.mjs
 *
 * World Bank WDI (CC BY 4.0) and V-Dem's Liberal Democracy Index as Our World
 * in Data republishes it (V-Dem's own licence is CC BY-SA 4.0). A year is kept when at least 100
 * countries have a figure; gaps stay gaps, nothing is interpolated. The colour
 * breaks are fixed for every year of a series, so a colour change on the map is
 * a change in the figure, not in a ranking.
 */
import { writeFileSync, readFileSync, mkdirSync, existsSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import { dirname, join } from 'node:path';
import { round } from './lib/datasets.mjs';
import { countryLookup, fetchText } from './lib/geo.mjs';

const OUT = join(dirname(fileURLToPath(import.meta.url)), '..', 'public/data/tm');
mkdirSync(OUT, { recursive: true });
const geo = await countryLookup();
const TO = new Date().getUTCFullYear();
const MIN = 100;

const WB = (code) => async () => {
  const txt = await fetchText(`https://api.worldbank.org/v2/country/all/indicator/${code}?format=json&per_page=20000&date=1960:${TO}`);
  const j = JSON.parse(txt.replace(/^\uFEFF/, ''));
  if (!Array.isArray(j) || !j[1]?.length) throw new Error('empty answer');
  if (j[0].pages > 1) throw new Error('more than one page');
  return j[1].filter((r) => r.value != null).map((r) => [geo.iso3(r.countryiso3code), Number(r.date), r.value]);
};
const VDEM = async () => {
  const txt = await fetchText('https://ourworldindata.org/grapher/liberal-democracy-index.csv?csvType=full&useColumnShortNames=true');
  const [head, ...lines] = txt.trim().split(/\r?\n/);
  if (!/^entity,code,year,libdem/.test(head)) throw new Error('columns changed: ' + head);
  // Read from the right-hand end: only the first column can hold a comma.
  return lines.map((l) => { const c = l.match(/([^,]*),(-?\d+),([^,]*),[^,]*$/); return c && c[3] !== '' ? [c[1] === 'OWID_KOS' ? 'XKX' : geo.iso3(c[1]), Number(c[2]), Number(c[3])] : [null]; })
    .filter((r) => r[1] >= 1900);
};
const WDI = 'World Bank, World Development Indicators';
const SERIES = [
  { key: 'life', label: 'Life expectancy', unit: 'years', dp: 1, breaks: [45, 55, 65, 75], source: WDI, url: 'https://data.worldbank.org/indicator/SP.DYN.LE00.IN', get: WB('SP.DYN.LE00.IN') },
  { key: 'births', label: 'Births per woman', unit: 'births per woman', dp: 2, breaks: [2.1, 3, 4.5, 6], source: WDI, url: 'https://data.worldbank.org/indicator/SP.DYN.TFRT.IN', get: WB('SP.DYN.TFRT.IN') },
  { key: 'child', label: 'Child mortality', unit: 'deaths before age 5 per 1,000 births', dp: 1, breaks: [10, 30, 75, 150], source: WDI, url: 'https://data.worldbank.org/indicator/SH.DYN.MORT', get: WB('SH.DYN.MORT') },
  { key: 'internet', label: 'Internet users', unit: '% of people', dp: 1, breaks: [10, 30, 60, 85], source: WDI, url: 'https://data.worldbank.org/indicator/IT.NET.USER.ZS', get: WB('IT.NET.USER.ZS') },
  { key: 'income', label: 'Income', unit: 'GDP per person, constant PPP $', dp: 0, prefix: '$', breaks: [2500, 7500, 20000, 45000], source: WDI, url: 'https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.KD', get: WB('NY.GDP.PCAP.PP.KD') },
  { key: 'democracy', label: 'Democracy', unit: 'liberal democracy index, 0–1', dp: 2, breaks: [0.2, 0.4, 0.6, 0.8], source: 'V-Dem (CC BY-SA 4.0), via Our World in Data', licence: 'CC BY-SA 4.0', note: 'Before independence a country carries the score of the state that ruled it. The source has no single figure for Germany 1945–1990, Vietnam before 1976 or Yemen before 1990.', url: 'https://ourworldindata.org/grapher/liberal-democracy-index', get: VDEM },
];

for (const { get, ...s } of SERIES) {
  try {
    const rows = (await get()).filter((r) => r[0] && Number.isFinite(r[2]));
    const n = new Map();
    for (const [, y] of rows) n.set(y, (n.get(y) ?? 0) + 1);
    const years = [...n.keys()].filter((y) => n.get(y) >= MIN).sort((a, b) => a - b);
    if (years.length < 20) throw new Error(`only ${years.length} usable years`);
    const at = new Map(years.map((y, i) => [y, i]));
    const v = {};
    for (const [iso, y, x] of rows) if (at.has(y)) (v[iso] ??= years.map(() => null))[at.get(y)] = round(x, s.dp);
    // The median country, for the reader's country to be read against.
    const median = years.map((_, i) => { const a = Object.values(v).map((r) => r[i]).filter((x) => x != null).sort((p, q) => p - q); const m = a.length >> 1; return round(a.length % 2 ? a[m] : (a[m - 1] + a[m]) / 2, s.dp); });
    const file = join(OUT, s.key + '.json');
    // A shorter answer than last time is an upstream fault, not news.
    if (existsSync(file)) { const old = JSON.parse(readFileSync(file, 'utf8')); const cells = (d) => Object.values(d).flat().filter((x) => x != null).length;
      if (years[0] > old.years[0] || years.at(-1) < old.years.at(-1) || cells(v) < cells(old.v) * 0.95) throw new Error('shrunk against the stored copy; kept that'); }
    writeFileSync(file, JSON.stringify({ licence: 'CC BY 4.0', note: 'The median covers the countries with a figure that year, and that set changes.', ...s, parsedAt: new Date().toISOString().slice(0, 10), years, median, v }));
    console.log(`  ✓ ${s.key.padEnd(10)} ${years[0]}–${years.at(-1)} (${years.length} years), ${Object.keys(v).length} countries, median ${median[0]} → ${median.at(-1)}`);
  } catch (e) { console.error(`  ✗ time machine ${s.key}: ${e.message}`); process.exitCode = 1; }
}
