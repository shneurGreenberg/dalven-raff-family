# Dalven–Raff–Greenberg–Senter Family Tree — Shared Agent Sync (`HANDOFF_STATE.md`)

> **Single Source of Truth for Multi-Agent Continuity.**
> Every agent working on this project MUST:
> 1. Run `git pull origin main` BEFORE editing anything.
> 2. Read this file (`HANDOFF_STATE.md`) first.
> 3. Update the **Current Version**, **Completed Rounds**, and **Next Queue** sections of this file BEFORE every `git push origin main` so the next agent (or the original agent when returning) is 100% synchronized.

---

## 1. Current Live State
- **Live Website (GitHub Pages):** `https://shneurgreenberg.github.io/dalven-raff-family/`
- **Git Repo:** `https://github.com/shneurGreenberg/dalven-raff-family` (branch `main`)
- **Local Repo Path:** `/home/shneur-linux/.gemini/antigravity/scratch/dalven-raff-family/dalven-raff`
- **Current Version:** **`v90`** (commit `b271e70`, 2026-12-26)
- **Live Counts:** `393` people in `lookup`, `283` parent links in `parents`, `214` Research Blog chapters (`docs23`), `90` embedded primary scans (`visualAssets32`, externalized to `media/*.webp`), `4.03 MB` fast static `index.html`, `11/11` inline scripts syntax OK, `0` console JS errors.
- **Live Cloud Sync (Supabase):** Project `dalven-raff-family` (`https://obrcddgzttvzcjcyvadc.supabase.co`, table `public.family_contributions`, bucket `family-photos`). **NEVER** drop the Supabase `api()` block or the `github.io` `offline=true` patch when generating static `index.html`!
- **Reference Build Script Template:** `/home/shneur-linux/.gemini/antigravity/brain/e6a6d36a-42df-43a6-88f3-fe299600e32e/scratch/apply_v90.py` (copy & adapt for `apply_v91.py`, updating `WORKER_IN` to `worker_v90.js` and bumping `v90` -> `v91`).
- **Citizenship & European Archive Tracker:** `/home/shneur-linux/.gemini/antigravity/brain/e6a6d36a-42df-43a6-88f3-fe299600e32e/citizenship_and_outreach_guide.md`

---

## 2. IMMEDIATE TASK #1 — 5 Downloaded PDFs Ready to Decode (`v91`)
All 5 primary NYC Vital Records PDFs are ALREADY sitting in `/home/shneur-linux/Downloads/`:
1. `/home/shneur-linux/Downloads/mary_dalian_1930_manhattan_8240.pdf` — Death, `Mary S. Dalian`, Manhattan 1930 `#8240`, age 70 (b. ~1860; 1 of only 3 `Dalian/Dalven` deaths age 50+ in NYC — check parents in Preveza!).
2. `/home/shneur-linux/Downloads/sarah_rafalowitz_1924_bronx_1678.pdf` — Death, `Sarah Rafalowitz`, Bronx 1924 `#1678`, age 60 (b. ~1864; Pumpėnai / Raff Gen −5/−6 lead).
3. `/home/shneur-linux/Downloads/anna_rafalowitzky_1927_bronx_2355.pdf` — Death, `Anna Rafalowitzky`, Bronx 1927 `#2355`, age 72 (b. ~1855; Pumpėnai / Raff Gen −5/−6 lead).
4. `/home/shneur-linux/Downloads/israel_matathia_1924_manhattan_15519.pdf` — Death, `Israel Matathia`, Manhattan 1924 `#15519`, age 50 (b. ~1874; Ioannina `Matathia` = Jesoula Colchamiro's birth surname!).
5. `/home/shneur-linux/Downloads/ida_chait_1929_brooklyn_5843.pdf` — Death, `Ida Chait`, Brooklyn 1929 `#5843`, age 84 (b. ~1845; same generation as Hene Chait Raff `hne`!).

**How to process:** Render page 1 via `pdftoppm -png -r 140 -f 1 -l 1`, inspect visually, apply strict GPS (verified parent links -> `parents` + `lookup`; unverified collateral leads -> `ties32`; unrelated -> clean negative log in `docs23`), embed relevant WebP scans in `visualAssets32`, add a Research Blog chapter (`docs23` #215), bump to **`v91`**, validate, and push!

---

## 3. Priority Open Ancestor Slots (Ahnentafel Gen −4 to −7)
Focus strictly on **upward ancestors** (Dalven/Colchamiro/Galanos, Raff/Chait/Smidt, Senter/Strongen/Suller/Rinkewicz, Weissman/Greenberg). Koenig is secondary (preserve, do not prioritize).
- **`[A-40 / A-41]` `smr` & `hne`** (Shmaryahu/Smerel Raff & Hene Chait, Pumpėnai, Lithuania — Gen −5 -> find Gen −6 parents via LVIA `1226/1/2051` / 1876 list + NYC `Rafalowitz`/`Chait` deaths).
- **`[A-32]` `josdalven`** (Joseph Dalian/Dalven, Preveza, Greece — Gen −5 -> verify kinship of Israel `#10438`, Gershon `#8374`, Morris `morrisdalian`, Mary S. Dalian `#8240`, and mother `Jennie` vs `Amelia`).
- **`[A-68 / A-70]` `matathiascolch` & `chanasolomon`** (Matathias Colchamiro & Chana Solomon, Ioannina ~1810–1822 — Gen −6 -> resolve `Moses Kalchamiro` `#14442` vs `Eliahu Jacob Galanos`, check Rachel's ~1908 ship manifest & KKJ archives).
- **`[A-178]` `abrahamstrongen`** (Avraham Strongen, Pukhovichi, Igumen uyezd, Minsk, b. ~1790–1800 — Gen −7 -> NIAB Minsk `Fond 333 Opis 9` 1811–1850 revision lists; check `niab@niab.by` reply).
- **`[A-18 / A-19]` `wei` & `rw`** (Leib Weissman, Romania & Rachel Greenberg, Odesa — Gen −4 -> 1915 NY State Census `92 First Ave` AD10 ED13 + naturalization petitions).
- **`[A-21]` `ann`** (Annie Smith / Sznitt, wife of Meyer Raff -> Nassau marriage `#5552` Esther Smidt × Samuel M. Pearlman for parental names).
- **`[A-13]` `dorisg`** (Doris Rosenblatt Greenberg, d/o `eliezermordechai` -> find her mother's name & Samuel Greenberg × Doris Rosenblatt marriage).

---

## 4. Non-Negotiable Technical & Schema Rules (NEVER BREAK THESE!)
1. **Canonical Schemas (v83–v90):**
   - `docs23`: `{num, profiles, stop, type, title, englishTitle, he, en, sources, sourceNames, previews, record, confidence31}`
   - `ties32`: `{id, branch, profiles, he, en, confidence, left, right, relationship, sources, sourceNames, previews}`
   - `visualAssets32`: `{id, image, w, h, profiles, he, en, metahe, metaen, url, matches}` (**MUST use `image`, NOT `src`!**)
   - Every new `lookup` key MUST have a matching `<section class="view" id="p-{pid}"><a class="back" href="#people">כל בני המשפחה</a><div class="mast">...<h1>...</h1>...</div><article class="box story">...<button type="button" class="btn jot" data-id="{pid}">...</button></article></section>` inside `<main>`.
2. **Static GitHub Pages Build (`index.html` & `public-static/index.html`):**
   - MUST externalize base64 images to `media/img_<sha1>.webp` (keeps `index.html` at ~4 MB instead of 32 MB!).
   - MUST replace `__FAMILY_OWNER__` and `__FAMILY_SIGNED__` with `false`.
   - MUST preserve the Supabase `api()` block and `location.hostname.endsWith('github.io')` in `offline`.
3. **Mandatory Validation Before Every Push:**
   - Check syntax of ALL inline `<script>` blocks via `node --check`.
   - Run `cd site-source && npm run build && npm run validate && node --check worker/index.js`.
   - Bump `VERSION_LABEL` (`v90` -> `v91`, etc.) and update this `HANDOFF_STATE.md`.
4. **User Preferences:**
   - **DO NOT** generate handoff ZIPs / patches / `export_snapshot.py` unless explicitly asked.
   - Always update the Family Research Blog (`docs23` -> `#journal23`) with every significant discovery.
   - For NYC Vital Records downloads (`a860-historicalvitalrecords.nyc.gov`), give the user exact cert details (borough, year, cert #, filename) — the user's download agent drops PDFs into `/home/shneur-linux/Downloads/`.
   - NYC Open Data Socrata APIs: Deaths `797j-9xvg`, Marriages `j62e-7maa`, Births `5gq7-rgmv` (columns: `first_name`, `last_name`, `soundex`, `county`, `number`, `age`, `year`, `month`, `day`).

---

## 5. Recent Completed Rounds Log (Keep Appending!)
- **`v85` (`104a9f5`):** Fixed all live runtime errors (`__FAMILY_OWNER__`, canonical `<section class="view">`, 17 missing profile sections); verified live in Chrome with 0 JS errors.
- **`v86` (`c9ac6b5`):** Decoded 5 NYC certs (`Joseph Dalian 1914 #7076` -> proves `Moiz Dalian & Simha Souva`; `Morris Janser Ezra 1932 #17561` + `Eva Feiner`; `Max Senter #14280` & `Sam Senter #26944` Mt. Zion; `Rachel V. Raff #3179` GPS excluded) + 4 WebP scans.
- **`v87` (`976e1b8`):** Deep Chana (Hanna) Solomon (`chanasolomon`, Gen −6, b. ~1810–1822 Ioannina) research — verified `#14442`, scanned all 12 KKJ 1944 Excel files (0 `Galanos`/0 `Solomon` surnames -> patronymic/paratsoukli proof), added Research Blog #212.
- **`v88` (`978d767`):** Deep Avraham Strongen (`abrahamstrongen`, Gen −7, Pukhovichi ~1790–1800) research — 1835 Panic Marriage dating, `161 Monroe St.` Strongine shared apartment, NIAB Minsk `Fond 333 Opis 9`, added Research Blog #213.
- **`v89` (`1b8cb99`):** Found-inspired UX upgrades (5-bar Evidence Confidence Meter on all 393 profiles + 5 interactive Open Family Mysteries cards at top of `#journal23` wired to Supabase) + Ahnentafel/chronology audit + `bsenter` DOB fix.
- **`v90` (`b271e70`):** Decoded 5 NYC certs (`Sion M. Solomon × Sarah Israel 1914 #15208` Janina, mother `Molly Matathia`!; `Morris & Bessie Strongin` Mt. Hebron; `Louis & Abraham Strongin` b. 1850/1860) + 3 WebP scans + Research Blog #214.
