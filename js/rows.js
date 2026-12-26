/**
 * CityMETER · Non-bank — the listings as the file keeps them, a column at a time (scripts/build-data.py `pack`), read back
 * into one object a listing. A file that already holds `rows` is returned as it is. Pure: the page, the tests and the
 * family's market build read the listings through here.
 */
export function unpackRows(data) {
  if (!data?.packed) return data;
  const {packed, ...rest} = data, names = Object.keys(packed.cols), rows = new Array(packed.n);
  const read = names.map(k => { const c = packed.cols[k]; return 'c' in c ? () => c.c : c.i ? i => c.d[c.i[i]] : c.x ? i => (c.x[i] == null ? null : c.x[i] / 1e6) : i => c.v[i]; });
  for (let i = 0; i < packed.n; i++) { const r = {}; for (let j = 0; j < names.length; j++) r[names[j]] = read[j](i); rows[i] = r; }
  return {...rest, rows};
}
