"""Local checks based on Starfield's mandate tutorial, plus factory room rules.
https://starfieldlabs.ai/ai-tutorials/write-agent-mandate-ai-hackathon-team
"""
import argparse
from pathlib import Path
import re

SECTIONS = ("Owns", "Picks up work", "Passes work on", "Says no when", "Room rules")
PATTERNS = {
    "endpoint path": r"(?<!\w)/[\w{]",
    "possible HTTP status": r"\b[1-5]\d\d\b",
    "backtick": r"`",
    "comparison": r"\b(best|worst|most|least|fastest|latest|highest|lowest|largest|smallest|slowest|newest|oldest)\b",
}


def check(body):
    for title in SECTIONS:
        parts = re.split(rf"^## {re.escape(title)}[ \t]*$", body, flags=re.M)
        if len(parts) != 2 or not re.split(r"^## ", parts[-1], flags=re.M)[0].strip():
            yield f"missing, duplicate or empty section {title}"
    for number, line in enumerate(body.splitlines(), 1):
        for label, pattern in PATTERNS.items():
            if re.search(pattern, line, re.I):
                yield f"{number}: {label}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("files", nargs="+", type=Path)
    paths = parser.parse_args().files
    count = 0
    for path in paths:
        for finding in check(path.read_text(encoding="utf-8")):
            print(f"{path}:{finding}")
            count += 1
    print(f"{len(paths)} mandates, {count} findings")
    raise SystemExit(int(count != 0))
