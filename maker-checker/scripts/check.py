"""Run the sample's independent checks and preserve incomplete results."""
import os
from pathlib import Path
import shutil
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]


def run(name, command, failure_code, env):
    print(f"== {name} ==", flush=True)
    try:
        result = subprocess.run(
            command, cwd=ROOT, env=env, capture_output=True, text=True,
            encoding="utf-8", errors="replace", timeout=50, check=False,
        )
    except (OSError, subprocess.TimeoutExpired) as error:
        print(f"Pending: {name}: {error}")
        return "Pending"

    print(result.stdout, end="")
    print(result.stderr, end="")
    if result.returncode == 0:
        status = "Passed"
    elif result.returncode == failure_code:
        status = "Failed"
    else:
        status = "Pending"
    print(f"{status}: {name} (exit {result.returncode})", flush=True)
    return status


def npm_check(name, package, binary, arguments, env):
    suffix = ".cmd" if os.name == "nt" else ""
    launcher = ROOT / "node_modules" / ".bin" / f"{binary}{suffix}"
    if not launcher.is_file() or not shutil.which("node"):
        print(f"Pending: {name}: install {package} locally and add Node to PATH.")
        return "Pending"
    return run(name, [str(launcher), *arguments], 1, env)


def main():
    env = {**os.environ, "LINTSURE_PACKAGES": "offline"}
    statuses = [
        npm_check("ast-grep", "@ast-grep/cli", "ast-grep",
                  ["scan", "-c", "sgconfig.yml", "apps/api"], env),
        npm_check("Lintsure", "lintsure", "lintsure",
                  ["scan", ".", "--fail-on", "gap"], env),
        run("project tests", ["node", "--test"], 1, env),
    ]
    if "Failed" in statuses:
        return 1
    return 2 if "Pending" in statuses else 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    raise SystemExit(main())
