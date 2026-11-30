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
print("guides written")
