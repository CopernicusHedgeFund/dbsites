"""Writes pet-site state law pages for states read on Nov 30, 2026. Each fact was read from the official code twice."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
CHK, ISO = "November 30, 2026", "2026-11-30"

def page(slug, name, kw, title, h1, desc, lede, src, url, as_of, facts, sections, faqs):
    f = [{"label": l, "value": v, "source": src, "url": url, "as_of": as_of} for l, v in facts]
    p = {"path": f"/states/{slug}/", "hub": "/states/", "keyword": kw, "title": title, "h1": h1, "desc": desc, "lede": lede, "checked": CHK, "checked_iso": ISO,
         "crumbs": [["/states/", "State laws"]], "facts_h2": f"{name}'s rules at a glance", "facts": f,
         "sections": [{"h2": a, "html": b} for a, b in sections], "faqs": faqs}
    (ROOT / f"data/pet/pages/state-{slug}.json").write_text(json.dumps(p, indent=1, ensure_ascii=False))

# ---------------- Washington ----------------
WA = "https://lawfilesext.leg.wa.gov/law/RCWPDF/RCW%20%2048%20%20TITLE/RCW%20%2048%20.205%20%20CHAPTER/RCW%20%2048%20.205%20%20COMBINEDCHAPTER.pdf"
page("washington", "Washington", "pet insurance washington state", "Pet Insurance in Washington State: What the Law Requires",
     "Pet insurance in Washington State: what chapter 48.205 RCW requires",
     "Washington's pet insurance law in plain words: a 15-day free look, no waiting period for accidents, a 30-day cap on illness waiting periods, and what insurers must disclose.",
     "Washington's pet insurance law is chapter 48.205 of the Revised Code of Washington. It took effect on January 1, 2024, and it sets rules for every pet insurance policy issued to a Washington resident or sold in the state. This page explains those rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "wa_rcw", WA, "Chapter 48.205 RCW as certified July 12, 2024, read November 30, 2026",
     [("Where the law is", "Chapter 48.205 RCW, sections 48.205.010 to 48.205.080"),
      ("In effect since", "January 1, 2024 (Laws of 2023, chapter 42)"),
      ("Free look period", "15 days from receiving the policy to return it for a refund, unless a claim has been filed (RCW 48.205.040(2))"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (RCW 48.205.040(2))"),
      ("Waiting period for accidents", "Not allowed (RCW 48.205.050)"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (RCW 48.205.050(2)(a))"),
      ("Waiting period at renewal", "Not allowed on a renewal of existing coverage (RCW 48.205.050)"),
      ("Veterinary exam to renew", "The insurer may not require one (RCW 48.205.050)"),
      ("Who must prove a condition is preexisting", "The insurer (RCW 48.205.050(1))")],
     [("Who the law covers",
       "<p>Chapter 48.205 applies to pet insurance policies issued to any Washington resident, policies sold, solicited, negotiated or offered in Washington, and policies delivered or issued for delivery in the state. A company based somewhere else still has to follow it when it insures a Washington resident's pet.</p>"
       "<p>The rest of Washington's insurance code still applies to pet insurance. Where this chapter says something specific, it overrides the general rule.</p>"),
      ("A 15-day free look",
       "<p>You may return a new policy within 15 days of receiving it and get your premium back. You do not have to give a reason. You return it to the insurer or to the producer who sold it. The insurer must then refund the full premium within 30 days of receiving the returned policy, paid directly to whoever paid it, and the policy is treated as if it had never been issued.</p>"
       "<p>There is one exception: the right does not apply if you have already filed a claim under the policy.</p>"
       "<p>Fifteen days is shorter than the 30 days some other states give, so check the date your policy arrived. The notice explaining this right must be printed on, or attached to, the first page of the policy, with instructions for returning it.</p>"),
      ("Waiting periods are capped",
       "<p>A waiting period is the time after a policy starts before some coverage begins. Washington does not allow any waiting period for accidents. For illnesses, and for orthopedic conditions that do not result from an accident, a waiting period may not exceed 30 days. The law's definition of an orthopedic condition includes a ruptured cranial cruciate ligament, so the same 30-day cap applies to it.</p>"
       "<p>A policy with a waiting period must let you waive it after a medical examination of your pet. The insurer may require a licensed veterinarian to do the examination after you buy the policy. You pay for it unless the policy says the insurer will. The insurer may say what the examination must include and ask for documentation, but it may not set requirements that unreasonably restrict your ability to waive the waiting period.</p>"
       "<p>Waiting periods must be disclosed clearly and prominently before you buy, and they cannot be applied when you renew coverage you already have.</p>"),
      ("Preexisting conditions and renewals",
       "<p>An insurer may exclude preexisting conditions if it discloses the exclusion properly. Under the law, a condition is preexisting if, before the policy took effect or during a waiting period, a veterinarian gave medical advice about it, the pet was treated for it, or verifiable sources show the pet had signs or symptoms directly related to it.</p>"
       "<p>If the insurer denies a claim on that ground, the insurer has the burden of proving the exclusion applies. A condition that was covered under your policy cannot be treated as preexisting when the policy renews. The insurer also may not require a veterinary examination as a condition of renewal.</p>"),
      ("What the insurer must tell you",
       "<p>Before you buy, the insurer must disclose whether the policy excludes preexisting conditions, hereditary disorders, congenital anomalies or disorders, or chronic conditions. It must disclose any waiting period, deductible, coinsurance, and annual or lifetime limit. It must say whether it reduces coverage or raises premiums based on your claim history, your pet's age, or a move to a different area. And it must tell you if the company underwriting the policy is different from the brand name used to sell it.</p>"
       "<p>The policy must summarise how claims are paid. If the insurer pays from a benefit schedule, or bases payment on usual and customary fees, it must explain that in the policy and link to it from the main page of its website. All of this goes into a separate document called the \"Insurer disclosure of important policy provisions\", which you must receive in at least 12-point type with a new policy.</p>"),
      ("Wellness plans are kept separate",
       "<p>A wellness program is a subscription or reimbursement plan for routine care, sold apart from insurance. In Washington an insurer or producer may not market a wellness program as pet insurance, and may not market one during the sale, solicitation or negotiation of pet insurance. You cannot be required to buy a wellness program to get a policy, its cost and terms must be separate, and it may not duplicate what the policy covers. Whether you join one cannot affect your eligibility for pet insurance.</p>")],
     [["How long is the free look period for pet insurance in Washington?", "15 days from the day you receive the policy, under RCW 48.205.040(2). It does not apply if you have filed a claim."],
      ["Can a pet insurer in Washington make me wait before accident coverage starts?", "No. Chapter 48.205 RCW prohibits waiting periods for accidents. Waiting periods for illness and orthopedic conditions may not exceed 30 days."],
      ["Who has to prove my pet's condition was preexisting?", "The insurer. RCW 48.205.050 puts the burden of proving that a preexisting condition exclusion applies on the pet insurer."]])

# ---------------- Delaware ----------------
DE = "https://delcode.delaware.gov/title18/c088/index.html"
page("delaware", "Delaware", "pet insurance delaware", "Pet Insurance in Delaware: What the Pet Insurance Act Requires",
     "Pet insurance in Delaware: what the Pet Insurance Act requires",
     "Delaware's Pet Insurance Act in plain words: a 30-day free look, no waiting period for accidents, a 30-day cap on illness waiting periods, and what insurers must disclose.",
     "Delaware's pet insurance law is chapter 88 of title 18 of the Delaware Code, known as the Pet Insurance Act. It was enacted by 84 Del. Laws, chapter 184, and it sets rules for every pet insurance policy issued to a Delaware resident or sold in the state. This page explains those rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "de_code", DE, "Delaware Code Online as shown November 30, 2026",
     [("Where the law is", "Title 18, chapter 88, Delaware Code, sections 8801 to 8809 (the Pet Insurance Act)"),
      ("Enacted by", "84 Del. Laws, chapter 184, section 1"),
      ("Free look period", "30 days from receiving the policy to return it for a full refund, unless a claim has been filed (section 8804(b))"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (section 8804(b))"),
      ("Waiting period for accidents", "Prohibited (section 8805(b))"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (section 8805(b))"),
      ("Waiting period at renewal", "Not allowed on a renewal of existing coverage (section 8805(b)(3))"),
      ("Veterinary exam to renew", "The insurer may not require one (section 8805(c))"),
      ("Who must prove a condition is preexisting", "The insurer (section 8805(a))"),
      ("Penalties", "A violation is subject to penalties under section 329 of title 18 (section 8809)")],
     [("Who the law covers",
       "<p>The Pet Insurance Act applies to a pet insurance policy issued to a Delaware resident, a policy sold, solicited, negotiated or offered in Delaware, and a policy or certificate delivered or issued for delivery in the state. A company based elsewhere must still follow it when it insures a Delaware resident's pet.</p>"
       "<p>Delaware's other insurance laws continue to apply to pet insurance. Where this chapter is specific, it takes the place of the general rule. The chapter does not limit which exclusions an insurer may write into a policy. It sets definitions, requires disclosure, and limits waiting periods.</p>"),
      ("A 30-day free look",
       "<p>You have 30 days from the day you receive a new policy, certificate or rider to return it. You return it to the company or to the producer you bought it from. The company must refund the full premium within 30 days after it receives the returned policy. The refund goes directly to the person who paid, and the policy is void as if it had never been issued.</p>"
       "<p>The right does not apply if you have filed a claim under the policy. The policy must show a notice of this right, with return instructions, on or attached to its first page.</p>"),
      ("Waiting periods are capped",
       "<p>A waiting period is the time after a policy starts before some coverage begins. In Delaware a waiting period for accidents is prohibited. For an illness, or an orthopedic condition that does not result from an accident, an insurer may use a waiting period of no more than 30 days. The law's definition of an orthopedic condition includes hip dysplasia and rupture of the cranial cruciate ligament. It does not include cancers or metabolic, hemopoietic or autoimmune diseases.</p>"
       "<p>A policy with a waiting period must allow it to be waived after a medical examination. The insurer may require a licensed veterinarian to carry out the examination after you buy. You pay for it unless the policy says the insurer does. The insurer may list what the examination must cover and ask for documentation, but may not unreasonably restrict your ability to waive the waiting period.</p>"
       "<p>Waiting periods must be clearly and prominently disclosed before you buy. They may not be applied to a renewal of existing coverage.</p>"),
      ("Preexisting conditions and renewals",
       "<p>An insurer may exclude preexisting conditions with appropriate disclosure. A condition counts as preexisting if, before the policy's effective date or during a waiting period, a veterinarian gave medical advice, the pet received treatment, or verifiable sources show the pet had signs or symptoms directly related to the condition claimed.</p>"
       "<p>The insurer has the burden of proving that the exclusion applies to the condition in your claim. A condition covered under a policy cannot be treated as preexisting on renewal, and the insurer may not require a veterinary examination to renew. If an examination is required at the start, the insurer must tell you that its records could lead to a preexisting condition exclusion.</p>"),
      ("What the insurer must tell you",
       "<p>The insurer must disclose whether the policy excludes preexisting, hereditary, congenital or chronic conditions, and must add a statement that other exclusions may apply. It must disclose waiting periods, deductibles, coinsurance, and annual or lifetime limits. It must say whether it reduces coverage or raises premiums because of your claim history, your pet's age, or a change in where you live. It must also say so if the underwriting company is different from the brand name on the product.</p>"
       "<p>The basis for paying claims, any benefit schedule, and the basis for usual and customary fees must be set out in the policy and linked from the main page of the insurer's website. A separate document, the \"Insurer Disclosure of Important Policy Provisions\", must be given to you in at least 12-point type with a new policy. A notice in 12-point boldface must give the Delaware Department of Insurance's mailing address, toll-free telephone number and website, along with the insurer's or agent's contact details.</p>"),
      ("Wellness plans and trained sellers",
       "<p>A wellness program may not be marketed as pet insurance. If one is sold, buying it cannot be a condition of getting a policy, its cost and terms must be kept separate, it may not duplicate the policy's coverage, and it must carry a 12-point boldface notice that it is not insurance. Your eligibility for pet insurance cannot depend on joining a separate wellness program.</p>"
       "<p>Anyone selling pet insurance in Delaware must be licensed and must first complete training that covers preexisting conditions and waiting periods, the difference between insurance and wellness programs, hereditary, congenital and chronic conditions, and how policies are rated, underwritten and renewed.</p>")],
     [["How long is the free look period for pet insurance in Delaware?", "30 days from the day you receive the policy, under section 8804(b) of title 18. It does not apply if you have filed a claim."],
      ["Can a Delaware pet insurer apply a waiting period to accidents?", "No. Section 8805(b) prohibits a waiting period for accidents. For illness and orthopedic conditions not caused by an accident, the waiting period may not exceed 30 days."],
      ["What happens if a pet insurer breaks Delaware's Pet Insurance Act?", "Section 8809 says a violation is subject to penalties under section 329 of title 18 of the Delaware Code."]])

# ---------------- Hawaii ----------------
HI = "https://data.capitol.hawaii.gov/hrscurrent/Vol09_Ch0431-0435H/HRS0431/HRS_0431-0033-0104.htm"
page("hawaii", "Hawaii", "pet insurance hawaii", "Pet Insurance in Hawaii: What the Pet Insurance Act Requires",
     "Pet insurance in Hawaii: what the Hawaii Pet Insurance Act requires",
     "The Hawaii Pet Insurance Act in plain words: a 30-day free look, no waiting period for accidents, a 30-day cap on illness waiting periods, and what insurers must disclose.",
     "Hawaii's pet insurance law is article 33 of chapter 431 of the Hawaii Revised Statutes, called the Hawaii Pet Insurance Act. It was passed as Act 79 of 2025, approved on May 19, 2025, and took effect on January 1, 2026. This page explains its rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "hi_hrs", HI, "Hawaii Revised Statutes as shown November 30, 2026",
     [("Where the law is", "Hawaii Revised Statutes, chapter 431, article 33 (the Hawaii Pet Insurance Act)"),
      ("In effect since", "January 1, 2026 (Act 79, Session Laws of Hawaii 2025, approved May 19, 2025)"),
      ("Free look period", "30 days from receiving the policy to return it, unless a claim has been filed (section 431:33-104(b))"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (section 431:33-104(b))"),
      ("Waiting period for accidents", "Prohibited (section 431:33-105(c))"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (section 431:33-105(c))"),
      ("Waiting period at renewal", "Not allowed on a renewal of existing coverage (section 431:33-105(c))"),
      ("Medical exam to renew", "The insurer may not require one (section 431:33-105(d))"),
      ("Who must prove a condition is preexisting", "The insurer (section 431:33-105(b))")],
     [("Who the law covers",
       "<p>The Act applies to pet insurance policies issued to a Hawaii resident and sold, solicited, negotiated or offered in Hawaii, and to policies or certificates delivered or issued for delivery in the state. Its stated purpose is to set up one legal framework for selling pet insurance in Hawaii.</p>"
       "<p>The Act does not prohibit or limit the kinds of exclusions an insurer may use, and it does not force an insurer to use any of the exclusions it defines. It sets definitions, requires disclosure, and puts limits on waiting periods and renewals.</p>"),
      ("A 30-day free look",
       "<p>You may examine a new policy, certificate or rider and return it within 30 days of receiving it. The insurer must refund the premium within 30 days after it receives the returned policy. The right does not apply if you have filed a claim under the policy.</p>"),
      ("Waiting periods are capped",
       "<p>A waiting period is the time after a policy starts before some or all of the coverage begins. Hawaii prohibits waiting periods for accidents. For illnesses, and for orthopedic conditions that do not result from an accident, a waiting period may not exceed 30 days.</p>"
       "<p>A policy with a waiting period must let you waive it once a medical examination is completed. The insurer may require a veterinarian to do the examination after you buy, may say what it must include, and may ask for documentation. Those requirements may not unreasonably restrict your ability to waive the waiting period. You pay for the examination unless the policy says the insurer will.</p>"
       "<p>Waiting periods may not be applied to renewals of existing coverage.</p>"),
      ("Preexisting conditions and renewals",
       "<p>If an insurer relies on a preexisting condition exclusion, the insurer has the burden of proving that the exclusion applies to the condition being claimed. A condition that was covered under your policy cannot be treated as preexisting when the policy renews. The insurer also may not require a medical examination of your pet as a condition of renewal.</p>"),
      ("What the insurer must tell you",
       "<p>The insurer must disclose whether the policy excludes a chronic condition, a congenital anomaly or disorder, a hereditary disorder, or a preexisting condition, and must say so if other exclusions apply. It must disclose any waiting period, affiliation period, deductible, coinsurance, and annual or lifetime policy limit. It must say whether it reduces coverage or raises premiums based on your claim history, your pet's age, or a change in where your pet lives. And it must say whether the underwriting company is different from the brand name used to market and sell the product.</p>"
       "<p>These points go into a document titled \"Insurer Disclosure of Important Policy Provisions\", in at least twelve-point type. When the policy is issued or delivered you must also get a notice in twelve-point boldface giving the insurance division's mailing address, toll-free telephone number and website, and the address and customer service number of the insurer or the agent or broker of record.</p>"),
      ("Wellness plans, sellers and penalties",
       "<p>An insurer or producer may not market a wellness program as pet insurance. A wellness program's terms must be separate from any pet insurance policy, and whether you take part in one cannot decide your eligibility to buy a policy. Wellness or other non-insurance benefits written into a policy form become part of the insurance contract.</p>"
       "<p>A producer must be licensed for property and casualty lines and trained before selling pet insurance. The training covers preexisting conditions and waiting periods, the difference between insurance and wellness programs, and chronic, congenital and hereditary conditions. Violations of the article are subject to penalties under chapter 431 and its rules.</p>")],
     [["When did Hawaii's pet insurance law take effect?", "January 1, 2026. It was enacted as Act 79 of the 2025 session, approved on May 19, 2025."],
      ["How long is the free look period for pet insurance in Hawaii?", "30 days from the day you receive the policy, under section 431:33-104(b). It does not apply if you have filed a claim."],
      ["Can a Hawaii pet insurer apply a waiting period to accidents?", "No. Section 431:33-105(c) prohibits waiting periods for accidents and caps waiting periods for illness and orthopedic conditions at 30 days."]])

# ---------------- Montana ----------------
MT = "https://archive.legmt.gov/content/Sessions/69th/Contractor_index/CH0040.pdf"
page("montana", "Montana", "pet insurance montana", "Pet Insurance in Montana: What the Pet Insurance Act Requires",
     "Pet insurance in Montana: what the Montana Pet Insurance Act requires",
     "The Montana Pet Insurance Act in plain words: a 15-day free look, no waiting period for accidents, a 30-day cap on illness waiting periods, and what insurers must disclose.",
     "Montana's pet insurance law is the Montana Pet Insurance Act, passed in 2025 as House Bill 78 (chapter 40, Laws of 2025) and placed in Title 33, chapter 24, part 4 of the Montana Code Annotated. It sets rules for pet insurance policies issued to Montana residents or sold in the state. This page explains those rules in plain words and gives the section of the act for each one. It is a summary of the law, not legal advice.",
     "mt_leg", MT, "Chapter 40, Laws of 2025 (HB 78), read November 30, 2026",
     [("Where the law is", "Title 33, chapter 24, part 4, Montana Code Annotated (the Montana Pet Insurance Act)"),
      ("Enacted by", "House Bill 78, chapter 40, Laws of 2025"),
      ("Free look period", "15 days from receiving the policy to return it, unless a claim has been filed (act section 4(2); MCA 33-24-404)"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (act section 4(2); MCA 33-24-404)"),
      ("Waiting period for accidents", "Prohibited (act section 5(2))"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (act section 5(2))"),
      ("Waiting period at renewal", "Not allowed on a renewal of existing coverage (act section 3)"),
      ("Veterinary exam to renew", "The insurer may not require one (act section 5(3))"),
      ("Who must prove a condition is preexisting", "The insurer (act section 5(1))"),
      ("Training for sellers", "2 hours before selling, repeated once every 24 months (act section 7)")],
     [("Who the law covers",
       "<p>The act applies to pet insurance policies issued to a Montana resident and sold, solicited, negotiated or offered in Montana, and to policies or certificates delivered or issued for delivery in the state. The rest of Title 33, Montana's insurance code, still applies to pet insurance, except where this act says something more specific.</p>"),
      ("A 15-day free look",
       "<p>You have 15 days from the day you receive a new policy, certificate or rider to examine it and return it. The company must refund the premium within 30 days after it receives the returned policy. The right applies only if you have not filed a claim under the policy.</p>"
       "<p>Fifteen days is shorter than the 30 days some other states give, so note the date your policy arrives.</p>"),
      ("Waiting periods are capped",
       "<p>A waiting period is the time after a policy starts before some coverage begins. Montana prohibits waiting periods for accidents. For illnesses, and for orthopedic conditions that do not result from an accident, the waiting period may not be longer than 30 days.</p>"
       "<p>A policy with a waiting period must allow it to be waived after a medical examination. The insurer may require a licensed veterinarian to do the examination after you buy. You pay for it unless the policy states that the insurer will. Waiting periods may not be applied to renewals of existing coverage.</p>"),
      ("Preexisting conditions and renewals",
       "<p>Under the act, a condition is preexisting if, before the policy's effective date or during a waiting period, a veterinarian gave medical advice about it, the pet received treatment for it, or verifiable sources show the pet had signs or symptoms directly related to it.</p>"
       "<p>The insurer has the burden of proving that a preexisting condition exclusion applies to the condition in your claim. A condition covered under a policy cannot be treated as preexisting on any renewal, and the insurer may not require a veterinary examination for you to renew.</p>"),
      ("What the insurer must tell you",
       "<p>Before the sale is completed, the insurer must disclose whether the policy excludes preexisting, hereditary, congenital or chronic conditions, with a set statement if other exclusions apply. It must disclose waiting periods, affiliation periods, deductibles, coinsurance and policy limits. It must say whether coverage or premiums change because of claims, the pet's age, or location, and whether the underwriter's name differs from the brand name.</p>"
       "<p>The policy must also explain how claims are paid, any benefit schedule, and any usual-and-customary fee limit. A separate document titled \"Insurer Disclosure of Important Policy Provisions\" must be provided in at least 12-point type when the policy is delivered. A notice in at least 12-point boldface must give the insurance commissioner's mailing address, toll-free telephone number and website, along with contact details for the insurer and any agent or broker.</p>"),
      ("Wellness plans, trained sellers and penalties",
       "<p>An insurer or producer may not market a wellness program as pet insurance, and may not market one during the sale, solicitation or negotiation of pet insurance. If a wellness program is sold, it cannot be required for buying a policy, its costs and terms must be separate and identifiable, it may not duplicate the policy's coverage, and it must carry a 12-point boldface statement that wellness programs are not insurance. Eligibility for insurance may not depend on taking part in one.</p>"
       "<p>Montana is specific about training. A producer must be licensed and complete 2 hours of training before selling pet insurance, and repeat it once every 24 months. Insurers must verify the training and keep records. Violations are subject to the penalties and remedies in sections 33-1-317 and 33-1-318 and Title 33, chapter 18, of the Montana Code.</p>")],
     [["How long is the free look period for pet insurance in Montana?", "15 days from the day you receive the policy, under section 33-24-404 of the Montana Code. It does not apply if you have filed a claim."],
      ["Can a Montana pet insurer apply a waiting period to accidents?", "No. The Montana Pet Insurance Act prohibits waiting periods for accidents and caps waiting periods for illness and orthopedic conditions at 30 days."],
      ["How much training does someone need to sell pet insurance in Montana?", "2 hours before selling, repeated once every 24 months, under section 7 of the act."]])
