"""The main figure: the comparison and the pipeline around it, drawn as an SVG that Inkscape exports to PDF.

  python -m tsad.paper.overview

Writes paper/figures/fig_overview.svg (opens in Inkscape) and fig_overview.pdf (text converted to paths), and a
300 dpi preview in results/previews/. This script is the source: the build overwrites the SVG.

Units are points and the canvas is the true width on the page (486 pt = 6.75 in), so a font size here is the size
in print. The middle panel plots the model's outputs from results/analysis/examples.json; the series of the outer
panels are schematic and carry no measured value.
"""
import shutil
import subprocess
import sys

import numpy as np

from .style import PAPER, PREVIEWS, load

NAME = "fig_overview"
W, H = 486, 160

INK, MUTED, FRAME, PANEL = "#1F2937", "#6B7280", "#C9D3DE", "#F6F8FB"
BLUE, BLUE_BG, RED, REF, PREFIX_BG = "#2B6CB0", "#E8F0FA", "#B5473A", "#8C95A3", "#E9EDF2"
FONT = "TeX Gyre Termes, Nimbus Roman, Times New Roman, serif"
out = []


def add(s):
    out.append(s)


# ---- primitives ------------------------------------------------------------------------------------------------
def text(x, y, s, size=6.2, fill=INK, weight="normal", anchor="start", style="normal", rotate=None):
    t = f' transform="rotate({rotate} {x} {y})"' if rotate else ""
    add(f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" font-style="{style}" '
        f'text-anchor="{anchor}"{t}>{s}</text>')


def rect(x, y, w, h, fill="none", stroke="none", sw=0.5, rx=0, dash=None, opacity=1):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" '
        f'stroke-width="{sw}" opacity="{opacity}"{d}/>')


def path(d, stroke=INK, sw=0.6, fill="none", dash=None, marker=None, opacity=1):
    extra = (f' stroke-dasharray="{dash}"' if dash else "") + (f' marker-end="url(#{marker})"' if marker else "")
    add(f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" '
        f'stroke-linecap="round" opacity="{opacity}"{extra}/>')


def points(values, x, y, w, h, lo, hi):
    """Polyline coordinates of `values` spread over the box (x, y, w, h), with lo at the bottom and hi at the top."""
    v = np.asarray(values, dtype=float)
    xs = x + np.arange(len(v)) * w / (len(v) - 1)
    ys = y + h - (v - lo) / (hi - lo) * h
    return list(zip(xs, ys))


def line(pts, stroke=INK, sw=0.5):
    path("M" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts), stroke, sw)


def area(pts, base, fill=BLUE, opacity=0.25):
    d = f"M{pts[0][0]:.2f},{base} L" + " L".join(f"{a:.2f},{b:.2f}" for a, b in pts) + f" L{pts[-1][0]:.2f},{base} Z"
    add(f'<path d="{d}" fill="{fill}" opacity="{opacity}"/>')


# ---- icons, each in a 10 x 10 box at (x, y) --------------------------------------------------------------------
def icon_wave(x, y, c=INK):
    """A time series."""
    path(f"M{x + 0.6},{y + 6} L{x + 2.4},{y + 3.2} L{x + 4},{y + 7.4} L{x + 5.6},{y + 1.4} L{x + 7.2},{y + 8.2} "
         f"L{x + 8.4},{y + 4.6} L{x + 9.6},{y + 5.6}", c, 0.8)


def icon_gear(x, y, c=INK):
    """The model."""
    for k in range(8):
        add(f'<rect x="{x + 4.3}" y="{y + 0.6}" width="1.4" height="2.2" fill="{c}" transform="rotate({45 * k} {x + 5} {y + 5})"/>')
    add(f'<circle cx="{x + 5}" cy="{y + 5}" r="2.9" fill="white" stroke="{c}" stroke-width="1.1"/>')
    add(f'<circle cx="{x + 5}" cy="{y + 5}" r="1" fill="{c}"/>')


def icon_bars(x, y, c=INK):
    """A score."""
    for i, h in enumerate((2.5, 3.5, 8, 6, 3)):
        rect(x + 0.6 + i * 1.85, y + 9.3 - h, 1.25, h, fill=c)


def icon_stack(x, y, c=INK):
    """Several references."""
    for d in (0, 2.4, 4.8):
        rect(x + 0.8 + d * 0.5, y + 0.8 + d, 6.2, 3.6, fill="white", stroke=c, sw=0.65, rx=0.7)


def icon_level(x, y, c=INK):
    """Calibration: a level subtracted."""
    path(f"M{x + 0.8},{y + 6.2} H{x + 9.2}", c, 0.6, dash="1.4 1")
    path(f"M{x + 0.8},{y + 8.4} L{x + 3},{y + 7.4} L{x + 4.6},{y + 8} L{x + 6},{y + 1.6} L{x + 7.4},{y + 7.6} L{x + 9.2},{y + 8.2}", c, 0.8)


def panel(x, w, title, icon):
    rect(x, 13, w, H - 14, fill=PANEL, stroke=FRAME, sw=0.5, rx=3)
    icon(x + 1, 1.2)
    text(x + 13.5, 9.2, title, 7.2, weight="bold")


def card(x, y, w, h, icon, lines):
    rect(x, y, w, h, fill="white", stroke=FRAME, sw=0.6, rx=2.5)
    icon(x + 4, y + h / 2 - 5)
    base = y + h / 2 + (2.1 if len(lines) == 1 else -1.4)
    for i, s in enumerate(lines):
        text(x + 18, base + 7 * i, s, 6.2)


def begin():
    add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}pt" height="{H}pt" viewBox="0 0 {W} {H}" font-family="{FONT}">')
    add("<defs>" + "".join(
        f'<marker id="a{n}" markerWidth="5" markerHeight="5" refX="4.2" refY="2.5" orient="auto">'
        f'<path d="M0.4,0.6 L4.4,2.5 L0.4,4.4 Z" fill="{c}"/></marker>' for n, c in (("k", MUTED), ("b", BLUE))) + "</defs>")


def export():
    if shutil.which("inkscape") is None:
        sys.exit("Inkscape is not installed (apt install inkscape)")
    add("</svg>")
    figures = PAPER / "figures"
    PREVIEWS.mkdir(parents=True, exist_ok=True)
    svg = figures / f"{NAME}.svg"
    svg.write_text("\n".join(out) + "\n")
    for args in (["--export-type=pdf", "--export-text-to-path", f"--export-filename={figures / (NAME + '.pdf')}"],
                 ["--export-type=png", "--export-dpi=300", "--export-background=white",
                  f"--export-filename={PREVIEWS / (NAME + '.png')}"]):
        subprocess.run(["inkscape", str(svg), *args], check=True, capture_output=True)
    print("wrote", svg, "and its PDF; preview:", PREVIEWS / f"{NAME}.png")


# ---- the schematic series of the outer panels --------------------------------------------------------------------
def schematic(n=640, prefix=0.34, span=(0.60, 0.80)):
    """A series with a slow and a fast component, a normal prefix, and one long change of amplitude."""
    rng = np.random.default_rng(3)
    t = np.arange(n)
    x = 0.55 * np.sin(2 * np.pi * t / n * 1.4 + 0.6) + 0.5 * np.sin(2 * np.pi * t / 21) + 0.09 * rng.standard_normal(n)
    a, b = int(span[0] * n), int(span[1] * n)
    x[a:b] += 0.75 + 0.75 * np.sin(2 * np.pi * t[a:b] / 21)
    return x, int(prefix * n), (a, b)


def block_mean(x, k):
    return np.repeat(x[: len(x) // k * k].reshape(-1, k).mean(1), k)


def main():
    ex = load("examples")
    an, no = ex["anomalous"]["shown"], ex["normal"]["shown"]
    series, n0, (a0, a1) = schematic()
    n = len(series)
    begin()

    # ---- panel 1: the series, its prefix, and windows at several resolutions ---------------------------------
    P1, P1W = 1, 121
    panel(P1, P1W, "A series at six resolutions", icon_wave)
    X, SW = P1 + 7, P1W - 14                                   # the time axis of the panel
    sx = lambda i: X + i / n * SW
    rect(X, 26, sx(n0) - X, 94, fill=PREFIX_BG, rx=1.5)
    text((X + sx(n0)) / 2, 22.5, "Normal prefix", 6.2, MUTED, anchor="middle")
    text((sx(n0) + X + SW) / 2, 22.5, "Data to score", 6.2, anchor="middle")
    lo, hi = series.min() - 0.15, series.max() + 0.15
    rows = [(1, "1&#215;", 9), (8, "8&#215;", 21), (32, "32&#215;", sx(n0) - X - 3)]   # block, label, window width
    for j, (k, label, ww) in enumerate(rows):
        y = 28 + j * 31
        v = series if k == 1 else block_mean(series, k)
        pts = points(v, X, y + 5, SW, 21, lo, hi)
        line(pts[: n0 + 1], REF, 0.5)
        line(pts[n0:], INK, 0.5)
        text(X + SW, y + 5.4, label, 5.8, MUTED, anchor="end")
        for f in ((0.2, 0.7) if ww < 12 else (0.5,)):      # reference windows in the prefix
            cx = X + f * (sx(n0) - X)
            rect(cx - ww / 2, y + 3.5, ww, 24, stroke=REF, sw=0.7, rx=1)
        qx = min(sx(a0) - ww * 0.35, X + SW - ww - 0.5)                               # the query window
        rect(qx, y + 3.5, ww, 24, stroke=BLUE, sw=1.0, rx=1)
    rect(X + 1, 127.5, 9, 7, stroke=REF, sw=0.7, rx=1)
    text(X + 13.5, 133.6, "16 reference windows", 6.2)
    rect(X + 1, 141.5, 9, 7, stroke=BLUE, sw=1.0, rx=1)
    text(X + 13.5, 147.6, "Query window", 6.2)

    # ---- panel 2: one comparison by the model, on three real pairs -------------------------------------------
    P2, P2W = 131, 228
    panel(P2, P2W, "One frozen model compares query with reference", icon_gear)
    TX, TW, MX, MW, SX = P2 + 6, 116, P2 + 130, 26, P2 + 164
    SWD = P2 + P2W - 6 - SX
    cases = [("(a) Normal query, its own reference", no["reference"], no["query"], no["p_own"], no["label"], "Low everywhere"),
             ("(b) Same query, unrelated reference", no["unrelated_reference"], no["query"], no["p_unrelated"], no["label"], "High everywhere"),
             ("(c) Query with an anomaly", an["reference"], an["query"], an["p_own"], an["label"], "High on the anomaly")]
    rect(MX, 29, MW, H - 37, fill=BLUE_BG, stroke=BLUE, sw=0.9, rx=3)
    icon_gear(MX + MW / 2 - 5, 34, BLUE)
    text(MX + MW / 2 - 1.2, 54, 'f<tspan font-size="5" dy="1.6" font-style="italic">&#952;</tspan>', 8, BLUE, "bold", "middle", "italic")
    text(MX + MW / 2 + 2.2, 104, "Trained on synthetic data", 6.2, BLUE, anchor="middle", rotate=-90)
    for j, (title, ref, query, prob, label, verdict) in enumerate(cases):
        y = 19 + j * 46
        by, bh = y + 10, 30
        text(TX, y + 6.6, title, 6.4, weight="bold")
        text(SX + SWD / 2, y + 6.6, verdict, 6.2, BLUE, "bold", "middle")
        rect(TX, by, TW, bh, fill="white", stroke=FRAME, sw=0.6, rx=2)
        rect(SX, by, SWD, bh, fill="white", stroke=FRAME, sw=0.6, rx=2)
        lab = np.flatnonzero(np.asarray(label) > 0)
        if len(lab):                                           # the labelled span, in the query and under the output
            L = len(label)
            for x0, w0 in ((TX + TW / 2, TW / 2), (SX, SWD)):
                rect(x0 + lab[0] / L * w0, by + 0.5, (lab[-1] + 1 - lab[0]) / L * w0 - 0.5, bh - 1, fill=RED, opacity=0.13)
        both = np.concatenate([ref, query])
        vlo, vhi = both.min(), both.max()
        pts = points(both, TX + 2, by + 8.5, TW - 4, bh - 11, vlo, vhi)
        line(pts[: len(ref)], REF, 0.45)
        line(pts[len(ref):], INK, 0.45)
        path(f"M{TX + TW / 2},{by + 1} V{by + bh - 1}", MUTED, 0.45, dash="1.3 1.3")
        text(TX + 3, by + 6.4, "Reference", 5.6, MUTED)
        text(TX + TW / 2 + 3, by + 6.4, "Query", 5.6, INK)
        pp = points(prob, SX + 1, by + 4, SWD - 2, bh - 7, 0, 1)
        area(pp, by + bh - 3)
        line(pp, BLUE, 1.0)
        path(f"M{TX + TW + 1},{by + bh / 2} H{MX - 1.2}", MUTED, 0.7, marker="ak")
        path(f"M{MX + MW + 1},{by + bh / 2} H{SX - 1.2}", BLUE, 1.0, marker="ab")
    path(f"M{P1 + P1W + 1.5},{H / 2 + 6} H{P2 - 1.5}", BLUE, 1.1, marker="ab")

    # ---- panel 3: from the probabilities of many windows to one score ----------------------------------------
    P3 = P2 + P2W + 10
    P3W = W - 1 - P3
    panel(P3, P3W, "One score for each point", icon_bars)
    CX, CW = P3 + 6, P3W - 12
    steps = [(icon_stack, ["Lowest of 16 references"]), (icon_level, ["Calibrated per channel"]),
             (icon_bars, ["Channels and resolutions", "combined"])]
    for j, (icon, lines) in enumerate(steps):
        y = 19 + j * 25
        card(CX, y, CW, 20, icon, lines)
        if j:
            path(f"M{CX + CW / 2},{y - 4.6} V{y - 1.2}", MUTED, 0.7, marker="ak")
    path(f"M{CX + CW / 2},{19 + 2 * 25 + 20.4} V{96.8}", MUTED, 0.7, marker="ak")
    OY = 98
    rect(CX, OY, CW, H - 6 - OY, fill="white", stroke=BLUE, sw=0.9, rx=2.5)
    ox = lambda i: CX + 2 + i / n * (CW - 4)
    rect(CX + 0.6, OY + 0.6, ox(n0) - CX - 0.6, H - 7.2 - OY, fill=PREFIX_BG, rx=2)
    rect(ox(a0), OY + 0.6, ox(a1) - ox(a0), H - 7.2 - OY, fill=RED, opacity=0.13)
    pts = points(series, CX + 2, OY + 4, CW - 4, 22, lo, hi)
    line(pts[: n0 + 1], REF, 0.45)
    line(pts[n0:], INK, 0.45)
    t = np.arange(n)
    score = 1 / (1 + np.exp(-(t - a0) / 5)) * 1 / (1 + np.exp((t - a1) / 5))      # schematic: zero in the prefix, high on the span
    score = np.where(t < n0, 0.0, 0.025 * (1 + np.sin(t / 9.0)) * (t >= n0) + 0.92 * score)
    sp = points(score, CX + 2, OY + 31, CW - 4, 20, 0, 1)
    area(sp, OY + 51)
    line(sp, BLUE, 1.0)
    text(ox(n0) + 3, OY + 37, "Score", 6.2, BLUE, "bold")
    path(f"M{P2 + P2W + 1.5},{H / 2 + 6} H{P3 - 1.5}", BLUE, 1.1, marker="ab")

    export()


if __name__ == "__main__":
    main()
