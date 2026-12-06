# Keeping the three sites fresh (runs twice a month, unattended)

Sites: movingcompanylookup.com, petinsurancedatabase.com, petinsuranceforcats.com. Publisher: AltMountain LLC. Owner: Ward (hands-off).
Read NOTES.md first: it is the running log and holds every decision. Add a dated line to NOTES.md for everything you change.

## Rules that never bend
- Legal and accurate. Exact figures, never rounded. Every fact needs a source listed as "cleared" in data/sources.json; the build stops otherwise.
- Read each source page twice (two separate fetches with different questions) before publishing a number or a rule. If two reads disagree, read a third time or leave the point out.
- New source site: read its terms or disclaimer page in full first, then add it to data/sources.json with the reasoning. If the terms forbid reuse, do not use it.
- No copying. Write summaries in our own words and cite the section. Never scrape insurer or mover websites for prices or plan terms.
- Insurance house rules (see the Terms page section "We are not an insurance agent"): never describe a named insurer's plan terms, prices or coverage; never rank or recommend; lists stay alphabetical.
- Ward's name never goes on the sites.
- Never enter passwords, keys or payment details. Do not create accounts, accept terms or buy anything.
- Do not change partner links from unpaid to paid, and do not add lead forms. Those are Ward's decisions.
- Email Ward (mckinley@copernicushedgefund.com) ONLY if something needs his decision or action. One short email, signed Philip "Ward" McKinley III is NOT needed: sign it "Database sites check-up". If nothing needs him, send nothing.

## Each run
1. Clone or pull https://github.com/CopernicusHedgeFund/dbsites (main). Run `python3 build.py` once to confirm it builds.
2. Law check (pet): for each state page in data/pet/pages/state-*.json, re-open the cited official source and confirm the day counts and section numbers still match. Fix any that changed, with the new "as shown" date. Check whether any state has enacted a new pet insurance act since the last run (search, then confirm on the legislature's own site) and add a page for it with tools/mk_pet_state.py, following the existing entries. New Jersey: on or after January 1, 2027, change its page to say the law is in force and remove "/states/new-jersey/" from PENDING in tools/mk_pet_state.py.
3. Add content: 2 to 4 new pages per run, from cleared sources only. Good candidates: more by-state question pages compiled from the state facts (qpage in tools/mk_pet_state.py), more cat questions (tools/mk_cat.py), more moving guides from FMCSA pages (tools/mk_move_guides.py). Every page must pass the content gate (350+ words, 5+ facts) and answer a question a real person would search for. Do not write filler and do not duplicate an existing page's topic.
4. Link check: confirm every partner link in build.py (PET_PARTNERS, VET_PARTNERS, MOVE_*) still opens the right company's page, and every source URL in data/*/pages/*.json still loads. Fix moved URLs. If a partner has closed or been acquired, remove it and note it.
5. Rebuild: run the generators (`python3 tools/mk_pet_state.py; python3 tools/mk_pet_cost.py; python3 tools/mk_cat.py; python3 tools/mk_move_guides.py`), then `python3 build.py`. It must finish with 0 errors. Check there are no broken internal links.
6. Commit with a clear message and push to main. Hosting copies the new version to each site within the hour. The daily IndexNow job tells search engines.
7. Update NOTES.md and the central file (Claude Doc "Database Sites: Central File", https://claude.ai/artifact/PRepFNwjH5cSKJ8jYiNVZ1) with one dated line saying what changed.

If a step cannot be done safely (a source is down, a law is unclear, the build fails and the cause is not obvious), skip that step, leave the live sites as they are, and log why in NOTES.md.

## Standing note from Ward (Dec 1, 2026)
He is hands-off. Affiliate sign-ups wait until about February to March 2027, if traffic looks OK. Until he signs up, every partner link stays unpaid and the pages keep saying so. Do not email him unless he must act.

## Breed pages (added Dec 6, 2026)
- Pet site only. One new breed per check-up at most, in the demand order listed in NOTES.md (Dec 6 entry), and only when an open-access study under CC BY (such as a Royal Veterinary College VetCompass breed study) gives the figures. Read every figure twice, from two copies. Credit the authors and link the license on the page.
- Never put a price on a breed page. Never describe a named insurer's terms. Insurer websites and SERFF stay blocked.
- Add the breed as one entry in `tools/mk_pet_breed.py`, run it, then `python3 build.py`, and check the log ends with all three "pages built" lines before committing.
