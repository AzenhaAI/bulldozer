/**
 * BIS total credit statistics → credit to the private non-financial sector,
 * to households and to general government, % of GDP, by country and year.
 *
 *   node scripts/parse_bis.mjs
 *
 * Source: the BIS bulk download for the "Total credit" data set (WS_TC), a
 * zipped flat CSV, no key. BIS terms allow reuse with attribution
 * (https://www.bis.org/terms_statistics.htm).
 *
 * The series are quarterly, end of quarter. Yearly value = the year's last
 * published quarter: the year-end ratio for a finished year (as in the
 * earlier hand-made extract), the latest quarter for the running one.
 * Series: lending from all sectors, market value, adjusted for breaks.
 */
import { parseCsvObjects } from './lib/csv.mjs';
import { writeDataset, round } from './lib/datasets.mjs';
import { countryLookup, fetchBuffer, repoRegions } from './lib/geo.mjs';
import { unzip } from './lib/xlsx.mjs';

const FIRST_YEAR = 2018;
const SERIES = {
  P: { slug: 'bis-bis-credit-pnfs', label: 'Credit to Private Non-financial Sector', what: 'Borrowing by households and non-financial companies from banks, bond markets and abroad' },
  H: { slug: 'bis-bis-credit-hh', label: 'Credit to Households', what: 'Borrowing by households and the non-profit bodies serving them (mortgages, consumer credit)' },
  G: { slug: 'bis-bis-credit-gov', label: 'Credit to Government', what: 'General government debt (central, state and local government, social security funds)' },
};

const zip = unzip(await fetchBuffer('https://data.bis.org/static/bulk/WS_TC_csv_flat.zip'));
const entry = [...zip.keys()].find((n) => n.endsWith('.csv'));
if (!entry) throw new Error('BIS: no CSV in the bulk file');
const text = zip.get(entry)().toString('utf8');

const code = (s) => String(s ?? '').split(':')[0].trim();
const lookup = await countryLookup();
const geo = await repoRegions();
// sector → iso → year → [quarter, value] of the latest quarter seen
const acc = Object.fromEntries(Object.keys(SERIES).map((k) => [k, new Map()]));
let header = null;
for (const r of parseCsvObjects(text)) {
  header ??= Object.keys(r);
  const sector = code(r['TC_BORROWERS:Borrowing sector']);
  if (!acc[sector]) continue;
  if (code(r['UNIT_TYPE:Unit type']) !== '770' || code(r['TC_LENDERS:Lending sector']) !== 'A'
    || code(r['VALUATION:Valuation method']) !== 'M' || code(r['TC_ADJUST:Adjustment']) !== 'A') continue;
  const m = /^(\d{4})-Q([1-4])$/.exec(r['TIME_PERIOD:Time period or range'] ?? '');
  const raw = r['OBS_VALUE:Observation Value'];
  if (!m || Number(m[1]) < FIRST_YEAR || raw === '' || raw == null || !Number.isFinite(Number(raw))) continue;
  const iso = lookup.iso3(code(r["BORROWERS_CTY:Borrowers' country"]));
  if (!iso) continue; // euro area, G20, all reporting economies...
  const byYear = acc[sector].get(iso) ?? new Map();
  if (!byYear.has(m[1]) || Number(m[2]) > byYear.get(m[1])[0]) byYear.set(m[1], [Number(m[2]), Number(raw)]);
  acc[sector].set(iso, byYear);
}
if (!header?.includes('OBS_VALUE:Observation Value')) throw new Error('BIS: the bulk file changed its columns');

for (const [sector, cfg] of Object.entries(SERIES)) {
  const rows = [];
  const newest = [...acc[sector].values()].flatMap((m) => [...m.keys()]).sort().at(-1);
  const lastQuarter = [0, newest];
  for (const [iso, byYear] of acc[sector]) {
    for (const [year, [quarter, value]] of byYear) {
      if (quarter > lastQuarter[0] && year === lastQuarter[1]) lastQuarter[0] = quarter;
      rows.push({ ...geo.describe(iso), period: year, value: round(value, 1), iso });
    }
  }
  rows.sort((a, b) => a.entity.localeCompare(b.entity) || a.period.localeCompare(b.period));
  const years = [...new Set(rows.map((r) => r.period))].sort();
  await writeDataset('macro', cfg.slug, {
    title: `${cfg.label} (BIS)`,
    summary: `${cfg.what}, as a share of GDP. Bank for International Settlements — Credit statistics, ${years[0]}–${years.at(-1)}. The BIS publishes the figure each quarter; a year here is its year-end value, and ${newest} stands at the latest quarter out (Q${lastQuarter[0]} for most countries).`,
    method: 'The last published quarter-end ratio of each calendar year (Q4 for a finished year). BIS total credit (WS_TC): lending from all sectors, market value, adjusted for breaks, % of GDP.',
    unit: '% of GDP',
    valueLabel: cfg.label,
    changeMode: 'pp',
    source: 'Bank for International Settlements — Credit statistics',
    license: 'BIS terms — public data',
    url: 'https://www.bis.org/statistics/totcredit.htm',
    parsedAt: new Date().toISOString().slice(0, 10),
  }, rows);
}
