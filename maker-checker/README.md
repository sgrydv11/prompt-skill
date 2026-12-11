# Maker–checker for AI-assisted coding

Use the repository’s architecture to constrain a proposed change, then verify the patch against the task, static rules and tests. This package ships a small JavaScript API and frontend so the team can rehearse the workflow before adopting it in a product repository.

## 1. Repository package

```text
maker-checker/
├── .agents/
│   ├── plugins/marketplace.json
│   └── skills/maker-checker-loop/
│       ├── SKILL.md
│       └── references/commands.md
├── .claude-plugin/plugin.json
├── .codex-plugin/plugin.json
├── .lintsure/rules.yml
├── .gitignore
├── .graphifyignore
├── AGENTS.md
├── CLAUDE.md
├── CLIENTS.md
├── LOOP.md
├── STATE.md
├── gate.yaml
├── loop-budget.md
├── loop-constraints.md
├── sgconfig.yml
├── rules/ast-grep/api-route-json.yml
├── hooks/
│   ├── hooks.json
│   └── claude.py
├── scripts/check.py
├── patches/
│   ├── health-service.patch
│   └── duplicate-serialization.patch
├── apps/
│   ├── api/
│   │   ├── AGENTS.md
│   │   ├── CLAUDE.md
│   │   ├── http/response.js
│   │   ├── router.js
│   │   ├── routes/health.js
│   │   └── test/health.test.js
│   └── web/
│       ├── status.js
│       └── status.test.js
├── package.json
├── README.md
├── ONBOARDING.md
└── VERIFICATION.md
```

The source files at these paths are the installable package. [Client configurations and compatibility](CLIENTS.md) includes mergeable user and project snippets. The [Agent Skills specification](https://agentskills.io/specification) defines the shared skill folder and its frontmatter.

| Consumer | What it reads |
| --- | --- |
| Agent clients | `.agents/skills/maker-checker-loop/SKILL.md` and supporting reference. Codex and Claude plugin loaders also consume their own manifest. Claude reads the plugin’s `hooks/hooks.json`. |
| Repository instructions | `AGENTS.md`/ `CLAUDE.md` at root and API scope. Client discovery and precedence are in CLIENTS.md. |
| ast-grep and Lintsure | ast-grep reads `sgconfig.yml` and `rules/ast-grep/`. Lintsure guards read `.lintsure/rules.yml`. Its static scan checks the source separately and has its own scanner configuration. |
| Graphify and Codebase Context | Graphify reads source and ignore rules and generates `graphify-out/graph.json`. Codebase Context indexes the selected repository and stores project memory under `.codebase-context/`. |
| Shared workflow and Loop Engineering | The skill and reviewer use `LOOP.md`, `STATE.md`, `loop-budget.md` and `loop-constraints.md`. The upstream gate CLI consumes `gate.yaml` directly. The tool's own init command can generate a separate starter scaffold. |
| Checker and CI | `scripts/check.py` invokes the scanner, ast-grep and Node tests. Protect the check and policy in your CI before treating them as a merge gate. |

## 2. Developer setup

### Prerequisites and pinned releases

Use Git, Node.js 22+, npm/npx, Python 3.11.5–3.14 and a supported agent client with an approved model account. Install uv and make `graphify` available on PATH. The project checker uses local npm binaries and Python’s standard library. Examples use PowerShell unless marked otherwise. Run commands in the sample repository root unless a block specifies a different directory.

| Component | Target version | Source |
| --- | --- | --- |
| Graphify CLI | `graphifyy==0.9.129` | [PyPI](https://pypi.org/project/graphifyy/0.9.129/) · [repository CLI docs](https://github.com/Graphify-Labs/graphify#using-the-graph-directly) |
| Codebase Context | `2.3.1-beta.0` | [published beta and CLI/MCP choices](https://github.com/PatrickSys/codebase-context#published-beta-231-beta0-stable-220) |
| ast-grep | `@ast-grep/cli@0.51.3` | [repository](https://github.com/ast-grep/ast-grep) · [configuration](https://ast-grep.github.io/guide/scan-project.html) |
| Lintsure | `0.3.22` | [npm](https://www.npmjs.com/package/lintsure/v/0.3.22) · [project documentation](https://github.com/lintsure/lintsure) |
| Loop Engineering | `@cobusgreyling/loop@0.2.0` | [CLI front door](https://github.com/cobusgreyling/loop-engineering/blob/main/docs/cli-front-door.md) |

In a fresh checkout, install the checker packages locally. `--no-save` keeps this fixture dependency declaration minimal. In a product repo pin reviewed dependencies in a committed lockfile or provide reviewed offline binaries.

```powershell
npm.cmd install --no-save --no-package-lock --no-audit --no-fund @ast-grep/cli@0.51.3 lintsure@0.3.22
npx.cmd --yes --package=@ast-grep/cli@0.51.3 -- ast-grep --version
node --test
python scripts/check.py
```

On macOS and Linux use `npm` and `npx` instead of `npm.cmd` and `npx.cmd`. Expect the version to be 0.51.3, two project tests to pass, and each checker line to say Passed on a clean baseline. The upstream quick scan is `npx --yes lintsure scan`. The sample checker uses the pinned local CLI and `--fail-on gap`. It prints advisory findings for manual review. Only use the full scan passed status when the tools were available and returned successful exits.

Install Graphify and check that the executable responds:

```powershell
uv tool install graphifyy==0.9.129
graphify --version
$env:GRAPHIFY_BACKEND = 'none'
$env:GRAPHIFY_QUERY_LOG_DISABLE = '1'
graphify extract . --code-only
Test-Path graphify-out/graph.json
graphify def healthResponse
```

The unpinned upstream install is `uv tool install graphifyy`. If uv is absent, install it with `winget install astral-sh.uv` on Windows and reopen the shell, or install the pinned release in a Python virtual environment and use its executable. On POSIX use `export GRAPHIFY_BACKEND=none GRAPHIFY_QUERY_LOG_DISABLE=1` and `test -f graphify-out/graph.json`. Expect `apps/api/routes/health.js` and a line number. Treat edges as static leads, then read the cited code.

Install Graphify’s separate client skill if you want the assistant-facing Graphify command. From the shell, select the line for your client. The pinned build and update in this package use the shell Graphify CLI.

| Client | Graphify skill install |
| --- | --- |
| Codex | `graphify install --project --platform codex`, then select Graphify from the `$` menu. This checkout lists `maker-checker:graphify`. |
| Claude Code | `graphify claude install --project`, then `/graphify` in Claude Code |
| Cursor | `graphify cursor install --project`, which writes `.cursor/rules/graphify.mdc` |
| Gemini CLI | `graphify install --project --platform gemini` |
| OpenCode | `graphify install --project --platform opencode` |
| Generic Agent Skills | `graphify install --project --platform agents` |

Inspect installer output before staging anything. The alternate generic target `skills` aliases `agents`. [Graphify install matrix](https://github.com/Graphify-Labs/graphify#install)

Install the **custom** maker–checker skill by keeping the complete `.agents/skills/maker-checker-loop/` directory in the sample checkout. For a different repo in PowerShell, run the following from the sample root after setting `$targetRepo` to the other checkout’s absolute path:

```powershell
New-Item -ItemType Directory -Force (Join-Path $targetRepo '.agents/skills') | Out-Null
Copy-Item -Recurse -Force '.agents/skills/maker-checker-loop' (Join-Path $targetRepo '.agents/skills')
```

Also copy or adapt the applicable policy, rules and checker listed above. Follow [CLIENTS.md](CLIENTS.md) for plugin clients, precedence and MCP registration. In Codex the documented command is:

```powershell
codex mcp add codebase-context -- npx -y codebase-context@2.3.1-beta.0
codex mcp list
```

The npm beta tag matched `2.3.1-beta.0` during verification; stable was `2.2.0`. The beta is intentional because it starts new indexes in keyword-only mode, whereas an unpinned install can resolve to a different release or an existing local copy. To force a preexisting index back to keyword mode, run `npx -y codebase-context@2.3.1-beta.0 reindex --no-embeddings`.

After restarting Codex, enter the following **inside the client**, replacing the placeholder with the absolute checkout path. The visible tool invocation and successful response demonstrate an MCP round trip. The MCP protocol smoke test in [VERIFICATION.md](VERIFICATION.md) records the direct server outcome separately.

```text
Call Codebase Context get_memory with project set to <absolute checkout path>. Show the returned result. Then use its repository map or code-search tool to find healthResponse and open that source.
```

The shell interface separately provides `map`, `search --query`, `status`, `reindex` and client setup with `init`. `get_memory` and `remember` are MCP tools. Repository maps and pattern reports show examples and observed practices. Use memory for explicitly recorded team conventions and keep approved source as the final authority. [Codebase Context interface and storage](https://github.com/PatrickSys/codebase-context)

Lintsure’s upstream `skills` subcommand manages its own supporting skills. The maker–checker package invokes the scanner directly. In 0.3.22, `skills --help` returns an unknown-option message and lists the accepted flags. Try `npx --yes lintsure@0.3.22 skills --here` in a disposable checkout for the project preview. Review any resulting configuration before adoption. [Lintsure setup](https://github.com/lintsure/lintsure#more-ways-to-run-it)

### Daily use and walkthrough

Enter this **in Codex** from the root. Use the equivalent skill invocation in the other clients.

```text
$maker-checker:maker-checker-loop L2. Add service: "api" to the /health JSON body. Preserve HTTP 200, application/json and status: "ok". Reuse jsonResponse in apps/api/routes/health.js. Extend the existing test. Run the full checker, refresh the code graph and record the outcome in STATE.md. Prepare the patch for review.
```

The targeted lookup is `graphify def healthResponse`. Inspect the call in `apps/api/router.js`, then the response helper and test. The implementation changes one payload field and the test asserts the full body. In a **separate clean checkout**, apply the included fixtures to reproduce the same result without having a model edit the files:

```powershell
$projectPrefix = git rev-parse --show-prefix
git apply "--directory=$projectPrefix" patches/health-service.patch
python scripts/check.py
graphify update .
git apply "--directory=$projectPrefix" patches/duplicate-serialization.patch
python scripts/check.py
git apply -R "--directory=$projectPrefix" patches/duplicate-serialization.patch
python scripts/check.py
```

The second patch preserves the response contract but duplicates the serialization. Expect the tests to pass and ast-grep to fail with `api-route-json` at `apps/api/routes/health.js`. Reversing that patch restores the passing implementation. Keep this negative test in an isolated checkout. After the first positive run, add a STATE record with the body/header assertions, command exits, actual attempt count, graph result and human reviewer.

| Task type | Copy-ready agent task after skill invocation |
| --- | --- |
| Frontend | L2. Update `apps/web/status.js` so a down service displays “Service unavailable”. Keep “Operational” for ok. Update the status-label test, pass the checker, and show that API files were untouched. |
| Backend | L2. Add `service: "api"` to the existing `/health` response. Keep status 200, JSON content type and the existing status field. Use `jsonResponse` and extend the route test. Pass the checker. |
| Full stack | L2. Add the API service field and show “Operational (api)” in `statusLabel` when health is ok and a service identifier exists. Keep “Operational” for older payloads and preserve the down label. Extend the existing API and web tests and pass the checker. |

### Shell cheat sheet

```powershell
graphify def healthResponse
graphify callers healthResponse
graphify chain routeRequest jsonResponse
graphify outline apps/api/routes/health.js
graphify query 'healthResponse'
npx.cmd --yes --package=@ast-grep/cli@0.51.3 -- ast-grep run --lang JavaScript --pattern 'jsonResponse($$$ARGS)' apps/api/routes/health.js
npx.cmd --yes --package=@ast-grep/cli@0.51.3 -- ast-grep scan -c sgconfig.yml apps/api
$env:LINTSURE_PACKAGES = 'offline'
npx.cmd --yes lintsure@0.3.22 scan . --fail-on gap
npx.cmd --yes @cobusgreyling/loop@0.2.0 cost --pattern daily-triage --level L1
```

Loop Engineering estimates model spend. Use it as a planning input. Try its initializer in a **separate empty scratch directory** so its scaffold cannot overwrite the sample's policy. From that directory:

```powershell
npx.cmd --yes @cobusgreyling/loop@0.2.0 init . -p daily-triage -t claude
npx.cmd --yes @cobusgreyling/loop@0.2.0 doctor .
npx.cmd --yes @cobusgreyling/loop@0.2.0 status .
npx.cmd --yes @cobusgreyling/loop@0.2.0 gate --help
```

Its init scaffolds the chosen pattern and client. Doctor checks scaffold health. Status reads run logs. The gate evaluates candidate paths and action, and the separate context circuit breaker evaluates run history. From this sample root, try `npx.cmd --yes @cobusgreyling/loop@0.2.0 gate check --action commit --paths apps/api/routes/health.js` and repeat with `--paths .env`. Expect exit 0 for the route and 2 for escalation on the secret path. Run against the base revision’s approved policy in automation. [Loop Engineering CLI](https://github.com/cobusgreyling/loop-engineering/blob/main/docs/cli-front-door.md) · [Gate contract](https://github.com/cobusgreyling/loop-engineering/blob/main/tools/loop-gate/README.md)

### Tracking and rollout

| Commit | Ignore or keep local |
| --- | --- |
| Skills, manifests, hook source, instructions and structural rules | Local agent credentials, private settings and reusable caches |
| Approved `.codebase-context/memory.json` after review | Other generated `.codebase-context/` entries and `graphify-out/` |
| Policy, fixtures and sanitized evidence you intend to share | Dependency directories, generated scanner reports and secret files |

The included `.gitignore` uses `/.codebase-context/*` semantics through the repo-relative pattern `.codebase-context/*`, with `!.codebase-context/memory.json` keeping approved memory trackable. Review the files actually indexed by each tool. Ignoring a previously tracked secret leaves it in Git history.

**Week 1, L1.** Run real triage tasks in a read-only profile. Record retrieval accuracy, time to owner, tokens, projected cost, false positives and missing checks. Compare with normal targeted search on the same tasks.

**Week 2, L2.** Use low-risk tickets. Require a green checker and human review. Record escaped violations, retries, reviewer corrections and median token/cost change. Keep a negative fixture in CI to ensure rules still reject known drift.

**L3 eligibility.** For a narrowly scoped pilot, require a named owner, a reviewed allowlist, functioning deny/stop controls and repeated successful L2 evidence. A proposed starting bar is ten eligible L2 runs with complete checks, zero escaped scope violations, and accepted cost and false-positive rates. Rehearse timeout, unavailable-checker, budget and out-of-scope behavior. Enable via a separately provisioned trusted runner with metering and branch protection. The sample policy disables unattended runs.

### Resource footprint

See [VERIFICATION.md](VERIFICATION.md) for host measurements, fixture size and a paired navigation comparison. Capture a representative product repo before setting a budget. For GNU/Linux run a cold index then warm lookups with `/usr/bin/time -v`, measure installed environments and generated dirs with `du -sh`, and collect input/output usage from the selected agent. Run with warm package caches and record indexing and lookup separately. CPU seconds and wall seconds identify busy time, and peak RSS is platform-specific. If processes spawn workers, use a job/cgroup measurement for simultaneous memory usage.

| Original proposal | Assessment |
| --- | --- |
| 150–400 MB RAM for local parsing and checks | Estimate. Check each command and process tree on your language mix. |
| Optional embeddings add 1–2 GB RAM | Unverified. Provider, model, batch and backend determine the memory and model cache. |
| 150–250 MB installed CLI tools | Estimate. Measure isolated Python and Node environments including runtime/model caches separately. |
| 1–15 MB index per repo | Estimate. Record graph JSON, graph artifacts and keyword storage separately. |
| 50–150 tokens for targeted graph results | Estimate. Definition, outline and broad traversal return different amounts of text. See the paired sample. |
| 5,000–30,000+ tokens for broad reads/searches | Unverified for representative repos. The deliberately small fixture cannot establish these ranges. |
| GPU / Docker | No GPU or Docker needed for this sample’s code-only graph, keyword index, scanners and tests. Optional runtimes have their own requirements. |
| Model token use | Code-only Graphify, keyword indexing and scanners use local computation. Tool output, skill text and code included in an agent turn can count toward provider context. |

### Security and privacy

| Component | Reads and writes | External flow and control |
| --- | --- | --- |
| uv, PyPI, npm/npx | Package manifests, wheels/tarballs, dependency trees and caches. Install scripts can execute with installer permissions. | Registry requests reveal package names and versions. Use approved mirrors, pinned artifacts and isolated project installs. A cold `npx` can fetch packages even when the tool itself works offline. |
| Graphify code-only | Code and ignore files to graph, cache and report. Query logs can retain questions locally. | Upstream reports local AST parsing and no telemetry. Use `--code-only`, `GRAPHIFY_BACKEND=none` and `GRAPHIFY_QUERY_LOG_DISABLE=1` for this setup. |
| Graphify mixed media | Text docs, PDFs and images may be read/extracted for semantic processing. Multimedia paths may also use model downloads. | The selected assistant/backend may receive content. Use approved corpora and backends. Default to code-only with sensitive repositories. |
| Codebase Context beta | Local repository map, keyword index, contexts and `memory.json`. | Default fresh keyword mode needs no embedding endpoint or model download. Optional local embeddings can download a model. A configured remote embedding endpoint receives code chunks. MCP sends results to the client over stdio. Review indexes and memory before sharing. |
| ast-grep | Reads ASTs and project rules, emits paths and findings. | Local invocation of an installed binary. Keep registry installation separate. No network behavior was instrumented for this package. |
| Lintsure | Source and scanner settings for static analysis. Drift Guard checks edits against rules and protected paths. Danger Guard checks shell actions and selected changes within its supported adapters. | The static scanner engine operates locally. Package guard can ask npm about package metadata and OSV about versions. Set `LINTSURE_PACKAGES=offline` in the agent/guard environment to disable its online package checks. Explicit `lintsure deps` contacts OSV. Hosted workspace integrations can transmit finding metadata. |
| Loop Engineering | Pattern, policy, usage/run logs and reports. | Local scaffold/estimate commands do not require submitting project source to a model. An execution harness and any Foundry/model integration use their configured provider. |
| Coding client | Task, instructions, scoped files and selected tool results. Writes logs/session state according to client configuration. | A remote provider can receive those inputs and generated output. Govern model, retention, telemetry, trust and egress per client and provider. Local scanner settings do not govern this connection. |

The sample excludes `.env` and `.env.*` from Git and Graphify. Keep actual secrets outside the indexed checkout and omit them from prompts, memory and STATE. Validate the Codebase Context file set before use on sensitive repositories. Inspect scanner output in a trusted terminal. Guard findings may expose source paths or snippets. Lintsure Drift Guard can check protected paths or forbidden practices in reviewed configuration, and Danger Guard can flag or block recognized destructive operations through installed adapters. These controls complement the host’s permissions.

Lintsure’s adapters and features vary by client and version. The project documents Claude Code, Codex, Gemini CLI and Grok Build for live guarding, with additional setup/skill integrations. This sample installs its own Claude hooks and a scanner across all five clients. The rule inventory and measured release count appear in [VERIFICATION.md](VERIFICATION.md). Mappings cover examples such as injection or hard-coded credentials (OWASP/CWE), handling of personal data (GDPR), and logging or human oversight indicators (EU AI Act). These are static signal mappings supplied by Lintsure. Review applicability and effectiveness with your security and governance owners. [Lintsure repository](https://github.com/lintsure/lintsure) · [Drift Guard](https://lintsure.com/docs/drift-guard) · [Danger Guard](https://lintsure.com/docs/danger-guard) · [Graphify privacy](https://github.com/Graphify-Labs/graphify#privacy) · [Codebase Context privacy](https://github.com/PatrickSys/codebase-context#privacy-and-storage)

### Engineering verdict

| Situation | Adopt | Maintenance trade-off |
| --- | --- | --- |
| Polyglot monorepo or roughly 10,000+ lines | Pilot targeted graph lookups, scoped instructions and one checker per critical boundary | Check parser coverage, index staleness and ownership of language-specific rules. |
| Recurring architecture drift | Start with ast-grep and review rules for the most common violation | Encode concrete patterns and update rules when boundaries change. |
| High model token usage | Compare targeted graph versus narrow text search on identical tasks | Include graph freshness, missed callers and rework in the comparison. |
| Strict data handling | Use local code-only/keyword modes and an approved model environment | Audit file selection and egress. Review project memory before committing it. |
| Small script or prototype | Use instructions and tests initially | A static rule is justified when a failure repeats. Index maintenance usually adds little at this size. |
| Greenfield service | Establish one architecture pattern and test path first | Graph navigation improves as the codebase gains real relationships. |
| Limited maintenance capacity | Pick one recurring check and one owner | Add integrations only when a team can keep versions, rules and hooks current. |

## 3. Team onboarding

Use the [ten-slide outline](ONBOARDING.md) and [final verification table](VERIFICATION.md). The walkthrough uses the same /health change and duplicate-serialization fixture throughout.
