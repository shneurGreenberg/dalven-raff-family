# Dalven–Raff collaborative handoff • v27

Open `PROMPT-Dalven-Raff-HE.md` first; this is the copy-ready Hebrew instruction to a new AI research partner. `CHECKPOINT.md` is the detailed stopping point, and `CHECKPOINT.json` identifies the exact published source revision, regression checks, evidence counts, focus and open tasks. The ZIP is a portable copy of the user's existing public-facing site source and research data, not a second website, not a deployment credential, and not a dump of user-uploaded guest data.

## Source of truth and safe collaboration

- `site-source/` is the tracked source at the exact commit recorded in `CHECKPOINT.json`, extracted using `git archive`. No Git history, credentials, running environment, guest submissions, R2 bucket contents or local private state are included.
- Fetch the latest authorized Sites source before editing; compare its commit to the checkpoint. If a newer live version exists, merge ideas and evidence into that newer version. Do not deploy from this snapshot blindly. One publisher at a time.
- The Worker code (`site-source/worker/index.js`) contains the authoritative embedded app, HTML, data, source photos, and server-side behavior. The generated `research/` files are readable derived views. Do not mistake every graph edge for a separately proven certificate: accepted family testimony is also represented, while the possible ties and candidates remain explicitly unverified.
- Build from `site-source/` using `npm run build && npm run validate && node --check worker/index.js`. No package install is required. After editing, also parse-check each embedded inline script and perform live mobile/desktop QA.
- If you do not have authorized access to the existing ChatGPT Sites project, return the updated source archive and a diff/patch with the new checkpoint, rather than pretending to deploy or creating a duplicate public site.

## Evidence exports

- `research/people.json` (172) — searchable bilingual metadata and raw source fields.
- `research/parents.json` — accepted parent links in the current graph.
- `research/possible-ties.json`, `research/historical-candidates.json` — uncertainty, never treated as proven relationships.
- `research/research-journal.json` (99), `research/source-links.csv` (393 entries, including repeated citations) — research notes, source URLs, dates, confidence and open questions.
- `research/locations.json` (50) and `research/timeline.json` (47) — map and chronological event records.
- `research/visual-sources.json` and `research/document-previews/` (20) — exact original-document previews extracted from the current public app, and source URLs. Other family portrait images remain embedded in the code; see `portrait-references.json` for captions, provenance and identifiers. The original user-provided 53-page Mendi Koenig PDF is linked separately in the prompt/checkpoint and may be attached by the user if the receiving tool cannot read it through their Library.
- `Dalven-Raff-Research-Snapshot.json` is the same structured evidence export, small enough to upload independently when an AI does not need the full UI source. The large embedded photos and Worker are intentionally absent from that file.

## Updating the handoff

After researching and editing, update `CHECKPOINT.md`, `CHECKPOINT.json` (counts, base/new SHA, versions, checks, open leads and blocked sources), and `CHANGELOG.md`. To refresh the data export from a changed Worker, run `python export_snapshot.py site-source/worker/index.js research CHECKPOINT.json`. The extractor reads literals, not executable external source, and verifies all content counts. If the code architecture changes, update the extractor or export equivalent data rather than omitting it. Repackage with unchanged relative names, and pass the new ZIP to the next research partner. Record negative results and conflicting dates explicitly.
