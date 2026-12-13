#!/usr/bin/env python3
"""Preserve BAND skill paths using OpenCode 1.18's skills object."""
import json
import os
import sys

key = "OPENCODE_CONFIG_CONTENT"
config = json.loads(os.environ.get(key, "{}"))
if isinstance(config.get("skills"), list):
    config["skills"] = {"paths": config["skills"]}
    os.environ[key] = json.dumps(config)
binary = "/opt/homebrew/bin/opencode"
os.execv(binary, [binary, *sys.argv[1:]])
