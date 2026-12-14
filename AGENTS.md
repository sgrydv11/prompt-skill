# Project guide

Run commands from `maker-checker/`. No build step. Node.js 22+. Install checker tools per `maker-checker/README.md` before linting.

- Syntax: `node --check apps/api/routes/health.js`
- Structural lint: `npx --offline --no --package=@ast-grep/cli -- ast-grep scan -c sgconfig.yml apps/api`
- Single-file test: `node --test apps/api/test/health.test.js`
- Required final checker: `python scripts/check.py`

`apps/api/` holds routes, HTTP helpers, and API tests. `apps/web/` holds frontend code and tests. `rules/` and `scripts/` hold checks. Read scoped instructions. Extend existing modules, use `jsonResponse` for JSON routes, and preserve the HTTP contract unless asked to change it.

## Universal Low-Token & Context Hygiene

- Output only diffs or modified blocks and one line of explanation. Locate with `rg` or `grep`, then read targeted ranges with `sed` or a PowerShell equivalent.
- Remind the user before large tasks to check usage with Claude `/usage`, Codex `/status`, or the client's context counter.
- After each subtask, suggest `/compact` in Claude or Codex, or start a new chat with a short handoff.
- For unrelated tasks, suggest Claude `/clear` or Codex/Grok `/new`.
- After a failed attempt, suggest Claude `/rewind`, Grok `/undo` where available, or selective Git rollback after inspecting the diff. Preserve user edits.
- Use a fast model for routine edits. Suggest Claude `/advisor opus` where available or Codex/Grok `/model` for complex architecture or debugging.
