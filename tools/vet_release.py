#!/usr/bin/env python3
"""Release the next batch of lowcostvetnearme.com listing pages to Google (Ward's launch rules, Dec 23 2026).
python3 tools/vet_release.py N   -> marks the N richest waiting pages as released, then rebuild the site.
Listing pages (city, type-by-state and single-program pages) stay noindex and out of the sitemap until released.
Release in small weekly batches, richest first. Pause (release nothing) if Search Console's "Crawled - currently not
indexed" or "Discovered - currently not indexed" counts are growing. Never release a page with under 250 words."""
import json, sys, datetime
from pathlib import Path
D = Path(__file__).resolve().parent.parent / "data" / "vet"
n = int(sys.argv[1]) if len(sys.argv) > 1 else 0
rel = json.loads((D / "release.json").read_text())
queue = json.loads((D / "release_queue.json").read_text()) if (D / "release_queue.json").exists() else []
done = set(rel["released"])
pick = [q["path"] for q in queue if q["path"] not in done and q["words"] >= 250][:n]
rel["released"] = sorted(done | set(pick))
rel.setdefault("log", []).append({"date": datetime.date.today().isoformat(), "added": len(pick), "total": len(rel["released"])})
(D / "release.json").write_text(json.dumps(rel, indent=1))
print(f"released {len(pick)} pages (total {len(rel['released'])}); {len([q for q in queue if q['path'] not in set(rel['released'])])} still waiting")
