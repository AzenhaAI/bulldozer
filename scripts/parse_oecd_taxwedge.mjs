/**
 * OECD Taxing Wages → average tax wedge of a single worker without children
 * on the average wage, by country and year.
 *
 *   node scripts/parse_oecd_taxwedge.mjs
 *
 * Source: the OECD Data Explorer SDMX API, no key
 * (dataflow OECD.CTP.TPS, DSD_TAX_WAGES_COMP@DF_TW_COMP). Until Dec 2026 this
 * series was read from a hand-made extract on one laptop and stopped at 2023;
 * read from the API it follows each April's edition on its own.
 *
 * Terms: OECD Terms and Conditions, section 3 — data may be used "for any
 * purpose, even for commercial use", with credit to the OECD.
 */
import { parseCsvObjects } from './lib/csv.mjs';
import { writeDataset, round } from './lib/datasets.mjs';
import { repoRegions } from './lib/geo.mjs';

const FIRST_YEAR = 2016;
const URL = 'https://sdmx.oecd.org/public/rest/data/OECD.CTP.TPS,DSD_TAX_WAGES_COMP@DF_TW_COMP,/'
  + `.AV_TW.PT_COS_LB.S_C0.AW100._Z.A?startPeriod=${FIRST_YEAR}&dimensionAtObservation=AllDimensions`;

const geo = await repoRegions();
// The API answers XML unless asked for CSV, and has bad minutes: three tries.
let text = '';
for (let i = 1; ; i++) {
  try {
    const res = await fetch(URL, { headers: { Accept: 'application/vnd.sdmx.data+csv; charset=utf-8' } });
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    text = await res.text();
    break;
  } catch (e) {
    if (i >= 3) throw new Error(`OECD Taxing Wages: ${e.message}`);
    await new Promise((r) => setTimeout(r, 3000 * i));
  }
}
if (!text || !text.startsWith('DATAFLOW')) throw new Error('OECD Taxing Wages: not an SDMX-CSV answer');

const rows = [];
const seen = new Set();
for (const r of parseCsvObjects(text)) {
  const iso = r.REF_AREA, year = r.TIME_PERIOD, v = Number(r.OBS_VALUE);
  if (r.MEASURE !== 'AV_TW' || r.HOUSEHOLD_TYPE !== 'S_C0' || r.INCOME_PRINCIPAL !== 'AW100') continue;
  if (!/^[A-Z]{3}$/.test(iso) || !geo.has(iso) || r.OBS_VALUE === '' || !Number.isFinite(v)) continue; // OECD average and other aggregates
  const k = `${iso} ${year}`;
  if (seen.has(k)) throw new Error(`OECD Taxing Wages: two values for ${k}`);
  seen.add(k);
  rows.push({ ...geo.describe(iso), period: String(year), value: round(v, 1), iso });
}
rows.sort((a, b) => a.entity.localeCompare(b.entity) || a.period.localeCompare(b.period));
const years = [...new Set(rows.map((r) => r.period))].sort();
console.log(`OECD Taxing Wages: ${rows.length} country-years, ${new Set(rows.map((r) => r.iso)).size} countries, ${years[0]}–${years.at(-1)}`);

await writeDataset('macro', 'oecd-oecd-taxwedge', {
  title: 'Tax Wedge (single, avg wage) (OECD)',
  summary: `Income tax plus employee and employer social security contributions, minus cash benefits, as a share of what the worker costs the employer: a single person without children on the average wage. OECD Taxing Wages, ${years[0]}–${years.at(-1)}. Compulsory payments that the OECD does not class as taxes (Colombia's pension and health contributions, for one) are left out, so a country that relies on them reads lower than its workers feel.`,
  unit: '% of labour cost',
  valueLabel: 'Tax Wedge (single, avg wage)',
  changeMode: 'pp',
  source: 'OECD Taxing Wages',
  license: 'OECD terms — public data',
  url: 'https://www.oecd.org/en/data/datasets/taxing-wages.html',
  parsedAt: new Date().toISOString().slice(0, 10),
}, rows);
