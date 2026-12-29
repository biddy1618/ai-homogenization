"""Build the tracker dashboard (tracker/dashboard/index.html) from the tracker data.

Methodology v2 (from 2026-10-26; the earlier runs are recomputed the same way): for each question,
the first 5 readable pages in Google rank order (``runs_top5.csv``). Two measures per question:

* similarity - mean pairwise cosine similarity of the 5 pages' whole-text embeddings, the same
  measure as the study (higher = Google's top pages are more alike);
* distinct pages out of 5 - the Vendi score of the 5 pages (5 = all different, 1 = all the same).

"Core 45" = the original questions, tracked since 2026-10-04 (one continuous series); the panel grew
to 100 questions on 2026-10-26. The v1 data (% distinct over a varying number of pages,
``runs_fullpage.csv``) stays in the repo as raw history but is not shown. Data is embedded in the HTML, so it renders on
GitHub Pages and by opening the file. Stdlib only, so it runs in CI.

Usage:
    python tracker/dashboard/build.py
"""
from __future__ import annotations

import base64
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

TOP5 = Path("tracker/data/runs_top5.csv")
META = Path("tracker/data/_runs_meta.csv")
SERP_LOG = Path("tracker/data/serp_log.csv")
RAW = Path("tracker/data/raw")
OUT = Path("tracker/dashboard/index.html")
FONT = Path("tracker/designs/concordance/fonts/nunitosans.woff2")
CHARTJS = Path("tracker/dashboard/vendor/chart-4.4.1.umd.js")  # Chart.js, MIT licence
K = 5

# Source groups for the "where results come from" panel: (label, rules). A rule starting with "."
# matches a domain ending; "~" matches a word anywhere in the domain (catches the long tail of
# hospitals, banks and law firms); otherwise it matches the domain or its subdomains. All exact and
# ending rules are tried before any "~" rule; within each pass the first group in order wins.
SOURCES = [
    ("Government & universities", [".gov", ".edu", ".mil", ".gov.uk", ".ac.uk", ".gc.ca", ".gov.au",
                                   ".int", "europa.eu", "nhs.uk", "un.org", "oecd.org", "worldbank.org",
                                   "imf.org"]),
    ("Forums & social media", ["reddit.com", "quora.com", "stackexchange.com", "stackoverflow.com",
                               "facebook.com", "instagram.com", "linkedin.com", "x.com", "twitter.com",
                               "pinterest.com", "medium.com", "substack.com", "justanswer.com"]),
    ("Wikipedia & encyclopedias", ["wikipedia.org", "britannica.com"]),
    ("Health sites & hospitals", ["mayoclinic.org", "clevelandclinic.org", "webmd.com", "healthline.com",
                                  "hopkinsmedicine.org", "heart.org", "medicalnewstoday.com",
                                  "verywellhealth.com", "medlineplus.gov", "cedars-sinai.org", "nm.org",
                                  "uhc.com", "goodrx.com", "pfizerforall.com", "weightwatchers.com", "henryford.com",
                                  "ama-assn.org", "sleepfoundation.org", "familydoctor.org", "ncoa.org",
                                  "~health", "~clinic", "~hospital", "~medicine", "~medical", "~doctor",
                                  "~cancer", "~heart", "~diabetes", "~hematology", "~migraine", "~pharma"]),
    ("Legal sites & law firms", ["nolo.com", "findlaw.com", "justia.com", "legalzoom.com", "lawhelp.org",
                                 "americanbar.org", "isba.org", "osbar.org", "legalshield.com",
                                 "bencrump.com", "saul.com", "millershah.com", "holteybrownnewsom.com",
                                 ".legal", "~bankrupt",
                                 "~law", "~legal", "~attorney", "~lawyer", "~justice"]),
    ("Banks & finance", ["investopedia.com", "nerdwallet.com", "bankrate.com", "fidelity.com",
                         "vanguard.com", "schwab.com", "forbes.com", "experian.com", "myfico.com",
                         "equifax.com", "chase.com", "td.com", "discover.com", "blackrock.com",
                         "pimco.com", "empower.com", "public.com", "ameriprise.com", "morganstanley.com",
                         "metlife.com", "newyorklife.com", "guardianlife.com", "securian.com",
                         "westernsouthern.com", "turbotax.intuit.com", "ubs.com", "stonex.com",
                         "smartasset.com", "missionsquare.com", "pnc.com", "acorns.com", ".bank",
                         "~bank", "~credit", "~invest", "~wealth", "~financ", "~money", "~mortgage",
                         "~insurance", "~loan", "~capital"]),
    ("Tech companies & publishers", ["ibm.com", "microsoft.com", "amazon.com", "cloudflare.com",
                                     "google.com", "cisco.com", "kaspersky.com", "norton.com",
                                     "techtarget.com", "geeksforgeeks.org", "mozilla.org",
                                     "nvidia.com", "oracle.com", "databricks.com", "fortinet.com",
                                     "paloaltonetworks.com", "netgear.com", "protonvpn.com",
                                     "dropbox.com", "nutanix.com", "keyfactor.com", "upguard.com",
                                     "silktide.com", "~cyber", "~security", "~cloud", "~vpn", "~software"]),
    ("Science & education", ["nature.com", "sciencedirect.com", "springer.com", "wiley.com",
                             "jamanetwork.com", "khanacademy.org", "coursera.org",
                             "study.com", "quantamagazine.org", "discovermagazine.com", "snexplores.org",
                             "education.nationalgeographic.org", "neurosciencenews.com", "earth.org",
                             ".education", "~science", "~academy", "~museum", "~learn"]),
    ("News & magazines", ["nytimes.com", "bbc.com", "bbc.co.uk", "cnn.com", "theguardian.com",
                          "washingtonpost.com", "npr.org", "reuters.com", "apnews.com", "cnbc.com",
                          "nationalgeographic.com", "scientificamerican.com", "time.com",
                          "theconversation.com", "livescience.com", "space.com", "fortune.com",
                          "usnews.com", "theatlantic.com", "nymag.com", "economictimes.com",
                          "6abc.com", "~news"]),
]
ORG = ("Other non-profits (.org)", (".org", ".org.uk"))   # fallback, after the "~" rules
OTHER = "Other sites"
# One colour per group in SOURCES order, then ORG and OTHER (greys: residual groups).
MIX_COLOURS = ["#4f7fd1", "#e3913b", "#c9a227", "#3f9d63", "#8d6cc4", "#c75a93", "#1f9aa6", "#8aa63a",
               "#7d8a99", "#a7adb4", "#cfd3d8"]


def source_group(domain: str) -> str:
    host = domain.lower()
    host = host[4:] if host.startswith("www.") else host
    for label, rules in SOURCES:
        for r in rules:
            if not r.startswith("~") and (
                    (r.startswith(".") and host.endswith(r)) or host == r or host.endswith("." + r)):
                return label
    for label, rules in SOURCES:
        if any(r.startswith("~") and r[1:] in host for r in rules):
            return label
    return ORG[0] if host.endswith(ORG[1]) else OTHER


def _providers() -> dict[str, str]:
    """run_date -> Google-results provider name, from _runs_meta.csv 'engine'."""
    if not META.exists():
        return {}
    return {r["run_date"]: "Serper.dev" if r["engine"].startswith("serper") else "SerpAPI"
            for r in csv.DictReader(META.open(encoding="utf-8"))}


def _rows(path: Path) -> list[dict]:
    return list(csv.DictReader(path.open(encoding="utf-8"))) if path.exists() else []


def _mean(xs):
    xs = [x for x in xs if x is not None]
    return round(mean(xs), 4) if xs else None


def build_payload() -> dict:
    rows = _rows(TOP5)
    for r in rows:
        r["cos"] = float(r["mean_pairwise_cosine"])
        r["vendi"] = float(r["vendi"])
    serp = _rows(SERP_LOG)
    dates = sorted({r["date"] for r in serp} | {r["date"] for r in rows})
    first = dates[0]
    core = {r["query"] for r in serp if r["date"] == first}
    searched = Counter(r["date"] for r in serp)
    cats = sorted({r["category"] for r in serp})
    latest = dates[-1]

    by = defaultdict(list)
    for r in rows:
        by[r["date"]].append(r)

    def series(sel, field):
        return [_mean([r[field] for r in by[d] if sel(r)]) for d in dates]

    expanded = next((i for i, d in enumerate(dates) if searched[d] > len(core)), None)
    # Original 45 is shown only up to the run where the panel grew (one overlapping point); from then
    # on "all questions" is the headline series.
    def history(vals):
        return [v if expanded is None or i <= expanded else None for i, v in enumerate(vals)]

    sim = {"core": history(series(lambda r: r["query"] in core, "cos")),
           "all": [v if expanded is not None and i >= expanded else None
                   for i, v in enumerate(series(lambda r: True, "cos"))]}
    ven = {"core": history(series(lambda r: r["query"] in core, "vendi")),
           "all": [v if expanded is not None and i >= expanded else None
                   for i, v in enumerate(series(lambda r: True, "vendi"))]}
    sim_cat = {c: series(lambda r, c=c: r["category"] == c, "cos") for c in cats}
    ven_cat = {c: series(lambda r, c=c: r["category"] == c, "vendi") for c in cats}

    prov = _providers()
    markers = [{"index": i, "label": f"Search provider: {prov[dates[i-1]]} \u2192 {prov[dates[i]]}"}
               for i in range(1, len(dates))
               if prov.get(dates[i]) and prov.get(dates[i-1]) and prov[dates[i]] != prov[dates[i-1]]]
    if expanded:
        markers.append({"index": expanded, "label": f"Panel: {len(core)} \u2192 {searched[dates[expanded]]} questions"})

    latest_rows = sorted(by[latest], key=lambda r: -r["cos"])
    domains = [{"cat": c, "cos": _mean([r["cos"] for r in latest_rows if r["category"] == c]),
                "vendi": _mean([r["vendi"] for r in latest_rows if r["category"] == c])} for c in cats]
    domains.sort(key=lambda d: -(d["cos"] or 0))

    groups = [g for g, _ in SOURCES] + [ORG[0], OTHER]
    mix = {g: [] for g in groups}
    for d in dates:
        cnt = Counter()
        for r in serp:
            if r["date"] != d:
                continue
            from_slug = RAW / d / f"{_slug(r['query'])}.json"
            if from_slug.exists():
                for res in json.loads(from_slug.read_text(encoding="utf-8")):
                    cnt[source_group(res.get("domain", ""))] += 1
        tot = sum(cnt.values()) or 1
        for g in groups:
            mix[g].append(round(100 * cnt[g] / tot, 1))
    # Largest groups (summed over all runs) first, so the stack order is stable week to week; the two
    # residual groups stay last. Colours follow the group, not the position.
    colour = dict(zip(groups, MIX_COLOURS))
    named = sorted(groups[:-2], key=lambda g: -sum(mix[g]))
    groups = named + groups[-2:]

    return {
        "dates": dates, "latest": latest, "k": K, "cats": cats, "markers": markers,
        "n_core": len(core), "n_searched": searched[latest], "n_analysed": len(by[latest]),
        "sim": sim, "ven": ven, "sim_cat": sim_cat, "ven_cat": ven_cat, "domains": domains,
        "leaderboard": [{"query": r["query"], "category": r["category"], "cos": round(r["cos"], 3),
                         "vendi": round(r["vendi"], 2)} for r in latest_rows],
        "latest_sim": _mean([r["cos"] for r in by[latest]]),
        "latest_vendi": _mean([r["vendi"] for r in by[latest]]),
        "mix": {"groups": groups, "values": mix, "colours": [colour[g] for g in groups]},
    }


def _slug(text: str) -> str:
    import re
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return s[:60] or "query"


TEMPLATE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>All 100 questions — The Convergence Monitor</title>
<meta name="theme-color" content="#ffffff">
<script>__CHARTJS__</script>
<style>
  @font-face { font-family:"Nunito Sans"; src:url("__FONT__") format("woff2"); font-weight:400 700; font-display:swap; }
  :root { --void:#ffffff; --field:#f6f7f8; --bone:#111111; --bone-2:#111111; --marigold:#d32d22;
          --rule:rgb(32 33 36 / .14); --display:"Avenir Next","Nunito Sans",Arial,sans-serif;
          --body:"Avenir Next","Nunito Sans",Arial,sans-serif; --gut:clamp(18px,3.4vw,56px); color-scheme:light; }
  * { box-sizing:border-box; }
  html { background:var(--field); scrollbar-color:#bdc1c6 var(--void); }
  body { margin:0; color:var(--bone); font:400 1rem/1.55 var(--body); -webkit-font-smoothing:antialiased; }
  ::selection { background:var(--marigold); color:var(--void); }
  a { color:inherit; text-underline-offset:.22em; text-decoration-thickness:1px; }
  a:hover { color:var(--marigold); }
  :focus-visible { outline:3px solid var(--marigold); outline-offset:3px; }
  .strip { display:flex; align-items:center; gap:22px; padding:12px var(--gut); border-bottom:1px solid var(--rule);
           font:600 .8125rem/1 var(--display); }
  .strip .back { text-decoration:none; display:inline-flex; align-items:center; gap:.6em; }
  .strip .back svg { width:14px; height:10px; }
  .strip .when { color:var(--bone-2); font-weight:500; }
  .strip nav { margin-left:auto; display:flex; gap:22px; }
  .strip nav a { text-decoration:none; }
  .wrap { max-width:1480px; margin:0 auto; padding:0 var(--gut) 72px; }
  .head { padding:clamp(28px,4vw,56px) 0 8px; }
  h1 { margin:0 0 .35em; font:700 clamp(1.9rem,3.4vw,3.2rem)/1.08 var(--display);
       letter-spacing:-.02em; text-wrap:balance; }
  h1 em { font-style:normal; color:var(--marigold); }
  .sub { color:var(--bone-2); font-size:.95rem; font-variant-numeric:tabular-nums; }
  .intro { max-width:72ch; color:var(--bone-2); font-size:1.0625rem; margin:18px 0 0; }
  .intro b { color:var(--bone); font-weight:650; }
  .kpis { display:grid; grid-template-columns:repeat(auto-fit,minmax(220px,1fr)); gap:1px; margin:28px 0;
          background:var(--rule); border:1px solid var(--rule); border-radius:12px; overflow:hidden; }
  .kpi { background:var(--field); padding:16px 18px 18px; display:grid; gap:6px; align-content:start; }
  .kpi .label { font:500 .9375rem/1.2 var(--display); color:var(--bone-2); }
  .kpi .value { font:700 clamp(1.6rem,2.6vw,2.4rem)/1.05 var(--display); font-variant-numeric:tabular-nums; }
  .kpi.text .value { font:700 1.15rem/1.3 var(--body); text-wrap:balance; }
  .kpi:first-child .value { color:var(--marigold); }
  .kpi .value small { display:block; margin-top:6px; color:var(--bone-2); font:400 .875rem/1.35 var(--body); }
  .cards { display:grid; grid-template-columns:repeat(10,minmax(0,1fr)); gap:22px; }
  .card { grid-column:span 5; min-width:0; background:var(--void); border:1px solid var(--rule); border-radius:12px;
          padding:clamp(18px,2vw,26px); display:flex; flex-direction:column; }
  .card .plot { position:relative; margin-top:auto; height:clamp(340px,29vw,440px); }
  .card.w4 { grid-column:span 4; } .card.w6 { grid-column:span 6; } .card.full { grid-column:1 / -1; }
  .card h2 { margin:0 0 .35em; font:700 clamp(1.25rem,2vw,1.75rem)/1.05 var(--display);
             letter-spacing:-.01em; text-wrap:balance; }
  .card p { margin:0 0 16px; color:var(--bone-2); font-size:.9375rem; max-width:80ch; }
  footer { max-width:1480px; margin:0 auto; padding:20px var(--gut) 32px; border-top:1px solid var(--rule);
           color:var(--bone-2); font-size:.8125rem; }
  @media (max-width:1000px) { .card, .card.w4, .card.w6 { grid-column:1 / -1; } .card .plot { height:min(120vw,440px); } }
  @media (max-width:760px) { .strip { gap:12px; font-size:.6875rem; } .strip .when, .strip nav .meth { display:none; } }
</style>
</head>
<body>
<header class="strip">
  <a class="back" href="../"><svg viewBox="0 0 14 10" aria-hidden="true"><path d="M14 5H2M6 1L2 5l4 4" fill="none" stroke="currentColor" stroke-width="2"/></svg> Summary</a>
  <span class="when" id="when"></span>
  <nav aria-label="Primary">
    <a class="meth" href="https://github.com/biddy1618/ai-homogenization/blob/main/tracker/README.md">Methodology</a>
    <a href="https://github.com/biddy1618/ai-homogenization/tree/main/tracker">Code and data</a>
  </nav>
</header>
<div class="wrap">
  <div class="head">
    <h1>All <em>100</em> questions</h1>
    <div class="sub" id="sub"></div>
    <p class="intro">Every Monday we take Google's top results for a fixed panel of informational
    questions in five domains, read the first 5 pages that can be read in full, and measure how alike
    they are. <b>Similarity</b> is the average cosine similarity between the pages' text embeddings
    &mdash; the same measure as the accompanying study of Stack Exchange and research abstracts
    (higher = the top pages say more of the same). <b>Distinct pages out of 5</b> (Vendi score) counts
    how many genuinely different pages there are: 5 = all different, 1 = all the same.</p>
  </div>

  <div class="kpis" id="kpis"></div>

  <div class="cards">
  <div class="card">
    <h2>How alike are Google's top 5 pages? (over time)</h2>
    <p>Average similarity per run. The red line covers all questions (100 since 10/26/26); the black
       dashed line follows the original 45 questions from 10/04/26 until the panel grew. Read trends
       only after several weeks from the same search provider.</p>
    <div class="plot"><canvas id="sim"></canvas></div>
  </div>

  <div class="card">
    <h2>Distinct pages out of 5 (over time)</h2>
    <p>Vendi score of the top 5 pages, averaged over questions. Lower = more repetition.
       Axis zoomed; full scale 1&ndash;5.</p>
    <div class="plot"><canvas id="ven"></canvas></div>
  </div>

  <div class="card w4">
    <h2>By domain, latest run</h2>
    <p>Average similarity of the top 5 pages for the questions in each domain. Higher = more alike.</p>
    <div class="plot"><canvas id="domains"></canvas></div>
  </div>

  <div class="card w6">
    <h2>Where do Google's results come from?</h2>
    <p>Share of all returned results (top 10, videos excluded) by type of source, all questions
       searched in each run (45 until 10/19/26, 100 from 10/26/26; see the panel marker). Shifts here show which sources Google favours over time. Groups are ordered by their
       total share across all runs (largest at the bottom); the two "Other" groups come last.</p>
    <div class="plot"><canvas id="mix"></canvas></div>
  </div>

  <div class="card full">
    <h2>By question, latest run</h2>
    <p>Similarity of the top 5 pages per question, most alike first; coloured by domain.</p>
    <div id="lbwrap" style="position:relative"><canvas id="leaderboard"></canvas></div>
  </div>
  </div>
</div>
<footer>
  Google's top results via __PROVIDERS__; each page's main text (first ~1000 words) via ScrapingRobot;
  MiniLM whole-text embeddings. Video results and unreadable pages excluded.
  Code and data: <a href="https://github.com/biddy1618/ai-homogenization/tree/main/tracker">GitHub repository</a>.
</footer>

<script>
const DATA = __DATA__;
const us = d => { const [y, m, day] = d.split("-"); return `${m}/${day}/${y.slice(2)}`; };
const DATES = DATA.dates.map(us);
// Muted series colours for a white ground; red is reserved for the headline line.
const PALETTE = ["#4f7fd1","#e3913b","#8d6cc4","#3f9d63","#1f9aa6","#b08d57","#c75a93","#7d8a99"];
const catColor = {}; DATA.cats.forEach((c,i)=> catColor[c] = PALETTE[i % PALETTE.length]);
const BONE = "#111111", BONE2 = "#111111", MARIGOLD = "#d32d22";
const grid = {color:"rgba(32,33,36,0.08)"}, tick = {color:BONE2};
Chart.defaults.font.family = '"Avenir Next", "Nunito Sans", Arial, sans-serif';
Chart.defaults.color = BONE2;
Chart.defaults.plugins.tooltip.backgroundColor = "rgba(255,255,255,0.97)";
Chart.defaults.plugins.tooltip.borderColor = "rgba(32,33,36,0.2)";
Chart.defaults.plugins.tooltip.borderWidth = 1;
Chart.defaults.plugins.tooltip.titleColor = BONE;
Chart.defaults.plugins.tooltip.bodyColor = BONE;
Chart.defaults.plugins.tooltip.cornerRadius = 0;

const runs = DATA.dates.length;
document.getElementById("when").textContent = `Run ${runs} · ${us(DATA.latest)}`;
document.getElementById("sub").textContent =
  `Latest run ${us(DATA.latest)} · ${DATA.n_searched} questions searched, ${DATA.n_analysed} with ${DATA.k} readable pages · ${runs} runs`;

const lb = DATA.leaderboard;
const kpis = [
  ["Average similarity", DATA.latest_sim==null ? "–" : DATA.latest_sim.toFixed(2), `top ${DATA.k} pages, latest run`, ""],
  ["Distinct pages", DATA.latest_vendi==null ? "–" : DATA.latest_vendi.toFixed(2), `out of ${DATA.k}, latest run`, ""],
  ["Most alike", lb.length ? lb[0].query : "–", lb.length ? `similarity ${lb[0].cos}` : "", "text"],
  ["Most varied", lb.length ? lb[lb.length-1].query : "–", lb.length ? `similarity ${lb[lb.length-1].cos}` : "", "text"],
];
document.getElementById("kpis").innerHTML = kpis.map(k =>
  `<div class="kpi ${k[3]}"><div class="label">${k[0]}</div><div class="value">${k[1]}<small>${k[2]}</small></div></div>`).join("");

const markerPlugin = { id:"markers", afterDatasetsDraw(chart) {
  const {ctx, chartArea:a, scales:{x}} = chart;
  DATA.markers.forEach((m, j) => {
    const xp = (x.getPixelForValue(m.index - 1) + x.getPixelForValue(m.index)) / 2;
    ctx.save(); ctx.strokeStyle = "rgba(32,33,36,0.4)"; ctx.setLineDash([4,4]); ctx.lineWidth = 1;
    ctx.beginPath(); ctx.moveTo(xp, a.top); ctx.lineTo(xp, a.bottom); ctx.stroke();
    ctx.setLineDash([]); ctx.font = '600 11px "Avenir Next", "Nunito Sans", sans-serif'; ctx.textAlign = "center";
    // White box behind the label keeps it readable over any bar or line colour.
    const y = a.top + 12 + 16 * j, w = ctx.measureText(m.label).width + 10;
    const lx = Math.max(a.left + w / 2 + 2, Math.min(a.right - w / 2, xp));  // stay off the axis numbers
    ctx.fillStyle = "rgba(255,255,255,0.94)"; ctx.fillRect(lx - w / 2, y - 11, w, 15);
    ctx.fillStyle = BONE; ctx.fillText(m.label, lx, y); ctx.restore();
  });
}};

// Legend entries drawn as short lines that copy each dataset's width and dash pattern.
function lineLegend(chart) {
  return Chart.defaults.plugins.legend.labels.generateLabels(chart).map(l => {
    const d = chart.data.datasets[l.datasetIndex];
    return {...l, fillStyle:d.borderColor, strokeStyle:d.borderColor, lineWidth:d.borderWidth,
            lineDash:d.borderDash || []};
  });
}

function timeChart(id, s, label, cats, ratio) {
  const ds = [
    {label:"All questions", data:s.all, borderColor:MARIGOLD, backgroundColor:MARIGOLD,
     borderWidth:3, tension:0, pointRadius:3, spanGaps:false},
    {label:`Original ${DATA.n_core} questions (until the panel grew)`, data:s.core, borderColor:BONE,
     backgroundColor:BONE, borderDash:[6,4], borderWidth:1.5, tension:0, pointRadius:2},
  ];
  if (cats) ds.push(...DATA.cats.map(c => ({label:c, data:cats[c], borderColor:catColor[c],
     backgroundColor:catColor[c], borderWidth:1.5, tension:0, pointRadius:2})));
  new Chart(document.getElementById(id), { type:"line", data:{labels:DATES, datasets:ds},
    plugins:[markerPlugin],
    options:{ maintainAspectRatio:false, plugins:{legend:{labels:{color:BONE,font:{size:11},
        boxWidth:28, boxHeight:0, generateLabels:lineLegend}}},
      scales:{x:{grid, ticks:tick}, y:{grid, ticks:tick, title:{display:true, text:label, color:BONE2}}}}});
}
timeChart("sim", DATA.sim, "average similarity", DATA.sim_cat, 2.4);
timeChart("ven", DATA.ven, `distinct pages out of ${DATA.k}`, DATA.ven_cat, 2.4);

new Chart(document.getElementById("domains"), { type:"bar",
  data:{ labels:DATA.domains.map(d=>d.cat), datasets:[{ data:DATA.domains.map(d=>d.cos),
    backgroundColor:DATA.domains.map(d=>catColor[d.cat]) }] },
  options:{ maintainAspectRatio:false, plugins:{legend:{display:false}, tooltip:{callbacks:{afterLabel:(c)=>
      `distinct pages: ${DATA.domains[c.dataIndex].vendi} of ${DATA.k}`}}},
    scales:{ x:{grid:{display:false}, ticks:{color:BONE}},
      y:{grid, ticks:tick, title:{display:true, text:"average similarity", color:BONE2}} } } });

new Chart(document.getElementById("mix"), { type:"bar",
  data:{ labels:DATES, datasets:DATA.mix.groups.map((g,i)=>({ label:g, data:DATA.mix.values[g],
    backgroundColor:DATA.mix.colours[i] })) },
  plugins:[markerPlugin],
  options:{ maintainAspectRatio:false, plugins:{legend:{labels:{color:BONE,boxWidth:12,font:{size:11}}}},
    scales:{ x:{stacked:true, grid:{display:false}, ticks:tick},
      y:{stacked:true, max:100, grid, ticks:tick, title:{display:true, text:"% of results", color:BONE2}} } } });

const lbCanvas = document.getElementById("leaderboard");
document.getElementById("lbwrap").style.height = Math.max(300, 16 * lb.length + 70) + "px";
new Chart(lbCanvas, { type:"bar",
  data:{ labels:lb.map(d=>d.query), datasets:[{ label:"similarity", data:lb.map(d=>d.cos),
    backgroundColor:lb.map(d=>catColor[d.category]) }] },
  options:{ indexAxis:"y", maintainAspectRatio:false,
    plugins:{ legend:{ display:true, position:"top", align:"end",
        labels:{ color:BONE, boxWidth:12, font:{size:11},
          generateLabels:() => DATA.cats.map(c => ({ text:c, fillStyle:catColor[c], strokeStyle:catColor[c],
            fontColor:BONE, lineWidth:0, hidden:false })) }, onClick:() => {} },
      tooltip:{ callbacks:{ afterLabel:(c)=> `${lb[c.dataIndex].category} · distinct pages ${lb[c.dataIndex].vendi} of ${DATA.k}` } } },
    scales:{ x:{grid, ticks:tick}, y:{grid:{display:false}, ticks:{color:BONE, font:{size:10}}} } } });
document.fonts.load('400 12px "Nunito Sans"').then(() => Object.values(Chart.instances).forEach(c => c.update("none")));
</script>
</body>
</html>
"""


def us(d: str) -> str:
    y, m, day = d.split("-")
    return f"{m}/{day}/{y[2:]}"


def provider_summary(dates: list[str]) -> str:
    prov = _providers()
    spans: list[list] = []
    for d in dates:
        p = prov.get(d, "unknown provider")
        if spans and spans[-1][0] == p:
            spans[-1][2] = d
        else:
            spans.append([p, d, d])
    return ", ".join(f"{p} ({us(a)}" + (f" to {us(b)})" if b != a else ")") for p, a, b in spans)


def main() -> None:
    payload = build_payload()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    # Font and chart library are embedded: some office networks block separate files and CDNs.
    font = "data:font/woff2;base64," + base64.b64encode(FONT.read_bytes()).decode()
    html = TEMPLATE.replace("__CHARTJS__", CHARTJS.read_text(encoding="utf-8")).replace("__PROVIDERS__", provider_summary(payload["dates"])).replace("__FONT__", font)
    OUT.write_text(html.replace("__DATA__", json.dumps(payload)), encoding="utf-8")
    print(f"Wrote {OUT} ({len(payload['dates'])} run(s), latest {payload['latest']}: "
          f"{payload['n_analysed']}/{payload['n_searched']} questions with {K} readable pages).")


if __name__ == "__main__":
    main()
