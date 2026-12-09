"""Shared marketplace-style front page template (insurance, loans, fixed deposits)."""
import build as B
import market as M

E = M.E

# simple 24px line icons (stroke = currentColor)
ICONS = {
    "umbrella": '<path d="M12 3a9 9 0 0 1 9 9H3a9 9 0 0 1 9-9Z"/><path d="M12 12v7a2 2 0 0 0 4 0"/>',
    "heart": '<path d="M20.8 6.6a5 5 0 0 0-8.8-2.1 5 5 0 0 0-8.8 2.1C2.5 11 12 20 12 20s9.5-9 8.8-13.4Z"/><path d="M5 12h3l2-3 3 6 2-3h4"/>',
    "piggy": '<path d="M5 11a6 6 0 0 1 6-5h3a6 6 0 0 1 6 6v1l2 1v3l-2 .5-1 2.5h-3v-2h-5v2H8l-1-3a5 5 0 0 1-2-4Z"/><circle cx="16" cy="11" r=".9" fill="currentColor"/><path d="M11 6V4"/>',
    "car": '<path d="M3 16v-4l2-5h14l2 5v4H3Z"/><path d="M3 12h18"/><circle cx="7" cy="16.5" r="1.8"/><circle cx="17" cy="16.5" r="1.8"/>',
    "bike": '<circle cx="5.5" cy="16.5" r="3"/><circle cx="18.5" cy="16.5" r="3"/><path d="M5.5 16.5 9 9h5l4.5 7.5M12 9l2 7.5h-5"/><path d="M14 6h3"/>',
    "family": '<circle cx="8" cy="7" r="2.5"/><circle cx="16" cy="7" r="2.5"/><circle cx="12" cy="13" r="2"/><path d="M3.5 20v-3a4.5 4.5 0 0 1 9 0M11.5 20v-3a4.5 4.5 0 0 1 9 0"/>',
    "plane": '<path d="M10.5 3.5 13 10l6.5 2.5c1.5.6 1.5 2 0 2.6L13 17.5 10.5 21H9l1-5-4.5-1.5L4 16H3l.5-3.5L3 9h1l1.5 1.5L10 9 9 3.5h1.5Z"/>',
    "refund": '<path d="M4 12a8 8 0 1 0 2.3-5.7"/><path d="M4 4v4h4"/><path d="M12 8v8M9.5 10.5h4a1.5 1.5 0 0 1 0 3h-3a1.5 1.5 0 0 0 0 3h4"/>',
    "shield": '<path d="M12 3 4 6v6c0 4.5 3.4 8 8 9 4.6-1 8-4.5 8-9V6l-8-3Z"/><path d="m8.5 12 2.5 2.5 4.5-5"/>',
    "child": '<circle cx="12" cy="6" r="3"/><path d="M7 21v-5l-2-2 3-3h8l3 3-2 2v5"/><path d="M10 21v-4h4v4"/>',
    "sunset": '<path d="M3 18h18M5 21h14"/><path d="M7 18a5 5 0 0 1 10 0"/><path d="M12 6V3M5.6 9.6 3.5 7.5M18.4 9.6l2.1-2.1"/>',
    "home": '<path d="M3 11 12 4l9 7"/><path d="M5 10v10h14V10"/><path d="M10 20v-6h4v6"/>',
    "briefcase": '<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/>',
    "woman": '<circle cx="12" cy="7" r="4"/><path d="M12 11v10M9 18h6"/>',
    "parents": '<circle cx="9" cy="7" r="3"/><path d="M3 20v-2a6 6 0 0 1 12 0v2"/><path d="M17 4v8M17 12l-2 8M17 12l2 8"/>',
    "truck": '<path d="M2 6h11v10H2zM13 10h5l3 3v3h-8"/><circle cx="6" cy="17.5" r="1.8"/><circle cx="17" cy="17.5" r="1.8"/>',
    "bolt": '<path d="M13 2 4 14h7l-1 8 9-12h-7l1-8Z"/>',
    "grid": '<rect x="3" y="3" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="3" width="7.5" height="7.5" rx="2"/><rect x="3" y="13.5" width="7.5" height="7.5" rx="2"/><rect x="13.5" y="13.5" width="7.5" height="7.5" rx="2"/>',
    "refresh": '<path d="M20 11a8 8 0 0 0-14.9-3M4 4v4h4"/><path d="M4 13a8 8 0 0 0 14.9 3M20 20v-4h-4"/>',
    "claim": '<path d="M6 3h9l4 4v14H6z"/><path d="M14 3v5h5M9 13l2 2 4-4"/>',
    "phone": '<path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2Z"/>',
    "calc": '<rect x="5" y="2.5" width="14" height="19" rx="2"/><path d="M8 6.5h8M8 11h.01M12 11h.01M16 11h.01M8 15h.01M12 15h.01M16 15h.01M8 18.5h8"/>',
}


ICONS.update({
    "cash": '<rect x="2.5" y="6" width="19" height="12" rx="2"/><circle cx="12" cy="12" r="2.6"/><path d="M6 9.5v5M18 9.5v5"/>',
    "users": '<circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.3"/><path d="M16 14.2a5 5 0 0 1 5.5 5"/>',
    "target": '<circle cx="12" cy="12" r="8.5"/><circle cx="12" cy="12" r="4.5"/><circle cx="12" cy="12" r="1" fill="currentColor"/>',
    "bank": '<path d="M3 9.5 12 4l9 5.5"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8M3 20.5h18"/>',
    "layers": '<path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/>',
    "coin": '<ellipse cx="12" cy="7" rx="7" ry="3"/><path d="M5 7v5c0 1.7 3.1 3 7 3s7-1.3 7-3V7M5 12v5c0 1.7 3.1 3 7 3s7-1.3 7-3v-5"/>',
    "cap": '<path d="m2.5 9 9.5-4.5L21.5 9 12 13.5 2.5 9Z"/><path d="M6.5 11v4.5c0 1.2 2.5 2.5 5.5 2.5s5.5-1.3 5.5-2.5V11M21.5 9v5"/>',
    "chart": '<path d="M3 20h18"/><path d="M5 16l4.5-5 3.5 3 6-7"/><path d="M15 7h4v4"/>',
    "gauge": '<path d="M4 16a8 8 0 1 1 16 0"/><path d="m12 16 4-5"/><circle cx="12" cy="16" r="1.2" fill="currentColor"/>',
    "percent": '<path d="M19 5 5 19"/><circle cx="7" cy="7" r="2.5"/><circle cx="17" cy="17" r="2.5"/>',
    "building": '<rect x="5" y="3" width="14" height="18" rx="1.5"/><path d="M9 7h1.5M13.5 7H15M9 11h1.5M13.5 11H15M9 15h1.5M13.5 15H15M10.5 21v-3h3v3"/>',
    "steth": '<path d="M6 3v6a4 4 0 0 0 8 0V3"/><path d="M10 13v2a5 5 0 0 0 10 0v-2"/><circle cx="20" cy="11" r="2"/>',
    "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/>',
    "ladder": '<path d="M7 3v18M17 3v18M7 7h10M7 12h10M7 17h10"/>',
    "shop": '<path d="M4 9.5 5.5 4h13L20 9.5"/><path d="M4 9.5a2.7 2.7 0 0 0 5.3 0 2.7 2.7 0 0 0 5.4 0 2.7 2.7 0 0 0 5.3 0"/><path d="M5 11.5V20h14v-8.5M10 20v-5h4v5"/>',
    "senior": '<circle cx="11" cy="5" r="2.5"/><path d="M9 21l1.5-7-2.5-2 1.5-4.5h3l2 4 3 1"/><path d="M18 13v8"/>',
    "lock": '<rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8 10.5V7a4 4 0 0 1 8 0v3.5"/>',
})


def icon(name, cls="ins-ic"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[name]}</svg>'


def build_home(path, c):
    """c: dict(crumb, title, desc, h1, sub, badges, tiles, visible, quick, directory, calcs, why, guide_intro, guide_rows,
    guide_heads, form, form_h2, form_text, faqs, note, eyebrow, extra)"""
    vis = c.get("visible", 12)
    tl = "".join(f'<a class="ins-tile" href="{u}"{(" data-more hidden" if i >= vis else "")}>{f"<span class=ins-tag>{t}</span>" if t else ""}<span class="ins-ic-wrap {col}">{icon(ic)}</span><span class="ins-tile-l">{l}</span></a>'
                 for i, (l, u, ic, col, t) in enumerate(c["tiles"]))
    more = f'<button class="ins-more" type="button" id="ins-more" aria-expanded="false" aria-controls="ins-tiles">View all products <span aria-hidden="true">▾</span></button>' if len(c["tiles"]) > vis else ""
    badges = "".join(f"<li><b>{a}</b> {b}</li>" for a, b in c["badges"])
    quick = "".join(f'<a class="ins-quick" href="{u}">{icon(ic, "ins-q-ic")}<span>{l}</span></a>' for ic, l, u in c["quick"])
    cols = "".join(f'<section class="ins-dir-col"><h3>{icon(ic, "ins-dir-ic")}<span>{h}</span></h3><ul>' + "".join(f'<li><a href="{u}">{l}</a></li>' for l, u in links) + "</ul></section>"
                   for h, ic, links in c["directory"])
    calcs = "".join(f'<a class="ins-calc" href="{u}">{icon("calc", "ins-q-ic")}<span>{l}</span><b>→</b></a>' for l, u in c["calcs"])
    why = "".join(f'<article class="ins-why">{icon(ic, "ins-why-ic")}<h3>{t}</h3><p>{d}</p></article>' for ic, t, d in c["why"])
    heads = "".join(f"<th>{h}</th>" for h in c.get("guide_heads", ("Your situation", "Consider", "Why")))
    guide = "".join("<tr>" + "".join(f"<td>{'<b>' + E(x) + '</b>' if j == 1 else E(x)}</td>" for j, x in enumerate(r)) + "</tr>" for r in c["guide_rows"])
    note = f'<section class="section ins-note-sec"><div class="wrap">{M.note_box(c["note"])}</div></section>' if c.get("note") else ""
    main = f'''    <main class="ins-home">
      <section class="ins-hero">
        <div class="wrap">
          <p class="crumbs"><a href="/">Home</a> / {c["crumb"]}</p>
          <div class="ins-hero-top">
            <div><h1>{c["h1"]}</h1><p class="ins-sub">{c["sub"]}</p></div>
            <ul class="ins-badges">{badges}</ul>
          </div>
          <div class="ins-tiles" id="ins-tiles">{tl}</div>
          {more}
          <div class="ins-quicks">{quick}</div>
        </div>
      </section>
{note}
{c.get("extra", "")}
      <section class="section ins-dir-sec" id="all-products">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">All Products</p><h2>{c.get("dir_h2", "Explore every product")}</h2></div>
          <div class="ins-dir">{cols}</div>
        </div>
      </section>
      <section class="section alt" id="calcs">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Free Tools</p><h2>{c.get("calc_h2", "Calculators")}</h2></div>
          <div class="ins-calcs">{calcs}</div>
        </div>
      </section>
      <section class="section">
        <div class="wrap">
          <div class="section-head center"><p class="eyebrow">Why Kakani Wealth</p><h2>Honest guidance, no pressure</h2></div>
          <div class="ins-whys">{why}</div>
        </div>
      </section>
      <section class="section alt">
        <div class="wrap narrow">
          <div class="section-head center"><p class="eyebrow">Buying Guide</p><h2>{c.get("guide_h2", "What fits your need?")}</h2></div>
          {"".join(f'<p class="lede">{E(x)}</p>' for x in c["guide_intro"])}
          <div class="table-wrap" style="margin-top:1.6rem"><table class="mk-table"><thead><tr>{heads}</tr></thead><tbody>{guide}</tbody></table></div>
        </div>
      </section>
      <section class="section process" id="apply">
        <div class="wrap split split-top">
          <div>
            <p class="eyebrow eyebrow-light">Talk To Us</p>
            <h2>{c.get("form_h2", "Not sure what you need?")}</h2>
            <p class="lede" style="color:#cfdbe6">{c.get("form_text", "Share a few details and Pritesh will get back to you, usually within one working day.")}</p>
          </div>
          {M.lead_form(c["form"])}
        </div>
      </section>
{M.faq_block(c["faqs"])}
{B.disclaimer(E(c["note"])) if c.get("note") else ""}
    </main>'''
    B.write(path, B.page(c["title"], E(c["desc"]), main))
