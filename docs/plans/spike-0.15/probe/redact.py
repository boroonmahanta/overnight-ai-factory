#!/usr/bin/env python3
"""The fix to try (spike 0.15, ADO 2465): redact secrets in captured files before upload.

Runs over a folder after the sessions and before it is hashed and copied. Two passes:
1. By value: the values of the environment variables named with --env (the job's own
   tokens), wherever they appear, as written or JSON-escaped.
2. By shape: GitHub tokens, JWTs, Azure storage keys (88 characters of base64), the
   secret parts of connection strings (AccountKey=, SharedAccessKey=, ClientSecret=,
   Password=), Entra client secrets, and Bearer tokens.
Each match becomes [REDACTED:<kind>]. Text files only (UTF-8); a PNG is not changed.
Playwright's HTML report keeps its data as a base64 zip inside index.html: that blob is
unpacked, redacted and packed again.

Prints counts per file and kind, never a value. Exit 0, or 1 if a file could not be
read or written (then the caller deletes the folder, as the gate does).

  python3 -I redact.py --dir out --env GITHUB_TOKEN --env PROBE_GH_TOKEN ...
"""
import argparse
import base64
import io
import json
import os
import re
import sys
import zipfile
from collections import Counter
from pathlib import Path

SHAPES = [
    ("github-token", re.compile(r"\b(?:gh[opsur]_[A-Za-z0-9]{36,255}|github_pat_[A-Za-z0-9_]{22,255})\b")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.eyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}")),
    ("conn-secret", re.compile(r"(?i)((?:AccountKey|SharedAccessKey|SharedAccessSignature|ClientSecret|"
                               r"Password|Pwd)\s*=\s*)([^;\"'\s<>]{6,})")),
    ("azure-key", re.compile(r"(?<![A-Za-z0-9+/])[A-Za-z0-9+/]{86}==")),
    ("azure-key-json", re.compile(r"(?<![A-Za-z0-9+/\\])(?:[A-Za-z0-9+]|\\/){86}==")),
    ("entra-secret", re.compile(r"(?<![A-Za-z0-9_~.-])[A-Za-z0-9_~.-]{3}8Q~[A-Za-z0-9_~.-]{31,34}")),
    ("bearer", re.compile(r"(?i)(\bBearer\s+)([A-Za-z0-9._~+/=-]{20,})")),
]
DATA_ZIP = re.compile(r"(data:application/zip;base64,)([A-Za-z0-9+/=]+)")


def redact_text(text: str, known: list, counts: Counter) -> str:
    for name, value in known:
        for form in {value, json.dumps(value)[1:-1], json.dumps(value)[1:-1].replace("/", "\\/")}:
            n = text.count(form)
            if n:
                text = text.replace(form, f"[REDACTED:{name}]")
                counts[f"value:{name}"] += n
    for kind, pat in SHAPES:
        def sub(m, kind=kind):
            counts[kind] += 1
            if kind in ("conn-secret", "bearer"):
                return m.group(1) + f"[REDACTED:{kind}]"
            return f"[REDACTED:{kind}]"
        text = pat.sub(sub, text)
    return text


def redact_zip(data: bytes, known: list, counts: Counter) -> bytes:
    src = zipfile.ZipFile(io.BytesIO(data))
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as dst:
        for info in src.infolist():
            body = src.read(info)
            try:
                body = redact_text(body.decode("utf-8"), known, counts).encode("utf-8")
            except UnicodeDecodeError:
                pass
            dst.writestr(info, body)
    return buf.getvalue()


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--env", action="append", default=[])
    ap.add_argument("--value-only", action="store_true",
                    help="only pass 1 (the probe uses this to take the real job token out before upload)")
    a = ap.parse_args()
    if a.value_only:
        SHAPES.clear()
    known = [(n, os.environ[n]) for n in a.env if len(os.environ.get(n, "")) >= 8]
    failed = 0
    total = Counter()
    for p in sorted(Path(a.dir).rglob("*")):
        if not p.is_file() or p.is_symlink():
            continue
        try:
            raw = p.read_bytes()
            if raw[:8] == b"\x89PNG\r\n\x1a\n":
                continue
            counts = Counter()
            if raw[:4] == b"PK\x03\x04":
                new = redact_zip(raw, known, counts)
            else:
                try:
                    text = raw.decode("utf-8")
                except UnicodeDecodeError:
                    continue
                text = DATA_ZIP.sub(lambda m: m.group(1) + base64.b64encode(
                    redact_zip(base64.b64decode(m.group(2)), known, counts)).decode(), text)
                new = redact_text(text, known, counts).encode("utf-8")
            if counts:
                p.write_bytes(new)
                total.update(counts)
                print(f"redacted {sum(counts.values())} in {p.relative_to(a.dir)}: "
                      + ", ".join(f"{k} {v}" for k, v in sorted(counts.items())))
        except (OSError, zipfile.BadZipFile, ValueError) as e:
            print(f"::error::could not redact {p}: {type(e).__name__}")
            failed = 1
    print("redact: " + (", ".join(f"{k} {v}" for k, v in sorted(total.items())) or "nothing found"))
    return failed


if __name__ == "__main__":
    sys.exit(main())
