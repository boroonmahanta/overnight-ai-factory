#!/bin/bash
# DK8 (ADO 4439): install the day kit plugin v0 in Copilot CLI and run its four skills once.
#
# For a pilot member, on their own Mac, in Terminal:
#   bash ~/Downloads/dk8-member-test.sh
#
# What it does, in order:
#   1. checks that Copilot CLI (1.0.120 or later), git and zip are on this Mac;
#   2. signs you in to getai.ghe.com in Copilot CLI (a browser opens);
#   3. checks that your git can read the marketplace repo;
#   4. starts clean: removes the delivery-kit marketplace and the delivery-vault plugin
#      if you already have them;
#   5. tries "marketplace add" by the short name (expected to fail) and by the full URL;
#   6. installs delivery-vault@delivery-kit and records what arrived;
#   7. runs each of the four skills once, in an empty folder, with shell commands, file writes,
#      memories and the built-in GitHub tools turned off, so nothing can be changed
#      (about 13 AI credits and under a minute each);
#   8. zips the results to ~/dk8-test.zip, for you to send to Boroon.
#
# It writes only to ~/dk8-test, ~/dk8-test.zip and Copilot's own folder ~/.copilot.
# If ~/dk8-test already exists, it is kept, renamed with the date and time.
# The plugin stays installed afterwards.

set -u

OUT="$HOME/dk8-test"
ZIP="$HOME/dk8-test.zip"
MKT_URL="https://getai.ghe.com/GetAI-IP/delivery-kit.git"
PLUGIN="delivery-vault@delivery-kit"

say() { printf '\n== %s\n' "$*"; }
# Run a command, keep the terminal (so any question still shows), and save its output.
rec() { local f="$1"; shift; script -q "$OUT/$f" "$@"; }
has() { grep -q "$2" "$OUT/$1" 2>/dev/null; }
ver_ge() {
  awk -v a="$1" -v b="$2" 'BEGIN { split(a, x, "."); split(b, y, ".");
    for (i = 1; i <= 3; i++) { if (x[i] + 0 > y[i] + 0) exit 0; if (x[i] + 0 < y[i] + 0) exit 1 } exit 0 }'
}
finish() {
  rm -f "$ZIP"
  (cd "$HOME" && zip -qr "$ZIP" dk8-test)
  say "Results"
  echo "Short form add:  $(has a2-add-short.txt 'added successfully' && echo added || echo failed)"
  echo "Full URL add:    $(has a3-add-url.txt 'added successfully' && echo added || echo failed)"
  echo "Install:         $(has a5-install.txt 'installed successfully' && echo installed || echo failed)"
  n7=$(grep -c 'delivery-' "$OUT/a7-skills.txt" 2>/dev/null)
  echo "Skills listed:   ${n7:-0} of 4"
  echo
  echo "Please send $ZIP to Boroon."
}

echo "DK8 plugin test. It signs you in to getai.ghe.com, installs the delivery-vault plugin"
echo "and runs its four skills once, changing nothing. Results go to $OUT and $ZIP."
printf 'Press Enter to start, or Ctrl+C to stop. '
read -r _

# 1. Tools
say "1. Checking tools"
for t in copilot git zip script; do
  command -v "$t" >/dev/null 2>&1 || { echo "Missing: $t. Please tell Boroon."; exit 1; }
done
git --version >/dev/null 2>&1 || { echo "git does not run (Xcode command line tools missing?). Please tell Boroon."; exit 1; }
if [ -e "$OUT" ]; then mv "$OUT" "$OUT-$(date +%Y%m%d-%H%M%S)"; fi
mkdir -p "$OUT/empty"
copilot --version > "$OUT/a0-version.txt" 2>&1
v=$(sed -nE 's/^[^0-9]*([0-9]+\.[0-9]+\.[0-9]+).*/\1/p' "$OUT/a0-version.txt" | head -1)
echo "Copilot CLI ${v:-unknown}"
if [ -z "$v" ] || ! ver_ge "$v" 1.0.120; then
  echo "Copilot CLI 1.0.120 or later is needed. Run: copilot update   then run this script again."
  exit 1
fi

# 2. Sign in
say "2. Signing in to getai.ghe.com (a browser opens: sign in with your GET AI account)"
copilot login --host https://getai.ghe.com

# 3. Git can read the marketplace repo
say "3. Checking that git can read the marketplace repo"
GIT_TERMINAL_PROMPT=0 git ls-remote "$MKT_URL" HEAD > "$OUT/a1-git-check.txt" 2>&1
cat "$OUT/a1-git-check.txt"

# 4. Start clean
say "4. Starting clean"
copilot plugin list --json > "$OUT/a0-plugins-before.json" 2>&1
copilot plugin marketplace list > "$OUT/a0-marketplaces-before.txt" 2>&1
if has a0-plugins-before.json '"marketplace": "delivery-kit"'; then
  rec a0b-uninstall-old.txt copilot plugin uninstall "$PLUGIN"
fi
if has a0-marketplaces-before.txt 'delivery-kit'; then
  rec a0c-remove-old.txt copilot plugin marketplace remove delivery-kit
fi

# 5. Both forms of marketplace add
say "5a. Adding the marketplace by its short name (expected to fail)"
rec a2-add-short.txt copilot plugin marketplace add GetAI-IP/delivery-kit
if has a2-add-short.txt 'added successfully'; then
  rec a2b-browse-short.txt copilot plugin marketplace browse delivery-kit
  rec a2c-remove-short.txt copilot plugin marketplace remove delivery-kit
fi
say "5b. Adding the marketplace by its full URL"
rec a3-add-url.txt copilot plugin marketplace add "$MKT_URL"
rec a4-browse.txt copilot plugin marketplace browse delivery-kit

# 6. Install
say "6. Installing $PLUGIN"
rec a5-install.txt copilot plugin install "$PLUGIN"
copilot plugin list --json > "$OUT/a6-plugin-list.json" 2>&1
copilot skill list 2>&1 | grep -n 'delivery-' > "$OUT/a7-skills.txt"
cat "$OUT/a7-skills.txt"
find "$HOME/.copilot/installed-plugins" -not -path '*/.git/*' 2>&1 | sort > "$OUT/a8-install-folder.txt"
# Only the delivery-vault entry of Copilot's install record, nothing else from that file.
python3 -I - "$HOME/.copilot/config.json" > "$OUT/a9-install-record.json" 2>&1 <<'EOF'
import json, sys
text = open(sys.argv[1]).read()
data = json.loads("\n".join(l for l in text.splitlines() if not l.lstrip().startswith("//")))
print(json.dumps([p for p in data.get("installedPlugins", []) if p.get("name") == "delivery-vault"], indent=2))
EOF
if ! has a5-install.txt 'installed successfully'; then
  say "The install failed, so the skills were not run."
  finish
  exit 1
fi

# 7. Run each skill once
n=0
for s in delivery-setup delivery-day delivery-work delivery-wrap-up; do
  n=$((n + 1))
  say "7.$n Running the $s skill"
  (cd "$OUT/empty" && copilot -p "Test of the delivery-vault plugin. This folder is empty: there is no engagement, client, ADO project or repository. Use the $s skill. First, read the files that the skill links to (in docs, practice and templates) and list the full path of each file you read, or say why you could not read it. Then follow the skill only as far as its first stop, and say what stopped it. Do not create, change, send or sign in to anything." \
    --deny-tool shell --deny-tool write --deny-tool memory --disable-builtin-mcps --no-ask-user \
    --share "$OUT/c$n-$s.md" 2>&1 | tee "$OUT/c$n-$s.txt")
done

# 8. Zip
say "8. Zipping the results"
finish
