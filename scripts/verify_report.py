#!/usr/bin/env python3
"""Verify the benchmark repository.

Checks:
  1. README.md is byte-identical to a fresh render from the full 621-company dataset,
     so every statistic, percentage and table cell in the report matches the data.
  2. Independent spot checks: headline numbers are recomputed with separate code
     (not compute_stats.py) and must appear in README.md.
  3. The 50-company sample has 50 rows x 78 columns, and every row is identical to
     the matching row in the full CSV; JSONL matches CSV.
  4. Every SQL statement in queries/sample_queries.sql runs on the sample loaded
     into SQLite and returns at least one row.
  5. Required links (Gumroad, three RapidAPI listings) are present in README.md.

Usage: python3 scripts/verify_report.py [path/to/b2b_tech_benchmark_2026.csv]
"""
import csv, json, os, re, sqlite3, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from compute_stats import DEFAULT  # noqa: E402
import render_readme  # noqa: E402
from compute_stats import compute  # noqa: E402

FULL = sys.argv[1] if len(sys.argv) > 1 else DEFAULT
failures = []
passed = 0

def check(cond, msg):
    global passed
    if cond:
        passed += 1
        print("PASS", msg)
    else:
        failures.append(msg)
        print("FAIL", msg)

readme = open(os.path.join(ROOT, "README.md"), encoding="utf-8").read()

# 1. Regenerated report must match
fresh = render_readme.render(compute(FULL))
check(fresh == readme, "README.md is identical to a fresh render from the full dataset")

# 2. Independent spot checks
with open(FULL, newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
n = len(rows)
geo = [r for r in rows if r["geo_audit_status"] == "ok"]
ats = [r for r in rows if r["ats_audit_status"] == "verified_board"]
spots = {
    "companies": n,
    "columns": len(rows[0]),
    "dmarc reject": sum(r["dmarc_policy"] == "reject" for r in rows),
    "dmarc quarantine": sum(r["dmarc_policy"] == "quarantine" for r in rows),
    "dmarc none": sum(r["dmarc_policy"] == "none" for r in rows),
    "mta-sts": sum(r["mta_sts"] == "true" for r in rows),
    "geo audited": len(geo),
    "llms.txt": sum(r["llms_txt_exists"] == "true" for r in geo),
    "llms-full.txt": sum(r["llms_full_txt_exists"] == "true" for r in geo),
    "gptbot blocked": sum(r["gptbot_status"] == "blocked" for r in geo),
    "verified boards": len(ats),
    "open roles": sum(int(r["open_roles_count"]) for r in ats),
}
expected_lines = [
    ("| `reject` | 367 | 59.1% |", spots["dmarc reject"] == 367),
    ("| `quarantine` | 228 | 36.7% |", spots["dmarc quarantine"] == 228),
    ("| `none` (monitoring only) | 26 | 4.2% |", spots["dmarc none"] == 26),
    ("| MTA-STS record | 81 | 13.0% |", spots["mta-sts"] == 81),
    ("| `/llms.txt` present and valid | 354 | 70.4% |", spots["llms.txt"] == 354),
    ("| `/llms-full.txt` present | 70 | 13.9% |", spots["llms-full.txt"] == 70),
    ("| Live open roles | 24,809 |", spots["open roles"] == 24809),
    ("| Verified boards | 388 |", spots["verified boards"] == 388),
    ("| GEO / AI-search readiness | 503 / 621 | 81.0% |", spots["geo audited"] == 503),
]
check(spots["companies"] == 621 and spots["columns"] == 78, f"full dataset is 621 x 78 (got {spots['companies']} x {spots['columns']})")
for line, cond in expected_lines:
    check(cond and line in readme, f"independent recompute + README contains: {line}")
check(spots["gptbot blocked"] == 8 and "GPTBot is fully blocked on 8 sites (1.6%)" in readme, "GPTBot blocked = 8 and stated in README")

# Every numeric token in README tables should be traceable: covered by check 1.

# 3. Sample integrity
with open(os.path.join(ROOT, "data", "sample_50_companies.csv"), newline="", encoding="utf-8") as f:
    rd = csv.reader(f)
    sh = next(rd)
    sample = list(rd)
with open(FULL, newline="", encoding="utf-8") as f:
    rd = csv.reader(f)
    fh = next(rd)
    full_rows = {r[1]: r for r in rd}
check(len(sample) == 50 and len(sh) == 78 and sh == fh, f"sample is 50 rows x 78 columns (got {len(sample)} x {len(sh)})")
check(all(full_rows.get(r[1]) == r for r in sample), "every sample row is identical to the full-dataset row")
check(len({r[1] for r in sample}) == 50, "sample domains are unique")
check(len({r[2] for r in sample}) == 9, "sample covers all 9 categories")
with open(os.path.join(ROOT, "data", "sample_50_companies.jsonl"), encoding="utf-8") as f:
    jl = [json.loads(l) for l in f if l.strip()]
check(len(jl) == 50 and all(len(o) == 78 for o in jl), "JSONL sample has 50 objects x 78 keys")
def norm(v):
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)
ok = all(norm(o[c]) == v or (norm(o[c]) != "" and v != "" and float(norm(o[c])) == float(v))
         for o, r in zip(jl, sample) for c, v in zip(sh, r))
check(ok and [o["domain"] for o in jl] == [r[1] for r in sample], "JSONL sample matches CSV sample cell by cell")

# 4. SQL queries
con = sqlite3.connect(":memory:")
cols = ", ".join(f'"{c}" TEXT' for c in sh)
con.execute(f"CREATE TABLE companies ({cols})")
con.executemany(f"INSERT INTO companies VALUES ({', '.join('?' * len(sh))})", sample)
sql = open(os.path.join(ROOT, "queries", "sample_queries.sql"), encoding="utf-8").read()

def split_sql(text):
    """Split on semicolons, ignoring semicolons inside -- comments and quotes."""
    out, buf, i, in_comment, in_str = [], [], False, False, False
    while i < len(text):
        ch = text[i]
        if in_comment:
            if ch == "\n":
                in_comment = False
                buf.append(ch)
        elif in_str:
            buf.append(ch)
            if ch == "'":
                in_str = False
        elif text.startswith("--", i):
            in_comment = True
            i += 1
        elif ch == "'":
            in_str = True
            buf.append(ch)
        elif ch == ";":
            out.append("".join(buf))
            buf = []
        else:
            buf.append(ch)
        i += 1
    out.append("".join(buf))
    return out

stmts = [s.strip() for s in split_sql(sql) if s.strip()]
for i, s in enumerate(stmts, 1):
    label = next((l for l in s.splitlines() if l.startswith("-- Q")), f"statement {i}")
    try:
        res = con.execute(s).fetchall()
        check(len(res) > 0, f"SQL {label} -> {len(res)} rows")
        for row in res[:12]:
            print("     ", row)
    except Exception as e:  # noqa: BLE001
        check(False, f"SQL {label} error: {e}")

# 5. Links
for url in ["https://vortex4844.gumroad.com/l/tech-saas-intelligence-2026",
            "https://rapidapi.com/minjaenova/api/geo-and-ai-search-readiness-audit",
            "https://rapidapi.com/minjaenova/api/email-deliverability-and-domain-audit",
            "https://rapidapi.com/minjaenova/api/global-ats-jobs-and-hiring-intelligence"]:
    check(url in readme, f"README links {url}")

print(f"\n{passed} passed, {len(failures)} failed")
sys.exit(1 if failures else 0)
