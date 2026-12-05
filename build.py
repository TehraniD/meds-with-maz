#!/usr/bin/env python3
"""Build Meds with Maz: reads data/meds/*.json, writes index.html, about.html and meds/<slug>.html.

Usage:  python3 build.py
Add a med: copy data/meds/_TEMPLATE.json to data/meds/<slug>.json, fill it in, run this script, commit.
"""
import html, json, pathlib, datetime

ROOT = pathlib.Path(__file__).resolve().parent
DATA = ROOT / "data" / "meds"
OUT = ROOT / "meds"
UPDATED = datetime.date.today().isoformat()
CRAZYMEDS_ARCHIVE = "https://web.archive.org/web/20160610193554/https://crazymeds.us/"

e = html.escape

def head(title, desc, depth=0):
    p = "../" * depth
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Merriweather:wght@400;700;900&family=Source+Sans+3:wght@400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{p}assets/style.css">
</head><body>
<header class="site"><div class="wrap">
<a class="brand" href="{p}index.html">Meds <span>with</span> Maz</a>
<nav class="top"><a href="{p}index.html">All meds</a><a href="{p}about.html">About</a></nav>
</div></header>
"""

def foot(depth=0):
    p = "../" * depth
    return f"""<footer class="site"><div class="wrap">
<div class="crisis"><strong>In crisis or thinking about suicide?</strong> In the U.S., call or text <strong>988</strong> (Suicide &amp; Crisis Lifeline). If you are in immediate danger, call <strong>911</strong>.</div>
<p>Meds with Maz is education, not medical advice. Don't start, stop or change a medication based on this site. Talk to your prescriber or pharmacist. Patient quotes are short excerpts from public Reddit threads, linked to their source; usernames are left out on purpose. Label facts come from FDA drug labeling via openFDA and DailyMed.</p>
<p>Written by Mazdak Tehrani, Pharm.D. &middot; Part of <a href="https://tehranilabs.org">Tehrani Labs</a> &middot; <a href="{p}about.html">About &amp; editorial rules</a> &middot; Last updated {UPDATED}</p>
</div></footer>
<script src="{p}assets/app.js"></script>
</body></html>
"""

def ul(items, cls="clean"):
    return f'<ul class="{cls}">' + "".join(f"<li>{e(i)}</li>" for i in items) + "</ul>"

def drug_page(d):
    lab = d["label"]
    dailymed = f"https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid={lab['setid']}"
    s = [head(f"{d['name']} ({d['brands'].split(',')[0]}) | Meds with Maz", d["tagline"], 1)]
    s.append(f"""<main><div class="wrap drug-head">
<div class="meta">{e(d['category'])} &middot; {e(d['drug_class'])}</div>
<h1>{e(d['name'])}</h1>
<div class="meta">Brand names: {e(d['brands'])}</div>
<p class="tagline">{e(d['tagline'])}</p>
</div>
<div class="secnav"><div class="wrap">
<a class="t-clin" href="#clinical">The clinical picture</a>
<a class="t-people" href="#people">What people say</a>
<a class="t-court" href="#court">Courtroom &amp; settlements</a>
<a class="t-src" href="#sources">Sources</a>
</div></div>
<div class="wrap">
<section class="part" id="clinical">
<h2>The quick take</h2>
{''.join(f'<p>{e(p)}</p>' for p in d['quick_take'])}
<h2>FDA-approved for</h2>
<div class="panel">{ul(d['approved_for'])}{f'<p class="small">{e(d["approved_note"])}</p>' if d.get('approved_note') else ''}</div>
<h2>How it works</h2><p>{e(d['how_it_works'])}</p>
<h2>When it kicks in</h2><p>{e(d['onset'])}</p>
<h2>Common side effects</h2>
<div class="sfx">{''.join(f'<span>{e(x)}</span>' for x in d['common_side_effects'])}</div>
<p class="small">{e(d['common_note'])}</p>
<p><strong>How long they stick around:</strong> {e(d['how_long'])}</p>
<h2>The serious stuff</h2>
<div class="boxed"><strong>Boxed warning.</strong> {e(d['boxed_warning'])}</div>
<div class="serious">{''.join(f'<div><b>{e(x["t"])}</b>{e(x["d"])}</div>' for x in d['serious'])}</div>
<h2>Interactions worth knowing</h2>
<div class="panel">{ul(d['interactions'])}</div>
<div class="pearl"><h3>Maz's pharmacist pearls</h3>{ul(d['pearls'], '')}</div>
</section>
<section class="part" id="people">
<h2>What people say</h2>
<p class="small">Real experiences from public Reddit threads. Each quote is a short excerpt; tap through to read the whole conversation. One person's experience isn't a prediction of yours.</p>
<div class="quotes">""")
    for q in d["people"]:
        s.append(f"""<div class="q"><div class="th">{e(q['theme'])}</div>
<blockquote>&ldquo;{e(q['quote'])}&rdquo;</blockquote>
<div class="src">{e(q['where'])} &middot; <a href="{e(q['url'])}" rel="noopener" target="_blank">Read the thread</a></div></div>""")
    s.append(f"""</div>
<p><strong>Maz's read:</strong> {e(d['people_note'])}</p>
</section>
<section class="part" id="court">
<h2>Courtroom &amp; settlements</h2>""")
    if d["court"]:
        s.append('<div class="timeline">')
        for c in d["court"]:
            s.append(f"""<div class="ev"><div class="yr">{e(c['year'])}</div><h3>{e(c['title'])}</h3>
<p>{e(c['d'])}</p><div class="src"><a href="{e(c['url'])}" rel="noopener" target="_blank">Source: {e(c['source'])}</a></div></div>""")
        s.append("</div>")
    else:
        s.append('<p>No major U.S. settlements or verdicts found yet. This section gets updated as research continues.</p>')
    s.append(f"""</section>
<section class="part" id="sources">
<h2>Sources</h2>
<div class="panel"><ul class="clean">
<li>FDA label: {e(lab['brand'])}, {e(lab['manufacturer'])}, effective {e(lab['effective'])}. <a href="{dailymed}" rel="noopener" target="_blank">Read it on DailyMed</a> (set ID {e(lab['setid'])})</li>
<li>Legal and regulatory sources are linked under each courtroom entry above.</li>
<li>Patient threads are linked under each quote above.</li>
<li>For history: the original patient-run site <a href="{CRAZYMEDS_ARCHIVE}" rel="noopener" target="_blank">CrazyMeds (archived 2016)</a> covered this class of meds. Its content is copyrighted and isn't reproduced here.</li>
</ul></div>
</section>
</div></main>""")
    s.append(foot(1))
    return "".join(s)

def index(drugs):
    cats = sorted({d["category"] for d in drugs})
    s = [head("Meds with Maz | Psych meds, explained by a pharmacist", "Psychiatric medications explained by a pharmacist: what the label says, what patients say, and what happened in court.")]
    s.append("""<main><div class="wrap hero">
<h1>Psych meds, explained by a pharmacist.</h1>
<p class="lede">Every med gets three angles: what the FDA label actually says, what real people say about taking it, and what happened when it ended up in court. Written by Mazdak Tehrani, Pharm.D.</p>
<input id="q" class="search" type="search" placeholder="Search by name, brand or side effect" aria-label="Search medications">
<div class="chips"><button class="chip on" data-cat="all">All</button>""")
    for c in cats:
        s.append(f'<button class="chip" data-cat="{e(c)}">{e(c)}</button>')
    s.append('</div></div><div class="wrap"><div class="grid">')
    for d in sorted(drugs, key=lambda x: x["name"]):
        search = " ".join([d["name"], d["brands"], d["drug_class"], d["category"], " ".join(d["common_side_effects"])]).lower()
        badges = '<span class="badge b-box">Boxed warning</span>' if d.get("boxed_warning") else ""
        if d["court"]:
            badges += f'<span class="badge b-court">{len(d["court"])} court/settlement</span>'
        badges += f'<span class="badge b-people">{len(d["people"])} patient voices</span>'
        s.append(f"""<a class="card" href="meds/{e(d['slug'])}.html" data-cat="{e(d['category'])}" data-search="{e(search)}">
<span class="cat">{e(d['category'])}</span><span class="nm">{e(d['name'])}</span><span class="br">{e(d['brands'])}</span>
<span class="tg">{e(d['tagline'])}</span><span class="badges">{badges}</span></a>""")
    s.append("</div>")
    s.append(f'<p class="small">{len(drugs)} medications so far. New ones are added in batches.</p></div></main>')
    s.append(foot(0))
    return "".join(s)

def about():
    s = [head("About | Meds with Maz", "Who writes Meds with Maz and the editorial rules behind it.")]
    s.append(f"""<main><div class="wrap hero"><h1>About Meds with Maz</h1>
<p class="lede">Plain-language psych med guides from a pharmacist who teaches pathophysiology and pharmacology to future nurses.</p></div>
<div class="wrap">
<h2>Why this exists</h2>
<p>Drug labels tell you what was measured in trials. Patients tell you what it feels like. Courtrooms tell you what companies did when nobody was watching. Most sites give you one of those. This one puts all three on the same page.</p>
<p>It's inspired by CrazyMeds, the patient-run site Jerod Poore kept going from 2003 until it went offline in 2017. CrazyMeds proved people want honest, human drug information. Nothing from it is copied here. You can still visit <a href="{CRAZYMEDS_ARCHIVE}" rel="noopener" target="_blank">the archived original</a>.</p>
<h2>Editorial rules</h2>
<div class="panel"><ul class="clean">
<li><strong>Label facts come from the current FDA label</strong>, pulled from openFDA and linked on DailyMed, with the label date shown.</li>
<li><strong>Patient voices are short excerpts</strong> from public Reddit threads, always linked, never with usernames. They show experience, not evidence.</li>
<li><strong>Legal history links to primary sources</strong> whenever possible: court opinions, court orders, DOJ and FDA releases, SEC filings.</li>
<li><strong>Pearls are a pharmacist's practical notes.</strong> They're education, not a prescription for you.</li>
<li><strong>No dosing advice for individuals.</strong> Your dose is between you and your prescriber.</li>
</ul></div>
<h2>Corrections</h2>
<p>If you spot an error, say so. Accuracy beats ego.</p>
</div></main>""")
    s.append(foot(0))
    return "".join(s)

def main():
    drugs = [json.loads(p.read_text()) for p in sorted(DATA.glob("*.json")) if not p.name.startswith("_")]
    OUT.mkdir(exist_ok=True)
    for d in drugs:
        (OUT / f"{d['slug']}.html").write_text(drug_page(d), encoding="utf-8")
    (ROOT / "index.html").write_text(index(drugs), encoding="utf-8")
    (ROOT / "about.html").write_text(about(), encoding="utf-8")
    print(f"Built {len(drugs)} med pages + index + about")

if __name__ == "__main__":
    main()
