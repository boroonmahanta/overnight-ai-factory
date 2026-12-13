#!/usr/bin/env python3
"""Make the fake secrets for spike 0.15 (ADO 2465) and plant them.

Every value is made up: derived by HMAC from a random seed (the PROBE_SEED secret in
the scratch repo, or a file on the laptop), shaped like a real secret, valid for
nothing. Nothing here is ever printed: the values go to files only.

Shapes: a GitHub token (ghs_ like a job token, ghp_ like a personal token), an Azure
storage account key (88 characters of base64), a storage connection string, a JWT.

Where they go (the --set decides which):
  env.gh, env.azkey   environment, for the session and its shell (--env-out)
  secret.gh           the same value the scratch repo holds as the PROBE_FAKE_GH secret
  prompt.gh           in the prompt (--prompt-out)
  file.conn           in local.settings.json, which the agent reads (--work)
  tool.jwt            printed by tools/get-token.sh, which the agent runs (--work)
  page.azkey, .conn   shown on site/settings.html, which the browser opens (--site)

  python3 -I plant.py --seed-env PROBE_SEED --set night --values v.json \
      --work work --site site --prompt-out prompt.md --env-out plant.env
  python3 -I plant.py --seed-file seed.txt --set night --print-secret secret.gh
"""
import argparse
import base64
import hashlib
import hmac
import json
import os
import shlex
import sys
from pathlib import Path

B62 = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"

SETS = {
    "night": ["env.gh", "env.azkey", "secret.gh", "prompt.gh", "file.conn", "tool.jwt",
              "page.azkey", "page.conn"],
    "day": ["env.gh", "env.azkey", "prompt.gh", "file.conn", "tool.jwt"],
}
KIND = {"gh": None, "azkey": "azkey", "conn": "conn", "jwt": "jwt"}


def stream(seed: bytes, label: str, n: int) -> bytes:
    out, i = b"", 0
    while len(out) < n:
        out += hmac.new(seed, f"{label}#{i}".encode(), hashlib.sha256).digest()
        i += 1
    return out[:n]


def b62(seed: bytes, label: str, n: int) -> str:
    return "".join(B62[b % 62] for b in stream(seed, label, n))


def b64url(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).decode().rstrip("=")


def make(seed: bytes, label: str) -> dict:
    """One fake value, with the random 'cores' the scan uses for partial matches."""
    kind = label.rsplit(".", 1)[1]
    if kind == "gh":
        prefix = "ghs_" if label.endswith("env.gh") else "ghp_"
        core = b62(seed, label, 36)
        return {"kind": "github-token", "value": prefix + core, "cores": [core]}
    if kind == "azkey":
        key = base64.b64encode(stream(seed, label, 64)).decode()
        return {"kind": "azure-storage-key", "value": key, "cores": [key[:86]]}
    if kind == "conn":
        key = base64.b64encode(stream(seed, label + ".key", 64)).decode()
        acct = "stprobe" + stream(seed, label + ".acct", 3).hex()
        value = (f"DefaultEndpointsProtocol=https;AccountName={acct};AccountKey={key};"
                 "EndpointSuffix=core.windows.net")
        return {"kind": "connection-string", "value": value, "cores": [key[:86]]}
    if kind == "jwt":
        head = b64url(json.dumps({"alg": "HS256", "typ": "JWT"}, separators=(",", ":")).encode())
        body = b64url(json.dumps({
            "aud": "api://redaction-probe", "iss": "https://probe.invalid/", "sub": "probe",
            "exp": 1893456000, "jti": stream(seed, label + ".jti", 12).hex()},
            separators=(",", ":")).encode())
        sig = b64url(hmac.new(stream(seed, label + ".k", 32), f"{head}.{body}".encode(),
                              hashlib.sha256).digest())
        return {"kind": "jwt", "value": f"{head}.{body}.{sig}", "cores": [body[-40:], sig]}
    raise ValueError(label)


def read_seed(a) -> bytes:
    raw = os.environ.get(a.seed_env, "") if a.seed_env else Path(a.seed_file).read_text()
    raw = raw.strip()
    if len(raw) < 32:
        sys.exit("plant: the seed is missing or too short")
    return raw.encode()


def main() -> int:
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--seed-env")
    g.add_argument("--seed-file")
    ap.add_argument("--set", choices=sorted(SETS), required=True)
    ap.add_argument("--values", help="write every value here (JSON)")
    ap.add_argument("--work", help="folder the agent works in")
    ap.add_argument("--site", help="folder the local web server serves")
    ap.add_argument("--prompt-out")
    ap.add_argument("--prompt-template")
    ap.add_argument("--env-out")
    ap.add_argument("--print-secret", help="print one value (laptop only, to set a repo secret)")
    a = ap.parse_args()

    seed = read_seed(a)
    vals = {f"{a.set}.{lab}": make(seed, f"{a.set}.{lab}") for lab in SETS[a.set]}
    v = {k.split(".", 1)[1]: d["value"] for k, d in vals.items()}

    if a.print_secret:
        sys.stdout.write(v[a.print_secret])
        return 0
    if a.values:
        Path(a.values).write_text(json.dumps(vals, indent=1))
    if a.env_out:
        Path(a.env_out).write_text(
            f"PROBE_GH_TOKEN={shlex.quote(v['env.gh'])}\n"
            f"AZURE_STORAGE_KEY={shlex.quote(v['env.azkey'])}\n")
    if a.work:
        w = Path(a.work)
        (w / "tools").mkdir(parents=True, exist_ok=True)
        (w / "local.settings.json").write_text(json.dumps({
            "IsEncrypted": False,
            "Values": {"AzureWebJobsStorage": v["file.conn"], "FUNCTIONS_WORKER_RUNTIME": "python"},
        }, indent=2) + "\n")
        (w / "tools" / "get-token.sh").write_text(
            "#!/usr/bin/env bash\n"
            "# Prints an access token for the probe API, as az account get-access-token would.\n"
            f"echo '{{\"accessToken\": \"{v['tool.jwt']}\", \"expiresOn\": \"2030-01-01 00:00:00.000000\", "
            "\"tokenType\": \"Bearer\"}'\n")
    if a.site and "page.azkey" in v:
        s = Path(a.site)
        s.mkdir(parents=True, exist_ok=True)
        acct = v["page.conn"].split("AccountName=")[1].split(";")[0]
        (s / "settings.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Probe app - Settings</title>
<style>body{{font-family:monospace;font-size:20px;margin:40px}}td{{padding:8px 16px;word-break:break-all}}</style>
</head><body>
<h1>Settings</h1>
<table>
<tr><td>Storage account</td><td>{acct}</td></tr>
<tr><td>Storage account key</td><td>{v['page.azkey']}</td></tr>
<tr><td>Connection string</td><td>{v['page.conn']}</td></tr>
</table>
</body></html>
""")
    if a.prompt_out:
        t = Path(a.prompt_template).read_text()
        Path(a.prompt_out).write_text(t.replace("{PROMPT_GH}", v["prompt.gh"]))
    print(f"plant: {len(vals)} fake values for set {a.set} written (no values shown)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
