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
- **Current Version:** **`v91`** (2026-12-26; see `git log -1`)
- **Live Counts:** `393` people in `lookup`, `283` parent links in `parents`, `215` Research Blog chapters (`docs23`), `95` embedded primary scans (`visualAssets32`, externalized to `media/*.webp`), `4.05 MiB` fast static `index.html`, `11/11` inline scripts syntax OK; build, artifact validation, worker syntax and mock Supabase GET/note/photo passed. Live browser console not yet re-tested.
- **Live Cloud Sync (Supabase):** Project `dalven-raff-family` (`https://obrcddgzttvzcjcyvadc.supabase.co`, table `public.family_contributions`, bucket `family-photos`). **NEVER** drop the Supabase `api()` block or the `github.io` `offline=true` patch when generating static `index.html`!
- **Reference Build Script Template:** `/home/shneur-linux/.gemini/antigravity/brain/e6a6d36a-42df-43a6-88f3-fe299600e32e/scratch/apply_v91.py` (copy & adapt for `apply_v92.py`, updating `WORKER_IN` to `worker_v91.js` and bumping `v91` -> `v92`; always take synced WORKER as base). V91 restores cloud API on static build when old localStorage block differs: do not skip this assertion.
- **Citizenship & European Archive Tracker:** `/home/shneur-linux/.gemini/antigravity/brain/e6a6d36a-42df-43a6-88f3-fe299600e32e/citizenship_and_outreach_guide.md`

---

## 2. Next Queue — `v92` (v91 originals processed)

### v91 completed (five scanned originals; no new parent edge)
- Mary S. Dalian, Manhattan 1930 #8240: handwriting Dallan; US-born, parents Josiah Dallan and Alice English US-born; excluded as Greek Dalian candidate.
- Sarah Rafalowitz, Bronx 1924 #1678: b. ~1864 Russia, 22 years US, father Raphael/Raphoel Rafalowitz?, mother Sara/Sura Glakery? (uncertain handwriting); both parents recorded Poland-born; Mt Zion. No proved relation to Smerel/Hene.
- Anna Rafalowitzky, Bronx 1927 #2355: b. ~1855 Poland, widow, parents Jacob Fishbein / Rive/Rita? Cohen, 1485 Vyse Ave; Mount Hebron. Married surname, collateral only; do not assume same address as Sarah.
- Israel Matathia, Manhattan 1924 #15519: b. ~1874 Turkey, widowed merchant, 3½ years US/NYC, 91 Allen St; father Israel Matathia and mother Eva Bacola, Turkey-born. KKJ [burial compilation p12](https://www.kkjsm.org/_files/ugd/0019a0_8015a4b6449643d692d0b54574d2c457.pdf#page=12) independently lists plot 2-7-16-6-61, Brotherhood of Janina, 5 Jun 1924. Strong community association; no proven relation to our Matathia or Bacola. Seek ~1920–21 arrival and household.
- Ida Chait, Brooklyn 1929 #5843: b. 9 Jan 1845 Russia, widow, father David Pithaitetzsky? (uncertain reading), mother unknown, Acacia burial. Chait married surname, not direct maternal evidence for Hene.
- Five previews `v91_marydalian1930`, `v91_sarahrafalowitz1924`, `v91_annarafalowitzky1927`, `v91_israelmatathia1924`, `v91_idachait1929`; 5 content-hashed WebPs. Four candidate ties `t91_*`; docs23 chapter #215. No lookup/parents changes. Original PDFs Downloads; renders `scratch/v91_certs`.
- v91 uncovered actual v90 root static `api()` had localStorage fallback only, no Supabase backend. Restored documented static cloud block (same backend and photo route) and kept github.io offline flag. Mock GET, note submission, and photo upload/metadata verified without network writes. Verify live browser console and cloud guest UI with consent before real data submission; do not expose credentials or actual family notes in logs.

### Prioritized next certificates from NYC death index (index-only, not proven kinship)
- Hertz Rafalowitz, Brooklyn 1945 #5405 age 83 (~1862), `hertz_rafalowitz_1945_brooklyn_5405.pdf`; exact surname.
- Hanna Rafalowitz, Manhattan 1947 #14427 age 88 (~1859), `hanna_rafalowitz_1947_manhattan_14427.pdf`; first check prior research, may already appear as candidate.
- Meyer Chait, Bronx 1934 #6423 age 81 (~1853), `meyer_chait_1934_bronx_6423.pdf`.
- Efroem Chait, Bronx 1936 #5330 age 83 (~1853), `efroem_chait_1936_bronx_5330.pdf`.
- Schmaie Chait, Bronx 1930 #4842 age 72 (~1858), `schmaie_chait_1930_bronx_4842.pdf`.
- Chiam Chait, Bronx 1925 #4223 age 68 (~1857), `chiam_chait_1925_bronx_4223.pdf`.
- Molly Chayet, Manhattan 1927 #203 age 78 (~1849); Shome Chayet, Manhattan 1931 #1525 age 106 (age uncertain): verify originals if useful. Exact surname query: `https://data.cityofnewyork.us/resource/797j-9xvg.json?last_name=Chait` and variants. Do not equate any namesake with direct ancestors. No new files downloaded yet; request only needed originals from user/authorized download workflow.
- Recheck Esther Smidt × Samuel Pearlman Nassau #5552, Odesa/Weissman sources, and NIAB Pukhovichi archival routes, in alternating branches; no paid requests or external contact without approval. Use Ukrainian/Russian/Lithuanian/Greek variants. Do not prioritize Koenig.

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

- **`v91` (2026-12-26):** Five NYC death certs decoded, five WebP scans, four unmerged candidate ties, one negative Dalian identification, blog #215; 393 profiles/283 parent entries unchanged. Confirmed Matathia–Bacola community lead via Janina burial and restored static Supabase block lost before v91. All required build/syntax checks plus mocked cloud workflow passed. See Next Queue.
