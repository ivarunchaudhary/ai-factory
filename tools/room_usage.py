"""Read local estimates for the named BAND room only. No message bodies are exported."""
import argparse
import json
import re
import subprocess
from uuid import UUID

from watchdog import band


def estimate(room):
    results = {}
    for role in ("planner", "builder", "builder-2", "checker", "gatekeeper", "debugger"):
        lines = band("sessions", "--session", "factory-" + role)
        line = next((s for s in lines.splitlines() if "room=" + room + " " in s), "")
        match = re.search(r" uuid=([a-zA-Z0-9_-]+) ", line)
        if not match:
            results[role] = None
            continue
        session = match[1]
        if session.startswith("ses_"):
            query = f"""SELECT json_extract(data,'$.modelID') model,
            sum(json_extract(data,'$.tokens.input')) input,
            sum(json_extract(data,'$.tokens.output')) output,
            sum(json_extract(data,'$.tokens.cache.read')) cached,
            round(sum(json_extract(data,'$.cost')), 6) estimate
            FROM message WHERE session_id='{session}' AND json_extract(data,'$.role')='assistant'
            GROUP BY model"""
            results[role] = json.loads(subprocess.check_output(
                ["opencode", "db", query, "--format", "json"], text=True, timeout=30))
        elif "provider=codex " in line:
            records = json.loads(band("usage", "sessions", "--json"))["sessions"]
            results[role] = [dict(model=m["model"], input=m["inputTokens"], output=m["outputTokens"],
                                  cached=m["cacheReadTokens"], estimate=m["cost"])
                             for r in records if r["sessionId"].endswith(session) for m in r["models"]]
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("room", type=UUID)
    print(json.dumps(estimate(str(parser.parse_args().room)), indent=2))
