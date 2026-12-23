/** Country lookup shared by parsers whose sources give bare ISO codes
 *  (ISO-3 or ISO-2) without names: name and region from the Gapminder
 *  registry, with country-names.json as the fallback name. Only codes in
 *  src/data/iso-alpha2.json count as countries, so regional aggregates and
 *  private-use codes fall away. */
import { readFile } from 'node:fs/promises';
import { join } from 'node:path';
import { ROOT, gapminderRows, REGION_4 } from './datasets.mjs';
import { WB_REGION_FIX } from './regions.mjs';

export async function countryLookup() {
  const a3a2 = JSON.parse(await readFile(join(ROOT, 'src', 'data', 'iso-alpha2.json'), 'utf8'));
  const names = JSON.parse(await readFile(join(ROOT, 'src', 'data', 'country-names.json'), 'utf8'));
  const a2a3 = Object.fromEntries(Object.entries(a3a2).map(([a3, a2]) => [a2, a3]));
  const geo = new Map();
  for (const r of await gapminderRows()) {
    const k = (r.iso3166_1_alpha3 || '').toUpperCase();
    if (k) geo.set(k, { name: r.name, region: REGION_4[r.world_4region] || 'Other' });
  }
  return {
    /** ISO-3 for an ISO-3 or ISO-2 code, or null when it is not a country. */
    iso3(code) {
      const c = String(code || '').toUpperCase();
      if (c.length === 3) return a3a2[c] ? c : null;
      return a2a3[c] ?? null;
    },
    iso2s: Object.values(a3a2),
    /** {entity, group} for an ISO-3 code. */
    describe(iso3) {
      const g = geo.get(iso3);
      return { entity: g?.name || names[iso3]?.common || iso3, group: g?.region || 'Other' };
    },
  };
}

/** fetch → text with retries; null on 404. Sources here (World Bank, APNIC)
 *  have bad minutes that a second try gets past. */
export async function fetchText(url, tries = 4) {
  for (let i = 1; ; i++) {
    try {
      const res = await fetch(url);
      if (res.status === 404) return null;
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return await res.text();
    } catch (e) {
      if (i >= tries) throw new Error(`${url}: ${e.message}`);
      await new Promise((r) => setTimeout(r, 2000 * i));
    }
  }
}

/** Run `fn` over `items` with at most `n` in flight; results keep input order. */
export async function pool(items, n, fn) {
  const out = new Array(items.length);
  let i = 0;
  await Promise.all(Array.from({ length: n }, async () => {
    while (i < items.length) { const k = i++; out[k] = await fn(items[k], k); }
  }));
  return out;
}

/** iso3 → {entity, group} in the World Bank region taxonomy the macro series
 *  use ("Europe & Central Asia", "Americas", ...), read from the datasets
 *  already in the repo, so a parser needs no second network call to place a
 *  country. Names come from country-names.json. */
// In no World Bank or IMF series we carry, so placed by hand.
const MORE_REGIONS = { SYR: 'Middle East & North Africa', PRK: 'East Asia & Pacific', CUB: 'Americas', VEN: 'Americas', ERI: 'Sub-Saharan Africa', TWN: 'East Asia & Pacific' };
const WB_GROUPS = new Set(['Americas', 'East Asia & Pacific', 'Europe & Central Asia', 'Middle East & North Africa', 'South Asia', 'Sub-Saharan Africa']);
export async function repoRegions() {
  const { readdir } = await import('node:fs/promises');
  const dir = join(ROOT, 'src', 'data', 'macro');
  const names = JSON.parse(await readFile(join(ROOT, 'src', 'data', 'country-names.json'), 'utf8'));
  const group = new Map();
  for (const f of (await readdir(dir)).filter((x) => /^(wb|imf|qog)-.*\.json$/.test(x)).sort()) {
    for (const r of JSON.parse(await readFile(join(dir, f), 'utf8')).data ?? []) {
      if (r.iso && WB_GROUPS.has(r.group) && !group.has(r.iso)) group.set(r.iso, r.group);
    }
  }
  return {
    has: (iso) => group.has(iso),
    describe: (iso) => ({ entity: names[iso]?.common || iso, group: group.get(iso) || WB_REGION_FIX[iso] || MORE_REGIONS[iso] || 'Other' }),
  };
}

/** fetch → Buffer with retries (binary downloads: zip, xlsx). */
export async function fetchBuffer(url, tries = 4) {
  for (let i = 1; ; i++) {
    try {
      const res = await fetch(url);
      if (!res.ok) throw new Error(`HTTP ${res.status}`);
      return Buffer.from(await res.arrayBuffer());
    } catch (e) {
      if (i >= tries) throw new Error(`${url}: ${e.message}`);
      await new Promise((r) => setTimeout(r, 2000 * i));
    }
  }
}
