"""Claude Code hook adapter for projects with this sample's checker."""
import json
from pathlib import Path
import re
import subprocess
import sys

DESTRUCTIVE = re.compile(
    r"\b(?:rm\s+(?:-[\w-]+\s+)*-[\w-]*[rf][\w-]*|"
    r"git\s+(?:reset\s+--hard|clean\s+-[\w-]*f|push\b[^\n;&]*(?:--force|-f\b))|"
    r"remove-item\b[^\n;&]*(?:-recurse|-force)|"
    r"drop\s+(?:database|table)|format(?:\.com)?\s+[a-z]:)",
    re.IGNORECASE,
)
NAVIGATION = re.compile(r"(?:^|[;&|]\s*)(?:rg|grep|find|git\s+grep)\b")


def main():
    event = json.load(sys.stdin)
    tool = event.get("tool_name")
    arguments = event.get("tool_input", {})
    root = Path(event["cwd"]).resolve()

    if event["hook_event_name"] == "PreToolUse":
        command = arguments.get("command", "")
        if tool == "Bash" and DESTRUCTIVE.search(command):
            print(json.dumps({"hookSpecificOutput": {
                "hookEventName": "PreToolUse",
                "permissionDecision": "deny",
                "permissionDecisionReason": "Destructive command matches the repository guard. Ask the owner for a safe scoped plan.",
            }}))
        elif tool in {"Read", "Glob", "Grep"} or NAVIGATION.search(command):
            if (root / "LOOP.md").is_file():
                print(json.dumps({"hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "additionalContext": "For new code navigation in the maker loop, try a targeted Graphify lookup first. Verify in source. Continue with narrow search if the graph is missing or stale.",
                }}))
        return

    if event["hook_event_name"] != "PostToolUse":
        return
    path = arguments.get("file_path")
    checker = root / "scripts" / "check.py"
    if not path or not checker.is_file() or not (root / "gate.yaml").is_file():
        return
    try:
        relative = (root / path).resolve().relative_to(root)
    except ValueError:
        return
    if relative.parts[0] != "apps" or relative.suffix != ".js":
        return
    try:
        result = subprocess.run(
            [sys.executable, str(checker)], cwd=root, capture_output=True,
            text=True, encoding="utf-8", errors="replace", timeout=165, check=False,
        )
        detail = "\n".join((result.stdout + result.stderr).splitlines()[-40:])
        message = f"Post-edit checker exit {result.returncode}. Review the final diff and rerun the full checker.\n{detail}"
    except (OSError, subprocess.TimeoutExpired) as error:
        message = f"Post-edit checker pending: {error}. Run python scripts/check.py explicitly."
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PostToolUse", "additionalContext": message,
    }}))


if __name__ == "__main__":
    main()
