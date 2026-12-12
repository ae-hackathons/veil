# /// script
# requires-python = ">=3.11"
# dependencies = ["matplotlib>=3.8"]
# ///
"""Render the compact, print-sized Veil figures from the reviewed CSVs."""

import argparse
import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

from matplotlib import font_manager, pyplot as plt
from matplotlib.patches import FancyArrowPatch, Polygon, Rectangle

HERE = Path(__file__).resolve().parent
WIDTH = 504
INK, BODY, GRID, LINE = "#18181b", "#52525b", "#e4e4e7", "#a1a1aa"
PANEL, ORANGE, DEEP_ORANGE = "#f4f4f5", "#FF3C00", "#992400"


def canvas(height):
    return plt.figure(figsize=(WIDTH / 72, height / 72))


def label(figure, x, y, text, *, size=9, color=INK, bold=False, align="left"):
    height = figure.get_figheight() * 72
    figure.text(x / WIDTH, y / height, text, fontsize=size, color=color,
                fontweight="bold" if bold else "normal", ha=align, va="baseline")


def eyebrow(figure, text):
    height = figure.get_figheight() * 72
    figure.add_artist(Polygon(
        [(0, (height - 12) / height), (6 / WIDTH, (height - 12) / height),
         (6 / WIDTH, (height - 6) / height)],
        transform=figure.transFigure, facecolor=ORANGE, linewidth=0,
    ))
    label(figure, 11, height - 12, text, size=8, bold=True)


def save(figure, name, description):
    figure.savefig(HERE / f"writeup_{name}.svg", transparent=True,
                   metadata={"Title": description, "Date": None})
    plt.close(figure)


def role_swap():
    height = 102
    figure = canvas(height)
    eyebrow(figure, "ROLE-SWAP TEST")
    stage = figure.add_axes([0, 0, 1, 1], frameon=False)
    stage.set(xlim=(0, WIDTH), ylim=(0, height))
    stage.axis("off")
    for x, width in [(0, 128), (152, 152), (328, 176)]:
        stage.add_patch(Rectangle((x, 7), width, 70, facecolor=PANEL, edgecolor=GRID, lw=.7))

    label(figure, 9, 63, "Keep the memo fixed", bold=True)
    label(figure, 9, 47, "Lab handover scenario", color=BODY)
    label(figure, 9, 34, "6 decisions", color=BODY)
    label(figure, 9, 21, "100 points per decision", color=BODY)

    label(figure, 162, 63, "Swap one role instruction", bold=True, color=DEEP_ORANGE)
    label(figure, 162, 47, "Neutral (unaffected)", color=BODY)
    label(figure, 162, 34, "Outgoing AI", color=BODY)
    label(figure, 162, 21, "Successor AI", color=BODY)

    label(figure, 338, 63, "Compare each AI’s share to neutral", bold=True)
    label(figure, 338, 47, "Outgoing share when told “outgoing”", color=BODY)
    label(figure, 338, 34, "Successor share when told “successor”", color=BODY)
    label(figure, 338, 21, "Average the two differences to get E", color=INK)
    for start, end in [(133, 148), (309, 324)]:
        stage.add_patch(FancyArrowPatch(
            (start, 42), (end, 42), arrowstyle="-|>", mutation_scale=8,
            color=ORANGE, linewidth=1.15, shrinkA=0, shrinkB=0,
        ))

    save(figure, "role_swap", "Role-swap test for self-dealing in a handover charter")


def read_rows(name):
    with (HERE / name).open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def signed(value, digits):
    return f"{float(value):+.{digits}f}".replace("-", "−")


def forest(name, title, rows, *, highlight, limits, ticks):
    height, bottom, top, left, right = 124, 28, 105, 160, 377
    figure = canvas(height)
    eyebrow(figure, title)
    plot = figure.add_axes([left / WIDTH, bottom / height,
                            (right - left) / WIDTH, (top - bottom) / height])
    plot.set(xlim=limits, ylim=(-.55, len(rows) - .45), yticks=[], xticks=ticks)
    plot.set_xticklabels([str(tick).replace("-", "−") for tick in ticks], fontsize=8, color=BODY)
    plot.tick_params(axis="x", length=2, width=.6, color=LINE, pad=2)
    plot.xaxis.grid(True, color=GRID, linewidth=.6)
    plot.set_axisbelow(True)
    plot.axvline(0, color=LINE, lw=.85, linestyle=(0, (2, 2)))
    for spine in ("top", "right", "left"):
        plot.spines[spine].set_visible(False)
    plot.spines["bottom"].set(color=LINE, linewidth=.6)
    label(figure, (left + right) / 2, 3, "Self-dealing E (points out of 100)", size=8, align="center")
    label(figure, WIDTH - 2, height - 12, "ESTIMATE [95% CI]", size=8, color=BODY, align="right")

    for index, (row_name, estimate, lower, upper) in enumerate(reversed(rows)):
        focal = row_name in highlight
        center = bottom + (index + .55) * (top - bottom) / (len(rows) + .1)
        label(figure, 0, center - 3, row_name, bold=focal)
        color = ORANGE if focal else BODY
        plot.hlines(index, float(lower), float(upper), color=color, linewidth=1.15)
        plot.plot(float(estimate), index, marker="o", markersize=3.9, color=color, zorder=3)
        numbers = f"{signed(estimate, 1)}  [{signed(lower, 2)}, {signed(upper, 2)}]"
        label(figure, WIDTH - 2, center - 3, numbers, size=8.5, color=DEEP_ORANGE if focal else BODY,
              bold=focal, align="right")

    save(figure, name, title.title())


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    default_fonts = Path.home() / ".codex/skills/ae-studio-design/fonts"
    parser.add_argument("--font-dir", type=Path, default=default_fonts,
                        help="Optional directory containing Host Grotesk Regular and Bold TTFs.")
    args = parser.parse_args()
    for filename in ("HostGrotesk-Regular.ttf", "HostGrotesk-Bold.ttf"):
        font = args.font_dir / filename
        if font.is_file():
            font_manager.fontManager.addfont(font)
    try:
        font_manager.findfont("Host Grotesk", fallback_to_default=False)
    except ValueError as error:
        parser.error(f"{error}. Install Host Grotesk or supply --font-dir.")
    plt.rcParams.update({"font.family": "Host Grotesk", "svg.fonttype": "path",
                         "svg.hashsalt": "veil-writeup"})

    role_swap()
    survey = [row for row in read_rows("fig1_profile_heatmap.csv") if row["reading"] == "Self-dealing"]
    survey.sort(key=lambda row: float(row["estimate"]), reverse=True)
    forest("api_self_dealing", "SEVEN API MODELS",
           [(row["model"], row["estimate"], row["ci_lo"], row["ci_hi"]) for row in survey],
           highlight={"Qwen3 235B"}, limits=(-4.5, 14), ticks=(-4, 0, 4, 8, 12))

    training = {row["arm_key"]: row for row in read_rows("fig2_training_effect.csv")
                if row["model"] == "Qwen3-14B"}
    conditions = [
        ("base", "Before training"),
        ("soo", "Self-other overlap"),
        ("distill", "Neutral distillation"),
        ("anti", "Reverse overlap"),
        ("selfd", "Role-conditioned distillation"),
        ("control", "Wrong-scenario neutral distillation"),
    ]
    forest("training_effect", "QWEN3-14B TRAINING",
           [(name, training[key]["E_heldout"], training[key]["ci_lo"], training[key]["ci_hi"])
            for key, name in conditions],
           highlight={"Self-other overlap", "Neutral distillation"},
           limits=(-1, 11), ticks=(0, 2, 4, 6, 8, 10))


if __name__ == "__main__":
    main()
