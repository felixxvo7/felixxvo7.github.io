"""Build every chart on the site and inline it into the HTML pages.

Usage: python charts/build.py
Charts are injected between <!--chart:NAME--> and <!--/chart:NAME--> markers.
"""
import io
import json
import re
from pathlib import Path

import matplotlib
matplotlib.use("svg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "charts" / "data"

FOREST, PINE, MOSS, SAGE = "#0E1F17", "#16352A", "#2F5A45", "#7FA88C"
BEIGE, CREAM, GOLD, LINE = "#E8E0CF", "#F4EFE3", "#C9A86A", "#27463A"
MONO = "'JetBrains Mono', monospace"
SANS = "'Instrument Sans', system-ui, sans-serif"
SERIF = "'Fraunces', serif"

plt.rcParams.update({
    "svg.fonttype": "none",
    "font.size": 10,
    "font.family": "DejaVu Sans Mono",
    "axes.facecolor": "none",
    "figure.facecolor": "none",
    "axes.edgecolor": LINE,
    "axes.labelcolor": SAGE,
    "xtick.color": SAGE,
    "ytick.color": SAGE,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": LINE,
    "grid.linewidth": 0.6,
    "text.color": BEIGE,
})


def fig_to_svg(fig, name):
    plt.rcParams["svg.hashsalt"] = name
    buf = io.StringIO()
    fig.savefig(buf, format="svg", transparent=True, bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)
    svg = buf.getvalue()
    svg = svg[svg.index("<svg"):]
    svg = re.sub(r'<metadata>.*?</metadata>', "", svg, flags=re.S)
    svg = re.sub(r'\s(width|height)="[^"]*pt"', "", svg, count=2)
    svg = re.sub(r"font-family:[^;\"]*", f"font-family:{MONO}", svg)
    svg = re.sub(r'font-family="[^"]*"', f'font-family="{MONO}"', svg)
    return svg.replace("<svg ", f'<svg role="img" aria-labelledby="{name}-t" ', 1)


def svg_wrap(name, w, h, body):
    return (f'<svg role="img" aria-labelledby="{name}-t" viewBox="0 0 {w} {h}" '
            f'xmlns="http://www.w3.org/2000/svg">{body}</svg>')


def t(x, y, s, size=13, fill=BEIGE, fam=SANS, anchor="start", weight=400):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{fill}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{s}</text>')


def box(x, y, w, h, fill=PINE, stroke=MOSS, rx=6, dash=False):
    d = ' stroke-dasharray="4 4"' if dash else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}"{d}/>'


def arrow(x1, y1, x2, y2, color=MOSS, width=1.4):
    return (f'<path d="M{x1},{y1} C{(x1 + x2) / 2},{y1} {(x1 + x2) / 2},{y2} {x2},{y2}" '
            f'fill="none" stroke="{color}" stroke-width="{width}"/>'
            f'<circle cx="{x2}" cy="{y2}" r="2.6" fill="{color}"/>')


# ---------- VietHope ----------

def vh_flow():
    sources = ["Google Sheets", "Mailchimp exports", "Paper forms", "Staff inboxes"]
    outs = ["Salesforce Nonprofit Cloud", "Looker dashboards", "Stripe, Brevo, Mailchimp", "Google Ads and GA"]
    b = [t(20, 22, "BEFORE: 10+ SYSTEMS", 11, SAGE, MONO)]
    for i, s in enumerate(sources):
        y = 50 + i * 52
        b += [box(20, y, 170, 34, dash=True), t(34, y + 22, s, 13, BEIGE)]
        b.append(arrow(190, y + 17, 300, 150, SAGE, 1))
    b += [box(300, 100, 190, 100, fill=MOSS, stroke=GOLD),
          t(395, 136, "One source of truth", 15, CREAM, SERIF, "middle", 600),
          t(395, 158, "Azure PostgreSQL", 12, BEIGE, MONO, "middle"),
          t(395, 176, "Data Factory ETL, dedupe", 12, BEIGE, MONO, "middle"),
          t(395, 220, "10,000+ records", 13, GOLD, MONO, "middle")]
    b.append(t(600, 22, "AFTER: SYNCED OUT", 11, SAGE, MONO))
    for i, s in enumerate(outs):
        y = 52 + i * 52
        b.append(arrow(490, 150, 600, y + 17, GOLD, 1.2))
        b += [box(600, y, 200, 34), t(614, y + 22, s, 13, BEIGE)]
    b.append(f'<title id="vh-flow-t">Ten plus scattered systems consolidated into one Azure PostgreSQL source of truth of 10,000+ records, synced to Salesforce, Looker, Stripe, Brevo, Mailchimp and Google Ads.</title>')
    return svg_wrap("vh-flow", 820, 280, "".join(b))


def vh_timeline():
    b = [f'<line x1="40" y1="70" x2="780" y2="70" stroke="{LINE}" stroke-width="2"/>']
    phases = [
        (40, 600, "Data Analytics Engineer", "Jul 2025 to Nov 2026",
         ["Designed the in-house CRM, idempotent contact sync", "Data warehouse and ETL across 10+ systems",
          "Looker dashboards for program leadership", "CRM behind READY's $1M program"]),
        (600, 780, "Data Systems and Analytics Manager", "Nov 2026 to now",
         ["Lead a 5-person data team", "Project lead, 10-person US and VN team",
          "Salesforce Nonprofit Cloud migration", "Google Ads fundraising, $150K+ / yr"]),
    ]
    for i, (x1, x2, role, when, items) in enumerate(phases):
        col = MOSS if i == 0 else GOLD
        b.append(f'<line x1="{x1}" y1="70" x2="{x2}" y2="70" stroke="{col}" stroke-width="6" stroke-linecap="round"/>')
        b.append(f'<circle cx="{x1}" cy="70" r="7" fill="{FOREST}" stroke="{col}" stroke-width="2"/>')
        x, a = (x1, "start") if i == 0 else (780, "end")
        b.append(t(x, 46, when.upper(), 11, SAGE, MONO, a))
        b.append(t(x, 30, role, 15, CREAM, SERIF, a, 600))
    b.append(t(600, 100, "PROMOTED", 11, GOLD, MONO))
    for i, (x1, _, _, _, items) in enumerate(phases):
        x = 40 if i == 0 else 430
        b.append(t(x, 128, "OWNED" if i == 0 else "NOW LEADING", 11, SAGE, MONO))
        for j, s in enumerate(items):
            b.append(f'<circle cx="{x + 4}" cy="{150 + j * 24}" r="2.5" fill="{MOSS if i == 0 else GOLD}"/>')
            b.append(t(x + 16, 154 + j * 24, s, 13, BEIGE))
    b.append('<title id="vh-time-t">Promotion from Data Analytics Engineer (July 2025 to November 2026) to Data Systems and Analytics Manager (November 2026 to now).</title>')
    return svg_wrap("vh-time", 820, 250, "".join(b))


# ---------- Sanofi ----------

def sanofi_speed(mini=False):
    fig, ax = plt.subplots(figsize=(3.2, 1.3) if mini else (7.6, 2.2))
    labels = ["Manual Excel build", "Python + VBA pipeline"]
    secs = [86400 * 1.5, 30]
    ax.barh(labels, secs, color=[MOSS, GOLD], height=0.5,
            xerr=[[43200, 0], [43200, 0]], error_kw={"ecolor": SAGE, "capsize": 4, "lw": 1})
    ax.set_xscale("log")
    ax.invert_yaxis()
    ax.set_xlim(10, 4e5)
    ax.set_xticks([30, 3600, 86400], ["30 s", "1 hr", "1 day"])
    ax.minorticks_off()
    ax.grid(axis="y", visible=False)
    for y, s in zip([0, 1], ["1 to 2 days", "30 seconds"]):
        ax.text(secs[y] * (0.5 if y == 0 else 1.4), y, s, va="center",
                ha="right" if y == 0 else "left", color=FOREST if y == 0 else GOLD, fontsize=9 if mini else 11)
    if mini:
        ax.set_yticks([])
        ax.tick_params(labelsize=7)
    svg = fig_to_svg(fig, "sn-speed" + ("-m" if mini else ""))
    title = "Reporting build time cut from 1 to 2 days to 30 seconds, log scale."
    return svg.replace("</svg>", f'<title id="sn-speed{"-m" if mini else ""}-t">{title}</title></svg>')


def sanofi_grain():
    b = [t(20, 22, "FORECAST GRAIN", 11, SAGE, MONO)]
    dims = [("5 diabetes SKUs", "by product"), ("By channel", "sell-in and sell-out"),
            ("By region", "SEA and India"), ("Monthly, quarterly", "the planning cadence")]
    for i, (a, s) in enumerate(dims):
        y = 38 + i * 50
        b += [box(20, y, 190, 40), t(34, y + 18, a, 13, CREAM), t(34, y + 33, s, 11, SAGE, MONO)]
        b.append(arrow(210, y + 20, 320, 130, SAGE, 1))
    b += [box(320, 88, 180, 84, fill=MOSS, stroke=GOLD),
          t(410, 120, "Hybrid model", 15, CREAM, SERIF, "middle", 600),
          t(410, 140, "time series + ML/DL", 11, BEIGE, MONO, "middle"),
          t(410, 158, "0.1% vs budget", 12, GOLD, MONO, "middle")]
    outs = [("Supply chain", "what to import, where"), ("Commercial", "trend behind marketing spend"),
            ("Finance and MCO", "2026 budget and sales plan")]
    for i, (a, s) in enumerate(outs):
        y = 50 + i * 62
        b.append(arrow(500, 130, 610, y + 20, GOLD, 1.2))
        b += [box(610, y, 200, 42), t(624, y + 19, a, 13, CREAM), t(624, y + 34, s, 11, SAGE, MONO)]
    b.append('<title id="sn-grain-t">Forecast built by SKU, channel, region and month, feeding supply chain, commercial and finance planning.</title>')
    return svg_wrap("sn-grain", 830, 250, "".join(b))


# ---------- Atlas Go ----------

def atlas_realloc():
    b = [box(20, 60, 200, 70, dash=True, stroke=SAGE),
         t(120, 90, "Multi-reminder engine", 14, BEIGE, SANS, "middle", 600),
         t(120, 110, "planned next phase", 11, SAGE, MONO, "middle"),
         f'<line x1="40" y1="70" x2="200" y2="120" stroke="{GOLD}" stroke-width="1.6"/>',
         f'<line x1="200" y1="70" x2="40" y2="120" stroke="{GOLD}" stroke-width="1.6"/>',
         box(290, 52, 210, 86, fill=MOSS, stroke=GOLD),
         t(395, 84, "300+ student surveys", 15, CREAM, SERIF, "middle", 600),
         t(395, 104, "standing and workload", 11, BEIGE, MONO, "middle"),
         t(395, 120, "ranked above reminders", 11, BEIGE, MONO, "middle"),
         arrow(220, 95, 290, 95, SAGE)]
    for i, (a, s) in enumerate([("GPA projection", "does this assignment matter?"),
                                ("Workload heat map", "which week collides?")]):
        y = 30 + i * 80
        b.append(arrow(500, 95, 580, y + 25, GOLD, 1.4))
        b += [box(580, y, 220, 50), t(596, y + 22, a, 14, CREAM, SANS, weight=600), t(596, y + 39, s, 11, SAGE, MONO)]
    b.append(t(20, 175, "CAPACITY MOVED, NOT LOST. REMINDERS KEPT AS A POSSIBLE FAST FOLLOW.", 11, SAGE, MONO))
    b.append('<title id="ag-realloc-t">Survey of 300+ students led to cutting the planned reminder engine and moving that capacity into GPA projection and a workload heat map.</title>')
    return svg_wrap("ag-realloc", 820, 190, "".join(b))


def atlas_guard():
    b = [box(20, 70, 140, 50), t(90, 100, "Student question", 13, CREAM, SANS, "middle"),
         arrow(160, 95, 200, 95),
         box(200, 62, 170, 66, fill=MOSS, stroke=GOLD),
         t(285, 90, "Per-institution", 13, CREAM, SANS, "middle", 600),
         t(285, 108, "knowledge base (RAG)", 11, BEIGE, MONO, "middle"),
         arrow(370, 95, 410, 95),
         f'<polygon points="480,55 550,95 480,135 410,95" fill="{PINE}" stroke="{GOLD}"/>',
         t(480, 92, "Confident?", 12, CREAM, SANS, "middle"),
         t(480, 107, "keyword rules", 10, SAGE, MONO, "middle"),
         arrow(550, 95, 610, 45, GOLD), arrow(550, 95, 610, 145, SAGE),
         box(610, 22, 200, 46), t(624, 42, "Answer with citation", 13, CREAM), t(624, 58, "100% cited or disclaimed", 10, GOLD, MONO),
         box(610, 122, 200, 46, dash=True, stroke=SAGE), t(624, 142, "Escalate to a human", 13, CREAM), t(624, 158, "target under 20%", 10, SAGE, MONO),
         t(20, 200, "READ-ONLY, LOCKED TO THREE JOBS. EVERY AI FEATURE HAS A NON-AI FALLBACK.", 11, SAGE, MONO),
         '<title id="ag-guard-t">Questions are answered from a per-institution knowledge base; confident answers carry a citation, others escalate to a human.</title>']
    return svg_wrap("ag-guard", 820, 215, "".join(b))


# ---------- Research ----------

SERO_LABELS = {
    "cbs_mayjul_on": "CBS May to Jul, ON", "cbs_mayjul_bc": "CBS May to Jul, BC",
    "cbs_mayjul_ab": "CBS May to Jul, AB", "cbs_mayjul_prairies": "CBS May to Jul, Prairies",
    "cbs_mayjul_atlantic": "CBS May to Jul, Atlantic", "cbs_oct": "CBS Oct, national",
    "cbs_nov": "CBS Nov, national", "hq_montreal": "Héma-Québec, Montréal", "hq_laval": "Héma-Québec, Laval",
    "hq_lanaudiere": "Héma-Québec, Lanaudière", "hq_laurentides": "Héma-Québec, Laurentides",
    "hq_monteregie": "Héma-Québec, Montérégie", "hq_mauricie": "Héma-Québec, Mauricie",
    "hq_capitale_nationale": "Héma-Québec, Capitale-Nat.", "hq_rest_of_quebec": "Héma-Québec, rest of QC",
}


def research_serology():
    d = pd.read_csv(DATA / "serology_check.csv")
    fig, ax = plt.subplots(figsize=(7.6, 5.2))
    y = range(len(d))[::-1]
    ax.hlines(y, d.p_q5 * 100, d.p_q95 * 100, color=MOSS, lw=5, label="model 90% band")
    ax.scatter(d.p_q50 * 100, y, color=SAGE, s=18, zorder=3, label="model median")
    ax.scatter(d.observed * 100, y, color=GOLD, marker="D", s=30, zorder=4, label="observed serology")
    ax.set_yticks(list(y), [SERO_LABELS[k] for k in d.target_id])
    ax.set_xscale("log")
    ax.set_xticks([0.1, 1, 10, 50], ["0.1%", "1%", "10%", "50%"])
    ax.set_xlabel("share of population with antibodies")
    ax.grid(axis="y", visible=False)
    ax.legend(loc="lower left", bbox_to_anchor=(0, 1.0), ncol=3, frameon=False, labelcolor=BEIGE, fontsize=9)
    svg = fig_to_svg(fig, "rs-sero")
    return svg.replace("</svg>", '<title id="rs-sero-t">All 15 observed serology values fall inside the model 90% band.</title></svg>')


def research_fan(mini=False):
    b = pd.read_csv(DATA / "canada_infection_bands.csv", parse_dates=["week_start"])
    r = pd.read_csv(DATA / "canada_recorded.csv", parse_dates=["week_start"])
    r["weekly"] = r.recorded_cum.diff().clip(lower=1)
    fig, ax = plt.subplots(figsize=(3.2, 1.3) if mini else (7.6, 3.4))
    ax.fill_between(b.week_start, b.weekly_q5.clip(lower=1), b.weekly_q95, color=MOSS, alpha=0.55, lw=0, label="model 5 to 95%")
    ax.plot(b.week_start, b.weekly_q50.clip(lower=1), color=SAGE, lw=1.6, label="model median")
    ax.plot(r.week_start, r.weekly, color=GOLD, lw=1.8, label="recorded cases")
    ax.set_yscale("log")
    ax.set_ylim(1, 1e8)
    ax.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[3, 6, 9, 12]))
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%b %y"))
    if mini:
        ax.set_yticks([])
        ax.tick_params(labelsize=7)
        ax.grid(False)
    else:
        ax.set_ylabel("weekly infections, Canada")
        ax.legend(loc="upper left", frameon=False, labelcolor=BEIGE, fontsize=9)
    name = "rs-fan" + ("-m" if mini else "")
    svg = fig_to_svg(fig, name)
    return svg.replace("</svg>", f'<title id="{name}-t">Estimated true weekly infections in Canada, with uncertainty band, against recorded cases, January 2020 to March 2021.</title></svg>')


def research_floor():
    d = pd.read_csv(DATA / "floor_by_unit.csv").sort_values("share_draws_violating", ascending=False)
    top = d.head(12).iloc[::-1]
    fig, ax = plt.subplots(figsize=(7.6, 3.8))
    ax.barh(top.unit.str.replace(" / ", ", "), top.share_draws_violating * 100, color=GOLD, height=0.6)
    ax.axvline(d.share_draws_violating.median() * 100, color=SAGE, ls="--", lw=1)
    ax.text(d.share_draws_violating.median() * 100 + 1, 11.55, f"median, all {len(d)} units",
            color=SAGE, fontsize=9)
    ax.set_xlabel("% of draws breaking the recorded-case floor")
    ax.set_xlim(0, 70)
    ax.grid(axis="y", visible=False)
    svg = fig_to_svg(fig, "rs-floor")
    return svg.replace("</svg>", '<title id="rs-floor-t">The 12 health units where the model most often predicts fewer infections than were recorded.</title></svg>')


def research_pipeline():
    steps = [("Gravity prior", "population and distance"), ("GATv2 + GRU", "learns residual flows"),
             ("SEIR, 111 regions", "metapopulation spread"), ("Bayesian check", "1,000 Monte Carlo draws"),
             ("Validate", "serology, case curves")]
    b = []
    for i, (a, s) in enumerate(steps):
        x = 20 + i * 162
        hi = i in (1, 3)
        b += [box(x, 30, 140, 64, fill=MOSS if hi else PINE, stroke=GOLD if hi else MOSS),
              t(x + 70, 58, a, 13, CREAM, SANS, "middle", 600), t(x + 70, 78, s, 10, SAGE if not hi else BEIGE, MONO, "middle")]
        if i < 4:
            b.append(arrow(x + 140, 62, x + 162, 62, GOLD))
    b.append('<title id="rs-pipe-t">Pipeline: gravity prior, GATv2 and GRU residual learning, SEIR across 111 regions, Bayesian Monte Carlo check, validation.</title>')
    return svg_wrap("rs-pipe", 830, 120, "".join(b))


def mini_vh():
    b = []
    for i in range(5):
        y = 8 + i * 18
        b += [box(4, y, 60, 12, dash=True, rx=3), arrow(64, y + 6, 130, 52, SAGE, 0.8)]
    b += [box(130, 34, 80, 36, fill=MOSS, stroke=GOLD, rx=4), t(170, 57, "1 SSOT", 11, CREAM, MONO, "middle")]
    for i in range(3):
        y = 18 + i * 28
        b += [arrow(210, 52, 250, y + 6, GOLD, 0.8), box(250, y, 54, 12, rx=3)]
    b.append('<title id="vh-mini-t">Many sources into one source of truth.</title>')
    return svg_wrap("vh-mini", 310, 104, "".join(b))


def mini_ag():
    b = [box(4, 30, 80, 40, dash=True, stroke=SAGE, rx=4), t(44, 54, "reminders", 10, SAGE, MONO, "middle"),
         f'<line x1="10" y1="34" x2="78" y2="66" stroke="{GOLD}"/>', arrow(84, 50, 120, 50, SAGE, 0.8),
         box(120, 30, 70, 40, fill=MOSS, stroke=GOLD, rx=4), t(155, 54, "300+", 12, CREAM, MONO, "middle"),
         arrow(190, 50, 230, 22, GOLD, 0.8), arrow(190, 50, 230, 78, GOLD, 0.8),
         box(230, 12, 76, 20, rx=3), t(268, 26, "GPA", 10, BEIGE, MONO, "middle"),
         box(230, 68, 76, 20, rx=3), t(268, 82, "heat map", 10, BEIGE, MONO, "middle"),
         '<title id="ag-mini-t">Survey moved capacity from reminders to GPA projection and heat map.</title>']
    return svg_wrap("ag-mini", 310, 104, "".join(b))


CHARTS = {
    "vh-flow": vh_flow, "vh-time": vh_timeline, "vh-mini": mini_vh,
    "sn-speed": sanofi_speed, "sn-grain": sanofi_grain, "sn-mini": lambda: sanofi_speed(mini=True),
    "ag-realloc": atlas_realloc, "ag-guard": atlas_guard, "ag-mini": mini_ag,
    "rs-sero": research_serology, "rs-fan": research_fan, "rs-floor": research_floor,
    "rs-pipe": research_pipeline, "rs-mini": lambda: research_fan(mini=True),
}


def main():
    built = {k: f() for k, f in CHARTS.items()}
    summary = json.loads((DATA / "summary.json").read_text())
    assert summary["serology_targets_inside_90"] == 15
    pages = [ROOT / "index.html"] + sorted(ROOT.glob("*/index.html"))
    for p in pages:
        s = p.read_text(encoding="utf-8")
        for k, svg in built.items():
            s = re.sub(rf"(<!--chart:{k}-->).*?(<!--/chart:{k}-->)", lambda m: m.group(1) + svg + m.group(2), s, flags=re.S)
        p.write_text(s, encoding="utf-8", newline="")
    print("built", len(built), "charts into", len(pages), "pages")


if __name__ == "__main__":
    main()
