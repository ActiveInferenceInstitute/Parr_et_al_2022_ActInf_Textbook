"""Recompute the binary notes from Julia and draw the five opening plates."""

import argparse
import json
import subprocess
from tempfile import TemporaryDirectory
from pathlib import Path

import matplotlib as mpl
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure
from matplotlib.patches import Polygon, Rectangle
import numpy as np

from binary_plates import FIGURES, INDEX, NAMES, ROOT, VALUES, check, hashes, read_values, require

INK, RED, GREY, GRID, PALE = "#111111", "#AD1313", "#494949", "#D5D5D5", "#F5F5F5"
WHITE, LIGHT = "#FFFFFF", "#FF9191"


class Page:
    def __init__(self, key, title, dark=False):
        self.ink = WHITE if dark else INK
        self.accent = LIGHT if dark else RED
        self.figure = Figure(figsize=(7.0, 7.4), dpi=260, facecolor=INK if dark else WHITE)
        FigureCanvasAgg(self.figure)
        self.ax = self.figure.add_axes([0, 0, 1, 1], xlim=(0, 1), ylim=(0, 1))
        self.ax.set_axis_off()
        self.text(.045, .95, key, 11, self.accent, True)
        self.text(.955, .95, "BINARY INFERENCE", 10, self.ink, True, right=True)
        self.line(.905, self.accent)
        self.text(.045, .85, title, 21, self.ink, True)

    def text(self, x, y, value, size=12, color=None, bold=False, right=False):
        self.ax.text(x, y, value, fontsize=size, color=color or self.ink,
                     ha="right" if right else "left", va="center",
                     weight="bold" if bold else "normal")

    def line(self, y, color=GRID):
        self.ax.hlines(y, .045, .955, color=color, linewidth=1)

    def bar(self, x, y, width, height, color):
        self.ax.add_patch(Rectangle((x, y), width, height, color=color, linewidth=0))

    def save(self, output):
        self.figure.canvas.draw()
        for label in self.ax.texts:
            box = label.get_window_extent()
            require(self.figure.bbox.contains(*box.min) and self.figure.bbox.contains(*box.max),
                    f"Label falls outside the plate: {label.get_text()}")
        self.figure.savefig(output, metadata={"Software": None})


def cover(d):
    p = Page("ONE OBSERVED READING", "What does a single signal change?", True)
    p.text(.045, .757, "Two equally likely states produce the same reading at different rates.", 12)
    p.text(.045, .67, "PRIOR", 11, LIGHT, True)
    p.text(.955, .67, "POSTERIOR", 11, LIGHT, True, True)
    # Keep each endpoint proportional to the corresponding state probability.
    for bottom, top, end_bottom, end_top, color in (
        (.45, .61, .61 - .32 * d["posterior"], .61, LIGHT),
        (.12, .28, .12, .12 + .32 * (1 - d["posterior"]), GRID),
    ):
        p.ax.add_patch(Polygon([(.24, bottom), (.76, end_bottom), (.76, end_top), (.24, top)],
                               facecolor=color, edgecolor="none"))
    p.text(.045, .55, "State 1", 11, GRID)
    p.text(.045, .496, "50%", 18, WHITE, True)
    p.text(.955, .49, f"{d['posterior']:.0%}", 21, LIGHT, True, True)
    p.text(.045, .23, "State 2", 11, GRID)
    p.text(.045, .176, "50%", 18, WHITE, True)
    p.text(.955, .16, f"{1-d['posterior']:.0%}", 21, WHITE, True, True)
    p.text(.32, .34, "Likelihood ratio   3 : 1", 12, WHITE, True)
    p.line(.086, GREY)
    p.text(.045, .046, f"Evidence   {d['evidence']:.2f}", 12, WHITE, True)
    p.text(.955, .046, f"Minimum VFE   {d['F_150']:.4f} nats", 12, LIGHT, True, True)
    return p


def update(d):
    p = Page("01   /   JOINT PROBABILITY", "Which entries belong in the update?")
    p.text(.045, .772, "Each row splits one state’s prior mass between two possible readings.")
    for x, label in [(.045, "STATE"), (.282, "READING 1"), (.55, "READING 2"), (.776, "PRIOR")]:
        p.text(x, .688, label, 10.5, RED if x == .282 else GREY, True)
    for i, y in enumerate((.601, .472)):
        w = d[f"joint_{i+1}"]
        p.text(.045, y, f"State {i+1}", 13, INK, True)
        for x, value, c in ((.282, w, RED), (.55, .5-w, INK), (.776, .5, GREY)):
            p.text(x, y, f"{value:.3f}", 15, c, True)
            p.bar(x, y-.05, .34 * value, .011, c)
    p.line(.378)
    p.text(.045, .32, "Total", 13, INK, True)
    for x, val, color in ((.282, d["evidence"], RED), (.55, 1-d["evidence"], INK), (.776, 1, GREY)):
        p.text(x, .32, f"{val:.3f}", 15, color, True)
    p.text(.045, .209, "Condition on the first column", 15, RED, True)
    p.text(.045, .128, "State 1     0.375 / 0.500 = 0.75", 14, INK, True)
    p.text(.045, .061, "State 2     0.125 / 0.500 = 0.25", 14, GREY)
    return p


def minimum(d):
    p = Page("02   /   VARIATIONAL FREE ENERGY", "How far is the prior from optimal?")
    p.text(.045, .777, "The gap above the lowest point is the posterior KL divergence.")
    ax = p.figure.add_axes([.137, .36, .79, .343])
    ax.spines[["right", "top"]].set_visible(False)
    q = np.linspace(0, 1, 201)
    f = np.array([d[f"F_{i}"] for i in range(201)])
    ax.plot(q, f, color=INK, lw=2.5)
    ax.axhline(f[150], color=RED, ls="--", lw=1)
    ax.vlines(.5, f[150], f[100], color=RED, lw=3)
    ax.scatter([.5, .75], [f[100], f[150]], c=[INK, RED], s=52, zorder=4)
    ax.text(.5, f[100]+.16, "Prior", ha="center", fontsize=11)
    ax.text(.75, f[150]+.16, "Minimum", ha="center", color=RED, fontsize=11)
    ax.set(xlim=(0, 1), ylim=(.53, 2.2), xticks=np.linspace(0, 1, 5),
           ylabel="F  (nats)", xlabel="Candidate probability of state 1")
    p.line(.226)
    for x, name, value in ((.045, "AT PRIOR", f[100]), (.37, "MINIMUM", f[150]),
                           (.71, "REDUCTION", f[100]-f[150])):
        p.text(x, .172, name, 10.5, GREY, True)
        p.text(x, .098, f"{value:.5f}", 19, RED if x > .6 else INK, True)
    return p


def future(d):
    p = Page("03   /   FUTURE READINGS", "What would a new sensor reveal?")
    p.text(.045, .783, "Start again with a fair state and uniform preferences over readings.")
    p.text(.045, .692, "Predictive EFE", 15, INK, True)
    for y, key, label in ((.601, "blind", "Blind sensor"), (.514, "sense", "Informative sensor")):
        value = d[f"{key}_total"]
        p.text(.045, y, label, 12)
        p.bar(.39, y-.014, .51*value, .028, INK if key == "blind" else RED)
        p.text(.955, y, f"{value:.4f}", 13, INK, True, True)
    p.text(.045, .43, f"Difference   {d['blind_total']-d['sense_total']:.4f} nats of information gained",
           12, RED, True)
    p.line(.378)
    p.text(.045, .322, "Generalized free energy", 15, INK, True)
    p.text(.045, .252, "Future term only. State weights (0.75, 0.25) predict reading 1 with 0.625.")
    for x, label, key in ((.045, "STATE KL", "state_kl"), (.302, "RISK", "risk"),
                          (.522, "AMBIGUITY", "ambiguity"), (.801, "TOTAL", "total")):
        p.text(x, .16, label, 10.5, GREY, True)
        p.text(x, .089, f"{d['candidate_'+key]:.4f}", 15.5, RED if key == "total" else INK, True)
    return p


def support(d):
    p = Page("04   /   SUPPORT", "When is infinity the correct answer?")
    p.text(.045, .778, "The joint weights are for one reading. Write q for the mass on state 1.")
    for y, weights, candidate, value, explanation in (
        (.668, "(0.25, 0)", "1", f"{d['supported']:.4f}", "State 2 carries no candidate mass. Its contribution vanishes."),
        (.512, "(0.25, 0)", "0.5", "∞", "The candidate puts mass on an impossible state."),
        (.356, "(0, 0)", "any", "∞", "Zero evidence leaves the posterior undefined."),
        (.20, "(10⁻³²⁰, 0.25)", "1", f"{d['subnormal']:.4f}", "The first weight is tiny but positive in binary64 arithmetic."),
    ):
        p.line(y+.057)
        p.text(.045, y, weights, 15, INK, True)
        p.text(.435, y, f"q = {candidate}", 13)
        p.text(.955, y, f"F = {value}", 15, RED, True, True)
        p.text(.045, y-.06, explanation, 11.8, GREY)
    p.line(.087)
    p.text(.045, .042, "Compute the log difference before multiplying by the belief.", 12, INK, True)
    return p


def main(write):
    text = subprocess.check_output(
        ["julia", "--startup-file=no", str(ROOT / "scripts/paper_values.jl")], text=True)
    data = read_values(text)
    if not write:
        check()
    with TemporaryDirectory() as temp, mpl.rc_context({"font.family": "DejaVu Sans"}):
        for name, draw in zip(NAMES, (cover, update, minimum, future, support)):
            path = Path(temp) / (name + ".png")
            draw(data).save(path)
            target = FIGURES / path.name
            if write:
                target.write_bytes(path.read_bytes())
            else:
                require(path.read_bytes() == target.read_bytes(), f"Stale plate {name}")
            print(name)
    if write:
        VALUES.write_text(text)
        INDEX.write_text(json.dumps(hashes(), indent=2, sort_keys=True) + "\n")
    check()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="replace the five checked assets")
    main(parser.parse_args().write)
