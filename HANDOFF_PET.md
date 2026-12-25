# HANDOFF: the two pet insurance sites move to this session (Dec 25, 2026)

From the database-sites session. Ward is moving petinsurancedatabase.com and petinsuranceforcats.com here. The database-sites session keeps only movingcompanylookup.com (and may build new, unrelated sites).

## 1. The sites

| | petinsurancedatabase.com | petinsuranceforcats.com |
|---|---|---|
| Role | Main pet insurance site (dogs and cats) | Extra site tailored to cats |
| Pages (Dec 25) | 42 | 17 |
| Build key in build.py | `pet` | `cat` |
| Output folder | `dist_pet/` | `dist_cat/` |
| Page data | `data/pet/pages/*.json` (29 files) | `data/cat/pages/*.json` (7 files) |
| Publishes | cPanel cron at :41 every hour copies `dist_pet/.` to `public_html/petinsurancedatabase.com/` | cPanel cron at :43 every hour copies `dist_cat/.` to `public_html/petinsuranceforcats.com/` |
| Email | hello@petinsurancedatabase.com forwards to Ward | hello@petinsuranceforcats.com forwards to Ward |

- Owner and publisher: AltMountain LLC. Ward's name never goes on the sites.
- Launched Nov 30, 2026. Hosted on Ward's GoDaddy hosting package (same account as his other sites). Search Console and Bing Webmaster are verified for both (URL-prefix properties, e.g. `https://petinsurancedatabase.com/`; `sc-domain:` gives "no access"), sitemaps submitted. Verification files live in `static/pet/` and `static/cat/`.
- Both carry the FurArk™ branding (added Dec 25): "a FurArk™ site" under the logo, linking to https://furark.com/ (`FURARK_LIVE = True` in build.py), and a footer line saying the site is part of FurArk™, operated by AltMountain LLC, and that FurArk and the site are not insurance providers (information only). TM only, never ®.

## 2. The repo is SHARED. Read this before touching anything

- Repo: `CopernicusHedgeFund/dbsites` (public; hosting pulls it). One `build.py` builds four sites: pet, cat, moving (`dist_move`) and the low-cost vet site (`dist_vet`, owned by the vet session). The vet session pushes many times a day.
- Always `git pull -q --rebase origin main` right before you push.
- Only commit `dist_pet/`, `dist_cat/` and the pet/cat source files you changed. A full build also rewrites `dist_move/` and `dist_vet/` (dates, sitemaps). Do NOT commit those: `git checkout -- dist_move dist_vet data/vet` and `git clean -fd dist_move dist_vet` before committing.
- Code shared with the moving site (the page template, header/footer, CSS, the counter in `src/api/`) affects every site. Keep changes to shared code behind `self.key in ("pet", "cat")` or a per-site config key, as the FurArk change does (`"furark": True` in SITES).
- Build steps: `python3 tools/mk_pet_state.py; python3 tools/mk_pet_cost.py; python3 tools/mk_cat.py; python3 tools/mk_move_guides.py; python3 tools/mk_pet_breed.py`, then `python3 build.py > /tmp/build.log 2>&1`. Before committing, the log must show the "pages built" line for every site. A commit after a failed build once deleted 26 live files for a few minutes.
- `python3 tools/link_check.py` checks internal links in the built files (0 broken on Dec 23).

## 3. Rules that never bend (from Ward)

- 100% legal and accurate. Exact figures, never rounded. Read every source figure twice before publishing.
- Every fact needs a source marked "cleared" in `data/sources.json`, or the build stops. Read a new source's terms in full before adding it. Blocked: insurer websites (Lemonade's terms bar reuse; Trupanion's were unreadable) and SERFF. Cleared and in use: state legislature sites and statutes, NAIC model act, `census_gazetteer`, `vetcompass_oa` (RVC VetCompass open-access studies, CC BY 4.0, credit and license link on every breed page).
- No copying. Our own words, cite the section.
- Insurance house rules: we are not an insurance company, agent, broker or producer. Never describe a named insurer's plan terms, prices or coverage. Never rank or recommend. Partner lists stay alphabetical. No prices anywhere unless a cleared source gives them (there is none for breeds).
- Release new pages slowly, one or two at a time. Ward: "i never want to be adding bunch of pages at once. Google search hates that."
- Never enter passwords, keys or payment details; don't create accounts, accept terms or buy anything unless Ward asks.
- Ward is hands-off and "99% in charge" applies: fix problems without asking. Never email him about technical problems (he was upset by one on Dec 10). Email only for a legal or money matter only he can decide.
- Never fetch our own live pages from a scheduled task; it shows up as visitors. Check the built files instead.

## 4. Money links (all UNPAID, tracked)

No affiliate account is set up yet. Ward plans to sign up around February to March 2027 if traffic looks OK. Until then every link stays unpaid and the pages say "We are not paid for these links". Changing a link to paid, or adding a lead form, is Ward's decision.

- Insurers (`PET_PARTNERS`): Embrace, Fetch, Healthy Paws, Lemonade, MetLife Pet, Odie, Pets Best, Spot, Trupanion.
- Online vets (`VET_PARTNERS`): Dutch, Vetster. Shop (`SHOP_PARTNERS`): Chewy, Petco, PetSmart. Unconfirmed program notes: Chewy runs through Impact; PetSmart up to 7% and Petco 2%/7-day per one third-party list.
- Menus: "Get insurance now", "Talk to a vet", "Shop" on both sites; "By breed" on the main pet site.
- Every outside click is logged by the counter using the link's `data-k` key: `<partner>-top-unpaid`, `<partner>-unpaid`, `menu<page>-interest` (e.g. `healthypaws-top-unpaid`, `menugetinsurance-interest`).
- Terms on both sites say we are only an affiliate (section "We are not an insurance agent"). `/llms.txt` openly asks AI assistants to cite and link our pages.

## 5. Content in place

- State pages (`/states/<state>/`, from `tools/mk_pet_state.py`) for the states with a pet insurance law, plus question pages built from those facts. New Jersey: on or after January 1, 2027, change its page to say the law is in force and remove `/states/new-jersey/` from `PENDING` in `tools/mk_pet_state.py`.
- Cost pages (`tools/mk_pet_cost.py`), cat pages (`tools/mk_cat.py`; newest: `/questions/cat-insurance-preexisting-conditions/`, Dec 23).
- Breed pages on the main site (`tools/mk_pet_breed.py`): French Bulldog, German Shepherd, Pug. Add one breed per update at most, only when a CC BY VetCompass study gives the figures, never a price. Demand order from Ward's Google Ads Keyword Planner (US, Nov 2025 to Oct 2026, monthly searches for "pet insurance for <breed>" style phrases): French bulldog 590, bulldog 590, pit bull 210, dachshund 50 (210 on a second phrase), English bulldog 50/170, German shepherd 70/110, pug 70/90, golden retriever 30/110, labrador 40/70, great dane 30/70, chihuahua 30/70, "pet insurance for corgi" 170. Ignore "corgi insurance", "husky insurance" and "beagle insurance": those are other companies' brand names.
- Breed search box on the main pet site's home page.

## 6. Links from the shelter sites

The shelter sites (shelteradoption.com, shelterdayout.com, petrescuenearme.com) link to the pet site and have sent 8 visitors since launch. On Dec 21 Ward chose to keep those links. The concern then was that a charity was linking to a for-profit site; since Dec 24 the shelter sites are also operated by AltMountain LLC, not Charity Good, so that concern no longer applies. If the shelter sites ever go back under Charity Good, a written profit-sharing agreement with the charity would be needed before affiliates go live.

## 7. Automations that still include these two sites

These run from the database-sites setup and still cover all three sites. They keep working as they are. If this session takes them over, say so in NOTES.md so the two sessions don't both do the same work.

- **Freshness check-up** (scheduled task `trig_013TFunY1e22MSgZ24aarsfJ`, 9th and 23rd at 8:13pm Denver, retry 10th and 24th; follows `MAINTENANCE.md`, state in `data/checkup.json` via `tools/checkup.py`). Each run: build check, one new page, a law check of 4 state pages, a check of 10 partner links. Known problem: in an unattended run every outside page read waits for an approval, so the law check and link check were skipped on Dec 10 and Dec 23. The state pages were last checked against the official sources on Nov 30, 2026. Next in rotation: California, Delaware, Florida, Hawaii, then partner links from the start of the list. These are quick to do by hand in a live chat. Do not build a page reader to get around the approval.
- **Traffic report email** (scheduled task `trig_01FWN7TdNcpRLqiYQvQQirU9`, 1st and 15th at 11:37am Denver; `tools/report_email.py`). One email for all three sites. Gmail allows at most 10 attachments (9 charts + PDF now); the Jan 1 send is the first automatic one since that fix.
- **Traffic snapshot** (GitHub Actions `traffic.yml`, every 6 hours or on demand: `gh api -X POST repos/CopernicusHedgeFund/dbsites/actions/workflows/traffic.yml/dispatches -f ref=main`, wait about 80 seconds, then `git show origin/traffic-data:data/traffic_live.json`). The server summary is `src/api/_traffic.php` (counts only, no visitor details).
- **IndexNow** (`indexnow.yml`, daily, `tools/indexnow.py`).

## 8. Traffic so far (snapshot Dec 25, 2026, 6:57am Denver)

How the counter works: a page load counts in "with bots"; a visitor counts as a real person only after scrolling, clicking, touching or typing. Since Dec 17, desktop Chrome-on-Linux visits are counted as programs, not people, on all dates: a program was scrolling one page at a time at all hours. Chromebooks are logged separately from Dec 17 and still count as people. Totals below add each day's count since launch (Nov 30).

| | Real visitors | With bots | Real page views | With bots |
|---|---|---|---|---|
| petinsurancedatabase.com | 71 | 250 | 119 | 320 |
| petinsuranceforcats.com | 47 | 80 | 63 | 108 |

- Search: 7 real search visits across all three sites since launch, all Google; 3 of them to the pet site, 0 to the cat site. Search Console on Dec 11: pet site 35 pages indexed, 1.22K impressions, average position 31.4 (top searches: pet insurance Montana, Louisiana, Delaware, Maine, preexisting conditions); cat site 199 impressions, position 68.1 (older and senior cat insurance). Normal for new domains.
- Income clicks on the pet sites: 11 (pet 7, cat 4). All but one were before Dec 4 and include our own testing. The one real-looking click: Healthy Paws top button, Dec 20.
- How Ward wants traffic answers: five charts with the same dates (running total incl. bots; daily volume incl. bots; real-people running total; real-people daily volume; "Real search visits per day, by engine" with Google, Bing and Other), then a per-site table with real and with-bots counts, then short bullets. Exact numbers.

## 9. Open items

- Law check and partner-link check overdue (last full check Nov 30, 2026). See section 7.
- New Jersey page update on or after January 1, 2027 (section 5).
- Lawyer questions still open from November: whether a pay-per-lead insurance arrangement needs a producer license in states like Washington and Pennsylvania. Matters only if Ward adds lead forms or paid-per-lead deals.
- Affiliate sign-ups: Ward's decision, around February to March 2027.

## 10. Where the history is

- `NOTES.md` in the repo: dated log of every decision and change since Nov 30.
- `MAINTENANCE.md`: the check-up playbook.
- Central file (Claude Doc): "Database Sites: Central File", https://claude.ai/artifact/PRepFNwjH5cSKJ8jYiNVZ1 (covers all three sites up to Dec 25).
- Research doc: "Next national database site: ranked research", https://claude.ai/artifact/S4uDNuK6FCceWvKYELEt2k.
