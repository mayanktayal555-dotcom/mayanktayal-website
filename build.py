#!/usr/bin/env python3
"""Static site builder for www.mayanktayal.com.

- Copies everything in static/ to dist/ unchanged (home page, RERA-IBC desk,
  offshore page, images, tw.css, _redirects, _headers ...).
- Renders content/ (services, states, news, guides) into pages that use the
  site's own header, footer and enquiry form (templates/).
- Writes listing pages, sitemap.xml and an RSS feed.

Netlify runs:  python3 build.py   (publish directory: dist)
Only dependency: the 'markdown' package (requirements.txt).
"""
import datetime as dt
import html
import json
import os
import re
import shutil
import sys
from email.utils import format_datetime

import markdown

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://www.mayanktayal.com"
DIST = os.path.join(ROOT, "dist")
NEWS_PER_PAGE = 15
WA_CHANNEL = "https://whatsapp.com/channel/0029VbA0FZIHLHQQsmmNgQ2n"
TODAY = dt.date.today()

ORG = {
    "@type": "ProfessionalService",
    "@id": SITE + "/#firm",
    "name": "CA Mayank Tayal & Co.",
    "url": SITE + "/",
    "telephone": "+91-9627775675",
    "email": "mayanktayal555@gmail.com",
    "image": SITE + "/og-image.jpg",
    "logo": SITE + "/logo-square.png",
    "address": {"@type": "PostalAddress", "streetAddress": "6 Cross Road", "addressLocality": "Dehradun",
                "addressRegion": "Uttarakhand", "postalCode": "248001", "addressCountry": "IN"},
    "areaServed": {"@type": "Country", "name": "India"},
    "founder": {"@type": "Person", "name": "CA Mayank Tayal",
                "jobTitle": "Chartered Accountant & Insolvency Professional (IBBI)"},
}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(rel, text):
    path = os.path.join(DIST, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def esc(s):
    return html.escape(str(s or ""), quote=True)


# ---------------------------------------------------------------- content
def parse(path):
    """Front matter (simple key: value, plus '- a | b' list items) + markdown body."""
    raw = read(path)
    meta, body = {}, raw
    if raw.startswith("---"):
        end = raw.find("\n---", 3)
        fm, body = raw[3:end], raw[end + 4:]
        key = None
        for line in fm.splitlines():
            if not line.strip():
                continue
            if re.match(r"^\s+-\s", line) and key:
                item = line.strip()[2:].strip()
                parts = [p.strip() for p in item.split("|")]
                meta.setdefault(key, []).append(parts if len(parts) > 1 else parts[0])
                continue
            m = re.match(r"^([A-Za-z_]+):\s*(.*)$", line)
            if m:
                key, val = m.group(1), m.group(2).strip()
                meta[key] = val if val else []
    meta["body_md"] = body.strip()
    meta["file"] = os.path.basename(path)
    meta.setdefault("slug", os.path.splitext(meta["file"])[0])
    return meta


def load(kind):
    folder = os.path.join(ROOT, "content", kind)
    items = [parse(os.path.join(folder, f)) for f in sorted(os.listdir(folder)) if f.endswith(".md")]
    for it in items:
        if it.get("date"):
            it["date_obj"] = dt.date.fromisoformat(it["date"])
    # never publish future-dated or draft items
    return [i for i in items if i.get("draft", "false") != "true" and (not i.get("date_obj") or i["date_obj"] <= TODAY)]


def md_to_html(md_text):
    return markdown.markdown(md_text, extensions=["tables", "sane_lists", "attr_list"])


def split_faq(md_text):
    """Pull a '## Frequently asked questions' section out of the body: returns (body, [(q, a_html)])."""
    m = re.search(r"^##\s+Frequently asked questions\s*$", md_text, flags=re.M | re.I)
    if not m:
        return md_text, []
    body, faq_md = md_text[:m.start()].rstrip(), md_text[m.end():]
    nxt = re.search(r"^##\s+", faq_md, flags=re.M)
    rest = ""
    if nxt:
        faq_md, rest = faq_md[:nxt.start()], faq_md[nxt.start():]
    faqs = []
    for block in re.split(r"^###\s+", faq_md, flags=re.M)[1:]:
        q, _, a = block.partition("\n")
        faqs.append((q.strip(), md_to_html(a.strip())))
    return (body + "\n\n" + rest).strip(), faqs


def short(s, n=55):
    return s if len(s) <= n else s[:n].rsplit(" ", 1)[0] + "…"


def fmt_date(d):
    return d.strftime("%d %b %Y").lstrip("0")


# ---------------------------------------------------------------- templates
HEAD = read(os.path.join(ROOT, "templates", "head.html"))
HEADER = read(os.path.join(ROOT, "templates", "header.html"))
FOOTER = read(os.path.join(ROOT, "templates", "footer.html"))
TAIL = read(os.path.join(ROOT, "templates", "tail.html"))


def page(rel_url, title, desc, content, ld=None, nav=None, cta="RERA Enquiry", og_type="website", footer_ctx=None):
    url = SITE + rel_url
    head = (HEAD.replace("{{TITLE}}", esc(title)).replace("{{DESC}}", esc(desc))
            .replace("{{URL}}", url).replace("{{OGTYPE}}", og_type))
    blocks = "".join('<script type="application/ld+json">%s</script>\n' % json.dumps(x, ensure_ascii=False)
                     for x in (ld or []))
    head = head.replace("{{LDJSON}}", blocks)
    header = HEADER.replace("{{CTA_TOPIC}}", esc(cta))
    for k in ("services", "states", "knowledge"):
        header = header.replace("{{NAV_%s}}" % k, " text-gold-400 font-bold" if nav == k else "")
    footer = FOOTER.replace("{{FOOTER_SERVICES}}", footer_ctx["services"]).replace("{{FOOTER_STATES}}", footer_ctx["states"])
    return head + header + content + footer + TAIL


def crumbs(items):
    """items: [(label, url_or_None)] -> (html, BreadcrumbList)"""
    parts, ld = [], []
    for i, (label, url) in enumerate(items, 1):
        parts.append('<a href="%s">%s</a>' % (url, esc(label)) if url else esc(label))
        entry = {"@type": "ListItem", "position": i, "name": label}
        if url:
            entry["item"] = SITE + url
        ld.append(entry)
    return ('<nav class="kb-crumbs" aria-label="Breadcrumb">' + "<span>/</span>".join(parts) + "</nav>",
            {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": ld})


def hero(crumb_html, eyebrow, h1, lead, meta_html="", cta_topic="RERA Enquiry", wa_text=None):
    wa = "https://wa.me/919627775675?text=" + re.sub(r"\s", "%20", esc(wa_text or ("Hello CA Mayank Tayal, I need help with: " + h1)))
    return f"""
<section class="kb-hero"><div class="kb-wrap">
  {crumb_html}
  <span class="kb-eyebrow"><i class="fa-solid fa-scale-balanced"></i> {esc(eyebrow)}</span>
  <h1>{h1}</h1>
  <p class="kb-lead">{lead}</p>
  {meta_html}
  <div class="kb-cta-row">
    <button class="kb-btn kb-btn-primary" onclick="openBookingModal('{esc(cta_topic)}')"><i class="fa-solid fa-calendar-check"></i> Get Expert Help</button>
    <a class="kb-btn kb-btn-wa" href="{wa}" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp</a>
    <a class="kb-btn" href="tel:+919627775675"><i class="fa-solid fa-phone"></i> +91 96277 75675</a>
  </div>
</div></section>"""


def aside(topic, related_html=""):
    return f"""
<aside class="kb-aside">
  <div class="kb-box dark">
    <h3>Talk to a Chartered Accountant</h3>
    <p>RERA registration, quarterly compliance and CA certification for projects in any state. Share your project details and we will reply with the documents needed and timelines.</p>
    <button class="kb-btn kb-btn-primary" onclick="openBookingModal('{esc(topic)}')"><i class="fa-solid fa-calendar-check"></i> Get Expert Help</button>
    <a class="kb-btn" href="https://wa.me/919627775675" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> WhatsApp</a>
  </div>
  <div class="kb-box"><h3>RERA updates on WhatsApp</h3><p>Get RERA news, deadline alerts and new guides from across India on our WhatsApp Channel.</p><a class="kb-wa-btn" href="{WA_CHANNEL}" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> Follow the channel</a></div>
  {related_html}
</aside>"""


def faq_html(faqs):
    if not faqs:
        return ""
    items = "".join(f'<details><summary>{esc(q)}</summary><div class="kb-a">{a}</div></details>' for q, a in faqs)
    return f'<h2>Frequently asked questions</h2><div class="kb-faq">{items}</div>'


def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a).strip()}}
        for q, a in faqs]}


def sources_html(sources, checked=None):
    if not sources:
        return ""
    lis = "".join('<li><a href="%s" target="_blank" rel="noopener nofollow">%s</a></li>' % (esc(s[1]), esc(s[0]))
                  if isinstance(s, list) else "<li>%s</li>" % esc(s) for s in sources)
    note = ('<p class="kb-note">Last checked against official sources: %s.</p>' % esc(checked)) if checked else ""
    return f'<div class="kb-sources"><h3>Official sources</h3><ul>{lis}</ul>{note}</div>'


def band(topic):
    return f"""
<section class="kb-band"><div class="kb-wrap">
  <h2>RERA work, signed and filed by a Chartered Accountant</h2>
  <p>From project registration to quarterly updates, withdrawal certificates and annual audit, we handle RERA compliance for promoters and agents across India, with one accountable professional.</p>
  <div class="kb-cta-row">
    <button class="kb-btn kb-btn-primary" onclick="openBookingModal('{esc(topic)}')"><i class="fa-solid fa-calendar-check"></i> Get Expert Help</button>
    <a class="kb-btn" href="tel:+919627775675"><i class="fa-solid fa-phone"></i> +91 96277 75675</a>
  </div>
</div></section>"""


def card(url, title, text, tag=None, date=None, icon=None, more="Read more"):
    return (f'<a class="kb-card" href="{url}">'
            + (f'<i class="fa-solid {esc(icon)} kb-ico"></i>' if icon else "")
            + (f'<span class="kb-tag">{esc(tag)}</span>' if tag else "")
            + (f'<div class="kb-date">{esc(date)}</div>' if date else "")
            + f'<h3>{esc(title)}</h3><p>{esc(text)}</p><span class="kb-more">{more} &rarr;</span></a>')


# ---------------------------------------------------------------- build
def main():
    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    shutil.copytree(os.path.join(ROOT, "static"), DIST)

    states = json.loads(read(os.path.join(ROOT, "content", "states.json")))
    state_by_slug = {s["slug"]: s for s in states}
    services = sorted(load("services"), key=lambda s: int(s.get("order", 99)))
    state_pages = load("states")
    for sp in state_pages:
        sp["info"] = state_by_slug[sp["slug"]]
    state_pages.sort(key=lambda s: s["info"]["name"])
    news = sorted(load("news"), key=lambda n: (n["date_obj"], n["slug"]), reverse=True)
    guides = sorted(load("guides"), key=lambda g: (g["date_obj"], g["slug"]), reverse=True)
    guide_states = {sp["slug"] for sp in state_pages}

    footer_ctx = {
        "services": "\n".join('                <a href="/services/%s/">%s</a>' % (s["slug"], esc(s.get("short", s["title"]))) for s in services[:8]),
        "states": "\n".join('                <a href="/rera/%s/">%s</a>' % (sp["slug"], esc(sp["info"]["name"])) for sp in state_pages[:8]),
    }
    urls = []  # (path, lastmod)

    def state_name(slug):
        return state_by_slug[slug]["name"] if slug in state_by_slug else "All India"

    # ---------------- services
    svc_cards = "".join(card("/services/%s/" % s["slug"], s["title"], s["summary"], icon=s.get("icon"), more="View service") for s in services)
    c_html, c_ld = crumbs([("Home", "/"), ("RERA Services", None)])
    content = hero(c_html, "RERA services across India", "RERA Compliance Services for Promoters &amp; Agents, Anywhere in India",
                   "Registration, quarterly updates, withdrawal certificates, annual audit, extensions and closure, handled by a Chartered Accountant and Insolvency Professional. We work with projects in every state, under that state's own RERA rules.")
    content += f'<section class="kb-section"><div class="kb-wrap"><h2 class="kb-h2">What we do</h2><p class="kb-sub">Choose a service to see what it involves, who needs it and the documents required.</p><div class="kb-grid">{svc_cards}</div></div></section>'
    content += f'<section class="kb-section alt"><div class="kb-wrap"><h2 class="kb-h2">Your state, your rules</h2><p class="kb-sub">Every state has its own RERA rules, portal and deadlines. See the state guides.</p><div class="kb-cta-row"><a class="kb-btn" href="/rera/">RERA by State &rarr;</a><a class="kb-btn" href="/knowledge/">Knowledge Centre &rarr;</a></div></div></section>'
    content += band("RERA Services Enquiry")
    ld = [c_ld, {"@context": "https://schema.org", **ORG, "hasOfferCatalog": {"@type": "OfferCatalog", "name": "RERA services", "itemListElement": [
        {"@type": "Offer", "itemOffered": {"@type": "Service", "name": s["title"], "url": SITE + "/services/%s/" % s["slug"]}} for s in services]}}]
    write("services/index.html", page("/services/", "RERA Services Across India | CA Mayank Tayal & Co.",
          "RERA project registration, agent registration, quarterly updates, CA certificates, annual audit and extensions for promoters and agents in every state.",
          content, ld, nav="services", cta="RERA Services Enquiry", footer_ctx=footer_ctx))
    urls.append(("/services/", None))

    for s in services:
        body, faqs = split_faq(s["body_md"])
        c_html, c_ld = crumbs([("Home", "/"), ("RERA Services", "/services/"), (s.get("short", s["title"]), None)])
        others = "".join('<li><a href="/services/%s/">%s</a></li>' % (o["slug"], esc(o.get("short", o["title"]))) for o in services if o is not s)
        related = f'<div class="kb-box"><h3>Other RERA services</h3><ul class="kb-links">{others}</ul></div>'
        content = hero(c_html, s.get("eyebrow", "RERA service · All India"), esc(s["title"]), esc(s["summary"]), cta_topic=s["title"])
        content += (f'<section class="kb-section"><div class="kb-wrap kb-layout"><article class="kb-prose">{md_to_html(body)}{faq_html(faqs)}'
                    f'<p class="kb-note">General guidance only. Procedures, forms and timelines differ between states; see the <a href="/rera/">state guides</a> or ask us for your project.</p></article>'
                    f'{aside(s["title"], related)}</div></section>')
        content += band(s["title"])
        ld = [c_ld, {"@context": "https://schema.org", "@type": "Service", "name": s["title"], "description": s["summary"],
                     "serviceType": s.get("short", s["title"]), "provider": ORG, "areaServed": {"@type": "Country", "name": "India"},
                     "url": SITE + "/services/%s/" % s["slug"]}]
        if faqs:
            ld.append(faq_ld(faqs))
        write("services/%s/index.html" % s["slug"], page("/services/%s/" % s["slug"], s.get("seo_title", s["title"] + " | CA Mayank Tayal & Co."),
              s["description"], content, ld, nav="services", cta=s["title"], footer_ctx=footer_ctx))
        urls.append(("/services/%s/" % s["slug"], s.get("updated")))

    # ---------------- states
    regions = {}
    for st in states:
        regions.setdefault(st["region"], []).append(st)
    blocks = ""
    for region in ["North", "West", "South", "East", "North-East", "Central", "Union Territories"]:
        if region not in regions:
            continue
        tiles = ""
        for st in sorted(regions[region], key=lambda x: x["name"]):
            if st["slug"] in guide_states:
                tiles += f'<a class="kb-state has-guide" href="/rera/{st["slug"]}/">{esc(st["name"])} <small>State guide &rarr;</small></a>'
            elif st.get("portal"):
                tiles += f'<a class="kb-state" href="{esc(st["portal"])}" target="_blank" rel="noopener nofollow">{esc(st["name"])} <small>{esc(st.get("authority_short", "RERA portal"))} &#8599;</small></a>'
            else:
                tiles += f'<span class="kb-state">{esc(st["name"])} <small>{esc(st.get("note", ""))}</small></span>'
        blocks += f'<h3 class="kb-h2" style="font-size:19px;margin-top:26px">{region}</h3><div class="kb-states">{tiles}</div>'
    c_html, c_ld = crumbs([("Home", "/"), ("RERA by State", None)])
    content = hero(c_html, "RERA by State", "RERA Rules, Portals &amp; Compliance by State",
                   "The RERA Act is central, but each state notifies its own rules, forms, fees and deadlines and runs its own authority and portal. Pick your state for a practical guide, or open its official RERA portal.")
    content += f'<section class="kb-section"><div class="kb-wrap"><p class="kb-sub">Highlighted states have a detailed guide from us. Others link to the official RERA portal; new state guides are added regularly. We take up work in all states.</p>{blocks}</div></section>'
    content += band("RERA Enquiry (State)")
    write("rera/index.html", page("/rera/", "RERA by State: Rules, Portals & Compliance | CA Mayank Tayal & Co.",
          "State-wise RERA guide for India: authority, official portal, registration, quarterly update and compliance rules for every state and union territory.",
          content, [c_ld], nav="states", footer_ctx=footer_ctx))
    urls.append(("/rera/", None))

    for sp in state_pages:
        info = sp["info"]
        body, faqs = split_faq(sp["body_md"])
        c_html, c_ld = crumbs([("Home", "/"), ("RERA by State", "/rera/"), (info["name"], None)])
        facts = "".join(f'<dt>{esc(f[0])}</dt><dd>{f[1] if f[1].startswith("<a") else esc(f[1])}</dd>' for f in sp.get("facts", []) if isinstance(f, list))
        st_news = [n for n in news if n.get("state") == sp["slug"]][:5]
        st_links = "".join('<li><a href="/knowledge/news/%s/">%s</a></li>' % (n["slug"], esc(n["title"])) for n in st_news)
        related = (f'<div class="kb-box"><h3>{esc(info["name"])} at a glance</h3><dl class="kb-facts">{facts}</dl></div>' if facts else "")
        if st_links:
            related += f'<div class="kb-box"><h3>Latest {esc(info["name"])} RERA news</h3><ul class="kb-links">{st_links}</ul></div>'
        svc_links = "".join('<li><a href="/services/%s/">%s</a></li>' % (o["slug"], esc(o.get("short", o["title"]))) for o in services[:7])
        related += f'<div class="kb-box"><h3>Our RERA services</h3><ul class="kb-links">{svc_links}</ul></div>'
        meta = f'<div class="kb-meta"><span>Authority: <b>{esc(info.get("authority", ""))}</b></span><span>Last checked: <b>{esc(sp.get("last_checked", ""))}</b></span></div>'
        content = hero(c_html, "RERA by State · " + info["name"], esc(sp["title"]), esc(sp["summary"]), meta, cta_topic="RERA " + info["name"])
        content += (f'<section class="kb-section"><div class="kb-wrap kb-layout"><article class="kb-prose">{md_to_html(body)}{faq_html(faqs)}'
                    f'{sources_html(sp.get("sources"), sp.get("last_checked"))}'
                    f'<p class="kb-note">General guidance only, not legal advice. Fees, forms and deadlines change; always confirm on the official portal or ask us before filing.</p></article>'
                    f'{aside("RERA " + info["name"], related)}</div></section>')
        content += band("RERA " + info["name"])
        ld = [c_ld, {"@context": "https://schema.org", "@type": "Service", "name": "RERA compliance in " + info["name"],
                     "description": sp["description"], "provider": ORG, "areaServed": {"@type": "State", "name": info["name"]},
                     "url": SITE + "/rera/%s/" % sp["slug"]}]
        if faqs:
            ld.append(faq_ld(faqs))
        write("rera/%s/index.html" % sp["slug"], page("/rera/%s/" % sp["slug"], sp.get("seo_title", sp["title"]), sp["description"],
              content, ld, nav="states", cta="RERA " + info["name"], footer_ctx=footer_ctx))
        urls.append(("/rera/%s/" % sp["slug"], sp.get("last_checked")))

    # ---------------- knowledge: articles
    def article_page(item, kind):
        is_news = kind == "news"
        base = "/knowledge/%s/" % kind
        body, faqs = split_faq(item["body_md"])
        st = item.get("state", "all-india")
        c_html, c_ld = crumbs([("Home", "/"), ("Knowledge Centre", "/knowledge/"), ("News" if is_news else "Guides", base), (short(item["title"]), None)])
        meta = (f'<div class="kb-meta"><span>Published: <b>{fmt_date(item["date_obj"])}</b></span>'
                f'<span>State: <b>{esc(state_name(st))}</b></span>'
                + (f'<span>Type: <b>{esc(item.get("category", ""))}</b></span>' if item.get("category") else "")
                + '<span>By <b>CA Mayank Tayal &amp; Co.</b></span></div>')
        pool = news if is_news else guides
        rel = [x for x in pool if x is not item and (x.get("state") == st)][:4] or [x for x in pool if x is not item][:4]
        rel_html = "".join('<li><a href="%s%s/">%s</a></li>' % (base, x["slug"], esc(x["title"])) for x in rel)
        related = f'<div class="kb-box"><h3>{"More RERA news" if is_news else "More guides"}</h3><ul class="kb-links">{rel_html}</ul></div>' if rel_html else ""
        if st in guide_states:
            related += f'<div class="kb-box"><h3>{esc(state_name(st))} RERA guide</h3><p>Authority, portal, deadlines and compliance rules for {esc(state_name(st))}.</p><a class="kb-btn" href="/rera/{st}/">Open state guide &rarr;</a></div>'
        content = hero(c_html, ("RERA News" if is_news else "RERA Guide") + " · " + state_name(st), esc(item["title"]), esc(item["summary"]), meta,
                       cta_topic="Knowledge Centre: " + item["title"][:60])
        takeaway = ('<blockquote><strong>What this means for you:</strong> %s</blockquote>' % esc(item["takeaway"])) if item.get("takeaway") else ""
        content += (f'<section class="kb-section"><div class="kb-wrap kb-layout"><article class="kb-prose">{md_to_html(body)}{takeaway}{faq_html(faqs)}'
                    f'{sources_html(item.get("sources"))}'
                    f'<p class="kb-note">This {"update" if is_news else "guide"} summarises official material for general information and is not legal advice.</p></article>'
                    f'{aside("Knowledge Centre enquiry", related)}</div></section>')
        url = base + item["slug"] + "/"
        art = {"@context": "https://schema.org", "@type": "NewsArticle" if is_news else "Article", "headline": item["title"][:110],
               "description": item["summary"], "datePublished": item["date"], "dateModified": item.get("updated", item["date"]),
               "author": {"@type": "Organization", "name": "CA Mayank Tayal & Co.", "url": SITE + "/"},
               "publisher": {"@type": "Organization", "name": "CA Mayank Tayal & Co.", "logo": {"@type": "ImageObject", "url": SITE + "/logo-square.png"}},
               "image": SITE + "/og-image.jpg", "mainEntityOfPage": SITE + url}
        ld = [c_ld, art] + ([faq_ld(faqs)] if faqs else [])
        title = item.get("seo_title", item["title"] + (" | RERA News" if is_news else " | RERA Guide"))
        write(url.lstrip("/") + "index.html", page(url, title, item["description"], content, ld, nav="knowledge", og_type="article",
              cta="Knowledge Centre enquiry", footer_ctx=footer_ctx))
        urls.append((url, item.get("updated", item["date"])))

    for n in news:
        article_page(n, "news")
    for g in guides:
        article_page(g, "guides")

    def list_cards(items, kind):
        return "".join(card("/knowledge/%s/%s/" % (kind, x["slug"]), x["title"], x["summary"], tag=state_name(x.get("state", "all-india")),
                            date=fmt_date(x["date_obj"])) for x in items)

    tagged_states = sorted({x.get("state") for x in news + guides if x.get("state") and x.get("state") != "all-india" and x.get("state") in state_by_slug},
                           key=lambda s: state_name(s))

    all_states = sorted(states, key=lambda x: x["name"])

    def filter_bar(active):
        opts = '<option value="/knowledge/news/">All India – all states</option>' + "".join(
            '<option value="/knowledge/state/%s/"%s>%s</option>' % (s["slug"], " selected" if active == s["slug"] else "", esc(s["name"])) for s in all_states)
        return ('<div class="kb-statepick"><label for="kbState"><i class="fa-solid fa-map-location-dot"></i> Browse RERA news by state:</label>'
                '<select id="kbState" onchange="if(this.value)location.href=this.value">' + opts + '</select>'
                f'<a class="kb-wa-btn" href="{WA_CHANNEL}" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp"></i> Follow on WhatsApp</a></div>')

    # news listing with pagination
    pages = max(1, (len(news) + NEWS_PER_PAGE - 1) // NEWS_PER_PAGE)
    for p in range(1, pages + 1):
        chunk = news[(p - 1) * NEWS_PER_PAGE: p * NEWS_PER_PAGE]
        rel = "/knowledge/news/" + ("" if p == 1 else "page/%d/" % p)
        c_html, c_ld = crumbs([("Home", "/"), ("Knowledge Centre", "/knowledge/"), ("RERA News", None)])
        pager = ""
        if pages > 1:
            pager = '<div class="kb-pager">' + "".join(
                ("<span>%d</span>" % i) if i == p else '<a href="/knowledge/news/%s">%d</a>' % ("" if i == 1 else "page/%d/" % i, i)
                for i in range(1, pages + 1)) + "</div>"
        content = hero(c_html, "Knowledge Centre", "RERA News &amp; Updates from Across India",
                       "Orders, circulars, deadline changes and rulings from RERA authorities, appellate tribunals and courts, summarised in plain language with a link to the official source.")
        content += f'<section class="kb-section"><div class="kb-wrap">{filter_bar(None)}<div class="kb-grid">{list_cards(chunk, "news") or "<p>News updates will appear here.</p>"}</div>{pager}</div></section>'
        write(rel.lstrip("/") + "index.html", page(rel, "RERA News & Updates India" + ("" if p == 1 else " – Page %d" % p) + " | CA Mayank Tayal & Co.",
              "Latest RERA news from across India: authority orders, circulars, deadline changes and tribunal and court rulings, with official sources.",
              content, [c_ld], nav="knowledge", footer_ctx=footer_ctx))
        urls.append((rel, news[0]["date"] if news else None))

    # guides listing
    c_html, c_ld = crumbs([("Home", "/"), ("Knowledge Centre", "/knowledge/"), ("Guides", None)])
    content = hero(c_html, "Knowledge Centre", "RERA Guides for Promoters, Agents &amp; Homebuyers",
                   "Practical, plain-language guides to RERA registration, compliance, certificates, complaints and the rules that differ from state to state.")
    content += f'<section class="kb-section"><div class="kb-wrap"><div class="kb-grid">{list_cards(guides, "guides")}</div></div></section>'
    write("knowledge/guides/index.html", page("/knowledge/guides/", "RERA Guides | CA Mayank Tayal & Co.",
          "Plain-language RERA guides: registration, quarterly updates, CA certificates, escrow rules, extensions, complaints and appeals.",
          content, [c_ld], nav="knowledge", footer_ctx=footer_ctx))
    urls.append(("/knowledge/guides/", guides[0]["date"] if guides else None))

    # per-state knowledge pages
    for s in [x["slug"] for x in all_states]:
        items = [x for x in news if x.get("state") == s]
        gitems = [x for x in guides if x.get("state") == s]
        c_html, c_ld = crumbs([("Home", "/"), ("Knowledge Centre", "/knowledge/"), (state_name(s), None)])
        content = hero(c_html, "Knowledge Centre · " + state_name(s), esc(state_name(s)) + " RERA News &amp; Guides",
                       "Updates and guides about RERA in %s, with links to the official orders and circulars." % esc(state_name(s)))
        extra = f'<div class="kb-cta-row" style="margin-bottom:20px"><a class="kb-btn" href="/rera/{s}/">{esc(state_name(s))} RERA guide &rarr;</a></div>' if s in guide_states else ""
        if not items and not gitems:
            info = state_by_slug[s]
            portal = (f'<a class="kb-btn" href="{esc(info["portal"])}" target="_blank" rel="noopener nofollow">Official {esc(info.get("authority_short","RERA"))} portal &#8599;</a>' if info.get("portal") else "")
            empty = (f'<div class="kb-box"><h3>No {esc(state_name(s))} RERA news yet</h3><p>New orders, circulars and rulings from {esc(state_name(s))} will appear here as they are published. '
                     f'Meanwhile, read the latest RERA news from across India or ask us about your {esc(state_name(s))} project.</p>'
                     f'<div class="kb-cta-row"><a class="kb-btn" href="/knowledge/news/">Latest RERA news (All India) &rarr;</a>{portal}'
                     f'<button class="kb-btn kb-btn-primary" onclick="openBookingModal(\'RERA {esc(state_name(s))}\')">Get Expert Help</button></div></div>')
        else:
            empty = ""
        content += f'<section class="kb-section"><div class="kb-wrap">{filter_bar(s)}{extra}{empty}<div class="kb-grid">{list_cards(items, "news")}{list_cards(gitems, "guides")}</div></div></section>'
        write("knowledge/state/%s/index.html" % s, page("/knowledge/state/%s/" % s, "%s RERA News & Updates | CA Mayank Tayal & Co." % state_name(s),
              "Latest %s RERA news, orders, circulars and guides, with official sources." % state_name(s), content, [c_ld], nav="knowledge", footer_ctx=footer_ctx))
        urls.append(("/knowledge/state/%s/" % s, None))

    # knowledge hub
    c_html, c_ld = crumbs([("Home", "/"), ("Knowledge Centre", None)])
    content = hero(c_html, "Knowledge Centre", "RERA Knowledge Centre",
                   "News, guides and state-wise rules on India's Real Estate (Regulation and Development) Act, written and checked by a Chartered Accountant. New updates every week.")
    content += f'<section class="kb-section"><div class="kb-wrap"><h2 class="kb-h2">Latest RERA news</h2><p class="kb-sub">From RERA authorities, tribunals and courts across India.</p><div class="kb-grid">{list_cards(news[:6], "news")}</div><div class="kb-cta-row"><a class="kb-btn" href="/knowledge/news/">All news &rarr;</a></div></div></section>'
    content += f'<section class="kb-section alt"><div class="kb-wrap"><h2 class="kb-h2">Guides</h2><p class="kb-sub">Step-by-step explanations of RERA processes.</p><div class="kb-grid">{list_cards(guides[:6], "guides")}</div><div class="kb-cta-row"><a class="kb-btn" href="/knowledge/guides/">All guides &rarr;</a></div></div></section>'
    content += f'<section class="kb-section"><div class="kb-wrap"><h2 class="kb-h2">Browse by state</h2><p class="kb-sub">News and guides grouped by state.</p>{filter_bar(None)}<div class="kb-cta-row"><a class="kb-btn" href="/rera/">State RERA guides &rarr;</a></div></div></section>'
    content += band("Knowledge Centre enquiry")
    write("knowledge/index.html", page("/knowledge/", "RERA Knowledge Centre: News, Guides & State Rules | CA Mayank Tayal & Co.",
          "RERA news from across India, plain-language guides and state-wise rules, updated weekly by CA Mayank Tayal & Co.",
          content, [c_ld], nav="knowledge", footer_ctx=footer_ctx))
    urls.append(("/knowledge/", news[0]["date"] if news else None))

    # ---------------- RSS
    feed_items = sorted([(n, "news") for n in news] + [(g, "guides") for g in guides], key=lambda x: x[0]["date_obj"], reverse=True)[:30]
    rss = ['<?xml version="1.0" encoding="UTF-8"?>', '<rss version="2.0"><channel>',
           "<title>RERA Knowledge Centre – CA Mayank Tayal &amp; Co.</title>", "<link>%s/knowledge/</link>" % SITE,
           "<description>RERA news and guides from across India.</description><language>en-in</language>"]
    for it, kind in feed_items:
        d = dt.datetime.combine(it["date_obj"], dt.time(9, 0), tzinfo=dt.timezone(dt.timedelta(hours=5, minutes=30)))
        link = "%s/knowledge/%s/%s/" % (SITE, kind, it["slug"])
        rss.append("<item><title>%s</title><link>%s</link><guid>%s</guid><pubDate>%s</pubDate><description>%s</description></item>"
                   % (esc(it["title"]), link, link, format_datetime(d), esc(it["summary"])))
    rss.append("</channel></rss>")
    write("knowledge/feed.xml", "\n".join(rss))

    # ---------------- sitemap (existing pages + generated)
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, freq, pri in [("/", "weekly", "1.0"), ("/rera-ibc-desk.html", "monthly", "0.8"), ("/offshore-accounting-services.html", "monthly", "0.7")]:
        sm.append("<url><loc>%s%s</loc><changefreq>%s</changefreq><priority>%s</priority></url>" % (SITE, path, freq, pri))
    for path, lastmod in urls:
        sm.append("<url><loc>%s%s</loc>%s</url>" % (SITE, path, ("<lastmod>%s</lastmod>" % lastmod) if lastmod and re.match(r"\d{4}-\d\d-\d\d$", str(lastmod)) else ""))
    sm.append("</urlset>")
    write("sitemap.xml", "\n".join(sm))
    print("Built: %d services, %d state guides, %d news, %d guides, %d urls" % (len(services), len(state_pages), len(news), len(guides), len(urls)))


if __name__ == "__main__":
    sys.exit(main())
