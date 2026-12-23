/**
 * Penn World Table → labour productivity: output-side real GDP per hour
 * worked, by country and year.
 *
 *   node scripts/parse_pwt.mjs
 *
 * Source: the PWT workbook on DataverseNL (CC BY 4.0), found through the
 * dataset's own file list so that a re-issued file is picked up. A new major
 * version gets a new DOI: change DOI and VERSION together, and check the
 * price base in the Legend sheet (10.01 was 2017 US$, 11.0 is 2021 US$).
 *
 * value = rgdpo / (emp × avh): rgdpo in millions of PPP dollars, emp in
 * millions of persons engaged, avh in hours a year. Countries without hours
 * data have no value.
 */
import { writeDataset, round } from './lib/datasets.mjs';
import { fetchBuffer, fetchText, repoRegions } from './lib/geo.mjs';
import { xlsxRows } from './lib/xlsx.mjs';

const DOI = 'doi:10.34894/FABVLR';
const VERSION = '11.0';
const WORKBOOK = 'pwt110.xlsx';
const PRICE_BASE = '2021US$';
const FIRST_YEAR = 2016;

const meta = JSON.parse(await fetchText(`https://dataverse.nl/api/datasets/:persistentId/?persistentId=${DOI}`));
const file = meta.data.latestVersion.files.find((f) => f.dataFile.filename === WORKBOOK);
if (!file) throw new Error(`PWT: ${WORKBOOK} is not in ${DOI}`);
const buf = await fetchBuffer(`https://dataverse.nl/api/access/datafile/${file.dataFile.id}`);

const legend = xlsxRows(buf, 'Legend').find((r) => r && r[0] === 'rgdpo');
if (!legend || !String(legend[1]).includes(PRICE_BASE)) throw new Error(`PWT: rgdpo is no longer in ${PRICE_BASE} (${legend?.[1]})`);

const sheet = xlsxRows(buf, 'Data');
const h = sheet[0];
const col = (n) => { const i = h.indexOf(n); if (i < 0) throw new Error(`PWT: no column ${n}`); return i; };
const [cIso, cYear, cGdp, cEmp, cAvh] = ['countrycode', 'year', 'rgdpo', 'emp', 'avh'].map(col);

const geo = await repoRegions();
const rows = [];
for (const r of sheet.slice(1)) {
  const iso = r[cIso], year = Number(r[cYear]);
  const gdp = Number(r[cGdp]), emp = Number(r[cEmp]), avh = Number(r[cAvh]);
  if (!iso || year < FIRST_YEAR || !(gdp > 0) || !(emp > 0) || !(avh > 0)) continue;
  rows.push({ ...geo.describe(iso), period: String(year), value: round(gdp / (emp * avh), 1), iso });
}
rows.sort((a, b) => a.entity.localeCompare(b.entity) || a.period.localeCompare(b.period));
const years = [...new Set(rows.map((r) => r.period))].sort();
console.log(`PWT ${VERSION}: ${rows.length} country-years, ${new Set(rows.map((r) => r.iso)).size} countries, ${years[0]}–${years.at(-1)}`);

await writeDataset('macro', 'pwt-pwt-gdp-per-hour', {
  title: 'Labour Productivity (GDP per hour) (PWT)',
  summary: `Real GDP produced per hour worked, in PPP dollars at 2021 prices, so an hour in one country compares with an hour in another. Penn World Table ${VERSION}, ${years[0]}–${years.at(-1)}. Only countries with hours-worked data are included; the figure divides output-side real GDP by persons engaged times their average annual hours.`,
  method: 'rgdpo / (emp × avh) from the PWT main file: output-side real GDP at chained PPPs (2021 US$), persons engaged, average annual hours worked.',
  unit: '2021 intl$/hr',
  valueLabel: 'Labour Productivity (GDP per hour)',
  changeMode: 'pct',
  source: `Penn World Table ${VERSION}`,
  license: 'CC BY 4.0',
  url: 'https://www.rug.nl/ggdc/productivity/pwt/',
  parsedAt: new Date().toISOString().slice(0, 10),
}, rows);
