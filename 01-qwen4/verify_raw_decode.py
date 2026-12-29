#!/usr/bin/env python3
"""Verify strict JSON vs JSONDecoder.raw_decode on the 8 RULER project tasks."""
import json
from pathlib import Path

data = json.loads(Path("ruler_projects_json_check.json").read_text(encoding="utf-8"))
dec = json.JSONDecoder()

by_mode = {}
for rec in data["records"]:
    m = rec["mode"]
    by_mode.setdefault(m, {"strict": 0, "raw_decode": 0, "total": 0})
    by_mode[m]["total"] += 1
    if rec["strict_status"] == "passed":
        by_mode[m]["strict"] += 1
    text = rec["model_response"]
    idx = text.find("{")
    if idx != -1:
        obj, _ = dec.raw_decode(text, idx)
        if obj == rec["expected"]:
            by_mode[m]["raw_decode"] += 1

for mode in ("off", "low", "high", "xhigh"):
    s = by_mode[mode]
    print(f"{mode:5s}: strict={s['strict']}/{s['total']}, raw_decode={s['raw_decode']}/{s['total']}")
