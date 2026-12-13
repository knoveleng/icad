"""Data and figures of the project page (docs/), from results/analysis/*.json and paper/figures/.

  python -m tsad.paper.site

Writes docs/assets/data.js (the model outputs the page and the video replay, and the plotted benchmark means) and
docs/assets/fig_*.svg (the paper's figures, text converted to paths). No value is typed here. Run it after
`python -m tsad.paper.figures`; it needs Inkscape and pdftocairo.
"""
import json
import subprocess

from .style import PAPER, PREVIEWS, ROOT, load

ASSETS = ROOT / "docs" / "assets"
FIGURES = ("fig_overview", "fig_teaser", "fig_ablation", "fig_join", "fig_fresh")


def _round(values, digits=3):
    return [round(float(v), digits) for v in values]


def data() -> dict:
    ex = load("examples")
    no, an = ex["normal"]["shown"], ex["anomalous"]["shown"]

    def case(shown):
        return {"query": _round(shown["query"]), "label": [int(v) for v in shown["label"]],
                "own": {"reference": _round(shown["reference"]), "p": _round(shown["p_own"])},
                "unrelated": {"reference": _round(shown["unrelated_reference"]), "p": _round(shown["p_unrelated"])}}

    teaser = json.loads((PREVIEWS / "fig_teaser.json").read_text())      # the values fig_teaser plots
    return {"examples": {"normal": case(no), "anomalous": case(an)},
            "normal_queries": {"n": len(ex["normal"]["samples"]), "mean_p_own": ex["normal"]["mean_p_own"],
                               "mean_p_unrelated": ex["normal"]["mean_p_unrelated"]},
            "tracks": teaser["a"], "separate_prefix": teaser["b"]}


def main():
    ASSETS.mkdir(parents=True, exist_ok=True)
    (ASSETS / "data.js").write_text("// written by python -m tsad.paper.site; do not edit\nwindow.ICAD = "
                                    + json.dumps(data(), separators=(",", ":")) + ";\n")
    for stem in FIGURES:
        pdf, svg = PAPER / "figures" / f"{stem}.pdf", ASSETS / f"{stem}.svg"
        subprocess.run(["pdftocairo", "-svg", str(pdf), str(svg)], check=True)
    subprocess.run(["inkscape", str(ASSETS / "fig_overview.svg"), "--export-type=png", "--export-width=1200",
                    "--export-background=white", f"--export-filename={ASSETS / 'og.png'}"], check=True, capture_output=True)
    print("wrote", ASSETS / "data.js", "and", len(FIGURES), "figures")


if __name__ == "__main__":
    main()
