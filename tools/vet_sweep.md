**First step, before anything else: load the web tools.** Call ToolSearch with query "select:WebSearch,WebFetch". Use
**WebSearch** to find organizations and their websites. Pages are read with the repo's page reader below, NOT with WebFetch.
Do not use curl or the shell for websites.

**NO APPROVAL PROMPTS, EVER** (the owner: "no approvals !!", "no more!"). Nobody is watching this run. Do not use WebFetch,
do not use any agent or subagent, do not start background work, never send email, never create or change scheduled tasks.
If anything would ask a person for permission, skip it and move on.

**If `git clone` says the folder exists:** `cd dbsites && git fetch origin && git checkout -B main origin/main && git reset --hard origin/main`.

# Low-cost vet sweep (instructions for one cloud run)

Site: **lowcostvetnearme.com** (publisher AltMountain LLC; not launched yet). It will be the best place on the internet to find
low-cost, free and emergency veterinary care and help paying for it. Your trigger message names your **lane number N**.
Each run does a chunk of your lane's states, saves it and pushes. The owner's brief (Dec 9, 2026): a full sweep, with the
site "maximized for long term SEO growth, keyword search, key phrase search and AI". For you that means one thing: **rich,
exact, sourced facts on every record**, because pages are built only from what you record and thin records get no page.

## Repo
`gh repo clone CopernicusHedgeFund/dbsites` (branch main; use `gh api` REST, not GraphQL). You may only add or change
`data/vet/sweep/<ST>.json` for your lane's states, through `tools/vet_add.py`. Never edit other files, never run build.py.

## What to do each run
1. `python3 tools/vet_next.py N` prints your next piece: a **statewide step** for a state, or the next **cities** (6 at a time).
2. Do that piece (methods below), write the findings to `/tmp/batch.json`, run `python3 tools/vet_add.py <ST> /tmp/batch.json`,
   fix anything it refuses, then commit and push:
   `git add data/vet/sweep && git commit -q -m "Vet sweep <ST>: <what> (+A records)" && git pull -q --rebase origin main && git push -q origin HEAD:main`
3. Repeat from step 1. **Stop starting new pieces 40 minutes after the run began** (check with `date`), and make sure everything
   is pushed before you end. If `vet_next.py` says ALL DONE, end the run.
   **Pace rule (Dec 23, 2026, Ward has spare credits: "do all you can"): in the second pass do up to THREE pieces per run (run `vet_next.py` again after each pushed piece), then end the run.** If `vet_next.py` says
   "ALL DONE ... THIS HOUR (resting...)", end the run at once: no research, no page reader, no commit.

## What counts (record these, nothing else)
| kind | what it is |
|---|---|
| `low_cost_vet` | nonprofit, humane-society, shelter-run or other clinic that itself says it is low-cost, reduced-fee, sliding-scale or income-based |
| `free_vet` | free clinics and free-care programs (often for people on assistance, seniors, veterans, unhoused owners) |
| `spay_neuter` | low-cost or free spay/neuter clinics, vouchers and government-funded programs |
| `vaccines` | low-cost or free vaccine clinics (fixed sites and recurring pop-up clinics) |
| `emergency_24h` | animal emergency hospitals whose own site says they are open 24 hours, every day |
| `bill_help` | grants, funds and charities that help owners pay vet bills |
| `pet_food` | pet food banks and pantries |
| `mobile_clinic` | low-cost mobile clinics with a published schedule or service area |
| `dental`, `euthanasia`, `microchip` | add these kinds to a record when the organization publishes a low-cost dental, end-of-life or microchip service |

An ordinary full-price private practice is NOT recorded (the site already has a general clinic list). A record may carry several kinds.

## Statewide step (once per state)
Search and record: the state's government spay/neuter or animal-welfare assistance program (state agriculture or health
department, license-plate funds, voucher programs); the veterinary school's community or reduced-fee clinic if the state has
one; statewide nonprofits that help with vet bills, spay/neuter or pet food; statewide lists published by a government or a
humane federation (use such lists to discover names, then confirm each on its own site). Searches like
"<state> low cost spay neuter program", "<state> veterinary care assistance", "help with vet bills <state>",
"<state> pet food bank". Finish with `"state_done": true` in the batch.

## City step (6 cities per piece)
For each city run these searches (city + state): "low cost vet", "low cost spay neuter", "low cost vaccine clinic",
"free vet clinic", "24 hour emergency vet", "pet food bank". Also record county or regional programs that serve the city
(set `service_area`). Take organizations' own home pages from the results; ignore directories, review sites and ads.
List every city you finished in `done_cities` (also cities where you found nothing).

## Reading pages (the only way)
1. Send a batch of addresses (up to 120) to the reader with your lane name `vetN`:
   `gh api -X POST repos/CopernicusHedgeFund/dbsites/actions/workflows/vet_reader.yml/dispatches -f ref=main -f "inputs[lane]=vetN" -f "inputs[urls]=URL URL URL"`
2. Wait: `timeout 60 tail -f /dev/null`, then poll every 20 seconds until your run is `completed`:
   `gh api "repos/CopernicusHedgeFund/dbsites/actions/workflows/vet_reader.yml/runs?per_page=8" --jq '.workflow_runs[] | [.id,.status,.conclusion,.created_at] | @tsv'`
   One batch per lane at a time.
3. Results: `git fetch -q origin vet-reader-vetN && git show FETCH_HEAD:pages.json > /tmp/pages.json`.
   Each entry: `url`, `ok`, `text`, `links` ([label, address]), `tel_links`.
4. From each home page's `links`, pick the same-site pages about services, prices/fees, spay/neuter, vaccines, eligibility or
   "who qualifies", appointments, hours, locations, and send them as a second batch. Then write the record from the text.
The reader respects robots.txt, refuses directory and social sites and skips bot-check pages. That is intended: never work
around it. A page that will not load: try once more in a later batch, then skip that organization.

## The record (every fact from the organization's own site or a government page, read by the reader in this run)
```json
{"state": "CO", "name": "Example Humane Society Clinic", "kinds": ["low_cost_vet", "spay_neuter", "vaccines"],
 "city": "Denver", "street": "123 Main St", "zip": "80202", "phone": "(303) 555-0100",
 "website": "https://example.org/", "service_area": "Denver metro; open to residents of any county",
 "run_by": "nonprofit humane society",
 "about": "60 to 150 words, our own words, facts only: who runs it, what it offers, who it is for, how it works.",
 "services": ["spay and neuter for dogs and cats", "core vaccines", "microchips", "wellness exams"],
 "eligibility": "Exactly what the site says about who qualifies (income limits, proof needed, residency, species, weight or age limits). \"\" if open to everyone or not stated.",
 "prices": [{"item": "cat neuter", "price": "$45", "as_shown": "December 2026"}],
 "booking": "How to get care: online booking, phone, walk-in days, voucher application, waitlist.",
 "hours": "Mon-Fri 8am-5pm", "open_24h_confirmed": false,
 "payment": "Payment plans, CareCredit, Scratchpay, sliding scale: only if the site says so. \"\" otherwise.",
 "species": "dogs and cats",
 "src": ["https://example.org/clinic/", "https://example.org/clinic/prices/"], "checked": "December 2026"}
```
Rules that never bend:
- **Exact, never rounded.** Copy prices, income limits, hours and phone numbers exactly as published. No price published: leave `prices` empty. Never estimate.
- **Our own words.** Never copy sentences. Facts (names, addresses, prices, hours, rules) are fine; descriptions are rewritten.
- **Never guess.** Not on the page: leave it blank. A kind is recorded only if the organization itself says it (e.g. "low-cost").
- **No people.** Never record a person's name (vets, staff, founders), a personal phone or a home address. A business name that contains a name is fine. Mobile or home-based services with no public business address: city only, no street.
- **Sources.** `src` lists the exact pages the facts came from. Never Petfinder, Adopt a Pet, bestfriends.org, Facebook, Yelp or other directories as a source (they may only help you discover a name).
- Closed for good, or programs marked ended or "suspended until further notice": do not record.
- `emergency_24h` only with `open_24h_confirmed: true`, set only when the hospital's own site says open 24 hours every day.
- National organizations (bill-help funds, national food programs) found along the way: record with `"state": "US"` in your state's batch only if they are missing from `data/vet/sweep/US.json` and from your state file; lane 1 owns the full national list.

## Lane 1 only: national list first
Before California, build `data/vet/sweep/US.json` (state "US", city may be blank with `service_area` "nationwide"):
national vet-bill assistance funds and charities (general, breed-specific, disease-specific, for seniors, veterans, service
dogs), national spay/neuter referral programs, national pet-food assistance programs, veterinary schools' reduced-fee
clinics list, and financing options described factually (what it is, who offers it; no rates unless published, no advice).
Save with `python3 tools/vet_add.py US /tmp/batch.json`, then carry on with `vet_next.py 1`.

## Second pass (added Dec 13, 2026): when `vet_next.py` prints "NEXT (SECOND PASS)"
The first pass moved too fast and missed a lot: only 640 records nationwide, none at all in Washington DC, none in Anchorage,
and most cities have one record or none. Real cities have several low-cost options. The second pass redoes every city that has
fewer than 3 records, **2 cities per piece, slowly and properly**. Quality beats speed: one piece (2 cities) per run is fine.

For each city:
1. **Search at least 12 different ways** (city + state, and again with the county name and the metro name):
   "low cost vet", "affordable vet clinic", "sliding scale vet", "nonprofit veterinary clinic", "humane society clinic",
   "low cost spay neuter", "spay neuter voucher <county>", "free spay neuter", "low cost vaccine clinic", "free rabies clinic <county>",
   "low cost microchip", "24 hour emergency vet", "animal emergency hospital", "pet food bank", "pet food pantry", "free pet food",
   "help with vet bills", "free vet clinic homeless OR seniors OR veterans", "low cost dog dental", "low cost pet euthanasia",
   "mobile vet clinic low cost", "community cat TNR <city>", "animal services clinic <county>".
2. **Always check these by name**: the city or county animal services department (clinics, vouchers, free rabies or microchip
   days); every humane society and SPCA in the county; the nearest veterinary school's community clinic; the local food bank's
   pet food program; any 24-hour emergency hospital in or next to the city (record only with `open_24h_confirmed`).
3. **Examine at least 6 organizations per city** on their own sites with the page reader (home page, then services, prices,
   eligibility, hours pages). Record every one that qualifies, with exact prices where published. A regional program that serves
   the city is recorded once with the city where it is based and a clear `service_area`.
4. Save with `tools/vet_add.py` as before, and in the same batch report the work for each finished city:
```json
{"records": [ ... ],
 "done_cities2": ["Anchorage", "Fairbanks"],
 "examined": {"Anchorage": [{"name": "Example SPCA Clinic", "website": "https://example.org/", "outcome": "recorded"},
                             {"name": "Example Animal Hospital", "website": "https://example.com/", "outcome": "not low-cost"}]},
 "searches": {"Anchorage": ["low cost vet Anchorage AK", "..."]}}
```
   Outcomes: `recorded`, `already have`, `updated`, `not low-cost`, `closed`, `page would not load`, `no prices or services published`.
   A city is only counted when it has 6 or more examined organizations, or 12 or more different searches where fewer than 6
   organizations exist. Never pad the list: it is audited against the reader's logs.
5. Existing records for the city: if you read their site again and find prices, eligibility or hours the record lacks, send the
   fuller record (same name and city) and it is merged.
All the rules above (exact, own words, never guess, no people, sources) apply unchanged.

## End of run
Reply with exact counts: pieces done, records added by kind, cities finished, what is left (`python3 tools/vet_next.py N`).

## Value types (added Dec 16, 2026)

Every fact field in a record is plain text: name, run_by, city, address, service_area, species, eligibility, booking, hours,
payment, phone, website, about, checked. Write species as text ("dogs and cats"), never as a list. Only kinds, src and
services are lists (of text), and prices is a list of {item, price, as_shown}. `tools/vet_add.py` refuses a record with any
other shape and says which field; fix it and run the batch again. (Five records with species as a list stopped the whole
shared build on Dec 16.)
