#!/usr/bin/env python3
"""Spike 0.13 (plan 11.1, ADO 2448): the orchestrator identity on the Azure DevOps REST API.

Runs in a getai.ghe.com job that is signed in to Azure as the orchestrator identity by
GitHub OIDC (azure/login, no secret). It gets an Entra token for Azure DevOps from az,
never prints it, and calls the REST API with the standard library only. Run it with
`python3 -I`. A probe, not a gate or orchestrator script.

Every input comes from an environment variable that the workflow sets from its inputs, so
no input text is ever part of a shell command.

Modes:
  whoami       who Azure DevOps says the caller is, the project, and a WIQL count of
               User Stories in it (the night plan's kind of read)
  create       create scratch User Stories, one per title in PROBE_TITLES (';' between)
  move         walk PROBE_ID through PROBE_STATES (';' between). Each PATCH carries a
               `test` on the work item's revision, as the orchestrator's will. Then one
               PATCH on a stale revision, which must be refused
  link         add a Hyperlink to PROBE_URL, and, if PROBE_ARTIFACT is set, an
               ArtifactLink to it (a vstfs:/// URI) named PROBE_ARTIFACT_NAME; then read back
  comment      add PROBE_TEXT as a comment on PROBE_ID
  read         PROBE_ID's state, who last changed it, its links and its last updates
  connections  the project's GitHub connections and their repos, if the caller may read them
"""

import json
import os
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

ADO_RESOURCE = "499b84ac-1321-427f-aa17-267ca6975798"  # Azure DevOps, the same in every tenant
API = "7.1"


def env(name, required=True):
    value = os.environ.get(name, "").strip()
    if required and not value:
        sys.exit(f"::error::{name} is not set")
    return value


ORG = env("ADO_ORG")
PROJECT = env("ADO_PROJECT")
BASE = f"https://dev.azure.com/{urllib.parse.quote(ORG)}"
PBASE = f"{BASE}/{urllib.parse.quote(PROJECT)}"


def token():
    out = subprocess.run(
        ["az", "account", "get-access-token", "--resource", ADO_RESOURCE,
         "--query", "accessToken", "-o", "tsv"],
        capture_output=True, text=True, check=False)
    if out.returncode != 0 or not out.stdout.strip():
        # az's own message names the cause (for example AADSTS errors); it holds no token.
        sys.exit(f"::error::no Azure DevOps token: {out.stderr.strip()[:500]}")
    return out.stdout.strip()


TOKEN = None


def call(method, url, body=None, content_type="application/json", expect_fail=False):
    """One REST call. Prints the method, the path and the status. Returns (status, json)."""
    global TOKEN
    if TOKEN is None:
        TOKEN = token()
    data = None if body is None else json.dumps(body).encode()
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {TOKEN}")
    req.add_header("Accept", "application/json")
    if data is not None:
        req.add_header("Content-Type", content_type)
    path = urllib.parse.urlsplit(url).path
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            status, raw = resp.status, resp.read()
    except urllib.error.HTTPError as err:
        status, raw = err.code, err.read()
    try:
        payload = json.loads(raw) if raw else {}
    except json.JSONDecodeError:
        payload = {"_text": raw[:300].decode(errors="replace")}
    ok = 200 <= status < 300
    print(f"{method} {path} -> {status}")
    if not ok:
        # Azure DevOps errors carry a typeKey and a message; neither holds a token.
        msg = payload.get("message") or payload.get("_text") or ""
        print(f"  {payload.get('typeKey', '')}: {str(msg)[:400]}")
        if not expect_fail:
            print("::warning::call failed")
    return status, payload


def who(identity):
    if not identity:
        return "?"
    return f"{identity.get('displayName', '?')} ({identity.get('uniqueName') or identity.get('id', '?')})"


def probe_id():
    value = env("PROBE_ID")
    if not value.isdigit():
        sys.exit("::error::PROBE_ID must be a work item number")
    return value


def get_item(item_id, relations=False):
    expand = "&$expand=relations" if relations else ""
    return call("GET", f"{PBASE}/_apis/wit/workitems/{item_id}?api-version={API}{expand}")


def patch_item(item_id, ops, expect_fail=False):
    return call("PATCH", f"{PBASE}/_apis/wit/workitems/{item_id}?api-version={API}", ops,
                content_type="application/json-patch+json", expect_fail=expect_fail)


def whoami():
    status, data = call("GET", f"{BASE}/_apis/connectionData")
    user = data.get("authenticatedUser", {})
    descriptor = user.get("subjectDescriptor", "")
    print(f"  authenticated as: {user.get('providerDisplayName', '?')}")
    print(f"  descriptor kind: {descriptor.split('.', 1)[0] if descriptor else '?'}")
    status, data = call("GET", f"{BASE}/_apis/projects/{urllib.parse.quote(PROJECT)}?api-version={API}")
    if status == 200:
        print(f"  project: {data.get('name')} ({data.get('visibility')})")
    wiql = {"query": "SELECT [System.Id] FROM WorkItems WHERE [System.TeamProject] = @project "
                     "AND [System.WorkItemType] = 'User Story'"}
    status, data = call("POST", f"{PBASE}/_apis/wit/wiql?api-version={API}", wiql)
    if status == 200:
        print(f"  User Stories in the project: {len(data.get('workItems', []))}")
    return 0 if status == 200 else 1


def create():
    titles = [t.strip() for t in env("PROBE_TITLES").split(";") if t.strip()]
    failed = 0
    for title in titles:
        ops = [
            {"op": "add", "path": "/fields/System.Title", "value": title},
            {"op": "add", "path": "/fields/System.Description",
             "value": "<p>Scratch for spike 0.13 (ADO 2448). Made by the orchestrator identity "
                      "in a probe job. Set to Removed and deleted when the spike ends.</p>"},
        ]
        status, data = call("POST", f"{PBASE}/_apis/wit/workitems/$User%20Story?api-version={API}",
                            ops, content_type="application/json-patch+json")
        if status == 200:
            f = data.get("fields", {})
            print(f"  made {data.get('id')} rev {data.get('rev')}: {f.get('System.State')}, "
                  f"created by {who(f.get('System.CreatedBy'))}")
        else:
            failed += 1
    return 1 if failed else 0


def move():
    item_id = probe_id()
    states = [s.strip() for s in env("PROBE_STATES").split(";") if s.strip()]
    status, data = get_item(item_id)
    if status != 200:
        return 1
    first_rev = data["rev"]
    print(f"  start: {data['fields'].get('System.State')} at rev {first_rev}")
    failed = 0
    for state in states:
        ops = [{"op": "test", "path": "/rev", "value": data["rev"]},
               {"op": "replace", "path": "/fields/System.State", "value": state}]
        status, new = patch_item(item_id, ops)
        if status == 200:
            data = new
            f = data["fields"]
            print(f"  now {f.get('System.State')} (reason {f.get('System.Reason')}) at rev "
                  f"{data['rev']}, changed by {who(f.get('System.ChangedBy'))}")
        else:
            failed += 1
            status, data = get_item(item_id)  # carry on from the real revision
            if status != 200:
                return 1
    # A write on a stale revision must be refused, so two writers can never overwrite
    # each other. If it were wrongly accepted, all it adds is a line of history.
    ops = [{"op": "test", "path": "/rev", "value": first_rev},
           {"op": "add", "path": "/fields/System.History",
            "value": "Spike 0.13: stale-revision probe. If you can read this, the test op did not hold."}]
    status, _ = patch_item(item_id, ops, expect_fail=True)
    print(f"  stale revision {first_rev}: {'refused, as it should be' if status >= 400 else 'ACCEPTED'}")
    if status < 400:
        failed += 1
    return 1 if failed else 0


def show_relations(data):
    for rel in data.get("relations") or []:
        attrs = rel.get("attributes", {})
        print(f"  link {rel.get('rel')} {attrs.get('name', '')}: {rel.get('url')}")


def link():
    item_id = probe_id()
    url = env("PROBE_URL", required=False)
    artifact = env("PROBE_ARTIFACT", required=False)
    name = env("PROBE_ARTIFACT_NAME", required=False) or "GitHub Pull Request"
    ops = []
    if url:
        ops.append({"op": "add", "path": "/relations/-", "value": {
            "rel": "Hyperlink", "url": url,
            "attributes": {"comment": "Spike 0.13: written by the orchestrator identity"}}})
    if artifact:
        if not artifact.startswith("vstfs:///"):
            sys.exit("::error::PROBE_ARTIFACT must start with vstfs:///")
        ops.append({"op": "add", "path": "/relations/-", "value": {
            "rel": "ArtifactLink", "url": artifact,
            "attributes": {"name": name, "comment": "Spike 0.13: written by the orchestrator identity"}}})
    if not ops:
        sys.exit("::error::set PROBE_URL, PROBE_ARTIFACT or both")
    status, _ = patch_item(item_id, ops)
    _, data = get_item(item_id, relations=True)
    show_relations(data)
    return 0 if status == 200 else 1


def comment():
    item_id = probe_id()
    status, data = call("POST", f"{PBASE}/_apis/wit/workItems/{item_id}/comments?api-version=7.1-preview.4",
                        {"text": env("PROBE_TEXT")})
    if status == 200:
        print(f"  comment {data.get('id')} by {who(data.get('createdBy'))}")
    return 0 if status == 200 else 1


def read():
    item_id = probe_id()
    status, data = get_item(item_id, relations=True)
    if status != 200:
        return 1
    f = data["fields"]
    print(f"  {item_id} rev {data['rev']}: {f.get('System.State')} (reason {f.get('System.Reason')}), "
          f"changed by {who(f.get('System.ChangedBy'))}")
    show_relations(data)
    status, ups = call("GET", f"{PBASE}/_apis/wit/workitems/{item_id}/updates?api-version={API}")
    for up in (ups.get("value") or [])[-8:]:
        fields = up.get("fields", {})
        state = fields.get("System.State", {})
        rels = up.get("relations", {})
        added = [r.get("attributes", {}).get("name") or r.get("rel") for r in rels.get("added", [])]
        line = f"  update {up.get('id')} by {who(up.get('revisedBy'))}"
        if state:
            line += f": state {state.get('oldValue')} -> {state.get('newValue')}"
        if added:
            line += f"; links added {added}"
        print(line)
    return 0


def connections():
    status, data = call("GET", f"{PBASE}/_apis/githubconnections?api-version={API}-preview", expect_fail=True)
    if status != 200:
        return 0  # recorded: the caller may not read connections
    print(f"  GitHub connections in the project: {len(data.get('value', []))}")
    for conn in data.get("value", []):
        print(f"  connection {conn.get('id')}: {conn.get('name')} ({conn.get('authorizationType', '')})")
        s, repos = call("GET", f"{PBASE}/_apis/githubconnections/{conn.get('id')}/repos?api-version={API}-preview",
                        expect_fail=True)
        for repo in (repos.get("value") or []) if s == 200 else []:
            print(f"    repo {repo.get('gitHubRepositoryUrl') or repo.get('url')}: id {repo.get('id')}")
    return 0


MODES = {"whoami": whoami, "create": create, "move": move, "link": link,
         "comment": comment, "read": read, "connections": connections}

if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in MODES:
        sys.exit(f"usage: boards_probe.py {{{','.join(MODES)}}}")
    sys.exit(MODES[sys.argv[1]]())
