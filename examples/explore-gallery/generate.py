#!/usr/bin/env python3
"""Generate the explore gallery: predecessor era pages, index.html, embed.html.

Locked content per concept is defined once here (and in each concept's
SAMPLE-STATEMENT.md) and reused verbatim across era skins. Existing
2011->directed renders are NOT regenerated; only the missing
1995/2000/2005 predecessor stops are built, as new files.
Run: python3 generate.py   (then: node shoot.js && python3 normalize.py)
"""
import json, pathlib
HERE = pathlib.Path(__file__).parent

ERAS = [
    ("1995", "1995"), ("2000", "2000"), ("2005", "2005"),
    ("2011", "2011"), ("2015", "2015"), ("2021", "2021"),
    ("ai-default", "AI default"), ("cream", "2026 cream"), ("directed", "Directed"),
]
CONCEPTS = [
    ("site", "Site", "Pranay's homepage"),
    ("dashboard", "Dashboard", "Devon's morning briefing"),
    ("chat", "Chat", "The morning question, asked in chat"),
    ("product", "Product", "Northlight Buds product story"),
    ("mobile", "Mobile", "Framely, a photo feed app"),
]

# Caption per stop: constraint/taste, optimised for, cost.
# Base text per era; predecessor stops override with concept-specific text.
BASE = {
 "1995": ("Constraint: documents, not apps. Grey, Times, blue links, rules for hierarchy; layout is whatever the markup does.",
          "Getting the words onto the network at all, readable on any machine.",
          "No glanceability. Proof is a list you must read top to bottom; nothing can be emphasised except by size."),
 "2000": ("Taste: the portal. Bevelled table boxes, a left nav column, small Verdana, a navy banner — every page a department of a bigger site.",
          "Orientation inside a large site; density that signals seriousness.",
          "The thing itself reads as chrome around content. Identity and priority drown in boxes."),
 "2005": ("Taste: Web 2.0 gloss. Sky gradients, rounded pills with highlight strips, a BETA tag, reflections on everything.",
          "Signalling freshness and friendliness to first-time visitors.",
          "Gloss dates fastest of all. It flatters the content instead of evidencing it, and every product looked like the same startup."),
 "2011": ("Taste: texture. Leather, paper, gloss and serif borrowed from physical objects so a new medium felt trustworthy.",
          "Borrowed familiarity — controls that looked like the things they replaced.",
          "Decoration carries the meaning, so the content competes with its own frame. Heavy, literal, hard to scan."),
 "2015": ("Taste: the flat system. Material / iOS 7 rules, floating cards, uppercase buttons, one accent colour, no texture.",
          "Consistency across a whole product and platform; legibility at small sizes.",
          "Interchangeability. Any product, any company — the system is recognisable, the thing inside it is not."),
 "2021": ("Taste: SaaS dark. Near-black, hairline borders, a glow, gradient headline, bento tiles — the Linear look, copied everywhere.",
          "Signalling 'modern software company' to other software people.",
          "It signals a category, not a product or a person. Dark chrome also taxes long reading and dense data."),
 "ai-default": ("No constraint, no taste decision: the statistical centre of everything the model has seen. Indigo-to-pink gradient, sparkles, pill badge, centred hero, emoji tiles.",
          "Looking finished in one shot, with zero decisions made.",
          "Real, scoped numbers inside invented-feeling chrome start to feel invented. Nothing is wrong; nothing is anyone's."),
 "cream": ("Taste: the over-correction. Fleeing purple gradients, landing on cream paper, editorial serif, terracotta, mono captions.",
          "Signalling 'a human with taste was here' — calm, warm, anti-SaaS.",
          "It is this year's template wearing last century's clothes. Calm type can soften proof, risk and urgency alike."),
 "directed": ("Decisions, made on purpose: paper and ink, one blue accent with a job, mono labels, qualifiers kept next to the numbers they qualify.",
          "The reader's actual task — who is this, what needs me, what does it cost — in five seconds.",
          "It costs effort up front: someone has to decide what matters and defend the omissions. There is no default to hide in."),
}

# Predecessor stops: the genre did not exist yet, so the render is the honest
# ancestor, labelled as such. (concept, era) -> (label, constraint, optimised, cost)
PRED = {
 ("dashboard","1995"): ("Predecessor: a terminal report, not a dashboard.",
   "Constraint: a character grid. Green mono text, ASCII rules, function keys; the 'interface' is a printed report that happens to be on a screen.",
   "One operator who knows the codes, reading exact figures fast.",
   "No hierarchy beyond capitals and spacing. The decision is a keypress legend at the bottom — easy to miss, easier to fat-finger."),
 ("dashboard","2000"): ("Predecessor: a portal / BI table page, not a briefing.",
   "Taste: the enterprise portal. Navy banner, left nav, bevelled boxes, every number in a table with a grey header row.",
   "Showing that the system contains everything, to an audience that trusts tables.",
   "Everything is equally important, so nothing is. The one decision sits in a box the same size as the sync status."),
 ("dashboard","2005"): ("Predecessor: a Web 2.0 dashboard, before briefings existed.",
   "Taste: gloss applied to data. Sky gradients, rounded stat cards, pill buttons, a BETA tag on the numbers themselves.",
   "Making business software feel friendly and new.",
   "The gloss flatters the stats. Risk and revenue get the same shiny card, so urgency has nowhere to live."),
 ("chat","1995"): ("Predecessor: IRC / terminal chat. There was no assistant to ask.",
   "Constraint: a scrolling log. Nicknames in angle brackets, mono text, the answer is just more lines in the channel.",
   "Many people talking at once on almost no bandwidth.",
   "No structure at all: verdict, evidence and decision are identical lines. Scroll back or lose it."),
 ("chat","2000"): ("Predecessor: an IM client window. Chat meant a person on the other end.",
   "Taste: the desktop window. Bevelled grey chrome, a buddy list, toolbar icons, the conversation in a white box.",
   "Presence — who is online — and fast back-and-forth with people you know.",
   "The answer is a wall of text in a small box. Approving an action has no surface; you'd type 'ok' and hope."),
 ("chat","2005"): ("Predecessor: web chat with gloss. Still people, now in the browser.",
   "Taste: Web 2.0 bubbles. Gradient header, rounded speech bubbles, a smiling avatar, 'online now' green dot.",
   "Feeling friendly and alive; lowering the cost of saying hello.",
   "Bubbles chunk by politeness, not by importance. The decision drowns between greetings and sign-offs."),
 ("product","1995"): ("Predecessor: a catalogue page. E-commerce barely existed; this is a mail-order listing that reached the web.",
   "Constraint: a document with a table. Grey, Times, a bordered box where the photo would be, an order form at the bottom.",
   "Printing, faxing, or reading every spec before phoning in an order.",
   "No desire at all — and the price, the one fact that matters, is a line in a table."),
 ("product","2000"): ("Predecessor: an early e-commerce product table.",
   "Taste: the store template. Navy and yellow, category nav down the left, price in a box, a bevelled Add to Cart button.",
   "Trust through familiarity: every store looked like every other store, on purpose.",
   "The product is a row in a database. Battery, quiet and charge are spec lines, not reasons to buy."),
 ("product","2005"): ("Predecessor: a gloss storefront, before the scroll story.",
   "Taste: Web 2.0 retail. Sky gradient, glossy buy pill, rounded feature cards, a NEW starburst.",
   "Feeling like the future of shopping; one big friendly button.",
   "Every feature card shouts at the same volume. Gloss promises quality the page never evidences."),
 ("mobile","1995"): ("Predecessor: pager / SMS text. No screen worth the name, no photos.",
   "Constraint: 160 characters of plain text. The feed arrives as messages; a 'photo' is a caption and a count.",
   "Reaching someone anywhere, on a device that only beeps.",
   "Everything the genre is for — seeing the photo — is absent. Likes are numbers in a text."),
 ("mobile","2000"): ("Predecessor: a WAP deck. The web, squeezed through a phone keypad.",
   "Constraint: numbered links and a two-line screen. Cards, not pages; the back button is a soft key.",
   "Getting any information at all onto a phone, per kilobyte billed.",
   "Six posts become six menu items. Browsing is a chore you pay for by the minute."),
 ("mobile","2005"): ("Predecessor: a feature-phone app, before the touchscreen feed.",
   "Taste: glossy menus on a small colour screen. A header bar, a list with tiny thumbnails, soft-key labels at the bottom.",
   "One thumb, a D-pad, and a carrier deck of approved apps.",
   "The photo is a thumbnail; the feed is a list. Habit forms around menus, not around the content."),
}
# Site 1995/2000/2005 are genuine era renders of a homepage, not predecessors.
# Directed/AI captions get one concept-specific sentence appended.
DIRECTED_EXTRA = {
 "site": " Here: the qualifiers — '(my estimate)', '(Mar–Dec 2026)' — stay attached to the stats, and the omissions (no phone, title, company) are the point.",
 "dashboard": " Here: the verdict ('1 decision before opening') is first, and approve/edit/reject sits next to the risk that motivates it.",
 "chat": " Here: verdict first, provenance beside the claims, and the approval surface says it is an approval — not a suggestion chip.",
 "product": " Here: price and the one claim ('32 hours of quiet') lead; specs follow as evidence, not as a table to decode.",
 "mobile": " Here: like and save are labelled with real counts, seen stories lose their ring, and nothing in the chrome reports state that isn't true.",
}
AI_EXTRA = {
 "site": " A specific person's credibility, sanded into a template anyone could wear.",
 "dashboard": " The oversell risk and the revenue get the same gradient card and the same emoji.",
 "chat": " Suggestion chips and sparkle chrome around an answer Devon is meant to act on.",
 "product": " A launch page is the centre of the model's distribution — which is why this is the hardest test, and it still reads generic.",
 "mobile": " Badges and rings that report nothing, in the genre where users check chrome against reality fifty times a day.",
}

def captions():
    out = {}
    for cid, clabel, _ in CONCEPTS:
        out[cid] = {}
        for eid, elabel in ERAS:
            if (cid, eid) in PRED:
                label, con, opt, cost = PRED[(cid, eid)]
            else:
                con, opt, cost = BASE[eid]
                label = ""
                if eid == "directed": cost += DIRECTED_EXTRA[cid]
                if eid == "ai-default": cost += AI_EXTRA[cid]
            out[cid][eid] = {"era": elabel, "predecessor": label,
                             "constraint": con, "optimised": opt, "cost": cost}
    return out

CAPTIONS = captions()

# ---------------------------------------------------------------- predecessor pages
SHELL_CSS = """
:root{--ink:#141414;--cobalt:#1d3fbf;--muted:#555}
*{box-sizing:border-box}
body{margin:0;background:#fff;color:var(--ink);font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;line-height:1.45}
header,main,footer{max-width:880px;margin:0 auto;padding:0 20px}
header{padding-top:36px;border-bottom:3px solid var(--ink);padding-bottom:18px}
.kicker{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--cobalt);font-weight:700}
h1{font-size:clamp(26px,5vw,40px);line-height:1.05;margin:8px 0 10px;letter-spacing:-.02em}
.lede{max-width:64ch;margin:0}
.lede b{background:#ffe45c;padding:0 3px}
nav.switcher{display:flex;flex-wrap:wrap;border:2px solid var(--ink);margin:22px 0 0}
nav.switcher button{flex:1 1 30%;appearance:none;background:#fff;border:0;border-right:1px solid #ccc;
 padding:10px 8px;font:inherit;font-size:13px;font-weight:600;cursor:pointer;text-align:left}
nav.switcher button small{display:block;font-weight:400;color:var(--muted)}
nav.switcher button[aria-pressed="true"]{background:var(--ink);color:#fff}
nav.switcher button[aria-pressed="true"] small{color:#ddd}
button:focus-visible,a:focus-visible{outline:3px solid var(--cobalt);outline-offset:2px}
.caption{border-left:4px solid var(--cobalt);padding:4px 0 4px 14px;margin:20px 0}
.caption h2{margin:0 0 4px;font-size:20px}.caption p{margin:3px 0;max-width:68ch}
.stage{margin:0 0 28px}
.render[hidden]{display:none}
.pred{display:inline-block;font:700 11px ui-monospace,Menlo,monospace;letter-spacing:.08em;
 text-transform:uppercase;border:1.5px solid currentColor;padding:2px 7px;margin-bottom:12px}
footer{border-top:1px solid #ccc;padding:16px 20px 40px;color:var(--muted);font-size:14px}
@media (prefers-reduced-motion:reduce){*{transition:none!important}}
"""

PAGE_JS = """
const btns=[...document.querySelectorAll('nav.switcher button')];
const renders=[...document.querySelectorAll('.render')];
const cap=document.getElementById('caption');
function show(i,focus){
 btns.forEach((b,j)=>b.setAttribute('aria-pressed',j===i?'true':'false'));
 renders.forEach((r,j)=>r.hidden=j!==i);
 cap.innerHTML='<h2>'+btns[i].dataset.title+'</h2><p>'+btns[i].dataset.note+'</p>';
 if(focus)btns[i].focus();
}
btns.forEach((b,i)=>b.addEventListener('click',()=>show(i)));
document.querySelector('nav.switcher').addEventListener('keydown',e=>{
 const i=btns.findIndex(b=>b.getAttribute('aria-pressed')==='true');
 if(e.key==='ArrowRight')show((i+1)%btns.length,true);
 if(e.key==='ArrowLeft')show((i+btns.length-1)%btns.length,true);
});
document.querySelectorAll('[data-status]').forEach(b=>b.addEventListener('click',()=>{
 const s=b.closest('.render').querySelector('.status');
 if(s)s.textContent=b.dataset.status;
}));
const q=new URLSearchParams(location.search).get('era');
show(Math.max(0,btns.findIndex(b=>b.dataset.era===q)));
"""

def page(cid, title, kicker, lede, css, stops, footer):
    """stops: list of (era, switcher_label, switcher_small, caption_title, caption_note, stage_html)"""
    nav = "".join(
        f'<button type="button" data-era="{e}" data-title="{t}" data-note="{n}" aria-pressed="false">'
        f'{lab}<small>{small}</small></button>'
        for e, lab, small, t, n, _ in stops)
    stages = "".join(f'<section class="render" data-era="{e}">{html}</section>'
                      for e, _, _, _, _, html in stops)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — predecessor eras</title>
<style>{SHELL_CSS}{css}</style>
</head>
<body>
<header>
  <div class="kicker">{kicker}</div>
  <h1>{title}</h1>
  <p class="lede">{lede}</p>
  <nav class="switcher" aria-label="Predecessor era">{nav}</nav>
</header>
<main>
  <section class="caption" id="caption" aria-live="polite"></section>
  <section class="stage">{stages}</section>
</main>
<footer>{footer}</footer>
<script>{PAGE_JS}</script>
</body>
</html>
"""

# Locked facts, reused verbatim in every skin below.
DEVON_RISK = ("5 SKUs at zero stock, still live on channels. Leather Weekender Bag — "
              "live on 3 channels, 0 on the shelf. The next order for it oversells: "
              "a refund, and an unhappy customer.")
DEVON_REC = "Recommendation: pause the 5 listings."
DEVON_PROV = "Inventory and orders synced 6:30 AM · 812 SKUs · 5 channels."

# ---- dashboard predecessors -------------------------------------------------
DASH_CSS = """
/* 1995 terminal report */
.d95{background:#0a0f0a;color:#7dff8a;font-family:ui-monospace,Menlo,Consolas,monospace;
 padding:26px 30px;font-size:15px;line-height:1.55;border:2px solid #000}
.d95 .pred{color:#ffe45c}
.d95 h3{font-size:17px;margin:0 0 4px;letter-spacing:.04em}
.d95 .rule{color:#2e7d3b;white-space:pre;overflow:hidden}
.d95 table{border-collapse:collapse;margin:10px 0}
.d95 td{padding:1px 28px 1px 0;vertical-align:top}
.d95 .warn{color:#ffb3ab}
.d95 .keys{margin-top:18px;border-top:1px solid #2e7d3b;padding-top:12px;display:flex;flex-wrap:wrap;gap:10px}
.d95 button{font:inherit;background:#12351a;color:#7dff8a;border:1px solid #2e7d3b;padding:6px 12px;cursor:pointer}
.d95 .status{color:#ffe45c;min-height:1.4em;margin-top:10px}
/* 2000 portal / BI tables */
.d00{background:#e8e8e8;border:2px solid #666;font-family:Verdana,Geneva,sans-serif;font-size:12px;color:#222}
.d00 .banner{background:#003366;color:#fff;padding:12px 16px;display:flex;justify-content:space-between;align-items:baseline}
.d00 .banner b{font-size:17px}.d00 .banner span{font-size:11px;color:#bcd}
.d00 .cols{display:flex}
.d00 .nav{flex:0 0 150px;background:#d6dde8;border-right:1px solid #999;padding:12px}
.d00 .nav a{display:block;color:#003366;margin:0 0 8px}
.d00 .nav .here{font-weight:700;text-decoration:none;color:#000}
.d00 .main{flex:1;padding:14px;min-width:0}
.d00 .pred{color:#7a1f1f}
.d00 .box{background:#fff;border:2px outset #ccc;margin-bottom:12px}
.d00 .box h4{margin:0;background:#003366;color:#fff;font-size:12px;padding:5px 9px}
.d00 .box .in{padding:10px}
.d00 table{border-collapse:collapse;width:100%}
.d00 th{background:#c9d4e4;text-align:left;padding:4px 8px;border:1px solid #999}
.d00 td{padding:4px 8px;border:1px solid #bbb}
.d00 .warn{color:#a00;font-weight:700}
.d00 button{font:inherit;font-weight:700;background:#d4d0c8;border:2px outset #eee;padding:5px 12px;cursor:pointer;margin-right:6px}
.d00 .status{font-weight:700;min-height:1.4em;margin-top:8px}
/* 2005 Web 2.0 dashboard */
.d05{background:linear-gradient(#bfe3f7,#eaf6fd 40%,#fff);border:1px solid #9ec9e8;border-radius:16px;
 padding:24px;font-family:"Lucida Grande",Verdana,sans-serif;color:#234}
.d05 .pred{color:#0b5a8a;background:#fff;border-radius:999px}
.d05 .top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.d05 h3{margin:0;font-size:26px;letter-spacing:-.02em;color:#0b3d5c}
.d05 .beta{background:linear-gradient(#ffb347,#f07818);color:#fff;font-weight:700;font-size:11px;
 border-radius:4px;padding:2px 7px;vertical-align:super;box-shadow:inset 0 1px 0 rgba(255,255,255,.7)}
.d05 .sync{color:#5b7d94;font-size:13px;margin:4px 0 16px}
.d05 .cards{display:flex;gap:14px;flex-wrap:wrap}
.d05 .card{flex:1 1 160px;background:linear-gradient(#fff,#eef7fd);border:1px solid #bcd9ee;border-radius:14px;
 padding:16px;box-shadow:0 4px 10px rgba(30,90,140,.18),inset 0 1px 0 #fff}
.d05 .card b{font-size:30px;display:block;color:#0b5a8a}
.d05 .card span{font-size:13px;color:#5b7d94}
.d05 .issues{background:#fff;border:1px solid #bcd9ee;border-radius:14px;padding:14px 18px;margin:14px 0;
 box-shadow:0 4px 10px rgba(30,90,140,.12)}
.d05 .decision{background:linear-gradient(#fff7e8,#ffedcb);border:1px solid #f0cf8f;border-radius:14px;padding:16px 18px}
.d05 .risk{font-weight:700;color:#a33}
.d05 button{font:inherit;font-weight:700;color:#fff;border:1px solid #2c7a2c;border-radius:999px;cursor:pointer;
 padding:9px 18px;background:linear-gradient(#9ed95e 0 48%,#5da832 52% 100%);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.8),0 2px 5px rgba(0,0,0,.25);margin-right:8px}
.d05 button.sec{background:linear-gradient(#fdfdfd 0 48%,#d9e6f0 52% 100%);color:#0b5a8a;border-color:#9ec9e8}
.d05 button.dan{background:linear-gradient(#f6a08a 0 48%,#d95f3b 52% 100%);border-color:#b34a2c}
.d05 .status{font-weight:700;min-height:1.4em;margin-top:10px;color:#0b5a8a}
"""

def dashboard_page():
    s95 = f"""<div class="d95">
<span class="pred">Predecessor · terminal report · ~1995</span>
<h3>PARK STREET GOODS — MORNING REPORT</h3>
<div>DEVON · 6:30 AM · BEFORE OPENING</div>
<div class="rule">================================================================</div>
<table>
<tr><td>OVERNIGHT ORDERS</td><td>14</td><td>REVENUE $1,240</td></tr>
<tr><td>CHANNEL SPLIT</td><td colspan="2">11 WEB · 2 AMAZON · 1 EBAY</td></tr>
<tr><td>CATALOGUE</td><td colspan="2">812 SKUs · 5 CHANNELS · SYNCED 6:30 AM</td></tr>
</table>
<div class="rule">----------------------------------------------------------------</div>
<div class="warn">!! 3 ORDERS PAST SHIPPING DEADLINE (FROM YESTERDAY)</div>
<div class="warn">!! WALMART CHANNEL CONNECTION DOWN SINCE 11 PM</div>
<div class="warn">!! 5 SKUs AT ZERO STOCK, STILL LIVE ON CHANNELS</div>
<p>LEATHER WEEKENDER BAG — LIVE ON 3 CHANNELS, 0 ON THE SHELF.<br>
THE NEXT ORDER FOR IT OVERSELLS: A REFUND, AND AN UNHAPPY CUSTOMER.</p>
<p>RECOMMENDATION: PAUSE THE 5 LISTINGS.</p>
<div class="keys">
<button type="button" data-status="&gt; PAUSED: 5 LISTINGS. (UNDO: F5)">[F2] APPROVE PAUSE</button>
<button type="button" data-status="&gt; EDIT: PAUSE 24 HOURS / UNTIL RESTOCK.">[F3] EDIT</button>
<button type="button" data-status="&gt; KEPT LIVE. NEXT ORDER OVERSELLS.">[F4] REJECT — KEEP LIVE</button>
</div>
<div class="status" aria-live="polite"></div>
<div>{DEVON_PROV.upper()}</div>
</div>"""
    s00 = f"""<div class="d00">
<div class="banner"><b>Park Street Goods — Merchant Portal</b><span>Devon · 6:30 AM</span></div>
<div class="cols">
<div class="nav">
<a class="here" href="#">Morning Report</a><a href="#">Orders</a><a href="#">Inventory</a>
<a href="#">Channels</a><a href="#">Listings</a><a href="#">Reports</a><a href="#">Settings</a>
</div>
<div class="main">
<span class="pred">Predecessor · portal / BI tables · ~2000</span>
<div class="box"><h4>Overnight Summary</h4><div class="in">
<table><tr><th>Measure</th><th>Value</th><th>Detail</th></tr>
<tr><td>Orders</td><td><b>14</b></td><td>11 web · 2 Amazon · 1 eBay</td></tr>
<tr><td>Revenue</td><td><b>$1,240</b></td><td>Overnight</td></tr>
<tr><td>Catalogue</td><td>812 SKUs</td><td>5 channels · last synced 6:30 AM</td></tr></table>
</div></div>
<div class="box"><h4>Exceptions</h4><div class="in">
<table><tr><th>Exception</th><th>Status</th></tr>
<tr><td>Orders past shipping deadline (from yesterday)</td><td class="warn">3</td></tr>
<tr><td>Walmart channel connection</td><td class="warn">Down since 11 PM</td></tr>
<tr><td>SKUs at zero stock, still live on channels</td><td class="warn">5</td></tr></table>
<p>{DEVON_RISK}</p>
<p><b>{DEVON_REC}</b></p>
<button type="button" data-status="Paused: 5 listings. Undo available.">Approve pause</button>
<button type="button" data-status="Edit: pause for 24 hours, or until restock.">Edit…</button>
<button type="button" data-status="Kept live. The next order oversells.">Reject — keep live</button>
<div class="status" aria-live="polite"></div>
</div></div>
<div>{DEVON_PROV} Fictional demo data.</div>
</div></div></div>"""
    s05 = f"""<div class="d05">
<span class="pred">Predecessor · Web 2.0 dashboard · ~2005</span>
<div class="top"><h3>Good morning, Devon <span class="beta">BETA</span></h3><span>Park Street Goods · 6:30 AM</span></div>
<p class="sync">812 SKUs · 5 channels · last synced 6:30 AM</p>
<div class="cards">
<div class="card"><b>14</b><span>overnight orders</span></div>
<div class="card"><b>$1,240</b><span>revenue</span></div>
<div class="card"><b>11 · 2 · 1</b><span>web · Amazon · eBay</span></div>
</div>
<div class="issues"><b>Needs attention</b>
<ul><li>3 orders past their shipping deadline from yesterday</li>
<li>Walmart channel connection down since 11 PM</li></ul></div>
<div class="decision">
<p class="risk">5 SKUs at zero stock, still live on channels.</p>
<p>Leather Weekender Bag — live on 3 channels, 0 on the shelf. The next order for it
oversells: a refund, and an unhappy customer.</p>
<p><b>{DEVON_REC}</b></p>
<button type="button" data-status="Paused: 5 listings. Undo available.">Approve pause</button>
<button type="button" class="sec" data-status="Edit: pause for 24 hours, or until restock.">Edit…</button>
<button type="button" class="dan" data-status="Kept live. The next order oversells.">Reject — keep live</button>
<div class="status" aria-live="polite"></div>
</div>
<p class="sync">Source: inventory + orders synced 6:30 AM. Fictional demo data.</p>
</div>"""
    stops = [
        ("1995", "Terminal report ~1995", "predecessor · character grid",
         "Predecessor: a terminal report, not a dashboard.",
         "Green mono text, ASCII rules, function keys. The decision is a keypress legend at the bottom.", s95),
        ("2000", "Portal / BI tables ~2000", "predecessor · enterprise portal",
         "Predecessor: a portal / BI table page, not a briefing.",
         "Navy banner, left nav, bevelled boxes. Everything equally important, so nothing is.", s00),
        ("2005", "Web 2.0 dashboard ~2005", "predecessor · gloss on data",
         "Predecessor: a Web 2.0 dashboard, before briefings existed.",
         "Sky gradients and glossy stat cards. Risk and revenue get the same shiny card.", s05),
    ]
    return page("dashboard", "Same briefing, earlier ages.",
        "Explore gallery · Dashboard predecessors",
        "The three stops before the <b>era gallery</b> begins: the same locked Devon / "
        "Park Street Goods moment — 14 orders, $1,240, 5 zero-stock listings still live — "
        "as its honest ancestors. Dashboards as briefings did not exist yet, so each render "
        "is labelled <b>predecessor</b>. The 2011 → directed stops live in ../era-gallery/.",
        DASH_CSS, stops,
        "Fictional data. Locked statement: ../era-gallery/SAMPLE-STATEMENT.md. "
        "Full nine-stop run: index.html in this folder.")

# ---- chat predecessors -------------------------------------------------------
CHAT_CSS = """
/* 1995 IRC / terminal */
.c95{background:#0b0b12;color:#c9d1d9;font-family:ui-monospace,Menlo,Consolas,monospace;
 padding:26px 30px;font-size:15px;line-height:1.6;border:2px solid #000}
.c95 .pred{color:#ffe45c}
.c95 .chan{color:#8ab4f8}
.c95 .me{color:#7dff8a}.c95 .bot{color:#f0a6c8}
.c95 .warn{color:#ffb3ab}
.c95 .keys{margin-top:16px;border-top:1px solid #333;padding-top:12px;display:flex;flex-wrap:wrap;gap:10px}
.c95 button{font:inherit;background:#16161f;color:#c9d1d9;border:1px solid #444;padding:6px 12px;cursor:pointer}
.c95 .status{color:#ffe45c;min-height:1.4em;margin-top:10px}
.c95 .prompt{color:#8ab4f8;margin-top:8px}
/* 2000 IM client */
.c00{background:#d4d0c8;border:2px outset #eee;font-family:Tahoma,Verdana,sans-serif;font-size:13px;color:#111}
.c00 .title{background:linear-gradient(90deg,#000080,#1084d0);color:#fff;font-weight:700;
 padding:7px 12px;display:flex;justify-content:space-between}
.c00 .toolbar{padding:7px 12px;border-bottom:1px solid #999;display:flex;gap:16px;color:#333}
.c00 .cols{display:flex}
.c00 .buddies{flex:0 0 170px;border-right:1px solid #999;padding:12px;background:#e6e2d8}
.c00 .buddies h4{margin:0 0 8px;font-size:12px}
.c00 .buddy{margin:0 0 8px}.c00 .dot{color:#1a8a1a}
.c00 .main{flex:1;padding:14px;min-width:0}
.c00 .pred{color:#7a1f1f}
.c00 .log{background:#fff;border:2px inset #ccc;padding:14px;line-height:1.55}
.c00 .log p{margin:0 0 9px}
.c00 .who{font-weight:700;color:#000080}.c00 .who2{font-weight:700;color:#a00}
.c00 .warn{color:#a00;font-weight:700}
.c00 .actions{margin-top:12px}
.c00 button{font:inherit;font-weight:700;background:#d4d0c8;border:2px outset #eee;padding:6px 14px;cursor:pointer;margin-right:6px}
.c00 .status{font-weight:700;min-height:1.4em;margin-top:8px}
.c00 .composer{background:#fff;border:2px inset #ccc;padding:9px 12px;margin-top:12px;color:#666}
/* 2005 web chat gloss */
.c05{background:linear-gradient(#dff1fc,#fff 45%);border:1px solid #9ec9e8;border-radius:16px;
 padding:0 0 22px;font-family:"Lucida Grande",Verdana,sans-serif;color:#234;overflow:hidden}
.c05 .head{background:linear-gradient(#7ec3ee,#2f8fd0);color:#fff;padding:16px 22px;
 display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;
 box-shadow:inset 0 1px 0 rgba(255,255,255,.7)}
.c05 .head b{font-size:20px;text-shadow:0 -1px 0 rgba(0,60,100,.5)}
.c05 .online{background:#fff;color:#2c7a2c;border-radius:999px;padding:3px 11px;font-size:12px;font-weight:700}
.c05 .in{padding:18px 22px 0}
.c05 .pred{color:#0b5a8a;background:#fff;border-radius:999px}
.c05 .bub{max-width:78%;border-radius:16px;padding:12px 16px;margin:0 0 12px;line-height:1.5;
 box-shadow:0 3px 8px rgba(30,90,140,.18),inset 0 1px 0 #fff}
.c05 .bub.me{margin-left:auto;background:linear-gradient(#cdeffd,#a5dcf7);border:1px solid #8ec9ea}
.c05 .bub.them{background:linear-gradient(#fff,#eef7fd);border:1px solid #bcd9ee}
.c05 .bub p{margin:0 0 8px}.c05 .bub p:last-child{margin:0}
.c05 .risk{font-weight:700;color:#a33}
.c05 button{font:inherit;font-weight:700;color:#fff;border:1px solid #2c7a2c;border-radius:999px;cursor:pointer;
 padding:9px 18px;background:linear-gradient(#9ed95e 0 48%,#5da832 52% 100%);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.8),0 2px 5px rgba(0,0,0,.25);margin:0 8px 8px 0}
.c05 button.sec{background:linear-gradient(#fdfdfd 0 48%,#d9e6f0 52% 100%);color:#0b5a8a;border-color:#9ec9e8}
.c05 button.dan{background:linear-gradient(#f6a08a 0 48%,#d95f3b 52% 100%);border-color:#b34a2c}
.c05 .status{font-weight:700;min-height:1.4em;color:#0b5a8a}
.c05 .composer{margin:8px 22px 0;background:#fff;border:1px solid #bcd9ee;border-radius:999px;
 padding:11px 18px;color:#7b97a9;box-shadow:inset 0 2px 4px rgba(30,90,140,.15)}
"""

def chat_page():
    s95 = f"""<div class="c95">
<span class="pred">Predecessor · IRC / terminal chat · ~1995</span>
<div class="chan">*** Now talking in #park-street-goods</div>
<div><span class="me">&lt;devon&gt;</span> What needs me this morning?</div>
<div><span class="bot">&lt;assistant&gt;</span> Overnight: 14 orders, $1,240 (11 web, 2 Amazon, 1 eBay).</div>
<div><span class="bot">&lt;assistant&gt;</span> <span class="warn">3 orders past their shipping deadline from yesterday.</span></div>
<div><span class="bot">&lt;assistant&gt;</span> <span class="warn">Walmart channel connection down since 11 PM.</span></div>
<div><span class="bot">&lt;assistant&gt;</span> <span class="warn">5 SKUs at zero stock, still live on channels.</span>
Leather Weekender Bag — live on 3 channels, 0 on the shelf. The next order for it
oversells: a refund, and an unhappy customer.</div>
<div><span class="bot">&lt;assistant&gt;</span> Recommendation: pause the 5 listings.
[{DEVON_PROV}]</div>
<div class="keys">
<button type="button" data-status="&lt;assistant&gt; Paused: 5 listings. Type /undo to change it.">/approve pause</button>
<button type="button" data-status="&lt;assistant&gt; Edit: pause 24 hours, or until restock?">/edit</button>
<button type="button" data-status="&lt;assistant&gt; Kept live. The next order oversells.">/reject — keep live</button>
</div>
<div class="status" aria-live="polite"></div>
<div class="prompt">[devon] _</div>
</div>"""
    s00 = f"""<div class="c00">
<div class="title"><span>Assistant — Instant Message</span><span>_ □ ×</span></div>
<div class="toolbar"><span>File</span><span>Edit</span><span>Insert</span><span>People</span><span>Help</span></div>
<div class="cols">
<div class="buddies"><h4>Buddies</h4>
<p class="buddy"><span class="dot">●</span> Assistant</p>
<p class="buddy"><span class="dot">●</span> Devon (you)</p>
<p>Park Street Goods<br>6:30 AM</p></div>
<div class="main">
<span class="pred">Predecessor · IM client · ~2000</span>
<div class="log">
<p><span class="who">Devon:</span> What needs me this morning?</p>
<p><span class="who2">Assistant:</span> Overnight: <b>14 orders, $1,240</b> (11 web, 2 Amazon, 1 eBay).</p>
<p><span class="who2">Assistant:</span> <span class="warn">3 orders past their shipping deadline from yesterday.
Walmart channel connection down since 11 PM.</span></p>
<p><span class="who2">Assistant:</span> {DEVON_RISK}</p>
<p><span class="who2">Assistant:</span> <b>{DEVON_REC}</b> ({DEVON_PROV})</p>
</div>
<div class="actions">
<button type="button" data-status="Assistant: Paused — 5 listings. Undo available.">Approve pause</button>
<button type="button" data-status="Assistant: Edit — pause for 24 hours, or until restock?">Edit…</button>
<button type="button" data-status="Assistant: Kept live. The next order oversells.">Reject — keep live</button>
</div>
<div class="status" aria-live="polite"></div>
<div class="composer">Type a message…</div>
</div></div></div>"""
    s05 = f"""<div class="c05">
<div class="head"><b>Assistant</b><span class="online">● online now</span></div>
<div class="in">
<span class="pred">Predecessor · web chat gloss · ~2005</span>
<div class="bub me"><p>What needs me this morning?</p></div>
<div class="bub them">
<p>Morning, Devon! Overnight: <b>14 orders, $1,240</b> (11 web, 2 Amazon, 1 eBay).</p>
<p>3 orders are past their shipping deadline from yesterday, and the Walmart
channel connection has been down since 11 PM.</p>
<p class="risk">5 SKUs at zero stock, still live on channels.</p>
<p>Leather Weekender Bag — live on 3 channels, 0 on the shelf. The next order
for it oversells: a refund, and an unhappy customer.</p>
<p><b>{DEVON_REC}</b></p>
<p><small>{DEVON_PROV}</small></p>
</div>
<button type="button" data-status="Paused: 5 listings. Undo available.">Approve pause</button>
<button type="button" class="sec" data-status="Edit: pause for 24 hours, or until restock?">Edit…</button>
<button type="button" class="dan" data-status="Kept live. The next order oversells.">Reject — keep live</button>
<div class="status" aria-live="polite"></div>
</div>
<div class="composer">Type a message…</div>
</div>"""
    stops = [
        ("1995", "IRC / terminal ~1995", "predecessor · scrolling log",
         "Predecessor: IRC / terminal chat. There was no assistant to ask.",
         "Nicknames in angle brackets, mono text. Verdict, evidence and decision are identical lines.", s95),
        ("2000", "IM client ~2000", "predecessor · desktop window",
         "Predecessor: an IM client window. Chat meant a person on the other end.",
         "Bevelled grey chrome and a buddy list. Approving an action has no surface; you'd type 'ok'.", s00),
        ("2005", "Web chat gloss ~2005", "predecessor · bubbles in the browser",
         "Predecessor: web chat with gloss. Still people, now in the browser.",
         "Gradient header, rounded bubbles. Bubbles chunk by politeness, not by importance.", s05),
    ]
    return page("chat", "Same question, earlier ages.",
        "Explore gallery · Chat predecessors",
        "Devon's locked question — <b>“What needs me this morning?”</b> — and the same "
        "answer, number for number, in the chat surfaces that existed before assistants. "
        "Each is labelled <b>predecessor</b>: nobody was delegating a decision to these. "
        "The 2011 → directed stops live in ../ai-chat/.",
        CHAT_CSS, stops,
        "Fictional data. Locked statement: ../ai-chat/SAMPLE-STATEMENT.md. "
        "Full nine-stop run: index.html in this folder.")

# ---- product predecessors ----------------------------------------------------
PROD_CSS = """
.buds{position:relative;width:230px;height:130px;margin:6px auto}
.buds .case{position:absolute;left:55px;top:8px;width:120px;height:104px;border-radius:26px;
 background:linear-gradient(160deg,#fdfdfd,#cfd6da);border:1px solid #aeb8bd}
.buds .case::after{content:"";position:absolute;left:14px;right:14px;top:30px;border-top:2px solid #b9c2c7}
.buds .bud{position:absolute;top:52px;width:44px;height:44px;border-radius:50% 50% 46% 46%;
 background:radial-gradient(circle at 35% 30%,#fff,#c3ccd1);border:1px solid #aeb8bd}
.buds .bud.l{left:0}.buds .bud.r{right:0}
.buds .stem{position:absolute;top:88px;width:11px;height:34px;border-radius:6px;background:#d7dee2;border:1px solid #aeb8bd}
.buds .stem.l{left:30px}.buds .stem.r{right:30px}
/* 1995 catalogue page */
.p95{background:#c0c0c0;color:#000;font-family:"Times New Roman",Times,serif;padding:28px 34px;font-size:17px}
.p95 .pred{font-family:ui-monospace,Menlo,monospace;color:#600}
.p95 h3{font-size:30px;margin:6px 0 2px}
.p95 hr{border:0;border-top:2px solid #666;border-bottom:1px solid #eee;height:3px}
.p95 .cols{display:flex;gap:26px;flex-wrap:wrap}
.p95 .photo{flex:0 0 300px;background:#fff;border:2px inset #999;padding:18px;text-align:center}
.p95 .photo small{display:block;margin-top:8px}
.p95 table{border-collapse:collapse;background:#fff}
.p95 td,.p95 th{border:1px solid #666;padding:5px 12px;text-align:left}
.p95 .price{font-size:24px;font-weight:700}
.p95 a{color:#0000ee}
.p95 button{font:inherit;background:#d4d0c8;border:2px outset #eee;padding:5px 16px;cursor:pointer}
.p95 .status{font-weight:700;min-height:1.4em;margin-top:10px}
/* 2000 e-commerce table */
.p00{background:#fff;border:2px solid #666;font-family:Verdana,Geneva,sans-serif;font-size:12px;color:#222}
.p00 .banner{background:#003366;color:#fff;padding:12px 16px;display:flex;justify-content:space-between;align-items:baseline}
.p00 .banner b{font-size:18px}.p00 .banner span{color:#fc3;font-weight:700}
.p00 .cols{display:flex}
.p00 .nav{flex:0 0 150px;background:#eef2f8;border-right:1px solid #999;padding:12px}
.p00 .nav a{display:block;color:#003366;margin:0 0 8px}
.p00 .main{flex:1;padding:16px;min-width:0}
.p00 .pred{color:#7a1f1f}
.p00 .top{display:flex;gap:22px;flex-wrap:wrap}
.p00 .photo{flex:0 0 280px;border:1px solid #999;padding:14px;text-align:center;background:#fafafa}
.p00 h3{font-size:22px;margin:0 0 4px;color:#003366}
.p00 .pricebox{background:#fff8dc;border:1px solid #d8b93a;padding:12px;margin:12px 0}
.p00 .price{font-size:26px;font-weight:700;color:#a00}
.p00 table{border-collapse:collapse;width:100%;margin-top:14px}
.p00 th{background:#c9d4e4;text-align:left;padding:5px 9px;border:1px solid #999}
.p00 td{padding:5px 9px;border:1px solid #bbb}
.p00 button{font:inherit;font-weight:700;background:#fc3;border:2px outset #ffe98a;padding:8px 18px;cursor:pointer}
.p00 .status{font-weight:700;min-height:1.4em;margin-top:10px}
/* 2005 gloss storefront */
.p05{background:linear-gradient(#bfe3f7,#eaf6fd 38%,#fff);border:1px solid #9ec9e8;border-radius:16px;
 padding:24px;font-family:"Lucida Grande",Verdana,sans-serif;color:#234}
.p05 .pred{color:#0b5a8a;background:#fff;border-radius:999px}
.p05 .top{display:flex;gap:24px;flex-wrap:wrap;align-items:center}
.p05 .hero{flex:1 1 340px}
.p05 h3{font-size:40px;margin:0;letter-spacing:-.02em;color:#0b3d5c}
.p05 .claim{font-size:18px;color:#3d6a86;margin:6px 0 14px}
.p05 .photo{flex:0 0 290px;background:linear-gradient(#fff,#eef7fd);border:1px solid #bcd9ee;
 border-radius:16px;padding:18px;position:relative;box-shadow:0 6px 16px rgba(30,90,140,.2),inset 0 1px 0 #fff}
.p05 .burst{position:absolute;top:-14px;right:-10px;background:linear-gradient(#ffb347,#f07818);color:#fff;
 font-weight:700;border-radius:50%;width:64px;height:64px;display:flex;align-items:center;justify-content:center;
 transform:rotate(12deg);box-shadow:0 3px 8px rgba(0,0,0,.25);font-size:14px}
.p05 .cards{display:flex;gap:14px;flex-wrap:wrap;margin:18px 0}
.p05 .card{flex:1 1 170px;background:linear-gradient(#fff,#eef7fd);border:1px solid #bcd9ee;border-radius:14px;
 padding:16px;box-shadow:0 4px 10px rgba(30,90,140,.16),inset 0 1px 0 #fff}
.p05 .card b{font-size:26px;display:block;color:#0b5a8a}
.p05 button{font:inherit;font-weight:700;color:#fff;border:1px solid #2c7a2c;border-radius:999px;cursor:pointer;
 padding:11px 26px;font-size:16px;background:linear-gradient(#9ed95e 0 48%,#5da832 52% 100%);
 box-shadow:inset 0 1px 0 rgba(255,255,255,.8),0 3px 7px rgba(0,0,0,.25)}
.p05 .status{font-weight:700;min-height:1.4em;margin-top:10px;color:#0b5a8a}
.p05 .fine{color:#5b7d94;font-size:13px}
"""

BUDS = ('<div class="buds" aria-hidden="true"><span class="bud l"></span><span class="stem l"></span>'
        '<span class="case"></span><span class="bud r"></span><span class="stem r"></span></div>')

def product_page():
    s95 = f"""<div class="p95">
<span class="pred">Predecessor · catalogue page · ~1995</span>
<p>Northlight Audio — Catalogue</p>
<h3>Northlight Buds</h3>
<p>Wireless earbuds. 32 hours of quiet, for $149.</p>
<hr>
<div class="cols">
<div class="photo">{BUDS}<small>[ Northlight Buds, case and buds ]</small></div>
<div>
<table>
<tr><th>Item</th><td>Northlight Buds</td></tr>
<tr><th>Price</th><td class="price">$149</td></tr>
<tr><th>Battery</th><td>32 hours total (8 h buds + 24 h case)</td></tr>
<tr><th>Noise cancellation</th><td>Up to 28 dB (steady background noise)</td></tr>
<tr><th>Fast charge</th><td>10 minutes gives 3 hours playback</td></tr>
<tr><th>Colours</th><td>Fog · Charcoal</td></tr>
<tr><th>In the box</th><td>Buds, case, ear tips S/M/L</td></tr>
<tr><th>Shipping</th><td>Free · delivery 2–4 days</td></tr>
<tr><th>Returns</th><td>45 days</td></tr>
</table>
<p>To order, choose a colour:
<label><input type="radio" name="c95" checked> Fog</label>
<label><input type="radio" name="c95"> Charcoal</label></p>
<button type="button" data-status="Order noted: Northlight Buds, $149, free shipping, delivery in 2–4 days.">Order — $149</button>
<div class="status" aria-live="polite"></div>
</div></div>
<hr>
<p><a href="#">Back to catalogue index</a></p>
</div>"""
    s00 = f"""<div class="p00">
<div class="banner"><b>Northlight Audio Store</b><span>Free shipping!</span></div>
<div class="cols">
<div class="nav"><a href="#">Home</a><a href="#">Earbuds</a><a href="#">Headphones</a>
<a href="#">Accessories</a><a href="#">Support</a><a href="#">Your Cart</a></div>
<div class="main">
<span class="pred">Predecessor · e-commerce table · ~2000</span>
<div class="top">
<div class="photo">{BUDS}<div>Northlight Buds</div></div>
<div style="flex:1 1 280px">
<h3>Northlight Buds</h3>
<div>Wireless earbuds · Northlight Audio</div>
<div class="pricebox">Our price: <span class="price">$149</span><br>
Free shipping · delivery in 2–4 days · 45-day returns</div>
<p>Colour:
<label><input type="radio" name="c00" checked> Fog</label>
<label><input type="radio" name="c00"> Charcoal</label></p>
<button type="button" data-status="Added to cart: Northlight Buds, $149. Delivery in 2–4 days.">Add to Cart</button>
<div class="status" aria-live="polite"></div>
</div></div>
<table><tr><th>Specification</th><th>Detail</th></tr>
<tr><td>Battery life</td><td>32 hours total — 8 hours in the buds, 24 in the case</td></tr>
<tr><td>Noise cancellation</td><td>Active, cuts steady background noise by up to 28 dB</td></tr>
<tr><td>Fast charge</td><td>10-minute charge gives 3 hours of playback</td></tr>
<tr><td>In the box</td><td>Buds, case, and ear tips in S, M and L</td></tr></table>
</div></div></div>"""
    s05 = f"""<div class="p05">
<span class="pred">Predecessor · gloss storefront · ~2005</span>
<div class="top">
<div class="hero">
<h3>Northlight Buds</h3>
<p class="claim">32 hours of quiet. Quiet you can carry — for $149.</p>
<button type="button" data-status="In your cart: Northlight Buds, $149, free shipping, delivery in 2–4 days.">Buy now — $149</button>
<div class="status" aria-live="polite"></div>
<p class="fine">Free shipping · delivery in 2–4 days · 45-day returns</p>
</div>
<div class="photo"><span class="burst">NEW!</span>{BUDS}
<p style="text-align:center;margin:6px 0 0">Fog · Charcoal</p></div>
</div>
<div class="cards">
<div class="card"><b>32 hours</b>8 hours in the buds, 24 more in the case.</div>
<div class="card"><b>28 dB</b>Active noise cancellation cuts steady background noise by up to 28 decibels.</div>
<div class="card"><b>10 min → 3 h</b>A 10-minute charge gives 3 hours of playback.</div>
</div>
<p>Pick a colour:
<label><input type="radio" name="c05" checked> Fog</label>
<label><input type="radio" name="c05"> Charcoal</label>
· In the box: buds, case, and ear tips in S, M and L.</p>
<button type="button" data-status="In your cart: Northlight Buds, $149, free shipping, delivery in 2–4 days.">Buy — $149</button>
</div>"""
    stops = [
        ("1995", "Catalogue page ~1995", "predecessor · mail-order listing",
         "Predecessor: a catalogue page. E-commerce barely existed.",
         "Grey, Times, a bordered box where the photo would be, an order form. The price is a line in a table.", s95),
        ("2000", "E-commerce table ~2000", "predecessor · store template",
         "Predecessor: an early e-commerce product table.",
         "Navy and yellow, category nav, price in a box. The product is a row in a database.", s00),
        ("2005", "Gloss storefront ~2005", "predecessor · before the scroll story",
         "Predecessor: a gloss storefront, before the scroll story.",
         "Sky gradient, glossy buy pill, NEW starburst. Every feature card shouts at the same volume.", s05),
    ]
    return page("product", "Same earbuds, earlier ages.",
        "Explore gallery · Product predecessors",
        "Northlight Buds at the same locked facts — <b>$149, 32 hours, up to 28 dB, "
        "10 minutes → 3 hours</b> — in the storefronts that existed before the product "
        "scroll story. Each is labelled <b>predecessor</b>. The 2011 → directed stops "
        "live in ../product-story/.",
        PROD_CSS, stops,
        "Fictional product. Locked statement: ../product-story/SAMPLE-STATEMENT.md. "
        "Full nine-stop run: index.html in this folder.")

# ---- mobile predecessors -----------------------------------------------------
POSTS = [
    ("ana.walks", "North Pier", "2h", "Harbour fog, 6:40 a.m. The ferry knew the way even if we didn't.", 214, "Harbour fog"),
    ("ben.builds", "The workshop", "4h", "First shelf that doesn't wobble. Oak, patience, one very patient clamp.", 96, "Oak shelf"),
    ("cleo.march", "Saturday market", "6h", "Market tulips, bought for the colour, kept for the argument they start.", 341, "Market tulips"),
    ("mara.voss", "High trail", "9h", "Trail switchbacks above the tree line. Wind did most of the talking.", 512, "Trail switchbacks"),
    ("theo.lind", "Last tram", "12h", "Night tram, last stop. Everyone asleep except the city.", 187, "Night tram"),
    ("ivy.park", "Studio wall", "1d", "Studio wall, week nine. The blue one finally earns its place.", 268, "Studio wall"),
]
STORIES = ["ana.walks", "ben.builds", "cleo.march", "mara.voss", "theo.lind", "ivy.park"]
PROFILE = "June Park (@june.frames) — “Weekend film, weekday pixels.” 86 posts · 1,284 followers · 312 following"

MOB_CSS = """
/* 1995 pager / SMS */
.m95{background:#101408;color:#cfe08a;font-family:ui-monospace,Menlo,Consolas,monospace;
 padding:28px 34px;font-size:15px;line-height:1.6;border:2px solid #000}
.m95 .pred{color:#ffe45c}
.m95 .msg{border-top:1px dashed #4a5a2a;padding:10px 0}
.m95 .from{color:#8ab4f8}
.m95 button{font:inherit;background:#1c260e;color:#cfe08a;border:1px solid #4a5a2a;padding:4px 10px;cursor:pointer;margin-right:6px}
.m95 .status{color:#ffe45c;min-height:1.4em;margin-top:10px}
/* 2000 WAP deck */
.m00{background:#9db3a8;padding:30px;display:flex;justify-content:center}
.m00 .phone{flex:0 1 420px;background:#2b2f2c;border-radius:36px;padding:22px 20px 26px;
 box-shadow:0 10px 28px rgba(0,0,0,.4)}
.m00 .screen{background:#c8d6c0;color:#1d2a1d;font-family:ui-monospace,Menlo,monospace;
 font-size:14px;line-height:1.55;padding:16px 18px;min-height:0;border:3px inset #7d8f7d}
.m00 .pred{color:#5a1f1f}
.m00 .screen h3{margin:4px 0 10px;font-size:16px}
.m00 .screen a{color:#123a7a}
.m00 .post{border-top:1px solid #8aa086;padding:6px 0}
.m00 .soft{display:flex;justify-content:space-between;color:#e8e8e8;font-family:Verdana,sans-serif;
 font-size:12px;padding:12px 6px 0}
.m00 button{font:inherit;background:none;border:0;color:#123a7a;text-decoration:underline;cursor:pointer;padding:0}
.m00 .status{font-weight:700;min-height:1.4em;margin-top:8px}
/* 2005 feature phone */
.m05{background:linear-gradient(#cfd8e3,#eef2f7);padding:30px;display:flex;justify-content:center}
.m05 .phone{flex:0 1 430px;background:linear-gradient(#f4f6f8,#c9d2dc);border:1px solid #93a3b4;
 border-radius:34px;padding:20px;box-shadow:0 12px 30px rgba(40,60,90,.35),inset 0 1px 0 #fff}
.m05 .screen{background:#fff;border:2px solid #5b6b7c;border-radius:8px;overflow:hidden;
 font-family:"Lucida Grande",Verdana,sans-serif;font-size:13px;color:#223}
.m05 .bar{background:linear-gradient(#7ec3ee,#2f8fd0);color:#fff;padding:10px 14px;font-weight:700;
 display:flex;justify-content:space-between;box-shadow:inset 0 1px 0 rgba(255,255,255,.7)}
.m05 .in{padding:12px 14px}
.m05 .pred{color:#0b5a8a}
.m05 .stories{display:flex;gap:10px;overflow:hidden;margin:8px 0 12px}
.m05 .story{text-align:center;font-size:10px;color:#456;flex:0 0 52px}
.m05 .ring{width:44px;height:44px;border-radius:50%;margin:0 auto 3px;border:3px solid #f07818;
 display:flex;align-items:center;justify-content:center;font-weight:700;color:#fff;font-size:16px}
.m05 .post{border-top:1px solid #d5dee8;padding:7px 0}
.m05 .tile{height:46px;border-radius:8px;margin:7px 0;position:relative;
 box-shadow:inset 0 1px 0 rgba(255,255,255,.6)}
.m05 .tile span{position:absolute;left:8px;bottom:6px;background:rgba(0,0,0,.55);color:#fff;
 font-size:11px;padding:1px 7px;border-radius:3px}
.m05 button{font:inherit;font-weight:700;color:#0b5a8a;background:linear-gradient(#fdfdfd 0 48%,#d9e6f0 52% 100%);
 border:1px solid #9ec9e8;border-radius:999px;padding:5px 14px;cursor:pointer;margin-right:6px}
.m05 .status{font-weight:700;min-height:1.4em;margin-top:8px;color:#0b5a8a}
.m05 .tabs{display:flex;border-top:1px solid #b9c9d8;background:linear-gradient(#fff,#e3ecf4)}
.m05 .tabs span{flex:1;text-align:center;padding:9px 0;font-weight:700;color:#456}
.m05 .tabs .here{color:#0b5a8a;border-top:3px solid #f07818}
"""
TILE_BG = ["linear-gradient(#8fa8b5,#5d7684)", "linear-gradient(#c8a06a,#8a6535)",
           "linear-gradient(#e87a9a,#c23b63)", "linear-gradient(#7fae7a,#3f6b4a)",
           "linear-gradient(#2c3550,#12172a)", "linear-gradient(#7a9cc6,#3f5f8f)"]
RING_BG = ["#5d7684", "#8a6535", "#c23b63", "#3f6b4a", "#3b2f63", "#3f5f8f"]

def mobile_page():
    msgs = "".join(
        f'<div class="msg"><span class="from">@{h}</span> · {loc} · {t}<br>'
        f'[{tile}] “{cap}”<br>Likes: {likes} · '
        f'<button type="button" data-status="Liked @{h}: {likes + 1} likes.">Reply LIKE</button>'
        f'<button type="button" data-status="Saved @{h} to your list.">Reply SAVE</button></div>'
        for h, loc, t, cap, likes, tile in POSTS)
    s95 = f"""<div class="m95">
<span class="pred">Predecessor · pager / SMS text · ~1995</span>
<div>FRAMELY — TEXT FEED FOR JUNE PARK (@june.frames)</div>
<div>Stories waiting: {", ".join("@" + s for s in STORIES)}</div>
{msgs}
<div class="msg">{PROFILE}</div>
<div class="msg">New post: text POST + caption. Feed · Saved · Create · Profile — reply with the word.</div>
<div class="status" aria-live="polite"></div>
</div>"""
    wap = "".join(
        f'<div class="post">{i}. <a href="#">@{h}</a> · {loc} · {t}<br>'
        f'[{tile}] “{cap}”<br>{likes} likes · '
        f'<button type="button" data-status="Liked @{h}: {likes + 1} likes.">Like</button> · '
        f'<button type="button" data-status="Saved @{h}. Find it in Saved.">Save</button></div>'
        for i, (h, loc, t, cap, likes, tile) in enumerate(POSTS, 1))
    s00 = f"""<div class="m00"><div class="phone">
<div class="screen">
<span class="pred">Predecessor · WAP deck · ~2000</span>
<h3>Framely</h3>
<div>@june.frames</div>
<div>Stories: {", ".join("@" + s for s in STORIES)}</div>
{wap}
<div class="post">{PROFILE}</div>
<div class="post">1 Feed · 2 Saved · 3 Create · 4 Profile</div>
<div class="status" aria-live="polite"></div>
</div>
<div class="soft"><span>Select</span><span>Back</span></div>
</div></div>"""
    stories = "".join(
        f'<div class="story"><div class="ring" style="background:{RING_BG[i]}">{h[0].upper()}</div>@{h}</div>'
        for i, h in enumerate(STORIES))
    feed = "".join(
        f'<div class="post"><b>@{h}</b> · {loc} · {t}'
        f'<div class="tile" style="background:{TILE_BG[i]}"><span>{tile}</span></div>'
        f'“{cap}”<br>'
        f'<button type="button" data-status="Liked @{h}: {likes + 1} likes.">Like {likes}</button>'
        f'<button type="button" data-status="Saved @{h}. Find it in Saved.">Save</button></div>'
        for i, (h, loc, t, cap, likes, tile) in enumerate(POSTS))
    s05 = f"""<div class="m05"><div class="phone">
<div class="screen">
<div class="bar"><span>Framely</span><span>@june.frames</span></div>
<div class="in">
<span class="pred">Predecessor · feature-phone app · ~2005</span>
<div class="stories">{stories}</div>
{feed}
<p>{PROFILE}</p>
<div class="status" aria-live="polite"></div>
</div>
<div class="tabs"><span class="here">Feed</span><span>Saved</span><span>+ Post</span><span>Profile</span></div>
</div>
</div></div>"""
    stops = [
        ("1995", "Pager / SMS ~1995", "predecessor · plain text",
         "Predecessor: pager / SMS text. No screen worth the name, no photos.",
         "160 characters at a time. A 'photo' is a caption and a count; likes are numbers in a text.", s95),
        ("2000", "WAP deck ~2000", "predecessor · numbered links",
         "Predecessor: a WAP deck. The web, squeezed through a phone keypad.",
         "Cards, not pages, billed by the kilobyte. Six posts become six menu items.", s00),
        ("2005", "Feature phone ~2005", "predecessor · glossy menus, D-pad",
         "Predecessor: a feature-phone app, before the touchscreen feed.",
         "Small colour screen, tiny thumbnails, soft keys. Habit forms around menus, not content.", s05),
    ]
    return page("mobile", "Same feed, earlier ages.",
        "Explore gallery · Mobile predecessors",
        "Framely's locked feed — June Park, the same six posts, the same like counts — "
        "on the phones that existed before the touchscreen feed app. Each is labelled "
        "<b>predecessor</b>. The 2011 → directed stops live in ../mobile-app/.",
        MOB_CSS, stops,
        "Fictional app, people and counts. Locked statement: ../mobile-app/SAMPLE-STATEMENT.md. "
        "Full nine-stop run: index.html in this folder.")

# ---- explore gallery fragment (index.html wraps it; embed.html is it alone) --
GALLERY_CSS = """
.xg{--ink:#141414;--cobalt:#1d3fbf;--muted:#555;--line:#141414;
 font-family:"Helvetica Neue",Helvetica,Arial,sans-serif;color:var(--ink);line-height:1.45;
 max-width:880px;margin:0 auto;box-sizing:border-box}
.xg *{box-sizing:border-box}
.xg-kicker{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--cobalt);font-weight:700}
.xg h2{font-size:clamp(26px,5vw,40px);line-height:1.05;margin:8px 0 10px;letter-spacing:-.02em}
.xg-lede{max-width:64ch;margin:0 0 20px}
.xg-lede b{background:#ffe45c;padding:0 3px}
.xg-tabs{display:flex;flex-wrap:wrap;border:2px solid var(--line)}
.xg-tabs button{flex:1 1 18%;appearance:none;background:#fff;border:0;border-right:1px solid #ccc;
 padding:11px 6px;font:inherit;font-size:14px;font-weight:700;cursor:pointer;text-align:center}
.xg-tabs button:last-child{border-right:0}
.xg-tabs button[aria-selected="true"]{background:var(--ink);color:#fff}
.xg button:focus-visible,.xg input:focus-visible,.xg a:focus-visible{outline:3px solid var(--cobalt);outline-offset:2px}
.xg-progress{display:flex;gap:4px;margin:14px 0 6px}
.xg-progress span{flex:1;height:6px;background:#ddd}
.xg-progress span.on{background:var(--cobalt)}
.xg-meta{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;
 font:700 12px ui-monospace,Menlo,monospace;letter-spacing:.08em;text-transform:uppercase}
.xg-meta .xg-era{color:var(--cobalt)}
.xg-figure{margin:10px 0 0;border:2px solid var(--line);background:#efede8;touch-action:pan-y}
.xg-figure img{display:block;width:100%;height:auto;aspect-ratio:3/4;object-fit:contain}
.xg-controls{display:flex;align-items:center;gap:12px;margin:14px 0 2px}
.xg-controls>button{appearance:none;background:#fff;border:2px solid var(--line);font:inherit;
 font-weight:700;padding:10px 16px;cursor:pointer;min-height:44px}
.xg-controls>button:hover:not(:disabled){background:var(--ink);color:#fff}
.xg-controls>button:disabled{opacity:.35;cursor:default}
.xg-slider{flex:1;min-width:0}
.xg-slider input{width:100%;accent-color:var(--cobalt);height:44px;margin:0;cursor:pointer}
.xg-ticks{display:flex;justify-content:space-between;font:700 10px ui-monospace,Menlo,monospace;color:var(--muted)}
.xg-caption{border-left:4px solid var(--cobalt);padding:4px 0 4px 14px;margin:18px 0 8px}
.xg-caption h3{margin:0 0 6px;font-size:21px}
.xg-pred{display:inline-block;font:700 11px ui-monospace,Menlo,monospace;letter-spacing:.06em;
 text-transform:uppercase;border:1.5px solid #a33;color:#a33;padding:2px 7px;margin:0 0 8px}
.xg-caption p{margin:4px 0;max-width:68ch}
.xg-caption b.lab{font:700 11px ui-monospace,Menlo,monospace;letter-spacing:.1em;
 text-transform:uppercase;color:var(--cobalt)}
.xg-hint{color:var(--muted);font-size:13px;margin:10px 0 0}
.xg-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media (max-width:520px){.xg-tabs button{flex:1 1 30%;font-size:13px;padding:10px 2px}
 .xg-controls>button{padding:10px 12px}}
@media (prefers-reduced-motion:reduce){.xg *{transition:none!important;animation:none!important}}
"""

GALLERY_JS = """
(function(){
 var root=document.currentScript.closest('.xg')||document.querySelector('.xg');
 if(!root||root.dataset.xgReady)return; root.dataset.xgReady='1';
 var DATA=JSON.parse(root.querySelector('.xg-data').textContent);
 var base=root.dataset.base||'screenshots/';
 var ci=0, ei=8; /* start on Directed: the argument lands, then travel back */
 var tabs=[...root.querySelectorAll('.xg-tabs button')];
 var img=root.querySelector('.xg-figure img'), fig=root.querySelector('.xg-figure');
 var prev=root.querySelector('.xg-prev'), next=root.querySelector('.xg-next');
 var slider=root.querySelector('.xg-slider input');
 var meta=root.querySelector('.xg-meta'), cap=root.querySelector('.xg-caption');
 var segs=[...root.querySelectorAll('.xg-progress span')];
 var live=root.querySelector('.xg-live');
 function src(c,e){var u=base+DATA.concepts[c].id+'-'+DATA.eras[e].id+'.png';
  return window.__xgSrc?window.__xgSrc(u):u;} /* embed variants rewrite URLs */
 function render(announce){
  var concept=DATA.concepts[ci], era=DATA.eras[ei];
  var c=DATA.captions[concept.id][era.id];
  tabs.forEach(function(t,j){t.setAttribute('aria-selected',j===ci?'true':'false');
   t.tabIndex=j===ci?0:-1;});
  img.src=src(ci,ei);
  img.alt=concept.label+' ('+concept.sub+') rendered in the '+era.label+' design language'
   +(c.predecessor?'. '+c.predecessor:'');
  slider.value=ei;
  slider.setAttribute('aria-valuetext','Stop '+(ei+1)+' of 9: '+era.label);
  prev.disabled=ei===0; next.disabled=ei===DATA.eras.length-1;
  segs.forEach(function(s,j){s.className=j<=ei?'on':'';});
  meta.innerHTML='<span>Stop '+(ei+1)+' of 9</span><span class="xg-era">'+era.label+'</span>'
   +'<span>'+concept.label+' · '+concept.sub+'</span>';
  cap.innerHTML='<h3>'+era.label+' — '+concept.label+'</h3>'
   +(c.predecessor?'<p class="xg-pred">'+c.predecessor+'</p>':'')
   +'<p><b class="lab">Constraint / taste</b><br>'+c.constraint+'</p>'
   +'<p><b class="lab">Optimised for</b><br>'+c.optimised+'</p>'
   +'<p><b class="lab">Cost</b><br>'+c.cost+'</p>';
  if(announce)live.textContent='Stop '+(ei+1)+' of 9, '+era.label+', '+concept.label+'.';
  [ei-1,ei+1].forEach(function(j){if(j>=0&&j<DATA.eras.length){var p=new Image();p.src=src(ci,j);}});
  try{history.replaceState(null,'','#'+concept.id+'/'+era.id);}catch(e){}
 }
 function go(e){ei=Math.max(0,Math.min(DATA.eras.length-1,e));render(true);}
 tabs.forEach(function(t,j){t.addEventListener('click',function(){ci=j;render(true);});});
 prev.addEventListener('click',function(){go(ei-1);});
 next.addEventListener('click',function(){go(ei+1);});
 slider.addEventListener('input',function(){go(+slider.value);});
 root.querySelector('.xg-tabs').addEventListener('keydown',function(e){
  if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;
  e.preventDefault();
  ci=(ci+(e.key==='ArrowRight'?1:tabs.length-1))%tabs.length;
  render(true); tabs[ci].focus();
 });
 document.addEventListener('keydown',function(e){
  if(e.key!=='ArrowRight'&&e.key!=='ArrowLeft')return;
  var t=e.target;
  if(t===slider)return; /* native slider arrows already fire input */
  if(t&&(t.tagName==='INPUT'||t.tagName==='TEXTAREA'||t.isContentEditable))return;
  if(!root.contains(t)&&t!==document.body)return;
  go(ei+(e.key==='ArrowRight'?1:-1));
 });
 var x0=null;
 fig.addEventListener('pointerdown',function(e){x0=e.clientX;});
 fig.addEventListener('pointerup',function(e){
  if(x0===null)return; var dx=e.clientX-x0; x0=null;
  if(Math.abs(dx)>40)go(ei+(dx<0?1:-1));
 });
 var m=(location.hash||'').match(/^#([a-z]+)\\/([a-z0-9-]+)$/);
 if(m){var c=DATA.concepts.findIndex(function(x){return x.id===m[1];});
  var e2=DATA.eras.findIndex(function(x){return x.id===m[2];});
  if(c>=0)ci=c; if(e2>=0)ei=e2;}
 render(false);
})();
"""

def gallery_fragment():
    data = {
        "concepts": [{"id": c, "label": l, "sub": s} for c, l, s in CONCEPTS],
        "eras": [{"id": e, "label": l} for e, l in ERAS],
        "captions": CAPTIONS,
    }
    tabs = "".join(
        f'<button type="button" role="tab" id="xg-tab-{c}" aria-selected="false">{l}</button>'
        for c, l, _ in CONCEPTS)
    ticks = "".join(f"<span>{t}</span>" for t in
                    ["1995", "2000", "2005", "2011", "2015", "2021", "AI", "Cream", "Now"])
    segs = "<span></span>" * 9
    return f"""<!-- Explore gallery fragment. Drop into a page; set data-base to the
     folder holding the screenshots (default: screenshots/). Regenerate with
     generate.py; see README.md for base64 / JPG-asset embedding. -->
<div class="xg" data-base="screenshots/">
<style>{GALLERY_CSS}</style>
<div class="xg-kicker">Explore · five concepts, nine ages</div>
<h2>Same content. Nine design ages.</h2>
<p class="xg-lede">Pick a concept, then travel. The content never changes —
<b>only the decisions do</b>. Where a genre did not exist yet, the stop is its
honest ancestor, labelled <b>predecessor</b> — not fake history.</p>
<div class="xg-tabs" role="tablist" aria-label="Concept">{tabs}</div>
<div class="xg-progress" aria-hidden="true">{segs}</div>
<div class="xg-meta"></div>
<figure class="xg-figure"><img alt="" width="840" height="1120"></figure>
<div class="xg-controls">
<button type="button" class="xg-prev" aria-label="Previous era">← Prev</button>
<div class="xg-slider">
<label class="xg-sr" for="xg-era">Era</label>
<input id="xg-era" type="range" min="0" max="8" step="1" value="8">
<div class="xg-ticks" aria-hidden="true">{ticks}</div>
</div>
<button type="button" class="xg-next" aria-label="Next era">Next →</button>
</div>
<div class="xg-caption"></div>
<p class="xg-hint">Use the slider, the buttons, ← → arrow keys, or swipe the image.</p>
<p class="xg-sr xg-live" aria-live="polite"></p>
<script type="application/json" class="xg-data">{json.dumps(data)}</script>
<script>{GALLERY_JS}</script>
</div>
"""

def index_page():
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Explore — same content, nine design ages</title>
<style>body{{margin:0;background:#fff;padding:36px 20px 48px}}
footer{{max-width:880px;margin:28px auto 0;border-top:1px solid #ccc;padding-top:16px;
 color:#555;font-size:14px;font-family:"Helvetica Neue",Helvetica,Arial,sans-serif}}</style>
</head>
<body>
{gallery_fragment()}
<footer>
<p>Every render uses its concept's locked sample statement, word for word and
number for number; only the design language changes. Predecessor stops
(1995–2005 for dashboard, chat, product, mobile) are labelled in the caption
and in the render itself. Sources and regeneration: README.md in this folder.
Static fallback: the nine screenshots per concept sit in screenshots/ in era
order and read as a plain sequence without any JavaScript.</p>
</footer>
</body>
</html>
"""

def main():
    (HERE / "dashboard-eras.html").write_text(dashboard_page())
    (HERE / "chat-eras.html").write_text(chat_page())
    (HERE / "product-eras.html").write_text(product_page())
    (HERE / "mobile-eras.html").write_text(mobile_page())
    (HERE / "embed.html").write_text(gallery_fragment())
    (HERE / "index.html").write_text(index_page())
    print("generated: dashboard-eras.html chat-eras.html product-eras.html "
          "mobile-eras.html embed.html index.html")

if __name__ == "__main__":
    main()
