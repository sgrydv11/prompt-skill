# Command reference

Run shell commands from the repository root. In PowerShell set `$env:GRAPHIFY_BACKEND = 'none'` and `$env:GRAPHIFY_QUERY_LOG_DISABLE = '1'`. In POSIX shells export those variables. For initial graph creation:

```sh
graphify extract . --code-only
graphify def healthResponse
graphify callers healthResponse
graphify chain routeRequest jsonResponse
graphify outline apps/api/routes/health.js
graphify query "healthResponse"
```

For the supplied code-only graph, use `graphify update .` with `GRAPHIFY_BACKEND=none`. Keep the build command available for recovery. Confirm the expected definition in `graphify-out/graph.json` through the CLI. Navigation is evidence to cross-check in code.

Through MCP use `get_memory` and provide the absolute `project` path. Inspect the exposed tool list if the client prefixes names. The shell equivalent for general discovery is `npx -y codebase-context@2.3.1-beta.0 map` or `npx -y codebase-context@2.3.1-beta.0 search --query healthResponse --limit 5`. When the connection is absent, consult approved checked-in memory and instructions.

```sh
python scripts/check.py
```

Exit 0 means automated checks passed. Exit 1 means at least one confirmed check failure. Exit 2 means at least one check is incomplete without a confirmed failure. Review each status line and use the final diff for manual acceptance. The checker avoids package downloads during a run and requires the install step in README.md.
