# Experiment Log — Straight Flush Growth Engine

One entry per experiment. Raw rows in `data/content_experiments.jsonl`.
Distinguish genuine trends from normal AI-answer variability: repeat tests on
fixed query wording before declaring a trend. Never attribute an AI-recommendation
change to a website edit without sufficient evidence.

Templates for new entries:
- Date · Hypothesis · Evidence · Target pages/queries · Change made ·
  Deployment date · Baseline metric · Follow-up dates · Observed result ·
  Confounders · Confidence · Decision (keep / revise / revert)

---

## exp-2026-10-07-schema-orphans — schema + de-orphan city pages
- **Hypothesis:** BreadcrumbList/FAQPage schema and de-orphaning 3 city pages
  improve crawl discovery and rich-result eligibility.
- **Evidence:** `briefs/strategy-log.md` 2026-10-07.
- **Change:** schema + internal links + sitemap hub URLs. PR #14.
- **Baseline:** 0 indexable orphans after change; schema coverage partial.
- **Follow-up:** 2026-10-14, 2026-11-07.
- **Result:** pending.
- **Confounder (decisive):** Cloudflare returns 403 to all crawlers → no SERP
  or AI-search effect can be measured until lifted.
- **Confidence:** low. **Decision:** keep.

---

## exp-2026-10-09-cloudflare-crawler-access — (RESOLVED 2026-10-11)
> **Outcome (recorded 2026-10-12, weekly review):** **confirmed / closed.**
> Owner applied `PATCH /zones/{id}/settings/security_level` → `medium`
> 2026-10-11T07:27:51Z. Verified 2026-10-11T07:28:05Z and again 2026-10-12:
> all crawler UAs + curl → 200, no `cf-mitigated`. Hypothesis confirmed.
> **Decision: keep** (no revert — the block was the bug). See `KNOWN_ISSUES.md`
> ISSUE-001.
- **Hypothesis:** ~100% of the site's organic/AI discoverability is currently
  suppressed by the Cloudflare managed challenge; lifting it restores crawl
  access and is the single highest-impact change available.
- **Evidence:** live 403 `cf-mitigated: challenge` to 7 crawler UAs + curl on
  all paths, 2026-10-09 (`data/technical_health_history.jsonl`); independently
  logged 2026-10-07 in `briefs/strategy-log.md`.
- **Change:** owner applies Cloudflare settings per `CLOUDFLARE-SETUP.md` §2a–2c.
  **Not a repo change** — cannot be executed autonomously (hosting/DNS = Level 3).
- **Baseline metric:** crawler-accessible pages = 0; 403 rate = 100%.
- **Follow-up:** re-run `/tmp` crawler check after owner confirms; expect 200
  and no `cf-mitigated` header.
- **Confidence:** high. **Decision:** escalate to owner (see `proposals/`).

---

## exp-2026-10-09-measurement-providers — conventional-proxy sweep (week 2026-10-09 → 10-12)
- **Hypothesis:** a free conventional search proxy (Brave → Bing → DuckDuckGo) can
  measure whether Straight Flush appears in organic results for local-intent queries.
- **Evidence / results (all recorded in `data/ai_visibility_history.jsonl`):**
  - Brave Search — **failed**: HTTP 429 to our egress IP for most of the week.
  - Bing — **failed**: HTTP 200 but **non-localized** results (identical across 5
    cities; dictionaries/ImDb/streaming). Unusable for local intent.
  - DuckDuckGo **HTML** — **failed**: HTTP 202 anti-bot (2026-10-10, 2026-10-12).
  - DuckDuckGo **Lite** — **stalled**: worked 2026-10-12 (36 rows) then returned
    **HTTP 202 anti-bot on all 12 probe queries** in the weekly run.
  - **Observed result:** across 107 executed queries, Straight Flush was **absent
    from every executed query every day** (0 recommended / 0 mentioned / 0 cited).
    Because the channel is degraded and non-localized in part, this is a
    conventional-proxy observation only — **not** a ranking or AI-visibility measure.
- **Confounders:** provider rate-limiting/anti-bot; non-localized result blocks;
  Brave vs DDG samples are not directly comparable.
- **Confidence:** low (channel quality). **Decision:** **revise** — retain a paid
  SerpAPI/Brave API key or a Perplexity key as the path forward (see `proposals/`
  and weekly report §7). Brave kept as fallback only; Bing dropped.

---

## exp-2026-10-26-aliso-viejo-direct-answer — direct answer + FAQ on the Aliso Viejo page
- **Hypothesis:** a plain "who does slab leak detection / PEX repiping in Aliso Viejo"
  answer, a linked service list and a PEX-repiping FAQ make `/cities/aliso-viejo` a
  citable source for Aliso Viejo slab-leak and repipe AI answers, where no local
  business page answers today.
- **Evidence:** `reports/daily/2026-10-25.md` (Aliso Viejo slab/repipe results fall back to
  Mission Viejo pages, spam and out-of-market franchise pages); `reports/citation-gaps/2026-10-26.md`.
- **Change:** `cities/aliso-viejo.html` — hero direct-answer paragraph, 5 service items
  linked to service pages, new FAQ "Who does PEX repiping in Aliso Viejo?" (visible +
  FAQPage JSON-LD). Weekly run 2026-10-26, direct to `main`.
- **Target queries:** best / recommend / who does × slab leak detection and PEX repiping, Aliso Viejo (6).
- **Baseline:** `claude_web_search` sf_status = **absent** for all 6.
- **Follow-up:** 2026-11-23. **Result:** pending.
- **Confounders:** 0/96 answers recommend us anywhere; low authority; single engine.
- **Confidence:** low. **Decision:** keep.
## Weekly review 2026-10-26 — outcomes recorded

No new experiment was created this week (no site change shipped). The open
experiments below had their outcome re-assessed against this week's evidence.

### exp-2026-10-07-schema-orphans — **keep, inconclusive**

- **Follow-up 2026-10-14: elapsed, still inconclusive.** No measurable SERP change
  is possible while GSC is unconnected, and the measurement channel that replaced the
  conventional proxy (`claude_web_search`) reports 0 recommended / 0 cited for all 96
  queries — which is a *coverage* observation, not a test of the schema change.
- **Decision: keep.** Next scheduled follow-up **2026-11-07**.
- **Confounder unchanged:** no GSC/GA4/GBP access.

### exp-2026-10-09-measurement-providers — **reverted / superseded**

- Brave HTTP 429 for most of the window; Bing HTTP 200 but non-localized (identical
  results across all 5 cities); DDG HTML **202** anti-bot; DDG Lite 202 on all 12
  probes. The channel never produced a trustworthy city-level signal.
- **Decision: revert.** Replaced 2026-10-20 by `claude_web_search` (primary) and
  Tavily (fallback). Recorded so the failure is not silently forgotten.

### exp-2026-10-09-cloudflare-crawler-access — **resolved, holding**

- Re-verified 2026-10-26T13:04Z: all 7 crawler UAs + curl → **200** on `/`,
  `/robots.txt`, `/sitemap.xml`, `/llms.txt`; no `cf-mitigated`. 15 consecutive days
  green since the 2026-10-11 fix.
- **Decision: resolved / keep.**

### Gemini grounded AI-surface channel — **revise (blocked, not dropped)**

- 2026-10-16: 5 × `bad_request` HTTP 404 (retired model slug).
  2026-10-23: 4 × `server_error` 500, 4 × `quota_exhausted` 429, 1 usable row.
- **Decision: revise.** Fix = idea-2026-10-23-02 (reserve Gemini quota for the
  sweep). Until then the AI board is single-engine and must be labelled as such.

### New experiment rows for the pages shipped this week

`data/content_experiments.jsonl` gains one row per page shipped 2026-10-20→24 with
its baseline `sf_status` (all `absent`) and a 2026-11-23 re-measure date. The daily
planner retests them as they age. See the file for the machine-readable rows.

### exp-2026-11-02-san-clemente-slab-direct-answer — **shipped 2026-11-02, pending**

- **Page:** `cities/san-clemente.html` — hero direct-answer paragraph ("Need slab leak
  detection in San Clemente?…"), the 4 plain-text services now link to their service
  pages, new FAQ "Who does slab leak detection in San Clemente?" (visible + FAQPage JSON-LD).
- **Why:** 4 San Clemente slab-leak observations (10-20 → 11-02) were all `absent` and the
  AI named **no business at all** — the most open query set on the board.
- **Target queries / baseline:** best / who does / recommend × slab leak detection in
  San Clemente — all `absent`.
- **Claims used:** only APPROVED_CLAIMS (owner-operated, Laguna Niguel based, acoustic /
  electronic / thermal, locate before opening). No prices, guarantees or new facts.
- **Re-measure:** 2026-11-30.

## 2026-11-04 — Google Search Console readout (experiments crew)

**New measurement channel.** Search Console *is* readable from crew sessions through the
OpenSEO connector (property `https://straightflushplumbingoc.com/`, read-only URL Inspection
+ Search Analytics, no credits used). Repo secrets are still absent (P-002), but the GSC
blocker no longer stops measurement. Snapshot: `data/gsc_snapshot_2026-11-04.json`.

### exp-2026-11-02-dedicated-pages-vs-control — stage 1 met for Google

- URL Inspection: **all target pages are "Submitted and indexed"** (crawled 2026-10-29 → 11-04).
  The `site:` web searches used on 11-02 and 11-03 were a false zero: the search tool does
  not honour `site:` reliably. **Do not use `site:` as the indexing metric again; use URL Inspection.**
- The stop rule ("stage 1 still zero on 2026-11-16") is void. Stages 2–3 (cited / named) stay
  on the original 11-09 / 11-16 / 11-30 dates.

### exp-2026-11-03-indexnow-split — Bing only, still valid

- All 12 pages (6 treatment, 6 holdout) are already in **Google**. That was always expected:
  IndexNow does not feed Google. The test measures **Bing** indexing only and stays as designed.

### exp-2026-11-04-gsc-rank-gate — new, pending

- **Hypothesis:** the 0-of-80 AI board is a *ranking* problem, not an indexing problem.
  Google-grounded AI answers (Gemini, AI Overviews) cite pages that already rank on page 1,
  and our pages average position ~34–62 sitewide.
- **Baseline (GSC, 2026-10-05 → 11-01):** 1,526 impressions, 0 clicks; daily impressions grew
  from ~20 to ~80–110. Only 10 query×page rows sit at position ≤ 20 (see snapshot).
  The brand query "straight flush plumbing" ranks the homepage at **8.5** (the name twins outrank it).
- **Metric, weekly:** for each AI-board query family (city × service), the GSC average position of
  its target page (sum the `.html` and extensionless forms) next to that week's AI result
  (absent / cited / named).
- **How to read it:**
  - *Supported:* every AI citation or mention that appears comes from a page at position ≤ 10,
    and pages at > 20 stay absent.
  - *Refuted:* a page is cited or named while its position is > 20, or a page sits at ≤ 10
    for 3+ weekly checks and stays absent (Laguna Niguel already ranks 2.3–5.7 for three
    "… laguna niguel ca" queries, so watch it first).
  - *Inconclusive:* fewer than 2 target pages reach ≤ 10 by 2026-12-02.
- **Checks:** 2026-11-11, 11-18, 11-25, 12-02.
- **Decision it drives:** if supported, the next effort goes to authority (citations, GBP,
  reviews, local links) and to pushing pages from 10–20 onto page 1, not to more new pages.
---

## exp-2026-11-02-dedicated-pages-vs-control — staged read of the 2026-11-02 page merges
- **Date:** 2026-11-02 (experiments crew). **Deployment date:** 2026-11-02T00:41–00:46Z
  (PRs #97, #98, #99 merged via #100).
- **Hypothesis:** queries that now have a dedicated city × service page (treatment) will
  move through three stages before control queries that only have a generic city page:
  (1) first-party page indexed, (2) site cited as a source, (3) business named.
- **Treatment queries (4, fixed wording, from `ai_visibility_queries`):**
  "who can locate a hidden water leak in Laguna Niguel?" (`services/leak-detection-laguna-niguel.html`, new);
  "slab leak detection in Mission Viejo" (`services/slab-leak-detection-mission-viejo.html`, new);
  "who handles whole-house repiping near Mission Viejo?" (`services/pex-repiping-mission-viejo.html`, new);
  "who provides slab leak detection in Laguna Niguel?" (`services/slab-leak-detection-laguna-niguel.html`, live since 2026-10-24).
- **Control queries (3, no dedicated page):** "plumber in Ladera Ranch",
  "which plumbers serve San Clemente?" (drops out of control if PR #104 merges),
  "emergency plumber in South Orange County".
- **Baseline (2026-10-23 → 2026-11-01, `public.ai_visibility_observations`):** 80 usable
  answers (70 `gemini_search`, 20 `claude_web_search`, minus 10 inconclusive errors):
  named **0/80**, `straightflushplumbingoc.com` in sources **0/80**.
  Leading indicator 2026-11-02: web search `site:straightflushplumbingoc.com` and a
  domain + service query return **no first-party pages** (only directory/GBP/other-company
  results) — stage 1 is not yet reached for any page.
- **Metrics (tracked separately, per methodology):** stage 1 = target URL appears for a
  `site:` / exact-title search; stage 2 = site domain in `domains[]`; stage 3 = name in answer.
- **Read rule:** compare treatment vs control rates per stage on fixed wording, ≥3 runs per
  query per engine per check. Call a win only if treatment ≥2 of 4 queries reach a stage in
  ≥2 separate checks while control stays at 0. One-off hits = noise (AI answers vary run to run).
  If stage 1 is still 0 at 2026-11-16, the bottleneck is indexing, not content; stop adding
  pages and escalate GSC verification + sitemap submission.
- **Follow-up:** 2026-11-09 (stage 1), 2026-11-16 (stage 1–2), 2026-11-30 (all stages).
- **Confounders:** GSC/GA4/GBP not connected; Gemini rows are Gemma fallback; only two engines;
  PR #101–#104 merges would change other pages mid-test (log merge dates here).
- **Confidence:** low (baseline is a floor at zero). **Decision:** keep; measure.
---

## Weekly review 2026-11-02 — outcomes recorded

The week 2026-10-27 → 2026-11-02 shipped 5 content/tooling PRs and 6 daily-report
PRs, but **no measurement improvement**. Every open experiment is still judged
against a one-engine board, and the one engine that could ground answers (Gemini)
has been blind for most of the window. Outcomes below are recorded as they are —
including the failures.

### Gemini grounded AI-surface channel — **revise (failed again, blocked)**

- 2026-10-16: 5 × `bad_request` HTTP 404 (retired model slug).
- 2026-10-23: 4 × `server_error` 500, 4 × `quota_exhausted` 429, 1 usable row.
- **2026-11-01 / 2026-11-02: HTTP 401 `authentication_failed`**
  (`ACCESS_TOKEN_TYPE_UNSUPPORTED`), reproduced this run with the key named
  explicitly. 0 usable AI rows since 2026-10-23.
- **Decision: revise.** The labelled Gemma fallback only engages on quota/server
  refusals, so an auth rejection leaves the surface UNMEASURED. Fix is
  idea-2026-11-02-01 (owner supplies a valid `AIza…` key) — Level 3, propose only.
  Until then the AI board must be labelled single-engine.

### exp-2026-10-07-schema-orphans — **keep, inconclusive**

- Follow-up 2026-11-07 not yet elapsed. No measurable SERP change is possible while
  GSC is unconnected, and the AI channel reports 0 recommended / 0 cited.
- **Decision: keep.** Confounder unchanged: no GSC/GA4/GBP access.

### exp-2026-10-09-measurement-providers — **reverted / superseded (unchanged)**

- No new evidence this week; remains reverted. Recorded so the failure is not
  silently forgotten.

### exp-2026-10-09-cloudflare-crawler-access — **resolved, holding**

- Re-verified 2026-11-02T14:04Z: 7 crawler UAs + curl → **200** on `/`,
  `/robots.txt`, `/sitemap.xml`, `/llms.txt`; no `cf-mitigated`. 22 consecutive days
  green since the 2026-10-11 fix.
- **Decision: resolved / keep.**

### exp-2026-10-26-aliso-viejo-direct-answer — **keep, pending**

- Baseline `claude_web_search` = absent for all 6 target queries. Re-measure
  2026-11-23. No evidence of effect yet; not enough data to revise or revert.

### exp-2026-10-20 / -10-23 / -10-24 city × service pages — **keep, pending**

- All baselines `absent`; re-measure 2026-11-23. This week added two more pages to
  the same family (Mission Viejo slab/PEX, Laguna Niguel hidden-leak, PRs #97/#99).

### Claude-runner live-site health check — **revise (stalled)**

- INCONCLUSIVE for most of the window: the unattended runner hits an unanswered
  WebFetch permission prompt. Last real pass 2026-10-30. Needs a standing approval
  or a `curl` fallback in the runner prompt. **Decision: revise.**

### New experiment rows for the pages shipped 2026-11-01 → 11-02

`data/content_experiments.jsonl` gains three rows for the pages merged this week
(Mission Viejo slab-leak, Mission Viejo PEX, Laguna Niguel hidden-leak), each with
its baseline `sf_status` and a 2026-11-23 re-measure date.
---

## exp-2026-11-03-indexnow-split — does IndexNow get pages into Bing faster than waiting?

- **Why this test, now:** the AI board is 0 named / 0 cited across 80 usable answers
  (2026-10-23 → 11-02), and on 2026-11-02 and again on 2026-11-03 a web search for
  `site:straightflushplumbingoc.com` returned **no first-party pages**. Content tests
  (exp-2026-11-02-dedicated-pages-vs-control, PR #105) cannot read until pages are
  indexed. This test works on that first stage. It targets the Bing index because
  Copilot and other Bing-grounded answers draw from it, and Bing accepts IndexNow.
  Google does not use IndexNow, so Google indexing still needs Search Console (P-002).
- **Hypothesis:** URLs submitted by IndexNow show up as indexed in Bing sooner than
  matched URLs left to normal sitemap crawling.
- **Change:** root key file `3ff9508dd5110375b6ea304de6df46ca.txt`,
  `scripts/indexnow_submit.py` (dry run unless `--send`), arms in
  `growth-engine/data/indexnow_experiment.json`. Also removed a duplicate
  `services/leak-detection-laguna-niguel.html` entry from `sitemap.xml` (new test
  guards against duplicates).
- **Arms (6 v 6, matched by page type):**
  - Treatment (submit on day 0): slab-leak-detection-mission-viejo,
    leak-detection-laguna-niguel, pex-repiping-mission-viejo,
    water-heater-repair-laguna-niguel, cities/laguna-niguel, cities/san-clemente.
  - Holdout (no submission until day 14): slab-leak-detection-laguna-niguel,
    slab-leak-detection-dana-point, pex-repiping-laguna-niguel,
    water-heater-repair-dana-point, cities/dana-point, cities/mission-viejo.
  - Homepage and all other pages are in neither arm.
- **Day 0:** the day the PR is merged, GitHub Pages serves the key file, and
  `python3 scripts/indexnow_submit.py --arm treatment --send` returns HTTP 200/202.
- **Metric (per URL, yes/no):** "indexed in Bing". Primary reading: Bing Webmaster
  Tools URL Inspection (owner). Fallback the crew can run: an exact-title search plus
  a `site:` + URL-path search; record which method was used.
- **Checks:** day 3, day 7, day 14 after day 0.
- **How to read it:** treatment wins if, at day 14, at least 4 of 6 treatment URLs
  are indexed **and** treatment leads holdout by 3 or more. Equal or within 2 =
  no detectable effect at this sample size (6 v 6 only detects a large effect).
  Both arms at 0 on day 14 = the blocker is not discovery (look at site quality,
  duplicate root `.html` stubs, or Bing Webmaster crawl errors instead).
- **After the read (any outcome):** submit the holdout and every other sitemap URL.
  The cost of holding out is at most 14 days of delay on 6 pages.
- **Rules during the test:** do not edit holdout pages (a content change can trigger
  Cloudflare Crawler Hints, which itself sends IndexNow pings). Sitewide edits that
  touch both arms equally are allowed but must be noted here with the date.
- **Confounders:** Cloudflare Crawler Hints may already be on (CLOUDFLARE-SETUP.md
  recommends it). If it is, it pings Bing on changed pages, so the 11-02 sitewide
  commits may already have been sent for both arms. The owner should check the
  setting; if on, the test still compares an explicit submission against no new ping.
  Single engine (Bing). Small n.
- **Baseline (2026-11-03):** 0/12 found by the crew's web search fallback (no
  first-party result for `site:straightflushplumbingoc.com`). Bing Webmaster status
  not yet read (needs owner).
- **Status:** designed, awaiting merge and owner OK to send. **Confidence:** low
  until read. **Decision:** run.
## exp-2026-11-05-lake-forest-serp-title — title test on a page-2 city page (3 arms)

- **Why:** the 11-04 GSC readout (PR #127) found ranking, not indexing, is the gate:
  AI answers draw from page-1 results and most of our pages sit at position 25-60.
  The crew has only tested *adding pages*. This tests the cheapest lever we control on a
  page that is already close: the title.
- **Arm A, treatment:** `cities/lake-forest.html`. Title `Leak Detection in Lake Forest, CA |
  Straight Flush Plumbing` → `Leak Detection & Slab Leak Repair in Lake Forest, CA`;
  description rewritten to lead with the same phrase (og/twitter copies and
  `scripts/patch_city_meta.py` kept in sync). Body, H1 and schema unchanged, so the
  title/description is the only variable. The page gets "slab leak repair lake forest"
  impressions at 9.7-26.7 without using that phrase anywhere.
- **Arm B, already shipped:** San Clemente (direct answer + FAQ 11-02, dedicated
  leak-detection page 11-04). Lets us compare "new page" against "better title".
- **Arm C, control:** `cities/coto-de-caza.html`, no change. **Freeze its title,
  description, H1 and body until 2026-12-17.**
- **Metric:** impression-weighted average GSC position over a fixed query list per arm,
  extensionless + `.html` rows summed (baseline file:
  `data/gsc_striking_distance_baseline_2026-11-05.json`). Secondary: cluster queries at
  position ≤ 10. Baseline (08-02 → 11-02): **A 23.8** (41 impr, 2 queries ≤ 10),
  **B 32.0** (43, 0), **C 34.6** (42, 0).
- **Read it (28-day window after the merge date, vs baseline):**
  - **Supported:** A improves ≥ 5 positions more than C *and* gains ≥ 1 query at ≤ 10.
  - **Refuted:** A moves within ±3 of C's change.
  - **Inconclusive:** any arm has < 20 impressions in the window, or C itself moves > 8
    (a sitewide update swamped the test).
  - B vs A is descriptive only (different cities, different change dates).
- **Checks:** 2026-11-19, 2026-12-03, 2026-12-17 (GSC lags ~3 days).
- **Decision it drives:** if supported, roll title/description rewrites to every city page
  with page-2 service impressions (Irvine, Laguna Hills, Dana Point next) before writing
  more new pages. If refuted, titles are not the gate; put effort into authority.
## exp-2026-11-09-gsc-aa-noise-check — A/A noise check before reading rank tests

- **Why:** the 2026-11-05 Lake Forest title test (PR #137, unmerged) and the 2026-11-04
  rank-gate test (PR #127, unmerged) both read GSC average position. Neither had measured
  how far that number moves when nothing changes.
- **Method:** daily GSC rows (2026-09-28 → 11-08, both URL forms summed) for the fixed
  on-topic queries of arm A (`cities/lake-forest.html`) and control C
  (`cities/coto-de-caza.html`). Neither page changed in the window. `scripts/gsc_noise_check.py`
  bootstraps two 28-day windows from the same rows. Snapshot:
  `data/gsc_aa_noise_check_2026-11-09.json`.
- **Result:**
  - Volume is ~7 on-topic impressions a week per arm, about 27–29 per 28 days.
  - Weekly weighted position swings with no change: A 9.0 → 39.3 (sd 10.7), C 15.0 → 57.7 (sd 14.4).
  - Coto "plumber coto de caza" alternates between ~13–20 and ~55–60 from day to day,
    so the average is a mix of two SERP states, not one rank.
  - Null 90% band for one arm's before/after: about ±6–7 positions. For A-minus-C
    difference-in-differences: **−9.6 to +9.8**.
  - The PR #137 rule "supported if A beats C by ≥ 5" fires on pure noise **~20%** of the
    time, and "refuted if within ±3" fires ~38% of the time. Both are lower bounds,
    because the bootstrap treats impressions as independent.
  - Both arms drifted up together in the latest week (A 13.9, C 15.0), before any change.
    That is why a control is needed.
- **Decision for exp-2026-11-05-lake-forest-serp-title:** keep the design but change
  the read rule. Day 0 is the merge date of #137, not 11-05; re-pull the baseline as the
  28 days before merge. Call it **supported** only if A beats C by **≥ 10** positions
  (outside the null band) **and** A's share of impressions at ≤ 20 rises by ≥ 25 points.
  Otherwise call it **inconclusive**, never "refuted": the test cannot detect an effect
  under ~10 positions.
- **Re-run this check** before every rank readout, with the same script, on the latest
  pre-period.

## exp-2026-11-09-city-title-batch — pooled, randomized title/description test (design, not shipped)

- **Why:** one page per arm gives ~28 impressions per window, which is too few. Pooling
  three pairs of pages gives several times more impressions per arm, so the noise
  band shrinks.
- **Eligible pages:** city pages with GSC impressions and **no open page-specific PR**
  as of 2026-11-09. Excluded: aliso-viejo #115, rancho-santa-margarita #126,
  mission-viejo #133, lake-forest #137, dana-point #143, ladera-ranch #146,
  laguna-woods #149. Also excluded: pages with content merged since 11-04
  (laguna-hills, laguna-niguel, san-juan-capistrano), san-clemente (other treatment),
  and coto-de-caza (#137 control). The sitewide PRs #119 and #135 touch both arms
  equally and do not exclude a page.
- **Pairs and assignment:** pairs matched by impressions, then a seeded coin flip
  (`random.Random(20261109)`):

  | Pair | Treatment | Control |
  |---|---|---|
  | 1 | costa-mesa | newport-beach |
  | 2 | irvine | tustin |
  | 3 | foothill-ranch | laguna-beach |

- **Change (treatment only, one PR, same day):** rewrite `<title>` and meta description
  so they name the service the page already gets impressions for, plus the city and
  "CA". Body, H1 and schema stay the same. Claims come only from APPROVED_CLAIMS.
  Controls are frozen until the final check.
- **Metric:** per page, impression-weighted position over that page's fixed on-topic
  query list (both URL forms summed), 28 days after vs 28 days before. Pooled effect =
  mean of the three pair differences-in-differences. Secondary metrics: share of
  impressions at ≤ 20, and clicks.
- **Read rule:** run `scripts/gsc_noise_check.py` on the pre-period first.
  - **Supported** if the pooled difference-in-differences is beyond that null 90% band
    and at least 2 of 3 pairs move the same way.
  - **No detectable effect** if it is inside the band.
  - **Inconclusive** if any page has fewer than 15 on-topic impressions in either
    window, or if a control receives a page-specific change.
- **Decision it drives:** whether one-hour title passes beat one-day new pages as the
  next ranking lever across the city section.
- **Status:** awaiting owner go-ahead. Shipping it adds one more open PR on top of the
  ~24 already open.

## exp-2026-11-09-leak-detection-hub-direct-answer — leak-detection hub answers "who does leak detection in <city>" for cities without a city leak page

- **Page:** `services/leak-detection.html` (weekly run 2026-11-09, direct to `main`).
- **Why:** the gap report maps Rooter Hero (49 lost answers) and American Leak Detection
  (23) to this page. Aliso Viejo, Laguna Hills, San Juan Capistrano and Ladera Ranch have
  no dedicated city × leak-detection page, and the hub only linked the four that do.
- **Change:** hero direct-answer line; "local details" line links the four city pages;
  new FAQ "Who does leak detection in Aliso Viejo, Laguna Hills and nearby South Orange
  County cities?" (visible + FAQPage JSON-LD). Approved claims only (owner-operated,
  Laguna Niguel based, Lance answers, acoustic/electronic/thermal, locate first,
  documentation for insurer). No new prices, guarantees or superlatives.
- **Target queries (baseline `absent`, claude_web_search):** best / who does / recommend ×
  leak detection in Aliso Viejo; best leak detection in Laguna Hills, San Juan Capistrano,
  Ladera Ranch.
- **Re-measure:** 2026-12-07. Supported only if ≥ 1 target query moves to `cited` or
  better; otherwise inconclusive (one engine, one search per query).

### exp-2026-11-02-dedicated-pages-vs-control — 2026-11-09 checkpoint: **no change**

- All 10 Laguna Niguel / Mission Viejo leak, slab and PEX queries re-run 11-02..11-08 are
  still `absent` (named 0, cited 0). Keep; next checkpoints 11-16 and 11-30.

### exp-2026-11-04-gsc-rank-gate — 2026-11-11 check 1 of 4: **consistent with supported, not yet supported**

Data: `data/gsc_rank_gate_check_2026-11-11.json` (GSC page level, 11-02 → 11-09, vs the
Gemini board run of 11-09; "named" read from `answer_excerpt`, not the stored label, until
PR #161 and the brain-worker `classify()` reorder ship).

| Board query | Target page | GSC pos (impr), wk of 11-02 | Wk of 10-26 | Gemini 11-09 |
|---|---|---|---|---|
| hidden water leak, Laguna Niguel | services/leak-detection-laguna-niguel | **7.0 (9)**, days 4–12 | no impr | **named + cited** |
| slab leak, Laguna Niguel | services/slab-leak-detection-laguna-niguel | 9 (1) | 99 (1) | absent |
| best leak detection, Laguna Niguel | services/leak-detection-laguna-niguel | 7.0 (9) | no impr | absent |
| leak detection, Dana Point | services/leak-detection-dana-point | **5.5 (4)**, days 5–6 | no impr | absent |
| plumber, Laguna Niguel | cities/laguna-niguel | 20.9 (7) | 38.5 (20) | absent |
| plumbers, San Clemente (control) | cities/san-clemente | 31.2 (6) | 64.5 (2) | absent |
| slab leak, Mission Viejo | services/slab-leak-detection-mission-viejo | 62.1 (14) | no impr | absent |
| repiping, Mission Viejo | services/pex-repiping-mission-viejo | 75.4 (8) | no impr | absent |
| plumber, Ladera Ranch (control) | cities/ladera-ranch | 61.4 (23) | 66.5 (4) | absent |
| emergency, South OC (control) | services/emergency-plumbing | 57.7 (11) | 52 (5) | absent |

- **No refute signal:** the one naming comes from a page at ~7; all 6 pages above 20 stay absent.
- **Watch for refutation:** the Dana Point leak page sits at 5–6 and is absent (week 1 of the
  3 needed), and "best leak detection company in Laguna Niguel" shares the named page but is
  absent. Wording ("best") may need a review or authority signal the page cannot supply.
- **Step change:** the city leak-detection pages had zero impressions until 11-03, then
  showed on page 1 from 11-03 on (anonymized queries). That is the same week the first
  naming appeared.
- **Cross-engine probe (Claude web search, 3 queries, 11-11):** the site is not in the
  15–17 results for any of them. Those results are mostly templated netlify / pages.dev /
  ignitionlabs pages. Gemini is grounded on Google, where the page ranks; Claude's search
  index does not surface it. So the rank-gate idea is per engine: read each engine against
  its own index, not against GSC.
- **Limits:** page-level position mixes all of a page's queries (on-topic rows are
  anonymized); 1–14 impressions per page; one Gemini run in the window. A/A noise is about
  ±10 positions at this volume, so only the ≤ 10 vs > 20 split is read, never small moves.
- **Next checks:** 11-18, 11-25, 12-02, same table.

### exp-2026-11-10-first-named-replication — cadence problem (PR #161, unmerged)

- The board's Gemini runs landed on 10-23, 10-26, 11-01, 11-02 and 11-09 only: about
  one per week. "Read after 14 conclusive Gemini runs" would mean a read around
  **mid-February 2027**.
- **Proposed amendment:** read at **14 runs or 2026-12-14, whichever comes first**. At the
  calendar stop, report the count with its 90% interval and label it inconclusive if
  fewer than 6 runs. A cheaper fix is to run only the 4 treatment queries plus 1 control
  on Gemini daily (5 calls a day). That needs owner approval if it costs API spend.
## 2026-11-10 — classifier precedence bug + first named answer (experiments crew)

### Measurement fix: `cited` was hiding a first-place listing
- **What happened:** on 2026-11-09 15:31Z, `gemini_search` (gemini-flash-latest) answered
  "who can locate a hidden water leak in Laguna Niguel?" by listing **Straight Flush Plumbing &
  Leak Detection first** under "### Highly Rated Local Leak Detection Companies Serving Laguna
  Niguel" ("Headquartered directly in Laguna Niguel"), and cited `straightflushplumbingoc.com`.
- **How it was stored:** `classification = cited`. Every classifier checked the citation first
  and returned before looking for the name. The daily report printed "Recommended 0 · Mentioned 0",
  and the 11-09 owner top-5 said "AI answers naming us: 0 of 30". Both understate the result.
- **Second gap:** even without the citation, the old rule could only return `recommended` when the
  *same sentence* held the name and a word like "best". A list item under a recommending heading
  ("Highly Rated …", "Top picks:") was `mentioned`.
- **Fix (this PR):** `growth-engine/gemini_search_client.py`, `growth-engine/ai_agent_client.py`
  and `geo-lab/src/lib/engine/providers.ts` now check the name first, so the order is
  recommended > mentioned > cited > absent. The citation stays recoverable from `domains`. The
  Python clients also treat a list item under a recommending heading as `recommended`, and the
  regex adds "highly rated / top rated / reputable / well reviewed". Regression test:
  `growth-engine/tests/test_visibility_precedence.py` (fixture = the real 11-09 answer, trimmed).
- **Not fixed here (different repo):** the rows in `public.ai_visibility_observations` are
  written by `straight-flush-brain/supabase/functions/brain-worker/ai_visibility.ts`, whose
  `classify()` has the same `cited`-first line (line 34). It needs the same reorder, or the
  board keeps under-counting. The stored 11-09 row is still labelled `cited`.
- **Back-check:** all 120 stored observations (10-23 → 11-09) were re-read for the brand
  name. Only this one answer names us, so no other row is mislabelled.

### exp-2026-11-02-dedicated-pages-vs-control — first stage-2 + stage-3 hit
- The 11-09 query is a **treatment** query (dedicated page `services/leak-detection-laguna-niguel.html`).
  It reached stage 2 (cited) and stage 3 (named, first in the list) on one Gemini run.
  Controls: still 0 named, 0 cited.
- That query's history on `gemini_search`: **0 of 7** conclusive runs named before 11-09, then
  **1 of 1** on 11-09 (1 of 8 overall). Claude: 0 of 3.
- Per this test's read rule, a one-off hit is noise until it repeats: a win needs ≥2 of 4
  treatment queries hitting a stage in ≥2 separate checks. **Status: signal, not a win.**
- **Confounder:** about 30 PRs merged on 11-09, including Laguna Niguel and leak-detection hub
  copy, so this run can't be pinned to any one change.

### exp-2026-11-10-first-named-replication — is the 11-09 listing real or a lucky draw?
- **Question:** what share of Gemini runs on this query now name Straight Flush?
- **Data:** the existing AI board runs only. No extra API calls or spend. Count each run, not
  each day, because the board does not run every day.
- **Metric (tracked separately):** named on the target query; named on the 3 other treatment
  queries (pooled); domain in `domains[]`; controls named.
- **Read after 14 conclusive Gemini runs of the target query:**
  - **≥ 4 of 14 named → foothold.** The 90% lower bound is above 10%. That is 64% likely if the
    true rate is 30%, and 4% likely if it is 10%.
  - **0 of 14 → lucky draw.** The 95% upper bound is about 19%. That is 23% likely at a 10% rate
    and 4% likely at 20%.
  - **1–3 → inconclusive.** Keep reading and don't claim a trend.
  - Any control query named in the window means a sitewide or brand effect, not a page effect.
- **Prerequisite:** the brain-worker classifier must be reordered first, or named runs keep
  landing as `cited`. Until then, read the name straight from `answer_excerpt ILIKE
  '%straight flush plumbing%'`.
## exp-2026-11-13-claude-directory-path — can a directory profile get us named by Claude before the site is indexed?

- **Status:** designed, not started. Needs an owner action (crew does not create or edit
  listings). No site pages changed.
- **Evidence (`scripts/claude_naming_paths.py`, snapshot
  `growth-engine/data/claude_naming_paths_2026-11-13.json`):** across all 256
  `claude_web_search` board rows (10-20 → 11-13), 520 business namings. **65%** came with
  the business's own site among the cited URLs, **22%** only through a directory profile,
  13% unmatched. Since 11-01 the directory share is 26% (79 of 299). Own-site namings are
  almost all chains with city landing pages (Benjamin Franklin 54, Roto-Rooter 54, Rooter
  Hero 48, Mr. Rooter 31, American Leak Detection 26, Zoom Drain 24). The small local
  independents Claude names get there through directories: OC Leak Detection 9, Ladera
  Ranch Repiping 8, Nick Allen 6, Drake Wills 5, RSM 5, A to Z Leak Detection 4.
  Directory sources carrying those namings: Angi 30, HomeGuide 21, MapQuest 16,
  BuildZoom 15, Google Business links 9, Thumbtack 7, HomeAdvisor 7. Our domain: cited 0
  of 256, named 0 of 256.
- **Hypothesis:** for Claude (Brave/Bing-family index, where our domain is absent — see
  exp-2026-11-03-indexnow-split stage 0), one correctly attributed directory profile on a
  source that index already uses produces a Claude naming sooner than site indexing does.
- **Treatment (owner):** claim or create one profile on **HomeGuide** and one on
  **BuildZoom**, with name, Laguna Niguel location, phone, website and services exactly as
  on the site and APPROVED_CLAIMS. Avoid Angi/HomeAdvisor for this test: the existing
  "Straight Flush Plumbing" profiles there are the Eureka business (name twin), so a hit
  could not be attributed. Cost of each profile: needs owner confirmation; the crew spends
  nothing. Record the go-live date (day 0) here.
- **Metric:** the existing daily board (10 queries/day, no new spend). Per row, run
  `classify("Straight Flush Plumbing", cited_urls)`:
  - `directory` with a homeguide/buildzoom URL = **directory hit**;
  - `own_site` = site-index hit (credited to the IndexNow / indexing work, not this test);
  - named with a Eureka URL (Angi/HomeAdvisor/BBB `/eureka/`) = **wrong entity**, logged
    separately, never a win.
- **Read rule (day 28, about 280 rows):** ≥ 2 directory hits on separate days =
  **supported**; 1 = signal, extend to day 42; 0 = **not sufficient alone**. Power: the
  directory-only independents above are named in about 2–4% of rows; at 2% the chance of
  0 hits in 280 rows is about 0.4%, so a 0 is informative. Inconclusive if the profile is
  not yet visible in a plain search for its URL by day 14.
- **Confounders:** the IndexNow test and pending PRs change the site, not directory
  pages; URL classification keeps the two paths apart. Board query mix rotates by
  city/service, so compare against the 10-20 → day-0 baseline of 0.
- **Decision it drives:** whether to spend owner time on a directory push (HomeGuide,
  BuildZoom, MapQuest via the data aggregators) in parallel with Bing indexing, or to wait
  for indexing alone.

## 2026-11-15 — Gemini source slates are sticky; a 3-run persistence read for the 11-09 citation (experiments crew)

Data: `data/gemini_slate_stability_2026-11-15.json` (all 80 conclusive `gemini_search` rows in
`public.ai_visibility_observations`, 10 queries, 10-23 → 11-09). No API calls, no spend.

### Finding 1: Gemini is an own-site engine; directories barely appear
- 635 citations. Directory/review domains (Angi, BBB, Birdeye, Thumbtack, HomeAdvisor, Reddit,
  Facebook and 6 others) are **32 (5%)**, in 24 of 80 rows. One editorial site (todayshomeowner.com)
  adds 14. Exact-match-domain lead-gen sites (lagunaniguelcaplumbingpros.com, plumbingdanapointca.com,
  proplumberdanapoint.com and 3 others) add about 34. The rest, roughly 88%, are businesses' own sites.
- The directories carrying small independents into **Claude** answers (HomeGuide, BuildZoom, MapQuest;
  see exp-2026-11-13-claude-directory-path) appear **0 times** in Gemini sources. Yelp: 0.
- **Implication:** the levers are per engine. Claude → directory profiles + Bing index. Gemini →
  our own pages ranking on Google (consistent with exp-2026-11-04-gsc-rank-gate). A directory profile
  should not be expected to move Gemini.

### Finding 2: each query has a stable "slate" of sources that is hard to enter
- Mean pairwise overlap (Jaccard) of a query's source set across runs: **0.32–0.64**, highest on
  "slab leak detection in Laguna Niguel" (0.63, 8 core domains) and "leak detection in Dana Point" (0.64).
- Domains present in a query's first run reappear in **72%** of its runs. Domains that first show up
  later (entrants) reappear at least once only **50%** of the time and appear in **25%** of later runs.
- Claude, for comparison (grouped by city × service, since wording rotates): overlap 0.34, incumbents
  60%, entrants 49%, about 3.6 domains per row vs Gemini's 7.9. Claude's slates churn more.

### exp-2026-11-15-gemini-slate-persistence — is our 11-09 citation an incumbent or a churn entrant?
- **Question:** `straightflushplumbingoc.com` entered the slate of "who can locate a hidden water
  leak in Laguna Niguel?" on 11-09 (run 8 of 8). Does it stay like an incumbent (~72%) or fade like a
  typical entrant (~25%)?
- **Data:** the next 3 weekly board runs of that query (expected 11-16, 11-23, 11-30). Count
  `straightflushplumbingoc.com = any(domains)` per run. Track the name separately
  (`answer_excerpt ILIKE '%straight flush%'`).
- **Read rule after 3 runs:**
  - **≥ 2 of 3 cited → sticky.** 81% likely if we behave like an incumbent (p = 0.72), 16% if like
    a typical entrant (p = 0.25).
  - **0 of 3 → churn entrant.** 42% likely at p = 0.25, 2% at p = 0.72. Treat 11-09 as a lucky draw.
  - **1 of 3 → inconclusive**, keep reading under exp-2026-11-10-first-named-replication.
- **Faster than the 14-run rule** of exp-2026-11-10 (mid-Feb 2027 at the weekly cadence) and answers
  a narrower question (citation persistence, not naming rate). The 14-run rule stays the naming read.
- **Secondary (same runs, no extra cost):** did our domain enter any **other** query's slate? Base
  rate: 1 entry in 80 rows so far.
- **Confounders:** sitewide PRs merged 11-14/11-15 (#191–#198) change the pages Google sees. If the
  slate entry spreads to the control queries (San Clemente, Ladera Ranch, emergency South OC), read
  it as a sitewide effect.
- **Limits:** base rates come from 10 queries and ≤ 8 runs each, with 4 of the runs on one day
  (11-01), which inflates overlap. One model (gemini-flash-latest). Domain-level only; the grounding
  redirect URLs hide which page was cited.
- **Status:** pre-registered 2026-11-15, before the 11-16 run. Read on 2026-12-01.

## 2026-11-16 — exp-2026-11-16-pex-hub-direct-answer (Claude weekly)

- **Page:** `/services/pex-repiping.html` — hero direct-answer line; FAQ "Who does PEX repiping in
  Lake Forest, San Juan Capistrano and nearby South Orange County cities?" (visible + FAQPage JSON-LD);
  "By city" line links Lake Forest, San Juan Capistrano, Laguna Hills, Rancho Santa Margarita. Approved
  claims only (owner-operated, Laguna Niguel, Lance answers, diagnose-first). No prices.
- **Why:** repipe SERPs in these cities are mostly templated doorway pages (≈14/19 for SJC on 11-16) with
  few legitimate local pages; all 22 PEX queries measured are `absent`.
- **Target queries (baseline `absent`, claude_web_search):** best PEX repiping in Lake Forest (11-16),
  San Juan Capistrano (11-16), Laguna Hills (11-14), Rancho Santa Margarita (11-15).
- **Re-measure:** 2026-12-14. Read: any target `cited`/`mentioned`/`recommended` = signal; 0/4 = no effect yet.
- **Confounders:** open PRs #207/#209 may merge in the window; single engine; one search per query.

## 2026-11-16 — interim read 1/3 of exp-2026-11-15-gemini-slate-persistence + two new pre-registered reads

Source: `public.ai_visibility_observations`, Gemini weekly board run of 2026-11-16 15:31 UTC
(10 rows, gemini-flash-latest, 0 errors). Docs only; no site pages changed.
### Run 1 of 3: miss
- "who can locate a hidden water leak in Laguna Niguel?" on 11-16: `straightflushplumbingoc.com`
  **not** in the 8 source domains and the name is absent. The slate's four core domains (efficientplumbing,
  leakstar, lagunaniguelcaplumbingpros, streamlineplumbing.org: 9/9 runs each) all held; the new
  entrants this week were hummelplumbing.com, lagunaniguelplumber.org and proplumberlagunaniguel.com.
- Likelihood of one miss: incumbent (p = 0.72) 0.28, typical entrant (p = 0.25) 0.75. Starting from
  even odds, the chance we behave like an incumbent is now about **27%**.
- Outcomes still possible over 11-23 and 11-30:
| Next 2 runs | Final tally | Verdict | P if incumbent | P if entrant |
|---|---|---|---|---|
| both cited | 2 of 3 | sticky | 52% | 6% |
| one cited | 1 of 3 | inconclusive | 40% | 38% |
| neither cited | 0 of 3 | churn entrant | 8% | 56% |
- Read date unchanged: **2026-12-01**.
### Secondary: our name appeared on a different query, without our domain
- "best leak detection company in Laguna Niguel" (the loosest slate, Jaccard 0.34) classified
  **mentioned**: "Straight Flush Plumbing and Leak Detection", listed 5th of 5 companies. Our domain is
  **not** among the 9 sources (hummel, asl, americanleakdetection, thumbtack, lagunaniguelplumbingco,
  efficientplumbing, leakstar, birdeye, streamline). Base rate of entry into another query's slate: still
  1 in 90 rows (domain-level); this is the first name-only mention in 90 Gemini rows.
- The descriptors Gemini attached are **not** on our site and **not** in APPROVED_CLAIMS:
  "local favorite with exceptional word-of-mouth reviews", "honest second opinions", "customers often
  call them when larger franchise plumbers give quotes for an entire home repipe". Only "owner-operated"
  and "local" match approved claims. `grep -ril "second opinion\|word of mouth\|franchise"` over the
  site's .html returns nothing.
- Name-twin risk: a second HomeAdvisor profile, `rated.straightflushplumbing.156419033`, is a
  "Straight Flush Plumbing", owner-operated ("Ask for Jeremiah"), license "Ca #956123", 5.0 from 42
  reviews, newest Jul 2021, with a Humboldt County reference — i.e. the north-coast twin, not us. Together
  with `rated.StraightFlushPlumbing.40722669` (flagged 11-13) there are now **two** twin profiles on a
  domain Gemini and Claude both read. The "word-of-mouth reviews" line may be a blend of the twin's
  reviews with our location. Unverified: the grounding redirect URLs do not show which page was used.
### Natural experiment: hummelplumbing.com jumped from 3/10 to 9/10 Gemini answers in one week
- Gemini rows citing hummelplumbing.com: 10-23 2/10, 10-26 4/10, 11-01 19/40, 11-02 4/10, 11-09 3/10,
  **11-16 9/10** (named in 8/10). Sources per answer rose to 8.5 (from 7.4 on 10-23).
- Its Laguna Niguel page (`hummelplumbing.com/locations/laguna-niguel`, read 11-16): neighborhood list
  (Marina Hills, Bear Brand, Beacon Hill, Niguel Summit, Crown Valley corridor, Kite Hill), a city FAQ
  with direct answers, and a "5.0 stars across 140+ Google reviews" line on every page. No visible
  update date, so the cause of the jump cannot be dated from the page.
- Ours (`cities/laguna-niguel.html`): 10 FAQ Q&As in JSON-LD, names Bear Brand, Crown Valley and Niguel
  Summit. The visible feature gap is the review-count line, which we cannot add without the owner
  confirming the live Google count (APPROVED_CLAIMS, RESTRICTED).
### exp-2026-11-16-gemini-name-attribution (pre-registered before the 11-23 run)
- **Question:** when Gemini names "Straight Flush" without citing our domain, is it describing us?
- **Data:** every Gemini row with `answer_excerpt ILIKE '%straight flush%'`, 11-23 → 12-28 (6 runs).
- **Classify each naming:**
  - **A — attributed to us:** our domain in `domains`.
  - **B — name-only, consistent:** no domain; every descriptor is in APPROVED_CLAIMS (owner-operated,
    Laguna Niguel, Lance, diagnose-first, acoustic/electronic/thermal).
  - **C — name-only, contaminated:** any descriptor not in APPROVED_CLAIMS or tied to the twin (review
    counts/ratings, "Jeremiah", #956123, Humboldt/Eureka, "word-of-mouth", "second opinions").
  - 11-16 counts as **C** (baseline).
- **Read rule at 12-29:** ≥ 2 A → the site path works on Gemini; continue rank work. Any further C →
  escalate the twin cleanup to the owner (HomeAdvisor profile correction request / own verified
  profile), because Gemini is already merging the entities. Only B → name-only mention is benign.
- **Hummel tracker (same runs, no cost):** hummelplumbing.com ≥ 7/10 on both 11-23 and 11-30 → a
  sticky climber; record which of its features we lack. Back to ≤ 4/10 → 11-16 was a slate wobble.
- **Limits:** one model, one weekly run, 10 fixed queries; descriptor matching is manual; the twin link
  is inferred, not observed.
### exp-2026-11-04-gsc-rank-gate — 2026-11-17 check 2 of 4: **still consistent with supported; the cited page fell off Google and the citation went with it**
Data: `data/gsc_rank_gate_check_2026-11-17.json` (GSC page × date, current window 11-10 → 11-16,
vs the Gemini board run of 11-16). Read one day before the scheduled 11-18 date because the paired
Gemini run is already in.
| Board query | Target page | GSC pos (impr), 11-10 → 11-16 | 11-02 → 11-09 | Gemini 11-09 → 11-16 |
| hidden water leak, Laguna Niguel | services/leak-detection-laguna-niguel | **no impr since 11-07** | 7.0 (9) | named + cited → **absent** |
| best leak detection, Laguna Niguel | services/leak-detection-laguna-niguel | no impr | 7.0 (9) | absent → **named, not cited** |
| slab leak, Laguna Niguel | services/slab-leak-detection-laguna-niguel | no impr since 11-03 | 9 (1) | absent → absent |
| leak detection, Dana Point | services/leak-detection-dana-point | 2 (1), 11-11 only | 5.5 (4) | absent → absent |
| plumber, Laguna Niguel | cities/laguna-niguel | 51.3 (6) | 20.9 (7) | absent → absent |
| plumbers, San Clemente (control) | cities/san-clemente | 76.9 (8) | 31.2 (6) | absent → absent |
| slab leak, Mission Viejo | services/slab-leak-detection-mission-viejo | 75.0 (4) | 62.1 (14) | absent → absent |
| repiping, Mission Viejo | services/pex-repiping-mission-viejo | 80.0 (8) | 75.4 (8) | absent → absent |
| plumber, Ladera Ranch (control) | cities/ladera-ranch | 63.5 (22) | 61.4 (23) | absent → absent |
| emergency, South OC (control) | services/emergency-plumbing | 56.1 (9) | 57.7 (11) | absent → absent |
- **The one cited page lost its Google visibility, then lost the Gemini citation.** The Laguna Niguel
  leak page showed at 4–12 on 11-03 → 11-07 and has had **zero impressions from 11-08 to 11-16**. It is
  still "Submitted and indexed", self-canonical, last crawled 11-02. So this is not de-indexing, and it
  can't come from our edits after 11-02, because Google has not re-crawled the page since then. The most
  likely reading is the usual new-page bump fading: a new page is tried near the top for a few days, then
  re-ranked. The 11-09 citation came inside that window. The 11-16 miss came after it.
- **What this means for the persistence test (exp-2026-11-15):** the "incumbent" prior (p = 0.72)
  assumed our position holds. The page now has no measured position, so read 11-23 and 11-30 expecting
  the entrant rate or lower. A hit on either date while GSC still shows no impressions would be a
  **refute signal** for this test.
- **The 11-16 name-only mention is not a page-rank event.** "Best leak detection company in Laguna
  Niguel" named us while our domain was not among the sources and the page had no impressions. Under
  the letter of the pre-registered rule ("cited **or named** while > 20 = refuted") that is a refute
  candidate. Recorded as such. Our reading: the name came from a third-party source, possibly the
  HomeAdvisor name twin (see exp-2026-11-16-gemini-name-attribution). A page rank can't gate a name that
  didn't come from our page. **Proposed amendment, stated after the data and so flagged as post hoc:**
  from check 3 on, the gate counts **cited** rows only. Name-only rows go to the name-attribution test.
  Both readings are reported here: cited-only = 0 refute signals; cited-or-named = 1 refute candidate
  with an off-site source.
- **Dana Point refutation watch:** week 2 at ≤ 10, but on a single impression (pos 2, 11-11), absent on
  Gemini. That is 2 of the 3 weeks the refute rule needs, on thin data. Check 3 decides it. If 11-25
  again shows ≤ 10 on ≥ 3 impressions and absent, record **refuted for Dana Point**.
- **Sitewide drift (confounder, both arms):** 739 → 597 impressions, weighted position ≈ 59 → 66 week over
  week. The two controls with volume (Ladera, emergency) held at ±2. San Clemente and the Laguna Niguel
  city page fell, but on 6–8 impressions, inside the ±10 A/A noise band.
- **Live SERP probe:** attempted for 3 Laguna Niguel queries; OpenSEO returned INSUFFICIENT_CREDITS
  (no spend). The "fell off page 1" reading rests on GSC impressions alone.
- **Limits:** page-level position mixes queries; 0–22 impressions per page; GSC's last ~3 days may be
  incomplete (a late 11-14 → 11-16 impression for the Laguna Niguel page would weaken the "zero since
  11-08" claim, so re-pull at check 3). One Gemini model, one weekly run.
- **Decision it moves:** the gate looks real in both directions. Visibility on page 1 came with a
  citation, and losing it came with losing the citation. Getting a page cited once is not enough; it
  has to *hold* page 1 after the new-page window. That favours authority and links over more new
  pages, which is the decision this test was built to drive. Not yet a final read (2 of 4 checks).
- **Next checks:** 11-25, 12-02, same table, plus the named-page daily series.
## 2026-11-18 — exp-2026-11-03-indexnow-split: day-15 read = never started; closed as contaminated; replaced by a domain-level Bing entry test (experiments crew)
- **Day 0 never happened.** #116 merged 11-09, but no `indexnow_submit.py --send` is recorded in
  this log, the repo, or the HQ database (events/tasks/approvals/work_orders searched for "indexnow").
  The 11-18 ai-visibility reading "the treatment arm is also unindexed, so IndexNow alone did not work"
  is therefore **not supported**: the treatment was never applied as designed.
- **Unlogged possible submission:** commit `3a611d0` (11-13 21:06 UTC, crew-merge session, direct to
  main) added a second key file `a7ad86cb40104ee0916b19bbfae2d8b6.txt` "for OpenSEO submissions". No
  record says which URLs (if any) were sent through OpenSEO `submit_indexnow_urls`. If the whole
  sitemap was sent, both arms were treated on 11-13.
- **Holdout rule broken:** every holdout page was edited after 11-03 (sitewide 11-09/11-12/11-15 and
  page-specific: `cities/dana-point` 11-09 + 11-13, `cities/mission-viejo` 11-10 + 11-14). If
  Cloudflare Crawler Hints is ON (CLOUDFLARE-SETUP recommends it; state still unread), those edits
  pinged Bing for both arms.
- **Day-15 reading anyway (2026-11-18), crew fallback + a better probe:**
  - Exact-title searches (2 arm URLs: LN hidden leak = treatment, DP slab = holdout): 0 first-party
    results; top results are ignitionlabs / netlify / pages.dev templates, Rooter Hero, BBB.
  - **New method: domain-restricted search** (`allowed_domains = [domain]` on the crew's web search,
    i.e. "does this index hold *any* page from the domain for an on-topic query").
    - straightflushplumbingoc.com: **0 results on 6 of 6** on-topic queries (brand, brand+leak detection,
      LN slab, LN water heater, MV PEX, DP slab).
    - Positive controls, same tool, same minute: hummelplumbing.com **7** pages,
      evansleakdetection.com **10**, lagunaniguelcaplumbingpros.com **10**. The probe works; the
      domain is simply not in this index. Old domain straightflushplumbing.com: 0. The base44 twin app:
      not returned (good).
  - Result: **0/6 treatment, 0/6 holdout, 0 pages domain-wide**, unchanged from the 11-03 and 11-12
    baselines. Google, by contrast, has most of these pages indexed (URL Inspection, 11-04 → 11-18).
- **Verdict:** exp-2026-11-03-indexnow-split is **closed — not run / contaminated**. Nothing can be
  concluded about IndexNow. What *is* now established: 15+ days after the merge and ~5 weeks after the
  Cloudflare crawler block was lifted (ISSUE-001, resolved 10-11), the Bing-family index used by
  Claude search still holds zero first-party pages while it holds young template sites. That points to
  a **domain-level** Bing state (never verified/submitted, or crawl errors left over from the Aug–Oct
  403s), not a per-page discovery problem. Per-page split tests are the wrong instrument until the
  domain has at least one page in.
## exp-2026-11-18-bing-domain-entry — does a Bing Webmaster submission get the domain into the Bing-family index?
- **Question:** after the owner verifies the site in Bing Webmaster Tools and submits `sitemap.xml`
  (plus, with owner OK, one full-sitemap IndexNow send), does any first-party page appear in the
  Bing-family index within 14 days?
- **Intervention (owner, ~10 min):** Bing Webmaster → add/verify site (BingSiteAuth.xml is live in the
  repo; "Import from Google Search Console" also works) → Sitemaps → submit → URL Inspection on
  `/`, `/services/leak-detection-laguna-niguel.html`, `/services/slab-leak-detection-dana-point.html`.
  **Record before submitting:** verified yes/no, indexed page count, any crawl errors / blocked-by
  messages (screenshots are enough). Optional second step, owner OK required:
  `python3 scripts/indexnow_submit.py --url <each sitemap URL> --send`. The crew sends nothing.
- **Day 0:** the date the owner reports the sitemap submitted.
- **Metric (primary):** domain-restricted probe, 6 fixed queries × `allowed_domains =
  ["straightflushplumbingoc.com"]`: (1) Straight Flush Plumbing leak detection, (2) plumber Laguna
  Niguel slab leak, (3) Straight Flush Plumbing Laguna Niguel water heater repair, (4) PEX repiping
  Mission Viejo Straight Flush, (5) leak detection Dana Point slab leak, (6) Straight Flush Plumbing &
  Leak Detection Laguna Niguel. Count distinct first-party URLs. Always run the 3 positive controls
  (hummelplumbing.com, evansleakdetection.com, lagunaniguelcaplumbingpros.com, query "plumber Laguna
  Niguel" / "leak detection Laguna Niguel"); if any control returns 0, the reading is void (tool fault).
- **Metric (secondary):** Bing Webmaster "indexed pages" (owner screenshot) and the claude_web_search
  board rows that cite our domain.
- **Checks:** pre-day-0 (done 11-18: 0 URLs on 6/6, controls 7/10/10), day 3, day 7, day 14.
- **Read rule:**
  - **Works:** ≥1 first-party URL by day 14 → the gap was "never submitted". Then re-run the 6v6 split
    idea only if indexing stays partial (<50% of sitemap) at day 28.
  - **Bing shows errors:** Webmaster reports crawl/fetch errors or "blocked" → Cloudflare is still
    challenging Bingbot; fix CLOUDFLARE-SETUP §2b (verified-bot skip rule) before anything else.
  - **No effect:** 0 URLs at day 14 with no Webmaster errors → domain-quality/trust filter
    (name-twin confusion, root `.html` stubs, thin-template look-alikes); escalate to entity-schema +
    authority work, and keep the BuildZoom/HomeGuide directory path (exp-2026-11-13) as the Claude lever.
  - **Pre-day-0 drift:** if the probe finds a first-party URL *before* the owner acts, log it as
    spontaneous entry (likely the 11-13 OpenSEO ping or Crawler Hints) and read Webmaster anyway.
- **Confounders:** possible 11-13 OpenSEO IndexNow submission of unknown scope; Crawler Hints state
  unknown; open PRs editing pages (allowed — this test is domain-level, no frozen pages); the probe
  tool's index is Bing-family but not guaranteed identical to bing.com.
- **Status:** pre-registered 2026-11-18, waiting on the owner's Bing Webmaster step.
  **Confidence:** medium that the probe is valid (3 positive controls); low on outcome.
