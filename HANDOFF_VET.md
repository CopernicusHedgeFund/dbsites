# HANDOFF: lowcostvetnearme.com moves to the FurArk session (Dec 25, 2026)

Ward is moving the low-cost vet site to the session that runs the shelter, rescue, FurArk and pet insurance sites. Everything below comes from this repo (`CopernicusHedgeFund/dbsites`) as of Dec 25, 2026, 11:45am Denver. Check NOTES.md and the git log for anything newer.

## 1. The site

- Domain: lowcostvetnearme.com (Ward bought it Dec 9, 2026). petvetdirectory.com is a spare, not forwarded.
- Owner: AltMountain LLC, for-profit. Part of FurArk™ (header line "a FurArk™ site" linking to furark.com, footer with the vet-advice disclaimer, TM never ®).
- Focus (Ward): low-cost care first (low-cost and nonprofit clinics, spay/neuter, vaccine clinics, 24-hour emergency, help with vet bills, pet food banks), full vet directory behind it.
- Status: **LAUNCHED Dec 25, 2026** on Ward's go (see NOTES.md). Weekly gated release runs on its own.
- Hosting: attached to Ward's GoDaddy hosting Dec 9 (empty folder, nothing deployed). No cron yet.

## 2. How it is built

- Shared repo with movingcompanylookup.com and the two pet insurance sites. Site key `vet` in `SITES` in build.py; page code in `vet.py`; output `dist_vet/`.
- Build just this site: `python3 -c "import build; build.Site('vet').build()"`. A full `python3 build.py` builds all four; check every "pages built" line before committing.
- Always `git pull -q --rebase origin main` before pushing. Commit only `dist_vet/`, `vet.py`, `data/vet/` and `tools/vet_*` files; never `dist_move/` (the database-sites session) or stray rebuilds of the other sites.
- Pages (Dec 25 build): about 3,470: one page per program (`/clinic/<slug>/`), city pages (`/<state>/<city>/`, need 2+ programs or 1 program + 3 clinics), 51 state pages, 11 type hubs plus type-by-state pages, guides, a national "help with vet bills" hub, about and legal pages. Content gate: 350 words and 5 facts; the Wyoming state page is held back as thin.
- Animated graphics (CSS only, off for reduced-motion visitors). `og.png` is still a copy of the pet site's: make its own.
- Terms have a "We are not a veterinary clinic" section; the disclosure page says no paid listings.

## 3. Data

- **Low-cost sweep data** (the site's own pages): `data/vet/sweep/<ST>.json`, 2,354 program records as of Dec 25. Every record is checked by `tools/vet_add.py` before it is saved, including value types (species etc. must be text; a list stopped the whole shared build on Dec 16). Lane instructions: `tools/vet_sweep.md`. Next work: `python3 tools/vet_next.py N`.
- Rules for the sweep: government pages and each organization's own site only; prices only where the organization publishes them, with the date; no people's names or home addresses; respect robots.txt and terms; never Petfinder, Adopt a Pet or bestfriends.org.
- **General clinic list**: `data/vet/clinics/` (12,452 clinics after de-duplication), copied from the shelterdayout repo's Find a Vet data (OpenStreetMap under ODbL, credit line on the pages, plus own-site or state-board records for 34 states). It appears only inside city pages.
- Price tables use only flat published prices (cat neuter, cat spay, rabies, microchip), exact medians.
- Keyword targets (Ward's Google Ads Keyword Planner, US, Nov 2025 to Oct 2026, monthly): cheap vet near me 49,500; low cost vet near me 40,500; low cost vet clinic near me 40,500; affordable vet near me 22,200; low cost spay and neuter near me 27,100; low cost vaccinations for dogs near me 12,100; emergency vet near me 450,000; 24 hour vet near me 40,500; free vet clinic near me 8,100; help with vet bills 2,400; pet food pantry near me 2,900; mobile vet near me 22,200. Full table in `tools/vet_plan.md`.

## 4. The sweep tasks (still running)

16 hourly scheduled tasks on claude-sonnet-5-5 (Ward: high-volume tasks must not use Fable), auto approval, created Dec 9:
1 trig_01MY2VX8HwivDMDXHB8VRDgo, 2 trig_017tZJYnSB7NbUST6JksxbCu, 3 trig_01PKcfBmcAg8eBB8YbMqPazm, 4 trig_01TewZb8yuLz3arP7XatmMgb, 5 trig_016GRMGG83GhykHbfCbYoRoh, 6 trig_01NtaQXBJeGZUXch8A5oy4zP, 7 trig_01BKPLv2kiLVddk27Fj27KtM, 8 trig_01T2QY7NKuBHLMUXmKmQXbAH, 9 trig_01AkWexG5eQ2qmTQHB5yBf8j, 10 trig_019R2BUHX2MywUYqmWy6DRCX, 11 trig_01Xyc3XZarkCpykmxxvteutT, 12 trig_013XTAqqmxd74Ri9oRNhP5KZ, 13 trig_01BdDDnJLaJA7xioKoQSwekZ, 14 trig_01QEggnJc9aLDuBKmwurzE5g, 15 trig_01HDxXq8Cn6dDpWXm5JJwUGo, 16 trig_01UJcTMEmeEpNAV8rZcYaitX.
- State lanes are in `data/vet/lanes.json`. Speed is set in `data/vet/pace.json` (`every_hours`: 1 = full speed, 3 = each lane works one hour in three; Ward slowed it on Dec 15 to save credits; it is 1 now).
- Pass 1 finished Dec 9 (640 records). Pass 2 (cities with fewer than 3 records; a city counts only after 6+ organizations examined or 12+ searches) is still running.
- Switch all 16 off when every lane reports ALL DONE.
- Pages are read through `tools/vet_reader.py` and `.github/workflows/vet_reader.yml`.

## 5. Launch plan (Ward's rules, Dec 23)

Lesson from petrescuenearme.com and shelteradoption.com: both were pushed down by Google site-wide about five days after launching every page at once. So this site launches small:
- `data/vet/release.json` lists the listing pages Google may index. Launch set: 96 core pages (home, state pages, type hubs, guides, trust pages) + the 200 richest listing pages = 296 indexable pages. All other listing pages are built but noindex and left out of the sitemap.
- After launch, weekly: `python3 tools/vet_release.py 100`, rebuild, push. Pause releases if Search Console's "Crawled/Discovered - currently not indexed" grows. Never release a page under 250 words.

**Still to do before launch:**
1. Keyword-check each page type's title phrase in Ward's Google Ads Keyword Planner.
2. About page with methodology and corrections; check the Organization and Breadcrumb structured data; robots.txt open to AI crawlers; sitemaps split by page type; Search Console and Bing set up before launch; 301 for any second domain.
3. Launch switches: cPanel cron copying `dist_vet/.` to the site's folder (the other sites use :07 move, :41 pet, :43 cat; pick a free minute); hello@lowcostvetnearme.com forwarder; add the site to `tools/indexnow.py` LIVE and to the counter in `src/api/_traffic.php`.
4. First links: from the other FurArk sites, a data story, and a "you're listed" badge for listed programs.
5. Income links (online vet, insurance, shop) are not added yet. Keep them unpaid and tracked like the pet sites until Ward signs up for affiliates.
6. **Ward's decision:** the general clinic list is the same data as the shelter sites' Find a Vet pages. Is that distinct enough for Google? (The site's own pages use the sweep data; the shared list shows only inside city pages.)

## 6. Rules from Ward that apply here

100% legal; exact figures, never rounded; own words, no copying; information only, not veterinary advice; release pages slowly; never enter passwords, keys or payment details, create accounts or buy anything unless he asks; he is hands-off and wants problems fixed without being asked; no emails about technical problems.

## 7. History

`NOTES.md` (search "vet"), `tools/vet_plan.md`, `tools/vet_sweep.md`, and the git log (`git log -- vet.py data/vet tools/vet_*`).
