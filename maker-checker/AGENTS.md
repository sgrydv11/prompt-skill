# Repository instructions

- MUST use the existing response helper for JSON responses. Read directory instructions before editing.
- MUST validate the acceptance criteria and run `python scripts/check.py` for a proposed implementation.
- SHOULD extend the module that owns the behavior and add the narrowest useful test.
- MUST NOT introduce parallel implementations, add a directory for an existing responsibility, or put secrets into memory, graph inputs or STATE.md.
- Allowed example: add a service identifier to the response produced by `healthResponse` in `apps/api/routes/health.js`.
- Rejected example: serialize the response inside the route or move duplicate serialization into a new directory. The direct-call case is covered by ast-grep. Architectural duplication elsewhere is reviewed in the diff.
