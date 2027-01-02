#!/usr/bin/env python3
"""Validate CSV/JSONL structure and source links in the shared NTR knowledge base."""
from pathlib import Path
import csv, json, sys

ROOT = Path(__file__).resolve().parents[1]
DB = ROOT / "03_База_знаний"
CSV_FILES = {
 "technologies.csv": "Technology_ID", "regulations.csv": "Regulation_ID",
 "projects.csv": "Project_ID", "risks.csv": "Risk_ID",
 "recommendations.csv": "Recommendation_ID", "sources.csv": "Source_ID",
 "reports.csv": "Report_ID", "duplicate_candidates.csv": "Candidate_ID",
}
errors=[]; counts={}
for fn, key in CSV_FILES.items():
    p=DB/fn
    if not p.exists(): errors.append(f"missing {fn}"); continue
    with p.open(encoding="utf-8-sig", newline="") as f:
        rows=list(csv.DictReader(f))
    ids=[r.get(key,"").strip() for r in rows]
    if len(ids)!=len(set(ids)): errors.append(f"duplicate IDs in {fn}")
    if any(not x for x in ids): errors.append(f"blank {key} in {fn}")
    counts[fn]=len(rows)
for fn in ("events.jsonl","changes.jsonl"):
    p=DB/fn; n=0
    if p.exists():
        for line_no,line in enumerate(p.read_text(encoding="utf-8").splitlines(),1):
            if not line.strip(): continue
            try: json.loads(line); n+=1
            except Exception as e: errors.append(f"{fn}:{line_no}: invalid JSON: {e}")
    counts[fn]=n
with (DB/"sources.csv").open(encoding="utf-8-sig",newline="") as f:
    source_ids={r["Source_ID"] for r in csv.DictReader(f)}
for fn in ("technologies.csv","regulations.csv","projects.csv","risks.csv","recommendations.csv"):
    with (DB/fn).open(encoding="utf-8-sig",newline="") as f:
        for i,row in enumerate(csv.DictReader(f),2):
            raw=row.get("Source_IDs","").strip()
            if not raw: continue
            try: refs=json.loads(raw)
            except Exception: errors.append(f"{fn}:{i}: Source_IDs must be JSON array"); continue
            for ref in refs:
                if ref not in source_ids: errors.append(f"{fn}:{i}: unknown Source_ID {ref}")
print(json.dumps({"counts":counts,"errors":errors,"status":"FAIL" if errors else "PASS"},ensure_ascii=False,indent=2))
sys.exit(1 if errors else 0)
