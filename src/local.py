"""Former city pages (Raipur, Dhamtari, Ahilyanagar). Kakani Wealth serves investors across India online, so these URLs
now redirect to the pan-India page. GitHub Pages has no server redirects: each stub uses a canonical link, noindex and an
instant meta refresh, which search engines treat as a redirect."""
import os

import build as B

TARGET = "/invest-online/"
OLD = ("raipur", "dhamtari", "ahilyanagar")


def stub(slug):
    html = f'''<!doctype html>
<html lang="en-IN">
  <head>
    <meta charset="utf-8" />
    <meta name="robots" content="noindex, follow" />
    <link rel="canonical" href="https://kakaniwealth.com{TARGET}" />
    <meta http-equiv="refresh" content="0; url={TARGET}" />
    <title>Moved | {B.SITE}</title>
  </head>
  <body><p>This page has moved to <a href="{TARGET}">Invest online from anywhere in India</a>.</p></body>
</html>
'''
    path = os.path.join(B.ROOT, slug, "index.html")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        f.write(html)
    print("wrote redirect", slug)


def build_all():
    for s in OLD:
        stub(s)
