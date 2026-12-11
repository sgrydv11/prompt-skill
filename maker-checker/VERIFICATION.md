# Verification and evidence

Run date 11 December 2026. Windows x64, PowerShell, Node 22.23.2, npm 10.9.8, Python 3.13.5. The isolated checkout was initialized and committed before applying the fixtures. Commands below run in that checkout unless stated otherwise.

## Fixture

The question used for the resource comparison is “Where is `healthResponse` implemented, and where should I add `service: 'api'`?” Both approaches use the same checkout and symbol. For the narrow approach, capture the definition and read the route file it names. For the broad approach, capture the contents of all JavaScript under `apps/` with path headers. This tests text volume for a deliberately broad baseline. Ordinary targeted text search is a useful alternative. Both approaches still need the helper and relevant test to make the change.

The sample is the API and frontend under `apps/`. Measure it with `(Get-ChildItem apps -Recurse -Filter *.js | Get-Content | Measure-Object -Line).Lines` for nonempty lines in PowerShell, or count physical lines using `wc -l` per file. Measure generated artifacts with the sum of file lengths. Match each tool to its selected release in the README.

## Reproduce the checks

Use the install commands in README.md. To exercise the checker after each edit:

```powershell
$projectPrefix = git rev-parse --show-prefix
git apply "--directory=$projectPrefix" patches/health-service.patch
python scripts/check.py
$LASTEXITCODE
git apply "--directory=$projectPrefix" patches/duplicate-serialization.patch
python scripts/check.py
$LASTEXITCODE
git apply -R "--directory=$projectPrefix" patches/duplicate-serialization.patch
python scripts/check.py
$LASTEXITCODE
```

For a missing tool, expect its line to say Pending, and exit 2 when no known check has failed. If a confirmed violation and a pending check coexist, the process exits 1 and lists both. Run `git diff --check` against the proposed change, and open the route, router, helper and test to confirm the acceptance criteria and existing pattern.

The Claude hooks can be tested without passing a destructive command to a shell. From the checkout root inject a JSON payload into the hook process:

```powershell
@{hook_event_name='PreToolUse';tool_name='Bash';tool_input=@{command='git reset --hard'};cwd=(Get-Location).Path} |
  ConvertTo-Json -Compress | python hooks/claude.py
```

Expect a JSON denial response. To test actual hook delivery, start `claude --plugin-dir .`, invoke `/maker-checker:maker-checker-loop` and make a scoped native Edit to the sample route in a disposable test checkout. The post-edit hook should return checker output.

For a protocol-level MCP reproduction without authenticating a model session, install the [MCP Inspector](https://github.com/modelcontextprotocol/inspector) or use it with its CLI. This invokes the server over stdio. Keep the Inspector localhost-only.

```powershell
npx.cmd --yes @modelcontextprotocol/inspector --cli npx.cmd -y codebase-context@2.3.1-beta.0 --method tools/call --tool-name get_memory --tool-arg "project=$((Get-Location).Path)"
```

Alternatively use the absolute `node.exe` and the installed package entrypoint in the inspector to avoid the PowerShell shim. The Codex tool call and the protocol call are separate verification rows.

## Release scope and measurements

Disk uses file byte sums and excludes installer caches. CPU time and peak working set are for the single measured process, excluding child processes. Wall time includes interpreter startup and observed host contention. These are single-run measurements on a small fixture. Approximate tokens derived from text size are estimates. Provider token accounting requires a completed model turn.

| Operation and version | Peak working set | CPU time | Wall time | Disk or output |
| --- | ---: | ---: | ---: | --- |
| Graphify 0.9.129, cold code-only extraction | 21.4 MiB | 0.53 s | 7.40 s | 65,204 bytes across cold graph artifacts. The graph had 55 nodes and 64 edges. |
| Graphify 0.9.129, warm definition | 26.7 MiB | 0.55 s | 0.78 s | 64 characters including final newline |
| Graphify 0.9.129, update after patch | 21.5 MiB | 0.34 s | 5.94 s | Re-extracted the changed code and refreshed graph artifacts |
| Codebase Context 2.3.1-beta.0, cold map | 150.2 MiB | 8.08 s | 112.4 s | 33,865 bytes across the generated keyword index, 13 indexed files and 21 chunks |
| Codebase Context 2.3.1-beta.0, warm search | 125.4 MiB | 4.73 s | 44.3 s | Returned `apps/api/routes/health.js:3–5` first |
| ast-grep 0.51.3, clean scan | 11.8 MiB | 0.08 s | 1.31 s | Read sample API source |
| Lintsure 0.3.22, static scan | 51.6 MiB | 0.94 s | 6.14 s | Zero gap findings and three advisory hygiene findings |
| Node 22.23.2 test runner | 37.9 MiB | 0.47 s | 8.92 s | Two tests passed |
| Combined npm tool environment | — | — | — | 303,729,614 bytes (289.7 MiB), including ast-grep, Lintsure, Loop, Codebase Context and transitive dependencies |
| Graphify Python environment | — | — | — | 177,897,604 bytes (169.7 MiB), including Python packages and venv files |

The paired lookup used six JavaScript files and 39 physical lines. The definition result was 64 characters (roughly 16 tokens). Adding the owning source brought the result to 195 characters (roughly 49 tokens). Reading all six files with path headers returned 1,457 characters (roughly 364 tokens). Character counts are measured with normalized LF newlines. Token estimates use four characters per token and exclude tool schemas, instructions and the subsequent test/helper reads. The real provider token comparison remains unmeasured.

The Loop 0.2.0 front door used companion packages `loop-init@1.7.0`, `loop-audit@1.9.0`, `loop-sync@1.0.0`, `loop-cost@1.2.0` and `loop-gate@1.0.0`. The L1 cost command estimated 276,000 model tokens per day at its default cadence and flagged its 100,000 daily cap. The sample's per-task policy uses separate ceilings.

The released `@lintsure/core` package identifies **137 rules** in its generated `docs/rules.md` for version **0.3.22**. Examples from the inventory include `pii.logged` (GDPR Art. 32, OWASP A09:2025 and CWE-200), `secret.in-source` (OWASP A04/A07:2025 and GDPR Art. 32), and `ai.call-not-logged` (EU AI Act Art. 12 and OWASP A09:2025). These are scanner mappings for selected code signals. [Lintsure rule inventory](https://lintsure.com/rules)

## Final verification table

| Client or tool | Version | Exact command or action | Expected result | Observed result | Status |
| --- | --- | --- | --- | --- | --- |
| Codex marketplace | 0.174.0-alpha.17 | `codex plugin marketplace add .` then `codex plugin add maker-checker@maker-checker-local --json` | Installs manifest 1.0.0 into isolated config | Local marketplace and plugin installation succeeded. | Passed |
| Codex live agent | 0.174.0-alpha.17 | `codex exec --json --sandbox read-only '$maker-checker-loop Report where healthResponse is defined. L1 only.'` | Skill completes an L1 lookup | Windows sandbox denied model provider socket access (10013). The isolated CLI profile also reported that it was signed out. | Failed |
| Claude Code live agent | Unset | `claude --plugin-dir .`, then `/maker-checker:maker-checker-loop` and the README task | Namespaced skill and hooks load | Claude Code binary unavailable in this environment. | Untested |
| Cursor Agent | 3.19.13 editor | Copy the skill as in CLIENTS.md, then `/maker-checker-loop` in Agent | Skill activates and can call MCP | Editor version reported. No authenticated Agent run was performed. | Untested |
| Gemini CLI | Unset | `gemini`, then `/skills list` and request skill activation | Skill found and activates | Gemini binary unavailable in this environment. | Untested |
| OpenCode | Unset | `opencode`, then request `skill` with `maker-checker-loop` | Shared skill loads | OpenCode binary unavailable in this environment. | Untested |
| Codebase Context CLI | 2.3.1-beta.0 | `npx -y codebase-context@2.3.1-beta.0 map` then `npx -y codebase-context@2.3.1-beta.0 search --query healthResponse --limit 5` | Generate keyword map and locate health route | Invoked the installed package entrypoint with the same arguments. Embeddings explicitly skipped by the default, and the search ranked the route first. | Passed |
| ast-grep executable | 0.51.3 | `ast-grep --version` then `ast-grep run --lang JavaScript --pattern 'jsonResponse($$$ARGS)' apps/api/routes/health.js` | Version 0.51.3 and an existing call match | Installed CLI reported 0.51.3 and matched the route at line 4. | Passed |
| Lintsure scanner | 0.3.22 | `lintsure scan . --fail-on gap` with `LINTSURE_PACKAGES=offline` | No gap findings | Exit 0 with three housekeeping advisories. | Passed |
| Lintsure skills help | 0.3.22 | `lintsure skills --help` | Help for the skill manager | The subcommand exists and rejects `--help`, listing the accepted flags. | Failed |
| Hook handler unit smoke | Python 3.13.5 | Pipe the two PreToolUse test payloads into `python hooks/claude.py` | Denial for destructive Git form, graph-first advice for Grep | Observed both expected JSON responses. | Passed |
| Missing checker dependencies | Python 3.13.5 | Before npm install, `python scripts/check.py` | Missing checks pending, tests run, exit 2 | Both scanner rows marked pending, both tests passed, exit 2. | Passed |
| Agent Skills validation | Python 3.13.5 | `python <skill-creator>/scripts/quick_validate.py .agents/skills/maker-checker-loop` | Valid shared skill metadata | Validator printed “Skill is valid!” | Passed |
| Codex MCP registration | 0.174.0-alpha.17 | `codex mcp add codebase-context -- <absolute node.exe> <absolute installed codebase-context/dist/index.js>` then `codex mcp list` | Enabled stdio server | Listed codebase-context as enabled in isolated Codex home. | Passed |
| Codex MCP tool call through app server | Codex 0.174.0-alpha.17 and Codebase Context 2.3.1-beta.0 | In `codex app-server`, send `initialize`, `initialized`, `thread/start` with `ephemeral: true`, and `mcpServer/tool/call` with the returned thread ID, server `codebase-context`, tool `get_memory`, and `arguments.project` set to the absolute checkout | Successful memory tool result | Returned success, the selected project, an empty memory list and count 0. No model turn was needed. | Passed |
| Allowed fixture | ast-grep 0.51.3, Lintsure 0.3.22, Node 22.23.2 | `git apply patches/health-service.patch` then `python scripts/check.py` | Acceptance tests and both scanners pass | Helper retained. Both tests and both scanner exits were 0. | Passed |
| Structural violation fixture | Same pinned tools | `git apply patches/duplicate-serialization.patch` then `python scripts/check.py` | Duplicate serialization detected while tests pass | `api-route-json` reported `apps/api/routes/health.js:5:11`, advised returning to `jsonResponse`, and checker exited 1. Both tests and Lintsure still passed. | Passed |
| Fixture restored | Same pinned tools | `git apply -R patches/duplicate-serialization.patch` then `python scripts/check.py` | Restored helper and green checker | Both tests and both scanner exits were 0. | Passed |
| Codex project and plugin skill discovery | 0.174.0-alpha.17 | Trust the checkout, then send `skills/list` with `cwds: [<checkout>]` to `codex app-server` | Enabled sample skill and Graphify after installation | Listed `maker-checker:maker-checker-loop` and `maker-checker:graphify`. Installing the local plugin in addition to the checked-out skill produced a second maker–checker entry. | Passed |
| Graphify installation and cold build | 0.9.129 | `python -m pip install graphifyy==0.9.129` with approved local wheels, then `graphify extract . --code-only` from the checkout | Output at `graphify-out/graph.json` | Installed the pinned wheels and generated the graph offline with `GRAPHIFY_BACKEND=none`. The uv route is documentation-verified. | Passed |
| Graphify navigation | 0.9.129 | `graphify def healthResponse`, `graphify callers healthResponse`, `graphify chain routeRequest jsonResponse`, `graphify outline apps/api/routes/health.js`, `graphify query healthResponse` | Definitions, caller, call chain, module outline and a query across the graph | All returned exit 0. Definition at route line 3 and caller at router line 4. The chain ended at `jsonResponse`. | Passed |
| Graphify update | 0.9.129 | Apply the allowed patch to an indexed checkout, run `graphify update .` then `graphify chain routeRequest jsonResponse` | Refreshed graph reflects the new payload | Update exited 0 and the chain included `service: 'api'`. | Passed |
| Graphify project installers | 0.9.129 | Run each of the six project install commands in the README from separate scratch directories | Client-specific paths written | All six exited 0. Codex used `.codex/skills/graphify/`, Claude `.claude/skills/graphify/`, Cursor `.cursor/rules/graphify.mdc`, generic `.agents/skills/graphify/`, Gemini `.gemini/skills/graphify/`, and OpenCode `.opencode/skills/graphify/`. | Passed |
| Lintsure skills preview | 0.3.22 | `lintsure skills --here` in a disposable directory | Preview available | Exit 0 with seven proposed skills and no writes. | Passed |
| Loop scaffold and status | 0.2.0 with companions above | In an empty directory, `loop init . -p daily-triage -t claude`, `loop doctor .`, `loop status .` | Generate scaffold, assess setup and read run state | All exited 0. Reported L2 structure and no run history. Doctor warned it could not parse the sync JSON. | Passed |
| Loop cost | 0.2.0 / cost 1.2.0 | `loop cost --pattern daily-triage --level L1` | Print a planning estimate | Exit 0 and a projected 276k tokens/day under the default blend. | Passed |
| Loop path policy | 0.2.0 / gate 1.0.0 | `loop gate check --action commit --paths apps/api/routes/health.js`, `loop gate check --action commit --paths .env`, `loop gate check --action auto-merge --paths apps/api/routes/health.js` | Allow route commit, escalate .env and automatic merge | Observed exits 0, 2 and 2. | Passed |
| Claude PostToolUse handler | Python 3.13.5 and sample checker | Pipe an Edit event with `file_path: apps/api/routes/health.js` to `python hooks/claude.py` after restoring the fixture | Return checker result as additional context | Returned a report with checker exit 0. Native client event delivery remains untested. | Passed |
