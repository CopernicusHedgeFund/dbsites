"""Cat-site pages. Health facts come only from FDA pages read on Nov 30, 2026; legal facts are the ones on the pet site's state pages."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
CHK, ISO = "November 30, 2026", "2026-11-30"
ST = {}
for f in sorted((ROOT / "data/pet/pages").glob("state-*.json")):
    p = json.loads(f.read_text()); ST[p["path"].strip("/").split("/")[-1].replace("-", " ").title()] = p
N = len(ST)
def sf(state, *keys):
    for x in ST[state]["facts"]:
        if any(k in x["label"].lower() for k in keys):
            return x
def law(label, state, *keys):
    x = sf(state, *keys); return {"label": label, "value": x["value"], "source": x["source"], "url": x["url"], "as_of": x["as_of"]}
def fda(label, value, url):
    return {"label": label, "value": value, "source": "fda_gov", "url": url, "as_of": "FDA page as shown November 30, 2026"}
BEX = "https://www.fda.gov/animal-veterinary/cvm-updates/fda-approves-first-oral-treatment-cats-diabetes-mellitus"
VAR = "https://www.fda.gov/news-events/press-announcements/fda-conditionally-approves-first-drug-anemia-cats-chronic-kidney-disease"
SOL = "https://animaldrugsatfda.fda.gov/adafda/app/search/public/document/downloadFoi/11817"
PETSITE = "https://petinsurancedatabase.com"
def write(slug, q):
    q.update({"path": f"/questions/{slug}/", "hub": "/questions/", "checked": CHK, "checked_iso": ISO, "crumbs": [["/questions/", "Questions"]]})
    (ROOT / "data/cat/pages").mkdir(parents=True, exist_ok=True)
    (ROOT / f"data/cat/pages/question-{slug}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False))

write("cat-insurance-chronic-conditions", {
 "keyword": "cat insurance chronic conditions", "title": "Cat Insurance and Chronic Illness: Diabetes, Kidneys",
 "h1": "Cat insurance and chronic illness: diabetes, kidney disease and arthritis",
 "desc": "Why long-running illnesses matter most when you insure a cat: what the FDA has approved for feline diabetes, kidney disease and arthritis, and what state laws say about chronic and preexisting conditions.",
 "lede": "Some illnesses in cats never fully go away. Diabetes, kidney disease and arthritis are managed, often for years, not cured. Whether insurance helps with those depends on two things: when the illness first showed up, and how the policy treats chronic and preexisting conditions. This page puts the federal record on those illnesses next to what state insurance laws say. It is general information, not veterinary, insurance or legal advice.",
 "facts_h2": "The record at a glance",
 "facts": [
  fda("Diabetes in cats", "FDA says the condition often requires lifelong therapy; on December 8, 2022 it approved Bexacat (bexagliflozin tablets), the first oral drug to improve glycemic control in otherwise healthy cats with diabetes not previously treated with insulin", BEX),
  fda("Kidney disease in cats", "FDA says cats can develop chronic kidney disease at any age, that it is frequently diagnosed in older cats, and that it requires day-to-day management; on May 1, 2023 it conditionally approved Varenzin-CA1 (molidustat oral suspension), the first drug for anemia linked to the disease in cats", VAR),
  fda("Arthritis pain in cats", "On January 13, 2022 FDA approved Solensia (frunevetmab injection) for the control of pain associated with osteoarthritis in cats", SOL),
  law("Who must prove a condition is preexisting (Pennsylvania, as an example)", "Pennsylvania", "who must prove"),
  law("How far back an insurer may look (Vermont)", "Vermont", "look-back"),
  law("Waiting period for illness (Washington, as an example)", "Washington", "waiting period for illness")],
 "sections": [
  {"h2": "Why chronic illness matters when you insure a cat",
   "html": "<p>A broken leg is treated and finished. Diabetes and kidney disease are not. The FDA describes feline diabetes as a condition that often requires lifelong therapy, and describes chronic kidney disease as one that requires day-to-day management and is frequently diagnosed in older cats. That means years of vet visits, tests and medicine, not one bill.</p>"
           "<p>The federal record also shows how recent some of the treatments are. The first oral diabetes drug for cats was approved on December 8, 2022. The first drug for anemia linked to kidney disease in cats was conditionally approved on May 1, 2023. A treatment for arthritis pain in cats, which FDA described as the first monoclonal antibody drug it had approved for any animal species, was approved on January 13, 2022.</p>"},
  {"h2": "Timing decides almost everything",
   "html": f"<p>Almost every pet insurance policy excludes preexisting conditions, and state laws allow that. Under the laws we have read in {N} states, a condition can be preexisting if, before the policy started or during its waiting period, a vet gave advice about it, the cat was treated for it, or records show signs or symptoms directly related to it. A diagnosis is not required.</p>"
           "<p>So for a chronic illness the order of events matters more than anything else. If your cat is insured first and becomes diabetic later, the illness began under the policy. If the signs are in the vet's notes before the policy began, expect the insurer to treat it as preexisting. Vermont limits how far back an insurer may look to 180 days before the policy's effective date. Most states set no limit.</p>"},
  {"h2": "What protects you once your cat is covered",
   "html": "<p>Three rules in these state laws matter for a long illness. First, the insurer has the burden of proving that a preexisting condition exclusion applies. Second, in most of these laws a condition that was covered under your policy cannot be treated as preexisting when that policy renews, which is exactly the situation of a cat with a lifelong illness. Third, several of the laws bar the insurer from requiring a vet examination in order to renew.</p>"
           "<p>These laws generally define a chronic condition as one that can be treated or managed but not cured, and they require the insurer to tell you before you buy whether the policy excludes chronic conditions. Look for that line in the disclosure document. A policy that excludes chronic conditions outright would do little for the illnesses on this page.</p>"
           "<p>One thing to remember: these protections attach to renewing the same policy. Changing to a different insurer starts again, and an illness your old policy covered can be preexisting to the new one.</p>"},
  {"h2": "Read the rules for your state",
   "html": f'<p>Rules differ by state. Our sister site explains each state\'s law in plain words: <a href="{PETSITE}/states/">your rights by state</a>, <a href="{PETSITE}/questions/pet-insurance-preexisting-conditions-law/">preexisting conditions</a> and <a href="{PETSITE}/questions/pet-insurance-waiting-periods-by-state/">waiting periods</a>.</p>'}],
 "faqs": [["Does cat insurance cover diabetes or kidney disease?", "It depends on the policy and on timing. If signs of the illness are in your cat's vet records before the policy starts or during the waiting period, state laws let the insurer treat it as preexisting. Check whether the policy excludes chronic conditions; insurers must disclose that."],
          ["If my cat develops a chronic illness while insured, can it be excluded at renewal?", "Under most of the state pet insurance laws we have read, a condition that was covered under your policy cannot be treated as preexisting when that policy renews."],
          ["Who has to prove my cat's condition was preexisting?", "The insurer, under the state pet insurance laws listed on our sister site."]]})

write("insuring-an-older-cat", {
 "keyword": "pet insurance for older cats", "title": "Pet Insurance for Older Cats: What to Check First",
 "h1": "Pet insurance for older cats: what to check before you buy",
 "desc": "Insuring a senior cat: why age and vet history matter, what insurers must tell you about age-based price rises, and the state rules on waiting periods and renewals.",
 "lede": "You can often still insure an older cat, but age changes what the policy is worth. An older cat has a longer vet history, which is where preexisting conditions come from, and insurers may raise the price as a cat ages. This page sets out what the law makes insurers tell you and what to look for. It is general information, not veterinary, insurance or legal advice.",
 "facts_h2": "What the record says",
 "facts": [
  fda("Kidney disease and age", "FDA says cats can develop chronic kidney disease at any age, but it is frequently diagnosed in older cats", VAR),
  fda("Arthritis in cats", "On January 13, 2022 FDA approved Solensia (frunevetmab injection) for the control of pain associated with osteoarthritis in cats", SOL),
  law("Waiting period for illness (Florida, as an example)", "Florida", "waiting period for illness"),
  law("Days to change your mind (Maryland, the shortest we have read)", "Maryland", "right to cancel"),
  law("Days to change your mind (Pennsylvania, as an example of 30 days)", "Pennsylvania", "free look period"),
  law("Exam to renew (Vermont, as an example)", "Vermont", "exam to renew")],
 "sections": [
  {"h2": "Age-based pricing has to be disclosed",
   "html": f"<p>Most of the {N} state pet insurance laws we have read require an insurer to tell you, before you buy, whether it reduces coverage or raises premiums based on the age of the covered pet. They require the same disclosure for your claim history and for a change in where you live. So the question to ask of any policy for an older cat is direct: does the price go up with age, and by how much each year? The answer has to be in the disclosure document.</p>"},
  {"h2": "A longer vet history means more that can be excluded",
   "html": "<p>Under these laws a condition can count as preexisting if a vet gave advice about it, treated it, or recorded signs or symptoms of it before the policy began or during the waiting period. A twelve-year-old cat simply has more years of records than a two-year-old. Before you buy, ask your vet for your cat's records and read them the way an insurer would.</p>"
           "<p>This matters most for the illnesses that turn up in later life. The FDA notes that chronic kidney disease, while possible at any age, is frequently diagnosed in older cats. If kidney values were already flagged in an old blood test, an insurer may treat kidney disease as preexisting. The insurer has the burden of proving the exclusion applies, but the records are what it will use.</p>"},
  {"h2": "Waiting periods and the start-up exam",
   "html": "<p>In the states with these laws, a policy may not make you wait for accident coverage, and may make you wait no more than 30 days for illness. Most of these laws also let you waive the waiting period by having your cat examined by a vet. For an older cat, think about that carefully. The laws require insurers to warn you that the records from that examination can lead to a preexisting condition exclusion. An exam that finds nothing helps you; an exam that finds early signs of something does not.</p>"},
  {"h2": "Use the free look, and protect the renewal",
   "html": "<p>A new policy can be sent back for a refund within a set number of days: 10 days in Maryland, 15 in several states and 30 in most of the others we have read, as long as no claim has been filed. Use that time to read the exclusions and the age-pricing disclosure with your cat's records beside you.</p>"
           "<p>Once you have a policy that covers your older cat, the renewal is worth protecting. Under most of these laws a condition covered by your policy cannot be treated as preexisting when it renews, and several bar the insurer from requiring an exam to renew. Those protections do not follow you to a new insurer.</p>"
           f'<p>For the rules in your own state, see <a href="{PETSITE}/states/">your rights by state</a> and <a href="{PETSITE}/questions/pet-insurance-free-look-period-by-state/">days to cancel by state</a> on our sister site.</p>'}],
 "faqs": [["Can I get pet insurance for an older cat?", "Often yes, but each insurer sets its own age limits in its policy. What state laws add is disclosure: the insurer must tell you whether it raises premiums or reduces coverage based on your cat's age."],
          ["Will my older cat's existing problems be covered?", "Usually not. Conditions that appear in the vet records before the policy starts, or during the waiting period, can be excluded as preexisting. The insurer has to prove the exclusion applies."],
          ["Should I get a vet exam to skip the waiting period?", "It can remove the wait, but the law requires insurers to tell you that the exam's records may lead to a preexisting condition exclusion. Weigh that for an older cat."]]})
print("cat pages written")
