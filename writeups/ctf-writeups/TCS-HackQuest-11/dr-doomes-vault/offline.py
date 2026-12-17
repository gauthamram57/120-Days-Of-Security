#!/usr/bin/env python3
"""Dr. Doome's Vault: read the saved scheduled_files row and the accepted flag."""
import json
import pathlib

row = json.loads(pathlib.Path("evidence/scheduled-files.json").read_text())[0]
print("[1] /rest/v1/scheduled_files row:", row["filename"], row["release_at"])
print("[2] hidden content:")
print(row["content"].strip())
print("[3] accepted flag:", pathlib.Path("flag.txt").read_text().strip())
