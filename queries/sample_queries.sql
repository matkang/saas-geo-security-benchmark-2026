-- Sample queries for the 50-company open preview sample.
-- Dialect: standard SQL, tested on SQLite 3.46 (scripts/verify_report.py) and compatible with DuckDB.
--
-- SQLite:  load the CSV into a table named `companies` (all columns TEXT), e.g.
--          sqlite3 bench.db
--          .mode csv
--          .import data/sample_50_companies.csv companies
--          .read queries/sample_queries.sql
-- DuckDB:  CREATE TABLE companies AS SELECT * FROM read_csv('data/sample_50_companies.csv', all_varchar = true);
--
-- CSV booleans are the strings 'true' / 'false'; missing values are empty strings / NULL.
-- Numeric comparisons therefore CAST to numeric types.

-- Q1. Coverage of the three pillars in the sample
SELECT COUNT(*) AS companies,
       SUM(CASE WHEN domain_audit_status = 'ok' THEN 1 ELSE 0 END) AS email_audited,
       SUM(CASE WHEN geo_audit_status = 'ok' THEN 1 ELSE 0 END) AS geo_audited,
       SUM(CASE WHEN ats_audit_status = 'verified_board' THEN 1 ELSE 0 END) AS verified_ats_boards
FROM companies;

-- Q2. DMARC policy distribution
SELECT dmarc_policy,
       COUNT(*) AS companies,
       ROUND(100.0 * COUNT(*) / (SELECT COUNT(*) FROM companies), 1) AS pct
FROM companies
GROUP BY dmarc_policy
ORDER BY companies DESC;

-- Q3. Email authentication controls: SPF status, MTA-STS, TLS-RPT, BIMI, DNSSEC
SELECT spf_status,
       COUNT(*) AS companies,
       SUM(CASE WHEN mta_sts = 'true' THEN 1 ELSE 0 END) AS mta_sts,
       SUM(CASE WHEN tls_rpt = 'true' THEN 1 ELSE 0 END) AS tls_rpt,
       SUM(CASE WHEN bimi = 'true' THEN 1 ELSE 0 END) AS bimi,
       SUM(CASE WHEN dnssec = 'true' THEN 1 ELSE 0 END) AS dnssec
FROM companies
GROUP BY spf_status
ORDER BY companies DESC;

-- Q4. llms.txt adoption among GEO-audited companies in the sample
SELECT llms_txt_exists,
       COUNT(*) AS sites,
       ROUND(AVG(CAST(geo_score AS REAL)), 1) AS avg_geo_score,
       ROUND(AVG(CAST(jsonld_type_count AS REAL)), 2) AS avg_jsonld_types,
       ROUND(AVG(CAST(deliverability_score AS REAL)), 1) AS avg_deliverability
FROM companies
WHERE geo_audit_status = 'ok'
GROUP BY llms_txt_exists;

-- Q5. AI crawler access policy (robots.txt) for four AI bots
SELECT 'GPTBot' AS bot, gptbot_status AS access, COUNT(*) AS sites
FROM companies WHERE geo_audit_status = 'ok' GROUP BY gptbot_status
UNION ALL
SELECT 'ClaudeBot', claudebot_status, COUNT(*)
FROM companies WHERE geo_audit_status = 'ok' GROUP BY claudebot_status
UNION ALL
SELECT 'PerplexityBot', perplexitybot_status, COUNT(*)
FROM companies WHERE geo_audit_status = 'ok' GROUP BY perplexitybot_status
UNION ALL
SELECT 'Google-Extended', google_extended_status, COUNT(*)
FROM companies WHERE geo_audit_status = 'ok' GROUP BY google_extended_status
ORDER BY bot, sites DESC;

-- Q6. ATS platform share and open roles
SELECT ats_platform,
       COUNT(*) AS boards,
       SUM(CAST(open_roles_count AS INTEGER)) AS open_roles,
       ROUND(AVG(CAST(open_roles_count AS REAL)), 1) AS avg_open_roles
FROM companies
WHERE ats_audit_status = 'verified_board'
GROUP BY ats_platform
ORDER BY boards DESC;

-- Q7. Largest hiring boards in the sample
SELECT company_name, domain, ats_platform,
       CAST(open_roles_count AS INTEGER) AS open_roles,
       salary_transparency_rate_pct,
       llms_txt_exists
FROM companies
WHERE ats_audit_status = 'verified_board'
ORDER BY CAST(open_roles_count AS INTEGER) DESC
LIMIT 10;

-- Q8. Active hirers (10+ open roles) with no llms.txt: GEO prospecting list
SELECT company_name, domain, ats_platform,
       CAST(open_roles_count AS INTEGER) AS open_roles,
       geo_score
FROM companies
WHERE ats_audit_status = 'verified_board'
  AND CAST(open_roles_count AS INTEGER) >= 10
  AND llms_txt_exists = 'false'
ORDER BY CAST(open_roles_count AS INTEGER) DESC;

-- Q9. Email-security gaps: DMARC p=none, deliverability below 70, or SPF failure
SELECT company_name, domain, dmarc_policy, spf_status,
       dkim_selectors_found, deliverability_score, deliverability_grade
FROM companies
WHERE dmarc_policy = 'none'
   OR CAST(deliverability_score AS INTEGER) < 70
   OR spf_status = 'fail'
ORDER BY CAST(deliverability_score AS INTEGER) ASC;

-- Q10. Category benchmark within the sample
SELECT category,
       COUNT(*) AS companies,
       ROUND(AVG(CAST(deliverability_score AS REAL)), 1) AS avg_deliverability,
       SUM(CASE WHEN dmarc_policy = 'reject' THEN 1 ELSE 0 END) AS dmarc_reject,
       SUM(CASE WHEN geo_audit_status = 'ok' THEN 1 ELSE 0 END) AS geo_audited,
       SUM(CASE WHEN llms_txt_exists = 'true' THEN 1 ELSE 0 END) AS llms_txt,
       SUM(CASE WHEN ats_audit_status = 'verified_board' THEN CAST(open_roles_count AS INTEGER) ELSE 0 END) AS open_roles
FROM companies
GROUP BY category
ORDER BY companies DESC, category;

-- Q11. Companies triggering all three outbound hooks
SELECT company_name, domain, deliverability_score, dmarc_policy, geo_score, llms_txt_exists, open_roles_count
FROM companies
WHERE outbound_hook_email_security = 'true'
  AND outbound_hook_geo_gap = 'true'
  AND outbound_hook_active_hiring = 'true';
