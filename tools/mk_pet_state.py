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

# ---------------- New Hampshire ----------------
NH = "https://gc.nh.gov/rsa/html/XXXVII/402-P/402-P-mrg.htm"
page("new-hampshire", "New Hampshire", "pet insurance new hampshire", "Pet Insurance in New Hampshire: What State Law Requires",
     "Pet insurance in New Hampshire: what RSA chapter 402-P requires",
     "New Hampshire's pet insurance law in plain words: a 30-day free look, no waiting period for accidents, a 30-day cap on illness waiting periods, and what insurers must disclose.",
     "New Hampshire's pet insurance law is chapter 402-P of the Revised Statutes Annotated. It was enacted in 2023 (chapter 149 of that year's laws) and took effect on January 1, 2024. It sets rules for pet insurance issued to New Hampshire residents or sold in the state. This page explains those rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "nh_rsa", NH, "RSA chapter 402-P as shown November 30, 2026",
     [("Where the law is", "RSA chapter 402-P, sections 402-P:1 to 402-P:6"),
      ("In effect since", "January 1, 2024 (Laws of 2023, chapter 149)"),
      ("Free look period", "30 days from receiving the policy to return it, unless a claim has been filed (RSA 402-P:3, II)"),
      ("Free look on renewals", "Does not apply to renewals (RSA 402-P:3, II(c))"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (RSA 402-P:3, II(b))"),
      ("Waiting period for accidents", "Prohibited (RSA 402-P:4, II)"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (RSA 402-P:4, II)"),
      ("Veterinary exam to renew", "The insurer may not require one (RSA 402-P:4, III)"),
      ("Who must prove a condition is preexisting", "The insurer (RSA 402-P:4, I)")],
     [("Who the law covers",
       "<p>Chapter 402-P covers pet insurance issued to New Hampshire residents, sold or offered in the state, or delivered or issued for delivery in the state. New Hampshire's other insurance laws still apply, and this chapter controls where the two differ.</p>"
       "<p>The chapter also says who may sell it: anyone licensed as an insurance producer in a major line of authority may sell, solicit and negotiate pet insurance. Unlike some other states' pet insurance laws, the chapter has no separate training requirement for sellers and no penalty section of its own. It gives the insurance commissioner power to adopt rules.</p>"),
      ("A 30-day free look, for new policies only",
       "<p>You have 30 days from the day you receive a new policy, certificate or rider to examine it and return it, as long as no claim has been filed. The insurer must refund the premium within 30 days after it receives the returned policy.</p>"
       "<p>New Hampshire spells out one limit that is easy to miss: the right to return does not apply to renewals. It is a right you get when you first buy.</p>"),
      ("Waiting periods are capped",
       "<p>A waiting period is the time after a policy starts before some coverage begins. In New Hampshire, waiting periods for accidents are prohibited. For illnesses and for orthopedic conditions that do not result from an accident, a waiting period may not exceed 30 days.</p>"
       "<p>A policy that uses a waiting period must let you waive it by completing a medical examination of your pet. The insurer may require a licensed veterinarian to do the examination, and may require it after purchase. You pay for the examination unless the policy says the insurer covers it. Under the chapter's definition, waiting periods may not be applied to renewals of existing coverage.</p>"),
      ("Preexisting conditions and renewals",
       "<p>If an insurer excludes a claim as a preexisting condition, the insurer must prove that the exclusion applies to the condition claimed. A condition that was covered in the preceding policy period is not treated as preexisting at renewal, provided there was no break in coverage. That last condition matters: letting a policy lapse and buying again can change how a condition is treated.</p>"
       "<p>The insurer may not require a veterinary examination of your pet in order to renew.</p>"),
      ("What the insurer must tell you",
       "<p>The insurer must disclose whether the policy excludes preexisting, hereditary, congenital or chronic conditions, and must state that other exclusions may apply. It must disclose waiting or affiliation periods, deductibles, coinsurance, and annual or lifetime limits, and whether your claim history, your pet's age or your location affects coverage or premiums.</p>"
       "<p>A document called the \"Insurer Disclosure of Important Policy Provisions\" must be delivered in at least 12-point type. A written notice in 12-point boldface must give the Insurance Department's mailing address, toll-free telephone number and website address.</p>"),
      ("Wellness plans are kept separate",
       "<p>An insurer may not market a wellness program as pet insurance. If it sells one, buying it cannot be a condition of buying insurance, its costs and terms must be kept separate, it may not duplicate the insurance coverage, its advertising may not be misleading, and a 12-point boldface notice must say that wellness programs are not insurance. Wellness benefits written into the insurance contract itself count as insurance. Your eligibility for a policy cannot depend on joining, or not joining, a wellness program.</p>")],
     [["How long is the free look period for pet insurance in New Hampshire?", "30 days from the day you receive a new policy, under RSA 402-P:3, II. It does not apply if a claim has been filed, and it does not apply to renewals."],
      ["Can a New Hampshire pet insurer apply a waiting period to accidents?", "No. RSA 402-P:4, II prohibits waiting periods for accidents and caps waiting periods for illness and orthopedic conditions at 30 days."],
      ["Who can sell pet insurance in New Hampshire?", "Under RSA 402-P:2, V, anyone licensed as an insurance producer in a major line of authority may sell, solicit and negotiate pet insurance."]])

# ---------------- Ohio ----------------
OH = "https://codes.ohio.gov/ohio-revised-code/chapter-3970"
page("ohio", "Ohio", "pet insurance ohio", "Pet Insurance in Ohio: What State Law Requires",
     "Pet insurance in Ohio: what Revised Code chapter 3970 requires",
     "Ohio's pet insurance law in plain words: 30 days to cancel for a full refund, no waiting period for accidents, a 30-day cap on illness waiting periods, and required disclosures.",
     "Ohio's pet insurance law is chapter 3970 of the Ohio Revised Code. It was enacted by Senate Bill 175 of the 135th General Assembly and took effect on January 22, 2025. It sets rules for pet insurance issued to Ohio residents or sold in the state. This page explains those rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "oh_orc", OH, "Ohio Revised Code chapter 3970 as shown November 30, 2026",
     [("Where the law is", "Ohio Revised Code chapter 3970, sections 3970.01 to 3970.08"),
      ("In effect since", "January 22, 2025 (Senate Bill 175, 135th General Assembly)"),
      ("Right to cancel", "30 days after first receiving the policy, for a full refund, if no claim has been made (section 3970.04(B)(1))"),
      ("Refund deadline", "Within 30 days after the insurer receives timely notice of cancellation (section 3970.04(B)(1))"),
      ("Waiting period for accidents", "Does not apply to accidents (section 3970.05(C)(2))"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (section 3970.05(C)(1))"),
      ("Waiting period at renewal", "Not allowed on a renewal of existing coverage (section 3970.05(C)(5))"),
      ("Who must prove a condition is preexisting", "The insurer (section 3970.05(A))")],
     [("Who the law covers",
       "<p>Chapter 3970 applies to pet insurance policies issued to an Ohio resident, sold, solicited or negotiated in Ohio, or delivered or issued for delivery in Ohio. Where the chapter is specific, it overrides conflicting general insurance law.</p>"),
      ("30 days to cancel for a full refund",
       "<p>Ohio frames the free look as a right to cancel. You may cancel within 30 days after you first receive the policy, rider or certificate and get a full refund, provided no claim has been made under the insurance. The insurer must issue the refund within 30 days after it receives your timely notice of cancellation.</p>"
       "<p>A notice of this right must be prominently printed on, or attached to, the first page of the policy.</p>"),
      ("Waiting periods are capped",
       "<p>A waiting period is the time after a policy starts before some coverage begins. In Ohio a waiting period may be no longer than 30 days, and it may apply only to illnesses or orthopedic conditions that do not result from an accident. It does not apply to accidents.</p>"
       "<p>The policy must allow the waiting period to be waived after a medical examination. The insurer may require a licensed veterinarian to perform it after purchase. You pay for it unless the policy says the insurer pays. A waiting period cannot be applied to a renewal of existing coverage.</p>"),
      ("Preexisting conditions and renewals",
       "<p>The insurer bears the burden of proving that a preexisting condition exclusion applies to the condition in your claim. A condition that was covered under a policy is not a preexisting condition under any renewal of that policy.</p>"
       "<p>One difference from several other states: the Ohio chapter, as published, does not contain a line barring insurers from requiring a veterinary examination at renewal. If that matters to you, check the renewal terms in the policy itself.</p>"),
      ("What the insurer must tell you",
       "<p>The insurer must disclose exclusions for preexisting, hereditary, congenital and chronic conditions, and any other exclusions. It must disclose waiting and affiliation periods, deductibles, coinsurance and limits. It must say whether your claim history, your pet's age or your location affects coverage or premiums, and whether the underwriter is different from the brand name used in marketing.</p>"
       "<p>How claims are paid, any benefit schedule, and the basis for usual and customary fees must be disclosed, with links on the insurer's website. A document called the \"Insurer Disclosure of Important Policy Provisions\" must be posted online and provided in at least twelve-point font when a new policy is delivered. The policy must give the insurer's address and customer service telephone number, and if it was issued through an agent, tell you to contact that agent.</p>"),
      ("Wellness plans, trained agents and rules",
       "<p>Eligibility for pet insurance cannot be conditioned on taking part in a wellness program, and a wellness program cannot be marketed as pet insurance. If an insurer sells one, it cannot be required for buying insurance, its costs and terms must be kept separate, it may not duplicate the insurance, and buyers must be told it is not pet insurance. Coverage inside a pet insurance policy is insurance even if it is labelled a wellness benefit.</p>"
       "<p>An agent must be licensed and trained before selling. The training covers preexisting conditions and waiting periods, the difference between insurance and wellness programs, hereditary, congenital and chronic conditions, and rating, underwriting and renewal. The chapter sets no penalties itself. It lets the superintendent of insurance adopt rules to enforce it, and those rules may include penalties.</p>")],
     [["How long do I have to cancel pet insurance in Ohio for a full refund?", "30 days after you first receive the policy, under section 3970.04(B)(1), if no claim has been made."],
      ["Can an Ohio pet insurer apply a waiting period to accidents?", "No. Under section 3970.05(C), a waiting period of up to 30 days may apply to illnesses and orthopedic conditions not resulting from an accident, and it does not apply to accidents."],
      ["When did Ohio's pet insurance law take effect?", "January 22, 2025. It was enacted by Senate Bill 175 of the 135th General Assembly."]])

# ---------------- Rhode Island ----------------
RI = "https://webserver.rilegislature.gov/Statutes/TITLE27/27-83/INDEX.htm"
page("rhode-island", "Rhode Island", "pet insurance rhode island", "Pet Insurance in Rhode Island: What the Pet Insurance Act Requires",
     "Pet insurance in Rhode Island: what the Pet Insurance Act requires",
     "Rhode Island's Pet Insurance Act in plain words: a 15-day free look, no waiting period for accidents, a 30-day cap on illness waiting periods, and what insurers must disclose.",
     "Rhode Island's pet insurance law is chapter 83 of title 27 of the General Laws, the Pet Insurance Act. It was enacted by Public Laws 2025, chapters 422 and 423, and took effect on January 1, 2026. This page explains its rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "ri_gl", RI, "Rhode Island General Laws as shown November 30, 2026",
     [("Where the law is", "Rhode Island General Laws, title 27, chapter 83, sections 27-83-1 to 27-83-7 (the Pet Insurance Act)"),
      ("In effect since", "January 1, 2026 (P.L. 2025, chapters 422 and 423)"),
      ("Free look period", "15 days from receiving the policy to return it, unless a claim has been filed (section 27-83-3(b))"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (section 27-83-3(b))"),
      ("Waiting period for accidents", "Prohibited (section 27-83-4(b))"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (section 27-83-4(b))"),
      ("Veterinary exam to renew", "The insurer may not require one (section 27-83-4)"),
      ("Who must prove a condition is preexisting", "The insurer (section 27-83-4(a))"),
      ("Penalties", "Violations are subject to penalties under section 42-14-16 of the General Laws (section 27-83-7)")],
     [("A new law, in force since January 1, 2026",
       "<p>Rhode Island's Pet Insurance Act is one of the newer state pet insurance laws. It has seven sections: scope and purpose, definitions, disclosures, policy conditions, sales practices for wellness programs, insurance producer training, and violations.</p>"),
      ("A 15-day free look",
       "<p>You have 15 days from the day you receive a new policy, certificate or rider to examine it and return it. The right does not apply if you have filed a claim. The company must refund the premium within 30 days after it receives the returned policy.</p>"
       "<p>Fifteen days is half the 30 days that some other states give, so the date the policy reaches you matters.</p>"),
      ("Waiting periods are capped",
       "<p>A waiting period is the time after a policy starts before some coverage begins. Rhode Island prohibits waiting periods for accidents. Waiting periods for illnesses, or for orthopedic conditions that do not result from an accident, may not exceed 30 days.</p>"
       "<p>An insurer that uses a waiting period must include a provision letting it be waived after a medical examination. The insurer may require a licensed veterinarian to carry out the examination after purchase. You pay for it unless the policy says the insurer will.</p>"),
      ("Preexisting conditions and renewals",
       "<p>An insurer that relies on a preexisting condition exclusion must prove that the exclusion applies to the condition being claimed. The insurer may not require a veterinary examination of the covered pet for the policy to be renewed.</p>"),
      ("What the insurer must tell you",
       "<p>The insurer must disclose whether the policy excludes preexisting conditions, hereditary disorders, congenital anomalies or chronic conditions, and must state that other exclusions may apply if there are any. It must disclose waiting or affiliation periods, deductibles, coinsurance, and annual or lifetime limits. It must say whether it reduces coverage or raises premiums based on claim history, the pet's age, or a change in where you live, and whether the underwriting company differs from the marketing brand name.</p>"
       "<p>Benefit schedules, the formula for paying claims, and the basis for usual and customary fees must be disclosed. So must any veterinary examination requirement and any waiting period. A document called the \"Insurer Disclosure of Important Policy Provisions\" must be posted on the insurer's website and provided in at least 12-point type when the policy is delivered. A notice in 12-point boldface must give the address and customer service telephone number of the insurer or its agent or broker.</p>"),
      ("Wellness plans and penalties",
       "<p>Your eligibility to buy pet insurance cannot depend on joining, or not joining, a separate wellness program. If prescriptive, wellness or other non-insurance benefits are written into a policy, they become part of the contract and must follow the insurance code.</p>"
       "<p>Violations of the Act are subject to penalties under section 42-14-16 of the General Laws.</p>")],
     [["How long is the free look period for pet insurance in Rhode Island?", "15 days from the day you receive the policy, under section 27-83-3(b). It does not apply if you have filed a claim."],
      ["When did Rhode Island's Pet Insurance Act take effect?", "January 1, 2026. It was enacted by Public Laws 2025, chapters 422 and 423."],
      ["Can a Rhode Island pet insurer apply a waiting period to accidents?", "No. Section 27-83-4(b) prohibits waiting periods for accidents and caps waiting periods for illness and orthopedic conditions at 30 days."]])

# ---------------- Maryland ----------------
MD = "https://mgaleg.maryland.gov/mgawebsite/Laws/StatuteText?article=gin&section=19-1104&enactments=false"
page("maryland", "Maryland", "pet insurance maryland", "Pet Insurance in Maryland: What State Law Requires",
     "Pet insurance in Maryland: what the Insurance Article requires",
     "Maryland's pet insurance law in plain words: 10 days to cancel with a prorated refund, a 30-day cap on illness waiting periods, none after an accident, and required disclosures.",
     "Maryland's pet insurance rules are in title 19, subtitle 11 of the Insurance Article of the Maryland Code. They apply to pet insurance policies issued to Maryland residents or sold in the state. Maryland's cancellation right works differently from most other states, so it is worth reading closely. This page explains the rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "md_code", MD, "Maryland Code, Insurance Article, as shown November 30, 2026",
     [("Where the law is", "Maryland Code, Insurance Article, title 19, subtitle 11 (sections 19-1103 to 19-1105 read for this page)"),
      ("Right to cancel", "Within 10 days after the policy is delivered (section 19-1104(b))"),
      ("Refund on cancelling", "A prorated share of the premium for the rest of the policy term; none if a claim has been made (section 19-1104(b))"),
      ("Waiting period after an accident", "Not allowed for an illness or orthopedic condition that results from an accident (section 19-1105(b)(1))"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (section 19-1105(b)(1))"),
      ("Medical exam to renew", "The insurer may not require one (section 19-1105(d))"),
      ("Who must prove a condition is preexisting", "The insurer (section 19-1105(a)(2))"),
      ("When a claim is filed", "After you have paid the veterinary practitioner (section 19-1105(c))")],
     [("Who the law covers",
       "<p>The subtitle applies only to pet insurance policies or certificates issued to a resident of Maryland, or sold, solicited, negotiated or offered in the state. The rest of the Insurance Article also applies to pet insurance. Where a specific rule in this subtitle conflicts with a general rule, the specific rule controls.</p>"),
      ("10 days to cancel, with a prorated refund",
       "<p>Maryland handles the early-cancellation right differently from most states with a pet insurance law. The policy must carry a notice that you may surrender it for cancellation within 10 days after the date it is delivered to you. If you cancel in that window, you get back a prorated share of the premium for the rest of the policy term.</p>"
       "<p>Two things stand out. Ten days is shorter than the 15 or 30 days other states give. And the refund is prorated rather than described as a full refund. You are not entitled to that refund if you have made a claim under the policy.</p>"),
      ("Waiting periods are capped",
       "<p>A waiting period is the time after a policy starts before coverage begins. In Maryland an insurer may impose a waiting period of no more than 30 days for an illness or orthopedic condition that does not result from an accident. It may not impose any waiting period for an illness or orthopedic condition that results from an accident.</p>"
       "<p>A policy with a waiting period must allow it to be waived after a medical examination. The insurer may require the examination to be done by a veterinary practitioner after you buy. You pay for it unless the policy says the insurer pays. The insurer may say what the examination includes and ask for documentation, but may not unreasonably restrict your ability to waive the waiting period. Waiting period requirements must be clearly and prominently disclosed before you buy.</p>"),
      ("Preexisting conditions, claims and renewals",
       "<p>An insurer may exclude preexisting conditions if it makes appropriate disclosure. If it relies on the exclusion, the insurer has the burden of proving that it applies to the condition being claimed.</p>"
       "<p>Maryland also writes the usual claims sequence into law: you file a claim only after paying the veterinary practitioner. In other words, pet insurance here is reimbursement, and you should expect to pay the bill first.</p>"
       "<p>The insurer may not require a medical examination of your pet as a condition of renewal.</p>"),
      ("What the insurer must tell you",
       "<p>The insurer must disclose all policy exclusions, including those for preexisting, hereditary, congenital and chronic conditions. It must disclose provisions that limit coverage through waiting periods, deductibles, coinsurance, or annual or lifetime limits. It must say whether your claim history, your pet's age, or a change in location reduces coverage or raises premiums, and must identify the underwriter if it differs from the brand name.</p>"
       "<p>How claim payments are calculated, any benefit schedule, and the basis for usual and customary fees must be in the policy and linked from the insurer's website. A separate document in 12-point type, titled \"Insurer Disclosure of Important Policy Provisions\", must come with the policy. A notice in 12-point boldface must give the Maryland Insurance Administration's mailing address, toll-free telephone number and website, and the address and customer service number of the insurer or its producer.</p>"),
      ("Wellness plans",
       "<p>An insurer may not make your eligibility to buy a policy depend on joining, or not joining, a separate wellness program. Prescriptive, wellness or other noninsurance benefits that are written into a pet policy are part of the policy and are subject to the Insurance Article.</p>")],
     [["How long do I have to cancel pet insurance in Maryland?", "10 days after the policy is delivered, under section 19-1104(b) of the Insurance Article. The refund is a prorated share of the premium, and there is none if you have made a claim."],
      ["Can a Maryland pet insurer apply a waiting period after an accident?", "No. Section 19-1105(b)(1) bars a waiting period for an illness or orthopedic condition that results from an accident, and caps other waiting periods at 30 days."],
      ["Do I pay the vet first in Maryland?", "Yes. Under section 19-1105(c), a claim is submitted after you have paid the veterinary practitioner."]])

# ---------------- Vermont ----------------
VT = "https://legislature.vermont.gov/statutes/fullchapter/08/149"
page("vermont", "Vermont", "pet insurance vermont", "Pet Insurance in Vermont: What State Law Requires",
     "Pet insurance in Vermont: what 8 V.S.A. chapter 149 requires",
     "Vermont's pet insurance law in plain words: a 30-day free look, a 180-day limit on what counts as preexisting, a 30-day cap on illness waiting periods, and required disclosures.",
     "Vermont's pet insurance law is chapter 149 of title 8 of the Vermont Statutes Annotated, sections 7151 to 7159. It was added by Act 110 of the 2023 adjourned session and took effect on July 1, 2025. It goes further than most state pet insurance laws in two places: it limits how far back an insurer can look for a preexisting condition, and it says how soon coverage must start. This page explains the rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "vt_statutes", VT, "Vermont Statutes Online as shown November 30, 2026",
     [("Where the law is", "8 V.S.A. chapter 149, sections 7151 to 7159"),
      ("In effect since", "July 1, 2025 (2023, No. 110 (Adj. Sess.), section 28)"),
      ("Free look period", "30 days after receiving the policy to return it, unless a claim has been filed (section 7154(b)(1))"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (section 7154(b)(2))"),
      ("Look-back for preexisting conditions", "180 days before the policy's effective date, or during a waiting period (section 7153(c)(6))"),
      ("Waiting period for accidents", "Prohibited (section 7155(b))"),
      ("Waiting period for illness and orthopedic conditions", "No more than 30 days from the policy's effective date (section 7155(b))"),
      ("When coverage must start", "Not later than 12:01 a.m. on the second calendar day after the premium is paid (section 7155(b))"),
      ("Veterinary exam to renew", "The insurer may not require one (section 7155(c))"),
      ("Who must prove a condition is preexisting", "The insurer (section 7155(a))")],
     [("Who the law covers",
       "<p>The chapter covers pet insurance policies issued to Vermont residents, sold or offered in Vermont, or delivered or issued for delivery in Vermont. Other Vermont insurance law still applies, and this chapter takes priority over general provisions that conflict with it.</p>"),
      ("A 30-day free look",
       "<p>You may return a new policy within 30 days after you receive it if you are not satisfied for any reason, and get your premium back. The company must make the refund within 30 days after it receives the returned policy. The right does not apply once you have filed a claim.</p>"),
      ("A 180-day limit on \"preexisting\"",
       "<p>In most states with a pet insurance law, a condition can count as preexisting if the pet showed signs of it, was treated for it, or a vet gave advice about it at any time before the policy began. Vermont narrows that. Its definition reaches back only 180 days before the policy's effective date, plus any waiting period.</p>"
       "<p>The insurer may still exclude preexisting conditions if it discloses the exclusion, and it has the burden of proving that the exclusion applies to the condition in your claim. A condition that was covered under your policy cannot be treated as preexisting when the policy renews.</p>"),
      ("Waiting periods, and when coverage starts",
       "<p>Waiting periods for accidents are prohibited. For illnesses, and for orthopedic conditions that do not result from an accident, a waiting period may be no more than 30 days from the policy's effective date.</p>"
       "<p>Vermont also sets a start time. Coverage must take effect not later than 12:01 a.m. on the second calendar day after the premium is paid. A policy that has no waiting period at all may instead set an effective date up to 15 calendar days after purchase, if that is clearly disclosed.</p>"
       "<p>A policy with a waiting period must let you waive it after a medical examination. The insurer may require a licensed veterinarian to do the examination after you buy. You pay for it unless the policy says the insurer pays. A waiting period may not be applied to a renewal of existing coverage, and the insurer may not require a veterinary examination to renew.</p>"),
      ("What the insurer must tell you",
       "<p>The insurer must disclose whether the policy excludes preexisting conditions, hereditary disorders, congenital anomalies or disorders, or chronic conditions, and must state that other exclusions may apply. It must disclose waiting or affiliation periods, deductibles, coinsurance, and annual or lifetime limits. It must say whether it reduces coverage or raises premiums based on your claim history, your pet's age, or a change in where you live, and whether the underwriting company differs from the brand name.</p>"
       "<p>A document called the \"Insurer Disclosure of Important Policy Provisions\" must be delivered in at least 12-point type. A notice in 12-point boldface must give the Department of Financial Regulation's mailing address, toll-free telephone number and website, and the address and customer service number of the insurer or broker.</p>"),
      ("Wellness plans, trained sellers and penalties",
       "<p>A wellness program may not be marketed as pet insurance. If one is sold, it cannot be required for buying insurance, its costs and terms must be separate, it may not duplicate the insurance coverage, its advertising may not be misleading, and it must carry a notice that it is not insurance. Your eligibility for insurance cannot depend on taking part in a wellness program.</p>"
       "<p>A producer must be licensed and trained before selling pet insurance. The training covers preexisting conditions and waiting periods, the difference between insurance and wellness programs, hereditary, congenital and chronic conditions, and rating, underwriting and renewal. Violations of the chapter are subject to the penalties and enforcement provisions of section 3661 of title 8.</p>")],
     [["How far back can a Vermont pet insurer look for a preexisting condition?", "180 days before the policy's effective date, plus any waiting period, under the definition in 8 V.S.A. section 7153."],
      ["How long is the free look period for pet insurance in Vermont?", "30 days after you receive the policy, under 8 V.S.A. section 7154(b). It does not apply once you have filed a claim."],
      ["How soon must pet insurance coverage start in Vermont?", "Not later than 12:01 a.m. on the second calendar day after the premium is paid, under 8 V.S.A. section 7155(b). A policy with no waiting period may set an effective date up to 15 calendar days after purchase if that is clearly disclosed."]])

# ---------------- Louisiana ----------------
LA = "https://www.legis.la.gov/legis/Law.aspx?d=1337084"
page("louisiana", "Louisiana", "pet insurance louisiana", "Pet Insurance in Louisiana: What State Law Requires",
     "Pet insurance in Louisiana: what R.S. 22:1371 to 22:1375 require",
     "Louisiana's pet insurance law in plain words: a 15-day free look, no waiting period for accidents, a 30-day cap on illness waiting periods, and what insurers must disclose.",
     "Louisiana's pet insurance law is in sections 22:1371 to 22:1375 of the Louisiana Revised Statutes. It was enacted by Act 94 of the 2023 regular session and took effect on January 1, 2024. This page explains its rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "la_rs", LA, "Louisiana Revised Statutes as shown November 30, 2026",
     [("Where the law is", "Louisiana Revised Statutes 22:1371 to 22:1375"),
      ("In effect since", "January 1, 2024 (Acts 2023, No. 94)"),
      ("Free look period", "15 days from receiving the policy to return it for a full refund, unless a claim has been filed (R.S. 22:1372(B))"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (R.S. 22:1372(B))"),
      ("Waiting period for accidents", "Prohibited (R.S. 22:1373(B))"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (R.S. 22:1373(B))"),
      ("Veterinary exam to renew", "The insurer may not require one (R.S. 22:1373)"),
      ("Who must prove a condition is preexisting", "The insurer (R.S. 22:1373(A))")],
     [("Five sections, in force since 2024",
       "<p>Louisiana's law is short. Section 22:1371 sets definitions, 22:1372 covers disclosures and the right to return a policy, 22:1373 covers policy conditions, and the remaining sections deal with wellness programs and related matters. The rules below come from sections 1372 and 1373.</p>"),
      ("A 15-day free look",
       "<p>You have 15 days from the day you receive a new policy, certificate or endorsement to examine it and return it, to the company or to its agent or producer, if you are not satisfied for any reason. The company must refund the full premium within 30 days after it receives the returned policy, and the refund goes directly to the person who paid. A policy returned within the 15 days is void as if it had never been issued.</p>"
       "<p>The right does not apply if you have filed a claim. A statement of the right, with instructions for returning the policy, must appear on or be attached to the first page.</p>"),
      ("Waiting periods are capped",
       "<p>A waiting period is the time after a policy takes effect before some coverage begins. In Louisiana, waiting periods for accidents are prohibited. For illnesses, and for orthopedic conditions that do not result from an accident, a waiting period may not exceed 30 days.</p>"
       "<p>A policy that uses a waiting period must let it be waived once a medical examination is completed. The insurer may require a licensed veterinarian to perform the examination after purchase. The policyholder pays for it unless the policy says the insurer pays.</p>"),
      ("Preexisting conditions and renewals",
       "<p>An insurer may exclude preexisting conditions if it gives the policyholder the required disclosures. When it relies on that exclusion, the insurer has the burden of proving that it applies to the condition for which the claim is made. The insurer may not require a veterinary examination for a policy to be renewed.</p>"),
      ("What the insurer must tell you",
       "<p>The insurer must disclose whether the policy excludes preexisting conditions, hereditary disorders, congenital anomalies or chronic conditions, and must state that other exclusions may apply if there are more. It must disclose any waiting or affiliation period, deductible, coinsurance, and annual or lifetime limit. It must say whether it reduces coverage or raises premiums based on claim history, the pet's age, or a change in the insured's location, and whether the underwriting company differs from the brand name.</p>"
       "<p>How claim payments are calculated, any benefit schedule, and any usual-and-customary fee method must be disclosed and linked from the website of the insurer or its program administrator. A separate document, the \"Insurer Disclosure of Important Policy Provisions\", must be printed in at least twelve-point type. A notice in twelve-point boldface must give the Department of Insurance's mailing address, toll-free telephone number and website, and the insurer's or broker's address and customer service number.</p>"),
      ("Wellness plans",
       "<p>Pet insurers and producers may not market a wellness program as pet insurance. If one is sold, buying it cannot be a requirement for buying pet insurance, its costs and its terms must be separate and identifiable, it may not duplicate the policy's coverage, and its advertising may not be misleading. Benefits inside a pet insurance policy that are described as wellness benefits are insurance. Buying a policy cannot depend on joining, or not joining, a separate wellness program.</p>")],
     [["How long is the free look period for pet insurance in Louisiana?", "15 days from the day you receive the policy, under R.S. 22:1372(B). It does not apply if you have filed a claim."],
      ["Can a Louisiana pet insurer apply a waiting period to accidents?", "No. R.S. 22:1373(B) prohibits waiting periods for accidents and caps waiting periods for illness and orthopedic conditions at 30 days."],
      ["When did Louisiana's pet insurance law take effect?", "January 1, 2024. It was enacted by Act 94 of the 2023 regular session."]])

# ---------------- Pennsylvania ----------------
PA = "https://www.palegis.us/statutes/consolidated/view-statute?iFrame=true&txtType=HTM&ttl=40&div=0&chpt=47"
page("pennsylvania", "Pennsylvania", "pet insurance pennsylvania", "Pet Insurance in Pennsylvania: What State Law Requires",
     "Pet insurance in Pennsylvania: what 40 Pa.C.S. chapter 47 requires",
     "Pennsylvania's pet insurance law in plain words: a 30-day free look, no waiting period for accidents, a 30-day cap on illness waiting periods, and penalties up to $5,000 per violation.",
     "Pennsylvania's pet insurance law is chapter 47 of title 40 of the Pennsylvania Consolidated Statutes, sections 4701 to 4711. It was added by Act 19 of 2024, approved on June 10, 2024 and effective 180 days later. Unlike several other states' laws, it spells out the penalties for breaking it. This page explains the rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "pa_cs", PA, "Pennsylvania Consolidated Statutes as shown November 30, 2026",
     [("Where the law is", "40 Pa.C.S. chapter 47, sections 4701 to 4711"),
      ("Enacted by", "Act of June 10, 2024, P.L. 373, No. 19, effective in 180 days"),
      ("Free look period", "30 days from receiving the policy to return it, unless a claim has been filed (section 4704)"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (section 4704(a))"),
      ("Waiting period for accidents", "Prohibited (section 4706(b)(1))"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (section 4706(b)(2))"),
      ("Waiting period at renewal", "Not allowed on a renewal of existing coverage (section 4702)"),
      ("Veterinary exam to renew", "The insurer may not require one (section 4706(c))"),
      ("Who must prove a condition is preexisting", "The insurer (section 4706(a)(2))"),
      ("Civil penalty", "Up to $5,000 for each violation, after a hearing (section 4710)")],
     [("Who the law covers",
       "<p>Chapter 47 applies to a pet insurance policy that is sold, solicited or negotiated in Pennsylvania and issued to a Pennsylvania resident, or that is delivered or issued for delivery in the Commonwealth. Its stated purpose is a single legal framework for selling pet insurance in Pennsylvania.</p>"),
      ("A 30-day free look",
       "<p>You have 30 days from receiving a pet insurance policy to examine it and return it. The insurer must refund the premium within 30 days after it receives the returned policy. The right does not apply to an insured who has already filed a claim under the policy. The notice that explains this must be printed in at least 12-point type.</p>"),
      ("Waiting periods are capped",
       "<p>A waiting period for an accident is prohibited. For an illness, or an orthopedic condition that does not result from an accident, a waiting period is allowed but may not exceed 30 days, and it must be clearly and prominently disclosed before you buy.</p>"
       "<p>The policy must let you waive the waiting period after a medical examination. The insurer may require a veterinarian to perform it. You pay for the examination unless the policy says the insurer pays. The insurer may set out what the examination covers and what documents it needs, but not in a way that unreasonably restricts the waiver. A waiting period may not be applied to a renewal of existing coverage.</p>"),
      ("Preexisting conditions and renewals",
       "<p>An insurer may exclude preexisting conditions if it follows the chapter's disclosure rules. It bears the burden of proving that the exclusion applies to the condition claimed. A condition covered by the policy may not be considered preexisting upon any renewal, and the insurer may not require a veterinary examination when you renew.</p>"),
      ("What the insurer must tell you",
       "<p>Pennsylvania requires a separate document in at least 12-point type, titled \"Insurer Disclosure of Important Policy Provisions\", that gathers the required disclosures and the free look right in one place. Among other things it must give clear and prominent notice of any waiting periods, and of any veterinary examination needed to start coverage, with a statement that the examination records may lead to a preexisting condition exclusion.</p>"
       "<p>A written notice in 12-point boldface must give the Insurance Department's mailing address, toll-free telephone number and website address, along with the address and customer service number of the insurer or its producer.</p>"),
      ("Wellness plans and trained sellers",
       "<p>A wellness program may not be described as pet insurance. Buying one cannot be required in order to buy a policy, its costs and terms must be separate and identifiable, it may not duplicate the policy's coverage, and its advertising must not be misleading. It must carry a 12-point boldface notice that it is not insurance. Eligibility for a policy cannot depend on taking part in a wellness program.</p>"
       "<p>A producer must be licensed in Pennsylvania and complete training before selling pet insurance. The training covers preexisting conditions and waiting periods, the difference between insurance and wellness programs, hereditary, congenital and chronic conditions, and rating, underwriting and renewal.</p>"),
      ("Penalties",
       "<p>If a hearing finds a violation of the chapter, the Insurance Commissioner may order the conduct to stop, suspend, revoke or refuse to issue or renew a license or certificate, impose a civil penalty of up to $5,000 for each violation, and order other remedies including restitution. A violation is also treated as an unfair method of competition and an unfair or deceptive act or practice under Pennsylvania's Unfair Insurance Practices Act.</p>")],
     [["How long is the free look period for pet insurance in Pennsylvania?", "30 days from receiving the policy, under 40 Pa.C.S. section 4704. It does not apply to an insured who has filed a claim."],
      ["What is the penalty for breaking Pennsylvania's pet insurance law?", "After a hearing, the Insurance Commissioner may impose a civil penalty of up to $5,000 for each violation, among other remedies, under 40 Pa.C.S. section 4710."],
      ["Can a Pennsylvania pet insurer apply a waiting period to accidents?", "No. Section 4706(b) prohibits a waiting period for an accident and caps waiting periods for illness and orthopedic conditions at 30 days."]])

# ---------------- New Jersey (law starts January 1, 2027) ----------------
NJ = "https://pub.njleg.gov/Bills/2024/PL25/224_.HTM"
page("new-jersey", "New Jersey", "pet insurance new jersey", "Pet Insurance in New Jersey: The New Law Starting January 1, 2027",
     "Pet insurance in New Jersey: what the Pet Insurance Act requires from January 1, 2027",
     "New Jersey's Pet Insurance Act in plain words: it starts January 1, 2027, with a free look of 30 business days, no waiting period for accidents and a 30-day cap for illness.",
     "New Jersey passed its Pet Insurance Act as Public Law 2025, chapter 224, approved on January 12, 2026. The act says it takes effect on the first day of the 12th month after enactment, which is January 1, 2027. Until that day, these rules are not yet in force, and what you get is whatever your policy says. This page explains what the law will require, in plain words, with the section for each rule. It is a summary of the law, not legal advice.",
     "nj_leg", NJ, "New Jersey Legislature chapter law text as shown November 30, 2026",
     [("Where the law is", "P.L.2025, c.224, the Pet Insurance Act (C.17:46D-3 and following)"),
      ("Approved", "January 12, 2026"),
      ("Takes effect", "January 1, 2027: the first day of the 12th month after enactment (section 11)"),
      ("Free look period", "From January 1, 2027: 30 business days after receiving the policy to return it, unless a claim has been filed (section 5.b.)"),
      ("Refund deadline in the required notice", "Within 30 days after the insurer receives the returned policy (section 5.b.(2))"),
      ("Waiting period for accidents", "Prohibited (section 6.b.)"),
      ("Waiting period for illness and orthopedic conditions", "No more than 30 days (section 6.b.)"),
      ("When coverage must start", "By 12:01 a.m. on the second calendar day after purchase, with four listed exceptions (section 6.b.)"),
      ("Veterinary exam to renew", "The insurer may not require one (section 6.c.)"),
      ("Who must prove a condition is preexisting", "The insurer (section 6.a.)")],
     [("Not in force until January 1, 2027",
       "<p>The Governor approved the act on January 12, 2026. Its last section says it takes effect on the first day of the 12th month after enactment. That day is January 1, 2027. If you buy or renew before then, the rules on this page do not yet bind your insurer, so read the policy itself for its waiting periods and its cancellation terms.</p>"),
      ("Who the law covers",
       "<p>The act applies to pet insurance policies issued to New Jersey residents, policies sold, solicited, negotiated or offered in New Jersey, and policies or certificates delivered or issued for delivery in the state. New Jersey's other insurance laws still apply, and this act takes priority where a general rule conflicts with it.</p>"),
      ("A free look of 30 business days",
       "<p>If you have not filed a claim, you may return a new policy, certificate or rider within 30 business days of receiving it and get your premium back. You do not have to give a reason, and the policy is then treated as if it had never been issued. The notice the insurer must give you says the refund will be made within 30 days after the company receives the returned policy.</p>"
       "<p>Note the wording: New Jersey counts business days. Most other state pet insurance laws count calendar days.</p>"),
      ("Waiting periods",
       "<p>An insurer may not use a waiting period for accidents. For illnesses, and for orthopedic conditions that do not result from an accident, a waiting period may not be longer than 30 days. Waiting periods may not be applied when you renew existing coverage.</p>"),
      ("When coverage starts",
       "<p>Coverage must be in effect by 12:01 a.m. on the second calendar day after you buy. The act lists four exceptions: when the insurer underwrites the pet individually, the clock runs from the day it decides the pet is eligible; a delay to set up how you will pay; group coverage through an employer or organisation, which may follow that plan's dates; and a policy with no waiting period for illness or orthopedic conditions, which may start up to 15 calendar days after purchase if that date is clearly disclosed and no premium is charged before it.</p>"),
      ("Preexisting conditions",
       "<p>A condition counts as preexisting if, before the policy's effective date or during a waiting period, a veterinarian gave medical advice about it, the pet was treated for it, or verifiable sources show the pet had signs or symptoms directly related to it. The insurer may exclude preexisting conditions, but it has the burden of proving that the exclusion applies to the condition in your claim. A condition that was covered under your policy cannot be treated as preexisting when the policy renews.</p>"),
      ("Renewals and wellness plans",
       "<p>The insurer may not require a veterinary examination of your pet in order to renew. A wellness program may not be marketed as pet insurance, you cannot be required to buy one to get a policy, and its cost and terms must be kept separate from the insurance. Whether you can get pet insurance may not depend on joining, or not joining, a separate wellness program.</p>")],
     [["Is New Jersey's pet insurance law in effect yet?", "Not until January 1, 2027. The act was approved on January 12, 2026 and takes effect on the first day of the 12th month after enactment."],
      ["How long is the free look period in New Jersey?", "From January 1, 2027, 30 business days after you receive the policy, as long as you have not filed a claim (section 5.b.)."],
      ["Can a pet insurer in New Jersey make me wait after an accident?", "Not once the act is in effect. Section 6.b. prohibits waiting periods for accidents and caps illness and orthopedic waiting periods at 30 days."],
      ["Does the New Jersey law set a deadline for paying claims?", "No. The act has no claims-payment deadline. It requires the insurer to disclose the basis it uses to decide claim payments."]])

# ---------------- Mississippi (act + Insurance Department regulation) ----------------
MS_ACT = "https://billstatus.ls.state.ms.us/documents/2023/html/SB/2200-2299/SB2228SG.htm"
MS_REG = "https://apps.mid.ms.gov/legal/regulations/Post-2012/20238reg.pdf"
page("mississippi", "Mississippi", "pet insurance mississippi", "Pet Insurance in Mississippi: What the Law and Regulation Require",
     "Pet insurance in Mississippi: what Senate Bill 2228 and the state regulation require",
     "Mississippi's pet insurance rules in plain words: a 30-day free look, no waiting period for accidents, a 30-day cap for illness, and a way to waive the wait with a vet exam.",
     "Mississippi's pet insurance rules come in two parts. The first is Senate Bill 2228 of the 2023 regular session, in force from July 1, 2023, which sets definitions and required disclosures and lets the Commissioner of Insurance write the detailed rules. The second is the Insurance Department's Pet Insurance Regulation (Title 19, Part 5, Chapter 6), in effect from January 1, 2024, which holds most of the protections buyers ask about: the free look, the limits on waiting periods and the rules on renewal. This page explains both in plain words and gives the section or rule for each point. It is a summary, not legal advice.",
     "ms_mid", MS_REG, "Mississippi Insurance Department regulation text as shown November 30, 2026",
     [("Where the rules are", "Senate Bill 2228 (2023 regular session) and the Insurance Department's Pet Insurance Regulation (Title 19, Part 5, Chapter 6)"),
      ("Act in force since", "July 1, 2023 (Senate Bill 2228, section 6)"),
      ("Regulation in effect since", "January 1, 2024 (Rule 6.08)"),
      ("Free look period", "30 days after receiving the policy to return it for a full refund, unless a claim has been filed (Rule 6.03(B)(1))"),
      ("Refund deadline", "Within 30 days after the company receives the returned policy (Rule 6.03(B)(2))"),
      ("Waiting period for accidents", "Prohibited (Rule 6.04(B))"),
      ("Waiting period for illness and orthopedic conditions", "No more than 30 days (Rule 6.04(B))"),
      ("Waiving the waiting period", "The policy must allow it on completion of a medical examination (Rule 6.04(B)(2))"),
      ("When coverage must start", "By 12:01 a.m. on the second calendar day after purchase, with listed exceptions (Rule 6.04(B)(1))"),
      ("Veterinary exam to renew", "The insurer must not require one (Rule 6.04(C))"),
      ("Who must prove a condition is preexisting", "The insurer (Rule 6.04(A))"),
      ("Fine for a violation", "Up to $5,000 per violation under Miss. Code Ann. section 83-5-17 (Rule 6.07)")],
     [("Two layers: an act and a regulation",
       "<p>Senate Bill 2228 applies to pet insurance policies issued to Mississippi residents, sold, solicited, negotiated or offered in Mississippi, and policies or certificates delivered or issued for delivery in the state. The act itself has no free look period and no cap on waiting periods. Instead, its section 5 lets the Commissioner of Insurance make rules on policy disclosures, policy conditions, sales practices for wellness programs and penalties. The Insurance Department used that power to adopt the Pet Insurance Regulation, which is where the day counts on this page come from.</p>"),
      ("A 30-day free look",
       "<p>Unless you have filed a claim, you have 30 days from the day you receive a policy to examine it and return it for a full refund of the premium. You can return it to the company or to the producer who sold it. The refund must be paid within 30 days after the company receives the returned policy, and the policy is then void as if it had never been issued.</p>"),
      ("Waiting periods, and how to waive one",
       "<p>Waiting periods for accidents are prohibited. For illnesses, and for orthopedic conditions that do not result from an accident, a waiting period may not be longer than 30 days. Waiting periods may not be applied when you renew existing coverage.</p>"
       "<p>An insurer that uses a waiting period must let you waive it by completing a medical examination of the pet. Under the rule, you pay for that examination unless the policy says the insurer will pay. The insurer may say what the examination must cover and ask for documentation, but it may not unreasonably restrict the waiver. Waiting periods and their requirements must be disclosed clearly and prominently before you buy.</p>"),
      ("When coverage starts",
       "<p>Coverage must be in effect by 12:01 a.m. on the second calendar day after purchase. The rule lists exceptions for individual underwriting, for setting up how the premium will be paid, and for employer or organisation plans. A policy with no waiting period for illness or orthopedic conditions may start up to 15 calendar days after purchase if that date is disclosed and no premium is charged before it.</p>"),
      ("Preexisting conditions and renewal",
       "<p>Under the act, a condition is preexisting if, before the policy's effective date or during a waiting period, a veterinarian gave medical advice about it, the pet was treated for it, or verifiable sources show the pet had signs or symptoms directly related to it. The insurer may exclude preexisting conditions with proper disclosure, but it has the burden of proving the exclusion applies to the condition in your claim. A condition that was covered under your policy cannot be treated as preexisting when the policy renews, and the insurer must not require a veterinary examination to renew.</p>"),
      ("What the insurer must tell you",
       "<p>The act requires the insurer to disclose whether the policy excludes preexisting conditions, hereditary disorders, congenital anomalies or disorders, or chronic conditions; whether coverage is limited by a waiting or affiliation period, a deductible, coinsurance, or an annual or lifetime limit; whether it reduces coverage or raises premiums based on your claim history, your pet's age or a change in where you live; and whether the company that underwrites the policy is different from the brand name used to sell it.</p>"),
      ("Wellness programs",
       "<p>A wellness program may not be marketed as pet insurance. You cannot be required to buy one in order to buy a policy, and its costs and terms must be kept separate and identifiable. Whether you can get pet insurance may not depend on joining, or not joining, a wellness program.</p>")],
     [["How long is the free look period for pet insurance in Mississippi?", "30 days from the day you receive the policy, as long as you have not filed a claim (Rule 6.03(B)(1))."],
      ["Can a pet insurer in Mississippi make me wait after an accident?", "No. Rule 6.04(B) prohibits waiting periods for accidents and caps illness and orthopedic waiting periods at 30 days."],
      ["Can I skip the waiting period in Mississippi?", "The policy must allow the waiting period to be waived when a medical examination of the pet is completed. You pay for the examination unless the policy says the insurer will (Rule 6.04(B))."],
      ["What is the penalty if an insurer breaks the Mississippi rules?", "Rule 6.07 provides for a fine of up to $5,000 per violation under Miss. Code Ann. section 83-5-17."]])
import json as _j
_p = ROOT / "data/pet/pages/state-mississippi.json"; _d = _j.loads(_p.read_text())
for _f in _d["facts"]:
    if _f["label"] == "Act in force since":
        _f.update(source="ms_leg", url=MS_ACT, as_of="Mississippi Legislature bill text (as sent to the Governor) as shown November 30, 2026")
_p.write_text(_j.dumps(_d, indent=1, ensure_ascii=False))

# ---------------- Nebraska ----------------
NE = "https://nebraskalegislature.gov/laws/statutes.php?statute=44-6506"
NE5 = "https://nebraskalegislature.gov/laws/statutes.php?statute=44-6505"
page("nebraska", "Nebraska", "pet insurance nebraska", "Pet Insurance in Nebraska: What State Law Requires",
     "Pet insurance in Nebraska: what the Pet Insurance Act requires",
     "Nebraska's Pet Insurance Act in plain words: a 30-day free look, no waiting period for accidents, a 30-day cap for illness, and a way to waive the wait with a vet exam.",
     "Nebraska's Pet Insurance Act is sections 44-6501 to 44-6510 of the Nebraska Revised Statutes. It was passed as Legislative Bill 296 in 2023, approved by the Governor on April 21, 2023, and became operative on January 1, 2024. This page explains the rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "ne_statutes", NE, "Nebraska Revised Statutes online as shown November 30, 2026",
     [("Where the law is", "Neb. Rev. Stat. sections 44-6501 to 44-6510, the Pet Insurance Act (Laws 2023, LB296)"),
      ("Operative since", "January 1, 2024 (LB296, section 13)"),
      ("Free look period", "30 days from receiving the policy to return it for a full refund, unless a claim has been filed (section 44-6505(2)(a))"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (section 44-6505(2)(b))"),
      ("Waiting period for accidents", "Prohibited (section 44-6506(2)(a))"),
      ("Waiting period for illness and orthopedic conditions", "May not exceed 30 days (section 44-6506(2)(a))"),
      ("Waiving the waiting period", "The policy must allow it on completion of a medical examination (section 44-6506(2)(b))"),
      ("Veterinary exam to renew", "The insurer may not require one (section 44-6506(3))"),
      ("Who must prove a condition is preexisting", "The insurer (section 44-6506(1))"),
      ("A violation is", "An unfair trade practice under the Unfair Insurance Trade Practices Act (section 44-6510)")],
     [("Who the law covers",
       "<p>The act applies to pet insurance policies issued to Nebraska residents and sold or offered in Nebraska, and to policies delivered or issued for delivery in the state.</p>"),
      ("A 30-day free look",
       "<p>Unless you have filed a claim, you may return a new policy within 30 days of the date you receive it and get a full refund of the premium, for any reason. The insurer must make the refund within 30 days after it receives the returned policy, and the policy is then void as if it had never been issued. The notice of this right must be printed prominently on the first page of the policy or attached to it.</p>"),
      ("Waiting periods, and how to waive one",
       "<p>Waiting periods for accidents are prohibited. For illnesses, and for orthopedic conditions that are not caused by an accident, a waiting period may not exceed 30 days. Under the act's definitions, a waiting period may not be applied to a renewal of existing coverage.</p>"
       "<p>A policy that has a waiting period must let you waive it once a medical examination of the pet is completed. The insurer may require the examination to be done by a veterinarian and to be documented.</p>"),
      ("Preexisting conditions",
       "<p>A condition is preexisting if, before the policy's effective date or during a waiting period, a veterinarian gave medical advice about it, the pet was treated for it, or verifiable sources show signs or symptoms related to it. The insurer has the burden of proving that the preexisting condition exclusion applies to the condition in your claim. A condition that was covered under your policy cannot be treated as preexisting when the policy is renewed.</p>"),
      ("Renewals and wellness programs",
       "<p>The insurer may not require a veterinary examination of your pet in order to renew. A wellness program may not be marketed as pet insurance, must be kept separate from the policy, and cannot be required in order to buy a policy. Whether you can buy pet insurance may not depend on joining, or not joining, a separate wellness program.</p>"),
      ("If an insurer breaks the act",
       "<p>A violation of the Pet Insurance Act is treated as an unfair trade practice under Nebraska's Unfair Insurance Trade Practices Act, in addition to any other remedy or penalty the law provides. The act itself does not set a dollar amount.</p>")],
     [["How long is the free look period for pet insurance in Nebraska?", "30 days from the date you receive the policy, as long as you have not filed a claim (section 44-6505(2)(a))."],
      ["Can a Nebraska pet insurer apply a waiting period to accidents?", "No. Section 44-6506(2)(a) prohibits waiting periods for accidents and caps waiting periods for illness and orthopedic conditions at 30 days."],
      ["Can I skip the waiting period in Nebraska?", "A policy with a waiting period must allow it to be waived when a medical examination of the pet is completed (section 44-6506(2)(b))."],
      ["Does Nebraska require a vet exam to renew pet insurance?", "No. Section 44-6506(3) says the insurer may not require one."]])
import json as _j2
_p = ROOT / "data/pet/pages/state-nebraska.json"; _d = _j2.loads(_p.read_text())
for _f in _d["facts"]:
    if "44-6505" in _f["value"]:
        _f["url"] = NE5
    if _f["label"] in ("Operative since", "Where the law is"):
        _f["url"] = "https://nebraskalegislature.gov/FloorDocs/108/PDF/Slip/LB296.pdf"
    if "44-6510" in _f["value"]:
        _f["url"] = "https://nebraskalegislature.gov/laws/statutes.php?statute=44-6510"
_p.write_text(_j2.dumps(_d, indent=1, ensure_ascii=False))

# ---------------- Maine ----------------
ME5 = "https://legislature.maine.gov/statutes/24-A/title24-Asec3155.html"
ME6 = "https://legislature.maine.gov/statutes/24-A/title24-Asec3156.html"
page("maine", "Maine", "pet insurance maine", "Pet Insurance in Maine: What State Law Requires",
     "Pet insurance in Maine: what the Pet Insurance Act requires",
     "Maine's Pet Insurance Act in plain words: a 15-day free look, no waiting period for accident-related conditions, a 30-day cap for illness, and a way to waive the wait with a vet exam.",
     "Maine's Pet Insurance Act is chapter 44 of Title 24-A of the Maine Revised Statutes, sections 3151 to 3161. It was enacted by Public Law 2021, chapter 562, and took effect on January 1, 2023, the first state pet insurance act of its kind. This page explains the rules in plain words and gives the section for each one. It is a summary of the law, not legal advice.",
     "me_statutes", ME6, "Maine Revised Statutes online, text current through October 1, 2026, as shown November 30, 2026",
     [("Where the law is", "24-A M.R.S. chapter 44, sections 3151 to 3161 (PL 2021, c. 562)"),
      ("In effect since", "January 1, 2023 (section 3161)"),
      ("Free look period", "15 days from receiving the policy to return it, unless a claim has been filed (section 3155(2))"),
      ("Refund deadline", "Within 30 days after the insurer receives the returned policy (section 3155(2))"),
      ("Waiting period after an accident", "Prohibited for an illness or orthopedic condition that results from an accident (section 3156(2))"),
      ("Waiting period for illness and orthopedic conditions", "No more than 30 days when not the result of an accident (section 3156(2))"),
      ("Waiving the waiting period", "The policy must allow it on completion of a medical examination (section 3156(2))"),
      ("Veterinary exam to renew", "The insurer may not require one (section 3156(3))"),
      ("Who must prove a condition is preexisting", "The insurer (section 3156(1))"),
      ("If an insurer breaks the chapter", "The Superintendent of Insurance may assess a civil penalty (section 3159)")],
     [("Who the law covers",
       "<p>The chapter applies to pet insurance policies that are sold, solicited, negotiated or offered in Maine and issued to a Maine resident, and to policies or certificates delivered or issued for delivery in the state. The rest of Maine's insurance code still applies, and this chapter takes priority where a general rule conflicts with it.</p>"),
      ("A 15-day free look",
       "<p>Unless you have filed a claim, you may return a new policy within 15 days of receiving it. The insurer must refund the premium within 30 days after it receives the returned policy, and the policy is then void as if it had never been issued. You can return it to the company's administrative office or to the producer you bought it from. The notice of this right must be printed prominently on the first page of the policy or attached to it.</p>"
       "<p>Maine's 15 days is shorter than the 30 days most later state laws give.</p>"),
      ("Waiting periods, and how to waive one",
       "<p>An insurer may not apply a waiting period to an illness or orthopedic condition that results from an accident. For illnesses and orthopedic conditions that do not result from an accident, a waiting period may not be longer than 30 days.</p>"
       "<p>A policy with a waiting period must let you waive it by completing a medical examination of the pet. You pay for that examination unless the policy says the insurer will. Any waiting period, and the requirements that go with it, must be disclosed clearly and prominently before you buy.</p>"),
      ("Preexisting conditions and renewal",
       "<p>The insurer has the burden of proving that a preexisting condition exclusion applies to the condition in your claim. If a veterinary examination is required to get cover, the insurer must tell you before you buy what the examination involves, and that its records may lead to a preexisting condition exclusion. The insurer may not require a veterinary examination of your pet in order to renew.</p>"),
      ("What the insurer must tell you",
       "<p>Before you buy, the insurer must disclose whether the policy excludes preexisting conditions, hereditary disorders, congenital anomalies or disorders, or chronic conditions. It must also put its required disclosures in a separate document titled \"Insurer Disclosure of Important Policy Provisions\", link to it clearly from the main page of its website, and give you a copy with a new policy.</p>"),
      ("Wellness programs and enforcement",
       "<p>An insurer may not make your eligibility to buy a policy depend on joining, or not joining, a separate wellness program. If an insurer breaks the chapter, the Superintendent of Insurance may assess a civil penalty or take the other enforcement steps Maine's insurance code allows.</p>"),
      ("About the Maine statute text",
       "<p>This page is our own summary. It does not reproduce the statute. Maine asks publishers of its statutes to pass on the following notice, and we do: all copyrights and other rights to statutory text are reserved by the State of Maine. The text we read reflects changes made through the Second Regular Session of the 132nd Maine Legislature and is current through October 1, 2026. The text is subject to change without notice. It is a version that has not been officially certified by the Secretary of State. Refer to the Maine Revised Statutes Annotated and supplements for certified text.</p>")],
     [["How long is the free look period for pet insurance in Maine?", "15 days from receiving the policy, as long as you have not filed a claim (24-A M.R.S. section 3155(2))."],
      ["Can a Maine pet insurer apply a waiting period after an accident?", "No. Section 3156(2) prohibits a waiting period for an illness or orthopedic condition that results from an accident, and caps other illness and orthopedic waiting periods at 30 days."],
      ["Can I skip the waiting period in Maine?", "A policy with a waiting period must allow it to be waived on completion of a medical examination. You pay for the examination unless the policy says the insurer will (section 3156(2))."],
      ["When did Maine's pet insurance law start?", "January 1, 2023, under section 3161."]])
import json as _j3
_p = ROOT / "data/pet/pages/state-maine.json"; _d = _j3.loads(_p.read_text())
for _f in _d["facts"]:
    if "3155" in _f["value"]: _f["url"] = ME5
    if "3161" in _f["value"]: _f["url"] = "https://legislature.maine.gov/statutes/24-A/title24-Asec3161.html"
    if "3159" in _f["value"]: _f["url"] = "https://legislature.maine.gov/statutes/24-A/title24-Asec3159.html"
_p.write_text(_j3.dumps(_d, indent=1, ensure_ascii=False))

# ================= Question pages compiled from the state pages above (every figure is the one on that state's page) =================
ST = {}
import datetime as _dtp
PENDING = {"/states/new-jersey/"} if _dtp.date.today() < _dtp.date(2027, 1, 1) else set()  # law passed but not yet in force: has its own page, left out of the by-state question pages until it starts
for f in sorted((ROOT / "data/pet/pages").glob("state-*.json")):
    p = json.loads(f.read_text())
    if p["path"] in PENDING:
        continue
    nm = p["path"].strip("/").split("/")[-1].replace("-", " ").title()
    ST[nm] = p
def fact(p, *keys):
    for x in p["facts"]:
        if any(k in x["label"].lower() for k in keys):
            return x
    return None
def qpage(slug, kw, title, h1, desc, lede, facts_h2, keys, label, sections, faqs):
    facts = []
    for nm, p in ST.items():
        x = fact(p, *keys)
        if x:
            facts.append({"label": label.format(state=nm), "value": x["value"], "source": x["source"], "url": x["url"], "as_of": x["as_of"]})
    links = "<p>State pages: " + ", ".join(f'<a href="{p["path"]}">{nm}</a>' for nm, p in ST.items()) + ".</p>"
    q = {"path": f"/questions/{slug}/", "hub": "/questions/", "keyword": kw, "title": title, "h1": h1, "desc": desc, "lede": lede, "checked": CHK, "checked_iso": ISO,
         "crumbs": [["/questions/", "Questions"]], "facts_h2": facts_h2, "facts": facts,
         "sections": [{"h2": a, "html": b} for a, b in sections] + [{"h2": "Read the full rules for each state", "html": links}], "faqs": faqs}
    (ROOT / f"data/pet/pages/question-{slug}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False))
N = len(ST)
def states_where(keys, needle):
    return [nm for nm, p in ST.items() if (fact(p, *keys) or {"value": ""})["value"].startswith(needle)]
fl15 = states_where(("free look period",), "15 days"); fl30 = [nm for nm, p in ST.items() if (fact(p, "free look period", "right to cancel") or {"value": ""})["value"].lower().lstrip("not less than ").startswith("30 days")]
join = lambda l: ", ".join(l[:-1]) + " and " + l[-1] if len(l) > 1 else "".join(l)

qpage("pet-insurance-waiting-periods-by-state", "pet insurance waiting period", "Pet Insurance Waiting Periods: What State Laws Allow",
      "Pet insurance waiting periods: what state laws allow",
      f"How long can a pet insurer make you wait before coverage starts? The limits written into {N} state pet insurance laws, state by state, with the section of law for each.",
      f"A waiting period is the time after a pet insurance policy starts before some or all of its coverage begins. Insurers set their own waiting periods, but a growing number of states now cap them by law. This page lists the cap in each of the {N} state pet insurance laws we have read, and what those laws say about accidents, renewals and waiving the wait. It is a summary of the law, not legal advice.",
      "Longest waiting period allowed for illness, by state", ("waiting period for illness",), "{state}",
      [("Accidents: no waiting period",
        f"<p>Every one of the {N} state laws listed here bars an insurer from applying a waiting period to accidents. If your pet is hurt in an accident the day after a policy takes effect, the insurer cannot refuse the claim on the ground that a waiting period was still running. Maryland and Maine word this a little differently: they bar a waiting period for an illness or orthopedic condition that results from an accident.</p>"),
       ("Illness and orthopedic conditions: 30 days at most",
        f"<p>For illnesses, and for orthopedic conditions that do not come from an accident, each of these {N} laws allows a waiting period but caps it at 30 days. Orthopedic conditions are things like hip dysplasia and a ruptured cruciate ligament. Before these laws, some policies made owners wait six months or a year for that kind of claim. In a state with one of these laws, 30 days is the most a policy may impose.</p>"
        "<p>Two of these states also say when coverage itself must begin. Vermont: not later than 12:01 a.m. on the second calendar day after the premium is paid. Mississippi: by 12:01 a.m. on the second calendar day after purchase, with listed exceptions. Mississippi's limits are in its Insurance Department regulation, which the state's pet insurance act authorises.</p>"),
       ("You can usually waive the wait with a vet exam",
        "<p>Most of these laws require a policy that has a waiting period to let you waive it by having your pet examined. The insurer may require a licensed veterinarian to do the examination and may ask for it after you buy the policy. You pay for the examination unless the policy says the insurer will. The insurer may say what the examination must include, but may not set requirements that unreasonably restrict your ability to waive the waiting period.</p>"
        "<p>One caution that these laws generally require insurers to tell you: what the vet writes down in that examination can later be used to show that a condition was preexisting.</p>"),
       ("No new waiting period when you renew",
        "<p>A waiting period applies when coverage first starts. Under most of these laws it may not be applied again to a renewal of coverage you already have. They also generally require the waiting period, and any conditions attached to it, to be disclosed clearly before you buy.</p>"
        "<p>If your state is not listed, it may have no pet insurance law of its own yet, and the waiting period is whatever the policy says. Read the policy's waiting period section before you buy.</p>")],
      [["What is the longest waiting period a pet insurer can use for illness?", f"In each of the {N} states listed on this page, 30 days. In states without a pet insurance law, it is whatever the policy says."],
       ["Is there a waiting period for accidents?", f"Not in the {N} states listed here. Their laws prohibit waiting periods for accidents."],
       ["Can I skip the waiting period?", "In most of these states a policy with a waiting period must let you waive it after a veterinary examination, which you pay for unless the policy says otherwise. Check your state's page."]])

qpage("pet-insurance-free-look-period-by-state", "cancel pet insurance", "Cancel Pet Insurance for a Refund: Free Look by State",
      "Cancelling a new pet insurance policy for a refund: the free look period by state",
      f"How many days you have to return a new pet insurance policy for a refund under {N} state laws, from 10 days to 30, with the section of law for each state.",
      f"A free look period is a set number of days after a new pet insurance policy arrives during which you can send it back and get your money back. State laws set the number, and it is not the same everywhere. This page lists it for each of the {N} state pet insurance laws we have read. It is a summary of the law, not legal advice.",
      "Days to return a new policy, by state", ("free look period", "right to cancel"), "{state}",
      [("The number of days depends on your state",
        f"<p>Among the {N} states listed here, the free look period runs from 10 days to 30 days. " + (f"{join(fl15)} give 15 days. " if fl15 else "")
        + "Maryland gives 10 days after the policy is delivered, and its refund is a prorated share of the premium for the rest of the term. Most of the other states listed give 30 days. Check the table for your state, and count from the day the policy reached you, not the day you bought it.</p>"),
       ("Filing a claim ends the right",
        "<p>In nearly all of these laws the free look right carries one main exception: it does not apply once you have filed a claim under the policy. New Hampshire adds that the right does not apply to renewals. So the free look is for reading a new policy and deciding whether you want it. It is not a way to use the coverage and then get the premium back.</p>"),
       ("How the refund works",
        "<p>You return the policy to the insurer, or to the agent or producer who sold it. In most of these states the insurer must then refund the premium within 30 days after it receives the returned policy, the refund goes to whoever paid, and the policy is treated as if it had never been issued. Ohio describes the same thing as a right to cancel: you give notice within 30 days of first receiving the policy, and the refund is due within 30 days of that notice.</p>"
        "<p>The policy has to tell you about this right. Most of these laws require a notice on, or attached to, the first page, with instructions for returning the policy.</p>"),
       ("After the free look ends",
        "<p>Once the free look period has passed, cancelling is governed by the policy's own cancellation terms and by your state's general insurance law, not by the free look rule. Read the cancellation section of the policy to see what refund, if any, applies later in the term.</p>")],
      [["How long do I have to cancel a new pet insurance policy for a refund?", f"It depends on your state. Among the {N} states on this page it ranges from 10 days in Maryland to 30 days in most of the others; several give 15 days."],
       ["Can I get a refund if I already filed a claim?", "Under nearly all of these state laws the free look right does not apply once a claim has been filed. Check your state's page."],
       ["When does the free look period start?", "These laws count from the day you receive the policy (Maryland: the day it is delivered), not the day you paid."]])

qpage("pet-insurance-preexisting-conditions-law", "pet insurance pre existing conditions", "Pet Insurance and Preexisting Conditions: The Law",
      "Pet insurance and preexisting conditions: what state laws say",
      f"What counts as a preexisting condition under {N} state pet insurance laws, who has to prove it, and why a covered condition stays covered when you renew.",
      f"Almost every pet insurance policy excludes preexisting conditions, and state laws allow that. What the laws do is define the term, put the burden of proof on the insurer, and protect you at renewal. This page sets out those rules from the {N} state pet insurance laws we have read. It is a summary of the law, not legal advice.",
      "Who must prove a condition is preexisting, by state", ("who must prove",), "{state}",
      [("What \"preexisting\" means in these laws",
        "<p>The state laws that follow the national model define a preexisting condition as one for which, before the policy took effect or during a waiting period, any of three things is true: a veterinarian gave medical advice about it, the pet received treatment for it, or verifiable sources show the pet had signs or symptoms directly related to the condition being claimed.</p>"
        "<p>Note what that includes. A condition does not need a diagnosis to be preexisting. Signs or symptoms recorded in a vet's notes can be enough. It also includes anything that shows up during the waiting period.</p>"),
       ("Vermont limits the look-back to 180 days",
        "<p>In most of these states the definition has no time limit: anything before the policy's start date can count. Vermont is different. Its definition reaches back only 180 days before the policy's effective date, plus any waiting period. A problem that was treated and resolved earlier than that falls outside Vermont's definition.</p>"),
       ("The insurer has to prove it",
        f"<p>In each of the states in the table above, the law puts the burden of proof on the insurer. If a claim is denied as preexisting, it is the insurer's job to show that the exclusion applies to the condition claimed. In practice that means the insurer needs something in the veterinary records. If you think a denial is wrong, ask the insurer which record it relied on.</p>"),
       ("A covered condition stays covered at renewal",
        "<p>Most of these laws also say that a condition which was covered under your policy cannot be treated as preexisting when that policy renews. This matters for chronic conditions such as diabetes or arthritis: if the condition first appeared while you were insured, renewing does not turn it into an exclusion. New Hampshire attaches a condition: there must be no break in coverage. Switching to a different insurer is not a renewal, so a condition covered by your old policy can be preexisting to a new company.</p>"
        "<p>Several of these laws also bar the insurer from requiring a veterinary examination in order to renew, and require the insurer to tell you before you buy that the records from any start-up examination could lead to a preexisting condition exclusion.</p>")],
      [["Does pet insurance cover preexisting conditions?", "Usually not. State pet insurance laws allow insurers to exclude preexisting conditions as long as the exclusion is disclosed."],
       ["Who has to prove a condition was preexisting?", "The insurer, in each of the states listed in the table on this page."],
       ["If my pet gets sick while insured, is it preexisting when I renew?", "Under most of these laws, no: a condition that was covered under your policy cannot be treated as preexisting when that policy renews. Check your state's page."]])

qpage("pet-insurance-vet-exam-to-renew", "does pet insurance require a vet exam", "Does Pet Insurance Require a Vet Exam to Renew? By State",
      "Does pet insurance require a vet exam? What state laws say about renewals",
      "Can a pet insurer make you get a vet exam before it renews your policy? What state pet insurance laws say, state by state, with the section of law for each.",
      "Some pet owners worry that an insurer will ask for a new veterinary examination every year and use what it finds to cut their cover. In the states listed here, the law deals with that directly for renewals. This page lists the rule in each state pet insurance law we have read that addresses it, and explains the different rule that applies when you first buy a policy. It is a summary of the law, not legal advice.",
      "Vet exam to renew, by state", ("veterinary exam to renew", "medical exam to renew"), "{state}",
      [("At renewal: the insurer may not require an exam",
        "<p>In each state in the table above, the law says a pet insurer may not require a veterinary examination of your pet in order to renew the policy. The table gives the exact section for each state. A renewal here means a new policy period with the same insurer, or an affiliated one, on substantially the same cover.</p>"
        "<p>This rule sits next to another one in most of these laws: a condition that was covered under your policy cannot be treated as preexisting when the policy renews. Together they mean a renewal is not a fresh look at your pet's health.</p>"),
       ("When you first buy: an exam can be asked for",
        "<p>The renewal rule does not cover a new policy. These laws generally let an insurer ask for an examination when you first buy, and most let you use one to waive a waiting period. Where an exam is required, several of these laws require the insurer to say so clearly before you buy, and to tell you that the records from that exam may lead to a preexisting condition exclusion.</p>"
        "<p>So the first exam matters. Whatever the vet writes down can be used later to show that a condition was there before the policy began. The insurer still has the burden of proving that.</p>"),
       ("Switching insurers is not a renewal",
        "<p>The protection attaches to renewing with the same insurer. If you move to a different company, you are a new applicant: it may ask for an exam, apply its own waiting period, and treat conditions your old policy covered as preexisting. That is worth weighing before you switch for a lower price.</p>"),
       ("If your state is not listed",
        "<p>Either your state has no pet insurance law of its own yet, or its law does not address exams at renewal. In that case the policy itself decides. Look for the words examination and renewal in the policy before you buy.</p>")],
      [["Can a pet insurer require a vet exam to renew my policy?", "Not in the states listed on this page. Their pet insurance laws say the insurer may not require a veterinary examination of the covered pet for renewal."],
       ["Can a pet insurer require a vet exam when I first buy?", "Generally yes. The renewal rule does not apply to a new policy. Several of these laws require the insurer to disclose an exam requirement before you buy."],
       ["Does switching pet insurance companies count as renewing?", "No. A renewal is with the same insurer or an affiliate. A new company can ask for an exam and apply its own waiting period and preexisting condition exclusion."]])


qpage("pet-insurance-refund-how-long", "pet insurance refund", "Pet Insurance Refund: How Long the Insurer Has, by State",
      "Pet insurance refunds after you cancel in the free look: how long the insurer has",
      "You sent a new pet insurance policy back. How long can the insurer take to refund you? The deadline in each state pet insurance law, with the section for each.",
      "State pet insurance laws give you a short period to send a new policy back for a refund, usually called the free look. They also say how quickly the insurer has to pay that refund. This page lists the refund deadline in each state law we have read, and what starts the clock. It is a summary of the law, not legal advice.",
      "Refund deadline, by state", ("refund deadline",), "{state}",
      [("What starts the clock",
        "<p>In most of these states the deadline runs from the day the insurer receives the policy you returned, not the day you posted it. So keep proof of when and how you sent it back. Ohio is worded as a right to cancel: its clock runs from the insurer receiving your notice of cancellation.</p>"),
       ("Who gets the money, and what happens to the policy",
        "<p>The refund is of the premium paid. Once the policy is returned inside the free look, these laws generally treat it as void, as if it had never been issued. That means there is no cover for anything that happened in between.</p>"),
       ("When the refund rule does not apply",
        "<p>The free look, and the refund that goes with it, generally ends once you have filed a claim under the policy. It also covers only the short period at the start. If you cancel later in the term, the refund is whatever the policy's own cancellation section says.</p>"
        "<p>To see how many days you have to send a policy back in the first place, read <a href=\"/questions/pet-insurance-free-look-period-by-state/\">days to cancel by state</a>.</p>"),
       ("If the refund is late",
        "<p>Write to the insurer with the date it received the policy and the section of your state's law from the table above. If that does not work, your state's insurance department takes complaints about insurers.</p>")],
      [["How long does a pet insurer have to refund me after I cancel in the free look?", "In the states listed on this page, within 30 days after the insurer receives the returned policy, or in Ohio your notice of cancellation. Check the table for your state."],
       ["Do I get a refund if I already made a claim?", "Generally no. Under these laws the free look right does not apply once a claim has been filed."],
       ["What if I cancel pet insurance after the free look period?", "Then the refund is governed by the policy's own cancellation terms, not by the free look rule."]])


# Added Dec 10, 2026 (check-up): which states have a pet insurance law. Every date and figure is pulled from the state pages by code, none typed by hand.
_since = [(nm, x["value"]) for nm, p in ST.items() for x in [fact(p, "in effect since", "operative since", "act in force since")] if x]
_since_html = "<ul>" + "".join(f'<li><a href="{ST[nm]["path"]}">{nm}</a>: {v}</li>' for nm, v in _since) + "</ul>"
_pen = [(nm, x["label"], x["value"]) for nm, p in ST.items() for x in [fact(p, "penalt", "fine for a violation", "a violation is", "breaks the chapter")] if x]
_pen_html = "<ul>" + "".join(f'<li><a href="{ST[nm]["path"]}">{nm}</a>: ' + ("a violation is " + v[0].lower() + v[1:] if lab == "A violation is" else v) + "</li>" for nm, lab, v in _pen) + "</ul>"
_n_burden = len([1 for p in ST.values() if fact(p, "who must prove")])
_n_fl = len([1 for p in ST.values() if fact(p, "free look period", "right to cancel")])
_n_exam = len([1 for p in ST.values() if fact(p, "veterinary exam to renew", "medical exam to renew")])
qpage("which-states-have-pet-insurance-laws", "pet insurance laws by state", "Which States Have a Pet Insurance Law? The List",
      "Which states have a pet insurance law?",
      f"Is pet insurance regulated? {N} states have a pet insurance law that we have read in full. Where each law is found, when it started, and what it does for a pet owner.",
      f"Pet insurance is regulated state by state. Every state licenses insurers, but only some states have a law written specifically for pet insurance, with rules on waiting periods, refunds and preexisting conditions. This page lists the {N} state pet insurance laws we have read in full and that are in force, where to find each one, and when it started. It is a summary of the law, not legal advice, and it is not a complete list of every state's rules.",
      "Where each state's pet insurance law is found", ("where the law is", "where the rules are"), "{state}",
      [("What these laws do for a pet owner",
        f"<p>The {N} laws listed above cover much the same ground. Each of the {N} bars a waiting period for accidents (Maine and Maryland word it as an illness or orthopedic condition that results from an accident) and caps the waiting period for illness at 30 days. Each of the {N} puts the burden on the insurer to prove that a condition was preexisting. {_n_fl} of them give you a set number of days to send a new policy back for a refund, called the free look or a right to cancel, and {_n_exam} say the insurer may not require a veterinary examination to renew.</p>"
        "<p>Each topic has its own page with the figure for every state: <a href=\"/questions/pet-insurance-waiting-periods-by-state/\">waiting periods</a>, <a href=\"/questions/pet-insurance-free-look-period-by-state/\">days to cancel for a refund</a>, <a href=\"/questions/pet-insurance-preexisting-conditions-law/\">preexisting conditions</a>, <a href=\"/questions/pet-insurance-vet-exam-to-renew/\">vet exams at renewal</a> and <a href=\"/questions/pet-insurance-refund-how-long/\">how long a refund may take</a>.</p>"),
       ("When each law started",
        "<p>These laws are recent. Where the law itself, or the act that created it, states a start date, we show it here exactly as it appears on that state's page:</p>" + _since_html
        + "<p>A state in the table above that is missing from this list has a law in force, but its page gives the enacting act or the latest amendment in place of a single start date. Open the state page for that detail.</p>"),
       ("What happens if an insurer breaks the law",
        "<p>Some of these laws say in their own text what a violation leads to. From the state pages:</p>" + _pen_html
        + "<p>In practice a pet owner does not enforce these laws personally. If you think an insurer has broken one, your state's insurance department takes complaints, and it helps to quote the section number from your state's page.</p>"),
       ("If your state is not on the list",
        "<p>Then one of two things is true. Your state may have no law written specifically for pet insurance, in which case the policy's own wording decides things such as the waiting period, within your state's general insurance law. Or your state may have a pet insurance law that we have not yet read in full and added. We add a state only after reading its law on the legislature's or regulator's own website.</p>"
        "<p>Either way, the same checks apply before you buy: read the waiting period section, the definition of a preexisting condition, and the cancellation and refund section of the policy itself.</p>")],
      [["Is pet insurance regulated?", f"Yes, by the states. Every state regulates insurers, and {N} states listed on this page also have a law written specifically for pet insurance."],
       ["Which states have a pet insurance law?", f"The {N} we have read in full and that are in force: " + join(list(ST)) + "."],
       ["What if my state has no pet insurance law?", "Then the policy's own terms decide things like waiting periods and refunds, within your state's general insurance law. Read those sections of the policy before you buy."]])
