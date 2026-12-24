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
NE4 = "https://nebraskalegislature.gov/laws/statutes.php?statute=44-6504"
NE5 = "https://nebraskalegislature.gov/laws/statutes.php?statute=44-6505"
NE7 = "https://nebraskalegislature.gov/laws/statutes.php?statute=44-6507"
def ne(label, value, url):
    return {"label": label, "value": value, "source": "ne_statutes", "url": url, "as_of": "Nebraska Revised Statutes online as shown November 30, 2026"}

write("cat-insurance-hereditary-congenital-conditions", {
 "keyword": "cat insurance hereditary conditions", "title": "Cat Insurance and Hereditary or Congenital Conditions",
 "h1": "Cat insurance and hereditary or congenital conditions: what the law makes insurers tell you",
 "desc": "What hereditary, congenital and chronic mean in pet insurance law, why they matter for a cat, and the disclosure an insurer must give you before you buy.",
 "lede": "Some cats are born with a problem, or inherit one that shows up years later. Whether a policy pays for it is one of the biggest differences between pet insurance policies, and it is easy to miss. State pet insurance laws do not force insurers to cover these conditions. What they do is define the words and make the insurer tell you, before you buy, whether they are excluded. This page uses Nebraska's Pet Insurance Act as the worked example, because its wording is close to the other state pet insurance laws we have read. It is general information, not veterinary, insurance or legal advice.",
 "facts_h2": "The legal definitions (Nebraska, as an example)",
 "facts": [
  ne("Hereditary disorder", "An abnormality that is genetically transmitted from parent to offspring and may cause illness or disease (section 44-6504(3))", NE4),
  ne("Congenital anomaly or disorder", "A condition present from birth, whether inherited or caused by the environment, that may cause or contribute to illness or disease (section 44-6504(2))", NE4),
  ne("Chronic condition", "A condition that can be treated or managed, but not cured (section 44-6504(1))", NE4),
  ne("What the insurer must disclose", "Whether the policy excludes coverage for a preexisting condition, a hereditary condition, a congenital anomaly or disorder, or a chronic condition (section 44-6505(1)(a))", NE5),
  ne("Where the disclosures must be", "In a separate document titled \"Insurer Disclosure of Important Policy Provisions\", linked clearly from the main page of the insurer's or program administrator's website and given to the consumer (section 44-6505(8))", NE5),
  law("Who must prove a condition is preexisting (Nebraska)", "Nebraska", "who must prove")],
 "sections": [
  {"h2": "Three words that decide a claim",
   "html": "<p>Pet insurance law uses three terms that sound alike and are not. A hereditary disorder is passed down genetically from parent to offspring. A congenital anomaly or disorder is present from birth, and it can be inherited or caused by the environment. A chronic condition is one that can be treated or managed but not cured.</p>"
           "<p>They overlap. A problem a kitten is born with can be congenital and hereditary, and if it needs care for life it is chronic too. A policy can treat each of the three differently, which is why the law lists them separately.</p>"},
  {"h2": "The law requires disclosure, not coverage",
   "html": "<p>Nothing in these acts makes an insurer cover hereditary, congenital or chronic conditions. An insurer may exclude any of them. What it may not do is leave you to find out after a claim. It has to tell you whether the policy excludes each one, and that disclosure has to be part of a summary of important policy provisions that is linked from the main page of its website and handed to you.</p>"
           "<p>So the practical step is simple. Before you buy, open that disclosure document and look for the three words. If one is excluded, the policy will not pay for it however long you have been insured.</p>"},
  {"h2": "How this meets the preexisting condition rule",
   "html": "<p>A hereditary condition is not automatically a preexisting one. Under these laws a condition is preexisting when, before the policy started or during a waiting period, a vet gave advice about it, the cat was treated for it, or the records show signs or symptoms of it. A condition a cat has carried in its genes since birth, with no signs in the record yet, does not meet that test on its own. Whether the policy pays then turns on whether it excludes hereditary conditions.</p>"
           "<p>If the insurer does deny a claim as preexisting, it has the burden of proving the exclusion applies. And a condition that was covered under your policy cannot be treated as preexisting when the policy is renewed.</p>"},
  {"h2": "What to do for a kitten or a purebred cat",
   "html": "<p>Insure early if you are going to insure at all: the fewer signs in the vet record before the policy starts, the less there is to exclude. Read the disclosure for the words hereditary, congenital and chronic. Ask the insurer in writing how it treats a condition that is inherited but has not shown up yet. Keep the renewal going with the same insurer once a condition is covered, because the renewal protection does not follow you to a new company.</p>"
           f'<p>For the rules in your own state, see <a href="{PETSITE}/states/">your rights by state</a> and <a href="{PETSITE}/questions/pet-insurance-preexisting-conditions-law/">what counts as preexisting</a> on our sister site.</p>'}],
 "faqs": [["Does cat insurance cover hereditary conditions?", "It depends on the policy. State pet insurance laws let an insurer exclude them, but require it to tell you before you buy whether it does."],
          ["Is a hereditary condition the same as a preexisting condition?", "No. Preexisting depends on what is in the vet record before the policy starts or during a waiting period. Hereditary describes where the condition comes from. A policy can exclude either, and must disclose both."],
          ["Where do I find out what a cat insurance policy excludes?", "In the insurer's disclosure of important policy provisions, which these laws require to be linked from the main page of its website, and in the exclusions section of the policy."]]})

write("cat-wellness-plan-vs-cat-insurance", {
 "keyword": "cat wellness plan vs insurance", "title": "Cat Wellness Plan vs Cat Insurance: The Legal Difference",
 "h1": "Cat wellness plan or cat insurance? The difference the law draws",
 "desc": "A wellness plan pays for routine care; insurance pays when something goes wrong. What state pet insurance laws say about selling the two, using Nebraska's act as the example.",
 "lede": "Wellness plans and pet insurance are often sold side by side, sometimes by the same company, and they are not the same thing. A wellness plan helps with routine care such as check-ups. Insurance pays when your cat has an accident or gets sick. State pet insurance laws draw a hard line between the two and set rules for how a wellness plan may be sold. This page uses Nebraska's Pet Insurance Act as the worked example; its wording is close to the other state pet insurance laws we have read. It is general information, not insurance or legal advice.",
 "facts_h2": "The rules at a glance (Nebraska, as an example)",
 "facts": [
  ne("What a wellness program is", "A subscription or reimbursement program, separate from an insurance policy, that provides goods and services to promote the pet's general health, safety or well-being (section 44-6504(11))", NE4),
  ne("Marketing", "A pet insurer or insurance producer may not market a wellness program as pet insurance (section 44-6507(1))", NE7),
  ne("Buying one", "Buying a wellness program may not be required in order to buy pet insurance (section 44-6507(2)(a))", NE7),
  ne("Costs and terms", "Must be separate and identifiable from any pet insurance policy (section 44-6507(2)(b) and (c))", NE7),
  ne("Overlap with the policy", "A wellness program may not offer products or coverage that duplicate those in the pet insurance policy (section 44-6507(2)(d))", NE7),
  ne("Required written notice", "In twelve-point bold type: that wellness programs are not insurance, with contact details for the Department of Insurance and for the insurer or producer (section 44-6507(2)(f))", NE7),
  ne("\"Wellness benefits\" inside a policy", "Are insurance (section 44-6507(3))", NE7)],
 "sections": [
  {"h2": "Two different products",
   "html": "<p>Under these laws a wellness program is something separate from an insurance policy. It provides goods and services meant to keep a pet generally healthy. Insurance is the policy that covers accidents and illnesses. The law treats a program that pays out a set amount when an unforeseen event happens as insurance, whatever it is called, and makes it follow insurance law.</p>"
           "<p>For a cat owner the plain version is this. A wellness plan is a way of budgeting for care you know is coming. Insurance is for the bill you did not see coming.</p>"},
  {"h2": "How a wellness plan may be sold",
   "html": "<p>An insurer or agent may not market a wellness program as pet insurance. If one is offered alongside a policy, you cannot be made to buy it in order to get the policy. Its price has to be shown separately from the premium, and its terms and conditions have to be separate from the policy's. It may not duplicate products or coverage already in the policy, and its advertising may not be misleading.</p>"
           "<p>You must also be given a written notice, in twelve-point bold type, saying that wellness programs are not insurance and giving contact details for the state Department of Insurance and for the company or agent.</p>"},
  {"h2": "Why the difference matters",
   "html": "<p>The protections in a pet insurance act attach to insurance. The free look period, the limits on waiting periods and the rules on preexisting conditions are rules about the policy. A separate wellness plan is a contract of its own, with its own cancellation terms, and those are the ones to read before you sign up for it.</p>"
           "<p>The other direction matters too. If a benefit described as a wellness benefit is written into the insurance policy itself, the law treats it as insurance. And an insurer may not make your eligibility for a policy depend on whether you join, or stay out of, a separate wellness program.</p>"},
  {"h2": "A quick way to tell what you are being sold",
   "html": "<p>Ask three questions. Is there one price or two? Is there one set of terms or two? Does the paperwork say anywhere that the product is not insurance? Two prices, two sets of terms and that notice mean you are looking at a wellness plan sold next to a policy, and you can take the policy without it.</p>"
           f'<p>For the rules in your own state, see <a href="{PETSITE}/states/">your rights by state</a> on our sister site.</p>'}],
 "faqs": [["Is a cat wellness plan the same as cat insurance?", "No. Under state pet insurance laws a wellness program is separate from an insurance policy, and it may not be marketed as pet insurance."],
          ["Do I have to buy a wellness plan to get cat insurance?", "No. Under Nebraska's act, buying a wellness program may not be required in order to buy pet insurance."],
          ["Does the free look period cover a wellness plan?", "The free look is a rule about the insurance policy. A separate wellness plan has its own terms, so check its own cancellation rules."]]})
write("kitten-insurance-when-to-start", {
 "keyword": "kitten insurance", "title": "Kitten Insurance: When to Start and What to Check",
 "h1": "Kitten insurance: why the start date matters, and what to check first",
 "desc": "Why insuring a kitten early matters under pet insurance law: how preexisting conditions are defined, how long waiting periods can last, and how many days you get to change your mind.",
 "lede": "The question with a kitten is usually not whether insurance is allowed, but when to start it. Under the state pet insurance laws we have read, what an insurer can exclude depends heavily on what is already in the vet record on the day the policy begins. This page explains the three rules that make the start date matter, with the law for each. It is general information, not veterinary, insurance or legal advice.",
 "facts_h2": "The rules that make timing matter",
 "facts": [
  law("Who must prove a condition is preexisting (Nebraska, as an example)", "Nebraska", "who must prove"),
  law("Longest waiting period for illness (Washington, as an example)", "Washington", "waiting period for illness"),
  law("Waiting period for accidents (Washington, as an example)", "Washington", "waiting period for accidents"),
  law("How far back an insurer may look (Vermont)", "Vermont", "look-back"),
  law("Days to change your mind (Pennsylvania, as an example)", "Pennsylvania", "free look period"),
  law("Vet exam to renew (Maine, as an example)", "Maine", "veterinary exam to renew")],
 "sections": [
  {"h2": "A short vet record means less to exclude",
   "html": "<p>Under these laws a condition is preexisting when, before the policy starts or during a waiting period, a vet gave advice about it, the cat was treated for it, or the records show signs or symptoms of it. A young kitten usually has a short record. Every month that passes adds visits, notes and findings, and any of them can later be pointed to as the start of a condition.</p>"
           "<p>The insurer has to prove that an exclusion applies, and it does that from the vet record. So the practical point is simple: the earlier the policy starts, the less there is in the record that could be used that way.</p>"},
  {"h2": "The waiting period still applies",
   "html": "<p>Starting early does not mean cover starts at once. A policy can have a waiting period for illness, which these laws cap at 30 days. Anything that shows up during the waiting period can be treated as preexisting. In the states with these laws, a waiting period may not be applied to accidents.</p>"
           "<p>Most of these laws let you waive the waiting period by having the kitten examined. Before you do, know that the exam's records can later be used to show a condition was preexisting; several of these laws require insurers to tell you so.</p>"},
  {"h2": "Check the words hereditary and congenital",
   "html": "<p>A problem a kitten is born with is a congenital condition, and one passed down from its parents is a hereditary one. An insurer may exclude either, but must tell you before you buy whether it does. For a kitten, and especially a purebred one, this disclosure is worth reading before anything else.</p>"
           '<p>We explain those terms on <a href="/questions/cat-insurance-hereditary-congenital-conditions/">hereditary and congenital conditions</a>.</p>'},
  {"h2": "You get time to change your mind",
   "html": "<p>If you buy and then find an exclusion you did not expect, these laws give you a short period to send the policy back for a refund, as long as you have not filed a claim. Use it to read the policy itself, not the brochure.</p>"
           "<p>Once a condition has been covered under your policy, it cannot be treated as preexisting when that policy renews, and in many of these states the insurer may not require a vet exam to renew. That protection stays with the same insurer; it does not move with you to a new one.</p>"
           f'<p>For the rules in your own state, see <a href="{PETSITE}/states/">your rights by state</a> on our sister site.</p>'}],
 "faqs": [["When should I insure a kitten?", "There is no legal deadline. Under pet insurance laws, what can be excluded depends on the vet record when the policy starts, so a shorter record leaves less to exclude."],
          ["Is there a waiting period on kitten insurance?", "A policy can have one for illness. The state pet insurance laws we have read cap it at 30 days and do not allow one for accidents."],
          ["Can a kitten's birth defect be excluded?", "Yes. Insurers may exclude congenital and hereditary conditions, but these laws require them to tell you before you buy whether they do."]]})

write("cancel-cat-insurance-refund", {
 "keyword": "cancel cat insurance", "title": "Cancel Cat Insurance for a Refund: Your Free Look Days",
 "h1": "Cancelling a new cat insurance policy for a refund",
 "desc": "How many days you have to send a new cat insurance policy back for a refund, when the right ends, and how fast the insurer must pay, with examples from state law.",
 "lede": "You bought a policy for your cat, read it properly, and it is not what you expected. In states with a pet insurance law you have a short period, usually called the free look, to send a new policy back and get your premium refunded. This page explains how that works, with examples from state law. It is general information, not insurance or legal advice.",
 "facts_h2": "Examples from state law",
 "facts": [
  law("Free look (Pennsylvania)", "Pennsylvania", "free look period"),
  law("Free look (Washington)", "Washington", "free look period"),
  law("Free look (Maine)", "Maine", "free look period"),
  law("Free look (Nebraska)", "Nebraska", "free look period"),
  law("Refund deadline (Vermont)", "Vermont", "refund deadline"),
  law("Refund deadline (Nebraska)", "Nebraska", "refund deadline")],
 "sections": [
  {"h2": "How many days you get",
   "html": "<p>It depends on your state. Among the state laws we have read, the free look runs from 10 days to 30 days. The table above shows four examples. The clock starts when you receive the policy, not when you paid for it.</p>"
           f'<p>Find your own state on <a href="{PETSITE}/questions/pet-insurance-free-look-period-by-state/">days to cancel by state</a> on our sister site.</p>'},
  {"h2": "When the right ends",
   "html": "<p>In nearly all of these laws the free look does not apply once you have filed a claim. It is for reading a new policy and deciding whether to keep it. If your cat needs the vet in the first days, think about which you want more: the claim or the right to send the policy back.</p>"},
  {"h2": "How to do it, and how fast the refund comes",
   "html": "<p>Return the policy to the insurer, or to the agent who sold it, within the free look period, and keep proof of the date. In most of these states the insurer must refund the premium within 30 days after it receives the returned policy. The policy is then treated as if it had never been issued, so there is no cover for anything that happened in between.</p>"
           f'<p>See <a href="{PETSITE}/questions/pet-insurance-refund-how-long/">how long the insurer has to refund you, by state</a>.</p>'},
  {"h2": "After the free look",
   "html": "<p>Once the free look has passed, cancelling is governed by the policy's own cancellation terms. Read that section to see what refund, if any, you would get later in the term. And before you cancel to switch insurers, remember that a new insurer can treat conditions your old policy covered as preexisting.</p>"}],
 "faqs": [["How long do I have to cancel new cat insurance for a refund?", "It depends on your state. Among the state pet insurance laws we have read, the free look runs from 10 days to 30 days from the day you receive the policy."],
          ["Can I cancel cat insurance after making a claim?", "You can cancel under the policy's own terms, but in nearly all of these laws the free look refund right ends once a claim has been filed."],
          ["How fast must the insurer refund me?", "In most of these states, within 30 days after it receives the returned policy."]]})
# Added Dec 23, 2026 (check-up): preexisting conditions, for the "older cats with pre existing conditions" searches. Every legal figure is pulled from the pet site's state pages by code; no new source.
_burden = [nm for nm in ST if sf(nm, "who must prove")]
write("cat-insurance-preexisting-conditions", {
 "keyword": "cat insurance pre existing conditions", "title": "Cat Insurance and Preexisting Conditions: The Rules",
 "h1": "Cat insurance and preexisting conditions: what the law lets an insurer exclude",
 "desc": "Insuring a cat that already has a health problem: what counts as preexisting under state pet insurance laws, who has to prove it, and what stays covered when you renew.",
 "lede": "If your cat already has a health problem, the first question about any policy is whether that problem will be shut out as preexisting. Almost every pet insurance policy excludes preexisting conditions, and state laws allow that. What the laws do is say what the word means, make the insurer prove it, and protect a covered condition when the policy renews. This page sets out those rules for a cat owner. It is general information, not veterinary, insurance or legal advice.",
 "facts_h2": "The rules at a glance",
 "facts": [
  law("Who must prove a condition is preexisting (Louisiana, as an example)", "Louisiana", "who must prove"),
  law("Who must prove a condition is preexisting (Montana, as an example)", "Montana", "who must prove"),
  law("How far back an insurer may look (Vermont)", "Vermont", "look-back"),
  law("Waiting period for illness (Delaware, as an example)", "Delaware", "waiting period for illness"),
  law("Waiting period for accidents (Delaware, as an example)", "Delaware", "waiting period for accidents"),
  law("Vet exam to renew (Hawaii, as an example)", "Hawaii", "veterinary exam to renew", "medical exam to renew")],
 "sections": [
  {"h2": "What makes a cat's condition preexisting",
   "html": "<p>The state laws that follow the national model use a three-part test. A condition is preexisting if, before the policy took effect or during a waiting period, any one of these is true: a veterinarian gave medical advice about it, your cat received treatment for it, or verifiable sources show your cat had signs or symptoms directly related to the condition being claimed.</p>"
           "<p>Two points in that test catch cat owners out. First, no diagnosis is needed. A note in the record such as weight loss or drinking more than usual can be enough if the later claim is directly related to it. Second, the waiting period counts. Something that first shows up in the days after you buy, while the waiting period is still running, is treated the same as something from before the policy began.</p>"},
  {"h2": "The insurer has to prove it",
   "html": f"<p>In {'each' if len(_burden) == N else len(_burden)} of the {N} state pet insurance laws we have read, the law puts the burden of proof on the insurer. The table above shows two of them with the section of law. If a claim for your cat is refused as preexisting, it is the insurer's job to show that the exclusion applies to the condition you claimed for. In practice it needs something in the veterinary records.</p>"
           "<p>So if you get a refusal you think is wrong, ask the insurer in writing which record, and which date, it relied on. Then compare that entry with the claim. The test is whether the earlier signs were directly related to the condition claimed, not whether your cat had ever been unwell. If the insurer does not change its answer, your state's insurance department takes complaints, and it helps to quote the section number from your state's law.</p>"},
  {"h2": "How far back the insurer can look",
   "html": "<p>In most of these states the definition has no time limit, so anything in the record before the policy's start date can count. That is why the age of the cat matters: a twelve-year-old cat has more years of vet notes than a kitten. Vermont is the exception among the laws we have read. Its definition reaches back only 180 days before the policy's effective date, plus any waiting period.</p>"
           "<p>Before you buy, ask your vet for your cat's full record and read it the way an insurer would. You will then know what is likely to be excluded before you pay anything, and you can use the free look period to send a new policy back if the exclusions leave too little.</p>"},
  {"h2": "What stays covered once your cat is insured",
   "html": "<p>The same laws protect you in the other direction. Under most of them, a condition that was covered under your policy cannot be treated as preexisting when that policy renews. If your cat becomes ill while insured, renewing does not turn that illness into an exclusion. New Hampshire attaches a condition: there must be no break in coverage. Several of the laws also bar the insurer from requiring a veterinary examination in order to renew.</p>"
           "<p>These protections belong to a renewal with the same insurer. A different company is a new policy: it may apply its own waiting period, and an illness your old policy covered can be preexisting to the new one. Weigh that before switching for a lower price, above all for a cat that has already claimed.</p>"
           f'<p>For the rules in your own state, see <a href="{PETSITE}/states/">your rights by state</a> and <a href="{PETSITE}/questions/pet-insurance-preexisting-conditions-law/">preexisting conditions and the law</a> on our sister site. On this site, see <a href="/questions/insuring-an-older-cat/">insuring an older cat</a> and <a href="/questions/cat-insurance-chronic-conditions/">cat insurance and chronic illness</a>.</p>'}],
 "faqs": [["Can I insure a cat with a preexisting condition?", "You can usually still buy a policy, but expect the existing condition to be excluded. State pet insurance laws allow insurers to exclude preexisting conditions as long as the exclusion is disclosed. Other, unrelated problems that start later are a separate question under the policy."],
          ["Does my cat need a diagnosis for a condition to count as preexisting?", "No. Under these laws, signs or symptoms directly related to the condition, recorded before the policy started or during the waiting period, can be enough."],
          ["Who has to prove my cat's condition was preexisting?", f"The insurer, in {'each' if len(_burden) == N else len(_burden)} of the {N} state pet insurance laws we have read."],
          ["If my cat gets sick after the policy starts, can it be excluded when I renew?", "Under most of these laws, no: a condition that was covered under your policy cannot be treated as preexisting when that policy renews with the same insurer."]]})
print("cat pages written")
