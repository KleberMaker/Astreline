"""Reprice the archived work and V6 evidence under the same frozen assumptions.

Run from any directory with Python 3.10+. Only the Python standard library is needed.
"""
from pathlib import Path
import csv
import math
from xml.sax.saxutils import escape

DOCS = Path(__file__).resolve().parents[3] / "docs"
# Historical comparison only. USD per million regular, write, read and output tokens.
RATES = (8, 10, 0.40, 40)
FX = 1.0704
# Input/call, output/code unit, studies/review, reused fraction after first call
SCENARIOS = {
    "low": (6000, 1.2, 10, .85),
    "central": (12000, 1.7, 5, .75),
    "high": (24000, 2.5, 3, .45),
}
STAGES = ["V1", "Orbit", "V2", "V3", "V4", "V5"]
GROUPS = [
    ("C01–06", "Head and first braid", 1, 6),
    ("C07–10", "Facial volumes", 7, 10),
    ("C11–16", "Skin, hair and gaze", 11, 16),
    ("C17", "Body", 17, 17),
    ("C18–22", "Costume and jewelry", 18, 22),
    ("C23–24", "Rig and invocation", 23, 24),
]
FIELDS = ["regular_input", "cache_write", "cache_read", "output"]


def read(name):
    with (DOCS / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def estimate(row, scenario, basis="code_units"):
    size, multiplier, per_review, hit = SCENARIOS[scenario]
    output = round(int(row[basis]) * multiplier) + 500
    calls = math.ceil(output / 2000) + math.ceil(int(row["study_pngs"]) / per_review)
    writes = round(size * hit) if calls > 1 else 0
    reads = round(size * (calls - 1) * hit)
    return (size * calls - writes - reads, writes, reads, output)


def usd(tokens):
    return sum(t * price for t, price in zip(tokens, RATES)) / 1e6


def eur(tokens):
    return usd(tokens) / FX


def combine(rows):
    return tuple(map(sum, zip(*rows, strict=True)))


def accounting(evidence):
    legacy = read("api-budget.csv")
    budget = {}
    for key in STAGES:
        for scenario in SCENARIOS:
            budget[key, scenario] = combine([
                tuple(int(row[field]) for field in FIELDS) for row in legacy
                if row["stage"] == key and row["scenario"] == scenario and row["scope"] == "Production"
            ])
    for key, row in evidence.items():
        for scenario in SCENARIOS:
            budget[key, scenario] = estimate(row, scenario)
    return budget


def rows_for(budget, keys):
    return [combine([budget[key, scenario] for key in keys]) for scenario in SCENARIOS]


def grouping():
    return [(label, name, [f"C{i:02}" for i in range(low, high+1)])
            for label, name, low, high in GROUPS]


def totals_row(label, budget, keys):
    low, middle, high = rows_for(budget, keys)
    return (f"| {label} | {sum(middle):,} | {usd(middle):.2f} | €{eur(low):.2f} | "
            f"**€{eur(middle):.2f}** | €{eur(high):.2f} |")


def calculate():
    evidence = {row["stage"]: row for row in read("v6-cost-evidence.csv")}
    assert list(evidence) == [f"C{i:02}" for i in range(1, 25)] + ["HD", "4K"]
    budget = accounting(evidence)
    assert sum(rows_for(budget, STAGES)[1]) == 2549003
    with (DOCS / "v6-cost-scenarios.csv").open("w", newline="", encoding="utf-8") as file:
        out = csv.writer(file, lineterminator="\n")
        out.writerow(["scope", "stage", "scenario", "assumed_calls", *FIELDS, "total_tokens", "USD", "EUR"])
        for (key, scenario), tokens in budget.items():
            size = SCENARIOS[scenario][0]
            assert sum(tokens[:3]) % size == 0
            scope = "Legacy" if key in STAGES else ("V6" if key.startswith("C") else "V6 exports")
            out.writerow([scope, key, scenario, sum(tokens[:3]) // size, *tokens, sum(tokens),
                          f"{usd(tokens):.6f}", f"{eur(tokens):.6f}"])
    return evidence, budget


def chart(budget):
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="814" viewBox="0 0 1120 814" role="img" aria-labelledby="title desc">',
        '<title id="title">Astreline · simulated production API cost by stage</title>',
        '<desc id="desc">Central scenario in euros. Each bar starts at zero. The first block includes the orbit. V6 has 24 checkpoints. No billing data was recovered.</desc>',
        '<rect width="1120" height="814" fill="#121622"/>',
        '<g font-family="Arial, Helvetica, sans-serif" fill="#f1f3f9">'
    ]
    grey, gold, mint = "#b4c1d2", "#f5c984", "#78dcd2"

    def label(x, y, txt, size=20, color="#f1f3f9", weight=400, align="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" '
                   f'font-weight="{weight}" fill="{color}">{escape(txt)}</text>')

    def bar(x, y, w, h, color):
        out.append(f'<rect x="{x:.2f}" y="{y}" width="{w:.2f}" height="{h}" fill="{color}"/>')

    label(32, 45, "Astreline   /   Estimated API cost", 32, weight=700)
    label(32, 78, "Central scenario  ·  No billing records", 19, grey)
    for x, color, name in [(688, mint, "Input incl. cache"), (932, gold, "Output")]:
        bar(x, 32, 20, 15, color)
        label(x+30, 47, name, 19)
    for n in range(0, 11, 2):
        label(395+n*59, 88, f"€{n}", 17, grey, align="middle")

    def block(y, name, items):
        bar(0, y, 1120, 42, "#242c40")
        label(32, y+28, name, 21, weight=700)
        keys = [key for _, _, group in items for key in group]
        label(1086, y+28, f"€{eur(rows_for(budget, keys)[1]):.2f}", 22, gold, 700, "end")
        for t in range(0, 11, 2):
            bar(395+t*59, y+42, 1, 260, "#303848")
        for i, (tag, task, keys) in enumerate(items):
            yy = y+74+i*42
            tokens = rows_for(budget, keys)[1]
            total = eur(tokens)
            inp = eur(tokens[:3] + (0,))
            label(32, yy, tag, 19, grey, 700)
            label(141, yy, task)
            bar(395, yy-17, inp*59, 19, mint)
            bar(395+inp*59, yy-17, (total-inp)*59, 19, gold)
            label(1086, yy, f"€{total:.2f}", 21, weight=700, align="end")

    previous = ["Posed figure", "Moving camera", "Body and rig", "Head and ear", "Fitted costume", "Animated shot"]
    block(105, "Original build    /    V1 to V5 with orbit",
          [(key, job, [key]) for key, job in zip(STAGES, previous)])
    block(427, "V6 rebuild    /    24 checkpoints", grouping())
    label(32, 766, "The same rates apply to both builds. Work covered by each stage differs.", 18, grey)
    label(32, 792, "Exports, publishing and GPU time are excluded. Totals use unrounded values.", 18, grey)
    out.append("</g></svg>")
    path = DOCS / "images/v6/cost/api-comparison.svg"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(out) + "\n", encoding="utf-8", newline="\n")


def tables(evidence, budget):
    def group_rows(groups):
        return "\n".join([
            "| Stage | Central tokens | Central USD | Low | Central | High |",
            "| --- | ---: | ---: | ---: | ---: | ---: |",
            *(totals_row(name, budget, keys) for name, keys in groups),
        ])

    keys = list(evidence)
    prod = keys[:24]
    old = group_rows([(k, [k]) for k in STAGES] + [("**V1–5 with orbit**", STAGES)])
    new = group_rows([(f"{k} · {name}", part) for k, name, part in grouping()] + [
        ("**C01–24**", prod),
        ("Extra · 1080p video", ["HD"]),
        ("Extra · 4K still", ["4K"]),
        ("**V6 with exports**", keys),
    ])
    units = [
        "| Step | Work | Units | PNGs | Assumed calls | Central tokens | Low | Central | High |",
        "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |"
    ]
    for key, row in evidence.items():
        low, middle, high = rows_for(budget, [key])
        calls = sum(middle[:3]) // SCENARIOS["central"][0]
        units.append(f"| {key} | {row['work']} | {int(row['code_units']):,} | {row['study_pngs']} | "
                     f"{calls} | {sum(middle):,} | €{eur(low):.2f} | **€{eur(middle):.2f}** | €{eur(high):.2f} |")
    return [old, new, "\n".join(units)]


if __name__ == "__main__":
    evidence, budget = calculate()
    chart(budget)
    doc = DOCS / "V6-Costs.md"
    marker = "<!-- scenario-table -->"
    parts = doc.read_text(encoding="utf-8-sig").split(marker)
    assert len(parts) == 7
    parts[1::2] = ["\n\n" + t + "\n\n" for t in tables(evidence, budget)]
    doc.write_text(marker.join(parts), encoding="utf-8", newline="\n")
    for label, name, keys in grouping() + [("V6", "C01–24", list(evidence)[:24])]:
        alt = combine([estimate(evidence[k], "central", "first_seen_line_units") for k in keys])
        print(f"{label} {name} | all code {eur(rows_for(budget, keys)[1]):.2f} EUR | first occurrence {eur(alt):.2f} EUR")
