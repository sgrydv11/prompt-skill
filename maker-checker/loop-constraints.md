# Admission, checks and authority

| Gate | Enforcer |
| --- | --- |
| L1 reports and leaves application files unchanged | Skill instructions, read-only client profile for strict enforcement. Record results in the response when the profile forbids writing STATE.md. |
| L2 requires task authorization and prepares a reviewable patch | Maker preflight and human review on protected branches. Push and PR creation require user authorization. |
| L3 requires prior owner approval and opt-in | Trusted runner admission using this policy from the base revision. This sample ships without an unattended runner and L3 is disabled. |
| L3 paths, time, dollars, tokens and capabilities | Runner isolates the worktree, checks staged, unstaged and untracked paths against the approved allowlist, enforces provider limits and wall time, denies privileged actions and limits egress. Require this to exist before enabling L3. |
| Proposed commit or merge paths | The runner or reviewer passes all candidate paths to `loop gate check` with the actual action. The base revision's gate.yaml supplies the denylist and max file count. Pass in a separately metered ledger to the upstream circuit breaker if using it. |
| JSON serialization stays in the existing helper | ast-grep rule in scripts/check.py and diff review for alternative forms the rule misses. |
| Static scan and tests | scripts/check.py. In CI, make its status required and use reviewed tooling and rule files. |
| Destructive commands in Claude | PreToolUse denies known forms. Platform permissions and runner restrictions enforce the security boundary. |
| Acceptance criteria, minimum scope and retry budget | Checker review of diff and test evidence, tracked in STATE.md. |

MUST stop on destructive or privileged changes, secrets exposure, scope expansion, an unexplained failing test, or a spent budget. Eligible L3 tasks are preapproved, small and reversible. The sample allowlist is `apps/api/routes/health.js` and `apps/api/test/health.test.js`. Exclude credentials, auth, migrations, production configuration, dependency changes and external side effects. Permit only a patch or a branch in an approved sandbox. Keep merge approval with a human.
