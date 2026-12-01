// Fixed synthetic evidence probe; no network, spreadsheet, or arbitrary CSV input.
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';

const artifact = new URL('../free_checker.html', import.meta.url);
const html = fs.readFileSync(artifact, 'utf8');
const expected = 'd0e89e0f63738fa2c068aa1cee029b54e752604fa8964c1de6d082b0d0a14f21';
const actual = createHash('sha256').update(html).digest('hex');
if (actual !== expected) throw new Error('This probe targets the documented 1.0.5 file. Recheck the source before adapting it.');
const start = html.indexOf('<script>') + '<script>'.length;
const end = html.indexOf('const EDITION=');
const context = { URL };
vm.createContext(context);
vm.runInContext(html.slice(start, end), context, { timeout: 1000 });
const { analyze, csvExport } = context;

const result = analyze('Source,Target,Status\n=1+1,https://new.example/a,301');
const finding = result.issues.find(x => x.code === 'INVALID_URL');
assert.ok(finding);
assert.equal(result.validRows, 0);
assert.equal(finding.source, '=1+1');
const serialized = csvExport([['Check', 'Source'], [finding.code, finding.source]]);
assert.equal(serialized, '"Check","Source"\r\n"INVALID_URL","\'=1+1"');
assert.equal(finding.source, '=1+1');
console.log(JSON.stringify({ version: result.version, assertionsPassed: 5, serialized,
  scope: 'Pure functions and a two-column probe excerpt only; no download button or spreadsheet execution.' }, null, 2));
