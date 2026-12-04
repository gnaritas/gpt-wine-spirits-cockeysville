#!/usr/bin/env python3
"""Generate public/*.html + sitemap.xml + robots.txt for GPT Wine & Spirits
(Cockeysville MD) — lane template v2 (T1 shape: home, what-we-carry hub, 2 detail,
visit, contact, privacy + 404/thanks). Pre-open teaser: never claim open; no hours,
no phone, no prices — facts only from card t_0328debb verified-facts section +
sjpi release / Patch Hunt Valley 2026-10-23 / WMAR2 / sjpi property page.
Shop identity only — no builder/preview markers (uid 3034 ruling).
Regeneration is byte-identical (LASTMOD fixed)."""
import json, os, shutil

HERE = os.path.dirname(os.path.abspath(__file__))
PUB = os.path.join(HERE, "public")
ORIGIN = "https://gpt-wine-spirits-cockeysville-demo.up.railway.app"
SITE = "GPT Wine & Spirits"
CITY = "Cockeysville"
ADDR_LINE = "11060 York Road, Cockeysville, MD 21030"
GEO = ("39.4887629", "-76.6473691")  # OSM Nominatim, 11060 York Rd Cockeysville MD 21030 (queried at build 2026-12-03)
LASTMOD = "2026-12-03"
MAPQ = "11060+York+Road,+Cockeysville,+MD+21030"
BUILT = "2026-12-03"

BIZ = {
    "@context": "https://schema.org",
    "@type": "Store",
    "@id": "#business",
    "name": SITE,
    "url": ORIGIN + "/",
    "image": ORIGIN + "/og.png",
    "description": ("Wine & spirits store opening by year-end 2026 at Hunt Valley Exchange, "
                    "11060 York Road in Cockeysville, Maryland — a wide range of alcoholic "
                    "and non-alcoholic drink specialties, per the opening announcement."),
    "address": {
        "@type": "PostalAddress",
        "streetAddress": "11060 York Road",
        "addressLocality": "Cockeysville",
        "addressRegion": "MD",
        "postalCode": "21030",
        "addressCountry": "US"
    },
    "geo": {"@type": "GeoCoordinates", "latitude": GEO[0], "longitude": GEO[1]},
    "hasMap": "https://www.google.com/maps/search/?api=1&query=" + MAPQ
}

def webpage(path, name, desc):
    return {"@context": "https://schema.org", "@type": "WebPage", "url": ORIGIN + path,
            "name": name, "description": desc, "about": {"@id": "#business"}}

def breadcrumb(items):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": ORIGIN + p}
                                for i, (n, p) in enumerate(items)]}

def ld_blocks(blocks):
    return "\n".join('<script type="application/ld+json">' + json.dumps(b, separators=(",", ":")) + "</script>"
                     for b in blocks if b)

def head(title, desc, path, blocks):
    u = ORIGIN + path
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex, nofollow">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{u}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{u}">
<meta property="og:image" content="{ORIGIN}/og.png">
<meta property="og:site_name" content="{SITE}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{ORIGIN}/og.png">
<link rel="icon" href="/favicon.svg">
<link rel="stylesheet" href="/style.css">
{ld_blocks(blocks)}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
"""

HEADER = """<header class="top">
<a class="brand" href="/"><svg class="bmark" width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 3 H19 L13.5 12 V18 H16 V20 H8 V18 H10.5 V12 Z" fill="#C6A15B"/></svg>GPT Wine &amp; Spirits<em>Cockeysville MD</em></a>
<nav aria-label="Main"><a href="/what-we-carry">What we carry</a><a href="/visit">Visit</a><a class="navcta" href="/contact">Send a note</a></nav>
</header>
"""

FOOTER = """<footer class="footline">
<div class="fin">
<p class="fbrand">GPT Wine &amp; Spirits</p>
<p class="fnap">11060 York Road, Cockeysville, MD 21030 — Hunt Valley Exchange, at York Road &amp; Wight Avenue</p>
<p class="fopen">Opening by year-end 2026</p>
<nav class="fnav" aria-label="Footer"><a href="/">Home</a> · <a href="/what-we-carry">What we carry</a> · <a href="/visit">Visit</a> · <a href="/contact">Contact</a> · <a href="/privacy">Privacy</a></nav>
<p class="fine">© 2026 GPT Wine &amp; Spirits · Cockeysville, Maryland</p>
</div>
</footer>
</body>
</html>
"""

def mapframe(title="Map showing 11060 York Road, Cockeysville MD"):
    return (f'<div class="mapbox"><iframe title="{title}" '
            f'src="https://www.google.com/maps?q={MAPQ}&output=embed" '
            f'width="100%" height="320" style="border:0" referrerpolicy="no-reflect-when-downgrade" '
            f'allowfullscreen></iframe></div>')

PAGES = {}

# ---------- HOME ----------
home_desc = ("GPT Wine & Spirits opens by year-end 2026 at Hunt Valley Exchange, 11060 York Road, "
             "Cockeysville MD — a wide range of alcoholic and non-alcoholic drink specialties, per the opening announcement.")
PAGES["index.html"] = head("GPT Wine &amp; Spirits — Wine &amp; Spirits Store, Cockeysville MD", home_desc, "/", [
    BIZ,
    webpage("/", "GPT Wine & Spirits — opening late 2026 at Hunt Valley Exchange", home_desc),
]) + f"""<!-- BUILT-{BUILT} -->
{HEADER}
<main id="main">
<section class="hero">
<p class="kicker">Opening by year-end 2026</p>
<h1>GPT Wine &amp; Spirits</h1>
<p class="lead">A new wine &amp; spirits store at Hunt Valley Exchange — 11060 York Road, Cockeysville, Maryland.</p>
<p class="src">Per the opening announcement: a wide range of alcoholic and non-alcoholic drink specialties.</p>
<div class="ctarow"><a class="btn gold" href="/visit">Visit the location</a><a class="btn ghost" href="/contact">Send a note</a></div>
</section>
<section class="sec">
<h2>The store</h2>
<div class="grid g3">
<div class="card"><h3>The store</h3><p>GPT Wine &amp; Spirits is a wine &amp; spirits store opening at Hunt Valley Exchange, a new mixed-use community at the corner of York Road and Wight Avenue.</p></div>
<div class="card"><h3>What it will carry</h3><p>Per the announcement, the store will offer a wide range of alcoholic and non-alcoholic drink specialties.</p><p><a href="/what-we-carry">See what we'll carry &rarr;</a></p></div>
<div class="card"><h3>Who's behind it</h3><p>The store will be operated by Girish Garg, who has run Café Spice on York Road since 2011.</p></div>
</div>
</section>
<section class="sec locband">
<h2>Where to find us</h2>
<p class="lead">11060 York Road, Cockeysville, MD 21030 — at the corner of York Road and Wight Avenue, near Ashland Marketplace.</p>
{mapframe()}
<p class="src">Location facts per the St. John Properties announcement and property listing; Patch Hunt Valley, October 2026.</p>
<div class="ctarow"><a class="btn" href="/visit">Plan a visit</a></div>
</section>
</main>
{FOOTER}"""

# ---------- WHAT WE CARRY (hub) ----------
carry_desc = ("What GPT Wine & Spirits will carry at Hunt Valley Exchange in Cockeysville MD: a wide range "
              "of alcoholic and non-alcoholic drink specialties, per the opening announcement.")
carry_ld = [BIZ,
    webpage("/what-we-carry", "What We'll Carry — GPT Wine & Spirits", carry_desc),
    breadcrumb([("Home", "/"), ("What we carry", "/what-we-carry")])]
PAGES["what-we-carry.html"] = head("What We'll Carry — GPT Wine &amp; Spirits, Cockeysville MD", carry_desc, "/what-we-carry", carry_ld) + f"""<!-- BUILT-{BUILT} -->
{HEADER}
<main id="main">
<section class="sec pagehead">
<p class="kicker">GPT Wine &amp; Spirits · Cockeysville MD</p>
<h1>What we'll carry</h1>
<p class="lead">Per the opening announcement, GPT Wine &amp; Spirits will offer a wide range of alcoholic and non-alcoholic drink specialties at Hunt Valley Exchange.</p>
<div class="grid g2">
<div class="card tall"><h3>Wine &amp; Spirits</h3><p>The store's name says it plainly: a wide range of alcoholic drink specialties — wine and spirits — coming to 11060 York Road.</p><p><a href="/wine-spirits-cockeysville">Wine &amp; spirits details &rarr;</a></p></div>
<div class="card tall"><h3>Non-Alcoholic Specialties</h3><p>Alongside the alcoholic selection, the announcement says the store will also offer non-alcoholic drink specialties.</p><p><a href="/non-alcoholic-cockeysville">Non-alcoholic details &rarr;</a></p></div>
</div>
<p class="src">Specific brands and selections have not been published yet — this page will fill in when the store announces them.</p>
<div class="ctarow"><a class="btn" href="/visit">Visit the location</a></div>
</section>
</main>
{FOOTER}"""

# ---------- DETAIL 1: WINE & SPIRITS ----------
wine_desc = ("Wine and spirits at GPT Wine & Spirits: a wide range of alcoholic drink specialties coming to "
             "Hunt Valley Exchange, 11060 York Road, Cockeysville MD, by year-end 2026.")
wine_faq = [
    ("When is GPT Wine & Spirits opening?", "The announcement says the store is expected to open by the end of 2026 at Hunt Valley Exchange, 11060 York Road, Cockeysville MD."),
    ("What will the wine & spirits selection be?", "Per the announcement, a wide range of alcoholic drink specialties. Specific brands and selections have not been published yet."),
    ("Are hours and a phone number posted yet?", "No — hours and phone have not been published yet. The contact form on this site is the way to reach the team in the meantime."),
]
wine_ld = [BIZ,
    {"@context": "https://schema.org", "@type": "Service", "name": "Wine & Spirits",
     "serviceType": "Wine & spirits retail", "provider": {"@id": "#business"},
     "areaServed": {"@type": "City", "name": "Cockeysville", "containedInPlace": {"@type": "State", "name": "Maryland"}},
     "description": wine_desc},
    {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in wine_faq]},
    webpage("/wine-spirits-cockeysville", "Wine & Spirits — GPT Wine & Spirits", wine_desc),
    breadcrumb([("Home", "/"), ("What we carry", "/what-we-carry"), ("Wine & spirits", "/wine-spirits-cockeysville")])]
PAGES["wine-spirits-cockeysville.html"] = head("Wine &amp; Spirits — GPT Wine &amp; Spirits, Cockeysville MD", wine_desc, "/wine-spirits-cockeysville", wine_ld) + f"""<!-- BUILT-{BUILT} -->
{HEADER}
<main id="main">
<section class="sec pagehead">
<p class="kicker">What we'll carry</p>
<h1>Wine &amp; Spirits</h1>
<p class="lead">GPT Wine &amp; Spirits will be a wine &amp; spirits store — per the opening announcement, a wide range of alcoholic drink specialties — at Hunt Valley Exchange in Cockeysville, Maryland.</p>
<p>The announcement expects the store to open by the end of 2026 at 11060 York Road. Specific brands and selections have not been published yet; this page will fill in when the store announces them.</p>
<h2>Questions before opening</h2>
<dl class="faq">
""" + "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in wine_faq) + f"""
</dl>
<div class="ctarow"><a class="btn" href="/visit">Visit the location</a><a class="btn ghost" href="/contact">Send a note</a></div>
</section>
</main>
{FOOTER}"""

# ---------- DETAIL 2: NON-ALCOHOLIC ----------
na_desc = ("Non-alcoholic drink specialties at GPT Wine & Spirits: part of the store's wide range coming to "
           "Hunt Valley Exchange, 11060 York Road, Cockeysville MD, by year-end 2026.")
na_faq = [
    ("When is GPT Wine & Spirits opening?", "The announcement says the store is expected to open by the end of 2026 at Hunt Valley Exchange, 11060 York Road, Cockeysville MD."),
    ("What non-alcoholic items will the store carry?", "Per the announcement, the store will offer non-alcoholic drink specialties as part of its wide range. Specific brands and selections have not been published yet."),
    ("Are hours and a phone number posted yet?", "No — hours and phone have not been published yet. The contact form on this site is the way to reach the team in the meantime."),
]
na_ld = [BIZ,
    {"@context": "https://schema.org", "@type": "Service", "name": "Non-Alcoholic Specialties",
     "serviceType": "Non-alcoholic beverage retail", "provider": {"@id": "#business"},
     "areaServed": {"@type": "City", "name": "Cockeysville", "containedInPlace": {"@type": "State", "name": "Maryland"}},
     "description": na_desc},
    {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in na_faq]},
    webpage("/non-alcoholic-cockeysville", "Non-Alcoholic Specialties — GPT Wine & Spirits", na_desc),
    breadcrumb([("Home", "/"), ("What we carry", "/what-we-carry"), ("Non-alcoholic specialties", "/non-alcoholic-cockeysville")])]
PAGES["non-alcoholic-cockeysville.html"] = head("Non-Alcoholic Specialties — GPT Wine &amp; Spirits, Cockeysville MD", na_desc, "/non-alcoholic-cockeysville", na_ld) + f"""<!-- BUILT-{BUILT} -->
{HEADER}
<main id="main">
<section class="sec pagehead">
<p class="kicker">What we'll carry</p>
<h1>Non-Alcoholic Specialties</h1>
<p class="lead">Alongside the alcoholic selection, the opening announcement says GPT Wine &amp; Spirits will offer non-alcoholic drink specialties — part of the same wide range at Hunt Valley Exchange.</p>
<p>The store is expected to open by the end of 2026 at 11060 York Road, Cockeysville, MD. Specific brands and selections have not been published yet; this page will fill in when the store announces them.</p>
<h2>Questions before opening</h2>
<dl class="faq">
""" + "\n".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in na_faq) + f"""
</dl>
<div class="ctarow"><a class="btn" href="/visit">Visit the location</a><a class="btn ghost" href="/contact">Send a note</a></div>
</section>
</main>
{FOOTER}"""

# ---------- VISIT ----------
visit_desc = ("Find GPT Wine & Spirits at Hunt Valley Exchange, 11060 York Road, Cockeysville MD 21030 — "
              "at the corner of York Road and Wight Avenue, opening by year-end 2026.")
visit_ld = [BIZ,
    webpage("/visit", "Visit — GPT Wine & Spirits, Cockeysville MD", visit_desc),
    breadcrumb([("Home", "/"), ("Visit", "/visit")])]
PAGES["visit.html"] = head("Visit Us — GPT Wine &amp; Spirits, Cockeysville MD", visit_desc, "/visit", visit_ld) + f"""<!-- BUILT-{BUILT} -->
{HEADER}
<main id="main">
<section class="sec pagehead">
<p class="kicker">GPT Wine &amp; Spirits · Opening by year-end 2026</p>
<h1>Visit us at Hunt Valley Exchange</h1>
<p class="lead">11060 York Road, Cockeysville, MD 21030 — at the corner of York Road and Wight Avenue.</p>
{mapframe()}
<h2>The location</h2>
<ul class="facts">
<li>Hunt Valley Exchange is a new mixed-use community at the corner of York Road and Wight Avenue, in the Hunt Valley/Cockeysville area.</li>
<li>The store sits near the Ashland Marketplace Shopping Center (per Patch Hunt Valley).</li>
<li>Easy access to I-83 and the Baltimore Beltway (I-695), per the developer's property listing.</li>
<li>Nearly 33,000 vehicles pass the site each day on York Road, according to St. John Properties.</li>
</ul>
<p class="src">Hours are not published yet — the announcement says the store is expected to open by the end of 2026.</p>
<div class="ctarow"><a class="btn" href="/contact">Send a note</a></div>
</section>
</main>
{FOOTER}"""

# ---------- CONTACT ----------
contact_desc = ("Contact GPT Wine & Spirits before opening: send a note through the form — the team at "
                "11060 York Road, Cockeysville MD will get back to you.")
contact_ld = [BIZ,
    {"@context": "https://schema.org", "@type": "ContactPage", "url": ORIGIN + "/contact",
     "name": "Contact — GPT Wine & Spirits", "description": contact_desc, "about": {"@id": "#business"}},
    breadcrumb([("Home", "/"), ("Contact", "/contact")])]
PAGES["contact.html"] = head("Contact — GPT Wine &amp; Spirits, Cockeysville MD", contact_desc, "/contact", contact_ld) + f"""<!-- BUILT-{BUILT} -->
{HEADER}
<main id="main">
<section class="sec pagehead">
<p class="kicker">GPT Wine &amp; Spirits · Opening by year-end 2026</p>
<h1>Send a note</h1>
<p class="lead">We open late 2026 at Hunt Valley Exchange. Questions before then? Send a note and the team will get back to you.</p>
<p class="src">No phone line is posted yet — this form is the fastest way to reach the team before opening.</p>
<form class="cform" method="post" action="/contact">
<label for="cf-name">Your name</label>
<input id="cf-name" name="name" type="text" autocomplete="name" required>
<label for="cf-email">Email</label>
<input id="cf-email" name="email" type="email" autocomplete="email">
<label for="cf-phone">Phone (optional)</label>
<input id="cf-phone" name="phone" type="tel" autocomplete="tel">
<label for="cf-msg">What do you want to know before we open?</label>
<textarea id="cf-msg" name="message" rows="5" required></textarea>
<button class="btn" type="submit">Send the note</button>
</form>
</section>
</main>
{FOOTER}"""

# ---------- PRIVACY ----------
priv_desc = ("This site sets no cookies and loads no trackers. What the contact form collects — name, email, "
             "optional phone, and message — is used only to answer you about the store.")
priv_ld = [BIZ,
    webpage("/privacy", "Privacy — GPT Wine & Spirits", priv_desc),
    breadcrumb([("Home", "/"), ("Privacy", "/privacy")])]
PAGES["privacy.html"] = head("Privacy — GPT Wine &amp; Spirits, Cockeysville MD", priv_desc, "/privacy", priv_ld) + f"""<!-- BUILT-{BUILT} -->
{HEADER}
<main id="main">
<section class="sec pagehead">
<h1>Privacy</h1>
<p>This site sets no cookies and runs no trackers. There is no analytics and no mailing list.</p>
<p>If you send a note through the contact form, we use your name, email address, optional phone number, and message only to answer you — nothing else.</p>
<div class="ctarow"><a class="btn ghost" href="/contact">Contact us</a></div>
</section>
</main>
{FOOTER}"""

# ---------- 404 ----------
nf_desc = ("This page isn't part of the GPT Wine & Spirits site. The store opens by year-end 2026 at "
           "Hunt Valley Exchange, 11060 York Road, Cockeysville MD.")
PAGES["404.html"] = head("Page Not Found — GPT Wine &amp; Spirits, Cockeysville MD", nf_desc, "/404", [BIZ]) + f"""<!-- BUILT-{BUILT} -->
{HEADER}
<main id="main">
<section class="sec pagehead">
<p class="kicker">GPT Wine &amp; Spirits</p>
<h1>Page not found</h1>
<p class="lead">This page isn't part of the site — yet. The store opens by year-end 2026 at Hunt Valley Exchange.</p>
<div class="ctarow"><a class="btn" href="/">Home</a><a class="btn ghost" href="/visit">Visit the location</a><a class="btn ghost" href="/contact">Send a note</a></div>
</section>
</main>
{FOOTER}"""

# ---------- THANKS ----------
th_desc = ("Your note is on its way to the GPT Wine & Spirits team. The store opens by year-end 2026 at "
           "Hunt Valley Exchange in Cockeysville MD.")
PAGES["thanks.html"] = head("Thank You — GPT Wine &amp; Spirits, Cockeysville MD", th_desc, "/thanks", [BIZ]) + f"""<!-- BUILT-{BUILT} -->
{HEADER}
<main id="main">
<section class="sec pagehead">
<p class="kicker">GPT Wine &amp; Spirits</p>
<h1>Thank you</h1>
<p class="lead">Your note is on its way to the team. We'll get back to you as soon as we can.</p>
<div class="ctarow"><a class="btn" href="/">Home</a><a class="btn ghost" href="/visit">Visit the location</a></div>
</section>
</main>
{FOOTER}"""

def main():
    os.makedirs(PUB, exist_ok=True)
    for name, html in PAGES.items():
        with open(os.path.join(PUB, name), "w", encoding="utf-8") as f:
            f.write(html)
        print("wrote", name, len(html), "bytes")
    # static assets: css + favicon from repo root, og.png made by make_og.py
    for a in ("style.css", "favicon.svg"):
        shutil.copy(os.path.join(HERE, a), os.path.join(PUB, a))
        print("copied", a)
    core = [p for p in ["/", "/what-we-carry", "/wine-spirits-cockeysville",
                        "/non-alcoholic-cockeysville", "/visit", "/contact", "/privacy"]]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for c in core:
        sm.append(f"<url><loc>{ORIGIN}{c}</loc><lastmod>{LASTMOD}</lastmod></url>")
    sm.append("</urlset>")
    with open(os.path.join(PUB, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    print("wrote sitemap.xml", len(core), "urls")
    robots = (f"User-agent: Any\nAllow: /\nClean-param: ref /\nSitemap: {ORIGIN}/sitemap.xml\nHost: gpt-wine-spirits-cockeysville-demo.up.railway.app\n")
    with open(os.path.join(PUB, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)
    print("wrote robots.txt")

if __name__ == "__main__":
    main()
