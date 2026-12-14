---
name: api-response-patterns
description: Change the sample API's routing or JSON response contract. Use for work under maker-checker/apps/api involving routes, response bodies, status codes, headers, or their tests.
---

- Read `maker-checker/apps/api/AGENTS.md` and the affected route, relevant test, and shared helper as needed.
- Extend the existing route handler. Use `jsonResponse` in `apps/api/http/response.js` for JSON serialization and retain the current HTTP status and headers unless the task changes them.
- For `/health`, from `maker-checker/` run `node --test apps/api/test/health.test.js`. Check status, content type, and the requested body in that test.
- Before handoff, run `python scripts/check.py` from `maker-checker/`. The `api-route-json` structural rule flags direct serialization in routes.
