"""Breed pages for the pet site: "pet insurance for <breed>".
Health figures come only from open-access Royal Veterinary College VetCompass studies (CC BY 4.0), each read twice.
Law figures are copied from fact rows already on the site (Nebraska's Pet Insurance Act, the worked example).
No prices: we have no source we are allowed to use for a price by breed. Add a breed by adding one entry to BREEDS."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import art
CHECKED, ISO = "December 6, 2026", "2026-12-06"
LIC = "https://creativecommons.org/licenses/by/4.0/"
NE = json.loads((ROOT / "data/cat/pages/question-cat-insurance-hereditary-congenital-conditions.json").read_text())["facts"]
def ne(key): return dict(next(f for f in NE if key in f["label"].lower()))
LAW = [ne("hereditary disorder"), ne("congenital anomaly"), ne("what the insurer must disclose")]

BREEDS = [
 {"slug": "french-bulldog", "name": "French Bulldog", "plural": "French Bulldogs", "kw": "french bulldog pet insurance",
  "cite": "O'Neill DG, Baral L, Church DB, Brodbelt DC, Packer RMA. Demography and disorders of the French Bulldog population under primary veterinary care in the UK in 2013. Canine Genetics and Epidemiology 5:3 (2018)",
  "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5932866", "as_of": "UK veterinary records from 2013, study published May 3, 2018", "where": "the UK", "year": "2013",
  "n": "2,228", "any": "1,612 of 2,228 (72.4%)",
  "rows": [("Ear infection (otitis externa)", "14.0%"), ("Diarrhoea", "7.5%"), ("Conjunctivitis (eye inflammation)", "3.2%"), ("Skin fold dermatitis", "3.0%"),
           ("Prolapsed nictitans gland (often called cherry eye)", "2.6%"), ("Brachycephalic obstructive airway syndrome (BOAS), a breathing problem", "2.4%")],
  "groups": [("Skin problems, all kinds", "17.9%"), ("Gut problems, all kinds", "16.7%"), ("Ear problems, all kinds", "16.3%"), ("Upper airway problems, all kinds", "12.7%"), ("Eye problems, all kinds", "10.5%")],
  "extra": [("Median age of the dogs studied", "1.3 years")],
  "note": "The dogs in this study were young: half were 1.3 years old or younger. The authors say the pattern of problems is likely to shift as those dogs age, so these figures describe a young population, not a lifetime.",
  "top3": "ear infections (14.0%), diarrhoea (7.5%) and conjunctivitis (3.2%)"},
 {"slug": "german-shepherd", "name": "German Shepherd", "plural": "German Shepherds", "kw": "german shepherd pet insurance",
  "cite": "O'Neill DG, Coulson NR, Church DB, Brodbelt DC. Demography and disorders of German Shepherd Dogs under primary veterinary care in the UK. Canine Genetics and Epidemiology 4:7 (2017)",
  "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC5532765", "as_of": "UK veterinary records from 2013, study published 2017", "where": "the UK", "year": "2013",
  "n": "1,660", "any": "1,053 of 1,660 (63.43%)",
  "rows": [("Ear infection (otitis externa)", "7.89%"), ("Osteoarthritis", "5.54%"), ("Diarrhoea", "5.24%"), ("Overweight or obesity", "5.18%"), ("Aggression", "4.76%"), ("Hip dysplasia", "2.65%")],
  "groups": [("Bone, joint and muscle problems, all kinds", "15.24%"), ("Skin problems, all kinds", "13.98%"), ("Ear problems, all kinds", "11.14%"), ("Gut problems, all kinds", "10.24%")],
  "extra": [("Median lifespan", "10.3 years (females 11.1 years, males 9.7 years)"),
            ("Most common causes of death, where a cause was recorded", "Musculoskeletal disorder 16.3%, inability to stand 14.9%, cancer (neoplasia) 14.5%, spinal cord disorder 13.6%"),
            ("Median adult weight", "Males 40.1 kg, females 34.8 kg")],
  "note": "The study drew its health figures from a sample of 1,660 of the 12,146 German Shepherds in the database. Joint and mobility problems stand out twice: in the list of common problems and again in the causes of death.",
  "top3": "ear infections (7.89%), osteoarthritis (5.54%) and diarrhoea (5.24%)"},
 {"slug": "pug", "name": "Pug", "plural": "Pugs", "kw": "pug pet insurance",
  "cite": "O'Neill DG, Darwent EC, Church DB, Brodbelt DC. Demography and health of Pugs under primary veterinary care in England. Canine Genetics and Epidemiology 3:5 (2016)",
  "url": "https://pmc.ncbi.nlm.nih.gov/articles/PMC4903005", "as_of": "English veterinary records from 2013, study published June 10, 2016", "where": "England", "year": "2013",
  "n": "1,009", "any": "688 of 1,009 (68.19%)",
  "rows": [("Overweight or obesity", "13.18%"), ("Corneal disorder (the clear front of the eye)", "8.72%"), ("Ear infection (otitis externa)", "7.53%"), ("Anal sac impaction", "6.54%"),
           ("Periodontal (gum) disease", "6.14%"), ("Brachycephalic obstructive airway syndrome (BOAS), a breathing problem", "5.15%")],
  "groups": [("Eye problems, all kinds", "16.25%"), ("Skin problems, all kinds", "15.60%"), ("Ear problems, all kinds", "15.06%"), ("Upper airway problems, all kinds", "10.41%"), ("Problems present from birth (congenital), all kinds", "9.02%")],
  "extra": [("Median age of the dogs studied", "3.0 years"), ("Median adult weight", "9.2 kg (males 9.9 kg, females 8.2 kg)")],
  "note": "Weight was the single most common problem recorded, ahead of any eye, ear or breathing condition. Problems present from birth were recorded in 9.02% of the Pugs in one year, which is why the word congenital in a policy matters for this breed.",
  "top3": "overweight or obesity (13.18%), corneal disorders (8.72%) and ear infections (7.53%)"},
]

def page(b):
    N, P = b["name"], b["plural"]
    f = lambda label, value: {"label": label, "value": value, "source": "vetcompass_oa", "url": b["url"], "as_of": b["as_of"]}
    facts = [f(f"{P} with at least one health problem recorded in {b['year']}", b["any"])] + [f(l, v + f" of {P} in one year") for l, v in b["rows"]]
    grp = [f(l, v + f" of {P} in one year") for l, v in b["groups"]] + [f(l, v) for l, v in b["extra"]]
    others = ", ".join(f'<a href="/breeds/pet-insurance-for-{o["slug"]}/">{o["plural"]}</a>' for o in BREEDS if o is not b)
    return {"path": f"/breeds/pet-insurance-for-{b['slug']}/", "hub": "/breeds/", "keyword": b["kw"],
     "title": f"Pet Insurance for {P}: What to Check First",
     "h1": f"Pet insurance for a {N}: what to check before you buy",
     "desc": f"What vets actually recorded in {b['n']} {P}: {b['top3']}. What that means for waiting periods, preexisting conditions and hereditary exclusions before you insure one.",
     "lede": f"Before you insure a {N}, it helps to know what goes wrong most often in the breed, because the fine print of a policy is where those problems are covered or left out. This page gives the figures from a published veterinary study of {b['n']} {P} in {b['where']}, then shows which policy terms to read with those problems in mind. It gives no prices and recommends no insurer. It is general information, not veterinary or insurance advice.",
     "checked": CHECKED, "checked_iso": ISO, "crumbs": [["/breeds/", "Insurance by breed"]],
     "art": art.tiles([("paw", b["any"].split(" (")[1].rstrip(")"), f"of {P} had a problem recorded in one year"), ("heart", b["rows"][0][1], b["rows"][0][0].split(" (")[0].lower() + ", the most common"),
                       ("search", b["n"], f"{P} in the study"), ("scale", "Ask first", "are hereditary conditions excluded?")]),
     "facts_h2": f"What vets recorded in {P}", "facts": facts,
     "sections": [
      {"h2": "The bigger picture, by body system", "html": f"<p>The study also grouped every problem by the part of the body it affects. These groups count all the conditions of that kind together, so they are larger than any single diagnosis in the table above.</p><p>{b['note']}</p>", "facts": grp},
      {"h2": f"Why this matters when you insure a {N}",
       "html": f"<p>Three policy terms decide whether the problems above are paid for.</p>"
               f"<p><b>Preexisting conditions.</b> Under the state pet insurance laws we have read, a condition is preexisting if, before the policy started or during a waiting period, a vet gave advice about it, the pet was treated for it, or the records show signs or symptoms of it. A diagnosis is not needed. For a {N}, an ear infection or a note about noisy breathing in the puppy records can be enough to exclude that problem later. <a href=\"/questions/pet-insurance-preexisting-conditions-law/\">Read what counts as preexisting</a>.</p>"
               f"<p><b>Waiting periods.</b> Illness cover does not start the day you buy. Anything that shows up during the wait can be treated as preexisting. <a href=\"/questions/pet-insurance-waiting-periods-by-state/\">See the longest wait your state allows</a>.</p>"
               f"<p><b>Hereditary and congenital conditions.</b> Some problems in this breed are inherited or present from birth. State laws do not make an insurer cover them. They make the insurer tell you, before you buy, whether they are excluded. The rows below show how one state's law, Nebraska's, defines the words; the other state laws we have read use close wording.</p>", "facts": LAW},
      {"h2": "Five questions to ask before you buy",
       "html": f"<ul><li>Does this policy exclude hereditary conditions, congenital conditions, or both? Ask for the answer in writing.</li><li>How long is the waiting period for illness, and is there a separate, longer wait for any joint or ligament problem?</li><li>What in my {N}'s vet records so far could be treated as preexisting?</li><li>If a condition is covered this year, is it still covered when the policy renews? Under most of the state laws we have read it must be, with the same insurer.</li><li>Does the price go up as my dog ages or after a claim? Most of those laws require the insurer to tell you.</li></ul>"
               "<p>If you are going to insure, earlier is simpler: the fewer signs in the vet record before the policy starts, the less there is to exclude.</p>"},
      {"h2": f"What does it cost to insure a {N}?",
       "html": f"<p>This page gives no price for insuring a {N}. We do not collect quotes from insurer websites, because the website terms we have read do not allow it, and we will not estimate a figure. Insurers ask for your dog's breed, age and ZIP code when they quote, so the only real number is your own quote. Get more than one, for the same deductible, the same reimbursement percentage and the same annual limit, or the prices cannot be compared.</p><p>For one real data point on what customers pay across all breeds, see <a href=\"/questions/how-much-does-pet-insurance-cost/\">how much pet insurance costs</a>, which uses an insurer's own filings with the U.S. Securities and Exchange Commission.</p>"},
      {"h2": "Where these figures come from, and their limits",
       "html": f"<p>The health figures are from: {b['cite']}. <a href=\"{b['url']}\" rel=\"nofollow noopener\">Read the study</a>. It is an open-access article published under the <a href=\"{LIC}\" rel=\"nofollow noopener\">Creative Commons Attribution 4.0 International License</a>. We selected figures from it and restated them in plain words; the wording, the selection and any mistakes are ours, and the authors have not reviewed or endorsed this page.</p>"
               f"<p>Three limits to keep in mind. The dogs were patients of veterinary practices in {b['where']}, not the United States. Each percentage is the share of dogs with that problem recorded during one year, {b['year']}, not the chance of it over a lifetime. And a problem only counts if a vet wrote it down, so anything owners did not bring in is missing.</p>"
               f"<p>Other breeds: {others}. Or see <a href=\"/breeds/\">all breed pages</a>.</p>"}],
     "faqs": [[f"Is pet insurance worth it for a {N}?", f"That is a personal decision this site does not make for you. What the published record shows is that {b['any'].split(' (')[1].rstrip(')')} of the {P} in one veterinary study had at least one health problem recorded in a single year. Whether a policy helps depends on what it excludes, so read the hereditary, congenital and preexisting condition terms first."],
              [f"What health problems are most common in {P}?", f"In a study of {b['n']} {P} seen by vets in {b['where']} in {b['year']}, the most common were {b['top3']}."],
              [f"Does pet insurance cover hereditary conditions in {P}?", "It depends on the policy. State pet insurance laws do not require cover for hereditary or congenital conditions. They require the insurer to tell you before you buy whether the policy excludes them."]]}

for b in BREEDS:
    out = ROOT / f"data/pet/pages/breed-{b['slug']}.json"
    out.write_text(json.dumps(page(b), indent=1, ensure_ascii=False))
print(len(BREEDS), "breed pages written")
