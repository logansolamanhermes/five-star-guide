#!/usr/bin/env python3
"""Build The Five-Star Feeling guide site in the brand-guide HTML framework:
pure static HTML, index + numbered section pages, content/*.md mirrors,
assets/css + assets/js + assets/img, search, .nojekyll, _config/_search json."""
import json, os, re, html

ROOT = os.path.join(os.path.dirname(__file__), 'site')
os.makedirs(f'{ROOT}/content', exist_ok=True)

PAGES = [
 # num, file, title, kicker, accent, hero image or None, keywords
 ("00","index.html","Overview & Contents","THE FIVE-STAR FEELING","#c9a227","assets/img/euphoria.jpg","overview contents start thesis cases"),
 ("01","01-what-five-stars-means.html","What Five Stars Actually Means","PART I · THE DEFINITION","#c9a227",None,"definition ladder memory peak end transformation"),
 ("02","02-eight-principles.html","The Eight Principles","PART I · THE FRAMEWORK","#c9a227",None,"principles feeling threshold identity friction coherence recognition peak afterlife"),
 ("03","03-serenity.html","Serenity — AMAN, Changi, Aesop","PART II · ARCHETYPES","#7d9b76","assets/img/serenity.jpg","aman changi aesop calm subtraction space"),
 ("04","04-desire.html","Desire — Hermès","PART II · ARCHETYPES","#e07b2a","assets/img/desire.jpg","hermes birkin kelly scarcity craft chosen"),
 ("05","05-participation.html","Participation — Wonderfruit & the Tribes","PART II · ARCHETYPES","#4e8d5a","assets/img/participation.jpg","wonderfruit parkrun dreamforce crossfit trader joes belonging co-creation"),
 ("06","06-euphoria.html","Euphoria — Tomorrowland & Designed Joy","PART II · ARCHETYPES","#8e5bb5","assets/img/euphoria.jpg","tomorrowland bananas donki teamlab festival joy"),
 ("07","07-care.html","Care — When People Are Vulnerable","PART II · ARCHETYPES","#2e7d8f",None,"mayo haidilao chewy patagonia chick-fil-a gov.uk 7-eleven usaa care"),
 ("08","08-mastery-play.html","Mastery & Play — LEGO, Apple, Duolingo","PART II · ARCHETYPES","#d64541",None,"lego apple duolingo learning play mastery"),
 ("09","09-festival-question.html","Are Festivals Harder?","PART III · THE FESTIVAL QUESTION","#8e5bb5","assets/img/participation.jpg","festival emergence control raw genuine kids connection"),
 ("10","10-failure-and-decay.html","Failure & Decay — Fyre, Disney, USAA","PART III · BOUNDARY CONDITIONS","#b23a2e",None,"fyre disney usaa failure decay shadow gatekeeping manipulation"),
 ("11","11-scorecard.html","The Five-Star Scorecard","PART IV · MEASURE IT","#c9a227",None,"scorecard audit measure 100 points calculator"),
 ("12","12-thirty-day-playbook.html","The 30-Day Playbook","PART IV · DO IT","#2e7d4f",None,"playbook 30 day checklist worksheet redesign follow"),
 ("13","13-evidence-and-sources.html","Evidence, Sources & Honest Gaps","APPENDIX","#5b6577",None,"evidence sources dossiers confidence verify gaps method"),
]

BASE = "https://logansolamanhermes.github.io/five-star-guide/"
HERO_ALT = {
 "assets/img/euphoria.jpg": "Illustrative festival main stage at night with confetti (generated image, not a real festival)",
 "assets/img/serenity.jpg": "Illustrative serene resort pavilion at dawn (generated image, not a real property)",
 "assets/img/desire.jpg": "Illustrative luxury boutique private salon (generated image, not a real boutique)",
 "assets/img/participation.jpg": "Illustrative communal festival feast under bamboo architecture (generated image, not a real festival)",
}

def shell(page, body):
    num, file, title, kicker, accent, hero, kw = page
    idx = PAGES.index(page)
    nav = "\n".join(
        f'<a href="{"./" if p[1]=="index.html" else p[1]}" class="{"on" if p[1]==file else ""}"{" aria-current=\"page\"" if p[1]==file else ""}><span class="n">{p[0]}</span>{p[2]}</a>'
        for p in PAGES)
    hero_html = ""
    if hero:
        hero_html = f'''<div class="hero"><img src="{hero}" alt="{HERO_ALT.get(hero,"")}" width="1600" height="900" decoding="async" fetchpriority="high">
<div class="cap"><div class="kicker">{kicker}</div><h1>{title}</h1>
<p>{HERO_SUB.get(file,"")}</p></div></div>'''
    else:
        hero_html = f'''<div class="hero plain"><div class="kicker">{kicker}</div>
<h1>{title}</h1>
<p>{HERO_SUB.get(file,"")}</p></div>'''
    prev = PAGES[idx-1] if idx > 0 else None
    nxt = PAGES[idx+1] if idx < len(PAGES)-1 else None
    pn = '<div class="prevnext">'
    pn += f'<a href="{"./" if prev[1]=="index.html" else prev[1]}"><small>← PREVIOUS · {prev[0]}</small>{prev[2]}</a>' if prev else '<span></span>'
    pn += f'<a href="{"./" if nxt[1]=="index.html" else nxt[1]}" style="text-align:right"><small>NEXT · {nxt[0]} →</small>{nxt[2]}</a>' if nxt else ''
    pn += '</div>'
    pages_json = json.dumps([{"num":p[0],"file":p[1],"title":p[2],"keywords":p[6]} for p in PAGES])
    desc = HERO_SUB.get(file, title).replace('"', "'")
    canon = BASE + ("" if file == "index.html" else file)
    og_img = BASE + (hero or "assets/img/euphoria.jpg")
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — The Five-Star Feeling</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#14213d">
<meta property="og:type" content="{"website" if file=="index.html" else "article"}">
<meta property="og:site_name" content="The Five-Star Feeling">
<meta property="og:title" content="{title} — The Five-Star Feeling">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1600"><meta property="og:image:height" content="900"><meta property="og:image:alt" content="Illustrative image generated for The Five-Star Feeling guide">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title} — The Five-Star Feeling">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{og_img}">
<script type="application/ld+json">{{"@context":"https://schema.org","@type":"Article","headline":"{title} — The Five-Star Feeling","description":"{desc}","url":"{canon}","image":"{og_img}","inLanguage":"en","dateModified":"2026-12-15"}}</script>
<link rel="stylesheet" href="assets/css/guide.css">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Cpath d='M16 2l4.2 8.6L29 12l-6.4 6.2L24 27l-8-4.2L8 27l1.4-8.8L3 12l8.8-1.4z' fill='%23c9a227'/%3E%3C/svg%3E">
<style>:root{{--accent:{accent}}}</style></head>
<body>
<a class="skip" href="#content">Skip to content</a>
<header class="masthead"><button class="burger" id="burger" aria-label="Open navigation" aria-expanded="false" aria-controls="side">☰</button>
<a class="brand" href="./">The <b>Five-Star</b> Feeling<small>EXPERIENCE GUIDE · V2.1 · 15 DEC 2026</small></a>
<nav aria-label="Key sections"><a href="11-scorecard.html">Scorecard</a><a href="12-thirty-day-playbook.html">30-Day Playbook</a><a href="13-evidence-and-sources.html">Evidence</a></nav>
<button class="searchbtn" id="searchbtn" aria-haspopup="dialog" aria-keyshortcuts="Control+K Meta+K">Search… <kbd>CTRL K</kbd></button></header>
<div class="layout">
<aside class="side" id="side"><div class="side-h">CONTENTS</div><nav aria-label="Guide contents">{nav}</nav>
<div class="side-h">THE STUDY</div><p style="font-size:13px;color:var(--mut);padding:0 10px">Built from 26 sourced dossiers (45,827 words); key gaps labelled in §13. V2.1 adds gate status per case, tied ranks and tiered score reading after an independent audit.</p></aside>
<main id="content">{hero_html}<article>{body}{pn}
<footer>The Five-Star Feeling v2.1 (15 Dec 2026) — built from 26 sourced case dossiers. Scores are analyst judgements from dossier evidence, not measurements. Brand names belong to their owners; this guide is independent analysis, not endorsement. Images are illustrative, generated for this guide — not photographs of the brands discussed.</footer>
</article></main></div>
<div class="searchbox" id="searchbox" role="dialog" aria-modal="true" aria-labelledby="searchlabel"><div class="box"><label for="searchinput" id="searchlabel" class="side-h">SEARCH THE GUIDE</label><input id="searchinput" placeholder="Search the guide…" autocomplete="off"><p id="searchcount" aria-live="polite" style="font-size:13px;color:var(--mut);margin:8px 2px 0"></p><div id="searchresults"></div></div></div>
<script type="application/json" id="pages-data">{pages_json}</script>
<script src="assets/js/guide.js"></script>
</body></html>'''

HERO_SUB = {
 "index.html":"What AMAN, Hermès, Wonderfruit and Tomorrowland teach every brand about unforgettable experience — tested against 26 cases, from a free Saturday run to a government website.",
 "01-what-five-stars-means.html":"Five stars is not luxury, price, or polished service. It is a designed emotional transformation that people remember and retell.",
 "02-eight-principles.html":"One feeling, a threshold, an identity, designed friction, sensory coherence, recognition, a peak and ending, and an afterlife. Every case in the study, scored against all eight.",
 "03-serenity.html":"Subtraction as luxury: remove stimulation, remove self-consciousness, remove every reason to think about the machinery.",
 "04-desire.html":"Craft, scarcity and ritual — and the shadow side: friction only creates meaning when it is legible as fair, including to those who fail.",
 "05-participation.html":"The customer is not the audience. The customer is a co-author — of the feast, the run, the tribe.",
 "06-euphoria.html":"Myth, world-building and collective release at 400,000-person scale — and the same mechanics in a baseball stadium and a discount store.",
 "07-care.html":"The hardest test: people who are ill, grieving, hungry, queueing, or filing a tax return. Care is where five stars is earned or exposed.",
 "08-mastery-play.html":"Progress you can see, failure that doesn't humiliate, and a peak the customer authors themselves.",
 "09-festival-question.html":"Logan's question: is a festival harder to make five-star because the value is people connecting like kids? Short answer: harder to control, not harder to make great.",
 "10-failure-and-decay.html":"A foolproof guide must explain failure: the promise without operations, magic killed by complexity, and excellence that quietly drains away.",
 "11-scorecard.html":"Score your own experience against the eight principles. Be honest — the positive cases average 82.4, and none scores 100.",
 "12-thirty-day-playbook.html":"Four weeks, one fix at a time: map it, fix the threshold and ending, design one peak, name the tribe. Checkboxes save in your browser.",
 "13-evidence-and-sources.html":"How this guide was researched, what is verified, what is organiser-reported, and what we refuse to assert.",
}

CONTENT = {}

CONTENT["index.html"] = """
<p class="stars">★ ★ ★ ★ ★</p>
<p class="lede">Ask what a five-star experience is and most people picture luxury: a resort, a handbag, a festival main stage. This guide started with exactly those examples — <b>AMAN, buying a bag at Hermès, Wonderfruit, Tomorrowland</b> — then tried to break its own theory against 22 more cases: a hospital, a free weekly run, a pet-food company, an airport, a government website, a convenience store, and two famous failures.</p>
<p>The theory survived, but it changed. Price alone does not explain the ranking — with only 26 cases and no price term in the instrument, that is as far as the evidence goes. The highest-scoring case is Tomorrowland (95) — and <b>parkrun</b> (93), free and volunteer-led every Saturday, sits in the same top tier as Hermès (90) — within score-reading error of each other (§11). A government website scores 75. A discount store full of deliberate chaos scores 68 and still teaches something the resort cannot.</p>
<div class="callout truth"><div class="t">The thesis</div>
<p style="font-size:19px;margin:6px 0"><b>A five-star experience leaves customers with a new sentence about themselves — looked after, chosen, capable, belonging — and operations reliable enough that the sentence survives contact with reality.</b></p>
<p>Both halves matter. Feeling without operations is Fyre Festival. Operations without feeling is a competent three stars nobody talks about. The sentence is real only if it shows up in behaviour: return, referral, unprompted retelling — or, for everyday services, trust compounding across unmemorable visits. This guide is a set of hypotheses about how to produce it, not a measurement of it (§13).</p></div>
<div class="callout"><div class="t">The one-line operating lesson</div><p>Most brands over-control the emergent moments (community, play, discovery) and under-build the controlled ones (arrival, queue, ending, complaint). <b>Swap the effort.</b></p></div>
<h2>How to use this guide</h2>
<div class="grid">
<div class="card"><h3>1 · Understand (§01–02)</h3><p>The definition, the star ladder, and the eight principles every case was scored against.</p></div>
<div class="card"><h3>2 · Steal (§03–08)</h3><p>Six archetypes — Serenity, Desire, Participation, Euphoria, Care, Mastery &amp; Play. Find yours, then steal from the others.</p></div>
<div class="card"><h3>3 · Stress-test (§09–10)</h3><p>The festival question, plus failure and decay: where the framework breaks and how it was revised.</p></div>
<div class="card"><h3>4 · Apply (§11–12)</h3><p>Score your own experience honestly, then run the 30-day playbook. §13 shows the evidence and the gaps.</p></div>
</div>
<h2>The study at a glance</h2>
<table><tr><th>Hero cases</th><th>Archetype co-leads</th><th>Mini-cases</th><th>Negative cases</th></tr>
<tr><td>AMAN · Hermès · Wonderfruit · Tomorrowland</td><td>Mayo Clinic · LEGO House</td>
<td>Haidilao, Chewy, Changi, parkrun, Don Don Donki, Aesop, Trader Joe's, Patagonia, Chick-fil-A, Apple Store, Duolingo, Savannah Bananas, teamLab Borderless, GOV.UK, Dreamforce, 7-Eleven Japan, CrossFit, USAA</td>
<td>Fyre Festival · Disney parks complexity</td></tr></table>
<p style="font-size:14px;color:var(--mut)">"Co-leads" are chosen to teach their archetype's design question, not because they hold its highest score.</p>
<p>Coverage: free to ultra-luxury; physical, digital and hybrid; B2C, B2B and government; Asia, Europe, North America and Australia-origin; customers arriving euphoric, ill, grieving, bored, hungry, or just needing milk at 2am. Each case has a full dossier — primary source, customer voice, measurable outcome, shadow side — summarised in §13.</p>
<div class="callout warn"><div class="t">Honesty rule</div><p>Where a famous claim could not be verified — AMAN staff ratios, Hermès allocation formulas, Wonderfruit's carbon accounting — this guide says so instead of repeating it. A guide about trust should be trustworthy. Scores are analyst judgements from the dossier evidence, not measurements.</p></div>
"""

CONTENT["01-what-five-stars-means.html"] = """
<p class="lede">A hotel star rating measures facilities. This guide measures something else: what happens to the person.</p>
<h2>The star ladder</h2>
<table><tr><th>Stars</th><th>What the customer feels</th><th>What they do afterwards</th></tr>
<tr><td>★</td><td>It works. Barely.</td><td>Forgets it instantly.</td></tr>
<tr><td>★★</td><td>Reliable. No surprises.</td><td>Returns out of habit or convenience.</td></tr>
<tr><td>★★★</td><td>Pleasant. Competent. Friendly.</td><td>Recommends if asked.</td></tr>
<tr><td>★★★★</td><td>Memorable. Something stood out.</td><td>Tells the story when the topic comes up.</td></tr>
<tr><td>★★★★★</td><td><b>Changed.</b> Calmer, chosen, braver, belonging, capable.</td><td>Retells it unprompted. Returns like a pilgrimage. Recruits others.</td></tr></table>
<p>The jump from four to five is not more polish. It is a change in the customer's story about themselves: <i>I am someone who is looked after. I was chosen. I belong to these people. I can do hard things. I made this.</i> Every hero case sells that sentence; the product is the delivery vehicle.</p>
<h2>Memory is the product</h2>
<p>People do not remember experiences as averages. The peak–end rule — a widely used finding in behavioural research (theory sources noted in §13) — says we judge an experience largely by its most intense moment and how it ended, not by the sum of its minutes. That is why a hospital can be five-star (the peak is clarity: <i>finally, someone explained what is wrong with me</i>), why a pet-food company earns loyalty at the moment a pet dies (the ending is handled with grace), and why a two-hour queue can be forgiven if the wait itself was designed.</p>
<p>But the study forced a correction: <b>retellability is sufficient, not necessary.</b> GOV.UK and 7-Eleven Japan are not stories anyone tells at dinner. Their quality is trust compounding across hundreds of unmemorable, flawless micro-visits. For daily experiences, the goal is not a peak. It is the absence of dread.</p>
<h2>Experience is a product, not a garnish</h2>
<p>Pine &amp; Gilmore's Experience Economy framework separates entertainment, education, esthetics and escapism — and the cases map cleanly: Tomorrowland is escapism, LEGO House and Duolingo are education-as-play, AMAN and Aesop are esthetics, the Savannah Bananas are entertainment rebuilt from the rules up. The mistake is treating experience as decoration on a product. In the top-scoring cases, the experience is designed as deliberately as the product, with operations, staffing and economics built around it — see §10 for what happens when only the marketing is designed.</p>
<h2>What would prove this guide wrong?</h2>
<p>A framework that cannot fail is a slogan. Predeclared test: cases scoring 4–5 on every principle should show return, referral or retelling evidence stronger than a matched case scoring 3 or below on at least three principles; and an intervention that moves a principle should move customer behaviour. That test is <b>unrun</b>: none of the 26 cases is an intervention study, outcomes are largely organiser-reported, and all cases are cross-sectional. Treat the principles as analyst-scored hypotheses awaiting exactly that test (§13).</p>
<div class="callout"><div class="t">Try this now</div><p>Write down the last experience you retold unprompted. What was the peak? How did it end? What sentence about yourself did it give you? That is your five-star reference point — and it probably cost less than you expect.</p></div>
<h2>What five stars is not</h2>
<ul>
<li><b>Not price alone.</b> parkrun (free, 93) and Hermès (ultra, 90) sit in the same top tier in this study — within score-reading error (§11) — but the instrument has no price/value term and the sample is small, so the honest claim is narrower: price is neither necessary nor sufficient here.</li>
<li><b>Not friendliness.</b> Smiles without systems decay; see USAA in §10.</li>
<li><b>Not novelty.</b> teamLab astonishes but repeat-visit evidence is thin, and it scores 73 — identity, recognition and afterlife are thin. Wonder without belonging fades.</li>
<li><b>Not control.</b> The best festival moments are emergent. You design conditions, not euphoria (§09).</li>
<li><b>Not for everyone.</b> Don Don Donki's chaos delights hunters and exhausts others. Five-star for a tribe can be a poor fit for everyone else — and that can be a valid strategy, if chosen honestly.</li>
</ul>
"""

CONTENT["02-eight-principles.html"] = """
<p class="lede">Eight principles, extracted from the four hero cases, then tested — and revised — against all 26. Each case dossier scores every principle 0–5.</p>
<table><tr><th>#</th><th>Principle</th><th>The question it answers</th><th>Weight</th></tr>
<tr><td>1</td><td><b>One feeling</b></td><td>Can you name the transformation in one word? Peace, chosen, belonging, euphoria, held, capable.</td><td>15</td></tr>
<tr><td>2</td><td><b>The threshold</b></td><td>Is there a designed crossing from the ordinary world into yours — the first 90 seconds?</td><td>10</td></tr>
<tr><td>3</td><td><b>Identity</b></td><td>What does the customer become? A name, a role, a tribe — Amanjunkie, Wonderer, People of Tomorrow, parkrunner.</td><td>15</td></tr>
<tr><td>4</td><td><b>Designed friction</b></td><td>Did you remove friction that humiliates or wastes time, and keep only friction that creates meaning — earned and visibly fair?</td><td>15</td></tr>
<tr><td>5</td><td><b>Sensory coherence</b></td><td>Do space, sound, scent, language, packaging, staff behaviour and UI tell one story?</td><td>10</td></tr>
<tr><td>6</td><td><b>Recognition</b></td><td>Is the customer seen — by a person who remembers them, or a tribe that accepts them?</td><td>10</td></tr>
<tr><td>7</td><td><b>Peak &amp; ending</b></td><td>Is there a designed moment people retell, and a deliberate close with a memory object?</td><td>15</td></tr>
<tr><td>8</td><td><b>The afterlife</b></td><td>Does it continue between visits — community, rituals of return, a relationship after the transaction?</td><td>10</td></tr></table>
<h2>How the evidence revised the principles</h2>
<ul>
<li><b>Friction must be legible as fair — including to those who fail.</b> Hermès waiting creates desire for winners and resentment for losers who cannot see the rules. Disney's paid line-skipping felt extractive because it monetised a problem Disney created. Count total friction: time + money + attention + fairness, across the whole party.</li>
<li><b>The peak need not be spectacle.</b> Mayo Clinic's peak is clarity. Chewy's is an ending. AMAN distributes micro-anticipations instead of one engineered climax — and scores 3/5 on peak, its weakest principle. That is a trade-off, not a flaw.</li>
<li><b>Identity can be permission, not status.</b> parkrun's tail walker (mandatory in UK events) means no participant finishes last alone. Belonging with low hierarchy scores a perfect 5.</li>
<li><b>The threshold can be a state, not a door.</b> teamLab Borderless has no map and no fixed route; being lost <i>is</i> the threshold, sustained for the whole visit (typically 1.5–2 hours).</li>
<li><b>Recognition scales two ways.</b> Personally (AMAN staff continuity and preference memory, Trader Joe's crew conversation) or tribally (tribal recognition at festival scale — Tomorrowland reports attendance of ~400,000 across two weekends; membership is not evidenced). Pick the one your economics allow.</li>
</ul>
<div class="callout truth"><div class="t">The operating rule underneath all eight</div>
<p>Disney's much-quoted ordered keys — safety, courtesy, inclusion, show, efficiency — and Ritz-Carlton's three steps — warm greeting by name, anticipation, fond farewell by name — point at the same truth: <b>systems first, smiles second.</b> Every principle above fails if the basics (safety, reliability, honesty) fail. Fyre Festival is the proof by counterexample.</p></div>
<h2>Gates first, then differentiators</h2>
<p>An additive score has a flaw: 5 on seven principles and 0 on recognition still totals 90. That cannot be five-star — nobody was seen. So v2.0 adds <b>gates</b> that cap the total regardless of points: <b>safety, reliability, honesty, access, and being seen by a person or a tribe</b>. Fail a gate and the experience is not five-star yet, however dazzling the rest. The eight principles then differentiate <i>above</i> the gate. The scorecard (§11) enforces this.</p>
<h2>Scoring anchors (0 / 3 / 5)</h2>
<table><tr><th>Score</th><th>Meaning</th><th>Evidence bar</th></tr>
<tr><td>0</td><td>Absent or harmful</td><td>Customers name it as a problem unprompted</td></tr>
<tr><td>3</td><td>Present but generic</td><td>A mechanism exists; a competitor could copy it tomorrow</td></tr>
<tr><td>5</td><td>Signature</td><td>A named ritual/system customers retell; removing it would change the brand</td></tr></table>
<p>Weights are judgement, not science: recomputing all 26 cases with equal weights moves every case by at most 1.5 points. Read scores as <b>tiers, not ranks</b>: one notch of rater disagreement on a 15-weight principle moves a total by 3 points, and no inter-rater test has been run, so treat ±3 as a minimum error band and ±5 as plausible. Never let a one-point gap drive a decision. One piece of evidence may score on only one principle — no double-counting the same gesture as both peak and afterlife.</p>
<h2>Archetype assignment rule</h2>
<p>Name one <b>primary</b> archetype (it governs the design question) and at most one secondary (it governs the flavour). "Discovery" — treasure-hunt browsing at Don Don Donki and Trader Joe's — is a flavour, not a seventh archetype. If you cannot pick a primary, you have a positioning problem, not an archetype. And check the archetype is perceived by customers, not only intended by you.</p>
<h2>Reading the archetype chapters</h2>
<p>§03–08 each follow the same template: the feeling, how the threshold/peak/ending work, the operations underneath, the shadow side, and <b>steal this</b> — transferable moves at low, mid and high budget. Scores quoted are weighted totals from §11.</p>
"""

CONTENT["03-serenity.html"] = """
<p class="lede">Serenity is subtraction: remove stimulation, remove decisions, remove self-consciousness — until the guest's nervous system stands down.</p>
<figure><img loading="lazy" decoding="async" width="1600" height="900" src="assets/img/serenity.jpg" alt="Serene resort pavilion at dawn"><figcaption>Illustrative image generated for this guide — not an AMAN property.</figcaption></figure>
<h2>AMAN — recognition as a capacity (86/100)</h2>
<p>AMAN's model is small properties, a strong sense of place, and anticipatory, non-intrusive service: needs met before they are voiced, no theatre about it. The dossier's key finding is that recognition here is not a script but a <b>capacity</b> — few guests, staff continuity and discretion make being-known structurally possible. Devotees even have a name: Amanjunkies. That is identity (§02.3) earned by restraint.</p>
<div class="callout warn"><div class="t">Truth check</div><p>Published staff-to-guest ratios for AMAN conflict (estimates range roughly 3:1 to 6:1) and repeat-guest share estimates conflict too; AMAN does not publish these in the sources found. This guide therefore asserts the <i>model</i> — small, place-led, anticipatory — not a ratio. Anyone quoting you an exact AMAN ratio is guessing.</p></div>
<p>AMAN's weakest principle is peak &amp; ending (3/5): there is no engineered climax, only distributed micro-anticipations. For serenity that is coherent — a climax would break the spell — but it means the memory is a mood, and moods are harder to retell than moments. The afterlife — return pilgrimages and the collection ritual among devotees — compensates.</p>
<h2>Changi Airport — serenity inside infrastructure (79/100)</h2>
<p>An airport is where serenity should be impossible: security, queues, anxiety. Changi — with Jewel's Rain Vortex and forest valley drawing even non-flying locals — proves the archetype works inside compulsory infrastructure. Its tension is instructive: efficiency, security and commerce compete with calm, so "one feeling" scores 4, not 5. Infrastructure can be five-star, but it must negotiate with its other jobs.</p>
<h2>Aesop — ritual at retail scale (87/100)</h2>
<p>Each Aesop store is locally designed, yet the ritual codes recur: the basin, the hand-washing, the unhurried consultation (documented in customer accounts; not audited store-by-store). Consistency lives in the <i>ritual and sensory codes</i>, not identical architecture. That is the scalable version of serenity: standardise the feeling, localise the shell. Watchpoint from the dossier: standardisation risk under new ownership — serenity brands are at risk from rollout templates.</p>
<h2>Steal this</h2>
<table><tr><th>Budget</th><th>Move</th></tr>
<tr><td>Low</td><td>Remove one decision from arrival. Pre-fill, pre-decide, or pre-empt the first question every customer asks. Silence is a feature: cut announcements, signage and upsells, and measure complaints before and after.</td></tr>
<tr><td>Mid</td><td>Design one constant ritual (Aesop's basin) that happens in every location/channel, and let everything else localise around it.</td></tr>
<tr><td>High</td><td>Buy capacity for recognition: fewer customers per staff member, staff continuity on repeat visits, discretion as a trained skill. Recognition cannot be scripted into existence at high ratios.</td></tr></table>
"""

CONTENT["04-desire.html"] = """
<p class="lede">Desire is the feeling of being chosen. Hermès is its masterclass — and its warning label.</p>
<figure><img loading="lazy" decoding="async" width="1600" height="900" src="assets/img/desire.jpg" alt="Luxury boutique private salon ritual"><figcaption>Illustrative image generated for this guide — not a Hermès boutique.</figcaption></figure>
<h2>How the ritual works (90/100)</h2>
<p>The verified core: Kelly, Birkin and Constance bags are store-only, not sold online; craft is real and central to the house's identity; the purchase ritual — appointment, private room, the reveal, the orange box — is consistently described across customer accounts. Identity scores 5: owning the bag signals membership. Peak &amp; ending scores 5: the reveal is engineered, and the box itself is the memory object. Afterlife scores 5: repair and collector culture keep the relationship alive for years (resale value is deliberately not credited here, given the shadow side below).</p>
<div class="callout warn"><div class="t">Truth check — read before copying</div>
<p>The exact allocation system — pre-spend thresholds, annual quotas, advisor discretion formulas — is <b>not published by Hermès</b>. What circulates is customer lore, reported inconsistently. A 2024 US class action alleged conditioning of bag sales on other purchases; Hermès denies conditioning, and the dossier could not verify the suit's procedural outcome from a strong source, so this guide does not state one. Do not build a strategy on lore.</p></div>
<h2>The shadow: friction legible as fair</h2>
<p>Designed friction scores only 3/5 — the lowest of any hero case. Waiting, journeying and earning create meaning <i>when the rules feel fair</i>. Opaque allocation creates the opposite for those who fail: humiliation, suspicion of favouritism, and a secondary market that rewards resellers over lovers of the craft. The principle, revised by this case: <b>if people must earn it, publish how earning works — or accept that the losers' story becomes your brand story too.</b></p>
<h2>Steal this</h2>
<table><tr><th>Budget</th><th>Move</th></tr>
<tr><td>Low</td><td>Make the reveal a ritual: packaging, unboxing, handover, first-use moment. The orange box carries the memory long after the purchase.</td></tr>
<tr><td>Mid</td><td>Real scarcity with published rules: limited runs, numbered editions, transparent waitlists with position visibility. Fair queues create desire; opaque queues create forums full of anger.</td></tr>
<tr><td>High</td><td>Advisor relationships with continuity — the same human, remembering preferences across years — plus lifetime repair. Desire compounds when the object is maintained, not replaced.</td></tr></table>
<p>Never steal: artificial humiliation, spend-to-unlock opacity, or gatekeeping that filters by anything other than genuine capacity and craft. That is not desire design; it is rent extraction wearing desire's clothes.</p>
"""

CONTENT["05-participation.html"] = """
<p class="lede">Participation means the customer co-authors the experience. Done well, it produces the strongest identity in the study — because people defend what they helped build.</p>
<figure><img loading="lazy" decoding="async" width="1600" height="900" src="assets/img/participation.jpg" alt="Communal festival feast under bamboo architecture"><figcaption>Illustrative image generated for this guide — not Wonderfruit.</figcaption></figure>
<h2>Wonderfruit — sustainable hedonism (89/100)</h2>
<p>Wonderfruit's design ethos is "sustainable hedonism": structures built to make people listen, talk, eat, drink, dance and perform together; an entrance inspired by mindful walking; shared-table feasts; workshops where you make rather than watch. The threshold scores 5 — you slow down before you arrive. The afterlife scores 5 — the land itself is rewilded between editions, so the festival's memory object is a living place.</p>
<div class="callout warn"><div class="t">Truth check</div><p>Wonderfruit's carbon-neutral-since-2018 claim is organiser-reported; independent analysis found it not fully verifiable, with flight share and methods opaque. Attendance, return-rate and economic-impact figures are likewise organiser/media-reported without clear methods. Admire the design; audit the accounting before repeating it. Shadow: premium pricing and transport filter who can participate, and past safety reporting needs stronger verification before detailed use — see dossier.</p></div>
<h2>parkrun — identity by permission (93/100)</h2>
<p>Free, weekly, volunteer-led 5km: "free, weekly, for everyone, forever." A tail walker (mandatory in UK events) means no participant finishes last alone. Identity, threshold, friction and recognition all score 5 — with no product, no price and deliberately low-production sensory design (3/5). In this analyst's judgement parkrun is the study's most important case for operators: <b>belonging can be built from ritual, permission and recognition alone.</b> Its shadow is real too — governance disputes show that even permission-based tribes must handle fairness and records carefully.</p>
<h2>The tribe spectrum</h2>
<table><tr><th>Case</th><th>Score</th><th>Participation mechanic</th><th>Shadow</th></tr>
<tr><td>CrossFit</td><td>88</td><td>Shared suffering, recognition, identity inside and beyond the "box"</td><td>Belonging as pressure; identity crises when leadership fails the tribe; elite-end safety failure (2024 Games death, open-water events suspended)</td></tr>
<tr><td>Trader Joe's</td><td>82</td><td>Curated discovery + crew recognition; no loyalty-card data layer</td><td>Private-company figures are estimates; labour questions need current checks</td></tr>
<tr><td>Dreamforce</td><td>82</td><td>B2B festival: Trailblazer identity, giving back, year-round Trailhead community</td><td>Commercial agenda can outrun tribe purpose; insider-skewed voice</td></tr></table>
<h2>Steal this</h2>
<table><tr><th>Budget</th><th>Move</th></tr>
<tr><td>Low</td><td>Give customers a role with a name and one job: host, tail walker, first-timer buddy. Roles create identity faster than logos.</td></tr>
<tr><td>Mid</td><td>One co-creation ritual per visit — make, vote, build, perform, feast together. Spectators forget; participants recruit.</td></tr>
<tr><td>High</td><td>A between-visits home: community, land, clubhouse, annual gathering. The afterlife is where participation compounds.</td></tr></table>
"""

CONTENT["06-euphoria.html"] = """
<p class="lede">Euphoria is collective release inside a built world. Tomorrowland is the benchmark; the mechanics also work in a minor-league ballpark and a discount store.</p>
<figure><img loading="lazy" decoding="async" width="1600" height="900" src="assets/img/euphoria.jpg" alt="Festival main stage at night with confetti"><figcaption>Illustrative image generated for this guide — not Tomorrowland.</figcaption></figure>
<h2>Tomorrowland — reported attendance of ~400,000 (95/100)</h2>
<p>Annual theme and mythology, an alternate universe, and an identity — People of Tomorrow — that attendees hold year-round. Identity, threshold, peak and afterlife all score 5. Reported evidence: after a 2025 main-stage fire, the festival went ahead. One event <i>suggests</i> — it does not show, and satisfaction evidence is not in the dossier — that <b>the system, not the icon, carries the feeling</b>. Treat it as a prompt to build redundancy, not as proof.</p>
<div class="callout warn"><div class="t">Truth check</div><p>Attendance and nationality counts are organiser-reported and occasionally inconsistent between the organiser's own pages; sellout times and package guest counts are secondary-reported; profitability is not published. The experience design is well evidenced; the exact numbers are not.</p></div>
<h2>Same mechanics, other worlds</h2>
<table><tr><th>Case</th><th>Score</th><th>What it proves</th></tr>
<tr><td>Savannah Bananas</td><td>87</td><td>Rewrite the rules to delete lulls: two-hour limit, fan-caught foul ball is an out, entertainment designed into every gap. You may redesign the product itself around feeling. Weakness: no designed closing ritual found (peak &amp; ending 3/5).</td></tr>
<tr><td>teamLab Borderless</td><td>73</td><td>Immersion without identity: artworks move, respond, and there is no map. Astonishing, but recognition/afterlife are thin — wonder alone does not compound.</td></tr>
<tr><td>Don Don Donki</td><td>68</td><td>Designed chaos: compression display, maze aisles, treasure hunt. The anti-AMAN — maximalist coherence. Delights hunters, exhausts others; identity and recognition score 2. Chaos is a strategy, not an accident.</td></tr></table>
<h2>Steal this</h2>
<table><tr><th>Budget</th><th>Move</th></tr>
<tr><td>Low</td><td>Name your people and give them one shared ritual moment per visit — a countdown, a song, a lights-down second. Collective synchrony is cheap and unforgettable.</td></tr>
<tr><td>Mid</td><td>Build a small world with its own language, currency, map or mythology. Worlds are remembered; venues are not.</td></tr>
<tr><td>High</td><td>Design for the icon's failure: if your stage, star or signature moment vanished tomorrow, what carries the feeling? Build that redundancy before you need it.</td></tr></table>
"""

CONTENT["07-care.html"] = """
<p class="lede">Care is the archetype where customers arrive vulnerable — ill, grieving, hungry, queueing, or dreading a form. It is also where five-star claims are most often exposed as marketing.</p>
<h2>Mayo Clinic — the peak is clarity (80/100)</h2>
<p>Patient at the centre, multispecialty teams, deliberately unhurried interactions. Recognition scores 5: being heard by experts who coordinate around you. The peak is not spectacle but understanding. Honest gaps: no verified representative satisfaction figure was found, and access/cost criticism in the dossier relies partly on older sources — care for those who reach Mayo is not the same question as who can reach it.</p>
<h2>Chewy — care when there is nothing left to sell (86/100)</h2>
<p>When a pet dies and a subscription is cancelled, customer accounts consistently describe refunds, suggestions to donate the food, flowers and handwritten cards. Peak &amp; ending and afterlife both score 5 — flagged in §11 as a possible double-count of the same gestures, for the next re-score. The lesson generalises brutally well: <b>how you treat people at the end of the relationship is the brand.</b> Caveat: the gestures are well attested by customers but not published as a guaranteed entitlement — and the dossier makes no causal claim linking them to Chewy's financial metrics.</p>
<h2>Everyday care — and its sibling, reliability</h2>
<p>Honest taxonomy note: half this chapter is not vulnerability-care but <b>reliability/infrastructure</b> — GOV.UK, 7-Eleven Japan, and (in §03) Changi. Their feeling is relief: trust compounding across hundreds of unmemorable, flawless micro-visits. Same chapter, different design brief: care optimises the worst moment; reliability optimises the ten-thousandth ordinary one.</p>
<table><tr><th>Case</th><th>Score</th><th>Mechanic</th><th>Shadow / gap</th></tr>
<tr><td>Patagonia</td><td>89</td><td>Repair, buy-back, resale: the peak arrives years after purchase, when the jacket returns mended. Ending refused — custody transferred.</td><td>Loyalty/revenue claims in secondary sources are thin; repair totals conflict by date/scope.</td></tr>
<tr><td>Haidilao</td><td>84</td><td>The queue — the worst moment — is compensated at many outlets with snacks, games and — at selected outlets — manicures (services vary by outlet); service anticipates embarrassment and removes it.</td><td>Friction compensated, not removed (3/5). Employee-condition evidence is anonymous reviews; group figures need annual-report check.</td></tr>
<tr><td>Chick-fil-A</td><td>80</td><td>"My pleasure" as trained system; longest drive-thru waits in cited 2019/2025 studies (though among the fastest once adjusted for cars in line) yet top drive-thru satisfaction — speed is not the feeling.</td><td>Its 11-year ACSI run ended June 2026 (Jersey Mike's 84, Chick-fil-A 83). Internal training language rests on an unofficially hosted document.</td></tr>
<tr><td>GOV.UK</td><td>75</td><td>Start with user needs, not department boundaries; one clear service, designed for accessibility. Relief as the design goal (75/100 is three-plus by total — see §11 thresholds; "five-star" here names the archetype ambition, not the score).</td><td>No recent representative whole-of-site satisfaction metric found; digital and assisted-access exclusion remain live shadow sides.</td></tr>
<tr><td>7-Eleven Japan</td><td>71</td><td>Fresh-food-led convenience as neighbourhood infrastructure (delivery frequency not primary-verified in this study) with daily frequency.</td><td>Friction transferred to franchisees and night staff; customer voice skews to foreign visitors.</td></tr>
<tr><td>USAA</td><td>67</td><td>Historically elite member care for military families — now a decay case (§10).</td><td>Regulator-penalty claims unverified against primary sources in this pass; verify before publishing.</td></tr></table>
<h2>Steal this</h2>
<table><tr><th>Budget</th><th>Move</th></tr>
<tr><td>Low</td><td>Fix the worst moment first: the queue, the cancellation, the bad-news call, the form. Script dignity there before adding delight anywhere else.</td></tr>
<tr><td>Mid</td><td>One unrequired gesture at relationship endings — refunds without interrogation, a handwritten note, a donation path. Endings are retold.</td></tr>
<tr><td>High</td><td>Coordinate around the person, Mayo-style: one coordinated team and plan, no repeating your story to five departments. Being known is the care.</td></tr></table>
"""

CONTENT["08-mastery-play.html"] = """
<p class="lede">Mastery &amp; Play: progress you can see, failure that doesn't humiliate, and a peak the customer authors themselves.</p>
<h2>LEGO House — the visitor authors the peak (87/100)</h2>
<p>Four play zones, a wristband that recognises you and saves your creations, identity and recognition both 5/5. The peak is not performed for you; you build it. Honest economics: standalone results are weak (a small 2023/24 net loss despite NPS 84 and 337,000 guests in 2024) — mastery experiences may be brand investments, not profit centres, and should be budgeted as such. Truth check: the often-repeated "freshly moulded bricks on exit" claim was not verified; do not publish it as fact.</p>
<h2>Apple Store — breakdown reframed as rescue (77/100)</h2>
<p>Stores as town squares: learn, get help, participate — not only buy. Sensory coherence 5/5. But recognition scores 3 and designed friction 3: repair capture and appointment friction cut against the mastery story. A reported 2026 redesign is report-only, not Apple-confirmed. Lesson: mastery brands are judged at the service desk, not the launch keynote.</p>
<h2>Duolingo — streaks, and where play becomes pressure (82/100)</h2>
<p>Visible progress, leagues, often-gentle failure — though hearts, streak anxiety and energy limits can punish beginners — daily frequency at free/low price, with scale anchored in SEC filings (64.9M average daily active users in the three months ended 30 Sep 2026). The counterexample test splits its friction in two: streaks are mostly earned and fair; energy/paywall mechanics that drain even on perfect lessons feel extractive. Same app, both sides of the friction line. Independent evidence for advanced fluency from the app alone is weak — mastery theatre is not mastery.</p>
<h2>Steal this</h2>
<table><tr><th>Budget</th><th>Move</th></tr>
<tr><td>Low</td><td>Make progress visible: a streak, a map, a before/after, a saved creation. People return to what they can see growing.</td></tr>
<tr><td>Mid</td><td>Design failure to be safe and instructive — retry without shame, help without a sales pitch. Humiliation kills learning and loyalty together.</td></tr>
<tr><td>High</td><td>A place (physical or digital) whose main job is practice and play, budgeted honestly as brand investment with its own success metrics.</td></tr></table>
"""

CONTENT["09-festival-question.html"] = """
<p class="lede">The question that started this guide: are music festivals harder to make five-star, because their value is people connecting like kids — raw and genuine?</p>
<h2>Short answer</h2>
<p><b>Harder to control. On this sample, not harder to make great</b> — two premium, design-led festivals reached the top tier; the study has no mid-tier festival sample and cannot show festivals in general are no harder. A resort controls nearly every touchpoint for a small number of guests (properties are few-roomed; exact scale is unpublished). A festival controls almost none of the variables that matter most — weather, crowd mood, who you stand next to — for tens or hundreds of thousands. So the design task inverts:</p>
<table><tr><th></th><th>Controlled experience (AMAN)</th><th>Emergent experience (festival)</th></tr>
<tr><td>Design object</td><td>The moment itself</td><td>The conditions for moments</td></tr>
<tr><td>Operations</td><td>Invisible, anticipatory</td><td>Invisible <i>and</i> load-bearing: water, shade, flow, safety, toilets</td></tr>
<tr><td>Emotion</td><td>Lowered arousal: peace</td><td>Raised arousal: euphoria, belonging</td></tr>
<tr><td>Failure mode</td><td>A visible seam breaks the spell</td><td>Over-polish kills rawness; under-build kills trust</td></tr>
<tr><td>Memory</td><td>A mood, retold softly</td><td>Stories, retold loudly, with co-authors</td></tr></table>
<h2>Why "like kids" is the product</h2>
<p>Both archetypes remove self-consciousness — AMAN by removing stimulation and audience, festivals by dissolving the individual into a crowd that gives permission to play. Childlike connection is not a by-product to be tidied; it is the transformation being sold. Over-scripting it (forced fun, phone-mediated everything, monetised spontaneity) destroys the asset. Under-building the base (Fyre) destroys it faster.</p>
<h2>The festival formula from the evidence</h2>
<ul>
<li><b>Invisible operations, maximal emotion.</b> Wonderfruit's mindful threshold and Tomorrowland's identity system sit on top of serious logistics. Safety and flow are the licence to feel.</li>
<li><b>Identity before arrival — or formed at the threshold.</b> Tomorrowland's People of Tomorrow arrive pre-recognised; Wonderfruit forms identity through its threshold ritual and shared practice on site. Either way, strangers must not stay strangers.</li>
<li><b>Designed serendipity.</b> Shared tables, workshops, wandering routes (teamLab's no-map principle) — collisions you cannot schedule but can make likely.</li>
<li><b>An afterlife.</b> Rewilded land, year-round community, next year's mythology. The festival ends; the belonging must not.</li>
</ul>
<h2>Instrument bias, admitted</h2>
<p>Two of the four hero cases are festivals, and 50 of the 100 scorecard points reward what festivals structurally own: identity, threshold, peak, afterlife. Part of the festival lead in this ranking is built into the instrument. Festivals are also a higher-variance bet — higher ceiling, fatter left tail (weather, crowd safety, one cancellation). "Not harder" means the design task is different, not that the risk is smaller. And this section generalises from two premium, design-led festivals; most festivals are not five-star.</p>
<table><tr><th>Transfers to any brand</th><th>Does not transfer</th></tr>
<tr><td>Invisible operations as the licence to feel; identity formed before arrival; designed serendipity; a closing ritual you control</td>
<td>The annual edition as built-in afterlife; one-time scarcity; crowd permission and altered states; tolerance for discomfort</td></tr></table>
<div class="callout"><div class="t">For non-festival operators</div><p>Ask which of your moments should be controlled and which should be emergent. Most brands over-control the emergent ones (community, play, discovery) and under-build the controlled ones (arrival, queue, ending, complaint). Swap the effort.</p></div>
"""

CONTENT["10-failure-and-decay.html"] = """
<p class="lede">A foolproof guide must explain failure. Three distinct ways five-star dies: never built, eroded by complexity, and drained by underinvestment.</p>
<h2>Fyre Festival — the promise without operations (6/100)</h2>
<p>Sold as luxury villas and gourmet dining on a private island; guests arrived to disaster-relief tents, inadequate infrastructure and cheese sandwiches; the event was cancelled. Court-established facts include a six-year sentence and investor losses above US$24m. Every principle scores 0–1 on delivered experience. The lesson is not "don't market." It is that <b>the one feeling is a promise operations must keep at scale</b> — and status identity sold without delivery shames customers rather than merely disappointing them. Fairness notes: not everyone involved was criminally charged, and upper ticket-price figures remain media-reported.</p>
<h2>Disney parks — magic eroded by complexity (69/100)</h2>
<p>Not a collapse — a partial erosion inside a still-strong experience, with the world's two most-visited parks in 2024. Paid line-skipping replaced free systems, then was renamed, variably priced and split into tiers; guest reporting describes a "designated scroller" glued to a phone from 7am. Designed friction scores 2/5. The refined principle: <b>count total friction — time, money, attention, fairness — across the whole party</b>, not queue minutes saved for the buyer. Disney-shared double-digit gains in ease of use and overall experience at Walt Disney World after 2024 (reported via Disney Tourist Blog) suggest the diagnosis was shared internally; Disneyland's change was largely rename-only, so do not generalise across resorts. No single representative public satisfaction series was found; treat dissatisfaction scale as directional.</p>
<h2>USAA — decay: the feeling drains while identity holds (67/100 current)</h2>
<p>Historically elite care for military families; recent reporting describes decline. Operator-reported retention is 96% even as complaint evidence mounts — a pattern consistent with identity and switching costs masking decay, though no verified time series proves the trend. Counterweight: USAA ranked highest in J.D. Power's 2025 individual-annuity study, albeit product-specific. Identity still scores 5 — its highest principle — which is precisely the masking mechanism. (The "73 historically" figure in the index is illustrative: one score changed, no historical dossier.) That is the trap: <b>retention is not delight.</b> By the time churn moves, the reservoir is empty. Measure feeling directly (complaint themes, effort scores, employee voice), not just whether people left.</p>
<h2>The shadow-side checklist</h2>
<ul>
<li><b>Gatekeeping</b> (Hermès): who fails, and can they see why?</li>
<li><b>Manipulation</b> (Duolingo energy mechanics): does the mechanic serve the customer's goal or only yours?</li>
<li><b>Labour transfer</b> (reported for 7-Eleven Japan and Haidilao on secondary/anonymous evidence — verify before asserting): whose exhaustion pays for the customer's ease?</li>
<li><b>Exclusion</b> (CrossFit pressure, Donki accessibility): who cannot participate, and is that chosen or accidental?</li>
<li><b>Complexity creep</b> (Disney): what did you add this year that customers must now learn?</li>
<li><b>Promise gap</b> (Fyre, Wonderfruit accounting): can operations and evidence cash every cheque marketing writes?</li>
</ul>
<p>Shadow sides must cost points, or they are decoration. In v2.0 they act through the gates (§02): a safety failure, dishonest claim or exclusionary access caps the total no matter how strong the feeling. CrossFit's 88 and Hermès' 90 are raw scores, therefore read as "striking experience, gate under scrutiny" — not clean verdicts. Final test, because the eight principles could also describe a casino: <b>is the transformation good for the customer?</b> If the sentence they leave with makes their life worse, it is not five-star. It is extraction with good lighting.</p>
<h2>Common mistakes</h2>
<ul>
<li>Designing the peak before fixing arrival, queue and ending (Fyre with better catering).</li>
<li>Copying scarcity without publishing the rules (desire curdles into resentment).</li>
<li>Scripting smiles over broken systems; friendliness is not a substitute for reliability.</li>
<li>Measuring retention and calling it delight (USAA's trap).</li>
<li>Adding a feature customers must learn, every year, forever (Disney's complexity creep).</li>
<li>Scoring yourself as your happiest customer instead of your failing one.</li>
</ul>
"""

SCORECARD_JS = """
<div class="callout" id="scorecard-app"><h2 class="t" style="border:0;padding:0;margin:0 0 6px">Interactive scorecard — gates first, then drag honestly</h2>
<fieldset style="border:1px solid var(--line);border-radius:10px;margin:14px 0"><legend><b>Gates</b> — untick any gate you fail; a failed gate caps the total at 64</legend>
<div id="gates"></div></fieldset>
<div id="sliders"></div>
<p><span class="bigscore" id="total">–</span> <span style="font-size:20px;color:var(--mut)">/ 100</span> <span id="capped" style="color:#b23a2e;font-weight:600"></span></p>
<p id="verdict" style="font-size:18px"></p><p id="weakest"></p><p id="sc-status" role="status" aria-live="polite" aria-atomic="true" style="position:absolute;left:-9999px"></p>
<button id="reset" type="button" class="searchbtn" style="background:var(--ink)">Reset scorecard</button>
<p style="font-size:13px;color:var(--mut)">Benchmarks (curated exemplars, scored for their intended tribe — compare your tribe score to these; use a failing-customer score to find fixes): Tomorrowland 95 · parkrun 93 · Hermès 90 · curated-exemplar average 82.4 (not a population norm) · Disney complexity 69 · Fyre 6. Read scores as tiers (±3 minimum): equal weights move every case by at most 1.5 points, and one rater notch on a heavy principle moves a total by 3. Your scores save in this browser.</p></div>
<noscript><style>#scorecard-app{display:none}</style><p><b>Scorecard without JavaScript:</b> rate each principle 0–5 (anchors in §02), multiply by its weight ÷ 5 — One feeling 15, Threshold 10, Identity 15, Designed friction 15, Sensory coherence 10, Recognition 10, Peak &amp; ending 15, Afterlife 10 — and add. Then check the gates: safety, reliability, honesty, access, being seen. Fail any gate and cap the total at 64.</p></noscript>
<script>
const P=[["One feeling",15,"Can you name the transformation in one word?"],["Threshold",10,"First 90 seconds designed?"],["Identity",15,"What does the customer become?"],["Designed friction",15,"Earned and visibly fair?"],["Sensory coherence",10,"One story across every sense and screen?"],["Recognition",10,"Seen by a person or a tribe?"],["Peak & ending",15,"A retold moment and a deliberate close?"],["Afterlife",10,"Alive between visits?"]];
const G=["Safety","Reliability","Honesty","Access","Being seen (person or tribe)"];
const wrap=document.getElementById('sliders'),gw=document.getElementById('gates');
function store(k,v){try{localStorage.setItem(k,v)}catch(e){}}
function read(k){try{return localStorage.getItem(k)}catch(e){return null}}
gw.innerHTML=G.map((g,i)=>`<label style="display:inline-block;margin:4px 14px 4px 0"><input type="checkbox" id="g${i}" ${read('fivestar:gate:'+i)==='0'?'':'checked'}> ${g}</label>`).join('');
wrap.innerHTML=P.map((p,i)=>{const r=read('fivestar:score:'+i);const v=r===null?3:Math.min(5,Math.max(0,+r||0));return `<div class="slider-row"><label for="s${i}"><b>${p[0]}</b><br><small id="d${i}">${p[2]}</small></label><input type="range" min="0" max="5" step="1" value="${v}" id="s${i}" aria-describedby="d${i}"><output id="v${i}" for="s${i}"><b>${v}/5</b></output></div>`}).join('');
let announceTimer=null;
function calc(persist){let t=0,weak=0,wgap=-1;P.forEach((p,i)=>{const v=+document.getElementById('s'+i).value;document.getElementById('v'+i).innerHTML='<b>'+v+'/5</b>';if(persist)store('fivestar:score:'+i,v);t+=v/5*p[1];const gap=(5-v)*p[1];if(gap>wgap){wgap=gap;weak=i}});
let failed=[];G.forEach((g,i)=>{const ok=document.getElementById('g'+i).checked;if(persist)store('fivestar:gate:'+i,ok?'1':'0');if(!ok)failed.push(g)});
const raw=Math.round(t),shown=failed.length?Math.min(raw,64):raw;
document.getElementById('total').textContent=shown;
document.getElementById('capped').textContent=failed.length?`(capped from ${raw} — gate failed: ${failed.join(', ')})`:'';
document.getElementById('verdict').textContent=failed.length?"Not five-star yet: fix the failed gate before designing feelings (§02, §10).":shown>=90?"Five-star territory — now protect it from decay (§10).":shown>=80?"Four-plus: memorable. One principle is holding you back.":shown>=65?"Three-plus: pleasant and competent. Customers recommend if asked.":shown>=45?"Reliable, forgettable. Start with the threshold and ending (§12).":"Fix operations and honesty before designing feelings (§10).";
document.getElementById('weakest').innerHTML=wgap===0?"No weakest principle — every slider is at 5. Now score as your failing customer.":"Biggest lever: <b>"+P[weak][0]+"</b> — "+P[weak][2]+" (potential +"+wgap+" points). The playbook (§12) sequences the fixes.";
clearTimeout(announceTimer);announceTimer=setTimeout(()=>{document.getElementById('sc-status').textContent='Score '+shown+' of 100. '+document.getElementById('verdict').textContent},400);}
P.forEach((p,i)=>document.getElementById('s'+i).oninput=()=>calc(true));
G.forEach((g,i)=>document.getElementById('g'+i).onchange=()=>calc(true));
document.getElementById('reset').onclick=()=>{P.forEach((p,i)=>document.getElementById('s'+i).value=3);G.forEach((g,i)=>document.getElementById('g'+i).checked=true);calc(true);setTimeout(()=>{document.getElementById('sc-status').textContent='Scorecard reset. Score 60 of 100.'},450)};
calc(false);
</script>
"""

CONTENT["11-scorecard.html"] = """
<p class="lede">The same eight principles, the same weights, applied to all 26 cases. Now apply them to yourself.</p>
""" + SCORECARD_JS + """
<h2>How to score honestly</h2>
<ul>
<li><b>Score delivered, not advertised.</b> Fyre's brochure promised five stars (illustration, not a scored claim). Its delivered experience scores 6.</li>
<li><b>Score as the failing customer.</b> Hermès through the eyes of the person who waited, hoped, and got nothing. Disney through the designated scroller.</li>
<li><b>Evidence or it didn't happen.</b> A 5 needs a mechanism you can point to — a ritual, a system, a name — not an intention.</li>
<li><b>Re-score quarterly.</b> Decay (USAA) is invisible in retention and obvious in principle scores, especially friction and recognition.</li>
</ul>
<p><b>Rater stance, disclosed:</b> the 26 case scores rate the experience for its intended tribe, delivered as designed. Scoring Hermès or Don Don Donki as their failing customer would lower both — which is exactly the exercise above. Publish your stance with your score.</p>
<h2>Worked example — parkrun, scored in the open (93)</h2>
<table><tr><th>Principle</th><th>/5</th><th>Points</th><th>Evidence</th></tr>
<tr><td>One feeling</td><td>5</td><td>15</td><td>Belonging with low hierarchy</td></tr>
<tr><td>Threshold</td><td>5</td><td>10</td><td>Same time, same place, every Saturday; brief, welcome, start</td></tr>
<tr><td>Identity</td><td>5</td><td>15</td><td>parkrunner; milestone shirts; roles for volunteers</td></tr>
<tr><td>Designed friction</td><td>5</td><td>15</td><td>Free; tail walker means no participant finishes last alone (mandatory in UK events)</td></tr>
<tr><td>Sensory coherence</td><td>3</td><td>6</td><td>Deliberately low-production; coherence of ritual, not design</td></tr>
<tr><td>Recognition</td><td>5</td><td>10</td><td>Barcode results, milestones, being known by the volunteer team</td></tr>
<tr><td>Peak &amp; ending</td><td>4</td><td>12</td><td>Finish funnel and coffee after; no single engineered climax</td></tr>
<tr><td>Afterlife</td><td>5</td><td>10</td><td>Weekly return ritual; tourism between events</td></tr>
<tr><td><b>Total</b></td><td></td><td><b>93</b></td><td>Gates: safety, reliability, honesty, access, being seen — all pass</td></tr></table>
<p>Now the same honesty applied to a hypothetical neighbourhood café (illustrative, not a studied case): one feeling 2, threshold 2, identity 1, friction 3, coherence 3, recognition 4 (the owner knows regulars), peak 2, afterlife 1 = <b>44</b>, gates passing. Biggest lever: identity (+12 potential) — name the regulars' ritual before buying new furniture. That is how the instrument is meant to be used: profile first, total second.</p>
<h2>All 26 cases, ranked</h2>
<p><b>Score-to-stars thresholds (provisional, judgement-based, matching the scorecard verdicts):</b> 90+ with no gate failed = five-star territory; 80–89 four-plus; 65–79 three-plus; 45–64 reliable but forgettable; below 45 fix operations first. A failed gate caps any total at 64, so capped scores can never be five-star. On these thresholds most of the 26 cases are <i>not</i> five-star by total — they are teaching cases. Gate status below is the guide's judgement from dossier evidence: "under scrutiny" means a shadow side maps to a gate and the raw score is not a clean verdict.</p>
<table><caption style="text-align:left;font-weight:600;padding:8px 0">All 26 cases ranked by weighted score (tiers, ±3 minimum; tied ranks shown; see §13 for method)</caption><tr><th scope="col">#</th><th scope="col">Case</th><th scope="col">Primary archetype</th><th scope="col">/100</th><th scope="col">Gate status</th></tr>
<tr><td>1</td><td>Tomorrowland</td><td>Euphoria</td><td>95</td><td>No gate failure evidenced</td></tr>
<tr><td>2</td><td>parkrun</td><td>Participation</td><td>93</td><td>No gate failure evidenced</td></tr>
<tr><td>3</td><td>Hermès</td><td>Desire</td><td>90</td><td>Under scrutiny — fairness/honesty (allocation opacity)</td></tr>
<tr><td>=4</td><td>Wonderfruit</td><td>Participation</td><td>89</td><td>Under scrutiny — honesty (carbon claim unverifiable)</td></tr>
<tr><td>=4</td><td>Patagonia</td><td>Care</td><td>89</td><td>No gate failure evidenced</td></tr>
<tr><td>6</td><td>CrossFit</td><td>Participation</td><td>88</td><td>Under scrutiny — safety (2024 Games death)</td></tr>
<tr><td>=7</td><td>LEGO House</td><td>Mastery & Play</td><td>87</td><td>No gate failure evidenced</td></tr>
<tr><td>=7</td><td>Aesop</td><td>Serenity</td><td>87</td><td>No gate failure evidenced</td></tr>
<tr><td>=7</td><td>Savannah Bananas</td><td>Euphoria (Participation secondary)</td><td>87</td><td>No gate failure evidenced</td></tr>
<tr><td>=10</td><td>AMAN</td><td>Serenity</td><td>86</td><td>No gate failure evidenced</td></tr>
<tr><td>=10</td><td>Chewy</td><td>Care</td><td>86</td><td>No gate failure evidenced</td></tr>
<tr><td>12</td><td>Haidilao</td><td>Care</td><td>84</td><td>No gate failure evidenced</td></tr>
<tr><td>=13</td><td>Trader Joe's</td><td>Participation (discovery flavour)</td><td>82</td><td>No gate failure evidenced</td></tr>
<tr><td>=13</td><td>Duolingo</td><td>Mastery & Play</td><td>82</td><td>Under scrutiny — honesty (extractive mechanics)</td></tr>
<tr><td>=13</td><td>Dreamforce</td><td>Participation</td><td>82</td><td>No gate failure evidenced</td></tr>
<tr><td>=16</td><td>Mayo Clinic</td><td>Care</td><td>80</td><td>Under scrutiny — access/cost</td></tr>
<tr><td>=16</td><td>Chick-fil-A</td><td>Care</td><td>80</td><td>No gate failure evidenced</td></tr>
<tr><td>18</td><td>Changi Airport</td><td>Serenity (Reliability secondary)</td><td>79</td><td>No gate failure evidenced</td></tr>
<tr><td>19</td><td>Apple Store</td><td>Mastery & Play</td><td>77</td><td>No gate failure evidenced</td></tr>
<tr><td>20</td><td>GOV.UK</td><td>Care (Reliability secondary)</td><td>75</td><td>Under scrutiny — access (digital exclusion)</td></tr>
<tr><td>21</td><td>teamLab Borderless</td><td>Euphoria (Participation secondary)</td><td>73</td><td>No gate failure evidenced</td></tr>
<tr><td>22</td><td>7-Eleven Japan</td><td>Care (Reliability secondary)</td><td>71</td><td>No gate failure evidenced</td></tr>
<tr><td>23</td><td>Disney parks complexity</td><td>Negative (selection label, not a score)</td><td>69</td><td>No gate failure evidenced</td></tr>
<tr><td>24</td><td>Don Don Donki</td><td>Euphoria (discovery flavour)</td><td>68</td><td>No gate failure evidenced</td></tr>
<tr><td>25</td><td>USAA (decay, current)</td><td>Care</td><td>67</td><td>Under scrutiny — reliability (decay reporting)</td></tr>
<tr><td>26</td><td>Fyre Festival</td><td>Negative (selection label, not a score)</td><td>6</td><td>Fail — safety, reliability, honesty, access, being seen</td></tr></table>
<p>Read the table correctly: it ranks <i>experience design against this framework</i>, not business quality, profitability or virtue. Donki at 68 is a successful business with a deliberately narrow tribe. GOV.UK at 75 serves everyone, including people who never chose it — in this analyst's judgement, arguably the hardest job on the list.</p>
<p><b>Known score-to-text tensions, flagged for the next re-score (scores unchanged in v2.1):</b> Chewy's peak and afterlife 5s may double-count the same pet-death gestures; parkrun's threshold 5 rests on weekly ritual more than a first-90-seconds crossing; teamLab's threshold 3 sits awkwardly with "being lost is the threshold" (§02). The one-evidence-one-principle rule (§02) now governs future scoring.</p>
"""

CONTENT["12-thirty-day-playbook.html"] = """
<p class="lede">Four weeks. One fix at a time, in the order this guide recommends. Tick items off — they save in your browser. Print this page if you work on paper.</p>
<h2>Day 0 — Baseline before you touch anything</h2>
<ul class="check">
<li><input type="checkbox"><span>Score yourself on §11 and save it. Choose one <b>leading</b> metric that can move in 30 days (complaint themes, effort score, first-to-second-visit conversion) plus one <b>lagging</b> metric (return rate, referral) for the 90-day check, record today's numbers, and pre-state the minimum change worth acting on. Without a baseline, Week 4 proves nothing.</span></li>
<li><input type="checkbox"><span>Agree the kill rule now: if the metric has not moved 90 days after shipping, the fix was wrong — revert or redesign, do not add more.</span></li>
</ul>
<h2>Week 1 — Map it (days 1–7)</h2>
<ul class="check">
<li><input type="checkbox"><span><b>Day 1:</b> Name your one feeling in one word. If you need a sentence, you have three feelings — pick the one customers would retell.</span></li>
<li><input type="checkbox"><span><b>Day 2:</b> Walk the whole journey as a first-timer: before, threshold, middle, peak, ending, afterlife. Photograph every seam.</span></li>
<li><input type="checkbox"><span><b>Day 3:</b> Find the worst moment — queue, form, cancellation, bad news. Ask five customers; believe them over your dashboard.</span></li>
<li><input type="checkbox"><span><b>Day 4:</b> Score yourself on §11 as your failing customer (Day 0 was the tribe score). Write the evidence for each score.</span></li>
<li><input type="checkbox"><span><b>Day 5–7:</b> Friction audit: list every wait, form, fee and rule. Label each <i>earned/fair</i> or <i>extractive</i>. Extractive friction is your first deletion list.</span></li>
</ul>
<h2>Week 2 — Fix the threshold and the ending (days 8–14)</h2>
<ul class="check">
<li><input type="checkbox"><span>Design the first 90 seconds: what is seen, heard, smelled, said? Remove one decision and one sign.</span></li>
<li><input type="checkbox"><span>Design the close: a farewell by name, a summary, a memory object — physical or digital — worth keeping.</span></li>
<li><input type="checkbox"><span>Fix the worst moment from Week 1, even imperfectly. Compensate what you cannot remove — transparently, comfortably and optionally, or compensation just normalises a bad queue (Haidilao rules).</span></li>
<li><input type="checkbox"><span>Script dignity for endings: cancellation, complaint, refund, goodbye. No interrogation.</span></li>
</ul>
<h2>Week 3 — Design one peak (days 15–21)</h2>
<ul class="check">
<li><input type="checkbox"><span>Choose your peak type: spectacle (Tomorrowland), clarity (Mayo), authorship (LEGO), distributed micro-moments (AMAN), or ending (Chewy).</span></li>
<li><input type="checkbox"><span>Build the smallest version that a customer would retell unprompted. Test on real customers — at least 30 per variant where volume allows; ten anecdotes cannot show retelling.</span></li>
<li><input type="checkbox"><span>Check the shadow: who is excluded, who labours, what breaks at 10× volume?</span></li>
</ul>
<h2>Week 4 — Name the tribe, start the afterlife (days 22–30)</h2>
<ul class="check">
<li><input type="checkbox"><span>Name your people and give them a role, not just a label. Permission beats status unless status is honestly the product.</span></li>
<li><input type="checkbox"><span>Create one between-visits ritual: a weekly moment, a repair path, a community space, a return reason that is not a discount.</span></li>
<li><input type="checkbox"><span>Re-score on §11 — ideally by someone who did not do the work. Set the 90-day independent re-score and quarterly dates now; decay is a standing risk (§10).</span></li>
<li><input type="checkbox"><span>Write your promise-gap list: every claim marketing makes that operations cannot yet cash. Fix or delete each one.</span></li>
</ul>
<div class="callout truth"><div class="t">The follow-through rule</div><p>Do not start Week 3 until Week 2 ships — if Week 2 slips, shift the dates, do not skip it. Peaks built on broken thresholds and endings are Fyre with better catering.</p></div>
"""

CONTENT["13-evidence-and-sources.html"] = """
<p class="lede">How this guide knows what it claims — and what it refuses to claim.</p>
<h2>Method</h2>
<ul>
<li><b>26 dossiers, one template:</b> one feeling, threshold, identity, designed friction, sensory coherence, recognition, peak &amp; ending, afterlife, operations, measurable outcomes, shadow side + counterexample test, transferable moves, scorecard inputs.</li>
<li><b>Three evidence types per case:</b> primary/operator source, customer-voice source, measurable-outcome source — or an explicit "not found."</li>
<li><b>Confidence labelled</b> per dossier; unofficial claims (allocation lore, staff ratios) marked as such, never laundered into facts.</li>
<li><b>Counterexample test:</b> every principle had to survive a case that challenges it; §02 lists the revisions that resulted.</li>
<li><b>Verified counts:</b> 26/26 dossiers, 45,827 words, every file with all 13 sections plus sources (checked 12 Dec 2026).</li>
</ul>
<h2>Selected claims to verify before publishing elsewhere</h2>
<table><tr><th>Claim</th><th>Status</th></tr>
<tr><td>AMAN staff ratios, repeat-guest share</td><td>Conflicting estimates; unpublished by AMAN</td></tr>
<tr><td>Hermès allocation / pre-spend / quota; lawsuit outcome</td><td>Customer lore; allegations denied; outcome unverified</td></tr>
<tr><td>Wonderfruit carbon-neutral, attendance, return rate, impact</td><td>Organiser-reported; methods opaque; carbon not fully verifiable</td></tr>
<tr><td>Tomorrowland attendance / nationalities / sellout times</td><td>Organiser/secondary-reported; internally inconsistent</td></tr>
<tr><td>LEGO House fresh-brick exit ritual</td><td>Not verified — do not publish as fact</td></tr>
<tr><td>Haidilao group-wide figures</td><td>Secondary synthesis — check annual report</td></tr>
<tr><td>USAA penalties / orders / review scores</td><td>Secondary aggregator — verify vs primary regulators</td></tr>
<tr><td>Trader Joe's SKU / private-label share; labour status</td><td>Secondary estimates; private company; check current status</td></tr>
<tr><td>Apple Store 2026 redesign</td><td>Report-only, not Apple-confirmed</td></tr>
<tr><td>Chick-fil-A internal training language</td><td>Unofficially hosted internal document</td></tr>
<tr><td>Disney guest dissatisfaction scale</td><td>Directional only; no representative public series found</td></tr></table>
<h2>Limits of this study</h2>
<ul>
<li>Scores are one analyst framework's judgements, not inter-rater validated. Treat rankings as arguments, not verdicts.</li>
<li>Customer voice skews toward enthusiasts and complainers; silent majorities are under-represented in every case.</li>
<li>Profitability is unpublished for several heroes (AMAN, Tomorrowland, Wonderfruit). Five-star feeling and five-star economics are different claims.</li>
<li>Reserve bench for a second edition: Burning Man, Airbnb, Starbucks, Lexus, Tsutaya, Erewhon, Singapore Airlines, IKEA, Costco, and Eleven Madison Park (story only).</li>
</ul>
<p>Full dossiers with numbered sources are published with this guide in the repository (<span style="font-family:var(--mono)">dossiers/01–26</span>, master index <span style="font-family:var(--mono)">RESEARCH-INDEX.md</span>). If a claim matters to a decision, read its dossier before acting. Theory anchors cited in §01–02: peak–end rule (behavioural research), Pine &amp; Gilmore's Experience Economy, Disney's ordered keys, Ritz-Carlton's three steps — used as design heuristics, not as proof.</p>
<h2>Framework honesty audit (v2.0, 15 Dec 2026)</h2>
<ul>
<li><b>Circularity:</b> principles were induced from four hero cases, then used to score them. The real test is the other 22 — and every anomaly revised the framework. V2.0 therefore adds falsifiers (§01), gates (§02) and banded scores (§11), and demotes the total below the profile.</li>
<li><b>Ceiling effect:</b> "one feeling" scores 5 in 21 of 26 cases; it differentiates poorly. Kept for design use, flagged for measurement.</li>
<li><b>Overlaps:</b> one feeling/identity, recognition/identity, threshold/coherence partly measure the same thing. Eight principles, roughly five independent constructs (analyst judgement; untested).</li>
<li><b>What changed in v2.0:</b> gates capping totals, scoring anchors, archetype assignment rule, instrument-bias admission (§09), shadow-side caps and common mistakes (§10), worked example and sorted ranking (§11), Day 0 baseline + kill rule (§12), accessibility/SEO/performance pass. Case scores unchanged.</li>
<li><b>What changed in v2.1 (15 Dec 2026, independent audit):</b> score-to-stars thresholds and per-case gate status (§11), tied ranks, tiers (±3 minimum) replacing ±2 bands, one-evidence-one-principle rule, primary archetypes for slash cases, softened festival/fire claims, leading+lagging playbook metrics, scorecard/search accessibility fixes. Case scores unchanged; known score-to-text tensions flagged in §11.</li>
</ul>
"""

def strip_tags(s):
    s = re.sub(r'<script.*?</script>', '', s, flags=re.S)
    s = re.sub(r'<style.*?</style>', '', s, flags=re.S)
    s = re.sub(r'</t[dh]>\s*<t[dh][^>]*>', ' | ', s)
    s = re.sub(r'</tr>', '\n', s)
    s = re.sub(r'</(p|li|h2|h3|div|figure)>', '\n\n', s)
    s = re.sub(r'<li[^>]*>', '- ', s)
    s = re.sub(r'<[^>]+>', '', s)
    s = html.unescape(s)
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n{3,}', '\n\n', s)
    return s.strip()

def main():
    for page in PAGES:
        body = CONTENT[page[1]].replace("<th>", '<th scope="col">')
        with open(f'{ROOT}/{page[1]}', 'w') as f:
            f.write(shell(page, body))
        md_name = page[1].replace('.html', '.md')
        with open(f'{ROOT}/content/{md_name}', 'w') as f:
            f.write(f"# {page[0]} {page[2]}\n\n{strip_tags(body)}\n")
    with open(f'{ROOT}/.nojekyll', 'w') as f: f.write('')
    with open(f'{ROOT}/robots.txt', 'w') as f:
        f.write('User-agent: *\nAllow: /\nSitemap: ' + BASE + 'sitemap.xml\n')
    urls = "".join(f'  <url><loc>{BASE}{"" if p[1]=="index.html" else p[1]}</loc>'
                   f'<lastmod>2026-12-15</lastmod></url>\n' for p in PAGES)
    with open(f'{ROOT}/sitemap.xml', 'w') as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n'
                '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                + urls + '</urlset>\n')
    cfg = {"title": "The Five-Star Feeling", "version": "2.1", "date": "2026-12-15",
           "cases": 26, "pages": [{"num": p[0], "file": p[1], "title": p[2]} for p in PAGES]}
    with open(f'{ROOT}/content/_config.json', 'w') as f: json.dump(cfg, f, indent=2)
    search = [{"file": p[1], "title": p[2], "keywords": p[6]} for p in PAGES]
    with open(f'{ROOT}/content/_search.json', 'w') as f: json.dump(search, f, indent=2)
    with open(f'{ROOT}/README.md', 'w') as f:
        f.write("# The Five-Star Feeling\n\nStatic HTML guide in the brand-guide framework: "
                "index + 13 numbered section pages, content/*.md mirrors, assets/css|js|img, "
                "search (Ctrl-K), gated interactive scorecard (§11), persistent 30-day checklist (§12), sitemap.xml.\n\n"
                "Open index.html in a browser, or serve the folder with any static host. "
                "Research dossiers live in ../dossiers (01-26) with ../INDEX.md.\n")
    print("built", len(PAGES), "pages")

if __name__ == '__main__':
    main()
