#!/usr/bin/env python3
"""Read-only website checks. Run from a clean Git checkout: python3 tools/audit_site.py."""
import hashlib
import json
import re
import subprocess
import sys
import xml.etree.ElementTree as ET
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = "https://arise-os.github.io"
MANIFEST = "SHA256SUMS.txt"
BRAND = {
    "assets/logo-green.png": "5ff4d9aa4b3529bdb574b10f6100443a73b3da0744da2b6790b99d5c90d61473",
    "assets/logo-violet.png": "d51eab41be5c44b4a571964e2da03d16ffa1a8b2a4dfba09b5a595ab717c3e5b",
    "assets/mark-green.png": "4b5609ee0ba7b481ef1bce54c547fd2105fb159715bbf7a2b179d5789392254a",
    "assets/mark-violet.png": "aeece6e7792c51fd826dd1cc82aa6d937e827293a58ce7c0c9a0e19e7843e8da"
}
checks, errors = [], []

def check(condition, message):
    checks.append(message)
    if not condition:
        errors.append(message)

def git(*args):
    return subprocess.check_output(["git", "-C", str(ROOT), *args])

def digest(data):
    return hashlib.sha256(data).hexdigest()

class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.ids, self.refs, self.links, self.meta = [], [], [], []
        self.h1, self.lang, self.images, self.inline_handlers = 0, "", [], []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "h1":
            self.h1 += 1
        if tag == "html":
            self.lang = a.get("lang", "")
        if tag == "link":
            self.links.append(a)
        if tag == "meta":
            self.meta.append(a)
        if tag == "img":
            self.images.append(a)
        for name, value in attrs:
            if name.startswith("on"):
                self.inline_handlers.append(name)
            if name in {"href", "src", "data-green", "data-violet"} and value:
                self.refs.append(value)
        if tag == "script" and "src" not in a:
            self.inline_handlers.append("inline script")

    handle_startendtag = handle_starttag

def page_url(path):
    if path == "index.html":
        return ORIGIN + "/"
    if path.endswith("/index.html"):
        return ORIGIN + "/" + path[:-len("index.html")]
    return ORIGIN + "/" + path

def local_target(url):
    path = unquote(urlsplit(url).path).lstrip("/")
    if not path or path.endswith("/"):
        path += "index.html"
    return path

def main():
    tracked = set(git("ls-files", "-z").decode("utf-8").rstrip("\0").split("\0"))
    entries = {}
    for line in (ROOT / MANIFEST).read_text(encoding="utf-8").splitlines():
        match = re.fullmatch(r"([a-f0-9]{64})  (.+)", line)
        check(bool(match), "valid manifest line: " + line[:90])
        if match:
            hash_value, path = match.groups()
            check(path not in entries, "unique manifest entry: " + path)
            entries[path] = hash_value
    check(set(entries) == tracked - {MANIFEST}, "manifest covers exactly all tracked files except itself")
    for path in sorted(tracked - {MANIFEST}):
        # Read committed bytes, not CRLF-converted working-tree bytes.
        data = git("show", "HEAD:" + path)
        check(entries.get(path) == digest(data), "SHA-256: " + path)
    for path, expected in BRAND.items():
        check(path in tracked and digest(git("show", "HEAD:" + path)) == expected, "frozen brand: " + path)
    pages = {p: Page(git("show", "HEAD:" + p).decode("utf-8"))
             for p in sorted(tracked) if p.endswith(".html")}
    urls = {page_url(p): p for p in pages if p != "404.html"}
    for path, page in pages.items():
        check(page.h1 == 1, "one H1: " + path)
        check(len(page.ids) == len(set(page.ids)), "unique IDs: " + path)
        check(page.lang in {"pt-BR", "en"}, "page language: " + path)
        check(all("alt" in a for a in page.images), "image alt: " + path)
        check(not page.inline_handlers, "no inline executable content: " + path)
        if path != "404.html":
            csp = [a.get("content", "") for a in page.meta
                   if a.get("http-equiv", "").lower() == "content-security-policy"]
            check(any(all(part in value for part in ("default-src 'self'", "object-src 'none'", "base-uri 'none'")) for value in csp), "restrictive CSP: " + path)
            canon = [a.get("href") for a in page.links if a.get("rel") == "canonical"]
            check(canon == [page_url(path)], "canonical: " + path)
            alt = {a.get("hreflang"): a.get("href") for a in page.links if a.get("rel") == "alternate"}
            check(set(alt) == {"pt-BR", "en", "x-default"} and alt.get(page.lang) == page_url(path), "hreflang: " + path)
            for lang, target in alt.items():
                check(target in urls, "alternate target: " + path + " " + str(lang))
                if target in urls:
                    other = {a.get("hreflang"): a.get("href") for a in pages[urls[target]].links if a.get("rel") == "alternate"}
                    check(other == alt, "reciprocal alternate: " + path + " " + str(lang))
        for ref in page.refs:
            absolute = urljoin(page_url(path), ref)
            parts = urlsplit(absolute)
            if parts.scheme not in {"http", "https"} or parts.netloc != urlsplit(ORIGIN).netloc:
                check(parts.scheme not in {"javascript", "data"}, "safe scheme: " + path + " " + ref)
                continue
            target = local_target(absolute)
            check(target in tracked, "local reference: " + path + " " + ref)
            if parts.fragment and target in pages:
                check(unquote(parts.fragment) in pages[target].ids, "local anchor: " + path + " " + ref)
    verification = [a.get("content") for a in pages["index.html"].meta if a.get("name") == "google-site-verification"]
    check(verification == ["a-Bbgcmg-kzMM-h8y9uHLwHYaQyY24wyF6P9vgkQdIg"], "Google verification preserved")
    ns = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9", "x": "http://www.w3.org/1999/xhtml"}
    sitemap = ET.fromstring(git("show", "HEAD:sitemap.xml"))
    locations = []
    for entry in sitemap.findall("s:url", ns):
        url = entry.findtext("s:loc", namespaces=ns)
        locations.append(url)
        check(url in urls, "sitemap URL: " + str(url))
        if url in urls:
            page = pages[urls[url]]
            alt = {a.get("hreflang"): a.get("href") for a in page.links if a.get("rel") == "alternate"}
            xml_alt = {a.get("hreflang"): a.get("href") for a in entry.findall("x:link", ns)}
            check(alt == xml_alt, "sitemap hreflang: " + url)
    check(len(locations) == len(set(locations)) and set(locations) == set(urls), "sitemap covers canonical pages exactly")
    robots = git("show", "HEAD:robots.txt").decode("utf-8")
    check("Sitemap: " + ORIGIN + "/sitemap.xml" in robots, "robots sitemap directive")
    for path in sorted(tracked):
        if path.endswith(".js"):
            result = subprocess.run(["node", "--check", str(ROOT / path)], capture_output=True, text=True)
            check(result.returncode == 0, "JavaScript syntax: " + path)
            if result.returncode:
                print(result.stderr, file=sys.stderr)
    print(json.dumps({"checks": len(checks), "passed": len(checks) - len(errors),
                      "failed": len(errors), "errors": errors}, ensure_ascii=False, indent=2))
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
