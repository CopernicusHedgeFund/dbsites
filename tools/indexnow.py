"""Tell Bing (IndexNow) which pages changed. Reads each live site's sitemap in the repo and submits
URLs whose lastmod is within the last 2 days. Only the site's own URLs and its own public key are sent."""
import json, re, sys, urllib.request
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEY = "7f3c9a1e5b2d48c6a0e4f19d3b6c8a52"
LIVE = {"dist_move": "movingcompanylookup.com", "dist_pet": "petinsurancedatabase.com", "dist_cat": "petinsuranceforcats.com", "dist_vet": "lowcostvetnearme.com"}          # add a site here only after it is launched
since = (date.today() - timedelta(days=2)).isoformat()
bad = 0
for dist, host in LIVE.items():
    xml = (ROOT / dist / "sitemap.xml").read_text()
    urls = [u for u, d in re.findall(r"<loc>([^<]+)</loc><lastmod>([^<]+)</lastmod>", xml) if d >= since]
    print(host, len(urls), "changed URLs")
    for i in range(0, len(urls), 5000):
        body = json.dumps({"host": host, "key": KEY, "keyLocation": f"https://{host}/{KEY}.txt", "urlList": urls[i:i + 5000]}).encode()
        req = urllib.request.Request("https://api.indexnow.org/indexnow", data=body, headers={"Content-Type": "application/json; charset=utf-8"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                print("  batch", i, "HTTP", r.status)
        except Exception as e:
            bad += 1; print("  batch", i, "FAILED", e)
sys.exit(1 if bad else 0)
