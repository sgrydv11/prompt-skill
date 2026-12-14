---
name: low-token-mode
description: Keep a scoped coding task within a tight context budget. Use when asked for concise diffs, targeted reads, or minimal test and tool output.
---

- Find the nearest definition and callers with `rg -n` or an equivalent. Read only relevant line ranges and nearby tests. Broaden the search only when the evidence requires it.
- Edit the smallest coherent block. Return the diff or changed blocks and a one-line summary or verification result. Omit unchanged code.
- Run the nearest single-file test during iteration. Run broader checks when repository instructions or cross-module changes require them.
- Summarize tool failures in one line with the failing command or check, the file and line when available, and the root cause. Keep full logs out of the response unless requested.
