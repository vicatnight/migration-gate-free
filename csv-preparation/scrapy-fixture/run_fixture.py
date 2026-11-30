"""Crawl only our in-process localhost fixture, retain raw native CSV and prepare a copy."""
import csv
import hashlib
import json
import subprocess
import threading
from collections import Counter
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
request_log = []
paths = ["/new", "/missing", "/noindex", "/header-noindex", "/canonical-mismatch", "/redirect"]


class Handler(BaseHTTPRequestHandler):
    def log_message(self, *_args):
        pass

    def do_GET(self):
        path = urlsplit(self.path).path
        status = 301 if path == "/redirect" else 404 if path == "/missing" else 200
        if path not in paths + ["/", "/robots.txt"]:
            status = 404
        headers = {}
        if path == "/robots.txt":
            body = "User-agent: *\nAllow: /\n"
            content_type = "text/plain"
        else:
            head = ""
            if path == "/noindex":
                head += '<meta name="robots" content="noindex, follow">'
            if path == "/header-noindex":
                headers["X-Robots-Tag"] = "noindex"
            if path == "/redirect":
                headers["Location"] = base_url + "/new"
            if path in ["/new", "/noindex", "/header-noindex", "/canonical-mismatch"]:
                canonical = "/new?source=canonical,example" if path == "/canonical-mismatch" else path
                head += '<link rel="canonical" href="' + base_url + canonical + '">'
            links = "".join('<a href="' + p + '">' + p + '</a>' for p in paths) if path == "/" else ""
            body = '<!doctype html><html><head><title>Controlled fixture</title>' + head + '</head><body>' + links + '</body></html>'
            content_type = "text/html; charset=utf-8"
        payload = body.encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(payload)))
        for name, value in headers.items():
            self.send_header(name, value)
        self.end_headers()
        self.wfile.write(payload)
        request_log.append({"path": path, "status": status})


server = ThreadingHTTPServer(("127.0.0.1", 0), Handler)
base_url = "http://127.0.0.1:" + str(server.server_port)
thread = threading.Thread(target=server.serve_forever, daemon=True)
thread.start()
try:
    with (ROOT / "scrapy.log").open("w") as log:
        result = subprocess.run([
            str(ROOT / "venv/bin/scrapy"), "runspider", str(ROOT / "fixture_spider.py"),
            "-a", "base_url=" + base_url, "-O", str(ROOT / "crawl-observed.csv") + ":csv",
        ], cwd=ROOT, stdout=log, stderr=log, timeout=90)
    if result.returncode:
        raise RuntimeError("Scrapy failed; inspect local log")
finally:
    server.shutdown()
    server.server_close()
    thread.join(timeout=2)
    (ROOT / "requests.json").write_text(json.dumps(request_log, indent=2) + "\n")

with (ROOT / "crawl-observed.csv").open(newline="") as f:
    rows = list(csv.DictReader(f))
observed = {urlsplit(r["url"]).path: int(r["observed_status"]) for r in rows}
expected = {"/": 200, **{p: 301 if p == "/redirect" else 404 if p == "/missing" else 200 for p in paths}}
assert observed == expected and len(rows) == 7, observed
assert Counter(r["path"] for r in request_log) == Counter(["/robots.txt", "/", *paths]), request_log
assert next(r for r in rows if r["url"].endswith("/noindex"))["meta_robots"] == "noindex, follow"
assert next(r for r in rows if r["url"].endswith("/header-noindex"))["x_robots_tag"] == "noindex"
assert next(r for r in rows if r["url"].endswith("/redirect"))["location"] == base_url + "/new"

mapping = {"url": "Address", "observed_status": "Status Code", "meta_robots": "Meta Robots 1", "x_robots_tag": "X-Robots-Tag 1", "canonical_url": "Canonical Link Element 1"}
with (ROOT / "crawl-prepared.csv").open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=list(mapping.values()))
    writer.writeheader()
    for row in rows:
        writer.writerow({target: row[source] for source, target in mapping.items()})
with (ROOT / "redirect-map.csv").open("w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["Source", "Target", "Status"])
    writer.writerows([[base_url + "/legacy-" + str(i), base_url + target, 301] for i, target in enumerate(paths, 1)])
summary = {"crawler": "Scrapy2.20.0", "custom_original_spider": True, "base_url": base_url, "observed_rows": len(rows), "request_count": len(request_log), "statuses": observed, "redirects_followed": False, "raw_export": "Native Scrapy CsvItemExporter; custom spider fields", "prepared_copy": "Header mapping only, values preserved; Location excluded because this is a destination response snapshot, not a map", "fixture": "AI-authored controlled localhost site, not a customer or real migration", "sha256": {name: hashlib.sha256((ROOT / name).read_bytes()).hexdigest() for name in ["crawl-observed.csv", "crawl-prepared.csv", "redirect-map.csv", "fixture_spider.py", "requirements-lock.txt", "free_checker.html"]}}
(ROOT / "crawl-evidence.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary))
