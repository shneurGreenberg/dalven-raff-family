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
- **Current Version:** **`v96`** (2026-12-27; see `git log -1`)
- **Live Counts:** `393` people in `lookup`, `283` parent links in `parents`, `220` Research Blog chapters (`docs23`), `103` embedded primary scans (`visualAssets32`, externalized to `media/*.webp`), `~4.15 MiB` fast static `index.html`, `11/11` inline scripts syntax OK; v96 build, artifact validation, worker syntax, graph and cloud-code preservation passed; mock Supabase GET/note/photo passed in v92. 112 candidate ties. People directory now includes all 393 existing profiles (168 previously missing); bilingual cards and visible branch filter including Senter. v92 mobile browser QA (390×844) passed in Hebrew and English: 393 cards, 25 Senter cards, search and profile navigation, zero page errors; Supabase mocked read-only.
- **Live Cloud Sync (Supabase):** Project `dalven-raff-family` (`https://obrcddgzttvzcjcyvadc.supabase.co`, table `public.family_contributions`, bucket `family-photos`). **NEVER** drop the Supabase `api()` block or the `github.io` `offline=true` patch when generating static `index.html`!
- **Reference Build Script Template:** `/home/shneur-linux/.gemini/antigravity/brain/e6a6d36a-42df-43a6-88f3-fe299600e32e/scratch/apply_v96.py` (copy & adapt for `apply_v97.py`, updating `WORKER_IN` to `worker_v96.js` and bumping `v96` -> `v97`; always take synced WORKER as base). V91 restores cloud API on static build when old localStorage block differs: do not skip this assertion.
- **Citizenship & European Archive Tracker:** `/home/shneur-linux/.gemini/antigravity/brain/e6a6d36a-42df-43a6-88f3-fe299600e32e/citizenship_and_outreach_guide.md`

---

## 2. Next Queue — `v97` (v96 source processed)

### v96 completed
- [Odesa death register p143](https://commons.wikimedia.org/wiki/File:ДАОО_39-5-24._1886._Метрична_книга_Одеського_рабинату._Смерть.pdf?page=143), DAOO f39 op5 file24, folio141 recto first row right, male #972, Sep29 Julian/Oct11 Gregorian 1886. Leyba son of Berko Vaysman, Satanov townsman (handwriting partly uncertain), age fraction-like (½ or 1½, not clearly legible), mother not given. Birth #513 Apr27 of Leyb son of Berko and Khaya describes father Odesa townsman. Same name and patronymic, differing status/age uncertain; **neither match nor exclude**. If same infant, he cannot be Rose’s father. Seek higher quality **duplicate file25**, compare age conventions, status, Hebrew text/other records. Original scratch/v96_certs/odessa1886-death972-hi.jpg, preview v96_odessa1886death972, tie t96_leyb_death972. Original and detailed crop preserved.
- NYC marriage indexes independently queried: Mildred Matathia × Emanuel Bacolas/Bakolas Manhattan #11543 18 Apr 1924, #17246 21 Jun 1924 (same pair, reason two dates/numbers unresolved); M. Matathia × Esther Zaccar Manhattan #29101 4 Dec 1916; Rose Matathia × Abraham Hyman Manhattan #11701 30 May 1915; Mollie Matathia × Hyman David Bronx #8108 26 Nov1932. [Funeral notice](https://brezniakfuneraldirectors.com/obituary-archive/ida-finger-case/) confirms deceased Ida's parents Mildred and Emanuel Bacolas. NYC death Morris Matthews Bronx #9918 15 Oct1945 age51 matches [Janina burial list p21](https://www.kkjsm.org/_files/ugd/0019a0_8015a4b6449643d692d0b54574d2c457.pdf#page=21), plot2-8-3-6-16; separate Morris Mathews 13 Jun1920 p4. FamilySearch Esther Zaccar profile cites identical 1916 date, husband Morris Matthews (secondary lead). No proof those individuals are related to Israel Matathia or that Morris is 74 Allen businessman. t96_matathia_bacolas and journal #220.
- **Request exact original certs next**: `mildred_matathia_emanuel_bacolas_1924_manhattan_11543.pdf`, `mildred_matathia_emanuel_bacolas_1924_manhattan_17246.pdf`, `m_matathia_esther_zaccar_1916_manhattan_29101.pdf`, `morris_matthews_1945_bronx_9918.pdf`. Also `rose_matathia_abraham_hyman_1915_manhattan_11701.pdf`, `mollie_matathia_hyman_david_1932_bronx_8108.pdf`. Search DORIS exact borough/year/number; source index links in #220.
- Geni: local Chrome extension not discoverable, in-app page hit hCaptcha, no changes. Private queue contains ready bilingual obituary-based biography for Moshe Yitzchak Greenberg, not uploaded; verify existing managed deceased profile before append. No merge requests beyond approved four; no living data. Continue after user restores signed-in browser.


### v95 completed
- [1915 New York directory printed p.1264](https://archive.org/download/newyorkcitydirec1915unse/page/1264.jpg), right column original verified: David Matathia, laborer r74 Allen; Louis Matathia h74 Allen; Louis Matathia & Son (Louis & Morris), skirts, 74 Allen; Morris r74 Allen. Israel Matathia 1924 death #15519 at 91 Allen, 3½ years in US, nearby only. New original preview v95_matathia1915, t95_matathia_allen unmerged, #219. Original and detail scratch/v95_certs/matathia-directory1915-p1264.jpg and matathia-detail.jpg. Next: identify Louis/Morris/David via 1915/1920 census and original NYC vital records, investigate pre-1924 migration. No established kinship. Trade list [OCR](https://ldsgenealogy.com/NY/books/New-York-city-directory-1915-part-1787.htm) same directory, not independent evidence.
- Odesa scoped searches: 1880 file24 pp7–11, 1881 file25 pp8–11; p9 right 1880 Grinfeld Meer #247, NOT Greenberg (bride surname unclear). 1885 birth index p7 Leah #18 and Olga #27 Vaysman, original pp5–8 damaged/illegible; no parent verification or sibling inferred. Next find other sibling or later marriages.
- GGG Dalian Soundex Is (1906–1929) Israel Dolin Bronx declaration 73138 and Isaak Delan SDNY 143179 (1924), not identified; Dalven same dates and Matathia Is 1920–24 none. Ellis Island search service error, Stephen Morse verification barrier; no bypass, not exclusion.
- Port Washington archive search Raff 1939–1945 reported no results, index quality uncertain. New route NARA 1942 fourth registration series 7644745 state / FamilySearch 1861144 NYC: Meyer b.1884 may have draft card with birthplace/address. Search official index original; no card identified yet. FamilySearch Annie 1940 Queens public index clue already in #40; do not duplicate or assume address.
- No new parent/lookup mutation. Geni unchanged; four requested matches still pending as of v94 check; next check Dec28. Astra quota check not before Dec27 noon local.


### v94 completed
- [Odesa birth register p.59](https://commons.wikimedia.org/wiki/File:ДАОО_39-5-11._1885._Метрична_книга_Одеського_рабинату._Народження.pdf?page=59), DAOO f.39 op.5 file11, folio56 verso, twin births #406 Zalmen and #318 Rukhel. Father Moldavian subject Shlim/Shlema Greenberg (uncertain handwriting); mother Mena Rivka (first name uncertain). Date appears 24 Mar Julian / 5 Apr Gregorian; Hebrew numeral unclear (possibly 23, conversion gives 20 Nisan). **Separate candidate**, not the 1886 Rukhel daughter of Meer and Tsipa. Both families described as Moldavian-subject fathers, no proven relationship. [Index p.11](https://commons.wikimedia.org/wiki/File:ДАОО_39-6-11._1885._Алфавіт_метричних_книг_євреїв_Одеського_рабинату._Народження.pdf?page=11). Original scratch/v94_certs/odessa1885-rukhel318.jpg, preview v94_odessa1885rukhel, candidate t94_rukhel_greenberg1885, journal #218. No parent/lookup mutation.
- Odesa marriage-index limited visual search: 1882 file26 pp9–11 (В only); 1883 file27 pp7–11, 1884 file28 pp8–13, 1885 file29 pp8–14, 1886 file30 pp8–12 (В/Г). No clear match for parents of Leyb or 1886 Rukhel. Brides often indexed without given name; incomplete, not evidence of absence. [Archive index catalog](https://uk.wikisource.org/wiki/Архів:ДАОО/39/6). Next: search siblings, pre-1882 marriages, 1885–86 Greenberg families, post-1895 marriages and NYC immigration.
- [Hellenic American Project January 2021 p.9](https://hapsoc.org/wp-content/uploads/2021/09/HAP-NEWSLETTER-JAN-2021.pdf#page=9) calls Rae's parents Ioannina-born/raised, while [Beze review 2022 pp.221–222](https://journals.lub.lu.se/sjbmgs/article/download/25866/23064/69570#page=3) corroborates their Ioannina origins and the 1906/1909/~1912 migration sequence. Secondary sources; reconcile with Preveza tradition before fixing Israel's birthplace. Two Israel Dalian name-search leads are login-walled; no identified original manifest. Continue 1906 search variants in public original indexes.
- NARA 1940 public S3 dataset [NY index](https://nara-1940-census.s3.us-east-2.amazonaws.com/metadata/html/ny-summary.html) provides microfilm T627-2692 ED 30-273 (frames 815–858) and adjoining ED 30-272 (770–814). At frame 843 line 19 #107 and line 21 #115, and frame 855 line 28 #113 Bayview Ave; no confirmed Raff #111 in these segments. Do not equate this with a proven move. 89 frame address-column crops in scratch/v94_certs (both EDs), reviewed by street; imperfect legibility and no full name index. No confirmed #111 or Raff household in inspected Bayview rows. Address crops local only; continue alternate districts/name search, Brooklyn and 1940/50 census.
- Geni: read-only requested match pages verified four still pending; no writes or new merges. Harold Benjamin Senter and Calvin Raff already appear as probable existing matches; Mildred Raff/Vogel remains under review, no duplicates.

### v93 completed
- [Odesa birth register p.81](https://commons.wikimedia.org/wiki/File:ДАОО_39-5-20._1886_рік._Метрична_книга_Одеського_рабинату._Народження.pdf?page=81), DAOO f.39 op.5 file20, folio79 recto, male #513 (secondary 517): Leyb, son of Odesa townsman Berko Vaysman and Khaya. 27 April Julian / 9 May Gregorian; 5 Iyar 5646 (10 May daytime); date discrepancy unresolved. Candidate only; no established identity with Rose’s father or relationship to Rukhel. Original at scratch/v93_certs/odessa1886-birth513.jpg, preview v93_odessa1886leyb, tentative tie t93_leyb_vaysman1886, journal #217; no parent/lookup mutation.
- [NYC LPC report pp.233–234](https://s-media.nyc.gov/agencies/lpc/lp/2491.pdf#page=233) confirms historic building at 77 Second Avenue, not Weissman occupancy. Follow up with address-level census and naturalizations. Search Odesa Berko/Khaya marriage, siblings and Rukhel marriage; compare Romanian origin testimony.
- Family testimony received and held privately; compare collateral lines before additions, avoid releasing living details. Geni pilot now 18 profiles, 7 sourced bilingual bios, four approved merge requests pending. Alvin Senter added after duplicate search and source verification; Calvin Raff has an existing likely match, do not duplicate. Hyman Senter parent link held for additional verification. Continue individually reviewed historical profiles only; do not mass import, merge further or release private living data. Private reconciliation queue retained locally, not committed.

### v92 completed (Astra resumed by Dot)
- Odesa Jewish rabbinate birth register, DAOO fond 39 opis 5 file 20, [PDF p.53](https://commons.wikimedia.org/wiki/File:ДАОО_39-5-20._1886_рік._Метрична_книга_Одеського_рабинату._Народження.pdf?page=53), folios 50v–51, entry 300 (secondary 296): Rukhel, daughter of Meer Greenberg and Tsipa; birth 13 Mar 1886 Julian / 25 Mar Gregorian. Father's status appears Moldavian subject (uncertain reading, not birthplace). Candidate for Rachel Greenberg-Weissman, not established identification; see [archive catalog](https://uk.wikisource.org/wiki/Архів:ДАОО/39/5/20). Seek later marriage and siblings/parents before linking.
- Trow 1917 directory, [p.2016 col.2](https://archive.org/details/trowsgeneraldire1917trow/page/n1995/mode/1up): Louis Weissman, liquors, 1 Avenue A, home 77 Second Avenue. [p.2501 col.3](https://archive.org/details/trowsgeneraldire1917trow/page/n2470/mode/1up) confirms wholesale liquor listing (same directory, NOT independent evidence). Possible continuity from 1915 3 Avenue A/92 First Ave; not proof of Rose's father. Next find 1917–20 census ED and household for 77 Second Avenue; unsuccessful web address-only search is not exclusion.
- Sarah Rafalowitz Bronx #1678 (1924), verso: Mr. Harry Rafal… (surname ending unclear), “Husband”. Compare 1910–1920 census/cemetery; no demonstrated Pumpėnai kinship. [Death index](https://data.cityofnewyork.us/resource/797j-9xvg.json?county=bronx&year=1924&number=1678).
- Four previews (v92_odessa1886, v92_weissman1917home, v92_weissman1917trade, v92_sarah1924reverse); originals and reproducible crops stored in scratch/v92_certs. Three new unmerged ties (t92_odessa_rukhel1886, t92_weissman1917, t92_sarah_harry), blog #216; lookup and parents unchanged. Pukhovichi 1858 revision list public catalog indexes a collection, but full transcription restricted; do not treat as absence.
- UI: all 393 existing people now discoverable in directory (previously 225), including 25 newly listed Senter people; normalize דלווין -> דלוון for added cards; bilingual cards using existing translated lookup; restore branch dropdown and reset in compact mobile layout.

### Research strategies to use in subsequent rounds
- FAN (friends, associates, neighbors), apartment addresses/witnesses/boarders/travel companions. Reverse address search in newspapers and census: 236 Clinton, 838 Hewitt (Senter), 91 Allen (Matathia), 111 Bayview/107 Main (Port Washington), 92 First Ave/3 Ave A and 77 Second Ave/1 Ave A (Weissman), 161 Monroe (Strongin).
- NARA 1920 NY [Soundex roll guide](https://www.archives.gov/research/census/publications-microfilm-catalogs-census/1920/part-04.html): M1578 roll 642 R100 Raff, 643 R143 Rafalowitz, 765–768 S536 Senter. Binary search only ordered scans; verify actual archive availability. Include variant spellings and same building; record each checked page/negative.
- Search deceased relatives' SS-5 and NUMIDENT (no SSNs in artifacts), 1942 fourth draft registration for Meyer and Bernard, passports before 1925, naturalization/arrival annotations (verify USCIS [common genealogy errors](https://www.uscis.gov/records/genealogy/genealogical-records-help/avoid-common-genealogical-research-errors)). Cemetery plot owners and brotherhood records, probate/deed heir indexes and village reconstruction. No external outreach, DNA submissions, paid registries, or fees without user approval.
- Source directory shared by user: [Dan’s Genealogy Page](https://ics.uci.edu/~dhirschb/genealogy/). Useful leads: Reclaim the Records, Geneteka, Steve Morse NYC census address tools, JRI-Poland, Archives Portal Europe and archival.name. It is an index, not evidence; validate links and original scans. [LOC Chronicling America API](https://www.loc.gov/apis/additional-apis/chronicling-america-api/) for reverse address and business searches.
- Geni requested for later synchronization: identify existing family profiles (user previously supplied share link), prepare reviewed deceased-only subset with sourced verified kinship; never upload speculative ties, private living data, or sensitive identifiers. Geni is a collaborative World Family Tree, not a one-click sync; [official import workflow](https://help.geni.com/hc/en-us/articles/229705127-Can-I-import-a-GEDCOM-into-Geni) pauses for matching/merging. Do not duplicate existing trees or overwrite silently; verify permissions and review matches with owner before irreversible merges.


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

- **`v92` (2026-12-26):** Odesa birth #300, two 1917 Weissman directory entries, Sarah Rafalowitz verso; four scans, three candidate ties, chapter #216. 393/283 unchanged; repaired missing 168 directory entries and restored mobile branch filter. Build and inline checks passed.

- **`v93` (2026-12-27):** Odesa Leyb Vaysman original birth #513, one original scan and one candidate tie, blog #217. 393 profiles/283 parents unchanged; continued Geni reconciliation separately.

- **`v94` (2026-12-27):** Second Odesa Rukhel candidate, twin birth #318/406 original; one preview and tentative tie, journal #218; corroborated Dalven origins and scoped Raff address search. 393 profiles/283 parents unchanged.

- **`v95` (2026-12-27):** original 1915 Matathia directory p1264; 1 new scan/1 unmerged neighborhood lead/1 journal; bounded Odesa, GGG and Port Washington searches. 393 profiles/283 parents unchanged.

- **`v96` (2026-12-27):** death #972 Vaysman original candidate, Matathia/Bacolas NYC marriage cluster and death/burial match, 1 scan, 2 candidate ties, #220. 393 people/283 parent entries unchanged.
