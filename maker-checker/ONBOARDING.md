# Maker–checker team onboarding

## 1. Stop Prompting, Design the Loop

- Give the maker a clear outcome and narrow scope.
- Give the checker criteria it can verify against a diff.
- Require recorded evidence before handing a change to review.

**Speaker notes.** A task starts with what should change and what must stay true. The same agent can run both phases. A teammate makes the L2 merge decision.

**Visual idea.** A loop from task to maker to checker, with one repair arrow and separate exits for review and stop.

## 2. The Problem

- Broad source reads can fill context before the agent finds the owner.
- Unclear boundaries lead to duplicated code and directories.
- A passing behavior test can miss an architecture violation.

**Speaker notes.** The health demo keeps working when JSON serialization is duplicated. A behavioral test alone cannot show that the route still uses the shared helper.

**Visual idea.** Place the narrow path from router to response helper beside a second path that duplicates the helper.

## 3. The Architecture

- Scoped repository instructions define ownership and constraints.
- Codebase Context returns maps, search results and team memory.
- Graphify provides definitions, callers and outlines.
- ast-grep and Lintsure inspect code alongside the project tests.
- Loop Engineering estimates spend and offers scaffolds for explicit autonomy policy.

**Speaker notes.** The skill carries the maker and checker procedures across clients. The repo owns its actual rules and acceptance tests. The local checker provides a single runnable entry point.

**Visual idea.** Six component boxes grouped below the Maker and Checker phases, with Loop Engineering shown next to run policy.

## 4. The Maker

- Read root and service instructions.
- Ask Codebase Context for approved conventions.
- Look up `healthResponse` and cross-check the caller in source.
- Extend the existing module and update its test.

**Speaker notes.** Scope the task before opening files. If the graph is stale or absent, use a narrow code-only rebuild where allowed or search for the symbol and inspect the source.

**Visual idea.** Show `routeRequest → healthResponse → jsonResponse` with file names below the nodes.

## 5. The Checker

- Match the diff to the task and service rules.
- Run the structural scan, Lintsure and project tests.
- Report file, rule or test, and minimal corrective action.
- Retry a diagnosed failure within budget and record remaining checks.

**Speaker notes.** A missing tool leaves a pending check. The Claude hook can produce early findings after an edit. The final explicit checker and acceptance review use the complete diff.

**Visual idea.** Three result rows for ast-grep, Lintsure and tests, plus the final acceptance review.

## 6. One Skill Across Five Clients

- Codex selects the skill through the `$` menu. The sample lists `maker-checker:maker-checker-loop`.
- Claude Code uses the namespaced plugin command and bundled hooks.
- Cursor uses the copy under `.cursor/skills`.
- Gemini CLI and OpenCode can load the shared project skill.
- All five can use the explicit checker.

**Speaker notes.** MCP configuration and scoped instructions differ by client. Register Codebase Context and check for a real `get_memory` result. Use the verification table to distinguish observed runs from documentation-based setup.

**Visual idea.** Five columns with one skill root feeding each client and a common checker row.

## 7. Resource Footprint and Security

- Record cold indexing and warm lookup separately.
- Compare retrieval text for the same task and checkout.
- Code-only AST parsing and the keyword index run locally.
- Mixed-media extraction, optional remote embeddings and the agent can use model APIs.
- Keep package downloads and online dependency checks visible.

**Speaker notes.** Use the measured fixture values in VERIFICATION.md, including their process and repo boundaries. Treat installed size and token estimates as workload-specific. Lintsure’s package guard offline setting does not govern the agent connection.

**Visual idea.** Draw a local repository boundary with arrows to package registries, optional providers and the configured coding model.

## 8. One Task End to End

- Ask for `service: "api"` on `/health` and preserve the HTTP contract.
- Run `graphify def healthResponse` and inspect the helper and test.
- Add the payload field and extend the existing assertion.
- Run the checker, refresh the graph and record the outcome.
- Apply the negative fixture to demonstrate the structural rule.

**Speaker notes.** The passing diff keeps the shared `jsonResponse` call. The negative fixture recreates the JSON response locally, so the test still passes while `api-route-json` should flag the route. Restore the fixture and compare the exits. Use the recorded observations from VERIFICATION.md for the demo.

**Visual idea.** A sequence of five panels with the prompt, lookup, two-line diff, checker output and example STATE row.

## 9. When Adoption Pays Off

- Pilot where ownership is difficult to locate or drift recurs.
- Benchmark Graphify against the team’s existing search workflow.
- Start small if a repository has few modules or a fluid design.
- Name an owner for each rule and client integration.

**Speaker notes.** A monorepo may benefit from code navigation in one service and stronger structural checks in another. Evaluate review effort and rework along with output size.

**Visual idea.** A matrix of repository complexity and recurring drift, with the suggested starting controls in each cell.

## 10. Team Rollout and Q&A

- Week 1 runs L1 triage and measures context, cost and findings.
- Week 2 uses L2 patches with required checks and human review.
- Gate an L3 pilot on an allowlist, evidence, hard limits and a named owner.
- Rehearse check outages, timeouts and exhausted budgets.

**Speaker notes.** Use the ten-run sample threshold as a starting point the team can replace. L3 requires a trusted runner and protected merge path. Discuss who owns rules, how failures escalate and what evidence would justify pausing the rollout.

**Visual idea.** A two-week timeline followed by a gated L3 pilot, with an owner and measurable exit criteria at every stage.
