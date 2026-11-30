"""Pet-site cost page. Uses only figures already on the Trupanion company page (SEC filings) and the state law pages."""
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
T = json.loads((ROOT / "data/pet/pages/company-trupanion.json").read_text())
allf = list(T["facts"]) + [f for s in T["sections"] for f in s.get("facts", [])]
def g(key): return next(f for f in allf if key in f["label"].lower())
rev, vet, ret, stay, pets = g("average monthly revenue per pet"), g("veterinary invoice expense"), g("average monthly retention"), g("average time a pet stays"), g("pets on its own subscription")
assert rev["value"].startswith("$85.79 for the three months ended March 31, 2026, up from $77.53"), rev["value"]
now, before = 85.79, 77.53
diff = round(now - before, 2); pct = (now - before) / before * 100
N = len(list((ROOT / "data/pet/pages").glob("state-*.json")))
def keep(f, label): return {"label": label, "value": f["value"], "source": f["source"], "url": f["url"], "as_of": f["as_of"]}
q = {"path": "/questions/how-much-does-pet-insurance-cost/", "hub": "/questions/", "keyword": "how much is pet insurance",
 "title": "How Much Is Pet Insurance? One Insurer's Real Numbers",
 "h1": "How much is pet insurance? What one large insurer's own filings show",
 "desc": f"Real figures, not a survey: Trupanion told the SEC its average pet brought in ${now:.2f} a month in early 2026, up from ${before:.2f} a year before. What that means and what to check in your own quote.",
 "lede": "Most pages that answer this question quote averages collected from insurers' websites or from surveys. This page uses something different: what one large, publicly traded pet insurer reported to the U.S. Securities and Exchange Commission about its own customers. It is one company, not the whole market, so treat it as a real data point and not as a price list. It is general information, not insurance or financial advice.",
 "checked": "November 30, 2026", "checked_iso": "2026-11-30", "crumbs": [["/questions/", "Questions"]],
 "facts_h2": "What Trupanion reported",
 "facts": [keep(rev, "Average monthly revenue per pet"), keep(vet, "Share of that revenue paid out on veterinary invoices"), keep(ret, "Customers who stay each month"),
           keep(stay, "Average time a pet stays enrolled"), keep(pets, "Pets this is based on")],
 "sections": [
  {"h2": "The number, and what it is",
   "html": f"<p>Trupanion reported that the average pet on its subscription plans brought in ${now:.2f} a month in the first three months of 2026. A year earlier the figure was ${before:.2f}. That is ${diff:.2f} more per month, a rise of {pct:.2f} percent in one year. Both figures come straight from the company's filing; the difference and the percentage are our arithmetic.</p>"
           "<p>This is what customers actually paid on average, across dogs and cats of every age and in every state where the company sells. It is not a quote for your pet. Your own price depends on things like your pet's species, age and where you live, and each insurer sets its own prices. What the figure does give you is a sense of scale from a company's own filings instead of from advertising.</p>"},
  {"h2": "Where the money goes",
   "html": "<p>The same filing shows how much of that revenue went back out to pay veterinary invoices: 71 percent in the first three months of 2026, and 72 percent a year earlier. The rest covers the company's costs and any profit. That ratio is worth knowing when you compare insurers, because it tells you how much of each premium dollar is returned to pet owners as claims.</p>"},
  {"h2": "Prices rise, and the law says insurers must tell you how",
   "html": f"<p>The year-over-year rise above is the practical lesson: pet insurance is not a fixed price for the life of the pet. Most of the {N} state pet insurance laws we have read require an insurer to tell you, before you buy, whether it raises premiums or reduces coverage based on your pet's age, your claim history, or a move to a different area.</p>"
           '<p>So when you get a quote, ask three questions and look for the answers in the disclosure document: does the price go up as my pet ages, does it go up after I claim, and does it change if I move? Then check <a href="/states/">your rights in your state</a>, including how long you have to <a href="/questions/pet-insurance-free-look-period-by-state/">send a new policy back for a refund</a>.</p>'},
  {"h2": "What this page does not tell you",
   "html": '<p>It does not tell you what any other insurer charges, what a particular breed or age costs, or which policy is the best value. We do not collect quotes from insurer websites, because the website terms we have read do not allow it, and we do not recommend policies. More about the company behind these figures is on our <a href="/companies/">company pages</a>.</p>'}],
 "faqs": [["How much is pet insurance a month?", f"It varies by pet, plan, insurer and state. As one real data point, Trupanion reported average monthly revenue of ${now:.2f} per pet for the first three months of 2026."],
          ["Does pet insurance get more expensive every year?", f"It can. Trupanion's average monthly revenue per pet rose from ${before:.2f} to ${now:.2f} in a year. Many state laws require insurers to disclose whether premiums rise with your pet's age or your claims."],
          ["How much of my premium is paid out in claims?", "At Trupanion, veterinary invoice expense was 71 percent of subscription revenue for the first three months of 2026, according to its SEC filing."]]}
(ROOT / "data/pet/pages/question-how-much-does-pet-insurance-cost.json").write_text(json.dumps(q, indent=1, ensure_ascii=False))
print("cost page written", diff, f"{pct:.2f}")
