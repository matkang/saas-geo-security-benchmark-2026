#!/usr/bin/env python3
"""Compute every aggregate statistic used in README.md from the verified 621-company dataset.

Usage: python3 scripts/compute_stats.py [path/to/b2b_tech_benchmark_2026.csv] > stats.json
Standard library only. Percentages are rounded half-up to 1 decimal.
"""
import csv, json, os, sys
from collections import Counter, defaultdict
from decimal import Decimal, ROUND_HALF_UP
from statistics import median

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT = os.path.join(HERE, "..", "..", "..", "b2b-tech-benchmark-dataset", "release", "b2b_tech_benchmark_2026.csv")

def pct(n, d):
    if d == 0:
        return None
    return str((Decimal(n) * 100 / Decimal(d)).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))

def r1(x):
    return str(Decimal(repr(float(x))).quantize(Decimal("0.1"), rounding=ROUND_HALF_UP))

def num(v):
    if v == "" or v is None:
        return None
    f = float(v)
    return int(f) if f.is_integer() else f

def boolean(v):
    if v == "":
        return None
    return v == "true"

def load(path):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    return rows

def mean(xs):
    xs = list(xs)
    return sum(xs) / len(xs)

def rank(xs):
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    ranks = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            ranks[order[k]] = avg
        i = j + 1
    return ranks

def pearson(x, y):
    mx, my = mean(x), mean(y)
    num_ = sum((a - mx) * (b - my) for a, b in zip(x, y))
    dx = sum((a - mx) ** 2 for a in x) ** 0.5
    dy = sum((b - my) ** 2 for b in y) ** 0.5
    return num_ / (dx * dy)

def spearman(x, y):
    return pearson(rank(x), rank(y))

def r3(x):
    return str(Decimal(repr(float(x))).quantize(Decimal("0.001"), rounding=ROUND_HALF_UP))

def compute(path):
    rows = load(path)
    S = {}
    n = len(rows)
    S["n_companies"] = n
    S["n_columns"] = len(rows[0])
    geo = [r for r in rows if r["geo_audit_status"] == "ok"]
    ats = [r for r in rows if r["ats_audit_status"] == "verified_board"]
    S["geo_n"] = len(geo)
    S["geo_coverage_pct"] = pct(len(geo), n)
    S["ats_n"] = len(ats)
    S["ats_coverage_pct"] = pct(len(ats), n)
    S["geo_status"] = dict(Counter(r["geo_audit_status"] for r in rows))
    S["ats_verification"] = dict(Counter(r["ats_verification"] for r in ats))

    # ---------- Email security ----------
    E = {}
    dm = Counter(r["dmarc_policy"] for r in rows)
    E["dmarc_found"] = sum(boolean(r["dmarc_found"]) for r in rows)
    for p in ["reject", "quarantine", "none"]:
        E[f"dmarc_{p}"] = dm.get(p, 0)
        E[f"dmarc_{p}_pct"] = pct(dm.get(p, 0), n)
    E["dmarc_missing"] = sum(1 for r in rows if r["dmarc_policy"] == "")
    E["dmarc_enforced"] = dm.get("reject", 0) + dm.get("quarantine", 0)
    E["dmarc_enforced_pct"] = pct(E["dmarc_enforced"], n)
    E["dmarc_enforced_flag_true"] = sum(boolean(r["dmarc_enforced"]) for r in rows)
    E["dmarc_enforced_flag_mismatch"] = [
        {"domain": r["domain"], "dmarc_policy": r["dmarc_policy"], "dmarc_enforced": r["dmarc_enforced"]}
        for r in rows if boolean(r["dmarc_enforced"]) != (r["dmarc_policy"] in ("reject", "quarantine"))]
    E["spf_found"] = sum(boolean(r["spf_found"]) for r in rows)
    sp = Counter(r["spf_status"] for r in rows)
    for p in ["pass", "warn", "fail"]:
        E[f"spf_{p}"] = sp.get(p, 0)
        E[f"spf_{p}_pct"] = pct(sp.get(p, 0), n)
    q = Counter(r["spf_all_qualifier"] or "absent" for r in rows)
    for p in ["-all", "~all", "?all", "absent"]:
        E["spf_q_" + p] = q.get(p, 0)
        E["spf_q_" + p + "_pct"] = pct(q.get(p, 0), n)
    E["spf_lookups_gt10"] = sum(1 for r in rows if int(r["spf_lookup_count"]) > 10)
    E["spf_fail_domains"] = sorted(r["domain"] for r in rows if r["spf_status"] == "fail")
    dk = [int(r["dkim_selectors_found"]) for r in rows]
    E["dkim_none"] = sum(1 for x in dk if x == 0)
    E["dkim_none_pct"] = pct(E["dkim_none"], n)
    E["dkim_at_least_one"] = n - E["dkim_none"]
    E["dkim_at_least_one_pct"] = pct(E["dkim_at_least_one"], n)
    E["dkim_median"] = median(dk)
    E["dkim_none_domains"] = sorted(r["domain"] for r in rows if int(r["dkim_selectors_found"]) == 0)
    E["mx_zero"] = sum(1 for r in rows if int(r["mx_record_count"]) == 0)
    E["mx_zero_domains"] = sorted(r["domain"] for r in rows if int(r["mx_record_count"]) == 0)
    mx = Counter(r["mx_provider"] or "unknown" for r in rows)
    E["mx_providers"] = [{"provider": k, "count": v, "pct": pct(v, n)} for k, v in sorted(mx.items(), key=lambda kv: (-kv[1], kv[0]))]
    for p in ["mta_sts", "tls_rpt", "bimi", "dnssec"]:
        c = sum(boolean(r[p]) for r in rows)
        E[p] = c
        E[p + "_pct"] = pct(c, n)
    E["mta_sts_and_tls_rpt"] = sum(1 for r in rows if boolean(r["mta_sts"]) and boolean(r["tls_rpt"]))
    E["bimi_and_reject"] = sum(1 for r in rows if boolean(r["bimi"]) and r["dmarc_policy"] == "reject")
    E["bimi_by_dmarc"] = {p: sum(1 for r in rows if r["dmarc_policy"] == p and boolean(r["bimi"])) for p in ["reject", "quarantine", "none"]}
    E["mta_sts_by_dmarc"] = {p: sum(1 for r in rows if r["dmarc_policy"] == p and boolean(r["mta_sts"])) for p in ["reject", "quarantine", "none"]}
    ds = [int(r["deliverability_score"]) for r in rows]
    E["deliv_min"], E["deliv_max"] = min(ds), max(ds)
    E["deliv_mean"], E["deliv_median"] = r1(mean(ds)), median(ds)
    E["deliv_below_70"] = sum(1 for x in ds if x < 70)
    E["deliv_100"] = sum(1 for x in ds if x == 100)
    E["deliv_100_domains"] = sorted(r["domain"] for r in rows if int(r["deliverability_score"]) == 100)
    for col, key in [("deliverability_grade", "deliv_grade"), ("domain_overall_grade", "domain_grade"), ("security_headers_grade", "headers_grade")]:
        fine = Counter(r[col] for r in rows)
        letter = Counter(r[col][0] for r in rows)
        E[key + "_fine"] = dict(sorted(fine.items()))
        E[key + "_letter"] = {k: {"count": letter.get(k, 0), "pct": pct(letter.get(k, 0), n)} for k in ["A", "B", "C", "D", "F"]}
    hs = [int(r["security_headers_score"]) for r in rows]
    E["headers_mean"], E["headers_median"] = r1(mean(hs)), median(hs)
    E["headers_zero"] = sum(1 for x in hs if x == 0)
    do = [int(r["domain_overall_score"]) for r in rows]
    E["domain_mean"], E["domain_median"] = r1(mean(do)), median(do)
    E["domain_min"], E["domain_max"] = min(do), max(do)
    E["lowest_deliv"] = [{"company": r["company_name"], "domain": r["domain"], "score": int(r["deliverability_score"]),
                          "grade": r["deliverability_grade"], "dmarc": r["dmarc_policy"], "spf": r["spf_status"],
                          "dkim": int(r["dkim_selectors_found"])}
                         for r in sorted(rows, key=lambda r: (int(r["deliverability_score"]), r["domain"]))[:12]]
    E["dmarc_none_domains"] = sorted(r["domain"] for r in rows if r["dmarc_policy"] == "none")
    E["hook_email"] = sum(boolean(r["outbound_hook_email_security"]) for r in rows)
    E["registrar_missing"] = sum(1 for r in rows if r["domain_age_years"] == "")
    E["registrar_missing_pct"] = pct(E["registrar_missing"], n)
    S["email"] = E

    # ---------- GEO ----------
    G = {}
    gn = len(geo)
    ll = sum(boolean(r["llms_txt_exists"]) for r in geo)
    G["llms_txt"] = ll
    G["llms_txt_pct"] = pct(ll, gn)
    G["llms_txt_absent"] = gn - ll
    G["llms_txt_absent_pct"] = pct(gn - ll, gn)
    lf = sum(boolean(r["llms_full_txt_exists"]) for r in geo)
    G["llms_full"] = lf
    G["llms_full_pct"] = pct(lf, gn)
    G["llms_full_without_llms"] = sum(1 for r in geo if boolean(r["llms_full_txt_exists"]) and not boolean(r["llms_txt_exists"]))
    links = [int(r["llms_txt_links"]) for r in geo if boolean(r["llms_txt_exists"])]
    G["llms_links_median"] = median(links)
    G["llms_links_mean"] = r1(mean(links))
    G["llms_links_max"] = max(links)
    G["llms_zero_links"] = sum(1 for x in links if x == 0)
    G["robots_found"] = sum(boolean(r["robots_txt_found"]) for r in geo)
    G["robots_missing"] = gn - G["robots_found"]
    G["robots_missing_domains"] = sorted(r["domain"] for r in geo if not boolean(r["robots_txt_found"]))
    bots = ["gptbot_status", "claudebot_status", "perplexitybot_status", "google_extended_status"]
    G["bots"] = {}
    for b in bots:
        c = Counter(r[b] for r in geo)
        G["bots"][b] = {s: {"count": c.get(s, 0), "pct": pct(c.get(s, 0), gn)} for s in ["allowed", "partial", "blocked"]}
    G["bots_any_blocked"] = sum(1 for r in geo if any(r[b] == "blocked" for b in bots))
    G["bots_all_allowed"] = sum(1 for r in geo if all(r[b] == "allowed" for b in bots))
    G["bots_all_partial"] = sum(1 for r in geo if all(r[b] == "partial" for b in bots))
    G["bots_blocked_rows"] = [{"company": r["company_name"], "domain": r["domain"], **{b: r[b] for b in bots}}
                              for r in geo if any(r[b] == "blocked" for b in bots)]
    j = sum(1 for r in geo if int(r["jsonld_type_count"]) > 0)
    G["jsonld_present"] = j
    G["jsonld_present_pct"] = pct(j, gn)
    G["jsonld_absent"] = gn - j
    G["jsonld_absent_pct"] = pct(gn - j, gn)
    tc = Counter()
    for r in geo:
        if r["jsonld_types"]:
            for t in {x.strip() for x in r["jsonld_types"].split(";") if x.strip()}:
                tc[t] += 1
    G["jsonld_top_types"] = [{"type": k, "count": v, "pct": pct(v, gn)} for k, v in sorted(tc.items(), key=lambda kv: (-kv[1], kv[0]))[:10]]
    G["jsonld_median_types"] = median(int(r["jsonld_type_count"]) for r in geo)
    sm = sum(boolean(r["has_sitemap"]) for r in geo)
    G["sitemap"] = sm
    G["sitemap_pct"] = pct(sm, gn)
    G["sitemap_missing_domains"] = sorted(r["domain"] for r in geo if not boolean(r["has_sitemap"]))
    G["canonical_detected"] = sum(1 for r in geo if r["canonical_is_self"] != "")
    G["canonical_self"] = sum(1 for r in geo if r["canonical_is_self"] == "true")
    G["canonical_not_self"] = sum(1 for r in geo if r["canonical_is_self"] == "false")
    G["canonical_missing"] = sum(1 for r in geo if r["canonical_is_self"] == "")
    G["indexable"] = sum(boolean(r["indexable"]) for r in geo)
    G["hreflang_any"] = sum(1 for r in geo if int(r["hreflang_count"]) > 0)
    G["hreflang_any_pct"] = pct(G["hreflang_any"], gn)
    gs = [int(r["geo_score"]) for r in geo]
    G["geo_min"], G["geo_max"] = min(gs), max(gs)
    G["geo_mean"], G["geo_median"] = r1(mean(gs)), median(gs)
    G["geo_100"] = sum(1 for x in gs if x == 100)
    G["geo_100_domains"] = sorted(r["domain"] for r in geo if int(r["geo_score"]) == 100)
    G["geo_90_plus"] = sum(1 for x in gs if x >= 90)
    G["geo_90_plus_pct"] = pct(G["geo_90_plus"], gn)
    G["geo_below_65"] = sum(1 for x in gs if x < 65)
    fine = Counter(r["geo_grade"] for r in geo)
    letter = Counter(r["geo_grade"][0] for r in geo)
    G["geo_grade_fine"] = dict(sorted(fine.items()))
    G["geo_grade_letter"] = {k: {"count": letter.get(k, 0), "pct": pct(letter.get(k, 0), gn)} for k in ["A", "B", "C", "D", "F"]}
    G["components_median"] = {c: median(int(r[c]) for r in geo) for c in
                              ["geo_ai_crawlability_score", "geo_llms_txt_score", "geo_structured_data_score", "geo_technical_seo_score"]}
    G["components_mean"] = {c: r1(mean(int(r[c]) for r in geo)) for c in
                            ["geo_ai_crawlability_score", "geo_llms_txt_score", "geo_structured_data_score", "geo_technical_seo_score"]}
    G["lowest_geo"] = [{"company": r["company_name"], "domain": r["domain"], "category": r["category"], "score": int(r["geo_score"]),
                        "grade": r["geo_grade"], "llms": r["llms_txt_exists"], "jsonld": int(r["jsonld_type_count"]), "sitemap": r["has_sitemap"]}
                       for r in sorted(geo, key=lambda r: (int(r["geo_score"]), r["domain"]))[:10]]
    G["hook_geo"] = sum(1 for r in geo if boolean(r["outbound_hook_geo_gap"]))
    for d in ["openai.com", "anthropic.com"]:
        rr = next(r for r in rows if r["domain"] == d)
        G[d] = {"geo_score": int(rr["geo_score"]), "llms_txt_exists": rr["llms_txt_exists"], "open_roles": num(rr["open_roles_count"])}
    S["geo"] = G

    # ---------- Hiring ----------
    H = {}
    an = len(ats)
    roles = [int(r["open_roles_count"]) for r in ats]
    H["total_roles"] = sum(roles)
    H["median_roles"] = median(roles)
    H["mean_roles"] = r1(mean(roles))
    H["max_roles"] = max(roles)
    H["zero_role_boards"] = sum(1 for x in roles if x == 0)
    H["boards_10_plus"] = sum(1 for x in roles if x >= 10)
    H["boards_10_plus_pct"] = pct(H["boards_10_plus"], an)
    H["boards_100_plus"] = sum(1 for x in roles if x >= 100)
    plats = defaultdict(list)
    for r in ats:
        plats[r["ats_platform"]].append(r)
    H["platforms"] = []
    for p, rs in sorted(plats.items(), key=lambda kv: -len(kv[1])):
        pr = [int(r["open_roles_count"]) for r in rs]
        sal = sum(int(r["roles_with_salary"]) for r in rs)
        H["platforms"].append({"platform": p, "boards": len(rs), "boards_pct": pct(len(rs), an),
                               "roles": sum(pr), "roles_pct": pct(sum(pr), H["total_roles"]),
                               "median_roles": median(pr), "mean_roles": r1(mean(pr)),
                               "salary_roles": sal, "salary_roles_pct": pct(sal, sum(pr)) if sum(pr) else None})
    for c in ["remote_roles_count", "hybrid_roles_count", "engineering_roles_count", "sales_roles_count",
              "ai_ml_roles_count", "roles_posted_last_30_days", "roles_with_salary"]:
        t = sum(int(r[c]) for r in ats)
        H[c] = t
        H[c + "_pct"] = pct(t, H["total_roles"])
    H["salary_boards"] = sum(boolean(r["has_salary_transparency"]) for r in ats)
    H["salary_boards_pct"] = pct(H["salary_boards"], an)
    H["salary_rate_median"] = median(float(r["salary_transparency_rate_pct"]) for r in ats)
    H["salary_boards_100"] = sum(1 for r in ats if float(r["salary_transparency_rate_pct"]) == 100)
    H["salary_boards_0"] = sum(1 for r in ats if float(r["salary_transparency_rate_pct"]) == 0)
    H["remote_ratio_median"] = median(float(r["remote_ratio_pct"]) for r in ats)
    H["boards_remote_majority"] = sum(1 for r in ats if float(r["remote_ratio_pct"]) >= 50)
    H["boards_with_ai_roles"] = sum(1 for r in ats if int(r["ai_ml_roles_count"]) > 0)
    H["velocity"] = dict(Counter(r["hiring_velocity"] for r in ats))
    top = sorted(ats, key=lambda r: (-int(r["open_roles_count"]), r["domain"]))[:15]
    H["top_hiring"] = [{"company": r["company_name"], "domain": r["domain"], "category": r["category"], "platform": r["ats_platform"],
                        "roles": int(r["open_roles_count"]), "remote": int(r["remote_roles_count"]),
                        "ai_ml": int(r["ai_ml_roles_count"]), "last30": int(r["roles_posted_last_30_days"]),
                        "salary_pct": r["salary_transparency_rate_pct"], "llms": r["llms_txt_exists"] or None} for r in top]
    H["top10_roles"] = sum(int(r["open_roles_count"]) for r in top[:10])
    H["top10_roles_pct"] = pct(H["top10_roles"], H["total_roles"])
    H["hook_hiring"] = sum(1 for r in ats if boolean(r["outbound_hook_active_hiring"]))
    S["hiring"] = H

    # ---------- Cross-signal ----------
    C = {}
    L = [r for r in geo if boolean(r["llms_txt_exists"])]
    NL = [r for r in geo if not boolean(r["llms_txt_exists"])]
    def grp(rs):
        m = len(rs)
        return {
            "n": m,
            "geo_mean": r1(mean(int(r["geo_score"]) for r in rs)),
            "geo_median": median(int(r["geo_score"]) for r in rs),
            "geo_min": min(int(r["geo_score"]) for r in rs),
            "geo_max": max(int(r["geo_score"]) for r in rs),
            "geo_grade_A_letter": sum(1 for r in rs if r["geo_grade"][0] == "A"),
            "structured_mean": r1(mean(int(r["geo_structured_data_score"]) for r in rs)),
            "jsonld_present": sum(1 for r in rs if int(r["jsonld_type_count"]) > 0),
            "jsonld_present_pct": pct(sum(1 for r in rs if int(r["jsonld_type_count"]) > 0), m),
            "jsonld_types_mean": r1(mean(int(r["jsonld_type_count"]) for r in rs)),
            "sitemap": sum(boolean(r["has_sitemap"]) for r in rs),
            "sitemap_pct": pct(sum(boolean(r["has_sitemap"]) for r in rs), m),
            "hreflang_any": sum(1 for r in rs if int(r["hreflang_count"]) > 0),
            "hreflang_any_pct": pct(sum(1 for r in rs if int(r["hreflang_count"]) > 0), m),
            "deliv_mean": r1(mean(int(r["deliverability_score"]) for r in rs)),
            "deliv_median": median(int(r["deliverability_score"]) for r in rs),
            "headers_mean": r1(mean(int(r["security_headers_score"]) for r in rs)),
            "dmarc_reject": sum(1 for r in rs if r["dmarc_policy"] == "reject"),
            "dmarc_reject_pct": pct(sum(1 for r in rs if r["dmarc_policy"] == "reject"), m),
            "dmarc_none": sum(1 for r in rs if r["dmarc_policy"] == "none"),
            "mta_sts": sum(boolean(r["mta_sts"]) for r in rs),
            "mta_sts_pct": pct(sum(boolean(r["mta_sts"]) for r in rs), m),
            "tls_rpt": sum(boolean(r["tls_rpt"]) for r in rs),
            "tls_rpt_pct": pct(sum(boolean(r["tls_rpt"]) for r in rs), m),
            "bimi": sum(boolean(r["bimi"]) for r in rs),
            "bimi_pct": pct(sum(boolean(r["bimi"]) for r in rs), m),
            "dnssec": sum(boolean(r["dnssec"]) for r in rs),
            "dnssec_pct": pct(sum(boolean(r["dnssec"]) for r in rs), m),
        }
    C["llms_yes"] = grp(L)
    C["llms_no"] = grp(NL)
    F = [r for r in geo if boolean(r["llms_full_txt_exists"])]
    NF = [r for r in geo if not boolean(r["llms_full_txt_exists"])]
    C["full_yes"] = {"n": len(F), "geo_mean": r1(mean(int(r["geo_score"]) for r in F)), "geo_median": median(int(r["geo_score"]) for r in F)}
    C["full_no"] = {"n": len(NF), "geo_mean": r1(mean(int(r["geo_score"]) for r in NF)), "geo_median": median(int(r["geo_score"]) for r in NF)}
    C["spearman_geo_deliv"] = r3(spearman([int(r["geo_score"]) for r in geo], [int(r["deliverability_score"]) for r in geo]))
    C["spearman_geo_headers"] = r3(spearman([int(r["geo_score"]) for r in geo], [int(r["security_headers_score"]) for r in geo]))
    C["spearman_geo_domain"] = r3(spearman([int(r["geo_score"]) for r in geo], [int(r["domain_overall_score"]) for r in geo]))
    both = [r for r in ats if r["geo_audit_status"] == "ok"]
    C["ats_and_geo_n"] = len(both)
    C["ats_geo_missing"] = len(ats) - len(both)
    BL = [r for r in both if boolean(r["llms_txt_exists"])]
    BN = [r for r in both if not boolean(r["llms_txt_exists"])]
    for key, rs in [("hiring_llms_yes", BL), ("hiring_llms_no", BN)]:
        C[key] = {"n": len(rs),
                  "roles_median": median(int(r["open_roles_count"]) for r in rs),
                  "roles_mean": r1(mean(int(r["open_roles_count"]) for r in rs)),
                  "last30_median": median(int(r["roles_posted_last_30_days"]) for r in rs),
                  "last30_mean": r1(mean(int(r["roles_posted_last_30_days"]) for r in rs)),
                  "ai_median": median(int(r["ai_ml_roles_count"]) for r in rs),
                  "ai_mean": r1(mean(int(r["ai_ml_roles_count"]) for r in rs))}
    C["spearman_roles_geo"] = r3(spearman([int(r["open_roles_count"]) for r in both], [int(r["geo_score"]) for r in both]))
    C["spearman_last30_geo"] = r3(spearman([int(r["roles_posted_last_30_days"]) for r in both], [int(r["geo_score"]) for r in both]))
    C["spearman_roles_deliv"] = r3(spearman([int(r["open_roles_count"]) for r in ats], [int(r["deliverability_score"]) for r in ats]))
    act = [r for r in both if int(r["open_roles_count"]) >= 10]
    inact = [r for r in both if int(r["open_roles_count"]) < 10]
    C["active_hirers_geo_measured"] = len(act)
    C["active_hirers_no_llms"] = sum(1 for r in act if not boolean(r["llms_txt_exists"]))
    C["active_hirers_no_llms_pct"] = pct(C["active_hirers_no_llms"], len(act))
    C["active_hirers_llms_pct"] = pct(sum(boolean(r["llms_txt_exists"]) for r in act), len(act))
    C["inactive_hirers_geo_measured"] = len(inact)
    C["inactive_hirers_llms_pct"] = pct(sum(boolean(r["llms_txt_exists"]) for r in inact), len(inact))
    C["active_hirers_geo_missing"] = sum(1 for r in ats if int(r["open_roles_count"]) >= 10 and r["geo_audit_status"] != "ok")
    C["active_no_llms_top"] = [{"company": r["company_name"], "domain": r["domain"], "roles": int(r["open_roles_count"]),
                               "geo_score": int(r["geo_score"]), "platform": r["ats_platform"]}
                              for r in sorted([r for r in act if not boolean(r["llms_txt_exists"])], key=lambda r: (-int(r["open_roles_count"]), r["domain"]))[:10]]
    C["hooks_all_three"] = [{"company": r["company_name"], "domain": r["domain"]} for r in rows
                            if boolean(r["outbound_hook_email_security"]) and boolean(r["outbound_hook_geo_gap"]) and boolean(r["outbound_hook_active_hiring"])]
    C["hiring_and_geo_gap"] = sum(1 for r in rows if boolean(r["outbound_hook_geo_gap"]) and boolean(r["outbound_hook_active_hiring"]))
    C["hiring_and_email"] = sum(1 for r in rows if boolean(r["outbound_hook_email_security"]) and boolean(r["outbound_hook_active_hiring"]))
    S["cross"] = C

    # ---------- Category ----------
    cats = []
    for cat in sorted({r["category"] for r in rows}):
        sub = [r for r in rows if r["category"] == cat]
        gs_ = [r for r in sub if r["geo_audit_status"] == "ok"]
        at_ = [r for r in sub if r["ats_audit_status"] == "verified_board"]
        cats.append({
            "category": cat, "n": len(sub),
            "avg_deliv": r1(mean(int(r["deliverability_score"]) for r in sub)),
            "dmarc_reject": sum(1 for r in sub if r["dmarc_policy"] == "reject"),
            "dmarc_reject_pct": pct(sum(1 for r in sub if r["dmarc_policy"] == "reject"), len(sub)),
            "dmarc_none": sum(1 for r in sub if r["dmarc_policy"] == "none"),
            "mta_sts": sum(boolean(r["mta_sts"]) for r in sub),
            "mta_sts_pct": pct(sum(boolean(r["mta_sts"]) for r in sub), len(sub)),
            "bimi": sum(boolean(r["bimi"]) for r in sub),
            "bimi_pct": pct(sum(boolean(r["bimi"]) for r in sub), len(sub)),
            "geo_n": len(gs_),
            "avg_geo": r1(mean(int(r["geo_score"]) for r in gs_)),
            "median_geo": median(int(r["geo_score"]) for r in gs_),
            "llms": sum(boolean(r["llms_txt_exists"]) for r in gs_),
            "llms_pct": pct(sum(boolean(r["llms_txt_exists"]) for r in gs_), len(gs_)),
            "llms_full": sum(boolean(r["llms_full_txt_exists"]) for r in gs_),
            "llms_full_pct": pct(sum(boolean(r["llms_full_txt_exists"]) for r in gs_), len(gs_)),
            "jsonld": sum(1 for r in gs_ if int(r["jsonld_type_count"]) > 0),
            "jsonld_pct": pct(sum(1 for r in gs_ if int(r["jsonld_type_count"]) > 0), len(gs_)),
            "ats": len(at_),
            "roles": sum(int(r["open_roles_count"]) for r in at_),
            "median_roles": median(int(r["open_roles_count"]) for r in at_),
        })
    S["categories"] = cats
    S["audited_at_min"] = min(r["audited_at_utc"] for r in rows)
    S["audited_at_max"] = max(r["audited_at_utc"] for r in rows)
    return S

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else DEFAULT
    json.dump(compute(path), sys.stdout, indent=1, ensure_ascii=False, default=str)
    print()
