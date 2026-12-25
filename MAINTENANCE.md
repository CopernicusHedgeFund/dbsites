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
- Email: Ward said on Dec 10, 2026 "why did i get this email? next time you just fix it!". Never email him about tool, approval, page-reading, build or other technical problems: fix what you can and log the rest in NOTES.md on a line starting "NEEDS ATTENTION:". Email only for a legal or money matter that only he can decide (a legal notice about the sites, a partner demanding payment). Then one short email to mckinley@copernicushedgefund.com, signed "Database sites check-up".

## Each run (rewritten Dec 10, 2026 after the Dec 9 run was cut off and saved nothing)
The Dec 9 run did everything in one long pass with a single push at the end, was cut off, and left nothing behind. So now: **small steps, and commit and push after every step.** A run that is cut off must still leave its finished steps on main. Stop starting new steps 40 minutes after you began.

Never fetch our own live sites (movingcompanylookup.com, petinsurancedatabase.com, petinsuranceforcats.com): that shows up as fake visitors in the traffic numbers. Check our pages from the files in dist_*.

0. Clone or pull https://github.com/CopernicusHedgeFund/dbsites (main). Run `python3 tools/checkup.py due`. If it prints DONE, reply "check-up already done" and end. Otherwise run `python3 tools/checkup.py next`: it lists the 4 state pages and 10 partner links for this run, and which steps this run has already saved (skip those).
1. Build check (5 minutes): run the generators (`python3 tools/mk_pet_state.py; python3 tools/mk_pet_cost.py; python3 tools/mk_cat.py; python3 tools/mk_move_guides.py; python3 tools/mk_pet_breed.py`), then `python3 build.py > /tmp/build.log 2>&1` and `python3 tools/link_check.py`. The log must end with all three "pages built" lines and the link check must show 0 broken links. Fix what is broken. Then `python3 tools/checkup.py mark build`, commit, push.
2. ONE new page, from cleared sources only. Pick the most useful of: the next breed in the Breed pages section below, a by-state question page compiled from the state facts (qpage in tools/mk_pet_state.py), a cat question (tools/mk_cat.py), a moving guide from FMCSA pages (tools/mk_move_guides.py). It must pass the content gate (350+ words, 5+ facts), answer a question a real person would search for, and not duplicate an existing page. Rebuild, check the three "pages built" lines, `python3 tools/checkup.py mark page <path>`, add a dated line to NOTES.md, commit, push. Never more than 2 new pages in one run: pages are released slowly on purpose.
3. Law check, only the 4 state pages that `checkup.py next` listed: re-open the cited official source and confirm the day counts and section numbers still match. Fix any that changed, with the new "as shown" date. Then `python3 tools/checkup.py mark law <what you found>`, commit, push. New Jersey: on or after January 1, 2027, change its page to say the law is in force and remove "/states/new-jersey/" from PENDING in tools/mk_pet_state.py (do this on the first run on or after that date, whatever the rotation says).
4. Partner links, only the 10 that `checkup.py next` listed: open each once and confirm it is still that company's page. Fix moved URLs in build.py. If a partner has closed or been acquired, remove it and note it. Then `python3 tools/checkup.py mark links <what you found>`, commit, push.
5. If time is left (under 40 minutes used): once a quarter (January, April, July, October), search for any newly enacted state pet insurance act, confirm it on the legislature's own site, and add a page with tools/mk_pet_state.py. Otherwise a second new page as in step 2.
6. Finish: `python3 tools/checkup.py done "<N> pages added, <M> updated, <B> links fixed"`, add one dated line to NOTES.md and one to the central file (Claude Doc "Database Sites: Central File", https://claude.ai/artifact/PRepFNwjH5cSKJ8jYiNVZ1), commit, push.

Reading outside web pages (known problem, Dec 10, 2026): in a scheduled run, each web page read waits for an approval, and nobody is there to give it. That is what stalled the Dec 9 run and made the Dec 10 run skip the law check and partner links. Ward was told once by email on Dec 10. Until he allows page reading for this task: try ONE page read at the start of step 3. If it does not come back within a minute, skip steps 3 and 4 without marking them, log one line in NOTES.md, and finish the run. Do NOT email him about this again, and do not build or use any other page reader to get around the approval (not the vet reader either).

Before every commit: `git pull -q --rebase origin main` first (other jobs push to this repo all day), and never commit after a build that did not print all three "pages built" lines.

If a step cannot be done safely (a source is down, a law is unclear, the build fails and the cause is not obvious), skip that step, leave the live sites as they are, log why in NOTES.md, and go on to the next step.

If a run is cut off, the next run picks up the rotation where it stopped: `checkup.py next` shows what is already saved. The same task also fires the day after (10th and 24th): `checkup.py due` prints DONE if the first run finished, and the retry ends at once; otherwise it does the check-up. Ward approved this on Dec 10, 2026.

## Standing note from Ward (Dec 1, 2026)
He is hands-off. Affiliate sign-ups wait until about February to March 2027, if traffic looks OK. Until he signs up, every partner link stays unpaid and the pages keep saying so. Do not email him unless he must act.

## Breed pages (added Dec 6, 2026)
- Pet site only. One new breed per check-up at most, in the demand order listed in NOTES.md (Dec 6 entry), and only when an open-access study under CC BY (such as a Royal Veterinary College VetCompass breed study) gives the figures. Read every figure twice, from two copies. Credit the authors and link the license on the page.
- Never put a price on a breed page. Never describe a named insurer's terms. Insurer websites and SERFF stay blocked.
- Add the breed as one entry in `tools/mk_pet_breed.py`, run it, then `python3 build.py`, and check the log ends with all three "pages built" lines before committing.

## New Jersey goes into force Jan 1, 2027 (set up Dec 25, 2026)
- tools/mk_pet_state.py now drops New Jersey from PENDING by itself from Jan 1, 2027, so the by-state question pages include it at the next build.
- The first check-up run on or after Jan 1, 2027 must also reword data/pet/pages/state-new-jersey.json: lede and the "Not in force until January 1, 2027" section now say the law is in force since January 1, 2027 (re-read P.L.2025 c.224 once to confirm nothing changed), then build and commit dist_pet.
