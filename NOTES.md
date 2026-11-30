# Pet Insurance Database + Moving Company Lookup + Pet Insurance for Cats

Owner: AltMountain LLC. Domains registered Nov 30, 2026 (GoDaddy order 4231529980).
Research doc: https://claude.ai/artifact/S4uDNuK6FCceWvKYELEt2k

## Rules
- Keyword research first; each page targets one researched phrase.
- No thin pages: build.py holds back any content page under 350 words or 5 sourced facts.
- Every source needs a terms-of-use check logged in data/sources.json (verdict "cleared") before a fact can use it; the build stops otherwise.
- Exact figures, original writing, public records only. No lead forms in v1 (outbound links only).
- Counter: /api/hit.php, logs in ~/dbsites_private/{hits,hits_people,clicks}/{pet|move}/YYYY-MM-DD.log (Denver days).

## Open before launch
- Tracer sentence removed from the terms on Nov 30, 2026 (no tracers are built). Add it back only if tracers are added.
- hello@ mailboxes for both domains do not exist yet.
- Attach both domains to GoDaddy hosting; cPanel Git deployment (.cpanel.yml) like shelterdayout.
- Search Console + Bing Webmaster verification; submit sitemaps; IndexNow workflow.
- Lawyer questions: insurance referral licensing by state, TCPA if lead forms are ever added, state privacy notices.

## Moving site data (Nov 30, 2026)
- Source: FMCSA Company Census File (public, terms logged). Weekly cloud pull: .github/workflows/fmcsa_fetch.yml -> data/move/census_hhg.csv.gz
  (approved by Ward). Officer names, emails and cell numbers are never requested; sole-proprietor ("INDIVIDUAL") rows are dropped.
- movers.py decides who gets a page: household goods (+ general freight only), active authority, mover/storage word in the name,
  5 to 2,000 power units, >= 1 driver. 1,075 mover pages + 48 state pages on first build.
- Verification: every mover page's USDOT, trucks, drivers, docket and rating were compared with its source row (0 mismatches).
- After each data refresh the sites must be rebuilt (python3 build.py) and committed; not automated yet.

## Launch (Ward, Nov 30, 2026: "go live with all when your done")
Launch a site only when ALL are true: real fact pages built and verified; contact address on the site actually receives mail;
terms/privacy/disclosure match what the site really does; domain attached to GoDaddy hosting with HTTPS working; deploy from this
repo working; robots.txt and sitemap reachable; Search Console + Bing Webmaster verified and sitemaps submitted; counter logging.
Order: movingcompanylookup.com first (1,130 pages ready), petinsurancedatabase.com when it has enough fact pages, petinsuranceforcats.com
only once it has real cat-specific pages (do not launch it as six foundation pages).

## Hosting, as found on Nov 30, 2026 (GoDaddy Web Hosting Deluxe, account "philip", cPanel user pwycuxm0hcts)
- One hosting account (primary domain copernicushedgefund.com). Usage: 3.71 GB of 50 GB, 135,772 of 250,000 files.
- Shelter sites publish by ONE cron job at :37 every hour:
  cd /home/pwycuxm0hcts/repositories/shelterdayout && git pull -q origin main && cp -R dist/. public_html/shelterdayout.com/ && cp -R dist_adopt/. public_html/shelteradoption.com/
  The repo clone was made in cPanel "Git Version Control" (shell access is off). The shelter repo is public, so no key is needed.
- movingcompanylookup.com was added to the hosting on Nov 30, 2026 (no charge, no app installed). Document root: /public_html/movingcompanylookup.com
- Still to do for launch: clone dbsites in cPanel Git Version Control (needs the repo public, or a read-only deploy key: Ward to choose),
  add a cron line like the shelter one copying dist_move/. to public_html/movingcompanylookup.com/, check HTTPS, set a mail forwarder
  for hello@movingcompanylookup.com, then Search Console + Bing.
- GoDaddy's "Add Website" page: the Continue button sits under the "Contact Us" chat bubble; click the top edge of the button.

## Nov 30, 2026 (afternoon)
- movingcompanylookup.com LIVE. Repo is public; cPanel Git clone at /home/pwycuxm0hcts/repositories/dbsites; cron at :07 hourly copies dist_move. hello@ forwards to Ward. .htaccess does www/http redirects. Daily IndexNow workflow (tools/indexnow.py; add a site to LIVE only after launch).
- Graphics: art.py (original SVG, tiles, badges, bars). Numbers in graphics = the exact table figures.
- Pet state-law pages: NAIC chart (Summer 2026, research only, not cited) shows NO pet insurance act in Texas, New York, Colorado -> no pages. Acts exist in: CA, FL (done), WA, DE (done), HI, LA, ME, MD, MS, MT, NE, NH, NJ (effective 1-1-2027), OH, PA, RI, VT. Do these next; read the official code twice per state; add each official site to sources.json after checking for reuse limits. tools/mk_pet_state.py holds WA and DE.
- Search Console: property https://movingcompanylookup.com/ added, verification file in static/move/. Verify + submit sitemap, then Bing Webmaster.
- 12:45pm: pet state pages DONE: CA, FL, WA, DE, HI, MT, NH, OH, RI. STILL TO DO: LA, MD, MS, NE, NJ (effective 1-1-2027), PA, VT. Maine blocked (rights notice). Guessing official code URLs with WebFetch worked for NH/OH/RI (no search needed).
- SEO audit script idea (run after each build): dup titles/desc/H1, title <=60, desc 70-160, canonical, orphans. Nov 30 result: no dup titles/descs; mover H1 now includes city+state (was 23 dups); mover pages link to 8 related movers; pet /states/ hub has a comparison table.
- SEO backlog: city pages for movers (cities with 3+ movers, must pass the content gate); pet question pages from keyword table; company pages need cleared sources.
- Traffic email (Ward, Nov 30: "send me a email 2x a month with traffic counts charts and graphs etc, make it a fun email and PDF"): src/api/traffic.php + _traffic.php + _gh_oidc.php (GitHub identity token, audience dbsites-traffic, no stored secret); .github/workflows/traffic.yml saves data/traffic_live.json to the traffic-data branch every 6 hours and on demand; tools/report_email.py builds email.html, charts, PDF, manifest.json. A site appears in the report as live only when it is in LIVE in tools/indexnow.py. Scheduled task sends it on the 1st and 15th.
- TODO after the 1:07pm publish: run traffic.yml once (gh api -X POST repos/CopernicusHedgeFund/dbsites/actions/workflows/traffic.yml/dispatches -f ref=main) and confirm data/traffic_live.json lands on the traffic-data branch; scheduled task trig_01FWN7TdNcpRLqiYQvQQirU9 sends the report 11:37am on the 1st and 15th.
- Money watch (Ward, Nov 30): report shows income-link clicks (links with data-k), income forms sent (forms with data-k; hit.php logs only the submit, never the contents), by partner and by page, plus rate per 100 real page views. Any future affiliate link or lead form MUST carry data-k="<partner>" so it is counted.
- 1:15pm: Maryland page done (10-day cancel, prorated refund). Nebraska BLOCKED pending its site terms (footer "all rights reserved"). Pet state pages now: CA, FL, WA, DE, HI, MT, NH, OH, RI, MD (10). STILL TO DO: LA, MS (code is hosted by a vendor; check terms), NJ (effective 1-1-2027), PA, VT. Official URL patterns that work with WebFetch without a search: mgaleg.maryland.gov StatuteText?article=gin&section=19-110x; nebraskalegislature.gov/laws/statutes.php?statute=44-65xx.
- 1:20pm status: Search Console property https://movingcompanylookup.com/ VERIFIED (HTML file), sitemap.xml submitted (first status "Couldn't fetch", normal right after submit; recheck). Bing Webmaster: site added manually, "Skip & verify later"; BingSiteAuth.xml (same account code as shelter sites) pushed, verify after 2:07pm publish. Graphics + www redirect confirmed live at 1:18pm. Traffic endpoint returned 404 at 1:10pm (key-cache helper name bug, fixed in 3357a2c, live after 2:07pm): re-test. Research doc build log NOT yet updated for today's launch.
- 1:35pm: 80 city pages added to the moving site (/cities/<city>-<st>/, cities with 3+ listed movers; hub /cities/; linked from state and mover pages). Moving site now 1,210 pages. Duplicate mover H1s (same name + city) get the USDOT number.
- Vermont page done (180-day look-back, coverage start rule). Pet: 11 state pages. Remaining: LA, MS, NJ, PA; NE + ME blocked.
- Louisiana and Pennsylvania pages done. Pet: 13 state pages (CA FL WA DE HI MT NH OH RI MD VT LA PA), 23 pages. Remaining: NJ (effective 1-1-2027), MS (vendor-hosted code); NE + ME blocked.
- Pet question pages (compiled only from the state pages' own facts; regenerate with tools/mk_pet_state.py whenever a state page is added): waiting periods by state, free look/cancel by state, preexisting conditions law. Pet site: 27 pages.
- 1:40pm: petinsurancedatabase.com ATTACHED to hosting (no charge shown; docroot /home/pwycuxm0hcts/public_html/petinsurancedatabase.com), cron at :41 hourly copies dist_pet, hello@petinsurancedatabase.com forwards to Ward, dist_pet added to LIVE (IndexNow + traffic report). GoDaddy dashboard asked for sign-in again afterwards (old cPanel session cpsess6989118971 still worked). Still to do for pet: confirm live + padlock after :41, Search Console property + verification file in static/pet, Bing.
- 1:45pm: petinsurancedatabase.com LIVE over https (27 pages). Search Console: property verified (same account file), sitemap submitted (pending first read). Moving site sitemap in Search Console: Success, 1,130 pages discovered (will rise to 1,210 after the city pages are re-read). Bing Webmaster for both sites still to do after BingSiteAuth.xml is live (move at 2:07pm, pet already live at :41).
- 1:55pm (Ward: pet site 'too boring... less about public records more about helping people looking for insurance'): pet home reframed as buyer help (hero illustration, tiles, 'Four things to check before you buy', questions first), hub names changed, state pages get tiles, paw logo. Still NOT an agent: no quotes, no recommendations of a policy.
- 1:52pm: shelter sites (repo shelterdayout, commit 3fd8ceae, live after 2:37pm): Find a Vet pages now carry a free link to petinsurancedatabase.com with the relationship stated; Ward chose 'Free link to my site' after being told a paid sponsor link was the cleaner option for a charity (private-benefit point). Clicks logged to clicks_insurance/, shown in the shelter report, kept out of shelter impact. TODO: add this to the shelter central file doc and the research doc build log.
- 1:58pm: shelter sites top menu now has 'Pet insurance' -> petinsurancedatabase.com next to Find a vet (Ward asked), both sites; live after 2:37pm.
- 2:10pm: CAT SITE built for launch: fda_gov cleared (public domain per FDA website policies, read in Chrome), 2 cat pages (chronic illness; older cats) via tools/mk_cat.py, cat hero art, buyer-help home. 9 pages. dist_cat added to LIVE. Health facts only from FDA pages; no unsourced claims about cats.
- 2:08pm: petinsuranceforcats.com attached to hosting (no charge shown), cron at :43 hourly copies dist_cat, hello@ forwards to Ward. First publish 2:43pm: then confirm live + padlock, add Search Console property (same verification file is in static/cat) + sitemap, Bing.
- 2:15pm: traffic endpoint WORKS (200, live data on traffic-data branch). Fixed report crash on PHP empty arrays ([] vs {}) and zero-value chart axes. Real report builds from live data: 19 images + PDF. Day-one counts include our own test visits.
- 2:22pm: Bing Webmaster Tools: movingcompanylookup.com and petinsurancedatabase.com both VERIFIED (XML file) and sitemaps submitted (Processing). Remaining: cat site after its 2:43pm first publish (confirm live, Search Console property + sitemap, Bing add/verify/sitemap); confirm shelter-site menu link + pet graphics live; update research doc build log and shelter central file doc.
- 2:20pm: research doc build log (rev 48) and shelter central file (rev 32) updated for today. Docs update payload shape that works: {ops:[{op:insert,target:{kind:root},side:end,source:{from:{kind:inline,content:...},as:markdown}}]}. The 2:47pm follow-up only needs steps 1-4 (cat site live + Search Console + Bing; confirm pet graphics and shelter links live) and one more line in each doc.
- 2:30pm (Ward: moving site "less about public databases and more about helping people"; "make the graphics move like the shelter sites"): moving home reframed ("Hiring a mover? Check them first"), Guides first in menu and on home; 2 FMCSA-sourced guides (binding vs non-binding estimates + 110% rule; released value 60 cents/lb vs full value) via tools/mk_move_guides.py, source fmcsa_gov cleared. Moving site 1,213 pages. Hero artwork on all three sites now animates with CSS (clouds drift, sun pulses, truck bobs, road moves, heart beats, cat tail sways; off for visitors who ask for reduced motion).
- 2:40pm: 2 more FMCSA guides (scam red flags; mover won't deliver + how to complain). Moving site 1,215 pages, 4 guides.
- 2:35pm: pet cost page /questions/how-much-does-pet-insurance-cost/ built only from Trupanion SEC figures already on the company page (tools/mk_pet_cost.py; asserts the source figure so it fails if the company page changes). Searched for a government price source: none found; competitors' state price tables come from collecting insurer quotes (not allowed for us).
- 2:50pm CONFIRMED LIVE: petinsuranceforcats.com (https, 9 pages); Search Console verified + sitemap Success (9 pages); Bing verified + sitemap submitted. Pet site new artwork live and animating. ShelterAdoption shows 'Pet insurance' in the top menu and the note on /find-a-vet/ (same deploy as ShelterDayOut). All three sites: Google + Bing done. The 2:47pm follow-up has nothing left except a line in each doc.
- 3:00pm (Ward: "where are the links to make money? add them now and apply later so we get traffic and click counts"): CTA boxes on every content page. Pet + cat: "Get a quote at Trupanion / Lemonade" (plain outbound links, data-k trupanion-unpaid / lemonade-unpaid, rel nofollow, box says we are NOT paid and don't recommend one over another). Moving: "How to get moving quotes safely" button (data-k quotes-interest) to the new guide /guides/how-to-get-moving-quotes/. Beacon now counts clicks on any link with data-k (internal too). NO lead forms: collecting contact details needs a partner, a privacy notice and consent wording first. When a paid partner is signed: change the href to the affiliate link, rename the key (drop -unpaid), set affiliate=True on the page so the paid notice shows, change rel to "sponsored nofollow". Moving site 1,216 pages.
- 3:10pm (Ward: "add the partners we will use eventually for affiliate payments now... so we can track now and see what works"): CTA partners as unpaid plain links. Pet/cat: Embrace, Healthy Paws, Lemonade, Pets Best, Trupanion (alphabetical; all reported to run affiliate programs, payouts in third-party lists conflict, e.g. Embrace $5 to $36, Pets Best $3 to $35, Healthy Paws $25 to $35 per lead, Lemonade $15 to $35 or 20%: confirm on each program's own page when Ward applies). Moving: U-Haul (CJ, reported $5 to $20 per reservation) and U-Pack (CJ, reported $50 or $40 per order), plus the quotes-interest button. Keys: <partner>-unpaid. WHEN A PARTNER IS PAID: the moving home says "no ads from movers" and each box says "We are not paid for these links": both must be changed the same day, and the paid notice shown.
- 3:00pm: quote box with the partner links now also on every home page and hub page (pet 23 of 28 pages, cat 4 of 9, move 1,211 of 1,216; the rest are legal/about pages). Shelter sites: Ward had the AltMountain/founder sentence removed from the Find a Vet note (commit aa67f818 in shelterdayout); lawyer question on charity private benefit still open.
