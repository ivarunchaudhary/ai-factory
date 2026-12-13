"""Read-only check for a new factory run. No messages or model requests."""
import argparse
import json
from pathlib import Path
import subprocess

from check_mandate import check

MANDATES = Path(__file__).resolve().parents[1] / "mandates"
CORE = ("planner", "builder", "checker", "gatekeeper")
EXTRA = ("builder-2", "debugger")


def read(*args):
    return subprocess.run(args, check=True, capture_output=True, text=True,
                          timeout=15).stdout.strip()


def workspace_issues(root):
    def git(*args):
        return read("git", "-C", str(root), *args)

    if Path(git("rev-parse", "--show-toplevel")).resolve() != root:
        yield "Select the root of the standalone job repository."
        return
    git("rev-parse", "--verify", "HEAD")
    if not git("ls-files", "--", "JOB.md") or not (root / "JOB.md").is_file():
        yield "Commit JOB.md before dispatch."
    if git("status", "--porcelain", "--untracked-files=normal"):
        yield "Review pending changes before dispatch."
    if any((root / name).exists() for name in ("PLAN.md", "PROGRESS.md", "LOG.md")):
        yield "Prior control files found. Select a fresh job checkout."


def seat_issues(root, seat):
    session = "factory-" + seat
    data = json.loads(read("band", "runtime", "template", "show", "--session",
                           session, "--json", "--reveal"))["template"]
    cwd = data.get("spawn_cwd")
    if not cwd or Path(cwd).resolve() != root:
        yield f"{session} points outside the selected job."
    path = MANDATES / (seat + ".md")
    instructions = read("band", "agent", "instructions", "show", "--session",
                        session, "--reveal")
    if not any(line.strip() == f"path: {path}" for line in instructions.splitlines()):
        yield f"{session} does not link to {path.name} in this factory."
    for finding in check(path.read_text(encoding="utf-8")):
        yield f"{session} {finding}"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("job", type=Path)
    parser.add_argument("--seats", type=int, choices=(4, 6), default=6)
    args = parser.parse_args()
    root = args.job.resolve()
    problems = []
    for seat in ("workspace",) + CORE + (EXTRA if args.seats == 6 else ()):
        try:
            problems.extend(workspace_issues(root) if seat == "workspace"
                            else seat_issues(root, seat))
        except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError, AttributeError) as error:
            # Do not print raw BAND template data or inherited runtime settings.
            problems.append(f"{seat} check failed ({type(error).__name__}). Check Git and BAND access.")
    for problem in problems:
        print(problem)
    if not problems:
        print(f"Fresh Git job and {args.seats} linked BAND templates verified.")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
