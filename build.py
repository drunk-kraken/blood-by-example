#!/usr/bin/env python3
"""Build the static "Blood by Example" site. Usage: python3 build.py [OUT_DIR]
Reads content/examples/*.md and content/tutorials/*.md, writes plain HTML."""
import html, os, re, shutil, sys, glob, datetime
import urllib.parse

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "_site")
SITE = "https://drunk-kraken.github.io/blood-by-example"
BASE = "/blood-by-example/"
LITE = "https://whop.com/checkout/plan_YLwKF7F8r0CVO?utm_source=harbor&utm_medium=article&utm_campaign=blood-ene"
BUNDLE = "https://whop.com/checkout/ch_rWDsFRbvG47HJlD/"
AWESOME = "https://github.com/drunk-kraken/awesome-blood"
BLOOD = "https://github.com/anomalyco/blood"

def esc(s):
    return html.escape(s, quote=False)

def inline(text, linkmap=None):
    codes = []
    def stash(m):
        codes.append(m.group(2))
        return "\x00%d\x00" % (len(codes) - 1)
    text = re.sub(r"(`+)(.+?)\1", stash, text)
    text = esc(text)
    def link(m):
        label, url = m.group(1), m.group(2)
        if linkmap and url in linkmap:
            url = linkmap[url]
        url = html.unescape(url.replace("SITE_URL", SITE))
        return '<a href="%s">%s</a>' % (html.escape(url, quote=True), label)
    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = text.replace("SITE_URL", SITE)
    def restore(m):
        return "<code>%s</code>" % esc(codes[int(m.group(1))])
    return re.sub(r"\x00(\d+)\x00", restore, text)

KEYWORDS = set("""fn pub let const if else for in while loop match return break continue struct enum trait impl
needs fails fail try catch provide namespace test assert use import and or not is as true false
interface extends type export default class function var new typeof async await throw switch case
def lambda None True False mut where self Self""".split())

def highlight(code, lang):
    if lang not in ("blood", "rust", "sh", "bash", "ts", "js", "json", "toml", "py", "python"):
        return esc(code)
    out = []
    i, n = 0, len(code)
    hash_comment = lang in ("sh", "bash", "toml", "py", "python")
    while i < n:
        c = code[i]
        if code.startswith("//", i) or (hash_comment and c == "#"):
            j = code.find("\n", i)
            j = n if j < 0 else j
            out.append('<span class="c">%s</span>' % esc(code[i:j])); i = j; continue
        if c in "\"'`":
            j = i + 1
            while j < n and code[j] != c:
                if code[j] == "\\": j += 1
                if j < n and code[j] == "\n" and c != "`": break
                j += 1
            j = min(j + 1, n)
            out.append('<span class="s">%s</span>' % esc(code[i:j])); i = j; continue
        m = re.match(r"[A-Za-z_][A-Za-z0-9_]*", code[i:])
        if m:
            w = m.group(0)
            if w in KEYWORDS:
                out.append('<span class="k">%s</span>' % w)
            elif code[i + len(w):i + len(w) + 1] == "(":
                out.append('<span class="f">%s</span>' % w)
            elif w[0].isupper():
                out.append('<span class="t">%s</span>' % w)
            else:
                out.append(w)
            i += len(w); continue
        m = re.match(r"\d[\d_.]*", code[i:])
        if m and (i == 0 or not code[i-1].isalnum()):
            out.append('<span class="n">%s</span>' % m.group(0)); i += len(m.group(0)); continue
        if c == "@":
            m = re.match(r"@[A-Za-z_][\w.]*", code[i:])
            if m:
                out.append('<span class="a">%s</span>' % m.group(0)); i += len(m.group(0)); continue
        out.append(esc(c)); i += 1
    return "".join(out)

def slugify(s):
    s = re.sub(r"<[^>]+>", "", s)
    s = html.unescape(s).lower()
    s = re.sub(r"[^\w\s-]", "", s)
    return re.sub(r"[\s_]+", "-", s.strip()) or "section"

def split_row(line):
    line = line.strip()
    if line.startswith("|"): line = line[1:]
    if line.endswith("|") and not line.endswith("\\|"): line = line[:-1]
    cells, cur, incode, i = [], "", False, 0
    while i < len(line):
        ch = line[i]
        if ch == "\\" and i + 1 < len(line) and line[i+1] == "|":
            cur += "|"; i += 2; continue
        if ch == "`": incode = not incode
        if ch == "|" and not incode:
            cells.append(cur.strip()); cur = ""
        else:
            cur += ch
        i += 1
    cells.append(cur.strip())
    return cells

FENCE = re.compile(r"^\s*(```|~~~)\s*([\w+-]*)\s*$")

def md_to_html(src, linkmap=None):
    lines = src.replace("\r\n", "\n").split("\n")
    out, i, n = [], 0, len(lines)
    used = {}
    while i < n:
        line = lines[i]
        m = FENCE.match(line)
        if m:
            fence, lang = m.group(1), m.group(2).lower()
            i += 1
            buf = []
            while i < n and not re.match(r"^\s*" + fence + r"\s*$", lines[i]):
                buf.append(lines[i]); i += 1
            i += 1
            cls = ' class="language-%s"' % lang if lang else ""
            label = '<span class="lang">%s</span>' % esc(lang) if lang else ""
            out.append('<div class="code">%s<pre><code%s>%s</code></pre></div>' % (label, cls, highlight("\n".join(buf), lang)))
            continue
        if not line.strip():
            i += 1; continue
        m = re.match(r"^(#{1,6})\s+(.*?)\s*#*\s*$", line)
        if m:
            lvl = len(m.group(1))
            txt = inline(m.group(2), linkmap)
            if lvl > 1:
                sid = slugify(txt)
                if sid in used:
                    used[sid] += 1; sid = "%s-%d" % (sid, used[sid])
                else:
                    used[sid] = 0
                out.append('<h%d id="%s">%s</h%d>' % (lvl, sid, txt, lvl))
            else:
                out.append("<h%d>%s</h%d>" % (lvl, txt, lvl))
            i += 1; continue
        if re.match(r"^\s*(-{3,}|\*{3,}|_{3,})\s*$", line):
            out.append("<hr>"); i += 1; continue
        if line.lstrip().startswith("|") and i + 1 < n and re.match(r"^\s*\|?\s*:?-{2,}", lines[i+1]):
            head = split_row(line)
            i += 2
            rows = []
            while i < n and lines[i].lstrip().startswith("|"):
                rows.append(split_row(lines[i])); i += 1
            t = ['<div class="table"><table><thead><tr>']
            t += ["<th>%s</th>" % inline(c, linkmap) for c in head]
            t.append("</tr></thead><tbody>")
            for r in rows:
                t.append("<tr>" + "".join("<td>%s</td>" % inline(c, linkmap) for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t)); continue
        m = re.match(r"^\s*([-*+]|\d+\.)\s+", line)
        if m:
            ordered = m.group(1)[0].isdigit()
            items = []
            while i < n:
                mm = re.match(r"^\s*([-*+]|\d+\.)\s+(.*)$", lines[i])
                if not mm or mm.group(1)[0].isdigit() != ordered:
                    break
                item = mm.group(2)
                i += 1
                while i < n and lines[i].startswith("  ") and lines[i].strip() and not re.match(r"^\s*([-*+]|\d+\.)\s+", lines[i]):
                    item += " " + lines[i].strip(); i += 1
                items.append("<li>%s</li>" % inline(item, linkmap))
            tag = "ol" if ordered else "ul"
            out.append("<%s>%s</%s>" % (tag, "".join(items), tag)); continue
        if line.startswith(">"):
            buf = []
            while i < n and lines[i].startswith(">"):
                buf.append(lines[i][1:].strip()); i += 1
            out.append("<blockquote><p>%s</p></blockquote>" % inline(" ".join(buf), linkmap)); continue
        buf = []
        while i < n and lines[i].strip() and not FENCE.match(lines[i]) and not re.match(r"^(#{1,6})\s", lines[i]) \
                and not re.match(r"^\s*(-{3,}|\*{3,})\s*$", lines[i]) and not lines[i].lstrip().startswith("|") \
                and not re.match(r"^\s*([-*+]|\d+\.)\s+", lines[i]):
            buf.append(lines[i].strip()); i += 1
        out.append("<p>%s</p>" % "<br>\n".join(inline(b, linkmap) for b in buf))
    return "\n".join(out)

def parse_front(text):
    meta = {}
    text = text.replace("\r\n", "\n")
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end > 0:
            for l in text[4:end].split("\n"):
                if ":" in l:
                    k, v = l.split(":", 1)
                    v = v.strip()
                    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
                        v = v[1:-1]
                    meta[k.strip()] = v
            text = text[end + 4:]
    return meta, text.lstrip("\n")

def first_paragraph(body):
    for block in re.split(r"\n\s*\n", body):
        b = block.strip()
        if b and not b.startswith(("#", "```", "~~~", "|", "-", "*")):
            b = re.sub(r"`([^`]*)`", r"\1", b)
            b = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", b)
            b = b.replace("**", "").replace("*", "")
            return " ".join(b.split())
    return ""

def clip(s, limit=158):
    if len(s) <= limit: return s
    cut = s[:limit].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "\u2026"

examples = []
linkmap = {}
for path in sorted(glob.glob(os.path.join(ROOT, "content", "examples", "[0-9]*.md"))):
    meta, body = parse_front(open(path, encoding="utf-8").read())
    slug = meta["slug"]
    fname = os.path.basename(path)
    linkmap[fname] = BASE + slug + "/"
    linkmap["./" + fname] = BASE + slug + "/"
    body = re.sub(r"\n---\n+\*\*Keep going\.\*\*.*\Z", "\n", body, flags=re.S)
    examples.append(dict(meta=meta, body=body, slug=slug, title=meta["title"],
                         url=BASE + slug + "/", desc=clip(first_paragraph(body)), kind="example"))

tutorials = []
for path in sorted(glob.glob(os.path.join(ROOT, "content", "tutorials", "[0-9]*.md"))):
    meta, body = parse_front(open(path, encoding="utf-8").read())
    slug = re.sub(r"^\d+-", "", os.path.basename(path)[:-3])
    title = meta.get("title", slug)
    tutorials.append(dict(meta=meta, body=body, slug=slug, title=title,
                          url=BASE + "tutorials/" + slug + "/",
                          desc=clip(meta.get("description") or first_paragraph(body)), kind="tutorial"))

idx_meta, idx_body = parse_front(open(os.path.join(ROOT, "content", "examples", "index.md"), encoding="utf-8").read())
idx_body = re.sub(r"\n---\n+\*\*Keep going\.\*\*.*\Z", "\n", idx_body, flags=re.S)

def page(title, desc, canonical_path, body, extra_head=""):
    canon = SITE + canonical_path
    full_title = title if "Blood by Example" in title else title + " \u00b7 Blood by Example (unofficial)"
    return """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<link rel="canonical" href="%(canon)s">
<meta property="og:type" content="article">
<meta property="og:title" content="%(title)s">
<meta property="og:description" content="%(desc)s">
<meta property="og:url" content="%(canon)s">
<meta property="og:site_name" content="Blood by Example (unofficial)">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#F5F6F6">
<link rel="icon" href="%(base)sassets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="%(base)sassets/style.css">
%(extra)s</head>
<body>
<header class="site"><div class="wrap">
<a class="brand" href="%(base)s">Blood by Example <span>(unofficial)</span></a>
<nav><a href="%(base)s">Examples</a> <a href="%(base)stutorials/">Tutorials</a> <a href="%(awesome)s">GitHub</a></nav>
</div></header>
<main class="wrap">
%(body)s
</main>
<footer class="site"><div class="wrap">
<p>Unofficial. Not affiliated with Anomaly or the Blood team. By The Drunk Kraken.</p>
<p class="small">Blood is MIT-licensed by its authors: <a href="%(blood)s">anomalyco/blood</a>. Targets Blood v0.0.26 (pre-alpha).</p>
</div></footer>
<script src="/blood-by-example/assets/measure.js" defer></script>
</body>
</html>
""" % dict(title=html.escape(full_title), desc=html.escape(desc, quote=True), canon=canon, base=BASE,
           awesome=AWESOME, blood=BLOOD, body=body, extra=extra_head)

CTA = """<aside class="cta">
<p class="cta-title">Keep going</p>
<p>Get the free <a href="%(lite)s">Blood AGENTS.md Lite</a>, a short rules file that stops AI coding agents from writing Rust-flavored Blood. Want the full set? The <a href="%(bundle)s">Blood Everything Bundle</a> has every unofficial Blood pack.</p>
<p class="cta-links"><a class="btn" href="%(lite)s">Free AGENTS.md Lite</a> <a class="btn alt" href="%(bundle)s">Everything Bundle</a></p>
<p class="small">More free material: <a href="%(awesome)s">awesome-blood on GitHub</a>.</p>
</aside>""" % dict(lite=LITE, bundle=BUNDLE, awesome=AWESOME)

def prevnext(seq, i, home_label, home_url):
    prev = seq[i-1] if i > 0 else None
    nxt = seq[i+1] if i < len(seq) - 1 else None
    left = '<a rel="prev" href="%s">\u2190 %s</a>' % (prev["url"], esc(prev["title"])) if prev else '<a rel="prev" href="%s">\u2190 %s</a>' % (home_url, home_label)
    right = '<a rel="next" href="%s">%s \u2192</a>' % (nxt["url"], esc(nxt["title"])) if nxt else '<a rel="next" href="%s">%s \u2192</a>' % (home_url, home_label)
    return '<nav class="prevnext" aria-label="Previous and next">%s%s</nav>' % (left, right)


def measurement_store_links(text, is_html=True):
    """Add documented Whop attribution while preserving each product destination."""
    pattern = r"""https?://(?:whop\.com|(?:[a-z0-9-]+\.)?gumroad\.com)(?:/[^\s<>"'\)\]\\]*)?"""
    def change(m):
        raw=m.group(0)
        url=html.unescape(raw) if is_html else raw
        u=urllib.parse.urlsplit(url)
        host=u.netloc.lower()
        path=u.path
        bundle=(host=="whop.com" and path.rstrip("/") in (
            "/checkout/plan_gHnxlBqbMUIr8",
            "/blueprint-kits/blood-everything-bundle-unofficial-by-the-drunk-kraken",
            "/checkout/ch_rWDsFRbvG47HJlD"))
        if bundle:
            return "https://whop.com/checkout/ch_rWDsFRbvG47HJlD/"
        query=[(k,v) for k,v in urllib.parse.parse_qsl(u.query,keep_blank_values=True)
               if k not in ("utm_source","utm_medium","utm_campaign","ref")]
        query=[("utm_source","harbor"),("utm_medium","article"),("utm_campaign","blood-ene")]+query
        out=urllib.parse.urlunsplit((u.scheme,u.netloc,path,urllib.parse.urlencode(query),u.fragment))
        return html.escape(out,quote=False) if is_html else out
    return re.sub(pattern,change,text)

def write(rel, content):
    p = os.path.join(OUT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if rel.endswith(".html"):
        content = measurement_store_links(content)
    open(p, "w", encoding="utf-8").write(content)

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
shutil.copytree(os.path.join(ROOT, "assets"), os.path.join(OUT, "assets"))
open(os.path.join(OUT, ".nojekyll"), "w").close()

urls = []

# The index table's "Target query" column is internal SEO planning; show readers only the pages.
idx_lines, fence = [], False
for l in idx_body.split("\n"):
    if l.lstrip().startswith(("```", "~~~")): fence = not fence
    if not fence and l.lstrip().startswith("|") and "Target query" in l:
        l = "| Page |"
    elif not fence and l.lstrip().startswith("|") and re.match(r"^\s*\|[-| :]+\|\s*$", l) and l.count("|") == 3:
        l = "|---|"
    elif not fence and l.lstrip().startswith("|") and l.count("|") == 3:
        l = "|".join(l.split("|")[:2]) + "|"
    idx_lines.append(l)
idx_body = "\n".join(idx_lines)
home_body = md_to_html(idx_body, linkmap)
tut_list = "\n".join('<li><a href="%s">%s</a></li>' % (t["url"], esc(t["title"])) for t in tutorials)
home_body += '\n<h2 id="tutorials">Tutorials</h2>\n<ul class="tutlist">%s</ul>\n<p><a href="%stutorials/">All tutorials \u2192</a></p>\n' % (tut_list, BASE)
home_body += CTA
home_desc = "Tested Blood v0.0.26 examples for everyday tasks: strings, lists, files, JSON, CSV, regex, errors, HTTP and more. Unofficial, by The Drunk Kraken."
write("index.html", page("Blood by Example (unofficial): tested Blood code examples", home_desc, "/", home_body))
urls.append("/")

for i, e in enumerate(examples):
    body = md_to_html(e["body"], linkmap)
    body += CTA
    body += prevnext(examples, i, "All examples", BASE)
    body = '<p class="crumb"><a href="%s">Blood by Example</a> / Example %d of %d</p>\n' % (BASE, i + 1, len(examples)) + body
    write(os.path.join(e["slug"], "index.html"), page(e["title"], e["desc"], "/" + e["slug"] + "/", body))
    urls.append("/" + e["slug"] + "/")

ti = ['<h1>Blood tutorials (unofficial)</h1>',
      '<p>Longer, step-by-step Blood tutorials. Every Blood code sample was compiled and tested on Blood v0.0.26.</p>',
      '<ul class="tutlist big">']
for t in tutorials:
    ti.append('<li><a href="%s">%s</a><p>%s</p></li>' % (t["url"], esc(t["title"]), esc(t["desc"])))
ti.append("</ul>")
ti.append('<h2 id="examples">Short examples</h2><p>Looking for a single task? See the <a href="%s">%d tested examples</a>.</p>' % (BASE, len(examples)))
ti.append(CTA)
write("tutorials/index.html", page("Blood tutorials (unofficial)", "Step-by-step unofficial Blood tutorials: your first hour with Blood, building a CLI, Blood vs Rust, a JSON HTTP API, and using AI coding agents with Blood.", "/tutorials/", "\n".join(ti)))
urls.append("/tutorials/")

for i, t in enumerate(tutorials):
    body = md_to_html(t["body"], linkmap)
    body += CTA
    body += prevnext(tutorials, i, "All tutorials", BASE + "tutorials/")
    body = '<p class="crumb"><a href="%s">Blood by Example</a> / <a href="%stutorials/">Tutorials</a></p>\n' % (BASE, BASE) + body
    write(os.path.join("tutorials", t["slug"], "index.html"), page(t["title"], t["desc"], "/tutorials/" + t["slug"] + "/", body))
    urls.append("/tutorials/" + t["slug"] + "/")

nf = '<h1>Page not found</h1><p>That page drifted off. Try the <a href="%s">list of examples</a> or the <a href="%stutorials/">tutorials</a>.</p>' % (BASE, BASE)
write("404.html", page("Page not found \u00b7 Blood by Example (unofficial)", "Page not found.", "/404.html", nf, extra_head='<meta name="robots" content="noindex">\n'))

today = datetime.date.today().isoformat()
sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for u in urls:
    sm.append("  <url><loc>%s%s</loc><lastmod>%s</lastmod></url>" % (SITE, u, today))
sm.append("</urlset>")
write("sitemap.xml", "\n".join(sm) + "\n")
write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE)

print("built %d pages (+404) -> %s" % (len(urls), OUT))
