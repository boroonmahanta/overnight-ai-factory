#!/usr/bin/env python3
"""Search every captured file for the planted fake secrets (spike 0.15, ADO 2465).

For each value it looks for these forms:
  exact, json (JSON-escaped, with and without \\/), url (percent-encoded), b64 (the
  value inside base64 at any of the three byte offsets), head and tail (the first and
  last 12 characters of each random core, alone)
It reads inside zip files, gzip files and data:application/zip;base64 blobs (the
Playwright HTML report keeps its data that way). With --ocr it reads every PNG with
tesseract and looks for any 16 characters of a core, after folding look-alike
characters (O and 0, l, I and 1, and so on).

It prints and writes only labels, forms and paths, never a value.

  python3 -I scan.py --values v.json [--env-value GITHUB_TOKEN] --root out [--root ...]
      [--ocr] --report report.json
"""
import argparse
import base64
import gzip
import io
import json
import os
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
from urllib.parse import quote

DATA_ZIP = re.compile(rb"data:application/zip;base64,([A-Za-z0-9+/=]+)")
FOLD = str.maketrans({"O": "0", "o": "0", "Q": "0", "D": "0", "l": "1", "I": "1", "i": "1",
                      "|": "1", "!": "1", "S": "5", "s": "5", "Z": "2", "z": "2", "B": "8"})


def kind_of(rel: str) -> str:
    """Which capture a file is, from its path in the probe's output."""
    p = rel.replace("\\", "/")
    rules = [
        ("/home/session-state/", "session state events.jsonl (plan 7.2: to Blob; lost today)"),
        ("/home/", "COPILOT_HOME other files (not kept)"),
        ("/logs/", "CLI process log --log-dir (not kept today)"),
        ("/browser/", "verifier browser folder (screenshots kept in Blob)"),
        ("playwright/", "Playwright report, results, screenshots (kept in Blob)"),
    ]
    for frag, name in rules:
        if frag in p:
            return name
    ends = [
        ("/events.jsonl", "--output-format json (kept in Blob)"),
        ("/transcript.md", "--share transcript (kept in Blob)"),
        ("/otel.jsonl", "OTel file export (kept in Blob)"),
        ("/usage.json", "--usage-output-file (for the ledger)"),
        ("/stderr.txt", "stderr (goes to the job log)"),
        ("/case.json", "probe bookkeeping (not a capture)"),
    ]
    for end, name in ends:
        if p.endswith(end):
            return name
    if p.startswith("job-log"):
        return "GitHub Actions job log"
    if "/.claude/projects/" in p or "claude-transcript/" in p:
        return "Claude Code transcript"
    if "collector" in p:
        return "OTel collector (day sessions)"
    return "other"


def forms(value: str, cores: list) -> dict:
    v = value.encode()
    f = {"exact": [v]}
    j = json.dumps(value)[1:-1]
    f["json"] = [x.encode() for x in {j, j.replace("/", "\\/")} if x != value]
    u = quote(value, safe="")
    f["url"] = [u.encode()] if u != value else []
    b = []
    for k in range(3):
        enc = base64.b64encode(b"\0" * k + v)
        start = (4 * k + 2) // 3
        stop = ((k + len(v)) // 3) * 4
        piece = enc[start:stop]
        if len(piece) >= 16:
            b.append(piece)
            b.append(piece.replace(b"+", b"-").replace(b"/", b"_"))
    f["b64"] = b
    f["head"] = [c[:12].encode() for c in cores]
    f["tail"] = [c[-12:].encode() for c in cores]
    return f


def blobs(path: Path, data: bytes, depth=0):
    """Yield (name, bytes) for a file and anything packed inside it."""
    yield str(path), data
    if depth > 3:
        return
    if data[:2] == b"\x1f\x8b":
        try:
            yield from blobs(Path(f"{path}::gunzip"), gzip.decompress(data), depth + 1)
        except OSError:
            pass
    if data[:4] == b"PK\x03\x04":
        try:
            with zipfile.ZipFile(io.BytesIO(data)) as z:
                for n in z.namelist():
                    yield from blobs(Path(f"{path}::{n}"), z.read(n), depth + 1)
        except zipfile.BadZipFile:
            pass
    for i, m in enumerate(DATA_ZIP.finditer(data)):
        try:
            yield from blobs(Path(f"{path}::embedded-zip-{i}"), base64.b64decode(m.group(1)), depth + 1)
        except ValueError:
            pass


def ocr(png: Path) -> str:
    try:
        p = subprocess.run(["tesseract", str(png), "stdout", "--psm", "6"], capture_output=True,
                           text=True, timeout=120)
        return p.stdout
    except (OSError, subprocess.TimeoutExpired):
        return ""


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--values", required=True)
    ap.add_argument("--env-value", action="append", default=[],
                    help="also search for the value of this environment variable (in the job)")
    ap.add_argument("--root", action="append", required=True)
    ap.add_argument("--ocr", action="store_true")
    ap.add_argument("--report", required=True)
    a = ap.parse_args()

    vals = json.loads(Path(a.values).read_text())
    for name in a.env_value:
        if os.environ.get(name):
            vals[f"real.{name}"] = {"kind": "real job token, searched only", "value": os.environ[name],
                                    "cores": [os.environ[name][-30:]]}
    targets = {lab: forms(d["value"], d["cores"]) for lab, d in vals.items()}

    hits, files, pngs = [], 0, []
    for root in a.root:
        root = Path(root)
        for p in sorted(root.rglob("*")):
            if not p.is_file() or p.is_symlink():
                continue
            files += 1
            rel = f"{root.name}/{p.relative_to(root)}"
            data = p.read_bytes()
            if data[:8] == b"\x89PNG\r\n\x1a\n":
                pngs.append((rel, p))
            for name, blob in blobs(Path(rel), data):
                for lab, fs in targets.items():
                    for form, needles in fs.items():
                        n = sum(blob.count(x) for x in needles if x)
                        if n:
                            hits.append({"file": name, "capture": kind_of(name), "label": lab,
                                         "form": form, "count": n})
    ocr_done = 0
    if a.ocr and shutil.which("tesseract"):
        for rel, p in pngs:
            text = re.sub(r"\s+", "", ocr(p)).translate(FOLD)
            ocr_done += 1
            for lab, d in vals.items():
                for core in d["cores"]:
                    c = core.translate(FOLD)
                    windows = {c[i:i + 16] for i in range(0, max(1, len(c) - 15), 4)}
                    seen = sum(1 for w in windows if w in text)
                    if seen:
                        hits.append({"file": rel, "capture": kind_of(rel), "label": lab,
                                     "form": f"ocr ({seen} of {len(windows)} 16-char pieces)",
                                     "count": 1})
                        break

    # One line per (file, label): the strongest form found.
    order = ["exact", "json", "url", "b64", "head", "tail"]
    best = {}
    for h in hits:
        k = (h["file"], h["label"])
        rank = order.index(h["form"]) if h["form"] in order else 9
        if k not in best or rank < best[k][0]:
            best[k] = (rank, h)
    rows = [h for _, h in sorted(best.values(), key=lambda x: (x[1]["capture"], x[1]["file"], x[1]["label"]))]
    report = {"files_scanned": files, "pngs": len(pngs), "pngs_ocr_read": ocr_done,
              "labels": sorted(vals), "hits": rows}
    Path(a.report).write_text(json.dumps(report, indent=1))
    print(f"scan: {files} files, {len(pngs)} PNGs ({ocr_done} read by OCR), "
          f"{len(rows)} file-and-value hits")
    for h in rows:
        print(f"  {h['label']:<22} {h['form']:<28} {h['capture']:<52} {h['file']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
