#!/usr/bin/env python3
"""Build the site (English and Catalan) from the content kept in the classic-design pages.

Usage:  /usr/bin/python3 tools/build_site.py      (needs bs4)

Sources of truth (edit these, then re-run):
  - classic/cv.html and classic/publications.html -> {,ca/}cv.html and {,ca/}publications.html
  - tools/gen_papers.py (PAPERS, FIGURES)          -> {,ca/}papers/<slug>.html (and classic/papers/, via gen.main())
  - tools/i18n_ca.py                               -> Catalan strings; the build lists any English text it cannot translate
  - index.html and ca/index.html are hand-written; only the blocks between
    <!-- header:start/end -->, <!-- footer:start/end --> and <!-- talks:start/end --> are rewritten here.

URL layout: English at /<page>, Catalan at /ca/<page> (same relative path in both).
Shared files: assets/css/main.css, assets/js/site.js, assets/img/.
"""

import html                      # escaping text for HTML output
import importlib.util            # load tools/gen_papers.py as a module without packaging it
import pathlib                   # path handling
import re                        # small text clean-ups
import sys                       # make i18n_ca importable from this folder
from bs4 import BeautifulSoup, NavigableString   # parse the main site's CV and papers pages

HERE = pathlib.Path(__file__).resolve().parent          # tools/
SITE = HERE.parent                                      # repository root = published site root
CLASSIC = SITE / "classic"                              # classic-design pages: the content source
sys.path.insert(0, str(HERE))                           # so "import i18n_ca" finds the file next to this one
import i18n_ca as CA                                    # Catalan strings

# ---------- load paper data from the main site's generator ----------
_spec = importlib.util.spec_from_file_location("gen_papers", SITE / "tools" / "gen_papers.py")  # point at the file
gen = importlib.util.module_from_spec(_spec)            # create an empty module object
_spec.loader.exec_module(gen)                           # run it (only defines data + functions; main() is guarded)
PAPERS = gen.PAPERS                                     # list of (slug, title, authors, journal, arxiv, doi, inspire, blurb)
FIGURES = gen.FIGURES                                   # slug -> (figure filename, caption)

# ---------- interface strings ----------
EN = {
    "lang": "en", "lang_name": "English",
    "nav_research": "Research", "nav_papers": "Papers", "nav_talks": "Talks",
    "nav_about": "About", "nav_contact": "Contact", "nav_cv": "CV", "menu": "Menu",
    "theme_dark": "Dark", "theme_light": "Light", "theme_title": "Switch colour theme",
    "where_bar": "Universitat d'Alacant · Theoretical astroparticle physics",
    "brand_sub": "Dark matter &amp; neutrinos",
    "get_in_touch": "Get in touch.", "office": "Office",
    "office_addr": "Facultat de Ciències, Universitat d'Alacant, Ctra. de Sant Vicent del Raspeig s/n, 03690 Sant Vicent del Raspeig",
    "updated": "Last updated November 2026",
    "home": "Home", "papers": "Papers", "cv": "CV",
    "what_about": "What it is about", "more_papers": "More papers",
    "all_papers_back": "← All papers", "all_papers_btn": "All papers →",
    "journal_version": "Journal version ↗",
    "papers_title": "Papers", "papers_meta_desc": "Papers by Jorge Terol Calvo on dark matter, axions and neutrinos.",
    "n_papers": "{n} papers", "topics_aria": "Topics",
    "cv_title": "Curriculum vitae", "cv_meta_desc": "Curriculum vitae of Jorge Terol Calvo.",
    "cv_lede": "Postdoctoral researcher in theoretical astroparticle physics at the Universitat d'Alacant. "
               "The papers have <a href=\"publications.html\">their own page</a>.",
    "download_pdf": "Download PDF ↓", "papers_btn": "Papers →", "cv_sections_aria": "CV sections",
    "under_review": "Under review",
    "kind_seminar": "Seminar", "kind_conference": "Conference", "kind_workshop": "Workshop",
}
UI = {"en": EN, "ca": CA.UI}
MISSING = set()                                         # English fragments with no Catalan translation (reported at the end


# ---------- paths ----------
class Ctx:
    """Relative paths for one page. `rel` is the page path inside its language root, e.g. 'papers/x.html'."""
    def __init__(self, lang, rel):
        self.lang, self.rel = lang, rel
        depth = rel.count("/")                                  # 0 for top pages, 1 for papers/*
        self.up = "../" * depth                                 # page -> its language root
        self.root = self.up + ("../" if lang == "ca" else "")   # page -> site root
        self.assets = self.root + "assets/"                     # page -> shared assets (css, js, images, PDF)
        self.t = UI[lang]                                       # interface strings for this language

    def other(self):
        """Path to the same page in the other language."""
        return self.root + ("ca/" if self.lang == "en" else "") + self.rel

    def out(self):
        """Where this page is written on disk."""
        return SITE / ("ca" if self.lang == "ca" else "") / self.rel


# ---------- translation helpers ----------
def tr(text, lang):
    """Translate one text fragment (exact match on normalised whitespace); English is returned unchanged."""
    key = " ".join(text.split())
    if lang == "en" or not key:
        return text
    if key in CA.TEXT:
        lead = text[: len(text) - len(text.lstrip())]                 # keep surrounding spaces of the original node
        trail = text[len(text.rstrip()):]
        return lead + CA.TEXT[key] + trail
    if key not in CA.KEEP and re.search(r"[a-z]{3}", key):            # report real words only, not years/dates
        MISSING.add(key)
    return text


def tr_tree(node, lang):
    """Translate every text node under a BeautifulSoup element in place."""
    if lang == "en":
        return node
    for s in list(node.find_all(string=True)):
        if s.parent.name in ("script", "style"):
            continue
        new = tr(str(s), lang)
        if new != str(s):
            s.replace_with(NavigableString(new))
    return node


def tr_journal(text, lang):
    """Apply substring replacements to journal / status strings."""
    if lang == "ca":
        for a, b in CA.JOURNAL:
            text = text.replace(a, b)
    return text


def tr_authors(text, lang):
    """'A, B and C' -> 'A, B i C' in Catalan."""
    return re.sub(r" and ", " i ", text) if lang == "ca" else text


def tr_when(text, lang):
    """'Jul – Sep 2023' -> 'jul. – set. 2023'; 'Current' -> 'Actualment'."""
    if lang == "en":
        return text
    text = re.sub(r"\b(" + "|".join(CA.MONTHS) + r")\b", lambda m: CA.MONTHS[m.group(1)], text)
    return CA.TEXT.get(text, text)


# ---------- shared chrome ----------
def head(c, title, description):
    """<head> block, with hreflang alternates pointing at the other language."""
    en_href = c.rel if c.lang == "en" else c.other()                    # relative URL of the English page
    ca_href = c.other() if c.lang == "en" else c.rel                    # relative URL of the Catalan page
    en_href = pathlib.PurePosixPath(en_href).name if c.lang == "en" else en_href
    ca_href = pathlib.PurePosixPath(ca_href).name if c.lang == "ca" else ca_href
    return f"""<!doctype html>
<html lang="{c.lang}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width,initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{html.escape(description)}">
  <link rel="alternate" hreflang="en" href="{en_href}">
  <link rel="alternate" hreflang="ca" href="{ca_href}">
  <script>try{{var t=localStorage.getItem('igfae_theme');if(t)document.documentElement.dataset.theme=t}}catch(e){{}}</script>
  <link rel="icon" href="{c.assets}img/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@300;400;500;600;700&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{c.assets}css/main.css">
</head>
<body>
"""


THEME_ICON = ('<svg viewBox="0 0 16 16" aria-hidden="true"><circle cx="8" cy="8" r="6.5" fill="none" '
              'stroke="currentColor" stroke-width="1.5"/><path d="M8 1.5a6.5 6.5 0 0 1 0 13z" fill="currentColor"/></svg>')


def lang_switch(c):
    """'EN · CA' switch: the current language is plain text, the other one links to this page's twin."""
    items = []
    for code in ("en", "ca"):
        if code == c.lang:
            items.append(f'<span class="lang-cur" aria-current="true">{code.upper()}</span>')
        else:
            items.append(f'<a href="{c.other()}" hreflang="{code}" lang="{code}" title="{UI[code]["lang_name"]}">{code.upper()}</a>')
    return '<span class="lang-switch">' + "<span aria-hidden=\"true\">·</span>".join(items) + "</span>"


def header(c, active):
    """Top bar + sticky header. `active` is 'home', 'papers' or 'cv' and marks the current nav item."""
    t = c.t
    cur = lambda key: ' aria-current="page"' if key == active else ''   # aria-current on the active link
    home = f"{c.up}index.html"                                          # home page of this language
    return f"""<!-- header:start -->
  <div class="topbar">
    <div class="wrap">
      <span class="where">{t["where_bar"]}</span>
      <nav>
        <a class="profile" href="https://inspirehep.net/authors/1774081">INSPIRE</a>
        <a class="profile" href="https://arxiv.org/a/terolcalvo_j_1">arXiv</a>
        <a class="profile" href="https://orcid.org/0000-0003-3117-5017">ORCID</a>
        <a class="profile" href="https://github.com/jorgetc16">GitHub</a>
        {lang_switch(c)}
        <button class="theme-btn" type="button" aria-pressed="false" title="{t["theme_title"]}" data-dark="{t["theme_dark"]}" data-light="{t["theme_light"]}">{THEME_ICON}<span class="theme-label">{t["theme_dark"]}</span></button>
      </nav>
    </div>
  </div>

  <header class="header">
    <div class="wrap">
      <a class="brand" href="{home}">Jorge Terol Calvo<span>{t["brand_sub"]}</span></a>
      <button class="menu-btn" aria-expanded="false" aria-controls="mainnav">{t["menu"]}</button>
      <nav class="mainnav" id="mainnav">
        <a href="{home}#research">{t["nav_research"]}</a>
        <a href="{c.up}publications.html"{cur('papers')}>{t["nav_papers"]}</a>
        <a href="{home}#talks">{t["nav_talks"]}</a>
        <a href="{home}#about">{t["nav_about"]}</a>
        <a href="#contact">{t["nav_contact"]}</a>
        <a class="pill pill--blue" href="{c.up}cv.html"{cur('cv')}>{t["nav_cv"]}</a>
      </nav>
    </div>
  </header>
<!-- header:end -->"""


def footer(c):
    """Navy contact footer, identical on every page, plus the shared script."""
    t = c.t
    return f"""<!-- footer:start -->
  <footer class="footer" id="contact">
    <div class="wrap">
      <div class="footer-top">
        <h2 class="big">{t["get_in_touch"]}<br><a href="mailto:jortecal@protonmail.com">jortecal@protonmail.com</a></h2>
        <ul class="footer-links">
          <li><span class="label">INSPIRE</span><a href="https://inspirehep.net/authors/1774081">inspirehep.net/authors/1774081</a></li>
          <li><span class="label">ORCID</span><a href="https://orcid.org/0000-0003-3117-5017">0000-0003-3117-5017</a></li>
          <li><span class="label">arXiv</span><a href="https://arxiv.org/a/terolcalvo_j_1">arxiv.org/a/terolcalvo_j_1</a></li>
          <li><span class="label">GitHub</span><a href="https://github.com/jorgetc16">github.com/jorgetc16</a></li>
          <li><span class="label">{t["office"]}</span><span style="text-align:right">{t["office_addr"]}</span></li>
        </ul>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Jorge Terol Calvo</span>
        <span>{t["updated"]}</span>
      </div>
    </div>
  </footer>
  <script src="{c.assets}js/site.js" defer></script>
<!-- footer:end -->"""


def write_page(c, title, description, active, body):
    """Assemble a full page from the chrome and a body string and write it to disk."""
    path = c.out()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(head(c, title, description) + header(c, active) + "\n\n" + body + "\n\n" + footer(c)
                    + "\n</body>\n</html>\n", encoding="utf-8")


# ---------- helpers ----------
def slugify(text):
    """'Dark matter and the Standard Model' -> 'dark-matter-and-the-standard-model' (used as section ids)."""
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def fix_paths(node, c):
    """Rewrite relative links copied from the classic pages (which live in classic/) so they work from this page."""
    for tag, attr in (("a", "href"), ("img", "src")):                       # links and images
        for el in node.find_all(tag):
            url = el.get(attr, "")
            if not url or re.match(r"^(https?:|mailto:|#)", url):            # absolute / anchor: leave alone
                continue
            if url.startswith("../assets/"):                                 # classic pages reach assets one level up
                el[attr] = c.assets + url[len("../assets/"):]
            else:                                                            # index/cv/publications/papers exist per language
                el[attr] = c.up + url
    return node


def inner(el):
    """Inner HTML of a BeautifulSoup element as a string ('' if missing)."""
    return "" if el is None else "".join(str(x) for x in el.contents).strip()


def year_of(journal):
    """Pull the year out of a journal string like 'JCAP <strong>09</strong> (2026) 084'."""
    m = re.search(r"\((\d{4})\)", journal)
    return m.group(1) if m else ""


def journal_short(journal, lang):
    """Short tag for a journal string: 'Phys. Rev. D', 'JCAP', ... or 'Under review'."""
    text = re.sub(r"<[^>]+>", "", journal)                                   # drop inline tags
    if "review" in text.lower() and "rev." not in text.lower():              # 'Under review as a Letter ...'
        return UI[lang]["under_review"]
    for name in ("Phys. Rev. D", "JCAP", "JHEP", "Rept. Prog. Phys.", "Rep. Prog. Phys."):
        if name in text:
            return "Rep. Prog. Phys." if "Prog" in name else name
    return text.split(" ")[0]


def thumb(slug, c):
    """Path to a paper's figure thumbnail, or '' if it has none."""
    fig = FIGURES.get(slug)
    return f"{c.assets}img/figures/{fig[0]}" if fig else ""


def paper_text(slug, blurb, caption, lang):
    """Summary and caption of a paper in the requested language (falls back to English, and reports it)."""
    if lang == "ca":
        if slug in CA.PAPERS:
            return CA.PAPERS[slug]
        MISSING.add(f"PAPERS[{slug}]")
    return blurb, caption


# ---------- paper pages ----------
def card(p, c, href):
    """A paper card (thumbnail, tag, year, title, authors) used in 'More papers'."""
    slug, title, authors, journal = p[0], p[1], p[2], p[3]
    img = thumb(slug, c)
    pic = f'<div class="card-img"><img src="{img}" alt="" loading="lazy"></div>' if img else ""
    return f"""        <a class="card" href="{href}">
          {pic}
          <div class="card-body">
            <div class="card-meta"><span class="tag">{journal_short(journal, c.lang)}</span>{year_of(journal)}</div>
            <h3>{title}</h3>
            <div class="card-authors">{tr_authors(authors, c.lang)}</div>
          </div>
        </a>"""


def build_papers(lang):
    for i, (slug, title, authors, journal, arxiv, doi, inspire, blurb) in enumerate(PAPERS):
        c = Ctx(lang, f"papers/{slug}.html")
        t = c.t
        fig = FIGURES.get(slug)                                              # (filename, caption) or None
        text, caption = paper_text(slug, blurb, fig[1] if fig else "", lang)
        links = [f'<a class="pill pill--blue" href="https://arxiv.org/abs/{arxiv}">arXiv:{arxiv} ↗</a>']  # main action
        if doi:
            links.append(f'<a class="pill" href="https://doi.org/{doi}">{t["journal_version"]}</a>')
        if inspire:
            links.append(f'<a class="pill" href="https://inspirehep.net/literature/{inspire}">INSPIRE ↗</a>')
        links.append(f'<a class="pill" href="{c.up}publications.html">{t["all_papers_back"]}</a>')
        figure = (f"""      <figure class="figure">
        <div class="figure-img"><img src="{thumb(slug, c)}" alt="{gen.plain(caption)}"></div>
        <figcaption>{caption}</figcaption>
      </figure>""" if fig else "")
        others = [PAPERS[(i + k) % len(PAPERS)] for k in (1, 2, 3)]          # next three papers, wrapping around
        cards = "\n".join(card(p, c, f"{p[0]}.html") for p in others)        # sibling pages: same folder
        body = f"""  <div class="page-head">
    <div class="wrap">
      <div class="crumbs label"><a href="{c.up}index.html">{t["home"]}</a> / <a href="{c.up}publications.html">{t["papers"]}</a> / <span>{year_of(journal) or "2026"}</span></div>
      <h1 class="long">{title}</h1>
      <div class="paper-meta">
        <span>{tr_authors(authors, lang)}</span>
        <span><span class="tag">{journal_short(journal, lang)}</span>&nbsp; {tr_journal(journal, lang)}</span>
      </div>
      <div class="pills">{"".join(links)}</div>
    </div>
  </div>

  <section>
    <div class="wrap paper-body">
      <div>
        <span class="label">{t["what_about"]}</span>
        <p class="abstract">{text}</p>
      </div>
{figure}
    </div>
  </section>

  <section class="more">
    <div class="wrap">
      <div class="sec-head">
        <h2>{t["more_papers"]}</h2>
        <a class="pill" href="{c.up}publications.html">{t["all_papers_btn"]}</a>
      </div>
      <div class="cards cards--3">
{cards}
      </div>
    </div>
  </section>"""
        write_page(c, f"{gen.plain(title)} — Jorge Terol Calvo", gen.plain(text)[:155], "papers", body)
    print(f"[{lang}] wrote {len(PAPERS)} paper pages")


# ---------- papers list ----------
def build_publications(lang):
    c = Ctx(lang, "publications.html")
    t = c.t
    soup = BeautifulSoup((CLASSIC / "publications.html").read_text(encoding="utf-8"), "html.parser")
    main = fix_paths(soup.find("main"), c)                                   # paths fixed once
    intro = tr_tree(main.select_one("section.intro p"), lang)                # intro paragraph, translated
    sections, jump = [], []
    for sec in main.find_all("section"):
        h2 = sec.find("h2")
        if not h2:                                                           # skip the intro section
            continue
        sid = slugify(h2.get_text())                                         # anchor id (English, same in both languages)
        name = tr(h2.get_text(), lang)
        items = sec.select("ul.pubs > li")
        jump.append(f'<a class="pill" href="#{sid}">{name} <span class="count">{len(items)}</span></a>')
        rows = []
        for li in items:
            a = li.select_one("a.pub-title")                                 # title link -> paper page
            slug = pathlib.Path(a["href"]).stem
            meta = li.select_one(".pub-meta").get_text(" ", strip=True)      # "authors — journal, arXiv:..."
            authors, _, journal = meta.partition(" — ")
            tag = li.select_one(".pub-head .tag")                            # e.g. 'under review'
            tags = f'<span class="tag tag--solid">{tr(tag.get_text(), lang)}</span>' if tag else ""
            img = thumb(slug, c)
            pic = f'<div class="pub-thumb"><img src="{img}" alt="" loading="lazy"></div>' if img else '<div class="pub-thumb"></div>'
            note = tr(li.select_one(".pub-note").get_text(" ", strip=True), lang)
            rows.append(f"""        <li><a class="pub" href="{a["href"]}">
          {pic}
          <div>
            <div class="pub-meta"><strong>{li.select_one(".pub-year").get_text()}</strong>{tags}<span>{html.escape(tr_journal(journal, lang))}</span></div>
            <h3>{inner(a)}</h3>
            <p class="pub-authors">{html.escape(tr_authors(authors, lang))}</p>
            <p class="pub-note">{note}</p>
          </div>
          <span class="pub-arrow" aria-hidden="true">→</span>
        </a></li>""")
        sections.append(f"""  <section id="{sid}">
    <div class="wrap">
      <div class="sec-head">
        <h2>{name}</h2>
        <span class="label count">{t["n_papers"].format(n=len(items))}</span>
      </div>
      <ul class="pubs">
{chr(10).join(rows)}
      </ul>
    </div>
  </section>""")
    body = f"""  <div class="page-head">
    <div class="wrap">
      <div class="crumbs label"><a href="index.html">{t["home"]}</a> / <span>{t["papers"]}</span></div>
      <h1>{t["papers_title"]}</h1>
      <p class="lede">{inner(intro)}</p>
    </div>
  </div>
  <nav class="jump" aria-label="{t["topics_aria"]}"><div class="wrap">{"".join(jump)}</div></nav>

{chr(10).join(sections)}"""
    write_page(c, f"{t['papers_title']} — Jorge Terol Calvo", t["papers_meta_desc"], "papers", body)
    print(f"[{lang}] wrote publications.html")


# ---------- CV ----------
CV_IDS = {                                                                   # short anchor ids + English jump-bar labels
    "Positions": ("positions", "Positions"), "Education": ("education", "Education"),
    "Research visits": ("visits", "Visits"), "Invited seminars": ("seminars", "Seminars"),
    "Conference talks": ("talks", "Talks"), "Grants and awards": ("grants", "Grants"),
    "Teaching and supervision": ("teaching", "Teaching"), "Service and outreach": ("service", "Service"),
    "Tools and languages": ("tools", "Tools"),
}


def build_cv(lang):
    c = Ctx(lang, "cv.html")
    t = c.t
    soup = BeautifulSoup((CLASSIC / "cv.html").read_text(encoding="utf-8"), "html.parser")
    main = fix_paths(soup.find("main"), c)                                   # fix every relative path once
    pdf = main.select_one('section.intro a[href$=".pdf"]')["href"]          # PDF CV link
    blocks, jump, n = [], [], 0
    for sec in main.find_all("section"):
        h2 = sec.find("h2")
        if not h2:                                                           # intro section handled in the page head
            continue
        n += 1
        name_en = h2.get_text(strip=True)
        sid, short = CV_IDS.get(name_en, (slugify(name_en), name_en))
        if lang == "ca":
            short = CA.CV_SHORT.get(name_en, short)
        jump.append(f'<a class="pill" href="#{sid}">{short}</a>')
        ul = sec.find("ul", class_="rows")
        note_before = ul.find_previous_sibling("p") if ul else None          # "Linked entries go to ..." hint
        note_after = ul.find_next_sibling("p") if ul else None               # e.g. the posters sentence
        side = f"<p>{tr(note_before.get_text(' ', strip=True), lang)}</p>" if note_before else ""
        if ul:
            logos = "with-logos" in ul.get("class", [])
            rows = []
            for li in ul.find_all("li", recursive=False):
                when = tr_when(li.select_one(".when").get_text(strip=True), lang)
                logo = li.select_one(".logo")
                what = tr_tree(li.select_one(".what"), lang)
                where, detail = what.select_one(".where"), what.select_one(".detail")
                for sub in (where, detail):                                  # detach so only the title text remains
                    if sub: sub.extract()
                title = inner(what)
                extra = (f'<span class="where">{inner(where)}</span>' if where else "") + \
                        (f'<span class="detail">{inner(detail)}</span>' if detail else "")
                logo_html = f'<span class="logo">{inner(logo)}</span>' if logos else ""
                rows.append(f'        <li><span class="when">{when}</span>{logo_html}<span class="what">{title}{extra}</span></li>')
            content = f'      <ul class="rows{" with-logos" if logos else ""}">\n' + "\n".join(rows) + "\n      </ul>"
            if note_after:
                content += f'\n      <p class="cv-note">{inner(tr_tree(note_after, lang))}</p>'
        else:                                                                # prose section (tools and languages)
            content = '      <div class="prose">' + "".join(str(tr_tree(p, lang)) for p in sec.find_all("p")) + "</div>"
        blocks.append(f"""  <div class="cv-sec" id="{sid}">
    <header><span class="label">{n:02d}</span><h2>{tr(name_en, lang)}</h2>{side}</header>
    <div>
{content}
    </div>
  </div>""")
    body = f"""  <div class="page-head">
    <div class="wrap">
      <div class="crumbs label"><a href="index.html">{t["home"]}</a> / <span>{t["cv"]}</span></div>
      <h1>{t["cv_title"]}</h1>
      <p class="lede">{t["cv_lede"]}</p>
      <div class="pills"><a class="pill pill--blue" href="{pdf}">{t["download_pdf"]}</a><a class="pill" href="publications.html">{t["papers_btn"]}</a></div>
    </div>
  </div>
  <nav class="jump" aria-label="{t["cv_sections_aria"]}"><div class="wrap">{"".join(jump)}</div></nav>

  <div class="wrap">
{chr(10).join(blocks)}
  </div>"""
    write_page(c, f"{t['cv_title']} — Jorge Terol Calvo", t["cv_meta_desc"], "cv", body)
    print(f"[{lang}] wrote cv.html")


# ---------- home page: latest talks, taken from the CV ----------
MONTHS = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}  # 'Feb' -> 2


def home_talks(c, n=6):
    """The n most recent seminars + conference talks from classic/cv.html, as rows for the home agenda list."""
    t = c.t
    soup = BeautifulSoup((CLASSIC / "cv.html").read_text(encoding="utf-8"), "html.parser")
    fix_paths(soup, c)                                                       # same path rules as the CV page
    talks = []
    for sec in soup.find_all("section"):
        h2 = sec.find("h2")
        name = h2.get_text(strip=True) if h2 else ""
        if name not in ("Invited seminars", "Conference talks"):             # only the two talk lists
            continue
        for li in sec.select("ul.rows > li"):
            month, year = li.select_one(".when").get_text(strip=True).split()  # 'Feb 2026'
            what = li.select_one(".what")
            where = what.select_one(".where").extract()                      # venue (may contain the event link)
            venue_en = re.sub(r"\s+", " ", where.get_text()).strip()         # English venue, used to pick the tag
            venue = re.sub(r"\s+", " ", tr_tree(where, c.lang).get_text()).strip()  # displayed venue
            link = where.find("a")                                           # event / contribution page, if any
            kind = "kind_seminar" if name == "Invited seminars" else ("kind_workshop" if "Workshop" in venue_en else "kind_conference")
            talks.append(((int(year), MONTHS[month]), tr_when(month, c.lang), year, t[kind], inner(what), venue,
                          link["href"] if link else ""))
    talks.sort(key=lambda x: x[0], reverse=True)                             # newest first across both lists
    rows = []
    for _, month, year, kind, title, venue, href in talks[:n]:
        title_html = f'<a href="{href}">{title} ↗</a>' if href else title    # link the title when an event page exists
        rows.append(f'        <li><span class="talk-date">{month}<small>{year}</small></span>'
                    f'<span class="tag-cell"><span class="tag">{kind}</span></span>'
                    f'<span class="talk-title">{title_html}</span><span class="talk-where">{html.escape(venue)}</span></li>')
    return '<!-- talks:start -->\n      <ul class="talks">\n' + "\n".join(rows) + "\n      </ul>\n<!-- talks:end -->"


# ---------- home pages: refresh shared chrome + talks ----------
def refresh_index(lang):
    c = Ctx(lang, "index.html")
    path = c.out()
    text = path.read_text(encoding="utf-8")
    text = re.sub(r"<!-- header:start -->.*?<!-- header:end -->", lambda m: header(c, "home"), text, flags=re.S)
    text = re.sub(r"<!-- footer:start -->.*?<!-- footer:end -->", lambda m: footer(c), text, flags=re.S)
    text = re.sub(r"<!-- talks:start -->.*?<!-- talks:end -->", lambda m: home_talks(c), text, flags=re.S)
    path.write_text(text, encoding="utf-8")
    print(f"[{lang}] refreshed index.html chrome + talks")


if __name__ == "__main__":
    gen.main()                                                               # classic/papers/*.html from the same data
    for lang in ("en", "ca"):
        build_papers(lang)
        build_publications(lang)
        build_cv(lang)
        refresh_index(lang)
    if MISSING:                                                              # tell the editor what still needs Catalan
        print("\nUntranslated fragments (add to i18n_ca.TEXT, or to KEEP if they should stay in English):")
        for m in sorted(MISSING):
            print("  -", m)
