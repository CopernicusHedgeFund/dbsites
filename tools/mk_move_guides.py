"""Moving-site guides. Every figure comes from FMCSA consumer publications read on Nov 30, 2026 (each confirmed on two FMCSA pages)."""
import json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import art
CHK, ISO = "November 30, 2026", "2026-11-30"
FAQ = "https://www.fmcsa.dot.gov/faq?keyword=&term_node_tid_depth=23066&page=1"
GLO = "https://www.fmcsa.dot.gov/protect-your-move/glossary"
LIA = "https://www.fmcsa.dot.gov/consumer-protection/protect-your-move/are-you-moving/liability-protection"
BOOK = "https://www.fmcsa.dot.gov/sites/fmcsa.dot.gov/files/RightsandResponsibilitiesBooklet_2022Update.pdf"
def f(label, value, url): return {"label": label, "value": value, "source": "fmcsa_gov", "url": url, "as_of": "FMCSA page as shown November 30, 2026"}
def write(slug, q):
    q.update({"path": f"/guides/{slug}/", "hub": "/guides/", "checked": CHK, "checked_iso": ISO, "crumbs": [["/guides/", "Moving guides"]]})
    (ROOT / "data/move/pages").mkdir(parents=True, exist_ok=True)
    (ROOT / f"data/move/pages/guide-{slug}.json").write_text(json.dumps(q, indent=1, ensure_ascii=False))

write("binding-vs-non-binding-moving-estimate", {
 "keyword": "binding estimate moving", "title": "Binding vs Non-Binding Moving Estimate: The 110% Rule",
 "h1": "Binding vs non-binding moving estimates, and the 110 percent rule",
 "desc": "What a binding and a non-binding moving estimate each promise on an interstate move, and the federal rule that caps what a mover can demand at delivery at 110 percent of a non-binding estimate.",
 "lede": "On a move between states, the kind of estimate you sign decides how your bill is worked out and how much the mover can ask for before unloading your things. Federal rules define two kinds, binding and non-binding. This guide explains both in plain words, from the Federal Motor Carrier Safety Administration's own consumer publications. It covers interstate moves; a move inside one state follows that state's rules.",
 "art": art.tiles([("doc", "Written", "an estimate must be in writing"), ("shield", "Binding", "the total is guaranteed"), ("road", "110%", "most a mover can require at delivery on a non-binding estimate")]),
 "facts_h2": "The federal rules at a glance",
 "facts": [
  f("Written estimate", "Your mover must give you a written estimate of all charges; a mover's rate quote is not an estimate", FAQ),
  f("Binding estimate", "An agreement made in advance that guarantees the total cost of the move, based on the quantities and services shown on the estimate", GLO),
  f("Non-binding estimate", "What the mover believes the cost will be; it is not a guarantee, and final charges are based on the actual weight of the shipment and the services provided", GLO),
  f("The 110 percent rule", "Under a non-binding estimate, the mover cannot require you to pay more than 110 percent of the estimate at the time of delivery", FAQ),
  f("If you add items or services", "You and the mover may keep the original binding estimate, negotiate a new binding estimate, or convert it to a non-binding estimate", GLO),
  f("Where FMCSA explains this in full", "The booklet Your Rights and Responsibilities When You Move", BOOK)],
 "sections": [
  {"h2": "A binding estimate fixes the price",
   "html": "<p>A binding estimate is a written agreement, made before the move, that guarantees the total cost based on the items and services listed on it. If the shipment turns out heavier than expected, that is the mover's problem, not yours, as long as you have not added anything.</p>"
           "<p>The guarantee is tied to the list. If you add items or ask for extra services, the federal rules give you and the mover three choices: keep the original binding estimate, negotiate a new binding estimate, or turn the binding estimate into a non-binding one. Settle which before the truck is loaded, and get it in writing.</p>"},
  {"h2": "A non-binding estimate is the mover's best guess",
   "html": "<p>A non-binding estimate is what the mover believes the move will cost, based on the estimated weight and the services you asked for. It is not a guarantee. Your final charges are worked out from the actual weight of the shipment, the services actually provided, and the mover's published tariff. FMCSA says a non-binding estimate should still be reasonably accurate.</p>"
           "<p>Because the final bill can be higher, the federal rules protect you at the moment of delivery, when the mover has your belongings on the truck.</p>"},
  {"h2": "The 110 percent rule",
   "html": "<p>Under a non-binding estimate, the mover cannot require you to pay more than 110 percent of the estimate at the time of delivery. If the estimate was $4,000, the most the mover can demand before unloading is $4,400. That is this guide's own arithmetic: 110 percent of $4,000.</p>"
           "<p>The rule limits what can be demanded at the door. It is a limit on what can be demanded at delivery, not a promise about the final bill, which on a non-binding estimate is based on actual weight and services. FMCSA's booklet explains how any remaining charges are handled.</p>"},
  {"h2": "Before you sign",
   "html": "<p>Ask for the estimate in writing, and check which kind it is: the document should say binding or non-binding. A price given over the phone or by email as a rate quote is not an estimate under the federal rules. FMCSA also warns against signing blank or incomplete estimates.</p>"
           '<p>Then check the mover itself. Look up its USDOT number, confirm it is registered for interstate moves, and make sure the company on the estimate is the company on the federal record. You can start with <a href="/states/">movers by state</a> or <a href="/cities/">movers by city</a>.</p>'}],
 "faqs": [["What is the 110 percent rule for movers?", "On an interstate move with a non-binding estimate, the mover cannot require you to pay more than 110 percent of the estimate at the time of delivery."],
          ["Can a mover charge more than a binding estimate?", "A binding estimate guarantees the total cost for the items and services listed on it. If you add items or services, you and the mover may keep the original estimate, agree a new binding estimate, or convert it to a non-binding one."],
          ["Is a phone quote a moving estimate?", "No. FMCSA says your mover must give you a written estimate of all charges, and that a mover's rate quote is not an estimate."]]})

write("moving-company-liability-released-value-vs-full-value", {
 "keyword": "moving insurance released value", "title": "Moving Coverage: Released Value vs Full Value Protection",
 "h1": "Released value vs full value protection: what a mover owes you for lost or damaged goods",
 "desc": "The two levels of liability every interstate mover must offer: full value protection, and released value at 60 cents per pound per article. What each pays, with FMCSA's own example.",
 "lede": "If a mover loses or breaks something on a move between states, what it owes you depends on a choice you make before the move. Federal law requires interstate movers to offer two levels of liability. One costs nothing and pays very little. This guide explains both, using the Federal Motor Carrier Safety Administration's consumer publications. It covers interstate moves; a move inside one state follows that state's rules.",
 "art": art.tiles([("shield", "2 options", "every interstate mover must offer"), ("box", "60 cents", "per pound, per article, under released value"), ("truck", "$15", "FMCSA's example: a lost 25-pound TV under released value")]),
 "facts_h2": "The federal rules at a glance",
 "facts": [
  f("What movers must offer", "Under federal law, interstate movers must offer two liability options: Full Value Protection and Released Value", LIA),
  f("Full Value Protection", "The mover is responsible for the replacement value of lost or damaged goods in your entire shipment", LIA),
  f("The default", "Unless you choose Released Value, your mover will automatically move your belongings under Full Value Protection", LIA),
  f("Released Value", "Offered at no additional charge; the mover is responsible for no more than 60 cents per pound per article", LIA),
  f("FMCSA's example", "A lost or damaged 50 inch TV weighing 25 pounds would bring $15 under Released Value (60 cents x 25 pounds)", LIA),
  f("Where FMCSA explains this in full", "The booklet Your Rights and Responsibilities When You Move", BOOK)],
 "sections": [
  {"h2": "What these two options are",
   "html": "<p>FMCSA calls these two options valuation coverage. They are levels of the mover's own liability: they set how much the mover itself must pay if your goods are lost or damaged while in its care. Separate insurance bought from a third party is a different product.</p>"},
  {"h2": "Full Value Protection",
   "html": "<p>Under Full Value Protection the mover is responsible for the replacement value of lost or damaged goods in your entire shipment. FMCSA describes it as the more comprehensive and the more expensive of the two options. It is also the default: unless you choose Released Value, your belongings move under Full Value Protection.</p>"
           "<p>The cost is set by each mover, so ask for the price in writing and ask what deductibles apply.</p>"},
  {"h2": "Released Value: free, and worth 60 cents a pound",
   "html": "<p>Released Value costs nothing extra, which is why it is tempting. Under it, the mover is responsible for no more than 60 cents per pound per article. The payout depends on what the item weighs, not on what it is worth.</p>"
           "<p>FMCSA's own example shows what that means. If a mover lost or damaged a 50 inch TV weighing 25 pounds, you would receive $15: 60 cents times 25 pounds. A light, valuable item is exactly where Released Value pays the least.</p>"
           "<p>Choosing Released Value means waiving Full Value Protection, so a mover should not move your goods at that level unless you have chosen it.</p>"},
  {"h2": "Before you choose",
   "html": "<p>Read the valuation section of your estimate and your bill of lading. If you pick Released Value to save money, think about what your heaviest and your most valuable items would each bring at 60 cents a pound. FMCSA notes that some movers also offer to sell or arrange separate third-party insurance when you choose Released Value; that is a separate purchase with its own terms.</p>"
           '<p>Then check the mover. Confirm its USDOT number and that it is registered for interstate moves on its federal record, starting from <a href="/states/">movers by state</a> or <a href="/cities/">movers by city</a>. For how the price of the move itself is fixed, see <a href="/guides/binding-vs-non-binding-moving-estimate/">binding and non-binding estimates</a>.</p>'}],
 "faqs": [["How much does a mover pay under released value?", "No more than 60 cents per pound per article. FMCSA's example: a 25-pound TV would bring $15."],
          ["Do I have to pay for full value protection?", "Full Value Protection is the more expensive option and its cost varies by mover. It is also the default: your goods move under it unless you choose Released Value."],
          ["Is released value protection insurance?", "It is a level of the mover's own liability, which FMCSA calls valuation coverage, offered at no additional charge. Separate third-party insurance is a different purchase."]]})
RED = "https://www.fmcsa.dot.gov/protect-your-move/red-flags"
CMP = "https://www.fmcsa.dot.gov/consumer-protection/protect-your-move/how-do-i-file-complaint-against-moving-company"
PFAQ = "https://www.fmcsa.dot.gov/protect-your-move/faq"
HFAQ = "https://www.fmcsa.dot.gov/faq?keyword=&term_node_tid_depth=23066"

write("moving-scam-red-flags", {
 "keyword": "moving company scams", "title": "Moving Scams: 6 Red Flags From the Federal Regulator",
 "h1": "Moving scams: six red flags the federal regulator tells you to watch for",
 "desc": "Six warning signs of a dishonest mover, taken from the Federal Motor Carrier Safety Administration's own list: sight-unseen estimates, no written estimate, cash deposits, blank documents and more.",
 "lede": "Most movers are honest. The ones that are not tend to use the same handful of tricks, and the federal agency that regulates interstate movers publishes a list of them. This guide walks through six of those red flags in plain words and says what to do about each. It is general information for people hiring a mover, not legal advice.",
 "art": art.tiles([("search", "6", "red flags from the federal list"), ("doc", "Written", "estimate, every time"), ("shield", "Check", "the mover's federal record first")]),
 "facts_h2": "FMCSA's red flags",
 "facts": [
  f("Red flag 1", "The mover or broker doesn't perform an on-site inspection of your household items and gives an estimate over the telephone or online, sight unseen", RED),
  f("Red flag 2", "The mover or broker does not provide a written estimate, or says they will determine the cost after loading", RED),
  f("Red flag 3", "The moving company demands cash or a large deposit before the move", RED),
  f("Red flag 4", "The mover asks you to sign blank documents", RED),
  f("Red flag 5", "The mover claims that you have more belongings than estimated", RED),
  f("Red flag 6", "The mover or broker doesn't provide you with a copy of the Your Rights and Responsibilities When You Move booklet", RED)],
 "sections": [
  {"h2": "Before the move: the estimate tells you a lot",
   "html": "<p>The first two red flags are about the estimate. A mover that will not look at what you own, in person or by video, cannot know what it is quoting for. And a mover that will not put the price in writing, or says the cost will be worked out once everything is on the truck, has left itself free to name any figure later, when it is holding your belongings.</p>"
           '<p>The federal rules back this up: your mover must give you a written estimate of all charges, and a rate quote is not an estimate. Our guide to <a href="/guides/binding-vs-non-binding-moving-estimate/">binding and non-binding estimates</a> explains the two kinds and the 110 percent rule.</p>'},
  {"h2": "Cash up front and blank paperwork",
   "html": "<p>A demand for cash or a large deposit before the move is the third red flag. Ask what the deposit is for and get the answer in writing before you pay anything.</p>"
           "<p>The fourth is being asked to sign blank documents. A blank or half-filled estimate or bill of lading can be completed afterwards with terms you never agreed to. Read every page, check that the numbers are filled in, and keep a copy of what you signed.</p>"},
  {"h2": "On moving day",
   "html": "<p>The fifth red flag appears once the truck is loaded: the mover says you have more belongings than estimated and the price has gone up. Sometimes that is true, which is why the inspection matters. If you have a non-binding estimate, the mover cannot require more than 110 percent of it at delivery. If you have a binding estimate, the total is guaranteed for the items and services listed.</p>"
           "<p>The sixth is quieter. Interstate movers are expected to give you the booklet Your Rights and Responsibilities When You Move. A mover or broker that never mentions it is skipping a basic federal requirement.</p>"},
  {"h2": "What to do if you see one",
   "html": '<p>One red flag is a reason to slow down and ask questions. Several together are a reason to walk away before anything is loaded. Check the company first: ask for its USDOT number and look at its federal record, starting from <a href="/states/">movers by state</a> or <a href="/cities/">movers by city</a>. The name and address on your estimate should match.</p>'
           '<p>If the move has already gone wrong, see <a href="/guides/mover-holding-goods-hostage-file-complaint/">what to do when a mover will not deliver, and how to file a complaint</a>.</p>'}],
 "faqs": [["What are the signs of a moving scam?", "FMCSA's list includes a sight-unseen estimate, no written estimate, a demand for cash or a large deposit, being asked to sign blank documents, a claim after loading that you have more belongings than estimated, and not being given the Your Rights and Responsibilities When You Move booklet."],
          ["Should I pay a mover a large deposit?", "FMCSA lists a demand for cash or a large deposit before the move as a red flag."],
          ["Is a phone estimate from a mover safe?", "FMCSA lists an estimate given over the telephone or online, sight unseen, without an inspection of your household items, as a red flag."]]})

write("mover-holding-goods-hostage-file-complaint", {
 "keyword": "file complaint against moving company", "title": "Mover Won't Deliver? How to File a Federal Complaint",
 "h1": "When a mover won't deliver your goods, and how to file a federal complaint",
 "desc": "What the federal rules say when an interstate mover holds your belongings, and how to complain: the National Consumer Complaint Database, the 1-888-368-7238 hotline and the Inspector General's fraud line.",
 "lede": "The worst moving-day story is the truck that will not unload until you pay more. On a move between states, federal rules say how much a mover can demand before delivering, and the federal regulator takes complaints. This guide sets out the rule and the exact places to complain, from the Federal Motor Carrier Safety Administration's own pages. It is general information, not legal advice.",
 "art": art.tiles([("road", "110%", "of a non-binding estimate is the most a mover can require at delivery"), ("doc", "100%", "of a binding estimate"), ("search", "1-888-368-7238", "FMCSA complaint hotline")]),
 "facts_h2": "The rule and where to complain",
 "facts": [
  f("When a mover must deliver", "If you have paid 110% of the non-binding estimate or 100% of the binding estimate and the mover fails to deliver your goods, it has violated the federal regulations that protect household goods shippers", PFAQ),
  f("Complain online", "FMCSA's National Consumer Complaint Database", CMP),
  f("Complain by phone", "1-888-DOT-SAFT (1-888-368-7238), toll-free", CMP),
  f("Hotline hours", "8:00 am to 8:00 pm, Monday through Friday, Eastern Time", HFAQ),
  f("Report fraud to the Inspector General", "DOT Office of Inspector General hotline: 1-800-424-9071", CMP),
  f("What happens to a complaint", "It is entered into the National Consumer Complaint Database and kept in the carrier's file as part of its permanent record", HFAQ)],
 "sections": [
  {"h2": "The delivery rule in plain words",
   "html": "<p>On an interstate move, what the mover can insist on before unloading depends on your estimate. With a non-binding estimate, it is 110 percent of the estimate. With a binding estimate, it is the estimate itself, 100 percent. FMCSA says that if you have paid that amount and the mover still fails to deliver your goods, the mover has violated the federal regulations that protect household goods shippers.</p>"
           "<p>So keep your written estimate with you on delivery day. It is the document that fixes the number.</p>"},
  {"h2": "How to file a complaint",
   "html": "<p>FMCSA takes complaints two ways: online through its National Consumer Complaint Database, or by phone at 1-888-DOT-SAFT, which is 1-888-368-7238. The hotline is staffed from 8:00 am to 8:00 pm Eastern Time, Monday through Friday.</p>"
           "<p>If you believe you were the victim of fraud, you can also report it to the Department of Transportation's Office of Inspector General at 1-800-424-9071. If a mover has disappeared with your possessions, FMCSA adds that you may contact your State Attorney General's office or the enforcement agency in your state.</p>"},
  {"h2": "What a complaint does and does not do",
   "html": "<p>Be clear about what to expect. FMCSA says it does not have the authority to resolve claims against a moving company. Filing a complaint will not, by itself, get your furniture delivered or your money back.</p>"
           "<p>What it does is go on the record. Your complaint is entered into the National Consumer Complaint Database and kept in the carrier's file as part of its permanent record, and FMCSA says a complaint could trigger a federal investigation. For a loss or damage claim, or a dispute over charges, you deal with the mover directly under the terms of your paperwork, and you may want legal advice.</p>"},
  {"h2": "Have these ready",
   "html": '<p>It helps to have the mover\'s name, address and telephone number, its USDOT number, and your estimate and bill of lading in front of you. You can find a mover\'s USDOT number and registered address on its page here, starting from <a href="/states/">movers by state</a> or <a href="/cities/">movers by city</a>.</p>'
           '<p>To avoid the problem next time, see the <a href="/guides/moving-scam-red-flags/">red flags to watch for</a> before you hire.</p>'}],
 "faqs": [["How do I file a complaint against a moving company?", "For an interstate move, use FMCSA's National Consumer Complaint Database online or call 1-888-DOT-SAFT (1-888-368-7238). Fraud can also be reported to the DOT Inspector General at 1-800-424-9071."],
          ["Can a mover hold my belongings until I pay more?", "FMCSA says that if you have paid 110% of a non-binding estimate or 100% of a binding estimate and the mover fails to deliver, it has violated federal regulations."],
          ["Will FMCSA get my money back?", "No. FMCSA says it does not have the authority to resolve claims against a moving company. A complaint goes on the carrier's permanent record and could trigger a federal investigation."]]})
write("how-to-get-moving-quotes", {
 "keyword": "moving quotes", "title": "Moving Quotes: How to Get Estimates You Can Trust",
 "h1": "Moving quotes: how to get estimates you can trust",
 "desc": "How to collect moving quotes safely: written estimates only, an inspection of your goods, binding or non-binding, the 110 percent rule, and checking each mover's federal record first.",
 "lede": "A moving quote is only worth something if it is the kind the federal rules recognise. This guide walks through how to collect quotes for a move between states so that the number you are given is the number you can hold the mover to. It draws on the Federal Motor Carrier Safety Administration's consumer publications and is general information, not legal advice.",
 "art": art.tiles([("doc", "3", "written estimates is a sensible minimum"), ("search", "Inspect", "a real estimate follows a look at your goods"), ("road", "110%", "cap at delivery on a non-binding estimate")]),
 "facts_h2": "What the federal rules say about quotes",
 "facts": [
  f("A quote is not an estimate", "Your mover must give you a written estimate of all charges; a mover's rate quote is not an estimate", FAQ),
  f("Inspection", "FMCSA lists an estimate given over the telephone or online, sight unseen, with no inspection of your household items, as a red flag", RED),
  f("Binding estimate", "An agreement made in advance that guarantees the total cost of the move, based on the quantities and services shown on the estimate", GLO),
  f("Non-binding estimate", "The mover cannot require you to pay more than 110 percent of the estimate at the time of delivery", FAQ),
  f("Deposits", "FMCSA lists a demand for cash or a large deposit before the move as a red flag", RED),
  f("Liability options to price", "Interstate movers must offer Full Value Protection and Released Value (no more than 60 cents per pound per article)", LIA)],
 "sections": [
  {"h2": "Step 1: make a short list and check each mover first",
   "html": '<p>Before you ask anyone for a price, check that the company is what it says it is. Look up each mover here, starting from <a href="/states/">movers by state</a> or <a href="/cities/">movers by city</a>, and note its USDOT number, its registered name and address, and whether it is registered for interstate moves. A mover that cannot give you a USDOT number, or whose name does not match its federal record, should come off the list.</p>'
           "<p>Three movers is a sensible minimum to compare. That is our suggestion, not a federal rule.</p>"},
  {"h2": "Step 2: insist on an inspection and a written estimate",
   "html": "<p>Ask each mover to look at what you are moving, in person or by video, and then to put the price in writing. Under the federal rules your mover must give you a written estimate of all charges, and a rate quote is not an estimate. The regulator lists a price given by phone or online, sight unseen, as a warning sign.</p>"
           "<p>Give every mover the same list of rooms, large items, stairs and access problems, so the estimates are for the same job.</p>"},
  {"h2": "Step 3: compare like with like",
   "html": '<p>Check which kind of estimate each one is. A binding estimate guarantees the total for the items and services listed. A non-binding estimate is the mover\'s best guess, and the mover cannot require more than 110 percent of it at delivery. A low non-binding figure is not automatically cheaper than a higher binding one. Our guide to <a href="/guides/binding-vs-non-binding-moving-estimate/">binding and non-binding estimates</a> explains the difference.</p>'
           '<p>Check the liability level each estimate assumes. Released Value is free but pays no more than 60 cents per pound per article; Full Value Protection costs more. See <a href="/guides/moving-company-liability-released-value-vs-full-value/">released value and full value protection</a>.</p>'},
  {"h2": "Step 4: watch how they ask for money",
   "html": '<p>A demand for cash or a large deposit before the move is on the federal list of red flags, and so is being asked to sign blank documents. Read the <a href="/guides/moving-scam-red-flags/">full list of red flags</a> before you sign anything.</p>'
           "<p>We do not arrange moves, pass your details to movers, or take payment from movers to be listed. If we add a quote service later, this page will say so and say how it is paid for.</p>"}],
 "faqs": [["How many moving quotes should I get?", "We suggest at least three written estimates so you can compare. That is a suggestion, not a federal rule."],
          ["Is an online moving quote reliable?", "The federal regulator lists an estimate given by telephone or online, sight unseen, with no inspection of your goods, as a red flag. Ask for an inspection and a written estimate."],
          ["Can a mover charge more than its quote?", "With a binding estimate the total is guaranteed for the items and services listed. With a non-binding estimate the mover cannot require more than 110 percent of it at delivery."]]})
write("moving-terms-glossary", {
 "keyword": "moving terms glossary", "title": "Moving Terms Explained: Bill of Lading, Tariff, Cwt and More",
 "h1": "Moving terms explained: the words on your estimate and bill of lading",
 "desc": "Plain-English meanings of the terms movers use on estimates and bills of lading, from accessorial charges and cwt to tariff and storage-in-transit, based on the federal glossary.",
 "lede": "A moving estimate is full of trade words: accessorial, cwt, line haul, long carry, SIT. If you do not know what one means, you cannot tell whether a charge is fair. This page explains the terms you are most likely to meet on an interstate move, in plain words, using the glossary published by the Federal Motor Carrier Safety Administration. That glossary describes common terms and does not change the federal regulations. This page is general information, not legal advice.",
 "art": art.tiles([("doc", "Bill of lading", "your receipt and your contract"), ("scale", "Cwt", "a price per 100 pounds"), ("box", "SIT", "storage-in-transit"), ("shield", "60 cents", "per pound per article under released value")]),
 "facts_h2": "The terms at a glance",
 "facts": [
  f("Accessorial (additional) services", "Extra services such as packing, appliance servicing, unpacking or carrying a piano up stairs, charged on top of the line haul charges", GLO),
  f("Advanced charges", "Charges for work done by someone other than the mover at your request; the mover pays them and adds them to your bill", GLO),
  f("Agent", "A local moving company authorized to act for a larger national company", GLO),
  f("Bill of lading", "The receipt for your goods and the contract for moving them; do not sign it until it is correct", GLO),
  f("Broker", "Arranges for a truck to move cargo for pay, but does not drive the truck and does not take responsibility for the cargo", GLO),
  f("Carrier", "The mover that transports your household goods", GLO),
  f("Cwt", "A rate or charge per 100 pounds", GLO),
  f("Declared valuation", "The value you state for your goods, which sets the most the carrier is liable for", GLO),
  f("Elevator carry", "A charge for the extra labor of moving a shipment by elevator", GLO),
  f("Flight charge", "An extra charge for carrying items up or down stairs", GLO),
  f("Line haul charges", "The charges for the transportation part of the move, separate from accessorial charges", GLO),
  f("Long carry", "A charge for carrying items a long distance between the mover's truck and your home", GLO),
  f("Peak season rates", "Higher line haul charges that apply during the summer months", GLO),
  f("Released value", "The basic option at no extra charge: the mover is liable for no more than 60 cents per pound per article", GLO),
  f("Shuttle (auxiliary) service", "Use of a smaller vehicle when the moving van cannot reach your home, charged by the hour plus extra labor", GLO),
  f("Storage-in-transit (SIT)", "Temporary warehouse storage of your shipment while it waits to be delivered", GLO),
  f("Tariff", "The mover's published list of rates, rules and terms of service, which must be given to you if you ask", GLO),
  f("Warehouse handling", "A charge each time storage-in-transit is provided, for moving items into and out of the warehouse", GLO)],
 "sections": [
  {"h2": "The words that set the price",
   "html": "<p>Most of an interstate moving bill is the line haul charge: the cost of carrying the shipment from one home to the other. On a non-binding estimate the final charge is based on the actual weight of the shipment and the services provided. Cwt is how weight is priced. It means per 100 pounds, so a rate quoted per cwt is multiplied by the shipment's weight divided by 100.</p>"
           "<p>Peak season rates are higher line haul charges for the summer months. If your dates can move, ask what the rate would be outside the summer.</p>"
           "<p>The tariff is the mover's own published list of rates, rules and terms. It is the document a mover points to when it explains a charge, and you are entitled to see it if you ask.</p>"},
  {"h2": "The extra charges",
   "html": "<p>Anything beyond carrying the shipment is an accessorial, or additional, service. Packing, unpacking and servicing appliances are the common ones. A flight charge is for stairs. An elevator carry is for an elevator. A long carry is for a long walk between the truck and your door. A shuttle is a smaller vehicle used when the van cannot get close to the home.</p>"
           "<p>Advanced charges are different: they are for work a third party does at your request, which the mover pays and then bills to you.</p>"
           "<p>Tell the mover about stairs, elevators, narrow streets and long walks when you ask for an estimate, at both addresses. These are the charges that most often turn up later if nobody mentioned them at the start.</p>"},
  {"h2": "Storage on the way",
   "html": "<p>Storage-in-transit, or SIT, is temporary warehouse storage of your shipment before delivery. If you cannot accept delivery when the shipment arrives, the added storage charges are yours. Warehouse handling is a separate charge each time SIT is used, for moving the shipment into and out of the warehouse.</p>"},
  {"h2": "The words about who is responsible",
   "html": "<p>The carrier is the mover that actually transports your goods. An agent is a local company acting for a larger national one. A broker is neither: it arranges the move for pay, does not drive the truck and does not take responsibility for the cargo. Know which one you are dealing with before you pay a deposit.</p>"
           "<p>Valuation is how much the mover is liable for if something is lost or damaged. Released value is the basic level, at no extra charge, and it is low: no more than 60 cents per pound per article. Your declared valuation is the value you state for the shipment. Read <a href=\"/guides/moving-company-liability-released-value-vs-full-value/\">released value and full value protection compared</a> before you choose.</p>"},
  {"h2": "The two papers that matter most",
   "html": "<p>The estimate says what the move should cost. Whether the mover is held to it depends on whether it is binding or non-binding; see <a href=\"/guides/binding-vs-non-binding-moving-estimate/\">binding and non-binding estimates</a>.</p>"
           "<p>The bill of lading is the contract. It is also your receipt for the goods. Read it before the truck is loaded, make sure it matches the estimate, and do not sign it until it is right. Keep your copy until the move is finished and any claim is settled.</p>"}],
 "faqs": [["What does cwt mean on a moving estimate?", "It means per 100 pounds. A rate per cwt is charged for each 100 pounds your shipment weighs."],
          ["What is a bill of lading in moving?", "It is the receipt for your goods and the contract for transporting them. The federal glossary says not to sign it until it is correct."],
          ["What is the difference between a mover and a moving broker?", "A carrier, or mover, transports your goods. A broker arranges the transport for pay but does not drive the truck and does not take responsibility for the cargo."],
          ["What is storage-in-transit?", "Temporary warehouse storage of your shipment before delivery. If you cannot accept delivery on time, the added storage charges are yours."],
          ["What is a moving tariff?", "The mover's published list of rates, rules and terms of service. The mover must give it to you if you ask."]]})

SUBE = "https://www.fmcsa.dot.gov/protect-your-move/pickup-my-shipment-household-goods-subpart-e"
write("moving-paperwork-order-for-service-inventory-bill-of-lading", {
 "keyword": "bill of lading moving", "title": "Moving Paperwork: Order for Service, Inventory, Bill of Lading",
 "h1": "Moving day paperwork: the order for service, the inventory and the bill of lading",
 "desc": "The three documents an interstate mover must prepare, what each one is for, when you get your copy, and your rights when the shipment is weighed.",
 "lede": "On a move between states, the mover must prepare three documents before your goods leave: an order for service, an inventory and a bill of lading. Each does a different job, and only one of them is the contract. This page explains what each is, when you should get your copy, and what to check before you sign, using the federal regulator's guidance on picking up a shipment. It is general information, not legal advice.",
 "art": art.tiles([("doc", "3 documents", "order for service, inventory, bill of lading"), ("shield", "The contract", "is the bill of lading"), ("calendar", "3 days", "to rescind an order for service, in some cases"), ("scale", "Free", "re-weigh before unloading")]),
 "facts_h2": "The federal rules at a glance",
 "facts": [
  f("Order for service", "The mover must prepare one for every shipment, and you are entitled to a copy; it is not a contract", SUBE),
  f("Signing the order for service", "You and the mover must both sign it, and the mover must give you a dated copy", SUBE),
  f("Changing your mind", "If loading is scheduled more than three days after you sign, the mover must let you rescind the order for service without penalty for three days", SUBE),
  f("Inventory", "The mover must prepare a written inventory before or at the time of loading", SUBE),
  f("Bill of lading", "The mover must prepare one for every shipment; it is the contract between you and the mover", SUBE),
  f("Your copy of the bill of lading", "The driver who loads your shipment must give you a copy before or at the time of loading", SUBE),
  f("Pickup and delivery dates", "Agree on definite dates or periods; the regulator says not to agree to \"as soon as possible\"", SUBE),
  f("Weighing", "You have the right to observe all weighings of your shipment", SUBE),
  f("Re-weigh", "If the shipment was weighed at origin, you may ask for a re-weigh before unloading begins, and the mover may not charge you for it", SUBE)],
 "sections": [
  {"h2": "The order for service: the plan, not the contract",
   "html": "<p>The order for service records what the mover is being asked to do: who you are, who the mover is, the dates, the services and how the charges will be paid. The mover must prepare one for every shipment. Both of you sign it, and you get a dated copy.</p>"
           "<p>It is not a contract. If you cancel or delay the move, or decide not to use that mover, tell the mover promptly. And if loading is scheduled more than three days after you sign, the mover must let you rescind the order without any penalty for three days.</p>"},
  {"h2": "The inventory: your record of what went on the truck",
   "html": "<p>The mover must write an inventory of your shipment before or at the time of loading. It lists the items and their condition. Read it before you sign. Sign each page, and ask the driver to sign each page too. Keep your copy.</p>"
           "<p>This is the document a damage or loss claim is checked against. If the driver has written that something was already scratched or worn and you disagree, write your disagreement on the inventory before you sign it. At delivery, check items off against it and note anything missing or damaged before you sign again.</p>"},
  {"h2": "The bill of lading: the contract",
   "html": "<p>The bill of lading is the contract between you and the mover. The mover must prepare one for every shipment, and the driver who loads your goods must give you a copy before or at the time of loading. What it says should match the order for service.</p>"
           "<p>Read it before you sign, because you are agreeing to pay the charges it sets out. Keep your copy with you, and hold on to it until the shipment has been delivered, the charges are paid and any claim is settled.</p>"
           '<p>For the terms printed on these documents, see <a href="/guides/moving-terms-glossary/">moving terms explained</a>.</p>'},
  {"h2": "Dates, and the weight you are billed for",
   "html": "<p>Agree on definite pickup and delivery dates, or periods of time, and make sure they are written on the order for service and the bill of lading. The regulator's advice is not to accept \"as soon as possible\".</p>"
           "<p>If your charges depend on weight, you have the right to watch every weighing. The mover must tell you where and when it will happen and give you a fair chance to be there. If the shipment was weighed where it was picked up, you can ask for it to be weighed again before unloading starts. The mover may not charge you for that, and if the weight is different the charges must be worked out again.</p>"
           '<p>How the final bill relates to your estimate depends on the kind of estimate you signed. See <a href="/guides/binding-vs-non-binding-moving-estimate/">binding and non-binding estimates</a>.</p>'}],
 "faqs": [["Is an order for service a contract?", "No. The federal regulator says the order for service is not a contract. The bill of lading is the contract between you and the mover."],
          ["When should I get the bill of lading?", "The driver who loads your shipment must give you a copy before or at the time of loading."],
          ["Can I cancel an order for service?", "Yes. If loading is scheduled more than three days after you sign, the mover must let you rescind it without penalty for three days."],
          ["Can I ask for my shipment to be weighed again?", "Yes. If it was weighed at origin, you may ask for a re-weigh before unloading begins, and the mover may not charge you for it."],
          ["Do I have to sign the mover's inventory?", "You should sign each page after checking it, and you may write on it where you disagree with a note about an item's condition."]]})

print("guides written")
