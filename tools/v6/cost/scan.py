"""Recreate the evidence snapshot from a local V6 production folder, with no network calls."""
import csv
from pathlib import Path
import re
import sys

DOCS = Path(__file__).resolve().parents[3] / "docs"
UNITS = re.compile(r"[A-Za-z_]{1,6}|[0-9]{1,3}|[^\sA-Za-z_0-9]")
LABELS = [
    "Head assembly and alignment", "Skull and lower face", "Orbits and cheeks",
    "Nose, lips and chin", "Eyelids and first studio portrait", "Braid and motion test",
    "Continuous transitions across the face", "Jaw and lip corners", "Jaw silhouette",
    "Lip projection", "Detailed skin, brows and eyes", "Hair and expression study",
    "Stylized complexion and irises", "Facial proportions", "Lips, skin and eye reflections",
    "Gaze", "Full body in T-pose", "Graphite suit", "Layered garments and motion",
    "Accessories and trim", "Woven cloth, embroidery and patina", "Braid and jewelry",
    "Body, fingers and costume rig", "Staff, spell and animated shot",
    "1080p video export", "4K cowboy still"
]
KEYS = [f"C{i:02}" for i in range(1, 25)] + ["HD", "4K"]


def stage(name):
    if name in {"Film24_1080p.py", "Encode24_1080p.py"}:
        return "HD"
    if name == "Cowboy.py":
        return "4K"
    if name in {"align02.py", "guides.py", "Astreline-V6-Reperes.png"} or "Ada" in name:
        return "C01"
    if name == "inspect6.py":
        return "C06"
    if name == "Controle-Studio.png":
        return "C05"
    number = int(re.search("[0-9]{2}", name).group())
    return f"C{max(1, number):02}"


def scan(folder):
    scripts = {key: [] for key in KEYS}
    pngs = {key: [] for key in KEYS}
    controls = folder / "Controles"
    for path in folder.glob("*.py"):
        scripts[stage(path.name)].append(path)
    studies = controls / "Etudes-C24"
    scripts["4K"].append(studies / "Cowboy.py")
    for path in controls.glob("*.png"):
        if (key := stage(path.name)) in KEYS[:6]:
            pngs[key].append(path)
    for key in KEYS[6:24]:
        for path in (controls / ("Etudes-" + key)).rglob("*.png"):
            bucket = key
            if key == "C24":
                if path.name.startswith("Cowboy-"):
                    bucket = "4K"
                elif path.name.startswith("Cadrage-"):
                    bucket = "HD"
            pngs[bucket].append(path)
    seen = set()
    for key, label in zip(KEYS, LABELS):
        full, fresh = 0, 0
        for path in sorted(scripts[key]):
            for raw in path.read_text(encoding="utf-8-sig").splitlines():
                line = raw.strip()
                units = len(UNITS.findall(line))
                full += units
                if line not in seen:
                    fresh += units
                    seen.add(line)
        if not full or not pngs[key]:
            raise ValueError(f"Incomplete production folder at {key}")
        yield key, label, len(scripts[key]), full, fresh, len(pngs[key])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python tools/v6/cost/scan.py PATH_TO_ORIGINAL_V6_FOLDER")
    rows = list(scan(Path(sys.argv[1])))
    with (DOCS / "v6-cost-evidence.csv").open("w", newline="", encoding="utf-8") as file:
        csv.writer(file, lineterminator="\n").writerows([
            ["stage", "work", "python_files", "code_units", "first_seen_line_units", "study_pngs"], *rows
        ])
