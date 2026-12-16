"""Long-form 'pillar' guides with a sticky tab bar (Policybazaar / Paisabazaar style), added to existing product pages
or built as new pages. Content lives in data_pillars_*.py as light markup:

    ## Heading            -> h3
    - item                -> bullet list
    1. step               -> numbered list
    | a | b |             -> table (first row is the header)
    > note                -> highlighted note
    anything else         -> paragraph
    **bold**, [text](/url) inline

Kakani Wealth is information/enquiry only for insurance, loans and cards; no quotes, no 'buy' or 'apply' buttons.
"""
import html as H
import json
import re

import build as B
import market as M

REVIEWED = "10 Dec 2026"
PILLARS = {}


def P(rel, **kw):
    """Register a pillar. rel = output path such as 'insurance/health-insurance/index.html'."""
    kw.setdefault("standalone", False)
    PILLARS[rel] = kw


def _inline(s):
    s = H.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}"' + (' rel="noopener nofollow" target="_blank"' if m.group(2).startswith("http") else "") + f">{m.group(1)}</a>", s)
    return s


def render(text):
    out, lst, kind, table = [], [], None, []

    def flush():
        nonlocal lst, kind, table
        if lst:
            tag = "ol" if kind == "ol" else "ul"
            out.append(f'<{tag} class="pl-list">' + "".join(f"<li>{_inline(x)}</li>" for x in lst) + f"</{tag}>")
        if table:
            head, *rows = table
            out.append('<div class="table-wrap"><table class="mk-table pl-table"><thead><tr>' + "".join(f"<th>{_inline(c)}</th>" for c in head) + "</tr></thead><tbody>" +
                       "".join("<tr>" + "".join(f"<td>{_inline(c)}</td>" for c in r) + "</tr>" for r in rows) + "</tbody></table></div>")
        lst, kind, table = [], None, []

    for raw in text.strip().splitlines():
        line = raw.strip()
        if not line:
            flush(); continue
        if line.startswith("|"):
            if lst: flush()
            table.append([c.strip() for c in line.strip("|").split("|")]); continue
        if table: flush()
        m = re.match(r"^(\d+)\.\s+(.*)", line)
        if line.startswith("- "):
            if kind not in (None, "ul"): flush()
            kind = "ul"; lst.append(line[2:]); continue
        if m:
            if kind not in (None, "ol"): flush()
            kind = "ol"; lst.append(m.group(2)); continue
        flush()
        if line.startswith("## "):
            out.append(f'<h3 class="pl-h3">{_inline(line[3:])}</h3>')
        elif line.startswith("> "):
            out.append(f'<p class="pl-note">{_inline(line[2:])}</p>')
        else:
            out.append(f"<p>{_inline(line)}</p>")
    flush()
    return "\n".join(out)


def _slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def block(p):
    tabs = p["tabs"] + ([("FAQs", None)] if p.get("faqs") else [])
    nav = "".join(f'<a href="#pl-{_slug(t)}" class="pl-tab">{H.escape(t)}</a>' for t, _ in tabs)
    facts = "".join(f"<div><dt>{_inline(a)}</dt><dd>{_inline(b)}</dd></div>" for a, b in p.get("facts", []))
    secs = []
    for t, body in p["tabs"]:
        secs.append(f'<section class="pl-sec" id="pl-{_slug(t)}"><h2>{H.escape(p.get("h2_prefix", "") + t) if t != "Overview" else H.escape(p["h2"])}</h2>{render(body)}</section>')
    if p.get("faqs"):
        q = "".join(f"<details><summary>{H.escape(a)}</summary><p>{_inline(b)}</p></details>" for a, b in p["faqs"])
        secs.append(f'<section class="pl-sec faq-list" id="pl-faqs"><h2>{H.escape(p.get("faq_h2", "Frequently asked questions"))}</h2>{q}</section>')
    related = "".join(f'<a class="cc-chip" href="{u}">{H.escape(t)}</a>' for t, u in p.get("related", []))
    return f'''      <section class="section pl-wrap" id="guide">
        <div class="wrap">
          <nav class="pl-tabs" aria-label="On this page">{nav}</nav>
          <div class="pl-grid">
            <div class="pl-main">
              <p class="pl-meta">Updated {REVIEWED} · Written by <a href="/about/">Pritesh Kakani</a>, Kakani Wealth · Information only, not advice{(" · " + H.escape(p["meta_extra"])) if p.get("meta_extra") else ""}</p>
              {"".join(secs)}
            </div>
            <aside class="pl-side">
              {f'<div class="pl-facts"><p class="pl-facts-h">Key facts</p><dl>{facts}</dl></div>' if facts else ""}
              <div class="pl-cta"><p><strong>Have a question about your situation?</strong></p><p>Ask Pritesh. Free, no obligation; we reply within one working day.</p>
                <a class="btn btn-accent" href="#apply">{H.escape(p.get("cta", "Ask a question"))}</a><a class="btn btn-ghost-dark" href="{B.WA}" target="_blank" rel="noopener noreferrer">WhatsApp</a></div>
              {f'<div class="pl-rel"><p class="pl-facts-h">Related guides</p><div class="cc-chips">{related}</div></div>' if related else ""}
            </aside>
          </div>
        </div>
      </section>
'''


def faq_ld(p):
    if not p.get("faqs"):
        return ""
    data = {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", b).replace("**", "")}} for a, b in p["faqs"]]}
    return f'<script type="application/ld+json">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>'


def _meta(html, p):
    if p.get("title"):
        html = re.sub(r"<title>.*?</title>", f"<title>{H.escape(p['title'], quote=False)}</title>", html, count=1, flags=re.S)
        html = re.sub(r'(<meta property="og:title" content=")[^"]*(")', lambda m: m.group(1) + H.escape(p["title"]) + m.group(2), html, count=1)
        html = re.sub(r'(<meta name="twitter:title" content=")[^"]*(")', lambda m: m.group(1) + H.escape(p["title"]) + m.group(2), html, count=1)
    if p.get("desc"):
        d = H.escape(p["desc"])
        html = re.sub(r'(<meta name="description" content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), html, count=1)
        html = re.sub(r'(<meta property="og:description" content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), html, count=1)
        html = re.sub(r'(<meta name="twitter:description" content=")[^"]*(")', lambda m: m.group(1) + d + m.group(2), html, count=1)
    return html.replace("</head>", f"    {faq_ld(p)}\n  </head>", 1)


def enhance(rel, html):
    p = PILLARS.get(rel)
    if not p or p["standalone"] or 'class="section pl-wrap"' in html:
        return html
    k = html.find(p["before"]) if p.get("before") else -1
    if k > 0:
        html = html[:k] + block(p) + html[k:]
    else:
        i = html.find("<main"); j = html.find("</section>", i) + len("</section>")
        html = html[:j] + "\n" + block(p) + html[j:]
    return _meta(html, p)


def build_all():
    for rel, p in PILLARS.items():
        if not p["standalone"]:
            continue
        main = f'''    <main>
{M.hero(p["eyebrow"], p["h1"], p["lede"], p["crumbs"], "#guide", "Read the guide")}
{block(p)}
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div><p class="eyebrow eyebrow-light">{H.escape(p["eyebrow"])}</p><h2>{H.escape(p.get("form_h", "Ask a question"))}</h2>
            <p class="lede" style="color:#cfdbe6">We reply within one working day. Prefer a call? <a href="/expert-call/" style="color:var(--accent)">Book a time with Pritesh →</a></p></div>
          {M.lead_form(p.get("form", "invest"), p.get("interest"), p.get("form_h", "Ask a question"))}
        </div>
      </section>
{B.disclaimer()}
    </main>'''
        html = B.page(p["title"], p["desc"], main).replace("</head>", f"    {faq_ld(p)}\n  </head>", 1)
        B.write(rel, html)


def load():
    import data_pillars_ins, data_pillars_loans, data_pillars_inv, data_pillars_cs, tools  # noqa: F401  (registration side effects)


load_done = False


def ensure():
    global load_done
    if not load_done:
        load_done = True
        load()
