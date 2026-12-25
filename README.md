# 2026 Global Tech & SaaS Email Security, AI-Search (GEO) & Hiring Benchmark

**Try it live:** audit any domain for GEO & AI-search readiness and email security, benchmarked against these 621 companies → [saas-audit-tools.minjae-nova.workers.dev](https://saas-audit-tools.minjae-nova.workers.dev)

**621 verified technology and SaaS companies × 78 measured signals.** A point-in-time benchmark of email authentication (DMARC, SPF, DKIM, MTA-STS, TLS-RPT, BIMI), AI-search / generative engine optimization readiness (`llms.txt`, AI-crawler robots.txt policy, JSON-LD, sitemaps), and live hiring on public ATS boards.

Snapshot date: **2026-12-25** (all pillar checks ran between 2026-12-25 11:57 and 2026-12-25 12:09 UTC). Every statistic in this report is computed directly from the verified dataset; nothing is estimated, modeled, or imputed. Missing measurements are left empty and excluded from the denominator of the statistic they belong to.

| Pillar | Companies measured | Coverage |
|---|---:|---:|
| Email & domain security | 621 / 621 | 100.0% |
| GEO / AI-search readiness | 503 / 621 | 81.0% |
| Verified public ATS job board | 388 / 621 | 62.5% |

> **Full dataset:** all 621 companies × 78 columns in CSV, Parquet, JSONL and SQLite, with 10 agency prospecting queries → [2026 Global Tech & SaaS Intelligence Dataset ($29) on Gumroad](https://vortex4844.gumroad.com/l/tech-saas-intelligence-2026). This repository publishes the full benchmark analysis and a 50-company open preview sample under CC BY 4.0.

## Contents

- Executive findings
- 1. Email security & deliverability
- 2. AI-search / GEO readiness
- 3. Live hiring & ATS infrastructure
- 4. Cross-signal insights
- 5. Category benchmarks
- Methodology
- Open preview sample
- Data dictionary overview
- Reproducing the analysis
- Measure your own domain
- Citation
- License

## Executive findings

1. **DMARC is nearly universal, enforcement is high, but transport security lags.** All 621 companies publish a DMARC record. 367 (59.1%) use `p=reject` and 228 (36.7%) use `p=quarantine`, so 595 (95.8%) have an enforcing policy. Only 26 (4.2%) publish `p=none`. By contrast, only 81 (13.0%) publish MTA-STS and 83 (13.4%) publish TLS-RPT.
2. **SPF exists everywhere but is rarely strict.** All 621 companies publish SPF, yet only 232 (37.4%) pass SPF evaluation; 378 (60.9%) are warnings and 11 (1.8%) fail. 358 (57.6%) end in softfail `~all`, while 240 (38.6%) use hardfail `-all`.
3. **`llms.txt` is mainstream; `llms-full.txt` is not.** 354 of 503 audited sites (70.4%) serve a valid `llms.txt`, but only 70 (13.9%) serve `llms-full.txt`. Adoption is uneven by vertical: 85.1% in Developer Tools & Infrastructure versus 58.5% in Collaboration & Productivity.
4. **Outright AI-crawler blocks are rare; path-level restrictions are the norm.** GPTBot is fully blocked on 8 sites (1.6%), ClaudeBot on 6 (1.2%), Google-Extended on 6 (1.2%), and PerplexityBot on 1 (0.2%). Between 69.6% and 70.0% of sites restrict at least some probed paths, depending on the bot (status `partial`).
5. **`llms.txt` adopters are stronger on on-site structure, not on email security.** Sites with `llms.txt` have a mean GEO score of 91.0 versus 67.5 without it, and 90.4% versus 64.4% expose JSON-LD. Their DMARC `p=reject` rates are almost identical (58.8% vs 59.7%), and the Spearman correlation between GEO score and email deliverability score is 0.023 (n=503).
6. **Hiring is concentrated.** The 388 verified ATS boards list 24,809 live open roles (median 22 per board, mean 63.9). The 10 largest boards account for 6,254 roles (25.2%). Greenhouse hosts 46.4% of boards and 57.4% of roles.
7. **Large hiring pipelines do not imply AI-search readiness.** Among 221 companies with 10+ open roles and a measured GEO audit, 63 (28.5%) have no `llms.txt`, including the two largest boards in the dataset, OpenAI (878 open roles, GEO score 56) and Anthropic (736 open roles, GEO score 75).

## 1. Email security & deliverability (n=621)

### DMARC policy

| DMARC `p=` policy | Companies | Share |
|---|---:|---:|
| `reject` | 367 | 59.1% |
| `quarantine` | 228 | 36.7% |
| `none` (monitoring only) | 26 | 4.2% |
| No DMARC record | 0 | 0.0% |
| **Enforcing (`reject` or `quarantine`)** | **595** | **95.8%** |

Data note: the derived column `dmarc_enforced` is `true` for 594 rows. The one difference is `boomi.com`, whose `dmarc_policy` is `quarantine` but whose `dmarc_enforced` flag is `false`. This report classifies enforcement from `dmarc_policy` itself.

The 26 domains with `p=none`: `api.video`, `apideck.com`, `attentive.com`, `billtrust.com`, `birdeye.com`, `cerebras.ai`, `cvent.com`, `d-id.com`, `daily.co`, `dataiku.com`, `five9.com`, `helpscout.com`, `huggingface.co`, `influxdata.com`, `kin.com`, `legitsecurity.com`, `qdrant.tech`, `riverside.fm`, `rutter.com`, `sketch.com`, `snorkel.ai`, `stability.ai`, `tempus.com`, `toasttab.com`, `wealthfront.com`, `zerotier.com`.

### SPF

| SPF measure | Companies | Share |
|---|---:|---:|
| SPF record found | 621 | 100.0% |
| SPF status: `pass` | 232 | 37.4% |
| SPF status: `warn` | 378 | 60.9% |
| SPF status: `fail` | 11 | 1.8% |
| Qualifier `-all` (hardfail) | 240 | 38.6% |
| Qualifier `~all` (softfail) | 358 | 57.6% |
| Qualifier `?all` (neutral) | 2 | 0.3% |
| No `all` qualifier | 21 | 3.4% |
| More than 10 DNS lookups | 11 | 1.8% |

All 11 SPF failures exceed the RFC 7208 limit of 10 DNS lookups: `birdeye.com`, `celonis.com`, `checkmarx.com`, `cobalt.io`, `crypto.com`, `datarobot.com`, `degreed.com`, `etsy.com`, `lyft.com`, `nium.com`, `robinhood.com`. The set of SPF `fail` domains and the set of domains with more than 10 lookups are identical.

### DKIM, MX and transport security

| Control | Companies | Share |
|---|---:|---:|
| At least one DKIM selector detected | 610 | 98.2% |
| No probed DKIM selector detected | 11 | 1.8% |
| No MX record | 1 | 0.2% |
| BIMI record | 204 | 32.9% |
| TLS-RPT record | 83 | 13.4% |
| MTA-STS record | 81 | 13.0% |
| MTA-STS and TLS-RPT together | 72 | 11.6% |
| DNSSEC enabled | 134 | 21.6% |

Median DKIM selectors detected per domain: 3. DKIM detection probes common selectors, so "no selector detected" means none of the probed selectors was found, not proof that DKIM is absent. Domains with no detected selector: `column.com`, `dropbox.com`, `getdbt.com`, `gravitee.io`, `mimecast.com`, `nango.dev`, `notion.so`, `ovhcloud.com`, `proton.me`, `qdrant.tech`, `zoho.com`. The only domain with no MX record is `notion.so`.

BIMI adoption tracks DMARC enforcement: 143 of 367 `p=reject` domains (39.0%) publish BIMI, versus 61 of 228 `p=quarantine` domains (26.8%) and 0 of 26 `p=none` domains. BIMI requires DMARC enforcement, which is consistent with zero BIMI records among `p=none` domains.

### Inbound mail provider (MX)

| MX provider | Companies | Share |
|---|---:|---:|
| Google Workspace | 500 | 80.5% |
| Proofpoint | 47 | 7.6% |
| Microsoft 365 | 33 | 5.3% |
| Custom/Other | 20 | 3.2% |
| Mimecast | 18 | 2.9% |
| Proton Mail | 1 | 0.2% |
| Zoho Mail | 1 | 0.2% |
| unknown | 1 | 0.2% |

### Scores and grades

Email deliverability score: min 51, median 82, mean 82.6, max 100. 12 companies score below 70, and 7 score 100: `cloudflare.com`, `dynatrace.com`, `goteleport.com`, `hackerone.com`, `hex.tech`, `twingate.com`, `zapier.com`.

Combined domain score: min 38, median 73, mean 71.5, max 97. HTTP security-headers score: median 60, mean 54.3; 16 domains score 0.

| Letter grade (incl. +/−) | Deliverability | Domain overall | HTTP security headers |
|---|---:|---:|---:|
| A | 236 (38.0%) | 65 (10.5%) | 53 (8.5%) |
| B | 373 (60.1%) | 311 (50.1%) | 139 (22.4%) |
| C | 11 (1.8%) | 206 (33.2%) | 167 (26.9%) |
| D | 1 (0.2%) | 39 (6.3%) | 162 (26.1%) |
| F | 0 (0.0%) | 0 (0.0%) | 100 (16.1%) |

Fine-grained deliverability grades: B+ 215, A- 169, B 125, A+ 36, B- 33, A 31, C+ 6, C 5, D+ 1.

The weakest area is HTTP security headers: 100 domains (16.1%) receive an F, while no domain receives an F for deliverability.

### Lowest deliverability scores

| Company | Domain | Score | Grade | DMARC | SPF status | DKIM selectors |
|---|---|---:|---|---|---|---:|
| Notion | `notion.so` | 51 | D+ | `quarantine` | `warn` | 0 |
| Gravitee | `gravitee.io` | 60 | C | `quarantine` | `warn` | 0 |
| Nango | `nango.dev` | 60 | C | `quarantine` | `warn` | 0 |
| Qdrant | `qdrant.tech` | 61 | C | `none` | `warn` | 0 |
| Apideck | `apideck.com` | 63 | C | `none` | `warn` | 3 |
| Birdeye | `birdeye.com` | 63 | C | `none` | `fail` | 3 |
| Billtrust | `billtrust.com` | 65 | C+ | `none` | `warn` | 3 |
| Cvent | `cvent.com` | 65 | C+ | `none` | `warn` | 6 |
| dbt Labs | `getdbt.com` | 67 | C+ | `reject` | `warn` | 0 |
| Cerebras | `cerebras.ai` | 68 | C+ | `none` | `pass` | 3 |
| Sketch | `sketch.com` | 68 | C+ | `none` | `pass` | 2 |
| OVHcloud | `ovhcloud.com` | 69 | C+ | `quarantine` | `pass` | 0 |

Pattern: 6 of these 12 lowest-scoring domains have no detected DKIM selector, and 7 have DMARC `p=none`. The email-security outbound hook (DMARC `none`/missing or deliverability score below 70) flags 31 companies.

## 2. AI-search / GEO readiness (n=503 audited)

503 of 621 homepages (81.0%) produced a successful GEO audit. The remaining 118 are excluded from every GEO statistic: 77 audit failures (API CPU limit), 34 homepages returning HTTP 403, 4 returning HTTP 429, 1 returning HTTP 503, 1 returning HTTP 520, and 1 rejected by the SSRF guard. A blocked homepage is never scored as if it were the company's site.

### llms.txt and llms-full.txt

| File | Sites | Share of audited |
|---|---:|---:|
| `/llms.txt` present and valid | 354 | 70.4% |
| `/llms.txt` absent | 149 | 29.6% |
| `/llms-full.txt` present | 70 | 13.9% |

Every site with `llms-full.txt` also has `llms.txt` (0 exceptions). Among the 354 adopters, the median `llms.txt` contains 65 links (mean 218.1, max 4,988); 18 valid `llms.txt` files contain no links.

### AI crawler access in robots.txt

robots.txt was found and parsed on 500 of 503 audited sites. It was not found on 3: `airbnb.com`, `benchling.com`, `strongdm.com`.

Access status follows RFC 9309 group matching over a probe set of common paths (such as `/`, `/blog/`, `/docs/`, `/pricing/`, `/api/`, `/search`, `/admin/`) plus literal paths named in the site's own rules. `allowed` means no probed path is disallowed, `blocked` means every probed path is disallowed, and `partial` means some probed paths are disallowed and others are allowed. `partial` can reflect ordinary `Disallow` rules for application, admin, or search paths and is not by itself evidence of an AI-specific policy.

| Crawler | Allowed | Partial | Blocked |
|---|---:|---:|---:|
| GPTBot (OpenAI) | 144 (28.6%) | 351 (69.8%) | 8 (1.6%) |
| ClaudeBot (Anthropic) | 146 (29.0%) | 351 (69.8%) | 6 (1.2%) |
| PerplexityBot | 152 (30.2%) | 350 (69.6%) | 1 (0.2%) |
| Google-Extended | 145 (28.8%) | 352 (70.0%) | 6 (1.2%) |

139 sites allow all four crawlers on every probed path, 344 are `partial` for all four, and 10 sites block at least one of the four:

| Company | Domain | GPTBot | ClaudeBot | PerplexityBot | Google-Extended |
|---|---|---|---|---|---|
| Together AI | `together.ai` | partial | partial | partial | blocked |
| Loom | `loom.com` | blocked | allowed | allowed | allowed |
| GitGuardian | `gitguardian.com` | blocked | blocked | allowed | blocked |
| Instacart | `instacart.com` | partial | partial | blocked | partial |
| OpenSea | `opensea.io` | blocked | blocked | partial | partial |
| BitGo | `bitgo.com` | blocked | blocked | allowed | blocked |
| Lithic | `lithic.com` | blocked | blocked | partial | blocked |
| Socure | `socure.com` | blocked | blocked | allowed | blocked |
| Treasury Prime | `treasuryprime.com` | blocked | blocked | allowed | blocked |
| Vidyard | `vidyard.com` | blocked | allowed | allowed | allowed |

### Structured data, sitemaps and on-page signals

| Signal | Sites | Share of audited |
|---|---:|---:|
| At least one JSON-LD type on the homepage | 416 | 82.7% |
| No JSON-LD detected | 87 | 17.3% |
| Sitemap or sitemap index discovered | 493 | 98.0% |
| Canonical tag detected | 483 | 96.0% |
| Canonical points to the page itself | 469 | 93.2% |
| Canonical points elsewhere | 14 | 2.8% |
| Homepage indexable | 502 | 99.8% |
| At least one hreflang annotation | 200 | 39.8% |

Median distinct JSON-LD types per homepage: 2. Sites with no sitemap: `airbnb.com`, `bitgo.com`, `deno.com`, `getkoala.com`, `ironcladapp.com`, `project44.com`, `pulley.com`, `rebuyengine.com`, `ripple.com`, `strongdm.com`.

| JSON-LD type | Sites | Share of audited |
|---|---:|---:|
| `Organization` | 357 | 71.0% |
| `WebSite` | 286 | 56.9% |
| `WebPage` | 180 | 35.8% |
| `SoftwareApplication` | 85 | 16.9% |
| `BreadcrumbList` | 82 | 16.3% |
| `FAQPage` | 60 | 11.9% |
| `ImageObject` | 43 | 8.5% |
| `Corporation` | 25 | 5.0% |
| `Service` | 15 | 3.0% |
| `Product` | 14 | 2.8% |

### GEO score distribution

GEO score (0–100): min 40, median 90, mean 84.0, max 100. 260 sites (51.7%) score 90 or higher, 55 score below 65, and 7 score 100: `airbyte.com`, `contentsquare.com`, `easypost.com`, `elliptic.co`, `kustomer.com`, `ngrok.com`, `resend.com`.

The score is a weighted combination of four components: AI crawlability (weight 0.30), llms.txt readiness (0.20), structured data (0.25) and technical SEO (0.25).

| Component | Mean | Median |
|---|---:|---:|
| AI crawlability | 90.2 | 87 |
| llms.txt readiness | 63.2 | 90 |
| Structured data | 80.3 | 90 |
| Technical SEO | 96.7 | 100 |

| GEO letter grade (incl. +/−) | Sites | Share of audited |
|---|---:|---:|
| A | 313 | 62.2% |
| B | 125 | 24.9% |
| C | 54 | 10.7% |
| D | 11 | 2.2% |
| F | 0 | 0.0% |

Fine-grained GEO grades: A 185, A+ 75, B 70, A- 53, B- 39, C- 33, B+ 16, C 11, C+ 10, D+ 7, D 2, D- 2.

### Lowest GEO scores

| Company | Domain | Category | GEO score | Grade | llms.txt | JSON-LD types | Sitemap |
|---|---|---|---:|---|---|---:|---|
| Airbnb | `airbnb.com` | E-commerce Tech | 40 | D- | no | 0 | no |
| Vimeo | `vimeo.com` | Collaboration & Productivity | 44 | D- | no | 0 | yes |
| Pulley | `pulley.com` | Fintech & Payments | 45 | D | no | 0 | no |
| Deno | `deno.com` | Developer Tools & Infrastructure | 49 | D | no | 0 | no |
| Character.AI | `character.ai` | AI & Machine Learning | 51 | D+ | no | 0 | yes |
| Koala | `getkoala.com` | Marketing & Sales Tech | 52 | D+ | no | 0 | no |
| Devoted Health | `devoted.com` | HR & Recruiting | 53 | D+ | no | 0 | yes |
| Duolingo | `duolingo.com` | HR & Recruiting | 53 | D+ | no | 0 | yes |
| Medallia | `medallia.com` | Marketing & Sales Tech | 53 | D+ | no | 0 | yes |
| Groq | `groq.com` | AI & Machine Learning | 54 | D+ | no | 0 | yes |

All 10 lowest-scoring sites lack `llms.txt` and have no detected JSON-LD types.

## 3. Live hiring & ATS infrastructure (n=388 verified boards)

A board is counted only when it was verified: 182 boards are linked from the company's own website, and 206 were found by slug probe with a matching published company name. The other 233 companies have no verified public board on Greenhouse, Lever, Ashby or SmartRecruiters; they may hire through other systems, so absence is not evidence of not hiring.

| Measure | Value |
|---|---:|
| Verified boards | 388 |
| Live open roles | 24,809 |
| Median open roles per board | 22 |
| Mean open roles per board | 63.9 |
| Largest board | 878 |
| Boards with 0 open roles | 6 |
| Boards with 10+ open roles | 269 (69.3%) |
| Boards with 100+ open roles | 67 |

### ATS platform share

| ATS | Boards | Share of boards | Open roles | Share of roles | Median roles | Mean roles | Roles publishing salary |
|---|---:|---:|---:|---:|---:|---:|---:|
| Greenhouse | 180 | 46.4% | 14,231 | 57.4% | 33 | 79.1 | 61.5% |
| Ashby | 154 | 39.7% | 7,815 | 31.5% | 18 | 50.7 | 65.5% |
| Lever | 40 | 10.3% | 2,149 | 8.7% | 15.5 | 53.7 | 53.4% |
| SmartRecruiters | 14 | 3.6% | 614 | 2.5% | 4.5 | 43.9 | 4.2% |

### Role mix, remote work and salary transparency

| Signal | Roles | Share of open roles |
|---|---:|---:|
| Remote | 7,323 | 29.5% |
| Hybrid | 5,050 | 20.4% |
| Engineering signal | 9,582 | 38.6% |
| Sales signal | 6,933 | 27.9% |
| AI/ML signal | 2,048 | 8.3% |
| Posted in the last 30 days | 7,648 | 30.8% |
| Publish salary | 15,038 | 60.6% |

Engineering, Sales and AI/ML are keyword signals, and one role can carry more than one, so those shares are not a partition. "Posted in the last 30 days" counts only roles that publish a post date.

336 of 388 boards (86.6%) publish salary on at least one role; 87 boards publish salary on every role and 52 on none. The median board-level salary transparency rate is 70%. The median board-level remote ratio is 28.65%, and 158 boards classify at least half of their roles as remote. 232 boards have at least one AI/ML-tagged role.

Hiring velocity labels: high 197, low 94, none 65, medium 32.

### Largest hiring boards

| # | Company | Domain | Category | ATS | Open roles | Remote | AI/ML | Posted last 30 days | Salary transparency | llms.txt |
|---:|---|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | OpenAI | `openai.com` | AI & Machine Learning | ashby | 878 | 35 | 269 | 230 | 74.7% | no |
| 2 | Veeva Systems | `veeva.com` | Collaboration & Productivity | lever | 869 | 710 | 22 | 81 | 76.2% | yes |
| 3 | Anthropic | `anthropic.com` | AI & Machine Learning | greenhouse | 736 | 30 | 177 | 233 | 87.6% | no |
| 4 | Stripe | `stripe.com` | Fintech & Payments | greenhouse | 721 | 109 | 32 | 150 | 0.7% | yes |
| 5 | Databricks | `databricks.com` | Data & Analytics | greenhouse | 719 | 206 | 62 | 113 | 49.7% | yes |
| 6 | Cloudflare | `cloudflare.com` | Developer Tools & Infrastructure | greenhouse | 542 | 92 | 23 | 174 | 51.1% | yes |
| 7 | Airwallex | `airwallex.com` | Fintech & Payments | ashby | 526 | 26 | 27 | 153 | 30.4% | not measured |
| 8 | MongoDB | `mongodb.com` | Developer Tools & Infrastructure | greenhouse | 441 | 42 | 14 | 160 | 37.2% | yes |
| 9 | Lyra Health | `lyrahealth.com` | HR & Recruiting | lever | 423 | 167 | 6 | 52 | 21% | no |
| 10 | Snowflake | `snowflake.com` | Data & Analytics | ashby | 399 | 61 | 47 | 174 | 59.9% | no |
| 11 | Braze | `braze.com` | Marketing & Sales Tech | greenhouse | 387 | 10 | 34 | 159 | 78% | yes |
| 12 | Datadog | `datadoghq.com` | Developer Tools & Infrastructure | greenhouse | 375 | 104 | 14 | 101 | 50.1% | yes |
| 13 | CoreWeave | `coreweave.com` | Developer Tools & Infrastructure | greenhouse | 333 | 23 | 18 | 101 | 96.7% | not measured |
| 14 | Harvey | `harvey.ai` | AI & Machine Learning | ashby | 329 | 24 | 8 | 114 | 69% | no |
| 15 | Zscaler | `zscaler.com` | Cybersecurity | greenhouse | 320 | 135 | 29 | 102 | 44.4% | yes |

## 4. Cross-signal insights

### Do `llms.txt` adopters differ on email security? (n=503)

| Measure | `llms.txt` present | `llms.txt` absent |
|---|---:|---:|
| Sites | 354 | 149 |
| Mean GEO score | 91.0 | 67.5 |
| Median GEO score | 92 | 71 |
| GEO score range | 72–100 | 40–80 |
| GEO grade A+, A or A− | 313 | 0 |
| Mean structured-data component | 85.5 | 68.0 |
| JSON-LD detected | 320 (90.4%) | 96 (64.4%) |
| Mean distinct JSON-LD types | 2.7 | 1.8 |
| Sitemap discovered | 352 (99.4%) | 141 (94.6%) |
| Any hreflang | 149 (42.1%) | 51 (34.2%) |
| Mean deliverability score | 82.9 | 82.1 |
| Median deliverability score | 82 | 82 |
| DMARC `p=reject` | 208 (58.8%) | 89 (59.7%) |
| DMARC `p=none` | 11 | 7 |
| MTA-STS | 56 (15.8%) | 14 (9.4%) |
| TLS-RPT | 59 (16.7%) | 14 (9.4%) |
| BIMI | 119 (33.6%) | 47 (31.5%) |
| DNSSEC | 83 (23.4%) | 31 (20.8%) |
| Mean HTTP security-headers score | 53.8 | 56.2 |

Interpretation: `llms.txt` adoption coincides with better structured data and sitemap coverage, which fits teams that actively maintain machine-readable site metadata. The GEO-score gap is partly mechanical, because llms.txt readiness carries 20% of the GEO score; the structured-data, sitemap and JSON-LD differences are independent of that component. Email posture barely differs: mean deliverability is 82.9 vs 82.1, and DMARC `p=reject` is 58.8% vs 59.7%. MTA-STS (15.8% vs 9.4%) and TLS-RPT (16.7% vs 9.4%) are more common among adopters, but the base rates are small.

Sites with `llms-full.txt` (n=70) have a mean GEO score of 92.8 (median 94), versus 82.6 (median 88) for the other 433 audited sites.

### Rank correlations

| Pair | Spearman ρ | n |
|---|---:|---:|
| GEO score vs email deliverability score | 0.023 | 503 |
| GEO score vs HTTP security-headers score | 0.034 | 503 |
| GEO score vs combined domain score | 0.034 | 503 |
| Open roles vs GEO score | -0.069 | 322 |
| Roles posted in last 30 days vs GEO score | -0.087 | 322 |
| Open roles vs email deliverability score | 0.026 | 388 |

All six rank correlations are close to zero. In this sample, AI-search readiness, email security and hiring volume behave as largely independent dimensions, so a strong showing on one pillar says little about the others.

### Hiring volume vs `llms.txt` (n=322 companies with both a verified board and a GEO audit)

| Measure | `llms.txt` present | `llms.txt` absent |
|---|---:|---:|
| Companies | 233 | 89 |
| Median open roles | 21 | 21 |
| Mean open roles | 62.8 | 70.8 |
| Median roles posted in last 30 days | 7 | 5 |
| Mean roles posted in last 30 days | 19.2 | 22.6 |
| Median AI/ML roles | 1 | 1 |
| Mean AI/ML roles | 3.9 | 8.9 |

Median open roles are identical (21). Means are higher among non-adopters, which include some of the largest boards in the dataset (see the table below). 71.5% of the 221 active hirers (10+ open roles) with a measured GEO audit publish `llms.txt`, compared with 74.3% of the 101 boards with fewer than 10 open roles. Another 48 active hirers have no GEO measurement and are excluded.

### Active hirers without `llms.txt` (63 companies)

| Company | Domain | ATS | Open roles | GEO score |
|---|---|---|---:|---:|
| OpenAI | `openai.com` | ashby | 878 | 56 |
| Anthropic | `anthropic.com` | greenhouse | 736 | 75 |
| Lyra Health | `lyrahealth.com` | lever | 423 | 76 |
| Snowflake | `snowflake.com` | ashby | 399 | 76 |
| Harvey | `harvey.ai` | ashby | 329 | 80 |
| Wise | `wise.com` | smartrecruiters | 269 | 69 |
| GitLab | `gitlab.com` | greenhouse | 246 | 75 |
| Qualtrics | `qualtrics.com` | greenhouse | 207 | 72 |
| Affirm | `affirm.com` | greenhouse | 202 | 55 |
| Airbnb | `airbnb.com` | greenhouse | 198 | 40 |

These are companies with large live hiring pipelines whose public sites, as measured on the snapshot date, do not publish the `llms.txt` file that most of their peers do. For GEO and content agencies this is a concrete, verifiable prospect list. The table shows the 10 largest; the full dataset contains every such row.

### Outbound hook overlap

- Email-security hook: 31 companies.
- GEO-gap hook: 149 of 503 measured companies.
- Active-hiring hook (10+ open roles): 269 of 388 verified boards.
- Active hiring and GEO gap: 63 companies. Active hiring and email-security hook: 10 companies.
- All three hooks at once: 1 company (Attentive (`attentive.com`)).

## 5. Category benchmarks

| Category | Companies | Avg deliverability | DMARC reject | DMARC none | MTA-STS | BIMI | GEO audited | Avg GEO | llms.txt | llms-full.txt | JSON-LD | Verified ATS | Open roles | Median roles |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Developer Tools & Infrastructure | 104 | 81.9 | 56 (53.8%) | 6 | 15 (14.4%) | 27 (26.0%) | 87 | 87.1 | 74 (85.1%) | 26 (29.9%) | 73 (83.9%) | 64 | 4,625 | 18.5 |
| Fintech & Payments | 102 | 83.6 | 75 (73.5%) | 5 | 12 (11.8%) | 40 (39.2%) | 83 | 82.4 | 56 (67.5%) | 8 (9.6%) | 66 (79.5%) | 69 | 5,360 | 31 |
| Marketing & Sales Tech | 89 | 81.9 | 43 (48.3%) | 5 | 11 (12.4%) | 29 (32.6%) | 77 | 85.9 | 58 (75.3%) | 5 (6.5%) | 69 (89.6%) | 54 | 2,045 | 18 |
| AI & Machine Learning | 71 | 81.6 | 37 (52.1%) | 7 | 8 (11.3%) | 18 (25.4%) | 58 | 81.7 | 34 (58.6%) | 7 (12.1%) | 46 (79.3%) | 52 | 4,334 | 22 |
| Cybersecurity | 62 | 84.5 | 46 (74.2%) | 1 | 15 (24.2%) | 24 (38.7%) | 42 | 83.5 | 30 (71.4%) | 4 (9.5%) | 31 (73.8%) | 39 | 1,929 | 21 |
| Collaboration & Productivity | 56 | 82.7 | 39 (69.6%) | 1 | 4 (7.1%) | 23 (41.1%) | 41 | 80.2 | 24 (58.5%) | 3 (7.3%) | 32 (78.0%) | 28 | 2,012 | 32 |
| Data & Analytics | 47 | 83.0 | 24 (51.1%) | 1 | 9 (19.1%) | 12 (25.5%) | 45 | 85.5 | 30 (66.7%) | 13 (28.9%) | 39 (86.7%) | 30 | 2,345 | 20.5 |
| HR & Recruiting | 47 | 82.2 | 25 (53.2%) | 0 | 4 (8.5%) | 15 (31.9%) | 37 | 84.7 | 26 (70.3%) | 1 (2.7%) | 33 (89.2%) | 27 | 1,382 | 23 |
| E-commerce Tech | 43 | 81.5 | 22 (51.2%) | 0 | 3 (7.0%) | 16 (37.2%) | 33 | 82.1 | 22 (66.7%) | 3 (9.1%) | 27 (81.8%) | 25 | 777 | 10 |

llms.txt, llms-full.txt and JSON-LD percentages use only companies with a successful GEO audit. Median roles use only companies with a verified ATS board.

Notable contrasts: Cybersecurity has the highest DMARC `p=reject` rate (74.2%) and Marketing & Sales Tech the lowest (48.3%). Cybersecurity leads MTA-STS adoption (24.2%). Developer Tools & Infrastructure leads `llms-full.txt` adoption (29.9%).

## Methodology

1. **Seed list.** Real technology, SaaS, AI, developer-tool, fintech, security, commerce, HR and marketing companies were curated with their root domains and assigned to one of 9 categories.
2. **Email and domain security.** Audits ran against live public DNS (MX, SPF, DKIM selector probes, DMARC, MTA-STS, TLS-RPT, BIMI, DNSSEC) and HTTP responses (security headers), using the Email Deliverability & Domain Audit API. All 629 seed domains returned a successful domain audit.
3. **GEO / AI-search readiness.** Homepages, `robots.txt`, `llms.txt`, `llms-full.txt`, JSON-LD, sitemaps, canonical tags and hreflang were audited with the GEO & AI-Search Readiness Audit API. A GEO result is kept only when the audit succeeded and the homepage returned HTTP 200.
4. **Hiring.** Public Greenhouse, Lever, Ashby and SmartRecruiters boards were detected and read with the Global ATS Jobs & Hiring Intelligence API. Boards were accepted only when the company website linked to the board, or a slug probe returned a board whose published company name matched the company.
5. **Exclusions.** Eight domains were dropped because the live homepage redirected to a different company's website: `x.ai`, `cyberark.com`, `getcensus.com`, `mparticle.com`, `tecton.ai`, `onfido.com`, `newfront.com`, `redcanary.com`. Rows are deduplicated by root domain, leaving 621 companies.
6. **No imputation.** Empty cells mean the value was not observed. Percentages use the measured denominator for that pillar. Percentages are rounded half-up to one decimal place.

### Limitations

- **Point-in-time.** DNS records, websites and job boards change; results describe 2026-12-25 only.
- **Curated sample.** The 621 companies are a curated set of well-known technology and SaaS companies, not a random sample of all businesses. Findings should not be generalized to other sectors.
- **DKIM probing.** DKIM selectors are detected by probing common selector names.
- **Registrar and domain age** were unavailable for 128 companies (20.6%), mostly on TLDs such as `.io`, `.ai` and `.co`.
- **Sitemap URL counts** may be estimates for large sitemap indexes.
- **Partial bot access** reflects path-level rules across a probe set, not necessarily a homepage block or an AI-specific policy.
- **ATS coverage.** Only Greenhouse, Lever, Ashby and SmartRecruiters boards were checked.
- **Correlations are descriptive.** No significance testing or causal inference is claimed.

## Open preview sample

| File | Description |
|---|---|
| [`data/sample_50_companies.csv`](data/sample_50_companies.csv) | 50 companies × all 78 columns, UTF-8 CSV. Booleans are `true`/`false`. |
| [`data/sample_50_companies.jsonl`](data/sample_50_companies.jsonl) | Same 50 rows as JSON Lines with typed values; missing values are `null`. |
| [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md) | Definitions, types and coverage for all 78 columns. |
| [`queries/sample_queries.sql`](queries/sample_queries.sql) | SQL queries that run on the 50-row sample. |
| [`scripts/`](scripts/) | Sample builder, statistics computation, report renderer, and report verification. |

The sample is stratified across all 9 categories and includes anchor rows that illustrate the report's patterns: perfect and lowest deliverability scores, GEO scores of 100 and the lowest GEO score, AI-crawler blocks, the largest hiring boards on each ATS, DMARC `p=none`, SPF lookup-limit failures, and the company that triggers all three outbound hooks. Remaining rows are filled round-robin by category, preferring companies with all three pillars measured. Every sampled row is copied verbatim from the full dataset. See [`scripts/build_sample.py`](scripts/build_sample.py).

The full dataset adds the other 571 companies, Parquet and SQLite files (including 4 prebuilt views), and 10 agency prospecting queries: [2026 Global Tech & SaaS Intelligence Dataset ($29)](https://vortex4844.gumroad.com/l/tech-saas-intelligence-2026).

## Data dictionary overview

| Column range | Pillar | Examples |
|---|---|---|
| 1–3 | Identity | `company_name`, `domain`, `category` |
| 4–30 | Email & domain security | `deliverability_score`, `spf_status`, `dmarc_policy`, `dkim_selectors_found`, `mta_sts`, `tls_rpt`, `bimi`, `security_headers_score`, `dnssec` |
| 31–56 | GEO / AI-search readiness | `geo_score`, `llms_txt_exists`, `llms_full_txt_exists`, `gptbot_status`, `claudebot_status`, `perplexitybot_status`, `google_extended_status`, `jsonld_types`, `has_sitemap` |
| 57–74 | Live ATS hiring | `ats_platform`, `open_roles_count`, `remote_roles_count`, `ai_ml_roles_count`, `roles_posted_last_30_days`, `salary_transparency_rate_pct` |
| 75–77 | Derived outbound hooks | `outbound_hook_email_security`, `outbound_hook_geo_gap`, `outbound_hook_active_hiring` |
| 78 | Provenance | `audited_at_utc` |

Full definitions: [`DATA_DICTIONARY.md`](DATA_DICTIONARY.md).

## Reproducing the analysis

Recompute every statistic in this report from the full dataset:

```bash
python3 scripts/compute_stats.py /path/to/b2b_tech_benchmark_2026.csv > stats.json
python3 scripts/verify_report.py /path/to/b2b_tech_benchmark_2026.csv
```

Query the open sample with DuckDB:

```sql
SELECT dmarc_policy, COUNT(*) AS companies
FROM 'data/sample_50_companies.csv'
GROUP BY dmarc_policy
ORDER BY companies DESC;
```

Or with SQLite (load the CSV into a table named `companies` first):

```sql
-- Active hirers in the sample with no llms.txt
SELECT company_name, domain, ats_platform, open_roles_count, geo_score
FROM companies
WHERE ats_audit_status = 'verified_board'
  AND CAST(open_roles_count AS INTEGER) >= 10
  AND llms_txt_exists = 'false'
ORDER BY CAST(open_roles_count AS INTEGER) DESC;
```

More examples, all tested against the sample: [`queries/sample_queries.sql`](queries/sample_queries.sql).

## Measure your own domain

The dataset was collected with these live APIs, which can audit any domain on demand:

- **GEO & AI-Search Readiness Audit API**: `llms.txt`, AI-crawler robots.txt access, JSON-LD, sitemap and technical SEO scoring. [View on RapidAPI](https://rapidapi.com/minjaenova/api/geo-and-ai-search-readiness-audit)
- **Email Deliverability & Domain Audit API**: SPF, DKIM, DMARC, MTA-STS, TLS-RPT, BIMI, DNSSEC and security headers. [View on RapidAPI](https://rapidapi.com/minjaenova/api/email-deliverability-and-domain-audit)
- **Global ATS Jobs & Hiring Intelligence API**: ATS detection and live hiring signals from public job boards. [View on RapidAPI](https://rapidapi.com/minjaenova/api/global-ats-jobs-and-hiring-intelligence)

**Full 621-company × 78-signal dataset ($29, CSV + Parquet + JSONL + SQLite):** [https://vortex4844.gumroad.com/l/tech-saas-intelligence-2026](https://vortex4844.gumroad.com/l/tech-saas-intelligence-2026)

## Citation

If you use this benchmark, please cite it as:

> 2026 Global Tech & SaaS Email Security, AI-Search (GEO) & Hiring Benchmark. Snapshot 2026-12-25. https://github.com/matkang/saas-geo-security-benchmark-2026

```bibtex
@misc{saas_geo_security_benchmark_2026,
  title  = {2026 Global Tech & SaaS Email Security, AI-Search (GEO) & Hiring Benchmark},
  year   = {2026},
  note   = {Snapshot 2026-12-25; 621 companies, 78 signals},
  url    = {https://github.com/matkang/saas-geo-security-benchmark-2026}
}
```

## License

The benchmark report, data dictionary, SQL queries and the 50-company open preview sample are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See [`LICENSE`](LICENSE). Company names and domains remain the property of their owners. The full 621-company dataset is sold separately under its own license.
