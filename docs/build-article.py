#!/usr/bin/env python3
"""Build article preview (self-contained) + local site page from article-draft.md.

Local only: writes docs/article-preview.html, the deploy-pnl site page, and
JPG assets under deploy-pnl/assets/approaching-front-end/. Deploys nothing.
Figure syntax in the draft: ![caption](key) or ![caption](key1+key2).
[[EXPLORE-GALLERY]] renders the interactive gallery if
examples/explore-gallery/index.html exists, else a clearly marked placeholder
(static pairs in the article are the no-JS/print fallback either way).
"""
import base64, html, io, re, sys
from pathlib import Path
from PIL import Image

REPO = Path(__file__).resolve().parent.parent
SITE = Path.home() / "workspace/profile-deploy/deploy-pnl"
ASSETS = SITE / "assets/approaching-front-end"

# key -> (source png relative to repo, site jpg name, label, alt)
def E(p): return f"examples/site-eras/screenshots/{p}"
def S(p): return f"examples/specialist-iteration/screenshots/{p}"
def D(p): return f"examples/control-models/diagrams/{p}"
IMG = {
 "site-1995": (E("site-1995-html.png"), "site-1995-html.jpg", "1995 · Early HTML", "Homepage in 1995 early-HTML style: grey background, Times, blue links, proof as a list"),
 "site-2000": (E("site-2000-portal.png"), "site-2000-portal.jpg", "2000 · Portal", "Homepage in 2000 portal style: bevelled table boxes, left nav, navy banner"),
 "site-2005": (E("site-2005-web2.png"), "site-2005-web2.jpg", "2005 · Web 2.0 gloss", "Homepage in 2005 Web 2.0 style: gradients, rounded glossy buttons, beta badge"),
 "site-2008": (E("site-2008-mobile.png"), "site-2008-mobile.jpg", "2008 · Touch column", "Homepage in 2008 early-mobile style: narrow column, grouped lists, chevrons"),
 "site-2011": (E("site-2011-skeuo.png"), "site-2011-skeuomorphic.jpg", "2011 · Skeuomorphic", "Homepage in 2011 skeuomorphic style: leather, paper, gloss, brass nameplate"),
 "site-2015": (E("site-2015-flat.png"), "site-2015-flat.jpg", "2015 · Flat system", "Homepage in 2015 flat system style: solid colour, grid, repeated components"),
 "site-2021": (E("site-2021-saas.png"), "site-2021-saas-dark.jpg", "2021 · SaaS dark", "Homepage in 2021 SaaS dark style: near-black, hairlines, gradient, bento cards"),
 "site-ai-default": (E("site-ai-default.png"), "site-ai-default.jpg", "AI default · undirected", "Homepage as undirected AI default: indigo-purple gradient, centred hero, three cards, sparkles"),
 "site-cream": (E("site-2026-cream.png"), "site-2026-cream.jpg", "~2026 · Cream", "Homepage in cream over-correction style: warm off-white, editorial serif, terracotta"),
 "site-directed": (E("site-directed.png"), "site-directed.jpg", "Directed · current", "Homepage directed: paper and ink, one accent, labelled sections, qualifiers visible"),
 "site-specialist": (S("site-specialist.png"), "site-specialist.jpg", "Site · specialist", "Homepage after specialist pass: exhibit labels removed, stats before calls to action, teal accent"),
 "dashboard-default": (S("dashboard-default.png"), "dashboard-ai-default.jpg", "Dashboard · AI default", "Dashboard as AI default: marketing copy over a stock decision"),
 "dashboard-directed": (S("dashboard-directed.png"), "dashboard-directed.jpg", "Dashboard · directed", "Dashboard directed: decision, alerts and stats in briefing order"),
 "dashboard-specialist": (S("dashboard-specialist.png"), "dashboard-specialist.jpg", "Dashboard · specialist", "Dashboard after specialist pass: decision box first, Edit and undo stated"),
 "chat-default": (S("chat-default.png"), "chat-ai-default.jpg", "Chat · AI default", "AI chat as default: wall of cheerful text burying the decision"),
 "chat-directed": (S("chat-directed.png"), "chat-directed.jpg", "Chat · directed", "AI chat directed: verdict first, checks visible, approval beside risk"),
 "chat-specialist": (S("chat-specialist.png"), "chat-specialist.jpg", "Chat · specialist", "AI chat after specialist pass: checks collapsed to one line, approval beside verdict"),
 "product-default": (S("product-default.png"), "product-ai-default.jpg", "Product · AI default", "Product page as AI default: competent, unmemorable template"),
 "product-directed": (S("product-directed.png"), "product-directed.jpg", "Product · directed", "Product page directed: claim, price and buy in a clear story"),
 "product-specialist": (S("product-specialist.png"), "product-specialist.jpg", "Product · specialist", "Product page after specialist pass: larger product, colour selector and colour-named Buy in hero"),
 "mobile-default": (S("mobile-default.png"), "mobile-ai-default.jpg", "Mobile · AI default", "Mobile app as AI default: gradient chips and sparkle badges over like and save"),
 "mobile-directed": (S("mobile-directed.png"), "mobile-directed.jpg", "Mobile · directed", "Mobile app directed: like and save legible, feed rhythm clear"),
 "mobile-specialist": (S("mobile-specialist.png"), "mobile-specialist.jpg", "Mobile · specialist", "Mobile app after specialist pass: second post peeks, stories fade"),
 "model-controlled": (D("model-controlled.png"), "model-controlled.jpg", "Controlled", "Diagram: controlled model, agent picks a pre-built component, schema is trust boundary"),
 "model-declarative": (D("model-declarative.png"), "model-declarative.jpg", "Declarative", "Diagram: declarative model, layout description rendered from an approved catalog"),
 "model-open-ended": (D("model-open-ended.png"), "model-open-ended.jpg", "Open-ended", "Diagram: open-ended model, whole mini-app sandboxed in an iframe"),
 "fw-a2ui": (D("fw-a2ui.png"), "fw-a2ui.jpg", "A2UI", "Diagram: A2UI surfaces, data model and host rendering"),
 "fw-json-render": (D("fw-json-render.png"), "fw-json-render.jpg", "json-render", "Diagram: json-render catalog spec rendered by your registry"),
 "fw-copilotkit-agui": (D("fw-copilotkit-agui.png"), "fw-copilotkit-agui.jpg", "CopilotKit + AG-UI", "Diagram: AG-UI events and shared state between agent and frontend"),
 "fw-vercel-ai-sdk": (D("fw-vercel-ai-sdk.png"), "fw-vercel-ai-sdk.jpg", "Vercel AI SDK", "Diagram: AI SDK tool parts rendered by pre-written React components"),
 "fw-assistant-ui": (D("fw-assistant-ui.png"), "fw-assistant-ui.jpg", "assistant-ui", "Diagram: assistant-ui chat primitives on your runtime"),
 "fw-mcp-apps": (D("fw-mcp-apps.png"), "fw-mcp-apps.jpg", "MCP Apps", "Diagram: MCP Apps widget sandboxed inside a host assistant"),
 "fw-thesys-c1": (D("fw-thesys-c1.png"), "fw-thesys-c1.jpg", "Thesys C1", "Diagram: Thesys C1 hosted endpoint returning a proprietary DSL"),
 "fw-tambo": (D("fw-tambo.png"), "fw-tambo.jpg", "Tambo", "Diagram: Tambo generative versus interactable components"),
}

_cache = {}
def jpg_bytes(key, max_w):
    if (key, max_w) in _cache: return _cache[(key, max_w)]
    src = REPO / IMG[key][0]
    if not src.exists(): raise SystemExit(f"missing image {src}")
    im = Image.open(src).convert("RGB")
    if im.width > max_w: im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=82, optimize=True)
    _cache[(key, max_w)] = buf.getvalue()
    return _cache[(key, max_w)]

def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\w)\*([^*]+)\*(?!\w)", r"<em>\1</em>", s)
    # bare URLs in list items
    s = re.sub(r"(?<![\"=])(https://[^\s<]+)", r'<a href="\1">\1</a>', s)
    return s

GALLERY_PLACEHOLDER = """<div class="gallery-placeholder" role="note">
<p class="gp-tag">Interactive gallery — in build, not in this preview</p>
<p><strong>Explore: five concepts through the eras.</strong> Tabs for Site, Dashboard, Chat, Product and Mobile, with an era carousel (1995 → directed) for each, so the same content can be watched changing skin. This placeholder marks where it will sit in the timeline; it is not a screenshot and must be replaced before publishing. The static pairs below are the no-JS / print fallback and carry the same argument.</p>
</div>"""

def figure(caption, keys, mode):
    pair = len(keys) > 1
    figs = []
    for k in keys:
        _, jpg, label, alt = IMG[k]
        if mode == "preview":
            src = "data:image/jpeg;base64," + base64.b64encode(jpg_bytes(k, 640 if pair else 1150)).decode()
        else:
            src = f"../assets/approaching-front-end/{jpg}"
        lab = f"<figcaption class=\"figlabel\">{html.escape(label)}</figcaption>" if pair else ""
        figs.append(f'<figure><img src="{src}" alt="{html.escape(alt)}" loading="lazy">{lab}</figure>')
    cls = "fig-pair" if pair else ("fig diagram" if keys[0].startswith(("model-", "fw-")) else "fig single")
    inner = "".join(figs)
    if pair: inner = f'<div class="fig-pair">{inner}</div>'
    return f'<div class="{cls if not pair else "fig"}">{inner}<p class="figcap">{inline(caption)}</p></div>'

def gallery(mode):
    """Interactive explore gallery (builder's embed variants), else placeholder."""
    gdir = REPO / "examples/explore-gallery"
    shots = sorted((gdir / "screenshots").glob("*.png"))
    variant = gdir / ("embed-base64.html" if mode == "preview" else "embed-jpg.html")
    if not variant.exists() or len(shots) < 45:
        return GALLERY_PLACEHOLDER
    frag = re.sub(r"^<!--.*?-->\s*", "", variant.read_text(), flags=re.S)
    # Article-page manners: no URL-hash hijack, no document-level arrow keys.
    frag = frag.replace("  try{history.replaceState(null,'','#'+concept.id+'/'+era.id);}catch(e){}\n", "")
    frag = re.sub(r" document\.addEventListener\('keydown'.*?\n \}\);\n", "", frag, flags=re.S)
    if mode == "site":
        out = SITE / "assets/explore-gallery"; out.mkdir(parents=True, exist_ok=True)
        for s in shots:
            im = Image.open(s).convert("RGB")
            im = im.resize((760, round(im.height * 760 / im.width)), Image.LANCZOS)
            im.save(out / (s.stem + ".jpg"), "JPEG", quality=76, optimize=True)
        frag = frag.replace('"site-assets/', '"../assets/explore-gallery/')
    return ('<div class="gallery-wrap">' + frag +
            "<noscript><style>.xg{display:none}</style></noscript></div>")

def render(md, mode):
    lines, out, i = md.splitlines(), [], 0
    # skip title + draft note (first heading and following italic line)
    while i < len(lines) and not lines[i].startswith("I built my personal site"): i += 1
    para = []
    def flush():
        if para: out.append(f"<p>{inline(' '.join(para))}</p>"); para.clear()
    while i < len(lines):
        ln = lines[i].rstrip(); i += 1
        if not ln.strip(): flush(); continue
        if ln.strip() == "[[EXPLORE-GALLERY]]":
            flush()
            out.append(gallery(mode)); continue
        m = re.match(r"!\[([^\]]*)\]\(([^)]+)\)$", ln.strip())
        if m:
            flush(); out.append(figure(m.group(1), m.group(2).split("+"), mode)); continue
        if ln.startswith("## "): flush(); out.append(f"<h2>{inline(ln[3:])}</h2>"); continue
        if ln.startswith("### "): flush(); out.append(f"<h3>{inline(ln[4:])}</h3>"); continue
        if ln.startswith("> "):
            flush(); out.append(f'<blockquote class="takeaway"><p>{inline(ln[2:])}</p></blockquote>'); continue
        if ln.startswith("- "):
            flush(); items = [ln[2:]]
            while i < len(lines) and lines[i].startswith("- "):
                items.append(lines[i][2:].rstrip()); i += 1
            out.append("<ul>" + "".join(f"<li>{inline(x)}</li>" for x in items) + "</ul>"); continue
        para.append(ln.strip())
    flush()
    return "\n".join(out)

ARTICLE_CSS = """
.back{margin-top:18px;font-size:14.5px;font-weight:600}
.back a{text-decoration:none}.back a:hover{text-decoration:underline;text-underline-offset:4px}
article{margin-top:36px}
article p,article li{font-size:16.5px;line-height:1.7;color:var(--ink2);max-width:720px;overflow-wrap:break-word}
article p{margin:0 0 18px}
article strong{color:var(--ink)}
article a{overflow-wrap:anywhere}
article h2{font-size:28px;font-weight:600;letter-spacing:-.02em;line-height:1.2;max-width:720px;margin:56px 0 16px}
article ul{max-width:720px;margin:0 0 18px;padding-left:22px}
article li{margin-bottom:8px}
article code{font-family:"Geist Mono",ui-monospace,Menlo,monospace;font-size:.88em;color:var(--ink)}
.fig{max-width:720px;margin:24px 0 30px}
.fig.single{max-width:600px}
.fig.diagram{max-width:720px}
.fig-pair{display:grid;grid-template-columns:1fr 1fr;gap:14px;align-items:start}
figure{margin:0;background:var(--fig);border:1px solid var(--rule);padding:10px;min-width:0}
figure img{width:100%;height:auto;display:block;border:1px solid var(--rule)}
.fig-pair img{aspect-ratio:4/5;object-fit:cover;object-position:top}
figcaption.figlabel{font-family:"Geist Mono",ui-monospace,Menlo,monospace;font-size:11.5px;letter-spacing:.04em;text-transform:uppercase;color:var(--ink2);padding-top:8px}
.fig>.figcap{font-size:13.5px;color:var(--ink2);line-height:1.55;margin:10px 0 0;max-width:720px}
.gallery-placeholder{max-width:720px;border:2px dashed var(--accent);background:var(--fig);padding:20px 22px;margin:24px 0 30px}
.gallery-placeholder p{margin:0 0 8px;font-size:15px}
.gallery-placeholder .gp-tag{font-family:"Geist Mono",ui-monospace,Menlo,monospace;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--accent);font-weight:600}
blockquote.takeaway{max-width:720px;border-left:3px solid var(--accent);background:var(--fig);padding:18px 22px;margin:28px 0}
blockquote.takeaway p{margin:0;font-size:17px}
.preview-banner{max-width:720px;border:1px solid var(--rule);background:var(--fig);padding:12px 16px;font-size:13.5px;color:var(--ink2);margin-top:24px}
@media(max-width:700px){.fig-pair{gap:10px}figure{padding:7px}figcaption.figlabel{font-size:10.5px}}
.gallery-wrap{max-width:720px;margin:24px 0 34px}
@media print{.gallery-placeholder,.gallery-wrap{display:none}}
"""

def main():
    md = (REPO / "docs/article-draft.md").read_text()
    used = sorted({k for grp in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", md) for k in grp.split("+")})
    unknown = [k for k in used if k not in IMG]
    if unknown: raise SystemExit(f"unknown figure keys: {unknown}")
    # site assets (diagrams wider than pairs)
    ASSETS.mkdir(parents=True, exist_ok=True)
    for k in used:
        wide = k.startswith(("model-", "fw-"))
        (ASSETS / IMG[k][1]).write_bytes(jpg_bytes(k, 1150 if wide else 640))
    # site page: preserve existing head/footer, swap article + lede/description/time
    page_path = SITE / "articles/approaching-front-end-ai-era.html"
    old = page_path.read_text()
    head, rest = old.split("<article>", 1)
    _, foot = rest.split("</article>", 1)
    head = head.replace("six ways — same words, six design systems", "ten ways — same words, ten design systems")
    head = head.replace("in six design eras", "in ten design eras, 1995 to now,")
    head = re.sub(r"~12 min", "~15 min", head)
    # refresh article <style> block (last style in head)
    head = re.sub(r"<style>.*?</style>", f"<style>{ARTICLE_CSS}</style>", head, flags=re.S)
    site_html = head + "<article>\n" + render(md, "site") + "\n</article>" + foot
    page_path.write_text(site_html)
    # preview: self-contained, inline site.css, no external requests
    css = (SITE / "site.css").read_text()
    preview = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Approaching Front End in the AI Era — v7 preview (local, not published)</title>
<style>{css}</style><style>{ARTICLE_CSS}</style></head>
<body><div class="wrap">
<nav class="site" aria-label="Site"><a class="brand" href="#">Pranay Narain Agrawal</a><div class="links"><a href="#">Work</a><a href="#" aria-current="page">Writing</a><a href="#">How I work</a></div></nav>
<main id="main">
<p class="eyebrow">Writing · Essay · ~15 min</p>
<h1>Approaching Front End in the AI Era</h1>
<p class="lede">A friend said my site looked AI-generated. I rebuilt the same homepage in ten design eras, 1995 to now, to work out what he was seeing, then looked at who designs the screen when an agent builds it.</p>
<p class="preview-banner"><strong>Local v7 preview — not published.</strong> Images embedded; links live. Interactive explore gallery embedded in the timeline (images embedded too); static pairs below it are the no-JS/print fallback.</p>
<article>
{render(md, "preview")}
</article>
</main>
<footer><p>Preview build from docs/article-draft.md v7. Nothing deployed.</p></footer>
</div></body></html>
"""
    (REPO / "docs/article-preview.html").write_text(preview)
    print(f"figure blocks: {md.count('![')}, unique images: {len(used)}")
    print(f"preview: {(REPO/'docs/article-preview.html').stat().st_size//1024} KB; site page: {page_path.stat().st_size//1024} KB")
    print("assets:", ", ".join(sorted(IMG[k][1] for k in used)))

if __name__ == "__main__":
    main()
