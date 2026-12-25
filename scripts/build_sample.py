#!/usr/bin/env python3
"""Build the 50-company open preview sample from the verified 621-company dataset.

Selection is deterministic and stratified:
  1. Fixed "anchor" rows that illustrate the benchmark's headline patterns
     (perfect deliverability, lowest deliverability, GEO 100, lowest GEO,
     AI-bot blocks, largest hiring boards, DMARC p=none, SPF permerror).
  2. Remaining slots filled round-robin across the 9 categories, preferring rows
     where all three pillars were measured, ordered by a stable hash of the domain.
Every sampled row is copied verbatim (all 78 columns) from the full CSV.
"""
import csv, hashlib, json, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "..", "..", "b2b-tech-benchmark-dataset", "release", "b2b_tech_benchmark_2026.csv")
OUT_CSV = os.path.join(ROOT, "data", "sample_50_companies.csv")
OUT_JSONL = os.path.join(ROOT, "data", "sample_50_companies.jsonl")

ANCHORS = [
    # email security extremes
    "cloudflare.com", "zapier.com", "notion.so", "qdrant.tech", "birdeye.com", "boomi.com", "datarobot.com",
    # GEO extremes and AI-bot policy
    "airbyte.com", "resend.com", "airbnb.com", "deno.com", "gitguardian.com", "loom.com", "openai.com", "anthropic.com",
    # hiring leaders across ATS platforms
    "stripe.com", "veeva.com", "databricks.com", "airwallex.com", "lyrahealth.com", "snowflake.com",
    # cross-signal case: all three outbound hooks
    "attentive.com",
]

def h(d):
    return hashlib.sha256(d.encode()).hexdigest()

def main():
    with open(SRC, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        header = next(reader)
        rows = list(reader)
    assert len(header) == 78, len(header)
    idx = {c: i for i, c in enumerate(header)}
    by_dom = {r[idx["domain"]]: r for r in rows}
    chosen = []
    for d in ANCHORS:
        assert d in by_dom, d
        chosen.append(d)
    cats = sorted({r[idx["category"]] for r in rows})
    pools = {}
    for c in cats:
        full = [r[idx["domain"]] for r in rows if r[idx["category"]] == c
                and r[idx["domain"]] not in chosen
                and r[idx["geo_audit_status"]] == "ok"
                and r[idx["ats_audit_status"]] == "verified_board"]
        rest = [r[idx["domain"]] for r in rows if r[idx["category"]] == c
                and r[idx["domain"]] not in chosen and r[idx["domain"]] not in full]
        pools[c] = sorted(full, key=h) + sorted(rest, key=h)
    while len(chosen) < 50:
        progressed = False
        for c in cats:
            if len(chosen) >= 50:
                break
            if pools[c]:
                chosen.append(pools[c].pop(0))
                progressed = True
        assert progressed
    order = {r[idx["domain"]]: i for i, r in enumerate(rows)}
    chosen.sort(key=lambda d: order[d])
    sample = [by_dom[d] for d in chosen]
    os.makedirs(os.path.dirname(OUT_CSV), exist_ok=True)
    with open(OUT_CSV, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(sample)
    # JSONL: typed from the full JSONL so booleans/numbers/nulls match exactly
    src_jsonl = SRC.replace(".csv", ".jsonl")
    objs = {}
    with open(src_jsonl, encoding="utf-8") as f:
        for line in f:
            o = json.loads(line)
            objs[o["domain"]] = o
    with open(OUT_JSONL, "w", encoding="utf-8") as f:
        for d in chosen:
            f.write(json.dumps(objs[d], ensure_ascii=False) + "\n")
    print("sample rows:", len(sample))
    from collections import Counter
    print(Counter(by_dom[d][idx["category"]] for d in chosen))
    print(Counter(by_dom[d][idx["ats_platform"]] for d in chosen))
    print(Counter(by_dom[d][idx["dmarc_policy"]] for d in chosen))
    print(Counter(by_dom[d][idx["llms_txt_exists"]] for d in chosen))

if __name__ == "__main__":
    main()
