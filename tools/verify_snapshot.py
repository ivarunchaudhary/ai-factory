"""Run one verification command in a fresh committed tree, optionally adding a pass tag."""
import argparse
from pathlib import Path
import subprocess
import tarfile
import tempfile


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def check_extracted_tests(folder, sha, protected):
    """Git archive can omit or rewrite files via export-ignore and export-subst."""
    entries = subprocess.check_output(
        ["git", "--literal-pathspecs", "ls-tree", "-rz", sha, "--", *protected])
    for entry in entries.split(b"\0"):
        if not entry:
            continue
        header, path = entry.split(b"\t", 1)
        mode, kind, oid = header.decode().split()
        name = path.decode()
        actual = Path(folder) / name
        if (kind != "blob" or mode == "120000" or actual.is_symlink()
                or not actual.is_file() or git("hash-object", "--no-filters", "--", str(actual)) != oid):
            raise ValueError(f"missing or altered protected file {name}")


def verify(candidate, baseline, protected, required, command, tag=None):
    sha = git("rev-parse", "--verify", "--end-of-options", candidate + "^{commit}")
    start = git("rev-parse", "--verify", "--end-of-options", baseline + "^{commit}")
    git("merge-base", "--is-ancestor", start, sha)
    for name in [*protected, *required]:
        if not name or Path(name).is_absolute() or ".." in Path(name).parts:
            raise ValueError("expected a repository-relative input")
    for name in protected:
        git("cat-file", "-e", f"{start}:{name}")
        git("--literal-pathspecs", "diff", "--quiet", start, sha, "--", name)
    if tag:
        git("check-ref-format", "refs/tags/" + tag)
        if tag.startswith("-") or git("tag", "--list", tag):
            raise ValueError("invalid or existing tag")
    print("Checking", sha, flush=True)
    with tempfile.TemporaryDirectory() as folder, tempfile.TemporaryFile() as archive:
        subprocess.run(["git", "archive", "--format=tar", sha], stdout=archive, check=True)
        archive.seek(0)
        with tarfile.open(fileobj=archive) as tree:
            tree.extractall(folder, filter="data")
        for name in [*protected, *required]:
            if not (Path(folder) / name).exists():
                raise ValueError(f"missing committed input {name}")
        check_extracted_tests(folder, sha, protected)
        subprocess.run(command, cwd=folder, check=True)
    if tag:
        git("tag", tag, sha)
    return sha


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("candidate")
    parser.add_argument("--baseline", required=True)
    parser.add_argument("--protect", action="append", required=True)
    parser.add_argument("--require", action="append", default=[])
    parser.add_argument("--tag")
    parser.add_argument("command", nargs="+")
    args = parser.parse_args()
    try:
        verify(args.candidate, args.baseline, args.protect, args.require, args.command, args.tag)
    except subprocess.CalledProcessError as exc:
        parser.exit(1, f"BLOCKED {exc.cmd[0]} exited {exc.returncode}\n")
    except (ValueError, OSError, tarfile.TarError) as exc:
        parser.exit(1, f"BLOCKED {exc}\n")
