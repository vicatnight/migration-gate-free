"""Fixed benign CSV consumer probe for Linux, Python 3, Node.js 18+ and Calc.

Reads the pinned local application; writes only to a new temporary directory.
No arbitrary CSV inputs, downloads, external formulas or macros are accepted.
"""
import datetime
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile

SOURCE = Path(__file__).resolve().parents[2] / "free_checker.html"
EXPECTED = "d0e89e0f63738fa2c068aa1cee029b54e752604fa8964c1de6d082b0d0a14f21"
FILTER = "Text - txt - csv (StarCalc)"
OFFICE = "{urn:oasis:names:tc:opendocument:xmlns:office:1.0}"
TABLE = "{urn:oasis:names:tc:opendocument:xmlns:table:1.0}"
NODE = r"""
const fs=require('node:fs'), vm=require('node:vm'), assert=require('node:assert/strict');
const html=fs.readFileSync(process.argv[1],'utf8');
assert.equal(require('node:crypto').createHash('sha256').update(html).digest('hex'),process.argv[2]);
const context={URL}; vm.createContext(context);
vm.runInContext(html.slice(html.indexOf('<script>')+8,html.indexOf('const EDITION=')),context,{timeout:1000});
const result=context.analyze('Source,Target,Status\n=1+1,https://new.example/a,301');
const finding=result.issues.find(x=>x.code==='INVALID_URL');
assert.equal(result.validRows,0); assert.equal(finding.source,'=1+1');
const escaped=context.csvExport([['Check','Source'],[finding.code,finding.source]]);
assert.equal(escaped,'"Check","Source"\r\n"INVALID_URL","\'=1+1"');
console.log(JSON.stringify({version:result.version,escaped}));
"""
PROFILE = '''<?xml version="1.0" encoding="UTF-8"?>
<oor:items xmlns:oor="http://openoffice.org/2001/registry">
<item oor:path="/org.openoffice.Office.Common/Security/Scripting">
<prop oor:name="MacroSecurityLevel" oor:op="fuse"><value>3</value></prop>
<prop oor:name="DisableMacrosExecution" oor:op="fuse"><value>true</value></prop>
</item></oor:items>'''


def options(formulas=True, text=False, quoted=False):
    return ",".join([
        "44", "34", "76", "1", "1/2/2/2" if text else "", "1033",
        "true" if quoted else "false", "false", "true", "false", "false",
        "0", "true" if formulas else "false",
    ])


def main():
    if os.name != "posix" or not all(shutil.which(x) for x in ("node", "soffice")):
        raise SystemExit("This probe requires a POSIX environment, Node.js 18+ and LibreOffice Calc; tested on Debian 12.")
    if hashlib.sha256(SOURCE.read_bytes()).hexdigest() != EXPECTED:
        raise SystemExit("Application hash changed: review this fixed 1.0.5 probe before adapting it.")
    fixture = json.loads(subprocess.check_output(
        ["node", "-e", NODE, str(SOURCE), EXPECTED], text=True, timeout=5))
    version = subprocess.check_output(["soffice", "--version"], text=True, timeout=10).strip()
    base = Path(tempfile.mkdtemp(prefix="migration-gate-calc-"))
    print("Evidence directory:", base, flush=True)
    (base / "control.csv").write_bytes(b'"Check","Source"\r\n"INVALID_URL","=1+1"')
    (base / "escaped.csv").write_bytes(fixture["escaped"].encode("utf8"))
    records = []

    def convert(name, source, infilter=None, csv=False):
        folder = base / name
        folder.mkdir()
        with tempfile.TemporaryDirectory(prefix="profile-", dir=base) as profile_dir:
            profile = Path(profile_dir)
            (profile / "user").mkdir()
            (profile / "user/registrymodifications.xcu").write_text(PROFILE, encoding="utf8")
            command = ["soffice", "-env:UserInstallation=" + profile.as_uri(),
                       "--headless", "--nologo", "--nodefault", "--norestore", "--nolockcheck"]
            if infilter is not None:
                command += ["--infilter=" + FILTER + ":" + infilter]
            command += ["--convert-to", "csv:" + FILTER + ":" + options() if csv else "ods",
                        "--outdir", str(folder), str(source)]
            process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                       text=True, start_new_session=True)
            try:
                stdout, stderr = process.communicate(timeout=25)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.communicate()
                raise RuntimeError("Conversion timed out: " + name)
            record = dict(name=name, command=command, returncode=process.returncode,
                          stdout=stdout, stderr=stderr)
            (folder / "command.json").write_text(json.dumps(record, indent=2) + "\n")
            if process.returncode:
                raise RuntimeError(record)
        target = folder / (source.stem + (".csv" if csv else ".ods"))
        if csv:
            record["csv_utf8"] = target.read_bytes().decode("utf8")
        else:
            with zipfile.ZipFile(target) as archive:
                xml = archive.read("content.xml")
            (folder / "content.xml").write_bytes(xml)
            cells = ET.fromstring(xml).findall(".//" + TABLE + "table-row/" + TABLE + "table-cell")
            assert len(cells) == 4, "Unexpected fixed-fixture cell shape"
            cell = cells[3]
            record["B2"] = {"attributes": cell.attrib, "text": "".join(cell.itertext())}
        records.append(record)
        return target

    convert("control-formulas", base / "control.csv", options())
    escaped = convert("escaped-formulas", base / "escaped.csv", options())
    convert("control-text-columns", base / "control.csv", options(text=True))
    convert("control-formulas-disabled", base / "control.csv", options(formulas=False))
    convert("control-quoted-text", base / "control.csv", options(quoted=True))
    saved = convert("escaped-save-csv", escaped, csv=True)
    convert("escaped-reopen", saved, options())
    report = {"at_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
              "version": version, "source_sha256": EXPECTED, "records": records,
              "scope": "One harmless two-column fixture and explicit filters; no GUI, Excel, Sheets, locale matrix or six-column download-path test."}
    # Preserve actual results even when a different consumer version fails an assertion.
    (base / "results.json").write_text(json.dumps(report, indent=2) + "\n")
    by_name = {r["name"]: r for r in records}
    control = by_name["control-formulas"]["B2"]
    assert control["attributes"].get(TABLE + "formula") == "of:=1+1"
    assert control["attributes"].get(OFFICE + "value") == "2"
    for name in ("escaped-formulas", "escaped-reopen", "control-text-columns",
                 "control-formulas-disabled", "control-quoted-text"):
        cell = by_name[name]["B2"]
        assert TABLE + "formula" not in cell["attributes"], name
        assert cell["attributes"].get(OFFICE + "value-type") == "string", name
        assert cell["text"] == ("'=1+1" if name.startswith("escaped") else "=1+1"), name
    print(json.dumps({"version": version, "conversions": len(records),
                      "assertions": "passed", "results": str(base / "results.json")}, indent=2))


if __name__ == "__main__":
    main()
