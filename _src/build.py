# -*- coding: utf-8 -*-
"""Static site generator for Mi World Construction Group.

Usage:  python3 _src/build.py
Writes the full bilingual site into the repository root.
"""
import json, os, sys, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "_src"))
import content_en, content_tr  # noqa: E402

# Set to the final public URL before production build (used in sitemap/canonical/og)
BASE = os.environ.get("SITE_BASE", "https://example.github.io/miworld-construction/")
if not BASE.endswith("/"):
    BASE += "/"
YEAR = "2026"

# ----------------------------------------------------------------- paths
TR_SERVICE_SLUGS = {
    "luxury-villas": "luks-villalar",
    "townhouses": "townhouse-projeleri",
    "hotels": "otel-insaati",
    "apartment-buildings": "apartman-projeleri",
    "commercial-buildings": "ticari-yapilar",
    "interior-renovation": "ic-mekan-renovasyonu",
    "exterior-renovation": "dis-cephe-yenileme",
    "structural-renovation": "yapisal-guclendirme",
    "fit-outs": "komple-fit-out",
    "project-management": "proje-yonetimi",
    "turnkey-construction": "anahtar-teslim-insaat",
}
PAGE_PATHS = {
    "en": {"home": "", "about": "about/", "services": "services/", "projects": "projects/",
           "process": "process/", "why": "why-us/", "careers": "careers/", "news": "news/",
           "contact": "contact/"},
    "tr": {"home": "", "about": "hakkimizda/", "services": "hizmetler/", "projects": "projeler/",
           "process": "surecimiz/", "why": "neden-biz/", "careers": "kariyer/", "news": "haberler/",
           "contact": "iletisim/"},
}
def page_path(lang, pid):
    if pid.startswith("service:"):
        slug = pid.split(":", 1)[1]
        if lang == "en":
            return "services/%s/" % slug
        return "hizmetler/%s/" % TR_SERVICE_SLUGS[slug]
    return PAGE_PATHS[lang][pid]

# ----------------------------------------------------------------- images
def U(pid, w=1600):
    host = "https://plus.unsplash.com/" if pid.startswith("premium_") else "https://images.unsplash.com/"
    return "%s%s?q=80&auto=format&fit=crop&w=%d" % (host, pid, w)

IMAGES = {
    "home_hero":   ("photo-1613977257365-aaae5a9817ff", 2000),
    "intro_split": ("photo-1670589953903-b4e2f17a70a9", 1100),
    "ba_before":   ("premium_photo-1683141037836-e5a26067194d", 1400),
    "ba_after":    ("photo-1618832515490-e181c4794a45", 1400),
    "cta_band":    ("photo-1684858504602-677ac40eadfd", 2000),
    "regions_img": ("photo-1600194795031-e8c60926db4f", 1600),
    "about_hero":  ("photo-1600194795031-e8c60926db4f", 2000),
    "about_split": ("photo-1503387837-b154d5074bd2", 1100),
    "services_hero": ("photo-1664662566501-73a7e41d8c19", 2000),
    "process_hero": ("photo-1721244654394-36a7bc2da288", 2000),
    "why_band":    ("photo-1766214573274-f31f935eda13", 2000),
    "careers_img": ("photo-1646324554833-f0b6a479fa5d", 1400),
    "villa_hero":  ("photo-1582610116397-edb318620f90", 2000),
    "town_hero":   ("photo-1689147888211-6a0d01b38e7e", 2000),
    "hotel_hero":  ("photo-1776761731060-2046f4803a78", 2000),
    "apart_hero":  ("photo-1595346471863-829e3fc915a1", 2000),
    "comm_hero":   ("photo-1583061386694-e364c84ba31d", 2000),
    "intren_hero": ("premium_photo-1683120658096-5f9e31276ec8", 2000),
    "extren_hero": ("photo-1578844683887-d1975209cb1a", 2000),
    "struct_hero": ("photo-1444419988131-046ed4e5ffd6", 2000),
    "fitout_hero": ("photo-1682888813913-e13f18692019", 2000),
    "pm_hero":     ("photo-1503387762-592deb58ef4e", 2000),
    "turnkey_hero": ("photo-1544984243-ec57ea16fe25", 2000),
    "proj_villa1": ("photo-1594479125841-ff7800c6afcc", 1600),
    "proj_res1":   ("photo-1598114570969-a4df3e85de9b", 1200),
    "proj_hotel1": ("photo-1731080647266-85cf1bc27162", 1200),
    "proj_villa2": ("photo-1607567618395-62fc2d132c3e", 1200),
    "proj_town1":  ("photo-1596178067639-5c6e68aea6dc", 1200),
    "proj_comm1":  ("photo-1621293954908-907159247fc8", 1600),
    "proj_hotel2": ("photo-1782113274194-1a102c318890", 1200),
    "proj_villa3": ("photo-1606917454663-343e58811bb1", 1200),
    "proj_res2":   ("photo-1654162201760-2c4383cbde3c", 1200),
    "news1":       ("photo-1683914791874-2dcb78e58e09", 1200),
    "news2":       ("photo-1650643824284-510347ef0498", 1200),
    "news3":       ("photo-1721244654392-9c912a6eb236", 1200),
}
def img(key):
    pid, w = IMAGES[key]
    return U(pid, w)

# ----------------------------------------------------------------- svg bits
LOGO = """<svg viewBox="0 0 64 64" fill="none" aria-hidden="true">
<rect x="2" y="2" width="60" height="60" stroke="#a4834e" stroke-width="1.2"/>
<rect x="7" y="7" width="50" height="50" stroke="rgba(164,131,78,.35)" stroke-width="1"/>
<text x="32" y="40" text-anchor="middle" font-family="Cormorant Garamond, serif" font-size="24" letter-spacing="1" fill="currentColor">MW</text>
<path d="M26 47h12" stroke="#a4834e" stroke-width="1.2"/>
</svg>"""
IC_ARROW = '<svg class="arrow" width="16" height="10" viewBox="0 0 16 10" fill="none" aria-hidden="true"><path d="M0 5h14M10 1l4 4-4 4" stroke="currentColor" stroke-width="1.3"/></svg>'
IC_TICK = '<svg class="tick" viewBox="0 0 26 26" fill="none" aria-hidden="true"><circle cx="13" cy="13" r="12.2" stroke="currentColor" stroke-width="1"/><path d="M8 13.4l3.2 3.2L18 9.6" stroke="currentColor" stroke-width="1.3"/></svg>'
IC_PREV = '<svg width="16" height="10" viewBox="0 0 16 10" fill="none" aria-hidden="true"><path d="M16 5H2M6 1L2 5l4 4" stroke="currentColor" stroke-width="1.3"/></svg>'
IC_WA = '<svg width="24" height="24" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1-.2.2-.6.8-.8 1-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.4-3c-.3-.4 0-.5.1-.7l.5-.6c.1-.2.1-.4 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.2.3-.9.9-.9 2.2s.9 2.5 1 2.7c.1.2 1.8 2.8 4.4 3.9.6.3 1.1.4 1.5.5.6.2 1.2.2 1.6.1.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.2-.2-.5-.3z"/></svg>'

# ----------------------------------------------------------------- helpers
def rel_prefix(out_path):
    depth = out_path.count("/")
    return "../" * depth

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;") if isinstance(t, str) else t

def head(C, pid, title, desc, rel, extra_ld=None, og_img=None):
    S = C.SITE
    lang = S["lang"]
    other = S["other_lang"]
    url_self = BASE + lang + "/" + page_path(lang, pid)
    url_alt = BASE + other + "/" + page_path(other, pid)
    url_en = url_self if lang == "en" else url_alt
    url_tr = url_self if lang == "tr" else url_alt
    og = og_img or img("home_hero")
    ld = [{
        "@context": "https://schema.org", "@type": "GeneralContractor",
        "name": "Mi World Construction Group",
        "url": BASE, "email": S["contact"]["email"],
        "telephone": "+" + S["contact"]["phone_href"].lstrip("+"),
        "slogan": "Building Tomorrow. Restoring Yesterday.",
        "foundingDate": "2017",
        "areaServed": ["Antalya", "Side", "Manavgat", "Belek", "Kaş", "Kalkan", "Alanya", "Fethiye", "Bodrum", "Marmaris"],
        "address": {"@type": "PostalAddress", "addressLocality": "Antalya", "addressCountry": "TR"},
    }]
    if extra_ld:
        ld.append(extra_ld)
    ld_html = "\n".join('<script type="application/ld+json">%s</script>' % json.dumps(x, ensure_ascii=False) for x in ld)
    return """<!DOCTYPE html>
<html lang="%(html_lang)s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(url_self)s">
<link rel="alternate" hreflang="en" href="%(url_en)s">
<link rel="alternate" hreflang="tr" href="%(url_tr)s">
<link rel="alternate" hreflang="x-default" href="%(url_en)s">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Mi World Construction Group">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(url_self)s">
<meta property="og:image" content="%(og)s">
<meta property="og:locale" content="%(og_locale)s">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#16181a">
<link rel="icon" href="%(rel)sassets/img/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images.unsplash.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;0,600;1,500&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="%(rel)sassets/css/main.css">
%(ld)s
</head>
""" % {"html_lang": C.LANG_META["html_lang"], "title": esc(title), "desc": esc(desc),
       "url_self": url_self, "url_en": url_en, "url_tr": url_tr, "og": og,
       "og_locale": C.LANG_META["og_locale"], "rel": rel, "ld": ld_html}

def nav_links(C, rel, pid):
    S = C.SITE
    lang = S["lang"]
    def u(p):
        return rel + lang + "/" + page_path(lang, p)
    n = S["nav"]
    cur = ' aria-current="page"'
    groups_a = ["luxury-villas", "townhouses", "hotels", "apartment-buildings", "commercial-buildings"]
    groups_b = ["interior-renovation", "exterior-renovation", "structural-renovation", "fit-outs", "project-management", "turnkey-construction"]
    dd = '<div class="dropdown"><p class="dd-label">%s</p>' % n["construction_label"]
    for s in groups_a:
        dd += '<a href="%s">%s</a>' % (u("service:" + s), C.SERVICES[s]["name"])
    dd += '<p class="dd-label">%s</p>' % n["renovation_label"]
    for s in groups_b:
        dd += '<a href="%s">%s</a>' % (u("service:" + s), C.SERVICES[s]["name"])
    dd += '<p class="dd-label">&nbsp;</p><a href="%s"><strong>%s →</strong></a></div>' % (u("services"), n["all_services"])
    items = [
        ("about", n["about"], ""), ("services", n["services"], dd),
        ("projects", n["projects"], ""), ("process", n["process"], ""),
        ("why", n["why"], ""), ("news", n["news"], ""), ("contact", n["contact"], ""),
    ]
    out = ""
    for p, label, extra in items:
        c = cur if p == pid or (p == "services" and pid.startswith("service:")) else ""
        out += '<li><a class="nav-item" href="%s"%s>%s</a>%s</li>' % (u(p), c, label, extra)
    return out

def header(C, rel, pid):
    S = C.SITE
    lang = S["lang"]
    other = S["other_lang"]
    OC = content_tr if other == "tr" else content_en
    def u(p):
        return rel + lang + "/" + page_path(lang, p)
    alt_url = rel + other + "/" + page_path(other, pid)
    n = S["nav"]
    mob = ""
    for p, label in [("home", n["home"]), ("about", n["about"]), ("services", n["services"]),
                     ("projects", n["projects"]), ("process", n["process"]), ("why", n["why"]),
                     ("careers", n["careers"]), ("news", n["news"]), ("contact", n["contact"])]:
        mob += '<a class="m-item" href="%s">%s</a>' % (u(p), label)
        if p == "services":
            for s in C.SERVICES_ORDER:
                mob += '<a class="m-sub" href="%s">%s</a>' % (u("service:" + s), C.SERVICES[s]["name"])
    wa = "https://wa.me/%s" % S["contact"]["whatsapp"]
    return """<body>
<a class="skip-link" href="#main">%(skip)s</a>
<header class="site-header">
  <div class="bar">
    <a class="brand" href="%(home)s" aria-label="Mi World Construction Group">%(logo)s
      <span><span class="brand-name">MI&nbsp;WORLD</span><br><span class="brand-sub">Construction Group</span></span></a>
    <nav aria-label="Main"><ul class="nav-links">%(links)s</ul></nav>
    <div class="header-cta">
      <div class="lang-switch" aria-label="Language">
        <a href="%(en_url)s" data-lang-link="en" class="%(en_on)s">EN</a><span style="color:rgba(255,255,255,.3)">/</span><a href="%(tr_url)s" data-lang-link="tr" class="%(tr_on)s">TR</a>
      </div>
      <a class="btn btn--bronze" href="%(contact)s">%(cta)s</a>
      <button class="nav-toggle" aria-label="Menu" aria-expanded="false"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<div class="mobile-nav">%(mob)s
  <div class="m-cta"><a class="btn btn--bronze" href="%(contact)s">%(cta)s</a>
  <a class="btn btn--inv" href="%(alt)s" data-lang-link="%(other)s">%(other_label)s</a></div>
</div>
<a class="wa-float" href="%(wa)s" target="_blank" rel="noopener" aria-label="WhatsApp">%(ic_wa)s</a>
<main id="main">
""" % {"skip": S["misc"]["skip"], "home": u("home"), "logo": LOGO, "links": nav_links(C, rel, pid),
       "en_url": alt_url if lang == "tr" else "#", "tr_url": alt_url if lang == "en" else "#",
       "en_on": "active" if lang == "en" else "", "tr_on": "active" if lang == "tr" else "",
       "contact": u("contact"), "cta": n["cta"], "mob": mob, "alt": alt_url, "other": other,
       "other_label": "Türkçe" if other == "tr" else "English", "wa": wa, "ic_wa": IC_WA}

def footer(C, rel):
    S = C.SITE
    lang = S["lang"]
    def u(p):
        return rel + lang + "/" + page_path(lang, p)
    n = S["nav"]
    f = S["footer"]
    c = S["contact"]
    links_co = "".join('<li><a href="%s">%s</a></li>' % (u(p), lbl) for p, lbl in
                       [("about", n["about"]), ("projects", n["projects"]), ("process", n["process"]),
                        ("why", n["why"]), ("careers", n["careers"]), ("news", n["news"]), ("contact", n["contact"])])
    links_sv = "".join('<li><a href="%s">%s</a></li>' % (u("service:" + s), C.SERVICES[s]["name"])
                       for s in C.SERVICES_ORDER[:8])
    return """</main>
<footer class="site-footer">
  <div class="container">
    <div class="cols">
      <div class="f-brand"><a class="brand" href="%(home)s" style="color:#fff">%(logo)s
        <span><span class="brand-name">MI&nbsp;WORLD</span><br><span class="brand-sub">Construction Group</span></span></a>
        <p>%(blurb)s</p></div>
      <div><h4>%(col_co)s</h4><ul class="f-links">%(links_co)s</ul></div>
      <div><h4>%(col_sv)s</h4><ul class="f-links">%(links_sv)s</ul></div>
      <div><h4>%(col_ct)s</h4><ul class="f-contact">
        <li><span class="ic">◆</span><a href="mailto:%(email)s">%(email)s</a></li>
        <li><span class="ic">◆</span><a href="tel:+%(tel)s">%(phone)s</a></li>
        <li><span class="ic">◆</span><a href="https://wa.me/%(wa)s" target="_blank" rel="noopener">%(wa_label)s</a></li>
        <li><span class="ic">◆</span><span>%(addr)s</span></li>
        <li><span class="ic">◆</span><span>%(hours)s</span></li>
      </ul></div>
    </div>
    <div class="legal"><span>%(legal)s</span><span class="motto">%(motto)s</span></div>
  </div>
</footer>
<script src="%(rel)sassets/js/main.js" defer></script>
</body>
</html>""" % {"home": u("home"), "logo": LOGO, "blurb": f["blurb"], "col_co": f["col_company"],
              "col_sv": f["col_services"], "col_ct": f["col_contact"], "links_co": links_co,
              "links_sv": links_sv, "email": c["email"], "tel": c["phone_href"].lstrip("+"),
              "phone": c["phone_display"], "wa": c["whatsapp"], "wa_label": f["wa_label"],
              "addr": c["address"], "hours": c["hours"],
              "legal": f["legal"].replace("{year}", YEAR), "motto": S["motto"], "rel": rel}

def crumbs(C, rel, trail):
    S = C.SITE
    lang = S["lang"]
    out = '<nav class="crumbs" aria-label="Breadcrumb"><a href="%s%s/">%s</a>' % (rel, lang, S["misc"]["breadcrumb_home"])
    for label, pid in trail:
        out += '<span class="sep">/</span>'
        if pid:
            out += '<a href="%s%s/%s">%s</a>' % (rel, lang, page_path(lang, pid), label)
        else:
            out += "<span>%s</span>" % label
    return out + "</nav>"

def hero_page(C, rel, image_key, h1, lede, trail, alt=""):
    return """<section class="hero hero--page">
  <div class="hero-media"><img src="%(img)s" alt="%(alt)s" fetchpriority="high"></div>
  <div class="hero-inner"><div class="container">%(crumbs)s
    <h1 class="reveal in">%(h1)s</h1>
    <p class="lede reveal in" data-delay="1" style="max-width:44em">%(lede)s</p>
  </div></div>
</section>""" % {"img": img(image_key), "alt": esc(alt or h1), "crumbs": crumbs(C, rel, trail),
                 "h1": h1, "lede": lede}

def cta_band(C, rel, h2, p, btn1=None, btn2=None):
    S = C.SITE
    lang = S["lang"]
    u_contact = rel + lang + "/" + page_path(lang, "contact")
    wa = "https://wa.me/%s" % S["contact"]["whatsapp"]
    b1 = btn1 or S["nav"]["cta"]
    b2 = btn2 or ("WhatsApp")
    return """<section class="cta-band">
  <div class="bgimg"><img src="%(img)s" alt="" loading="lazy"></div>
  <div class="inner container">
    <p class="eyebrow inv reveal">Mi World Construction Group</p>
    <h2 class="reveal">%(h2)s</h2>
    <p class="reveal" data-delay="1">%(p)s</p>
    <div class="hero-actions reveal" data-delay="2">
      <a class="btn btn--bronze" href="%(contact)s">%(b1)s %(arr)s</a>
      <a class="btn btn--inv" href="%(wa)s" target="_blank" rel="noopener">%(b2)s</a>
    </div>
  </div>
</section>""" % {"img": img("cta_band"), "h2": h2, "p": p, "contact": u_contact,
                 "b1": b1, "arr": IC_ARROW, "wa": wa, "b2": b2}

def service_card(C, rel, sid, i):
    lang = C.SITE["lang"]
    s = C.SERVICES[sid]
    return """<a class="card-service reveal" data-delay="%(d)d" href="%(url)s">
  <div class="media"><img src="%(img)s" alt="%(alt)s" loading="lazy"></div>
  <div class="body"><span class="num">%(num)02d</span><h3>%(name)s</h3><p>%(short)s</p>
  <span class="link-more">%(more)s %(arr)s</span></div>
</a>""" % {"d": i % 3, "url": rel + lang + "/" + page_path(lang, "service:" + sid),
           "img": img(s["img"]), "alt": esc(s["name"]), "num": i + 1, "name": s["name"],
           "short": s["short"], "more": C.SITE["misc"]["read_more"], "arr": IC_ARROW}

def project_tile(C, rel, p):
    wide = ' wide' if p.get("wide") else ""
    return """<div class="project%(wide)s reveal" data-cat="%(cat)s">
  <div class="media"><img src="%(img)s" alt="%(name)s — %(loc)s" loading="lazy"></div>
  <div class="veil"></div>
  <div class="info"><span class="tag">%(tag)s</span><h3>%(name)s</h3><p class="loc">%(loc)s</p></div>
</div>""" % {"wide": wide, "cat": p["cat"], "img": img(p["img"]), "name": p["name"],
             "loc": p["loc"], "tag": p["tag"]}

def regions_html(C):
    return '<div class="regions">' + "".join(
        "<span><strong>◆</strong> %s</span>" % r for r in C.SITE["misc"]["regions"]) + "</div>"

def faq_html(C, faqs):
    out = '<div class="faq">'
    for q, a in faqs:
        out += '<details><summary>%s<span class="ico"></span></summary><div class="a"><p>%s</p></div></details>' % (q, a)
    return out + "</div>"

def faq_ld(faqs):
    return {"@context": "https://schema.org", "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}

# ----------------------------------------------------------------- pages
def build_home(C):
    S, H = C.SITE, C.HOME
    lang = S["lang"]
    out_path = lang + "/index.html"
    rel = rel_prefix(out_path)
    def u(p):
        return rel + lang + "/" + page_path(lang, p)
    meta = "".join('<div class="hm"><strong>%s</strong>%s</div>' % (v, k) for v, k in H["hero"]["meta"])
    cards = "".join(service_card(C, rel, sid, i) for i, sid in enumerate(H["featured_services"]))
    words = "".join("<span>%s</span>" % w for w in H["band_words"]) * 2
    projects = "".join(project_tile(C, rel, p) for p in C.PROJECTS if p["id"] in H["featured_projects"])
    why = "".join("""<div class="value-item reveal" data-delay="%d"><span class="num">%s</span><h3>%s</h3><p>%s</p></div>"""
                  % (i % 4, n, t, d) for i, (n, t, d) in enumerate(H["why_points"]))
    stats = "".join("""<div class="stat reveal" data-delay="%d"><div class="val"><span data-count="%s">0</span><span class="suffix">%s</span></div><div class="lbl">%s</div></div>"""
                    % (i, v, suf, lbl) for i, (v, suf, lbl) in enumerate(H["stats"]))
    testis = "".join("""<div class="testi%s"><blockquote>“%s”</blockquote>
      <div class="who"><span class="line"></span><div><div class="name">%s</div><div class="role">%s</div></div></div></div>"""
                     % (" active" if i == 0 else "", q, n, r) for i, (q, n, r) in enumerate(C.HOME["testimonials"]))
    html = head(C, "home", H["title"], H["desc"], rel, og_img=img("home_hero"))
    html += header(C, rel, "home")
    html += """
<section class="hero">
  <div class="hero-media"><img src="%(hero)s" alt="" fetchpriority="high"></div>
  <div class="hero-inner"><div class="container">
    <p class="eyebrow inv reveal in">%(eyebrow)s</p>
    <h1 class="reveal in" data-delay="1">%(h1)s</h1>
    <p class="lede reveal in" data-delay="2">%(lede)s</p>
    <div class="hero-actions reveal in" data-delay="3">
      <a class="btn btn--bronze" href="%(contact)s">%(cta1)s %(arr)s</a>
      <a class="btn btn--inv" href="%(projects_u)s">%(cta2)s</a>
    </div>
    <div class="hero-meta reveal in" data-delay="4">%(meta)s</div>
  </div></div>
  <div class="scroll-hint">%(scroll)s</div>
</section>

<section class="bg-white">
  <div class="container"><div class="split">
    <div>
      <p class="eyebrow reveal">%(i_eyebrow)s</p>
      <h2 class="reveal">%(i_h2)s</h2>
      <p class="reveal" data-delay="1" style="margin-top:1.4rem">%(i_p1)s</p>
      <p class="reveal" data-delay="2" style="margin-top:1rem;color:var(--text-soft)">%(i_p2)s</p>
      <div class="reveal" data-delay="3" style="margin-top:2rem"><a class="link-more" href="%(about_u)s">%(about_l)s %(arr)s</a></div>
    </div>
    <div class="media reveal" data-delay="1"><img src="%(i_img)s" alt="" loading="lazy"><span class="frame"></span><span class="caption">%(i_cap)s</span></div>
  </div></div>
</section>

<div class="band-words" aria-hidden="true"><div class="track">%(words)s</div></div>

<section class="bg-tint">
  <div class="container">
    <div class="section-head section-head--split">
      <div><p class="eyebrow">%(s_eyebrow)s</p><h2>%(s_h2)s</h2></div>
      <a class="link-more" href="%(services_u)s">%(all_s)s %(arr)s</a>
    </div>
    <div class="grid grid-3">%(cards)s</div>
  </div>
</section>

<section class="bg-white">
  <div class="container"><div class="split">
    <div>
      <p class="eyebrow reveal">%(ba_eyebrow)s</p>
      <h2 class="reveal">%(ba_h2)s</h2>
      <p class="reveal" data-delay="1" style="margin-top:1.2rem;color:var(--text-soft)">%(ba_p)s</p>
      <div class="reveal" data-delay="2" style="margin-top:2rem"><a class="link-more" href="%(ren_u)s">%(ba_cta)s %(arr)s</a></div>
    </div>
    <div class="reveal" data-delay="1">
      <div class="ba-slider">
        <img src="%(ba_before)s" alt="%(before_l)s">
        <div class="after-wrap"><img src="%(ba_after)s" alt="%(after_l)s"></div>
        <div class="handle"></div>
        <span class="tag before">%(before_l)s</span><span class="tag after">%(after_l)s</span>
      </div>
    </div>
  </div></div>
</section>

<section class="bg-dark on-dark">
  <div class="container">
    <div class="section-head"><p class="eyebrow">%(w_eyebrow)s</p><h2>%(w_h2)s</h2></div>
    <div class="grid grid-2" style="gap:0">%(why)s</div>
    <hr class="rule" style="border-color:rgba(255,255,255,.12);margin:4rem 0">
    <div class="stats">%(stats)s</div>
  </div>
</section>

<section class="bg-tint">
  <div class="container">
    <div class="section-head section-head--split">
      <div><p class="eyebrow">%(p_eyebrow)s</p><h2>%(p_h2)s</h2></div>
      <a class="link-more" href="%(projects_u)s">%(p_cta)s %(arr)s</a>
    </div>
    <div class="project-grid">%(projects)s</div>
  </div>
</section>

<section class="bg-white">
  <div class="container"><div class="split">
    <div>
      <p class="eyebrow reveal">%(t_eyebrow)s</p><h2 class="reveal">%(t_h2)s</h2>
      <div class="testi-wrap reveal" data-delay="1" style="margin-top:2rem">%(testis)s
        <div class="testi-nav"><button data-prev aria-label="Previous">%(prev)s</button><button data-next aria-label="Next">%(next)s</button></div>
      </div>
    </div>
    <div class="reveal" data-delay="2">
      <p class="eyebrow">%(r_eyebrow)s</p><h3 style="margin-bottom:1.4rem">%(r_h2)s</h3>
      <p style="color:var(--text-soft);margin-bottom:1.8rem">%(r_p)s</p>%(regions)s
    </div>
  </div></div>
</section>
""" % {"hero": img("home_hero"), "eyebrow": H["hero"]["eyebrow"], "h1": H["hero"]["h1"],
       "lede": H["hero"]["lede"], "contact": u("contact"), "cta1": H["hero"]["cta1"],
       "cta2": H["hero"]["cta2"], "projects_u": u("projects"), "meta": meta, "arr": IC_ARROW,
       "scroll": S["misc"]["scroll"],
       "i_eyebrow": H["intro"]["eyebrow"], "i_h2": H["intro"]["h2"], "i_p1": H["intro"]["p1"],
       "i_p2": H["intro"]["p2"], "i_img": img("intro_split"), "i_cap": H["intro"]["caption"],
       "about_u": u("about"), "about_l": S["nav"]["about"], "words": words,
       "s_eyebrow": H["services_head"]["eyebrow"], "s_h2": H["services_head"]["h2"],
       "services_u": u("services"), "all_s": S["nav"]["all_services"], "cards": cards,
       "ba_eyebrow": H["ba"]["eyebrow"], "ba_h2": H["ba"]["h2"], "ba_p": H["ba"]["p"],
       "ba_cta": H["ba"]["cta"], "ren_u": u("service:interior-renovation"),
       "ba_before": img("ba_before"), "ba_after": img("ba_after"),
       "before_l": S["misc"]["before"], "after_l": S["misc"]["after"],
       "w_eyebrow": H["why_head"]["eyebrow"], "w_h2": H["why_head"]["h2"], "why": why, "stats": stats,
       "p_eyebrow": H["projects_head"]["eyebrow"], "p_h2": H["projects_head"]["h2"],
       "p_cta": H["projects_head"]["cta"], "projects": projects,
       "t_eyebrow": H["testi_head"]["eyebrow"], "t_h2": H["testi_head"]["h2"], "testis": testis,
       "prev": IC_PREV, "next": IC_ARROW,
       "r_eyebrow": H["regions_head"]["eyebrow"], "r_h2": H["regions_head"]["h2"],
       "r_p": H["regions_head"]["p"], "regions": regions_html(C)}
    html += cta_band(C, rel, H["cta"]["h2"], H["cta"]["p"], H["cta"]["cta1"], H["cta"]["cta2"])
    html += footer(C, rel)
    write(out_path, html)

def build_service(C, sid):
    S = C.SITE
    lang = S["lang"]
    s = C.SERVICES[sid]
    pid = "service:" + sid
    out_path = lang + "/" + page_path(lang, pid) + "index.html"
    rel = rel_prefix(out_path)
    def u(p):
        return rel + lang + "/" + page_path(lang, p)
    body = ""
    for i, (h, p) in enumerate(s["body"]):
        body += """<div class="reveal" data-delay="%d" style="margin-bottom:2.6rem"><h3 style="margin-bottom:.8rem">%s</h3><p style="color:var(--text-soft)">%s</p></div>""" % (i % 3, h, p)
    feats = "".join("""<li class="reveal" data-delay="%d">%s<div><h4>%s</h4><p>%s</p></div></li>"""
                    % (i % 4, IC_TICK, t, d) for i, (t, d) in enumerate(s["features"]))
    related = "".join(service_card(C, rel, r, i) for i, r in enumerate(s["related"]))
    html = head(C, pid, s["title"] + S["meta_suffix"], s["desc"], rel,
                extra_ld=faq_ld(s["faq"]), og_img=img(s["img"]))
    html += header(C, rel, pid)
    html += hero_page(C, rel, s["img"], s["h1"], s["lede"],
                      [(S["nav"]["services"], "services"), (s["name"], None)])
    html += """
<section class="bg-white">
  <div class="container"><div class="split" style="align-items:start">
    <div>%(body)s</div>
    <div><div class="form-shell" style="position:sticky;top:110px">
      <p class="eyebrow">%(f_eyebrow)s</p><ul class="feat-list">%(feats)s</ul>
      <a class="btn btn--solid" style="margin-top:1.8rem;width:100%%;justify-content:center" href="%(contact)s">%(cta)s %(arr)s</a>
    </div></div>
  </div></div>
</section>
<section class="bg-tint">
  <div class="container container--narrow">
    <div class="section-head"><p class="eyebrow">FAQ</p><h2>%(faq_h)s</h2></div>%(faq)s
  </div>
</section>
<section class="bg-white">
  <div class="container">
    <div class="section-head"><p class="eyebrow">%(rel_eyebrow)s</p><h2>%(rel_h)s</h2></div>
    <div class="grid grid-3">%(related)s</div>
  </div>
</section>
""" % {"body": body, "f_eyebrow": FEATURES_LABEL[lang], "feats": feats, "contact": u("contact"),
       "cta": S["nav"]["cta"], "arr": IC_ARROW, "faq_h": FAQ_HEAD[lang], "faq": faq_html(C, s["faq"]),
       "rel_eyebrow": RELATED_EYEBROW[lang], "rel_h": RELATED_HEAD[lang], "related": related}
    html += cta_band(C, rel, CTA_GENERIC_H[lang], CTA_GENERIC_P[lang])
    html += footer(C, rel)
    write(out_path, html)

FEATURES_LABEL = {"en": "What you can expect", "tr": "Sizi neler bekliyor"}
FAQ_HEAD = {"en": "Questions owners ask us", "tr": "Mülk sahiplerinin bize sordukları"}
RELATED_EYEBROW = {"en": "Related Services", "tr": "İlgili Hizmetler"}
RELATED_HEAD = {"en": "You may also need", "tr": "Şunlara da ihtiyacınız olabilir"}
CTA_GENERIC_H = {"en": "Tell us what you're planning.", "tr": "Aklınızdaki projeyi anlatın."}
CTA_GENERIC_P = {"en": "Every project starts with a conversation and a free site visit — no obligation, honest first impressions.",
                 "tr": "Her proje bir sohbetle ve ücretsiz bir keşifle başlar — hiçbir yükümlülük olmadan, dürüst ilk izlenimlerle."}
SERVICES_HUB = {
    "en": {"h1": "Services", "lede": "Eleven disciplines under one roof and one standard — so your project never falls into the gap between companies.",
           "groups": [("Construction", ["luxury-villas", "townhouses", "hotels", "apartment-buildings", "commercial-buildings"]),
                      ("Renovation & Management", ["interior-renovation", "exterior-renovation", "structural-renovation", "fit-outs", "project-management", "turnkey-construction"])],
           "title": "Construction & Renovation Services — Mi World Construction Group",
           "desc": "Villa, hotel, apartment and commercial construction; interior, exterior and structural renovation; fit-outs, project management and turnkey delivery on the Turkish coast."},
    "tr": {"h1": "Hizmetlerimiz", "lede": "Tek çatı ve tek standart altında on bir uzmanlık — projeniz hiçbir zaman firmalar arasındaki boşluğa düşmez.",
           "groups": [("İnşaat", ["luxury-villas", "townhouses", "hotels", "apartment-buildings", "commercial-buildings"]),
                      ("Renovasyon & Yönetim", ["interior-renovation", "exterior-renovation", "structural-renovation", "fit-outs", "project-management", "turnkey-construction"])],
           "title": "İnşaat ve Renovasyon Hizmetleri | Mi World Construction Group",
           "desc": "Villa, otel, apartman ve ticari yapı inşaatı; iç, dış ve yapısal renovasyon; fit-out, proje yönetimi ve anahtar teslim çözümler."},
}

def build_services_hub(C):
    S = C.SITE
    lang = S["lang"]
    hub = SERVICES_HUB[lang]
    out_path = lang + "/" + page_path(lang, "services") + "index.html"
    rel = rel_prefix(out_path)
    html = head(C, "services", hub["title"], hub["desc"], rel, og_img=img("services_hero"))
    html += header(C, rel, "services")
    html += hero_page(C, rel, "services_hero", hub["h1"], hub["lede"], [(S["nav"]["services"], None)])
    for gi, (gname, sids) in enumerate(hub["groups"]):
        cards = "".join(service_card(C, rel, sid, i) for i, sid in enumerate(sids))
        html += """<section class="%s"><div class="container">
        <div class="section-head"><p class="eyebrow">%02d</p><h2>%s</h2></div>
        <div class="grid grid-3">%s</div></div></section>""" % (
            "bg-white" if gi % 2 == 0 else "bg-tint", gi + 1, gname, cards)
    html += cta_band(C, rel, CTA_GENERIC_H[lang], CTA_GENERIC_P[lang])
    html += footer(C, rel)
    write(out_path, html)

def build_projects(C):
    S, P = C.SITE, C.PROJECTS_PAGE
    lang = S["lang"]
    out_path = lang + "/" + page_path(lang, "projects") + "index.html"
    rel = rel_prefix(out_path)
    filters = "".join('<button data-filter="%s"%s>%s</button>' % (k, ' class="active"' if k == "all" else "", v)
                      for k, v in P["filters"])
    tiles = "".join(project_tile(C, rel, p) for p in C.PROJECTS)
    html = head(C, "projects", P["title"] + S["meta_suffix"], P["desc"], rel, og_img=img("proj_villa1"))
    html += header(C, rel, "projects")
    html += hero_page(C, rel, "proj_villa1", P["h1"], P["lede"], [(S["nav"]["projects"], None)])
    html += """<section class="bg-tint"><div class="container">
    <div class="filter-bar">%s</div>
    <div class="project-grid">%s</div>
    <p class="form-note" style="margin-top:2.5rem">%s</p>
    </div></section>""" % (filters, tiles, P["note"])
    html += cta_band(C, rel, P["cta"]["h2"], P["cta"]["p"])
    html += footer(C, rel)
    write(out_path, html)

def build_about(C):
    S, A = C.SITE, C.ABOUT
    lang = S["lang"]
    out_path = lang + "/" + page_path(lang, "about") + "index.html"
    rel = rel_prefix(out_path)
    story = ""
    for i, (h, p) in enumerate(A["story"]):
        story += '<div class="reveal" data-delay="%d" style="margin-bottom:2.4rem"><h3 style="margin-bottom:.7rem">%s</h3><p style="color:var(--text-soft)">%s</p></div>' % (i % 3, h, p)
    values = "".join('<div class="value-item reveal" data-delay="%d"><span class="num">%s</span><h3>%s</h3><p>%s</p></div>'
                     % (i % 4, n, t, d) for i, (n, t, d) in enumerate(A["values"]))
    html = head(C, "about", A["title"], A["desc"], rel, og_img=img("about_hero"))
    html += header(C, rel, "about")
    html += hero_page(C, rel, A["hero_img"], A["h1"], A["lede"], [(S["nav"]["about"], None)])
    html += """
<section class="bg-white"><div class="container"><div class="split" style="align-items:start">
  <div>%(story)s</div>
  <div class="media frame-left reveal" data-delay="1"><img src="%(img)s" alt="" loading="lazy"><span class="frame"></span></div>
</div></div></section>
<section class="bg-dark on-dark"><div class="container">
  <div class="section-head"><p class="eyebrow">%(v_eyebrow)s</p><h2>%(v_h2)s</h2></div>
  <div class="grid grid-2" style="gap:0">%(values)s</div>
</div></section>
<section class="bg-white"><div class="container container--narrow" style="text-align:center">
  <p class="eyebrow" style="justify-content:center">%(t_eyebrow)s</p>
  <h2 class="reveal">%(t_h2)s</h2>
  <p class="lede reveal" data-delay="1" style="margin:1.4rem auto 0">%(t_p)s</p>
</div></section>
""" % {"story": story, "img": img("about_split"), "v_eyebrow": A["values_head"]["eyebrow"],
       "v_h2": A["values_head"]["h2"], "values": values, "t_eyebrow": A["team_head"]["eyebrow"],
       "t_h2": A["team_head"]["h2"], "t_p": A["team_p"]}
    html += cta_band(C, rel, A["cta"]["h2"], A["cta"]["p"])
    html += footer(C, rel)
    write(out_path, html)

def build_process(C):
    S, P = C.SITE, C.PROCESS
    lang = S["lang"]
    out_path = lang + "/" + page_path(lang, "process") + "index.html"
    rel = rel_prefix(out_path)
    steps = ""
    for k, h, p in P["steps"]:
        steps += """<div class="step reveal"><span class="dot"></span><span class="k">%s</span><h3>%s</h3><p>%s</p></div>""" % (k, h, p)
    html = head(C, "process", P["title"] + S["meta_suffix"], P["desc"], rel, og_img=img("process_hero"))
    html += header(C, rel, "process")
    html += hero_page(C, rel, "process_hero", P["h1"], P["lede"], [(S["nav"]["process"], None)])
    html += """<section class="bg-white"><div class="container container--narrow"><div class="timeline">%s</div></div></section>""" % steps
    html += cta_band(C, rel, P["cta"]["h2"], P["cta"]["p"])
    html += footer(C, rel)
    write(out_path, html)

def build_why(C):
    S, W = C.SITE, C.WHY
    lang = S["lang"]
    out_path = lang + "/" + page_path(lang, "why") + "index.html"
    rel = rel_prefix(out_path)
    blocks = ""
    for i, (eyebrow, h, p) in enumerate(W["blocks"]):
        blocks += """<div class="reveal" data-delay="%d"><p class="eyebrow">%s</p><h3 style="margin-bottom:.7rem">%s</h3><p style="color:var(--text-soft)">%s</p></div>""" % (i % 2, eyebrow, h, p)
    promises = "".join('<li class="reveal" data-delay="%d">%s<div><h4>%s</h4><p>%s</p></div></li>'
                       % (i % 4, IC_TICK, t, d) for i, (t, d) in enumerate(W["promises"]))
    html = head(C, "why", W["title"] + S["meta_suffix"], W["desc"], rel, og_img=img("why_band"))
    html += header(C, rel, "why")
    html += hero_page(C, rel, "why_band", W["h1"], W["lede"], [(S["nav"]["why"], None)])
    html += """
<section class="bg-white"><div class="container"><div class="grid grid-2" style="gap:3.5rem">%(blocks)s</div></div></section>
<section class="bg-dark on-dark"><div class="container"><div class="split" style="align-items:start">
  <div><p class="eyebrow">%(p_eyebrow)s</p><h2>%(p_h2)s</h2></div>
  <ul class="feat-list">%(promises)s</ul>
</div></div></section>
""" % {"blocks": blocks, "p_eyebrow": W["promise_head"]["eyebrow"], "p_h2": W["promise_head"]["h2"],
       "promises": promises}
    html += cta_band(C, rel, W["cta"]["h2"], W["cta"]["p"])
    html += footer(C, rel)
    write(out_path, html)

def build_careers(C):
    S, K = C.SITE, C.CAREERS
    lang = S["lang"]
    out_path = lang + "/" + page_path(lang, "careers") + "index.html"
    rel = rel_prefix(out_path)
    jobs = ""
    for t, loc, typ, d in K["jobs"]:
        jobs += """<div class="job reveal"><div><h3>%s</h3><div class="meta"><span>◆ %s</span><span>◆ %s</span></div>
        <p style="font-size:.92rem;color:var(--text-soft);margin-top:.5rem;max-width:46em">%s</p></div>
        <a class="btn btn--ghost" href="mailto:%s?subject=%s">%s</a></div>""" % (
            t, loc, typ, d, S["contact"]["email"], t.replace(" ", "%20"), K["apply_cta"])
    html = head(C, "careers", K["title"] + S["meta_suffix"], K["desc"], rel, og_img=img("careers_img"))
    html += header(C, rel, "careers")
    html += hero_page(C, rel, "careers_img", K["h1"], K["lede"], [(S["nav"]["careers"], None)])
    html += """
<section class="bg-white"><div class="container container--narrow">
  <p class="lede reveal">%(intro)s</p>
  <div class="section-head" style="margin-top:4rem"><p class="eyebrow">%(j_eyebrow)s</p><h2>%(j_h2)s</h2></div>
  %(jobs)s
  <p class="form-note" style="margin-top:2rem">%(note)s</p>
</div></section>
""" % {"intro": K["intro"], "j_eyebrow": K["jobs_head"]["eyebrow"], "j_h2": K["jobs_head"]["h2"],
       "jobs": jobs, "note": K["apply_note"]}
    html += cta_band(C, rel, K["cta"]["h2"], K["cta"]["p"])
    html += footer(C, rel)
    write(out_path, html)

def build_news(C):
    S, N = C.SITE, C.NEWS
    lang = S["lang"]
    out_path = lang + "/" + page_path(lang, "news") + "index.html"
    rel = rel_prefix(out_path)
    cards = ""
    for i, (imgk, date, h, p) in enumerate(N["items"]):
        cards += """<article class="news-card reveal" data-delay="%d"><div class="media"><img src="%s" alt="" loading="lazy"></div>
        <div class="body"><span class="date">%s</span><h3>%s</h3><p>%s</p></div></article>""" % (i % 3, img(imgk), date, h, p)
    html = head(C, "news", N["title"], N["desc"], rel, og_img=img("news1"))
    html += header(C, rel, "news")
    html += hero_page(C, rel, "news2", N["h1"], N["lede"], [(S["nav"]["news"], None)])
    html += """<section class="bg-tint"><div class="container"><div class="grid grid-3">%s</div>
    <p class="form-note" style="margin-top:2.5rem">%s</p></div></section>""" % (cards, N["note"])
    html += cta_band(C, rel, CTA_GENERIC_H[lang], CTA_GENERIC_P[lang])
    html += footer(C, rel)
    write(out_path, html)

def build_contact(C):
    S, K = C.SITE, C.CONTACT
    lang = S["lang"]
    out_path = lang + "/" + page_path(lang, "contact") + "index.html"
    rel = rel_prefix(out_path)
    F = K["form"]
    f = F["fields"]
    def opts(lst):
        return "".join("<option>%s</option>" % o for o in lst)
    def chips(name, lst):
        return '<div class="radio-row">' + "".join(
            '<label class="chip"><input type="radio" name="%s" value="%s"%s><span>%s</span></label>'
            % (name, o, " checked" if i == 0 else "", o) for i, o in enumerate(lst)) + "</div>"
    ld = {"@context": "https://schema.org", "@type": "ContactPage", "name": K["title"]}
    html = head(C, "contact", K["title"], K["desc"], rel, extra_ld=ld)
    html += header(C, rel, "contact")
    html += """
<section class="page-intro"><div class="container">
  %(crumbs)s
  <p class="eyebrow inv">Mi World Construction Group</p>
  <h1>%(h1)s</h1><p class="lede">%(lede)s</p>
</div><div style="padding-bottom:var(--section-pad)"></div></section>

<section class="bg-tint" style="margin-top:0">
<div class="container"><div class="split" style="align-items:start;grid-template-columns:1.6fr 1fr">
  <form id="consultation-form" class="form-shell" action="%(action)s" method="POST" enctype="multipart/form-data" novalidate>
    <div class="form-body">
    <p class="eyebrow">%(sec_you)s</p>
    <div class="form-grid" style="margin-bottom:2.4rem">
      <div class="field"><label>%(name)s <span class="req">*</span></label><input type="text" name="name" required></div>
      <div class="field"><label>%(company)s</label><input type="text" name="company"></div>
      <div class="field"><label>%(email)s <span class="req">*</span></label><input type="email" name="email" required></div>
      <div class="field"><label>%(phone)s <span class="req">*</span></label><input type="tel" name="phone" required></div>
      <fieldset class="field full"><label>%(pref)s</label>%(pref_chips)s</fieldset>
    </div>
    <p class="eyebrow">%(sec_project)s</p>
    <div class="form-grid" style="margin-bottom:2.4rem">
      <fieldset class="field full"><label>%(ptype)s</label>%(ptype_chips)s</fieldset>
      <fieldset class="field full"><label>%(pnature)s</label>%(pnature_chips)s</fieldset>
      <div class="field"><label>%(location)s</label><input type="text" name="location" placeholder="%(location_ph)s"></div>
      <div class="field"><label>%(budget)s</label><select name="budget">%(budget_opts)s</select></div>
      <div class="field"><label>%(timeframe)s</label><select name="timeframe">%(timeframe_opts)s</select></div>
      <div class="field"><label>%(drawings)s</label><select name="drawings">%(drawings_opts)s</select></div>
    </div>
    <p class="eyebrow">%(sec_docs)s</p>
    <div class="form-grid" style="margin-bottom:2.4rem">
      <div class="field"><label class="upload"><input type="file" name="drawings_file" multiple accept=".pdf,.dwg,.jpg,.jpeg,.png">
        <span class="u-title" data-selected="%(selected)s">%(up_dr)s</span><span class="u-hint">%(up_dr_h)s</span></label></div>
      <div class="field"><label class="upload"><input type="file" name="photos_file" multiple accept=".jpg,.jpeg,.png">
        <span class="u-title" data-selected="%(selected)s">%(up_ph)s</span><span class="u-hint">%(up_ph_h)s</span></label></div>
      <div class="field full"><label>%(info)s</label><textarea name="message" placeholder="%(info_ph)s"></textarea></div>
    </div>
    <button class="btn btn--bronze" type="submit" style="width:100%%;justify-content:center">%(submit)s %(arr)s</button>
    <p class="form-note" style="margin-top:1.2rem">%(privacy)s</p>
    </div>
    <div class="form-success"><p class="eyebrow" style="justify-content:center">Mi World</p><h3>%(ok_h)s</h3><p style="color:var(--text-soft)">%(ok_p)s</p></div>
  </form>
  <aside class="contact-aside">
    <div class="form-shell">
      <p class="eyebrow">%(aside_t)s</p>
      <div class="blk"><div class="k">%(email_k)s</div><div class="v"><a href="mailto:%(email_v)s">%(email_v)s</a></div></div>
      <div class="blk"><div class="k">%(phone_k)s</div><div class="v"><a href="tel:+%(tel)s">%(phone_v)s</a></div></div>
      <div class="blk"><div class="k">%(wa_k)s</div><div class="v"><a href="https://wa.me/%(wa)s" target="_blank" rel="noopener">%(wa_v)s</a></div></div>
      <div class="blk"><div class="k">%(addr_k)s</div><div class="v">%(addr)s</div></div>
      <div class="blk"><div class="k">%(hours_k)s</div><div class="v">%(hours)s</div></div>
      <p class="form-note" style="margin-top:1.4rem">%(visit)s</p>
    </div>
  </aside>
</div></div>
</section>
<section class="bg-white" style="padding-bottom:0"><div class="container">
  <div class="section-head section-head--center"><p class="eyebrow">%(map_note)s</p><h2>%(regions_h)s</h2></div>
  <div style="margin-bottom:3rem">%(regions)s</div>
</div>
<iframe class="map-embed" title="Mi World — service area" loading="lazy"
  src="https://www.openstreetmap.org/export/embed.html?bbox=26.5%%2C35.8%%2C33.5%%2C37.8&amp;layer=mapnik"></iframe>
</section>
""" % {"crumbs": crumbs(C, rel, [(S["nav"]["contact"], None)]), "h1": K["h1"], "lede": K["lede"],
       "action": F["action"], "sec_you": F["sections"]["you"], "name": f["name"],
       "company": f["company"], "email": f["email"], "phone": f["phone"], "pref": f["pref"],
       "pref_chips": chips("preferred_contact", f["pref_opts"]),
       "sec_project": F["sections"]["project"], "ptype": f["ptype"],
       "ptype_chips": chips("project_type", f["ptype_opts"]),
       "pnature": f["pnature"], "pnature_chips": chips("project_nature", f["pnature_opts"]),
       "location": f["location"], "location_ph": f["location_ph"], "budget": f["budget"],
       "budget_opts": opts(f["budget_opts"]), "timeframe": f["timeframe"],
       "timeframe_opts": opts(f["timeframe_opts"]), "drawings": f["drawings"],
       "drawings_opts": opts(f["drawings_opts"]), "sec_docs": F["sections"]["documents"],
       "selected": f["selected"], "up_dr": f["upload_drawings"], "up_dr_h": f["upload_drawings_hint"],
       "up_ph": f["upload_photos"], "up_ph_h": f["upload_photos_hint"], "info": f["info"],
       "info_ph": f["info_ph"], "submit": f["submit"], "privacy": f["privacy"], "arr": IC_ARROW,
       "ok_h": F["success_h"], "ok_p": F["success_p"], "aside_t": K["aside"]["title"],
       "email_k": K["aside"]["email_k"], "email_v": S["contact"]["email"],
       "phone_k": K["aside"]["phone_k"], "tel": S["contact"]["phone_href"].lstrip("+"),
       "phone_v": S["contact"]["phone_display"], "wa_k": K["aside"]["wa_k"],
       "wa": S["contact"]["whatsapp"], "wa_v": K["aside"]["wa_v"], "addr_k": K["aside"]["addr_k"],
       "addr": S["contact"]["address"], "hours_k": K["aside"]["hours_k"],
       "hours": S["contact"]["hours"], "visit": K["aside"]["visit"],
       "map_note": K["map_note"], "regions_h": C.HOME["regions_head"]["h2"],
       "regions": regions_html(C)}
    html += footer(C, rel)
    write(out_path, html)

# ----------------------------------------------------------------- root files
def build_root():
    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8"><title>Mi World Construction Group</title>
<meta name="robots" content="noindex">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<script>
(function(){var l="en";try{l=localStorage.getItem("mw-lang")||((navigator.language||"").toLowerCase().indexOf("tr")===0?"tr":"en");}catch(e){}
location.replace(l+"/");})();
</script>
<meta http-equiv="refresh" content="1;url=en/">
</head>
<body><p style="font-family:serif;text-align:center;margin-top:20vh">Mi World Construction Group — <a href="en/">English</a> · <a href="tr/">Türkçe</a></p></body>
</html>"""
    write("index.html", html)
    write("404.html", """<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Page not found — Mi World Construction Group</title>
<link rel="stylesheet" href="/assets/css/main.css"><link rel="icon" href="/assets/img/favicon.svg"></head>
<body style="display:flex;align-items:center;justify-content:center;min-height:100vh;background:#16181a">
<div style="text-align:center;color:#e9e6df"><p style="letter-spacing:.3em;color:#a4834e;font-size:.7rem">404</p>
<h1 style="font-family:'Cormorant Garamond',serif;color:#fff;margin:.6rem 0 1.4rem">This page is still on the drawing board.</h1>
<p><a href="/" style="color:#a4834e;text-decoration:underline">Mi World Construction Group — Home</a></p></div></body></html>""")
    write("robots.txt", "User-agent: *\nAllow: /\nSitemap: %ssitemap.xml\n" % BASE)
    write(".nojekyll", "")
    # favicon
    fav = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#16181a"/><rect x="6" y="6" width="52" height="52" fill="none" stroke="#a4834e" stroke-width="2"/><text x="32" y="42" text-anchor="middle" font-family="Georgia,serif" font-size="24" fill="#f6f3ed">MW</text></svg>"""
    write("assets/img/favicon.svg", fav)

def build_sitemap(all_paths):
    today = datetime.date(2026, 7, 17).isoformat()
    rows = ""
    for pid in all_paths:
        u_en = BASE + "en/" + page_path("en", pid)
        u_tr = BASE + "tr/" + page_path("tr", pid)
        for u, alt_u, alt_l in ((u_en, u_tr, "tr"), (u_tr, u_en, "en")):
            rows += ('<url><loc>%s</loc><lastmod>%s</lastmod>'
                     '<xhtml:link rel="alternate" hreflang="%s" href="%s"/>'
                     '</url>\n' % (u, today, alt_l, alt_u))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n%s</urlset>\n' % rows)

def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, "w", encoding="utf-8") as fh:
        fh.write(content)
    print("  wrote", path)

def main():
    pids = ["home", "about", "services", "projects", "process", "why", "careers", "news", "contact"]
    pids += ["service:" + s for s in content_en.SERVICES_ORDER]
    for C in (content_en, content_tr):
        build_home(C)
        build_about(C)
        build_services_hub(C)
        for s in C.SERVICES_ORDER:
            build_service(C, s)
        build_projects(C)
        build_process(C)
        build_why(C)
        build_careers(C)
        build_news(C)
        build_contact(C)
    build_root()
    build_sitemap(pids)
    print("Done. Base URL:", BASE)

if __name__ == "__main__":
    main()
