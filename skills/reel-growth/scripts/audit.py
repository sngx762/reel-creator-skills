#!/usr/bin/env python3
"""Summarize comparable snapshots from user-provided CSV. No network or writes."""
import argparse
import csv
import json
import math
import statistics
from collections import defaultdict

REQUIRED = {"id","platform","age_days","views","follows","format","hook","proof"}

def number(value, integer=False):
    value = (value or "").strip()
    if not value:
        return None
    n = float(value)
    if not math.isfinite(n) or n < 0 or (integer and not n.is_integer()):
        raise ValueError(f"Invalid numeric field: {value}")
    return int(n) if integer else n

def summary(rows):
    views = [v for v,f,r in rows if v is not None]
    per_view = [1000*f/v for v,f,r in rows if v is not None and v > 0 and f is not None]
    per_reach = [1000*f/r for v,f,r in rows if r is not None and r > 0 and f is not None]
    med = lambda xs: round(statistics.median(xs), 3) if xs else None
    return {"posts":len(rows),"views_n":len(views),"median_views":med(views),
            "follows_per_1000_views_n":len(per_view),"median_follows_per_1000_views":med(per_view),
            "follows_per_1000_reach_n":len(per_reach),"median_follows_per_1000_reach":med(per_reach),
            "small_sample":len(rows)<5}

def audit(path, min_age=7, max_age=8):
    groups = defaultdict(list)
    seen = set()
    skipped = 0
    with open(path, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        if not REQUIRED.issubset(reader.fieldnames or []):
            raise ValueError(f"Missing columns: {sorted(REQUIRED-set(reader.fieldnames or []))}")
        for i,row in enumerate(reader,2):
            if None in row or any(row[k] is None for k in REQUIRED):
                raise ValueError(f"Malformed row {i}")
            age=number(row["age_days"])
            if age is None or not min_age<=age<=max_age:
                skipped+=1
                continue
            platform=row["platform"].strip().lower()
            post=row["id"].strip()
            if not platform or not post or (platform, post) in seen:
                raise ValueError(f"Missing or duplicate platform/id at row {i}")
            seen.add((platform,post))
            metrics=(number(row["views"],True), number(row["follows"],True), number(row.get("reach"),True))
            groups[(platform,"all","all")].append(metrics)
            for field in ("format","hook","proof"):
                label=row[field].strip().lower() or "unknown"
                groups[(platform,field,label)].append(metrics)
    return {"age_days":[min_age,max_age],"excluded_age":skipped,
            "groups":[{"platform":p,"dimension":d,"label":l,**summary(rows)}
                      for (p,d,l),rows in sorted(groups.items())]}

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("csv")
    p.add_argument("--min-age",type=float,default=7)
    p.add_argument("--max-age",type=float,default=8)
    args=p.parse_args()
    if not (math.isfinite(args.min_age) and math.isfinite(args.max_age) and 0<=args.min_age<=args.max_age):
        p.error("invalid age interval")
    try:
        print(json.dumps(audit(args.csv,args.min_age,args.max_age),indent=2))
    except (OSError,ValueError) as exc:
        p.error(str(exc))
