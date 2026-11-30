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
