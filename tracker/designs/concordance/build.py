"""Build the one-page public summary (tracker/designs/concordance/index.html) from the tracker CSVs.

    python tracker/designs/concordance/build.py

Every number on the page is computed here from tracker/data/runs_top5.csv and
tracker/queries.txt; nothing is hard-coded.
"""
import csv
import html
import json
import math
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

HERE = Path(__file__).resolve().parent
TRACKER = HERE.parent.parent
DATA = TRACKER / "data"
OUT = HERE / "index.html"

DASHBOARD_URL = "../../dashboard/"
METHODOLOGY_URL = "https://github.com/biddy1618/ai-homogenization/blob/main/tracker/README.md"
REPO_URL = "https://github.com/biddy1618/ai-homogenization"
PAGE_URL = "https://biddy1618.github.io/ai-homogenization/tracker/designs/concordance/"

TITLE = "Real-Time AI-Driven-Homogenization-Of-Ideas Tracker"
ROBOTS_SIZE = (708, 439)  # assets/robots.webp

e = html.escape


# ---------------------------------------------------------------- data

def mean(xs):
    return sum(xs) / len(xs) if xs else None


def load():
    queries = []
    for line in (TRACKER / "queries.txt").read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            cat, q = (s.strip() for s in line.split("|", 1))
            queries.append((cat, q))
    categories = list(dict.fromkeys(cat for cat, _ in queries))

    rows = list(csv.DictReader(open(DATA / "runs_top5.csv", encoding="utf-8")))
    by_date = defaultdict(list)
    for r in rows:
        by_date[r["date"]].append(r)
    dates = sorted(by_date)
    latest = dates[-1]

    def summary(pick):
        series = []
        for d in dates:
            rs = [r for r in by_date[d] if pick(r)]
            if rs:
                series.append({"date": d, "sim": mean([float(r["mean_pairwise_cosine"]) for r in rs]), "n": len(rs)})
        lr = [r for r in by_date[latest] if pick(r)]
        return {
            "series": series,
            "sim": series[-1]["sim"],
            "distinct": mean([float(r["vendi"]) for r in lr]),
        }

    overall = summary(lambda r: True)
    sectors = [dict(summary(lambda r, c=cat: r["category"] == c), name=cat) for cat in categories]

    def question(r):
        return {"query": r["query"], "category": r["category"],
                "sim": float(r["mean_pairwise_cosine"]), "distinct": float(r["vendi"])}

    meta = list(csv.DictReader(open(DATA / "_runs_meta.csv", encoding="utf-8")))
    original = int(meta[0]["n_queries"])
    added_on = next((m["run_date"] for m in meta if int(m["n_queries"]) == len(queries)), None)

    latest_rows = by_date[latest]
    ranked = sorted((question(r) for r in latest_rows), key=lambda q: q["sim"])
    series = overall["series"]
    return {
        "series": series,
        "y_range": y_range(series),
        "sim": overall["sim"],
        "distinct": overall["distinct"],
        "sectors": sorted(sectors, key=lambda s: -s["sim"]),
        "latest": latest,
        "previous": series[-2]["date"] if len(series) > 1 else None,
        "change": series[-1]["sim"] - series[-2]["sim"] if len(series) > 1 else None,
        "week": len(dates),
        "first": dates[0],
        "most": ranked[-1],
        "least": ranked[0],
        "ranked": ranked,
        "n_queries": len(queries),
        "n_read": len(latest_rows),
        "original": original,
        "added": len(queries) - original,
        "added_on": added_on,
        "share_high": sum(q["sim"] > 0.80 for q in ranked) / len(ranked),
        "share_few": sum(q["distinct"] < 2 for q in ranked) / len(ranked),
    }


# ---------------------------------------------------------------- formatting

def d_short(d):
    dt = date.fromisoformat(d)
    return dt.strftime("%m/%d/%y")


def d_long(d):
    dt = date.fromisoformat(d)
    return f"{dt.day} {dt.strftime('%b')} {dt.year}"


def f2(v):
    return f"{v:.2f}"


def f3(v):
    return f"{v:.3f}"


def signed(v):
    s = f"{v:+.3f}"
    return s.replace("-", "−")


def pct(v):
    return f"{round(v * 100)}%"


def floor_1(v):
    return f"{int(v * 10) / 10:.1f}"


# ---------------------------------------------------------------- chart

def y_range(series, step=0.05):
    """Zoomed y-axis: the data range rounded out to `step`, with headroom so the line clears the units."""
    lo = min(p["sim"] for p in series)
    hi = max(p["sim"] for p in series)
    ymin = max(0.0, math.floor((lo - 0.01) / step) * step)
    ymax = min(1.0, math.ceil((hi + 0.03) / step) * step)
    if ymax - ymin < 2 * step:
        ymax = min(1.0, ymin + 2 * step)
    return round(ymin, 2), round(ymax, 2)


def chart_svg(data, w, h, variant):
    """A plain stock-ticker chart: x and y axes, one thin line filled down to the x-axis, a blinking dot on the latest run.

    The y-axis is zoomed to the data range so weekly moves are visible; the page states the zoom.
    One anchor only: Mark's robot photo top right.
    """
    mobile = variant == "m"
    pad_l, pad_r = (44, 14) if mobile else (58, 18)
    rw = 220 if mobile else 340
    rh = rw * ROBOTS_SIZE[1] / ROBOTS_SIZE[0]
    pad_t, pad_b = (round(rh + 46), 40) if mobile else (round(rh + 16), 38)
    x0, x1 = pad_l, w - pad_r
    y0, y1 = h - pad_b, pad_t
    lo, hi = data["y_range"]

    first = date.fromisoformat(data["first"])
    last = date.fromisoformat(data["latest"])
    span = (last - first).days
    start = first - timedelta(days=round(span * (0.08 if mobile else 0.05)))
    end = last + timedelta(days=round(span * (0.38 if mobile else 0.16)))
    total = (end - start).days

    def X(d):
        return x0 + (date.fromisoformat(d) - start).days / total * (x1 - x0)

    def Y(v):
        return y0 - (v - lo) / (hi - lo) * (y0 - y1)

    out = [f'<svg class="chart chart-{variant}" viewBox="0 0 {w} {h}" '
           f'aria-label="Average similarity of Google\'s top 5 answers, week by week" '
           f'aria-describedby="chart-desc-{variant}" preserveAspectRatio="xMidYMid meet">',
           f'<desc id="chart-desc-{variant}">Line chart; the vertical axis is zoomed to {lo:.2f}–{hi:.2f} of a scale '
           f'where 0 means all five answers differ and 1 means they are identical. '
           + "; ".join(f'{d_long(p["date"])}: {f3(p["sim"])}' for p in data["series"]) + ".</desc>"]

    # gridlines and y ticks
    steps = round((hi - lo) / 0.05)
    for k in range(steps + 1):
        v = lo + k * 0.05
        y = Y(v)
        if k:
            out.append(f'<line class="grid" x1="{x0}" x2="{x1}" y1="{y:.1f}" y2="{y:.1f}"/>')
        out.append(f'<text class="tick" x="{x0 - 10}" y="{y + 4:.1f}" text-anchor="end">{v:.2f}</text>')

    # the two axes
    out.append(f'<line class="axis" x1="{x0}" x2="{x0}" y1="{y1 - 6:.1f}" y2="{y0:.1f}"/>')
    out.append(f'<line class="axis" x1="{x0}" x2="{x1}" y1="{y0:.1f}" y2="{y0:.1f}"/>')

    # x ticks: run dates, skipping ones that would collide; the latest always shows
    ticks, last_x = [], -1e9
    min_gap = 58 if mobile else 66
    for i, p in enumerate(data["series"]):
        x = X(p["date"])
        is_last = i == len(data["series"]) - 1
        if x - last_x < min_gap:
            if not is_last:
                continue
            ticks.pop()
        ticks.append((x, p["date"]))
        last_x = x
    for x, d in ticks:
        out.append(f'<line class="tick-mark" x1="{x:.1f}" x2="{x:.1f}" y1="{y0:.1f}" y2="{y0 + 5:.1f}"/>')
        out.append(f'<text class="tick tick-x" x="{x:.1f}" y="{y0 + 22:.1f}" text-anchor="middle">{d_short(d)}</text>')


    # the robots, top right, above the plot; their label beside them (above them on a phone)
    rx, ry = x1 - rw, y1 - rh - 6
    if mobile:
        out.append(f'<text class="fig-label" x="{x1:.1f}" y="{ry - 24:.1f}" text-anchor="end">Where AI is leading -</text>')
        out.append(f'<text class="fig-label" x="{x1:.1f}" y="{ry - 8:.1f}" text-anchor="end">homogenization of ideas</text>')
    else:
        out.append(f'<text class="fig-label" x="{rx - 16:.1f}" y="{y1 - 14:.1f}" text-anchor="end">Where AI is leading - homogenization of ideas</text>')
    out.append(f'<image class="fig" href="assets/robots.webp" x="{rx:.1f}" y="{ry:.1f}" width="{rw}" height="{rh:.1f}"/>')

    # the line, filled down to the x-axis, with invisible hover targets carrying each run's value
    pts = [(X(p["date"]), Y(p["sim"])) for p in data["series"]]
    path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    out.append(f'<defs><linearGradient id="fill-{variant}" x1="0" x2="0" y1="0" y2="1">'
               f'<stop class="fill-top" offset="0"/><stop class="fill-bot" offset="1"/></linearGradient></defs>')
    out.append(f'<path class="area" d="M{pts[0][0]:.1f},{y0:.1f} L{path[1:]} L{pts[-1][0]:.1f},{y0:.1f} Z" fill="url(#fill-{variant})"/>')
    out.append(f'<path class="line" d="{path}" pathLength="1"/>')
    for i, ((x, y), p) in enumerate(zip(pts, data["series"])):
        if i == len(pts) - 1:
            continue
        label = f'{d_long(p["date"])}: {f3(p["sim"])}'
        above = y - 14 > y1
        vy = y - 12 if above else y + 22
        out.append(f'<g class="pt" tabindex="0" role="img" aria-label="{e(label)}">'
                   f'<circle class="hit" cx="{x:.1f}" cy="{y:.1f}" r="18"/>'
                   f'<circle class="pt-dot" cx="{x:.1f}" cy="{y:.1f}" r="4.5"/>'
                   f'<text class="pt-val" x="{x:.1f}" y="{vy:.1f}" text-anchor="middle">{f2(p["sim"])} · {d_short(p["date"])}</text>'
                   f'</g>')

    # the live dot and its readout
    lx, ly = pts[-1]
    out.append(f'<circle class="live-ring" cx="{lx:.1f}" cy="{ly:.1f}" r="13"/>')
    out.append(f'<circle class="live-dot" cx="{lx:.1f}" cy="{ly:.1f}" r="6"/>')
    out.append(f'<text class="end-val" x="{lx + 14:.1f}" y="{ly + 8:.1f}">{f2(data["sim"])}</text>')

    out.append("</svg>")
    return "\n".join(out)


# ---------------------------------------------------------------- page

def method_html(d):
    items = [
        f"{d['n_queries']} everyday questions on finance, health, law, science and technology, 20 in each. "
        "The same questions every week; none are edited or removed.",
        "Every Monday we take Google's results for each question (United States, desktop, not logged in).",
        "We read the first 5 pages that can be read in full, in Google's order. Videos, PDFs and pages under "
        "50 words are skipped; if the top 10 results are not enough, we continue to results 11-20.",
        "Each page's text (first ~1,000 words) is turned into a numeric vector by a sentence-embedding model "
        "(MiniLM), the same method as our study of Stack Exchange answers.",
        "Similarity is the average cosine similarity between all pairs of the 5 pages: 0 means completely "
        "different, 1 means identical. The chart shows the average over all questions read that week "
        "(the vertical axis shows only the range the data uses).",
        f"Latest run, {d_long(d['latest'])}: {d['n_read']} of {d['n_queries']} questions had 5 readable pages. "
        "Google results came from SerpAPI until 10/12/26 and from Serper.dev since; part of the October rise "
        "comes with that switch.",
    ]
    li = [f"        <li>{e(t)}</li>" for t in items]
    li.append(f'        <li>Full method, code and data: <a href="{METHODOLOGY_URL}">methodology</a> · '
              f'<a href="{DASHBOARD_URL}">all {d["n_queries"]} questions</a>.</li>')
    return "\n".join(li)


def slots_html(distinct, cls=""):
    cells = []
    for i in range(5):
        f = max(0.0, min(1.0, distinct - i))
        cells.append(f'<span class="slot" style="--f:{f:.3f}"><img src="assets/robot-unit.webp" alt="" width="36" height="63"></span>')
    return f'<span class="slots {cls}" aria-hidden="true">{"".join(cells)}</span>'


def legion_html(cols=6, rows=3):
    cells = []
    for i in range(cols * rows):
        cells.append(f'<span class="unit"><img src="assets/robot-unit.webp" alt="" width="36" height="63" loading="lazy" decoding="async">'
                     f'<span>RB-{i + 1:04d}</span></span>')
    return "\n".join(cells)


def crawl_html(d):
    """This week's summary as a rolling crawl. Every figure is computed; numbers carry the spot ink."""
    def b(v):
        return f"<b>{e(v)}</b>"
    most, least = d["most"], d["least"]
    distinct = "{:.2f}".format(d["distinct"])
    lines = [
        f"Week {b(str(d['week']))}. Every Monday the tracker asks Google the same {b(str(d['n_queries']))} everyday "
        f"questions and reads the first five pages behind each answer.",
        f"This week those pages were {b(f2(d['sim']))} alike, on a scale where 1 means identical: "
        f"{b(distinct)} distinct answers out of five.",
    ]
    if d["change"] is not None:
        lines.append(f"That is {b(signed(d['change']))} since {e(d_short(d['previous']))}. Movement week to week is small, "
                     f"and the record is {d['week']} runs old.")
    lines += [
        f"{b(str(d['n_read']))} of {d['n_queries']} questions could be read in full this week.",
        f"The most alike: “{e(most['query'])}”, at {b(f2(most['sim']))}. "
        f"The least alike: “{e(least['query'])}”, at {b(f2(least['sim']))}.",
        "Read the line as a level, not yet a trend. The tracker runs again next Monday.",
    ]
    return "\n".join(f"<p>{line}</p>" for line in lines)


def ranks_band(n_rows=7, accent_row=3):
    rows = []
    for i in range(n_rows):
        if i == accent_row:
            rows.append('<p class="rank rank-accent" aria-hidden="true"><span>one distinct voice</span></p>')
        else:
            words = "the same answer · " * 8
            rows.append(f'<p class="rank" aria-hidden="true" style="--dir:{1 if i % 2 else -1}"><span>{words}</span></p>')
    return "\n".join(rows)


def render(d):
    change = d["change"]
    change_txt = signed(change) if change is not None else "—"
    if change is None:
        change_note = "the first week of the record"
    elif abs(change) < 0.01:
        change_note = f"since {d_short(d['previous'])}, a small move on a 0–1 scale"
    else:
        change_note = f"since {d_short(d['previous'])}, on a 0–1 scale"

    questions_js = json.dumps([
        {"q": q["query"], "c": q["category"], "s": round(q["sim"], 3), "v": round(q["distinct"], 2)}
        for q in d["ranked"]
    ], ensure_ascii=False)

    sectors = "\n".join(
        f'<li class="sector"><span class="plate-label">{e(s["name"].capitalize())}</span>'
        f'<span class="bar" style="--v:{s["sim"]:.3f}"><span></span></span>'
        f'<span class="sector-val" data-resolve>{f2(s["sim"])}</span></li>'
        for s in d["sectors"]
    )
    record = "\n".join(
        f'<tr><th scope="row">{d_long(p["date"])}</th><td>{p["n"]}</td><td>{f3(p["sim"])}</td></tr>'
        for p in d["series"]
    )
    most, least = d["most"], d["least"]
    start_idx = len(d["ranked"]) // 2

    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(TITLE)}</title>
<meta name="description" content="Every week, the same 100 everyday questions to Google. This week the top 5 answers are {f2(d['sim'])} alike on a 0–1 scale: {d['distinct']:.2f} distinct answers out of 5.">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(TITLE)}">
<meta property="og:description" content="Google's top 5 answers to 100 everyday questions are {f2(d['sim'])} alike this week: {d['distinct']:.2f} distinct answers out of 5.">
<meta property="og:image" content="{PAGE_URL}assets/share-robots.jpg">
<meta property="og:url" content="{PAGE_URL}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#ffffff">
<link rel="preload" href="fonts/anybody.woff2" as="font" type="font/woff2" crossorigin>
<style>
@font-face {{ font-family: "Anybody"; src: url("fonts/anybody.woff2") format("woff2"); font-weight: 100 900; font-stretch: 50% 150%; font-display: swap; }}
@font-face {{ font-family: "Archivo"; src: url("fonts/archivo.woff2") format("woff2"); font-weight: 100 900; font-stretch: 62% 125%; font-display: swap; }}

:root {{
  --bg: #ffffff;
  --bg-2: #f6f7f8;
  --fg: #202124;
  --fg-2: #5f6368;
  --accent: #d93025;
  --rule: 32 33 36;
  --display: "Anybody", "Archivo", system-ui, sans-serif;
  --body: "Archivo", system-ui, sans-serif;
  --gut: clamp(18px, 3.4vw, 56px);
  --cut: 4.5vw;
  color-scheme: light;
}}
* {{ box-sizing: border-box; }}
html {{ background: var(--bg-2); scrollbar-color: #bdc1c6 var(--bg); }}
body {{ margin: 0; color: var(--fg); font: 400 1.0625rem/1.55 var(--body); font-stretch: 100%;
  -webkit-font-smoothing: antialiased; text-rendering: optimizeLegibility; }}
::selection {{ background: var(--accent); color: var(--bg); }}
a {{ color: inherit; text-underline-offset: .22em; text-decoration-thickness: 1px; }}
a:hover {{ color: var(--accent); }}
:focus-visible {{ outline: 3px solid var(--accent); outline-offset: 3px; }}
img {{ display: block; max-width: 100%; }}
.wrap {{ padding-inline: var(--gut); max-width: 1680px; margin-inline: auto; }}
.top {{ background: var(--bg); }}
.num {{ font-variant-numeric: tabular-nums lining-nums; }}
.sr {{ position: absolute; width: 1px; height: 1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; }}

/* ---------- header strip */
.strip {{ display: flex; align-items: center; gap: 24px; padding-block: 12px; border-bottom: 1px solid rgb(var(--rule) / .16);
  font: 600 .8125rem/1 var(--display); font-stretch: 120%; letter-spacing: .08em; text-transform: uppercase; }}
.mark {{ display: flex; align-items: center; gap: 10px; text-decoration: none; }}
.mark svg {{ width: 18px; height: 22px; }}
.strip .week {{ color: var(--fg-2); font-weight: 500; }}
.strip nav {{ margin-left: auto; display: flex; align-items: center; gap: 22px; }}
.strip nav a {{ text-decoration: none; }}
.btn {{ display: inline-flex; align-items: center; gap: .6em; background: var(--accent); color: var(--bg);
  padding: .78em 1.1em .72em; text-decoration: none; font: 800 .8125rem/1 var(--display); font-stretch: 120%;
  letter-spacing: .08em; text-transform: uppercase; clip-path: polygon(0 0, 100% 0, calc(100% - 10px) 100%, 0 100%);
  transition: background-color .2s cubic-bezier(.2,.7,.2,1); }}
.btn:hover {{ background: var(--fg); color: var(--bg); }}
.btn svg {{ width: 14px; height: 10px; }}

/* ---------- title */
.title {{ margin: 0; padding-top: clamp(16px, 1.8vw, 28px); white-space: nowrap; overflow: hidden;
  font: 850 3vw/1 var(--display); font-stretch: 112%; letter-spacing: -.01em; text-transform: uppercase; }}

/* ---------- scene band */
.scene {{ position: relative; z-index: 1; isolation: isolate; height: clamp(400px, 33vw, 620px); overflow: hidden;
  clip-path: polygon(0 0, 100% 0, 100% calc(100% - var(--cut)), 0 100%); margin-bottom: calc(var(--cut) * -1); }}
.scene picture {{ position: absolute; inset: 0; z-index: -1; }}
.scene img.bg {{ position: absolute; inset: -8% 0 0 0; width: 100%; height: 116%; object-fit: cover; object-position: 50% 64%; will-change: transform; }}
.scene-inner {{ height: 100%; display: flex; flex-direction: column; justify-content: space-between; padding-bottom: calc(var(--cut) + clamp(10px, 1.2vw, 22px)); }}
.verdict {{ position: relative; display: flex; align-items: flex-end; gap: clamp(18px, 2.2vw, 40px); align-self: flex-end; max-width: 60%; }}
.big {{ display: block; flex: none; margin-left: -.04em; font: 900 clamp(5rem, 10.5vw, 11.5rem)/.8 var(--display); font-stretch: 150%;
  letter-spacing: -.04em; color: var(--accent); }}
.verdict p {{ margin: 0 0 .2em; max-width: 31ch; background: rgb(0 0 0 / .94); border: 1px solid rgb(var(--rule) / .18); padding: .8em 1em .85em; font: 600 clamp(1.05rem, 1.45vw, 1.6rem)/1.28 var(--body); font-stretch: 96%; text-wrap: balance; }}
.verdict p strong {{ color: var(--accent); font-weight: 750; }}

/* ---------- chart panel */
.panel {{ position: relative; background: var(--bg); padding-top: calc(var(--cut) * .6); }}
.chart-wrap {{ position: relative; }}
.panel-top {{ padding-top: clamp(8px, 1.4vw, 20px); }}
.panel-top .title {{ text-shadow: none; padding-bottom: clamp(10px, 1.4vw, 22px); }}
@media (max-width: 760px) {{
  .panel-top .title {{ white-space: normal; overflow: visible; font-size: clamp(1.7rem, 8.4vw, 2.6rem); line-height: 1.02; font-stretch: 75%; }}
}}
.method {{ margin: clamp(18px, 2vw, 30px) 0 0; padding: clamp(16px, 1.8vw, 26px) 0 clamp(28px, 3vw, 44px); border-top: 1px solid rgb(var(--rule) / .18); }}
.method h2 {{ margin: 0 0 .7em; }}
.method ul {{ margin: 0; padding-left: 1.2em; display: grid; gap: .45em; max-width: 78ch; color: var(--fg); }}
.method li::marker {{ color: var(--accent); }}
.method a {{ color: var(--accent); }}
.scene.scene-band {{ height: clamp(260px, 30vw, 540px); background: var(--bg); clip-path: none; margin-bottom: 0; }}
.chart {{ display: block; width: 100%; height: auto; }}
.chart-m {{ display: none; }}
.chart .grid {{ stroke: rgb(var(--rule) / .09); stroke-width: 1; stroke-dasharray: 2 5; }}
.chart .axis {{ stroke: rgb(var(--rule) / .55); stroke-width: 1.25; }}
.chart .tick-mark {{ stroke: rgb(var(--rule) / .55); stroke-width: 1.25; }}
.chart .tick {{ fill: var(--fg-2); font: 500 13px var(--body); font-variant-numeric: tabular-nums; }}
.chart .axis-note {{ fill: var(--fg-2); font: 500 12px var(--body); }}
.chart .gap-label {{ fill: rgb(var(--rule) / .55); font: 600 11px var(--display); font-stretch: 120%; letter-spacing: .08em; text-transform: uppercase; }}
.chart .line {{ fill: none; stroke: var(--accent); stroke-width: 2.25; stroke-linejoin: round; stroke-linecap: round; }}
.chart .fill-top {{ stop-color: var(--accent); stop-opacity: .28; }}
.chart .fill-bot {{ stop-color: var(--accent); stop-opacity: .03; }}
.chart .hit {{ fill: transparent; cursor: pointer; pointer-events: all; }}
.chart .pt {{ outline: none; cursor: pointer; }}
.chart .pt-dot {{ fill: var(--bg); stroke: var(--accent); stroke-width: 2; opacity: 0; transition: opacity .15s; pointer-events: none; }}
.chart .pt-val {{ fill: var(--fg); font: 700 13px var(--body); font-variant-numeric: tabular-nums; opacity: 0; transition: opacity .15s;
  paint-order: stroke; stroke: var(--bg); stroke-width: 4px; pointer-events: none; }}
.chart .pt:hover .pt-dot, .chart .pt:focus-visible .pt-dot {{ opacity: 1; }}
.chart .pt:hover .pt-val, .chart .pt:focus-visible .pt-val {{ opacity: 1; }}
.chart .pt:focus-visible .pt-dot {{ stroke-width: 3; }}
.chart .live-dot {{ fill: var(--accent); }}
.chart .live-ring {{ fill: none; stroke: var(--accent); stroke-width: 1.5; opacity: 0; }}
.chart .end-val {{ fill: var(--accent); font: 850 26px var(--display); font-stretch: 130%; font-variant-numeric: tabular-nums; }}
.chart .end-chg {{ fill: var(--fg); font: 600 14px var(--body); }}
.chart .end-chg-n {{ fill: var(--accent); font-weight: 800; }}
.chart .fig-label {{ fill: var(--fg); font: 700 12px var(--display); font-stretch: 125%; letter-spacing: .1em; text-transform: uppercase; }}
.readout {{ display: flex; flex-wrap: wrap; align-items: baseline; justify-content: space-between; gap: 10px 32px;
  padding-block: 14px 30px; border-top: 1px solid rgb(var(--rule) / .14); color: var(--fg-2); font-size: .95rem; }}
.readout .change {{ color: var(--fg); font-weight: 600; }}
.readout .change b {{ color: var(--accent); font: 800 1.1em var(--body); font-variant-numeric: tabular-nums; }}

/* ---------- this week, as a rolling crawl */
.crawl-band {{ position: relative; background: var(--bg); padding-block: clamp(28px, 4vw, 56px) clamp(40px, 5vw, 72px); border-top: 1px solid rgb(var(--rule) / .1); }}
.crawl-head {{ display: flex; align-items: baseline; justify-content: space-between; gap: 16px; }}
.crawl-head .plate-label {{ color: var(--fg-2); }}
.crawl-toggle {{ font: 650 .75rem/1 var(--display); font-stretch: 115%; letter-spacing: .08em; text-transform: uppercase; color: var(--fg);
  background: transparent; border: 1px solid rgb(var(--rule) / .35); padding: .8em 1em; min-height: 36px; cursor: pointer; transition: border-color .2s, color .2s; }}
.crawl-toggle:hover {{ border-color: var(--accent); color: var(--accent); }}
.crawl {{ height: clamp(280px, 32vw, 400px); overflow: hidden; perspective: 560px; perspective-origin: 50% 0;
  mask-image: linear-gradient(180deg, transparent 0, #000 14%, #000 86%, transparent 100%); }}
.crawl-inner {{ max-width: 38ch; margin-inline: auto; padding-block: 0 8%;
  transform: rotateX(24deg) translateY(var(--crawl-start, 40%)); transform-origin: 50% 0; text-align: center;
  font: 760 clamp(1.2rem, 2.2vw, 1.75rem)/1.4 var(--display); font-stretch: 92%; letter-spacing: .01em; color: var(--fg); text-wrap: pretty; }}
.crawl-inner p {{ margin: 0 0 1.05em; }}
.crawl-inner b {{ color: var(--accent); font-weight: 850; font-variant-numeric: tabular-nums; }}

/* ---------- sections */
section {{ position: relative; }}
.s-pad {{ padding-block: clamp(64px, 8vw, 128px); }}
h2 {{ margin: 0 0 .5em; font: 850 clamp(2.2rem, 4.6vw, 4.6rem)/.95 var(--display); font-stretch: 140%; letter-spacing: -.02em; text-transform: uppercase; text-wrap: balance; }}
h2 em {{ font-style: normal; color: var(--accent); }}
.lede {{ max-width: 62ch; color: var(--fg-2); font-size: 1.125rem; margin: 0 0 2.2em; }}
.lede strong {{ color: var(--fg); font-weight: 650; }}

/* how it works: five slots */
.how {{ display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, 1fr); gap: clamp(32px, 5vw, 88px); align-items: center; }}
.slots {{ display: grid; grid-template-columns: repeat(5, 1fr); gap: clamp(6px, .8vw, 12px); }}
.slot {{ position: relative; aspect-ratio: 52 / 78; background: var(--bg); overflow: hidden; border: 1px solid rgb(var(--rule) / .14); }}
.slot img {{ position: absolute; left: 50%; bottom: 6%; width: 62%; transform: translateX(-50%); height: auto; }}
.slot::before {{ content: ""; position: absolute; inset: auto 0 0 0; height: calc(var(--f) * 100%); background: var(--accent); z-index: 1;
  transition: height .7s cubic-bezier(.16,1,.3,1); }}
.slots-caption {{ display: flex; justify-content: space-between; margin-top: 12px; color: var(--fg-2); font-size: .875rem; }}
.slots-caption b {{ color: var(--accent); font-weight: 700; }}
.plates {{ display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1px; background: rgb(var(--rule) / .16); border: 1px solid rgb(var(--rule) / .16); margin-top: 28px; }}
.plate {{ background: var(--bg-2); padding: 16px 18px 18px; display: grid; gap: 6px; }}
.plate-label {{ font: 650 .75rem/1.2 var(--display); font-stretch: 120%; letter-spacing: .1em; text-transform: uppercase; color: var(--fg-2); }}
.plate-val {{ font: 850 clamp(2rem, 3.4vw, 3rem)/1 var(--display); font-stretch: 140%; color: var(--fg); }}
.plate p {{ margin: 0; font-size: .9375rem; color: var(--fg-2); }}

/* scan the ranks: question slider */
.scan {{ background: var(--bg); }}
.scan-grid {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.25fr); gap: clamp(32px, 5vw, 88px); align-items: start; }}
.dossier {{ border: 1px solid rgb(var(--rule) / .18); background: var(--bg-2); }}
.dossier-head {{ display: grid; grid-template-columns: 1fr auto; gap: 4px 20px; padding: 18px 20px; border-bottom: 1px solid rgb(var(--rule) / .14); }}
.dossier-q {{ grid-column: 1 / -1; margin: 6px 0 0; min-height: 2.5em; font: 750 clamp(1.35rem, 2.2vw, 2rem)/1.15 var(--display); font-stretch: 105%; text-wrap: balance; }}
.dossier-body {{ display: grid; grid-template-columns: auto 1fr; gap: 20px 28px; align-items: center; padding: 20px; }}
.dossier-sim {{ font: 900 clamp(3.2rem, 6vw, 5.4rem)/.85 var(--display); font-stretch: 150%; color: var(--accent); letter-spacing: -.03em; }}
.scale {{ position: relative; height: 10px; background: rgb(var(--rule) / .12); margin-top: 6px; }}
.scale span {{ position: absolute; inset: 0 auto 0 0; width: calc(var(--v) * 100%); background: var(--accent); transition: width .5s cubic-bezier(.16,1,.3,1); }}
.scale-ends {{ display: flex; justify-content: space-between; margin-top: 6px; font-size: .8125rem; color: var(--fg-2); }}
.dossier .slots {{ grid-column: 1 / -1; }}
.dossier .slots-caption {{ grid-column: 1 / -1; margin-top: -8px; }}
.picker {{ margin-top: 26px; }}
.picker label {{ display: block; margin-bottom: 10px; }}
.range {{ -webkit-appearance: none; appearance: none; width: 100%; height: 44px; background: transparent; cursor: pointer; }}
.range::-webkit-slider-runnable-track {{ height: 4px; background: linear-gradient(90deg, var(--fg-2), var(--accent)); }}
.range::-moz-range-track {{ height: 4px; background: linear-gradient(90deg, var(--fg-2), var(--accent)); }}
.range::-webkit-slider-thumb {{ -webkit-appearance: none; width: 22px; height: 30px; margin-top: -13px; background: var(--fg); border: 3px solid var(--bg); clip-path: polygon(0 0, 100% 0, 100% 72%, 50% 100%, 0 72%); }}
.range::-moz-range-thumb {{ width: 22px; height: 30px; background: var(--fg); border: 0; border-radius: 0; }}
.range-ends {{ display: flex; justify-content: space-between; gap: 16px; font-size: .875rem; color: var(--fg-2); }}
.jumps {{ display: flex; flex-wrap: wrap; gap: 10px; margin-top: 18px; }}
.jump {{ font: 650 .8125rem/1 var(--display); font-stretch: 115%; letter-spacing: .06em; text-transform: uppercase; color: var(--fg);
  background: transparent; border: 1px solid rgb(var(--rule) / .35); padding: .85em 1em; cursor: pointer; transition: border-color .2s, color .2s; }}
.jump:hover {{ border-color: var(--accent); color: var(--accent); }}

/* sectors */
.sectors {{ list-style: none; margin: 0; padding: 0; display: grid; gap: 2px; }}
.sector {{ display: grid; grid-template-columns: 7.5rem 1fr 4rem; gap: 18px; align-items: center; padding: 14px 0; border-bottom: 1px solid rgb(var(--rule) / .12); }}
.sector .plate-label {{ color: var(--fg); font-size: .875rem; }}
.bar {{ position: relative; height: 22px; background: rgb(var(--rule) / .08); }}
.bar span {{ position: absolute; inset: 0 auto 0 0; width: calc(var(--v) * 100%); background: var(--fg); }}
.sector:first-child .bar span {{ background: var(--accent); }}
.sector-val {{ text-align: right; font: 800 1.5rem/1 var(--display); font-stretch: 130%; font-variant-numeric: tabular-nums; }}
.sector-axis {{ display: grid; grid-template-columns: 7.5rem 1fr 4rem; gap: 18px; padding-top: 8px; font-size: .8125rem; color: var(--fg-2); }}
.sector-axis span:nth-child(2) {{ display: flex; justify-content: space-between; }}

/* massed ranks */
.ranks {{ overflow: hidden; padding-block: clamp(36px, 5vw, 72px); background: var(--bg-2); border-block: 1px solid rgb(var(--rule) / .12); }}
.rank {{ margin: 0; white-space: nowrap; font: 800 clamp(1.6rem, 3.6vw, 3.4rem)/1.02 var(--display); font-stretch: 50%; letter-spacing: .01em;
  text-transform: uppercase; color: rgb(var(--rule) / .24); }}
.rank span {{ display: inline-block; }}
.rank-accent {{ color: var(--accent); font-stretch: 150%; font-weight: 900; padding-left: var(--gut); }}
@supports (animation-timeline: view()) {{
  @media (prefers-reduced-motion: no-preference) {{
    .rank:not(.rank-accent) span {{ animation: march linear both; animation-timeline: view(); }}
    @keyframes march {{ from {{ transform: translateX(calc(var(--dir) * -4%)); }} to {{ transform: translateX(calc(var(--dir) * 4% - 8%)); }} }}
  }}
}}

/* record */
.record-grid {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.1fr); gap: clamp(32px, 5vw, 88px); align-items: start; }}
table {{ width: 100%; border-collapse: collapse; font-variant-numeric: tabular-nums; }}
caption {{ text-align: left; margin-bottom: 10px; color: var(--fg-2); font-size: .875rem; }}
th, td {{ text-align: left; padding: 10px 0; border-bottom: 1px solid rgb(var(--rule) / .12); font-weight: 400; }}
thead th {{ font: 650 .75rem/1.2 var(--display); font-stretch: 120%; letter-spacing: .1em; text-transform: uppercase; color: var(--fg-2); }}
td:last-child, th:last-child {{ text-align: right; }}
td:nth-child(2), thead th:nth-child(2) {{ text-align: right; padding-right: 8%; color: var(--fg-2); }}
tbody tr:last-child td:last-child {{ color: var(--accent); font-weight: 700; }}

/* close */
.close {{ background: var(--bg); text-align: left; overflow: hidden; }}
.close h2 {{ max-width: 16ch; }}
.close-grid {{ display: grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1fr); gap: clamp(32px, 5vw, 88px); align-items: center; }}
.legion {{ display: grid; grid-template-columns: repeat(6, 1fr); gap: 1px; background: rgb(var(--rule) / .1); border: 1px solid rgb(var(--rule) / .1); }}
.unit {{ background: var(--bg); padding: 10px 8px 8px; display: grid; justify-items: center; gap: 6px; }}
.unit img {{ width: 46%; height: auto; }}
.unit span {{ font: 600 .625rem/1 var(--display); font-stretch: 110%; letter-spacing: .12em; color: rgb(var(--rule) / .66); font-variant-numeric: tabular-nums; }}
.actions {{ display: flex; flex-wrap: wrap; gap: 14px 28px; align-items: center; margin-top: 8px; }}
.actions .btn {{ font-size: .9375rem; padding: 1em 1.3em .95em; }}
.foot {{ display: flex; flex-wrap: wrap; gap: 8px 28px; justify-content: space-between; padding-block: 22px 28px; border-top: 1px solid rgb(var(--rule) / .12); color: var(--fg-2); font-size: .8125rem; }}

/* ---------- motion */
@media (prefers-reduced-motion: no-preference) {{
  /* Line stays visible by default; draw only softens the first entrance. */
  .js .chart .line.draw {{ stroke-dasharray: 1; animation: draw 1.4s cubic-bezier(.16,1,.3,1) both; }}
  @keyframes draw {{
    from {{ stroke-dashoffset: 1; }}
    to {{ stroke-dashoffset: 0; }}
  }}
  .chart .live-dot {{ animation: live-dot 1.1s steps(1, end) infinite; }}
  @keyframes live-dot {{
    0%, 49% {{ opacity: 1; }}
    50%, 100% {{ opacity: 0; }}
  }}
  .chart .live-ring {{ transform-box: fill-box; transform-origin: center; animation: live-ring 2.2s cubic-bezier(.16,1,.3,1) infinite; }}
  @keyframes live-ring {{
    0% {{ opacity: .55; transform: scale(.4); }}
    70%, 100% {{ opacity: 0; transform: scale(1.4); }}
  }}
  /* Start low in the frame, ~1.5s hold, roll out; loop jumps straight back to the start. */
  .crawl.running .crawl-inner {{ animation: crawl var(--crawl-dur, 36s) linear infinite; }}
  .crawl.paused .crawl-inner {{ animation-play-state: paused; }}
  @keyframes crawl {{
    0%, 4% {{ transform: rotateX(24deg) translateY(var(--crawl-start, 40%)); }}
    100% {{ transform: rotateX(24deg) translateY(var(--crawl-end, -72%)); }}
  }}
}}
@media (prefers-reduced-motion: reduce) {{
  .crawl {{ height: auto; perspective: none; mask-image: none; }}
  .crawl-inner {{ transform: none; padding-block: 0; }}
  .crawl-toggle {{ display: none; }}
}}

/* ---------- responsive */
@media (max-width: 1100px) {{
  .how, .scan-grid, .record-grid {{ grid-template-columns: 1fr; }}
}}
@media (max-width: 760px) {{
  :root {{ --cut: 9vw; }}
  .strip {{ gap: 12px; font-size: .6875rem; white-space: nowrap; }}
  .strip .btn {{ font-size: .6875rem; padding: .8em .95em .75em; }}
  .mark span, .strip .wk {{ display: none; }}
  .close-grid {{ grid-template-columns: 1fr; }}
  .legion {{ grid-template-columns: repeat(4, 1fr); }}
  .legion .unit:nth-child(n+13) {{ display: none; }}
  .strip nav {{ gap: 14px; }}
  .strip nav .meth {{ display: none; }}
  .title {{ font-stretch: 56%; font-size: 3.9vw; }}
  .scene {{ height: auto; display: flex; flex-direction: column; clip-path: polygon(0 0, 100% 0, 100% calc(100% - var(--cut)), 0 100%); }}
  .scene-inner {{ display: contents; }}
  .scene .title {{ order: -1; padding: 14px var(--gut) 12px; text-shadow: none; }}
  .scene .verdict {{ padding-inline: var(--gut); max-width: none; align-self: stretch; }}
  .scene picture {{ position: relative; display: block; aspect-ratio: 5 / 4; overflow: hidden; }}
  .scene img.bg {{ inset: -6% 0 0 0; height: 112%; object-position: 24% 50%; }}
  .scene {{ background: var(--bg-2); }}
  .scene.scene-band {{ height: auto; }}
  .scene::after {{ display: none; }}
  .scene .verdict {{ display: block; margin-top: -16vw; padding-bottom: calc(var(--cut) + 34px); }}
  .verdict p {{ background: none; border: 0; padding: 0; }}
  .big {{ font-size: 29vw; margin-bottom: 14px; }}
  .chart-d {{ display: none; }}
  .chart-m {{ display: block; }}
  .chart .tick {{ font-size: 12px; }}
  .chart .axis-note {{ font-size: 11px; }}
  .chart .fig-label {{ font-size: 11px; }}
  .chart .gap-label {{ font-size: 10px; letter-spacing: .04em; }}
  .chart .end-val {{ font-size: 22px; }}
  .chart .end-chg {{ font-size: 12px; }}
  .crawl {{ height: min(52vh, 340px); }}
  .crawl-inner {{ font-size: clamp(1.1rem, 4.4vw, 1.35rem); max-width: 34ch; }}
  .sector, .sector-axis {{ grid-template-columns: 5.2rem 1fr 3.4rem; gap: 12px; }}
  .plates {{ grid-template-columns: 1fr; }}
  .dossier-body {{ grid-template-columns: 1fr; }}
}}
</style>
</head>
<body>
<div class="top">
<header class="wrap strip">
  <a class="mark" href="./" aria-label="Homogenization Tracker, home">
    <svg viewBox="0 0 18 22" aria-hidden="true"><rect x="8.2" y="0.5" width="1.6" height="4" fill="currentColor"/><rect x="2" y="4.5" width="14" height="11" fill="currentColor"/><circle cx="6" cy="9" r="1.9" style="fill:var(--accent)"/><circle cx="12" cy="9" r="1.9" style="fill:var(--accent)"/><rect x="5.5" y="12" width="7" height="1.6" style="fill:var(--bg)"/><rect x="0.5" y="7.5" width="1.5" height="4" style="fill:var(--accent)"/><rect x="16" y="7.5" width="1.5" height="4" style="fill:var(--accent)"/><rect x="4" y="17" width="10" height="4.5" fill="currentColor"/></svg>
    <span>Homogenization Tracker</span>
  </a>
  <span class="week num"><span class="wk">Week {d['week']} · </span>{d_long(d['latest'])}</span>
  <nav aria-label="Primary">
    <a class="meth" href="{METHODOLOGY_URL}">Methodology</a>
    <a class="btn" href="{DASHBOARD_URL}">All {d['n_queries']} questions <svg viewBox="0 0 14 10" aria-hidden="true"><path d="M0 5h12M8 1l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2"/></svg></a>
  </nav>
</header>
</div>

<main>
<section class="panel panel-top" aria-labelledby="page-title">
  <div class="wrap">
    <h1 class="title" id="page-title" data-fit>{e(TITLE)}</h1>
    <figure class="chart-wrap" style="margin:0">
      {chart_svg(d, 1200, 500, "d")}
      {chart_svg(d, 420, 560, "m")}
    </figure>
    <div class="method" aria-labelledby="method-h">
      <h2 id="method-h" class="plate-label">Methodology</h2>
      <ul>
{method_html(d)}
      </ul>
    </div>
  </div>
</section>

<section class="scene scene-band" aria-hidden="true">
  <picture>
    <source media="(max-width: 760px)" srcset="assets/robot-scene-sm.webp">
    <img class="bg" src="assets/robot-scene.webp" alt="" width="2048" height="1152" loading="lazy">
  </picture>
</section>

<section class="crawl-band" aria-labelledby="crawl-h">
  <div class="wrap">
    <div class="crawl-head">
      <h2 id="crawl-h" class="plate-label" style="margin:0">This week, in brief</h2>
      <button class="crawl-toggle" type="button" aria-controls="crawl" aria-pressed="false">Pause</button>
    </div>
    <div class="crawl" id="crawl">
      <div class="crawl-inner">
{crawl_html(d)}
      </div>
    </div>
  </div>
</section>

<section class="s-pad" aria-labelledby="how-h">
  <div class="wrap how">
    <div>
      <h2 id="how-h">Five answers. <em>{d['distinct']:.2f}</em> voices.</h2>
      <p class="lede">Every week the tracker asks Google the same <strong>{d['n_queries']} everyday questions</strong> about money, health, law, science and technology. It reads the first 5 readable pages behind each one and measures how much they say the same thing. A score of 0 would mean five different answers; 1 would mean five copies of one.</p>
      <div class="plates">
        <div class="plate"><span class="plate-label">Questions above 0.80</span><span class="plate-val num" data-resolve>{pct(d['share_high'])}</span><p>of this week's questions return answers that are mostly alike.</p></div>
        <div class="plate"><span class="plate-label">Fewer than 2 distinct pages</span><span class="plate-val num" data-resolve>{pct(d['share_few'])}</span><p>of questions get less than two distinct pages out of five.</p></div>
      </div>
    </div>
    <div>
      {slots_html(d['distinct'], 'slots-hero')}
      <p class="slots-caption num"><span>Top 5 pages this week: red is distinct, a robot is a repeat</span><span><b>{d['distinct']:.2f}</b> of 5 distinct</span></p>
    </div>
  </div>
</section>

<section class="scan s-pad" aria-labelledby="scan-h">
  <div class="wrap scan-grid">
    <div>
      <h2 id="scan-h">Scan the <em>ranks</em></h2>
      <p class="lede">All {d['n_read']} questions read this week, lined up from the most varied answers to the most alike. Drag through them.</p>
      <div class="picker">
        <label for="q-range" class="plate-label">Question, least to most alike</label>
        <input id="q-range" class="range" type="range" min="0" max="{len(d['ranked']) - 1}" value="{start_idx}" step="1" aria-describedby="q-out">
        <div class="range-ends"><span>Most varied</span><span>Most alike</span></div>
        <div class="jumps">
          <button class="jump" type="button" data-jump="0">Least alike</button>
          <button class="jump" type="button" data-jump="{len(d['ranked']) - 1}">Most alike</button>
        </div>
      </div>
    </div>
    <article class="dossier" id="q-out" aria-live="polite">
      <div class="dossier-head">
        <span class="plate-label" id="q-cat">{e(d['ranked'][start_idx]['category'].capitalize())}</span>
        <span class="plate-label num" id="q-rank">{start_idx + 1} of {len(d['ranked'])}</span>
        <p class="dossier-q" id="q-text">“{e(d['ranked'][start_idx]['query'])}”</p>
      </div>
      <div class="dossier-body">
        <span class="dossier-sim num" id="q-sim">{f2(d['ranked'][start_idx]['sim'])}</span>
        <div>
          <span class="plate-label">Similarity of its top 5 pages</span>
          <div class="scale" id="q-scale" style="--v:{d['ranked'][start_idx]['sim']:.3f}"><span></span></div>
          <div class="scale-ends"><span>0 all different</span><span>1 identical</span></div>
        </div>
        {slots_html(d['ranked'][start_idx]['distinct'], 'q-slots')}
        <p class="slots-caption num"><span>Distinct pages</span><span><b id="q-distinct">{d['ranked'][start_idx]['distinct']:.2f}</b> of 5</span></p>
      </div>
    </article>
  </div>
</section>

<section class="s-pad" aria-labelledby="sec-h">
  <div class="wrap">
    <h2 id="sec-h">Five sectors, <em>all above {floor_1(d['sectors'][-1]['sim'])}</em></h2>
    <p class="lede">Average similarity by topic this week, on the full 0–1 scale. <strong>{e(d['sectors'][0]['name'].capitalize())}</strong> answers are the most alike; <strong>{e(d['sectors'][-1]['name'].capitalize())}</strong> the least.</p>
    <ul class="sectors">
{sectors}
    </ul>
    <div class="sector-axis" aria-hidden="true"><span></span><span><span>0</span><span>0.5</span><span>1</span></span><span></span></div>
  </div>
</section>

<div class="ranks" aria-hidden="true">
{ranks_band()}
</div>

<section class="s-pad" aria-labelledby="rec-h">
  <div class="wrap record-grid">
    <div>
      <h2 id="rec-h">The <em>record</em></h2>
      <p class="lede">Questions are never edited or removed. {d['original']} have been asked since {d_long(d['first'])}; {d['added']} more joined on {d_long(d['added_on']) if d['added_on'] else 'a later run'}. The Questions column counts those read in each run. Week-to-week movement is small and the series is young, so read the line as a level, not a trend.</p>
      <p class="lede">Most alike this week: <strong>“{e(most['query'])}”</strong> at {f3(most['sim'])}. Least alike: <strong>“{e(least['query'])}”</strong> at {f3(least['sim'])}.</p>
    </div>
    <table>
      <caption>Average similarity of the top 5 pages, per run</caption>
      <thead><tr><th scope="col">Run</th><th scope="col">Questions</th><th scope="col">Similarity</th></tr></thead>
      <tbody>
{record}
      </tbody>
    </table>
  </div>
</section>

<section class="close s-pad" aria-labelledby="close-h">
  <div class="wrap close-grid">
    <div>
    <h2 id="close-h">Measured live, <em>not argued</em></h2>
    <p class="lede">Real Google results, a fixed panel, a weekly run, and every number public in the repository. The full method, including how pages are chosen and compared, is one click away.</p>
    <div class="actions">
      <a class="btn" href="{DASHBOARD_URL}">All {d['n_queries']} questions <svg viewBox="0 0 14 10" aria-hidden="true"><path d="M0 5h12M8 1l4 4-4 4" fill="none" stroke="currentColor" stroke-width="2"/></svg></a>
      <a href="{METHODOLOGY_URL}">Methodology</a>
      <a href="{REPO_URL}">Code and data</a>
    </div>
    </div>
    <div class="legion" aria-hidden="true">
{legion_html()}
    </div>
  </div>
</section>
</main>

<footer class="wrap foot">
  <span class="num">Built from the run of {d_long(d['latest'])}. Updated weekly.</span>
  <span>The robot scene and the robot drawing are generated artwork.</span>
</footer>

<script>
(() => {{
  document.documentElement.classList.add('js');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const Q = {questions_js};

  // one-line title: fit to its column
  const title = document.querySelector('[data-fit]');
  const narrow = matchMedia('(max-width: 760px)');
  function fit() {{
    title.style.fontSize = '';
    if (narrow.matches) return;  // phones: the title wraps instead of shrinking
    const cs = getComputedStyle(title);
    const avail = title.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
    const span = document.createElement('span');
    span.textContent = title.textContent;
    span.style.whiteSpace = 'nowrap';
    title.textContent = '';
    title.appendChild(span);
    const w = span.getBoundingClientRect().width;
    const size = parseFloat(cs.fontSize) * (avail / w) * 0.995;
    title.textContent = span.textContent;
    title.style.fontSize = size + 'px';
  }}
  document.fonts.ready.then(fit);
  addEventListener('resize', fit);

  // figures resolve character by character
  function resolve(el) {{
    const final = el.textContent;
    if (reduced) return;
    let t = 0;
    const steps = 14;
    const id = setInterval(() => {{
      t++;
      el.textContent = [...final].map((ch, i) => (/\\d/.test(ch) && t < steps - (final.length - i) * 2) ? String((Math.random() * 10) | 0) : ch).join('');
      if (t >= steps) {{ clearInterval(id); el.textContent = final; }}
    }}, 42);
  }}
  const io = new IntersectionObserver(entries => {{
    for (const en of entries) if (en.isIntersecting) {{ resolve(en.target); io.unobserve(en.target); }}
  }}, {{ threshold: .6 }});
  document.querySelectorAll('[data-resolve]').forEach(el => io.observe(el));

  // the line draws once it is on screen
  const lines = document.querySelectorAll('.chart .line');
  const lo = new IntersectionObserver(entries => {{
    for (const en of entries) if (en.isIntersecting) {{ en.target.classList.add('draw'); lo.unobserve(en.target); }}
  }}, {{ threshold: .4 }});
  lines.forEach(l => lo.observe(l));

  // scene parallax: zero when the band is centred in the viewport, within the image's 6-8% overscan
  const bg = document.querySelector('.scene img.bg');
  if (!reduced && bg) {{
    let ticking = false;
    const band = bg.closest('.scene');
    const move = () => {{
      const r = band.getBoundingClientRect();
      const off = (innerHeight / 2 - (r.top + r.height / 2)) * 0.06;
      const max = r.height * 0.05;
      bg.style.transform = `translate3d(0, ${{Math.max(-max, Math.min(max, off))}}px, 0)`;
      ticking = false;
    }};
    addEventListener('scroll', () => {{
      if (ticking) return;
      ticking = true;
      requestAnimationFrame(move);
    }}, {{ passive: true }});
    move();
  }}

  // crawl: start only when on screen, so the first lines are readable on load
  const crawl = document.getElementById('crawl');
  const toggle = document.querySelector('.crawl-toggle');
  const crawlInner = crawl.querySelector('.crawl-inner');
  // Start the first line inside the visible box (not below it), roll until the last line has left,
  // and keep the reading speed constant whatever the text length or screen size.
  function sizeCrawl() {{
    const box = crawl.clientHeight, text = crawlInner.offsetHeight;
    const start = box * 0.42, end = -text;
    const speed = text * 1.34 / 34.5;  // px per second, same pace as before
    crawl.style.setProperty('--crawl-start', start + 'px');
    crawl.style.setProperty('--crawl-end', end + 'px');
    crawl.style.setProperty('--crawl-dur', ((start - end) / speed / 0.96).toFixed(1) + 's');
  }}
  sizeCrawl();
  document.fonts.ready.then(sizeCrawl);
  addEventListener('resize', sizeCrawl);
  const startCrawl = () => crawl.classList.add('running');
  if (!reduced) {{
    const co = new IntersectionObserver(entries => {{
      for (const en of entries) if (en.isIntersecting) {{ startCrawl(); co.unobserve(crawl); }}
    }}, {{ threshold: .35 }});
    co.observe(crawl);
  }}
  toggle.addEventListener('click', () => {{
    if (!crawl.classList.contains('running')) startCrawl();
    const paused = crawl.classList.toggle('paused');
    toggle.setAttribute('aria-pressed', String(paused));
    toggle.textContent = paused ? 'Play' : 'Pause';
  }});

  // question scanner
  const range = document.getElementById('q-range');
  const out = {{
    cat: document.getElementById('q-cat'), rank: document.getElementById('q-rank'), text: document.getElementById('q-text'),
    sim: document.getElementById('q-sim'), scale: document.getElementById('q-scale'), distinct: document.getElementById('q-distinct'),
    slots: document.querySelectorAll('.q-slots .slot')
  }};
  function show(i) {{
    const q = Q[i];
    out.cat.textContent = q.c.charAt(0).toUpperCase() + q.c.slice(1);
    out.rank.textContent = `${{i + 1}} of ${{Q.length}}`;
    out.text.textContent = `“${{q.q}}”`;
    out.sim.textContent = q.s.toFixed(2);
    out.scale.style.setProperty('--v', q.s);
    out.distinct.textContent = q.v.toFixed(2);
    out.slots.forEach((s, k) => s.style.setProperty('--f', Math.max(0, Math.min(1, q.v - k))));
    range.setAttribute('aria-valuetext', `${{q.q}}: similarity ${{q.s.toFixed(2)}}, ${{q.v.toFixed(2)}} of 5 distinct`);
  }}
  range.addEventListener('input', () => show(+range.value));
  document.querySelectorAll('[data-jump]').forEach(b => b.addEventListener('click', () => {{ range.value = b.dataset.jump; show(+range.value); }}));
  show(+range.value);
}})();
</script>
</body>
</html>
"""


MAIN_OUT = TRACKER / "index.html"
MAIN_URL = "https://biddy1618.github.io/ai-homogenization/tracker/"


def as_main_page(page):
    """The same page served from tracker/: assets resolve into this folder, the dashboard is a sibling."""
    base = "designs/concordance/"
    for attr in ('href="', 'src="', 'srcset="', 'url("'):
        page = page.replace(attr + "assets/", attr + base + "assets/").replace(attr + "fonts/", attr + base + "fonts/")
    return page.replace(DASHBOARD_URL, "dashboard/").replace(PAGE_URL, MAIN_URL)


if __name__ == "__main__":
    page = render(load())
    OUT.write_text(page, encoding="utf-8")
    MAIN_OUT.write_text(as_main_page(page), encoding="utf-8")
    print(f"wrote {OUT.relative_to(TRACKER.parent)} and {MAIN_OUT.relative_to(TRACKER.parent)}")
