# Data Dictionary — 2026 Global Tech & SaaS Email Security, AI-Search (GEO) & Hiring Benchmark

This dictionary describes all **78 columns** of the full 621-company dataset and of the 50-company open preview sample in [`data/`](data/). Column definitions, types and coverage figures below refer to the full 621-row dataset; the sample rows are copied verbatim from it.

Snapshot date: **2026-12-25**. Rows: **621** companies. Columns: **78**.

Every measured value was collected on 2026-12-25 from live calls to the deployed audit APIs:

- Email and domain security: `POST https://domain-audit-api.minjae-nova.workers.dev/v1/batch-audit`, plus `GET /v1/deliverability` for MTA-STS, TLS-RPT and BIMI.
- GEO and AI-search readiness: `POST https://geo-seo-audit-api.minjae-nova.workers.dev/v1/batch-audit`.
- Live ATS hiring: `https://ats-jobs-api.minjae-nova.workers.dev` (`/v1/detect` and `/v1/hiring-signals`).

Empty CSV cells and JSON/Parquet/SQLite nulls mean the value was not observed. They are not imputed.

## Columns

| # | Column | SQLite type | Parquet type | Non-null rows | Coverage |
|---:|---|---|---|---:|---:|
| 1 | `company_name` | TEXT | string | 621 | 100.0% |
| 2 | `domain` | TEXT | string | 621 | 100.0% |
| 3 | `category` | TEXT | string | 621 | 100.0% |
| 4 | `domain_audit_status` | TEXT | string | 621 | 100.0% |
| 5 | `domain_overall_score` | INTEGER | int64 | 621 | 100.0% |
| 6 | `domain_overall_grade` | TEXT | string | 621 | 100.0% |
| 7 | `deliverability_score` | INTEGER | int64 | 621 | 100.0% |
| 8 | `deliverability_grade` | TEXT | string | 621 | 100.0% |
| 9 | `mx_provider` | TEXT | string | 620 | 99.8% |
| 10 | `mx_record_count` | INTEGER | int64 | 621 | 100.0% |
| 11 | `spf_found` | INTEGER | bool | 621 | 100.0% |
| 12 | `spf_status` | TEXT | string | 621 | 100.0% |
| 13 | `spf_valid` | INTEGER | bool | 621 | 100.0% |
| 14 | `spf_all_qualifier` | TEXT | string | 600 | 96.6% |
| 15 | `spf_lookup_count` | INTEGER | int64 | 621 | 100.0% |
| 16 | `dmarc_found` | INTEGER | bool | 621 | 100.0% |
| 17 | `dmarc_policy` | TEXT | string | 621 | 100.0% |
| 18 | `dmarc_enforced` | INTEGER | bool | 621 | 100.0% |
| 19 | `dkim_selectors_found` | INTEGER | int64 | 621 | 100.0% |
| 20 | `dkim_selectors` | TEXT | string | 610 | 98.2% |
| 21 | `mta_sts` | INTEGER | bool | 621 | 100.0% |
| 22 | `tls_rpt` | INTEGER | bool | 621 | 100.0% |
| 23 | `bimi` | INTEGER | bool | 621 | 100.0% |
| 24 | `security_headers_score` | INTEGER | int64 | 621 | 100.0% |
| 25 | `security_headers_grade` | TEXT | string | 621 | 100.0% |
| 26 | `domain_trust_score` | INTEGER | int64 | 621 | 100.0% |
| 27 | `domain_age_years` | REAL | double | 493 | 79.4% |
| 28 | `registrar` | TEXT | string | 493 | 79.4% |
| 29 | `dnssec` | INTEGER | bool | 621 | 100.0% |
| 30 | `domain_expires_at` | TEXT | string | 493 | 79.4% |
| 31 | `geo_audit_status` | TEXT | string | 621 | 100.0% |
| 32 | `geo_score` | INTEGER | int64 | 503 | 81.0% |
| 33 | `geo_grade` | TEXT | string | 503 | 81.0% |
| 34 | `geo_ai_crawlability_score` | INTEGER | int64 | 503 | 81.0% |
| 35 | `geo_llms_txt_score` | INTEGER | int64 | 503 | 81.0% |
| 36 | `geo_structured_data_score` | INTEGER | int64 | 503 | 81.0% |
| 37 | `geo_technical_seo_score` | INTEGER | int64 | 503 | 81.0% |
| 38 | `llms_txt_exists` | INTEGER | bool | 503 | 81.0% |
| 39 | `llms_txt_links` | INTEGER | int64 | 503 | 81.0% |
| 40 | `llms_full_txt_exists` | INTEGER | bool | 503 | 81.0% |
| 41 | `robots_txt_found` | INTEGER | bool | 503 | 81.0% |
| 42 | `gptbot_status` | TEXT | string | 503 | 81.0% |
| 43 | `claudebot_status` | TEXT | string | 503 | 81.0% |
| 44 | `perplexitybot_status` | TEXT | string | 503 | 81.0% |
| 45 | `google_extended_status` | TEXT | string | 503 | 81.0% |
| 46 | `jsonld_types` | TEXT | string | 416 | 67.0% |
| 47 | `jsonld_type_count` | INTEGER | int64 | 503 | 81.0% |
| 48 | `has_sitemap` | INTEGER | bool | 503 | 81.0% |
| 49 | `sitemap_url_count` | INTEGER | int64 | 493 | 79.4% |
| 50 | `page_title` | TEXT | string | 503 | 81.0% |
| 51 | `meta_description_length` | INTEGER | int64 | 503 | 81.0% |
| 52 | `word_count` | INTEGER | int64 | 503 | 81.0% |
| 53 | `hreflang_count` | INTEGER | int64 | 503 | 81.0% |
| 54 | `canonical_is_self` | INTEGER | bool | 483 | 77.8% |
| 55 | `indexable` | INTEGER | bool | 503 | 81.0% |
| 56 | `geo_final_url` | TEXT | string | 503 | 81.0% |
| 57 | `ats_audit_status` | TEXT | string | 621 | 100.0% |
| 58 | `ats_platform` | TEXT | string | 388 | 62.5% |
| 59 | `ats_slug` | TEXT | string | 388 | 62.5% |
| 60 | `ats_board_url` | TEXT | string | 388 | 62.5% |
| 61 | `ats_board_company_name` | TEXT | string | 388 | 62.5% |
| 62 | `ats_verification` | TEXT | string | 388 | 62.5% |
| 63 | `open_roles_count` | INTEGER | int64 | 388 | 62.5% |
| 64 | `remote_roles_count` | INTEGER | int64 | 388 | 62.5% |
| 65 | `hybrid_roles_count` | INTEGER | int64 | 388 | 62.5% |
| 66 | `remote_ratio_pct` | REAL | double | 388 | 62.5% |
| 67 | `engineering_roles_count` | INTEGER | int64 | 388 | 62.5% |
| 68 | `sales_roles_count` | INTEGER | int64 | 388 | 62.5% |
| 69 | `ai_ml_roles_count` | INTEGER | int64 | 388 | 62.5% |
| 70 | `roles_posted_last_30_days` | INTEGER | int64 | 388 | 62.5% |
| 71 | `hiring_velocity` | TEXT | string | 388 | 62.5% |
| 72 | `roles_with_salary` | INTEGER | int64 | 388 | 62.5% |
| 73 | `salary_transparency_rate_pct` | REAL | double | 388 | 62.5% |
| 74 | `has_salary_transparency` | INTEGER | bool | 388 | 62.5% |
| 75 | `outbound_hook_email_security` | INTEGER | bool | 621 | 100.0% |
| 76 | `outbound_hook_geo_gap` | INTEGER | bool | 503 | 81.0% |
| 77 | `outbound_hook_active_hiring` | INTEGER | bool | 388 | 62.5% |
| 78 | `audited_at_utc` | TEXT | string | 621 | 100.0% |

Boolean fields are stored as `true`/`false` in CSV and JSONL, as Parquet booleans, and as `1`/`0` integers in SQLite.

## Column definitions

### 1. `company_name`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: Curated company name. Identity label, not a measured metric. Timescale is labeled TigerData (formerly Timescale) because timescale.com redirects to tigerdata.com.

### 2. `domain`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: Root domain used as the primary key. Unique across the dataset.

### 3. `category`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: Curated vertical: AI & Machine Learning, Collaboration & Productivity, Cybersecurity, Data & Analytics, Developer Tools & Infrastructure, E-commerce Tech, Fintech & Payments, HR & Recruiting, or Marketing & Sales Tech.

### 4. `domain_audit_status`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: ok when the domain/email audit succeeded. All 621 rows are ok.

### 5. `domain_overall_score`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 621/621 (100.0%)
- Description: Combined domain audit score (0-100) from the Email Deliverability and Domain Security Audit API.

### 6. `domain_overall_grade`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: Letter grade for domain_overall_score.

### 7. `deliverability_score`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 621/621 (100.0%)
- Description: Email deliverability score (0-100).

### 8. `deliverability_grade`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: Letter grade for deliverability_score.

### 9. `mx_provider`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 620/621 (99.8%)
- Description: Detected inbound mail provider, for example Google Workspace or Microsoft 365.

### 10. `mx_record_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 621/621 (100.0%)
- Description: Number of MX records returned for the domain.

### 11. `spf_found`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 621/621 (100.0%)
- Description: True if an SPF TXT record was found.

### 12. `spf_status`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: SPF evaluation status returned by the audit: pass, warn, or fail.

### 13. `spf_valid`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 621/621 (100.0%)
- Description: True only when spf_status is pass. warn and fail are false.

### 14. `spf_all_qualifier`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 600/621 (96.6%)
- Description: SPF all mechanism qualifier, such as ~all, -all, or ?all. Null if absent.

### 15. `spf_lookup_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 621/621 (100.0%)
- Description: Total SPF DNS lookups, including nested includes.

### 16. `dmarc_found`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 621/621 (100.0%)
- Description: True if a DMARC record was found.

### 17. `dmarc_policy`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: DMARC p= policy: reject, quarantine, or none. Would be missing if no DMARC record existed; every row in this dataset has a record.

### 18. `dmarc_enforced`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 621/621 (100.0%)
- Description: True when DMARC policy is quarantine or reject.

### 19. `dkim_selectors_found`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 621/621 (100.0%)
- Description: Count of non-revoked DKIM selectors detected by the audit probe.

### 20. `dkim_selectors`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 610/621 (98.2%)
- Description: Semicolon-separated DKIM selector names. Null when none were found.

### 21. `mta_sts`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 621/621 (100.0%)
- Description: True if an MTA-STS TXT record was found.

### 22. `tls_rpt`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 621/621 (100.0%)
- Description: True if a TLS-RPT TXT record was found.

### 23. `bimi`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 621/621 (100.0%)
- Description: True if a BIMI TXT record was found.

### 24. `security_headers_score`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 621/621 (100.0%)
- Description: HTTP security-headers score (0-100).

### 25. `security_headers_grade`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: Letter grade for security_headers_score.

### 26. `domain_trust_score`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 621/621 (100.0%)
- Description: Domain trust score from registration and DNS signals.

### 27. `domain_age_years`

- SQLite type: `REAL`
- Parquet type: `double`
- Non-null coverage: 493/621 (79.4%)
- Description: Domain age in years, domainAgeDays / 365.25, rounded to 1 decimal. Null when RDAP/WHOIS age was unavailable.

### 28. `registrar`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 493/621 (79.4%)
- Description: Domain registrar name. Null when the registry did not return it.

### 29. `dnssec`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 621/621 (100.0%)
- Description: True if DNSSEC is enabled.

### 30. `domain_expires_at`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 493/621 (79.4%)
- Description: Domain expiration timestamp (UTC) when available.

### 31. `geo_audit_status`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: ok, homepage_blocked_http_<status>, audit_failed_audit_failed (API CPU limit), or audit_failed_ssrf_blocked. GEO fields are populated only when status is ok.

### 32. `geo_score`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 503/621 (81.0%)
- Description: GEO and AI-search readiness score (0-100).

### 33. `geo_grade`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 503/621 (81.0%)
- Description: Letter grade for geo_score.

### 34. `geo_ai_crawlability_score`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 503/621 (81.0%)
- Description: AI crawlability component score.

### 35. `geo_llms_txt_score`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 503/621 (81.0%)
- Description: llms.txt readiness component score.

### 36. `geo_structured_data_score`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 503/621 (81.0%)
- Description: Structured-data component score.

### 37. `geo_technical_seo_score`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 503/621 (81.0%)
- Description: Technical SEO component score.

### 38. `llms_txt_exists`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 503/621 (81.0%)
- Description: True if /llms.txt exists and is a real llms.txt file.

### 39. `llms_txt_links`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 503/621 (81.0%)
- Description: Number of links in llms.txt. 0 when llms.txt does not exist.

### 40. `llms_full_txt_exists`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 503/621 (81.0%)
- Description: True if /llms-full.txt exists.

### 41. `robots_txt_found`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 503/621 (81.0%)
- Description: True if robots.txt was found and parsed.

### 42. `gptbot_status`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 503/621 (81.0%)
- Description: GPTBot robots.txt access: allowed, partial, or blocked.

### 43. `claudebot_status`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 503/621 (81.0%)
- Description: ClaudeBot robots.txt access: allowed, partial, or blocked.

### 44. `perplexitybot_status`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 503/621 (81.0%)
- Description: PerplexityBot robots.txt access: allowed, partial, or blocked.

### 45. `google_extended_status`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 503/621 (81.0%)
- Description: Google-Extended robots.txt access: allowed, partial, or blocked.

### 46. `jsonld_types`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 416/621 (67.0%)
- Description: Semicolon-separated JSON-LD types on the homepage. Null when none were detected.

### 47. `jsonld_type_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 503/621 (81.0%)
- Description: Number of distinct JSON-LD types detected.

### 48. `has_sitemap`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 503/621 (81.0%)
- Description: True if a sitemap or sitemap index was discovered.

### 49. `sitemap_url_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 493/621 (79.4%)
- Description: Sitemap URL count reported by the audit. May be an estimate for large sitemap indexes. Null when no sitemap was found.

### 50. `page_title`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 503/621 (81.0%)
- Description: Homepage title.

### 51. `meta_description_length`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 503/621 (81.0%)
- Description: Homepage meta description length in characters.

### 52. `word_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 503/621 (81.0%)
- Description: Homepage visible word count from fetched HTML. Can be 0 for client-rendered pages.

### 53. `hreflang_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 503/621 (81.0%)
- Description: Number of hreflang annotations on the homepage.

### 54. `canonical_is_self`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 483/621 (77.8%)
- Description: True if the canonical URL points to the page itself. Null when no canonical was detected.

### 55. `indexable`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 503/621 (81.0%)
- Description: True if the homepage is indexable.

### 56. `geo_final_url`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 503/621 (81.0%)
- Description: Final homepage URL after redirects.

### 57. `ats_audit_status`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: verified_board if a public Greenhouse, Lever, Ashby, or SmartRecruiters board was verified; otherwise no_verified_public_board.

### 58. `ats_platform`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 388/621 (62.5%)
- Description: ATS platform of the verified board.

### 59. `ats_slug`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 388/621 (62.5%)
- Description: Board slug on that ATS.

### 60. `ats_board_url`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 388/621 (62.5%)
- Description: Public job board URL.

### 61. `ats_board_company_name`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 388/621 (62.5%)
- Description: Company name published on the ATS board.

### 62. `ats_verification`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 388/621 (62.5%)
- Description: company_website_links_to_board or slug_probe_company_name_match.

### 63. `open_roles_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 388/621 (62.5%)
- Description: Live open roles on the verified board.

### 64. `remote_roles_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 388/621 (62.5%)
- Description: Open roles classified as remote.

### 65. `hybrid_roles_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 388/621 (62.5%)
- Description: Open roles classified as hybrid.

### 66. `remote_ratio_pct`

- SQLite type: `REAL`
- Parquet type: `double`
- Non-null coverage: 388/621 (62.5%)
- Description: Percent of analyzed roles classified as remote.

### 67. `engineering_roles_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 388/621 (62.5%)
- Description: Roles tagged with the Engineering signal. A role can carry more than one signal.

### 68. `sales_roles_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 388/621 (62.5%)
- Description: Roles tagged with the Sales signal.

### 69. `ai_ml_roles_count`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 388/621 (62.5%)
- Description: Roles tagged with the AI/ML signal.

### 70. `roles_posted_last_30_days`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 388/621 (62.5%)
- Description: Roles posted in the last 30 days, among roles with a post date.

### 71. `hiring_velocity`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 388/621 (62.5%)
- Description: Hiring velocity label returned by the ATS API.

### 72. `roles_with_salary`

- SQLite type: `INTEGER`
- Parquet type: `int64`
- Non-null coverage: 388/621 (62.5%)
- Description: Number of roles that publish salary.

### 73. `salary_transparency_rate_pct`

- SQLite type: `REAL`
- Parquet type: `double`
- Non-null coverage: 388/621 (62.5%)
- Description: Percent of roles with salary transparency.

### 74. `has_salary_transparency`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 388/621 (62.5%)
- Description: True if at least one open role publishes salary.

### 75. `outbound_hook_email_security`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 621/621 (100.0%)
- Description: True if dmarc_policy is none or missing, or deliverability_score < 70.

### 76. `outbound_hook_geo_gap`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 503/621 (81.0%)
- Description: True if llms_txt_exists is false or geo_score < 65. Null if GEO was not measured.

### 77. `outbound_hook_active_hiring`

- SQLite type: `INTEGER`
- Parquet type: `bool`
- Non-null coverage: 388/621 (62.5%)
- Description: True if open_roles_count >= 10. Null if no verified ATS board.

### 78. `audited_at_utc`

- SQLite type: `TEXT`
- Parquet type: `string`
- Non-null coverage: 621/621 (100.0%)
- Description: Latest UTC timestamp among the successful pillar checks for that row. All values are on 2026-12-25.

## SQLite views

| View | Rows | Definition |
|---|---:|---|
| `v_high_value_geo_prospects` | 149 | Companies with a successful GEO audit and `outbound_hook_geo_gap = 1`, ordered by open roles then lowest GEO score. |
| `v_email_security_gaps` | 31 | Companies with `outbound_hook_email_security = 1`, ordered by lowest deliverability score. |
| `v_active_hirers_with_gaps` | 72 | Companies with 10+ open roles and either an email-security hook or a GEO-gap hook. |
| `v_category_benchmarks` | 9 | Per-category company counts, average deliverability, DMARC reject rate, average GEO score, llms.txt rate, verified ATS count, and open-role totals. |

## Methodology

1. A seed list of real technology, SaaS, AI, developer-tool, fintech, security, and commerce companies was curated with root domains.
2. Domain and email-security audits ran in batches of up to 15 domains. All 629 seed domains returned a successful domain audit.
3. MTA-STS, TLS-RPT and BIMI were read from the deliverability endpoint, because the batch summary does not include those records.
4. GEO audits ran in batches of up to 10 URLs. A GEO result is kept only when the audit succeeded and the homepage returned HTTP 200. Bot-block pages (HTTP 403/429/503/520), API CPU-limit failures, and one SSRF rejection leave every GEO field null.
5. ATS boards were accepted only when the company website linked to the board, or when a slug probe returned a board whose published company name matched the company. Boards belonging to a different company were rejected. A zero-role board was kept only when the company website linked to it.
6. Eight domains were dropped because the live homepage redirected to a different company's website: x.ai, cyberark.com, getcensus.com, mparticle.com, tecton.ai, onfido.com, newfront.com, redcanary.com.
7. Rows are deduplicated by root domain. Derived outbound hooks use the rules in the column definitions.

## Benchmark statistics computed from these 621 rows

- Domain/email pillar coverage: 621/621 (100.0%).
- GEO pillar coverage: 503/621 (81.0%). GEO status counts: ok 503; API audit failure 77; homepage HTTP 403 34; HTTP 429 4; HTTP 503 1; HTTP 520 1; SSRF blocked 1.
- Verified ATS pillar coverage: 388/621 (62.5%). Verification: 182 boards linked from the company website, 206 slug probes with a matching company name.
- DMARC policy: reject 367 (59.1%), quarantine 228 (36.7%), none 26 (4.2%).
- SPF status: warn 378 (60.9%), pass 232 (37.4%), fail 11 (1.8%). SPF lookup count above 10: 11 companies.
- MTA-STS present: 81 (13.0%). TLS-RPT present: 83 (13.4%). BIMI present: 204 (32.9%). DNSSEC enabled: 134 (21.6%).
- No probed DKIM selector found: 11 companies.
- MX provider: Google Workspace 500 (80.5%), Proofpoint 47 (7.6%), Microsoft 365 33 (5.3%), Custom/Other 20 (3.2%), Mimecast 18 (2.9%), Zoho Mail 1, Proton Mail 1, unknown 1.
- Deliverability score: min 51, max 100, mean 82.6. Score below 70: 12 companies.
- GEO score among 503 measured sites: min 40, max 100, median 90, mean 84.0.
- llms.txt present: 354/503 (70.4%). llms-full.txt present: 70/503 (13.9%).
- No JSON-LD types detected: 87/503 (17.3%). Sitemap found: 493/503 (98.0%).
- GPTBot access on measured sites: partial 351, allowed 144, blocked 8.
- ClaudeBot access: partial 351, allowed 146, blocked 6.
- PerplexityBot access: partial 350, allowed 152, blocked 1.
- Verified boards by platform: Greenhouse 180 (14,231 open roles), Ashby 154 (7,815), Lever 40 (2,149), SmartRecruiters 14 (614).
- Open roles on verified boards: 24,809 total, median 22. Companies with at least 10 open roles: 269. Boards with salary on at least one role: 336/388 (86.6%).
- Outbound hooks: email security 31; GEO gap 149 (of 503 measured); active hiring 269 (of 388 verified boards).
- Registrar and domain age unavailable: 128/621 (20.6%), mostly on TLDs such as .io, .ai and .co.

### Category benchmarks

| Category | Companies | Avg deliverability | DMARC reject % | Avg GEO | llms.txt % | Verified ATS | Open roles | Avg open roles |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Developer Tools & Infrastructure | 104 | 81.9 | 53.8 | 87.1 | 85.1 | 64 | 4625 | 72.3 |
| Fintech & Payments | 102 | 83.6 | 73.5 | 82.4 | 67.5 | 69 | 5360 | 77.7 |
| Marketing & Sales Tech | 89 | 81.9 | 48.3 | 85.9 | 75.3 | 54 | 2045 | 37.9 |
| AI & Machine Learning | 71 | 81.6 | 52.1 | 81.7 | 58.6 | 52 | 4334 | 83.3 |
| Cybersecurity | 62 | 84.5 | 74.2 | 83.5 | 71.4 | 39 | 1929 | 49.5 |
| Collaboration & Productivity | 56 | 82.7 | 69.6 | 80.2 | 58.5 | 28 | 2012 | 71.9 |
| Data & Analytics | 47 | 83.0 | 51.1 | 85.5 | 66.7 | 30 | 2345 | 78.2 |
| HR & Recruiting | 47 | 82.2 | 53.2 | 84.7 | 70.3 | 27 | 1382 | 51.2 |
| E-commerce Tech | 43 | 81.5 | 51.2 | 82.1 | 66.7 | 25 | 777 | 31.1 |

llms.txt percentages use only companies with a successful GEO audit. Average open roles use only companies with a verified ATS board.

## License

The 50-company open preview sample (`data/sample_50_companies.csv`, `data/sample_50_companies.jsonl`), this data dictionary, and the benchmark report (`README.md`) are licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See [`LICENSE`](LICENSE).

The full 621-company dataset is a separate commercial product: [2026 Global Tech & SaaS Intelligence Dataset ($29)](https://vortex4844.gumroad.com/l/tech-saas-intelligence-2026).

The underlying observations are facts collected from public DNS records, public websites, and public job boards on 2026-12-25. Company names and domains remain the property of their owners. This dataset is a point-in-time snapshot and is not a guarantee of future hiring, security, or search status.
