# Maker and checker

Run the shared `maker-checker-loop` skill from the repository root. Default to L1. The request must authorize L2 before implementation. L3 is disabled until a trusted runner and human owner satisfy the admission conditions in `loop-constraints.md`. Use `gate.yaml` for the Loop Engineering path and action gate.

Use one worktree and one writer per task. Two phases can run within the same agent session. The checker reviews the actual diff and tool results against the original task. The L2 reviewer is a human.
