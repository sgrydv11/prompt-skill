---
name: context-hygiene
description: Manage context and model usage during long coding tasks or task switches. Use when a session is crowded, a failed attempt needs undoing, or a task needs deeper reasoning.
---

| Trigger | Ask the user to do |
| --- | --- |
| Before a large task | Check Claude `/usage`, Codex `/status`, or Grok `/context` where available. Use the context indicator when a command is absent. |
| After a completed subtask | Use `/compact` in Claude or Codex. If compaction is unavailable, start a fresh chat with the goal, changed files, verification result, and next step. |
| Switching to an unrelated task | Use `/clear` in Claude or `/new` in Codex or Grok. |
| Failed attempt with no progress | Review the working diff. Use Claude `/rewind` or Grok `/undo` where supported. Verify whether the command also restores files. For Codex or any client lacking file undo, use `git restore --patch -- <path>` only for inspected, abandoned hunks. Preserve user changes. Retry after diagnosing the cause. |
| Genuinely complex design or debugging | Start with a fast model for routine work. For difficult decisions, use Claude `/advisor opus` when available or choose a reasoning model via `/model` in Codex or Grok. Return to a fast model for routine edits. |

Use the client's own command list if a release or surface differs. Keep handoffs short and exclude secrets and raw logs.
