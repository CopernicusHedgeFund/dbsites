#!/usr/bin/env python3
"""Polite page reader for the low-cost vet sweep. Runs on GitHub (workflow vet_reader.yml), never asks anyone anything.
Reads organizations' own pages and government pages only: robots.txt respected, one request at a time per site,
directory and social sites refused, bot-check pages skipped (never worked around). Saves text + links to out/pages.json.
Usage: URLS="url url ..." python3 tools/vet_reader.py"""
import json, os, re, ssl, sys, time, threading, urllib.request, urllib.robotparser
import concurrent.futures as cf
from html import unescape
from pathlib import Path
from urllib.parse import urljoin, urlparse

UA = "lowcostvetnearme-reader/1.0 (+https://lowcostvetnearme.com/about/; hello@petinsurancedatabase.com)"
BLOCK = re.compile(r"facebook\.com|instagram\.com|petfinder\.com|adoptapet\.com|bestfriends\.org|yelp\.com|google\.|nextdoor\.com|"
                   r"mapquest\.com|yellowpages|vetstreet|bbb\.org|tiktok\.com|x\.com|twitter\.com|linkedin\.com|shelteranimalscount|"
                   r"petmd\.com|care\.com|thumbtack|angi\.com|birdeye|chamberofcommerce\.com|findlaw|reddit\.com|quora\.com", re.I)
CHALLENGE = re.compile(r"just a moment|attention required|verify you are human|captcha|access denied|are you a robot", re.I)
ctx = ssl.create_default_context()
_robots, _locks, _last = {}, {}, {}
_g = threading.Lock()


def allowed(u):
    p = urlparse(u); base = f"{p.scheme}://{p.netloc}"
    with _g:
        rp = _robots.get(base)
    if rp is None:
        rp = urllib.robotparser.RobotFileParser()
        try:
            req = urllib.request.Request(base + "/robots.txt", headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=10, context=ctx) as r:
                rp.parse(r.read(200000).decode("utf-8", "replace").splitlines())
        except Exception:
            rp.parse([])  # no readable robots.txt: nothing is disallowed
        with _g:
            _robots[base] = rp
    return rp.can_fetch(UA, u) and rp.can_fetch("*", u)


def text_of(html):
    html = re.sub(r"(?is)<(script|style|noscript|svg|template)\b.*?</\1>", " ", html)
    html = re.sub(r"(?i)<(br|/p|/div|/li|/h\d|/tr|/section)\b[^>]*>", "\n", html)
    t = unescape(re.sub(r"<[^>]+>", " ", html))
    t = re.sub(r"[ \t\r\f\v]+", " ", t)
    return re.sub(r"\n\s*\n+", "\n", t).strip()


def links_of(base, html):
    out, seen = [], set()
    for m in re.finditer(r'<a[^>]+href=["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', html, re.I | re.S):
        try:
            u = urljoin(base, m.group(1).strip())
        except Exception:
            continue
        if u.startswith("http") and u not in seen:
            seen.add(u)
            out.append([re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", m.group(2))).strip()[:80], u])
    return out[:250]


def read(u):
    try:
        if BLOCK.search(u):
            return {"url": u, "ok": False, "why": "directory or social site: not read"}
        if not allowed(u):
            return {"url": u, "ok": False, "why": "robots.txt does not allow it"}
        host = urlparse(u).netloc
        with _g:
            lock = _locks.setdefault(host, threading.Lock())
        with lock:
            wait = 2.0 - (time.time() - _last.get(host, 0))
            if wait > 0:
                time.sleep(wait)
            req = urllib.request.Request(u, headers={"User-Agent": UA, "Accept": "text/html,*/*;q=0.5"})
            try:
                with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
                    final, raw = r.geturl(), r.read(1500000)
            finally:
                _last[host] = time.time()
        html = raw.decode("utf-8", "replace")
        text = text_of(html)
        if len(text) < 2000 and CHALLENGE.search(text):
            return {"url": u, "ok": False, "why": "bot check page: skipped"}
        return {"url": u, "final": final, "ok": True, "text": text[:20000],
                "tel_links": sorted(set(re.findall(r'href=["\']tel:([^"\']+)', html, re.I)))[:20],
                "links": links_of(final, html)}
    except Exception as e:
        return {"url": u, "ok": False, "why": str(e)[:120]}


def main():
    urls = sys.argv[1:] or os.environ.get("URLS", "").split()
    urls = list(dict.fromkeys(u for u in urls if u.startswith("http")))[:120]
    with cf.ThreadPoolExecutor(8) as ex:
        res = list(ex.map(read, urls))
    Path("out").mkdir(exist_ok=True)
    Path("out/pages.json").write_text(json.dumps(res, indent=1))
    print(sum(r["ok"] for r in res), "of", len(res), "pages read")


if __name__ == "__main__":
    main()
