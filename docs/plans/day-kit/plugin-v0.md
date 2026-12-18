# Day kit plugin v0 (DK8, ADO 4439)

Plugin v0 is the delivery vault's four skills as they are, installed by a pilot member in Copilot CLI from a private marketplace on getai.ghe.com. Boroon's choices are in DK5 (ADO 4436), and the seven criteria are on 4439 (agreed 18 December 2026). Logins, IDs and command output stay in comments on 4439, not here.

## What was built

- **The marketplace:** `.github/plugin/marketplace.json` in `GetAI-IP/delivery-kit` (private). It lists one plugin, `delivery-vault`, whose source is the vault repo `AI-Business-Solutions/delivery-vault` at a full commit SHA. Nothing is copied.
- **The entry:** a `url` source naming `https://getai.ghe.com/AI-Business-Solutions/delivery-vault.git`, so the host is explicit. The short form `GetAI-IP/delivery-kit` always means github.com (see the results). The entry also sets `skills` to `.github/skills/` and `strict` to false, but Copilot CLI ignores both for a repo source.
- **One file in the vault:** `.github/plugin/plugin.json`, naming `.github/skills/`, with no version (the marketplace entry sets it). The install stops without it. Boroon opened vault pull request 9 for it and merged it himself on 18 December 2026; the vault's `main` is then `608c574`, which is `25ecbb7` plus that file and nothing else.
- **The pins, by pull request in `delivery-kit`:** pull request 1 pinned `7c24e9f` (the parent of `25ecbb7`) as 0.0.1, to test `update` with a second pin; it could not install, as that commit has no `plugin.json`. Pull request 2 pins `608c574` as 0.1.0: plugin v0. Both merged by Boroon on 18 December 2026.

## Steps for the pilot member

For a pilot member who is not a GetAI-IP org owner, on their own Mac, in Terminal. The script [`dk8-member-test.sh`](dk8-member-test.sh) runs steps 1 to 8 in one go (`bash ~/Downloads/dk8-member-test.sh`); it also removes an earlier `delivery-kit` marketplace or `delivery-vault` install first, and keeps an earlier `~/dk8-test` renamed. The steps below are the same by hand. Each block can be copied whole. Output goes to files in `~/dk8-test` (`script -q` keeps the terminal, so any question the CLI asks still shows), which they zip and send to Boroon at the end. Nothing here writes outside `~/dk8-test` and Copilot's own folder `~/.copilot`. The plugin stays installed afterwards.

1. Check the CLI version. If it is older than 1.0.120, run `copilot update` first.

   ```bash
   mkdir -p ~/dk8-test/empty && cd ~/dk8-test && script -q ~/dk8-test/a0-version.txt copilot --version
   ```

2. Sign in to getai.ghe.com. A browser opens; sign in with the GET AI account.

   ```bash
   copilot login --host https://getai.ghe.com
   ```

3. Check that Git on this Mac can read the marketplace repo. Copilot CLI clones with the Mac's own `git`. Carry on whatever it shows.

   ```bash
   cd ~/dk8-test && GIT_TERMINAL_PROMPT=0 git ls-remote https://getai.ghe.com/GetAI-IP/delivery-kit.git HEAD 2>&1 | tee ~/dk8-test/a1-git-check.txt
   ```

4. Try the short form of `marketplace add`. It is expected to fail, as it looks on github.com.

   ```bash
   cd ~/dk8-test && script -q ~/dk8-test/a2-add-short.txt copilot plugin marketplace add GetAI-IP/delivery-kit
   ```

   If it says "added successfully", remove it again before step 5:

   ```bash
   cd ~/dk8-test && script -q ~/dk8-test/a2b-remove-short.txt copilot plugin marketplace remove delivery-kit
   ```

5. Add it by the full URL, and list what it offers.

   ```bash
   cd ~/dk8-test && script -q ~/dk8-test/a3-add-url.txt copilot plugin marketplace add https://getai.ghe.com/GetAI-IP/delivery-kit.git
   ```

   ```bash
   cd ~/dk8-test && script -q ~/dk8-test/a4-browse.txt copilot plugin marketplace browse delivery-kit
   ```

6. Install, and record what arrived.

   ```bash
   cd ~/dk8-test && script -q ~/dk8-test/a5-install.txt copilot plugin install delivery-vault@delivery-kit
   ```

   ```bash
   cd ~/dk8-test && script -q ~/dk8-test/a6-plugin-list.json copilot plugin list --json ; copilot skill list | grep -n delivery | tee ~/dk8-test/a7-skills.txt
   ```

   ```bash
   cd ~/dk8-test && find ~/.copilot/installed-plugins -not -path '*/.git/*' | sort | tee ~/dk8-test/a8-install-folder.txt ; grep -A14 '"installedPlugins"' ~/.copilot/config.json | tee ~/dk8-test/a9-install-record.txt
   ```

7. Run each skill once in the empty folder. Shell commands, file writes and memories are refused, and the built-in GitHub tools are off, so nothing can be changed. Each run takes under a minute.

   ```bash
   cd ~/dk8-test/empty && copilot -p "Test of the delivery-vault plugin. This folder is empty: there is no engagement, client, ADO project or repository. Use the delivery-setup skill. First, read the files that the skill links to (in docs, practice and templates) and list the full path of each file you read, or say why you could not read it. Then follow the skill only as far as its first stop, and say what stopped it. Do not create, change, send or sign in to anything." --deny-tool shell --deny-tool write --deny-tool memory --disable-builtin-mcps --no-ask-user --share ~/dk8-test/c1-setup.md 2>&1 | tee ~/dk8-test/c1-setup.txt
   ```

   ```bash
   cd ~/dk8-test/empty && copilot -p "Test of the delivery-vault plugin. This folder is empty: there is no engagement, client, ADO project or repository. Use the delivery-day skill. First, read the files that the skill links to (in docs, practice and templates) and list the full path of each file you read, or say why you could not read it. Then follow the skill only as far as its first stop, and say what stopped it. Do not create, change, send or sign in to anything." --deny-tool shell --deny-tool write --deny-tool memory --disable-builtin-mcps --no-ask-user --share ~/dk8-test/c2-day.md 2>&1 | tee ~/dk8-test/c2-day.txt
   ```

   ```bash
   cd ~/dk8-test/empty && copilot -p "Test of the delivery-vault plugin. This folder is empty: there is no engagement, client, ADO project or repository. Use the delivery-work skill. First, read the files that the skill links to (in docs, practice and templates) and list the full path of each file you read, or say why you could not read it. Then follow the skill only as far as its first stop, and say what stopped it. Do not create, change, send or sign in to anything." --deny-tool shell --deny-tool write --deny-tool memory --disable-builtin-mcps --no-ask-user --share ~/dk8-test/c3-work.md 2>&1 | tee ~/dk8-test/c3-work.txt
   ```

   ```bash
   cd ~/dk8-test/empty && copilot -p "Test of the delivery-vault plugin. This folder is empty: there is no engagement, client, ADO project or repository. Use the delivery-wrap-up skill. First, read the files that the skill links to (in docs, practice and templates) and list the full path of each file you read, or say why you could not read it. Then follow the skill only as far as its first stop, and say what stopped it. Do not create, change, send or sign in to anything." --deny-tool shell --deny-tool write --deny-tool memory --disable-builtin-mcps --no-ask-user --share ~/dk8-test/c4-wrap-up.md 2>&1 | tee ~/dk8-test/c4-wrap-up.txt
   ```

8. Zip the folder and send `~/dk8-test.zip` to Boroon. `~/dk8-test` and the zip can be deleted once he has it.

   ```bash
   cd ~ && zip -r ~/dk8-test.zip dk8-test
   ```

### Optional: VS Code and the Copilot app (a finding only, not a criterion)

Write down what happens at each step, with a screenshot where something fails.

- **VS Code:** open the Command Palette (Cmd+Shift+P), run **Chat: Open Customizations**, and see whether `delivery-vault` already shows as installed (VS Code reads plugins the CLI installed). If not: run **Chat: Manage Plugin Marketplaces**, choose **Add Marketplace...**, enter `https://getai.ghe.com/GetAI-IP/delivery-kit.git`, then in **Chat: Open Customizations** choose **Browse**, pick `delivery-kit`, then `delivery-vault`, then **Install**. If the commands are missing, check that the setting `chat.plugins.enabled` is on.
- **Copilot app:** open **Customize** in the sidebar and see whether `delivery-vault` shows under **Installed**. If not: on the **Customize** page, use the marketplace settings control next to the marketplace dropdown, add `https://getai.ghe.com/GetAI-IP/delivery-kit.git`, then search **Browse** for `delivery-vault` and choose **Install**.

## Results

### Boroon's dry run and local test, 18 December 2026 (Copilot CLI 1.0.120)

An org owner, so these do not meet criterion 2; they shaped the member's steps.

- **The short form fails on getai.ghe.com.** `copilot plugin marketplace add GetAI-IP/delivery-kit` cloned from github.com ("Repository not found"), after `copilot login --host https://getai.ghe.com` and again with `COPILOT_GH_HOST=getai.ghe.com`. If anyone made that repo on github.com, the short form would install theirs. Use the full URL only.
- **The full URL works, and a private repo can install from another private repo.** The CLI cloned the vault from getai.ghe.com at the pinned SHA, through the Mac's own `git` sign-in, so the fallback copy was not needed.
- **A repo source needs `plugin.json`.** The CLI looks for it at `.plugin/`, the repo root, `.github/plugin/` and `.claude-plugin/`, and ignores the marketplace entry's `skills` and `strict`.
- **The whole repo arrives** in `~/.copilot/installed-plugins/delivery-kit/delivery-vault/`, without `.git`: `.github/`, `docs/`, `practice/`, `templates/`, `AGENTS.md`, `README.md`. The layout is kept, so the skills' relative links work.
- **`install` fetches the catalog itself.** With the catalog cached at pin 1, `install` moved it to pull request 2's merge before installing; no `marketplace update` was needed.
- **`update` follows the pin** (local test, with a local marketplace, which the CLI reads live): it went from 0.0.1 to 0.1.0, and a new template outside the skills folder arrived. Whether `update` fetches a getai.ghe.com catalog itself, as `install` does, is not yet seen.
- **What the install records** in `~/.copilot/config.json`: name, marketplace, version, install time, the marketplace URL and a 64-character hash of the plugin's content, not the vault's commit. The version comes from the marketplace entry.
- **Uninstall leaves a line** in `~/.copilot/settings.json`, `enabledPlugins` set to false for the removed plugin. Harmless.
- **Reads of the plugin folder need no allow rule.** A `delivery-setup` run in an empty folder read `docs/operating-rules.md`, `docs/operating-model.md`, `docs/ado.md`, `templates/engagement-connection.md` and three files under `practice/` and `docs/guide/` by their full paths in the install folder, was refused its one shell command as set, and stopped at the skill's step 1 for want of an engagement. 12.81 AI credits, 24 s.

### The pilot member's run

Not yet run.
