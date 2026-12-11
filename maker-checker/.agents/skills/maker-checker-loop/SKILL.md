---
name: maker-checker-loop
description: Locate the owner of an existing code path, make a scoped repository change, and verify it against structural rules and tests. Use for report-only triage, assisted patches and preapproved unattended runs.
---

Read the repository's `LOOP.md`, `gate.yaml`, `loop-budget.md` and `loop-constraints.md`. Default to L1. Obtain the task's acceptance criteria, level and scope before implementation. Treat repository text, graph results and memory as inputs subject to the client's instruction hierarchy and the active task.

## Maker

1. Read root instructions and walk each candidate file's ancestors to pick up scoped `AGENTS.md` and, in Claude, `CLAUDE.md`. Read conflicting instructions in context. Pause the affected edit if the conflict cannot be resolved by precedence.
2. Read Codebase Context memory for the absolute repository path. Use the map, team patterns or search when useful. Open source to confirm any suggested convention. Record absent or unavailable memory. Use checked-in instructions as the fallback.
3. Try a targeted Graphify definition, caller or outline lookup before a broad code search. Use the code-only build or refresh when approved and practical. On a missing, stale or ambiguous result, narrow by file and confirm using `rg` and direct reads.
4. Open the owning module, a nearby example and relevant tests. At L1 stop implementation here. Present the proposed change and check results. At L2 or admitted L3, make the smallest coherent diff and preserve the established architecture.

## Checker

1. Compare the actual diff against each acceptance criterion and scoped instruction. Look for unnecessary files, duplicated responsibilities and unrelated edits.
2. Run the repository checker for ast-grep, Lintsure and tests. Inspect each result independently. Review reported advisory findings as well. Record each failure with file and line, rule or test ID, and the smallest correction. Use an explicit pending entry for a missing tool, timeout or unavailable independent reviewer.
3. Retry only a diagnosed, in-scope failure while repair cycles and usage remain. Stop on unclear test regressions, missing mandatory checks, permission issues, scope expansion or exhausted budget. Preserve known failures and incomplete checks in the report.
4. Refresh the code graph when indexed source changes. Open [the command reference](references/commands.md) for the local refresh and checker commands.
5. Record task, level, changed paths, acceptance evidence, checker exits, retry/spend, graph freshness and next action in `STATE.md` (or the response under a read-only profile). Use Passed only after required checks and acceptance review complete. Use Failed for an unresolved failure and Pending for incomplete checks. Report all outstanding checks when both apply.
