"""Check every internal link in the built sites, from the files on disk. No web requests, so it never adds fake visits to the live sites.
Usage: python3 tools/link_check.py   -> prints broken links per site and exits 1 if any."""
import re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
bad_total = 0
for d in ("dist_move", "dist_pet", "dist_cat", "dist_vet"):
    base = ROOT / d; bad = {}
    for f in base.rglob("*.html"):
        for href in set(re.findall(r'(?:href|src)="(/[^"#?]*)', f.read_text(errors="replace"))):
            if href.startswith("//") or href.startswith("/api/"): continue
            t = base / href.lstrip("/")
            if not (t.is_file() or (t / "index.html").is_file()):
                bad.setdefault(href, str(f.relative_to(base)))
    print(f"{d}: {len(bad)} broken internal links")
    for h, src in sorted(bad.items())[:30]: print("   ", h, "on", src)
    bad_total += len(bad)
sys.exit(1 if bad_total else 0)
