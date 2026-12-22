#!/usr/bin/env python3
"""Four-layer perspective waterfall for the trapped-ion milestones.

Back to front, these hex colors are the layer identity:

    2017  #1B365D
    2020  #2E6B9E
    2023  #4A90E2
    2026  #87CEEB

Qubit counts and the five percent scores share one 0–100 axis.
A count of 53 is drawn at the same height as a score of 53%.
Only the standard library is used.

    python3 plot.py
    python3 plot.py --out waterfall.svg
"""

from __future__ import annotations

import argparse
import csv
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data.csv"

# Back plane first. Front plane last, so it paints on top.
LAYERS = (
    {"year": 2017, "hex": "#1B365D", "fill": 0.96},
    {"year": 2020, "hex": "#2E6B9E", "fill": 0.9},
    {"year": 2023, "hex": "#4A90E2", "fill": 0.84},
    {"year": 2026, "hex": "#87CEEB", "fill": 0.9},
)

W, H = 1376, 768
BG = "#0C1526"
GRID = "#314863"
INK = "#F7FBFF"
MUTED = "#9AADC4"
HALO = "#0C1526"

# 2017 plane. Newer years step up and to the left, matching the reference.
ORIGIN_X = 292
ORIGIN_Y = 640
CAT_GAP = 132
Y_SCALE = 4.35
STEP_X = -42
STEP_Y = -50


def project(category_index: int, value: float, layer_index: int) -> tuple[float, float]:
    x = ORIGIN_X + category_index * CAT_GAP + layer_index * STEP_X
    y = ORIGIN_Y - value * Y_SCALE + layer_index * STEP_Y
    return x, y


def load_rows(path: Path) -> tuple[list[str], dict[int, list[dict[str, object]]]]:
    by_year: dict[int, list[dict[str, object]]] = {}
    categories: list[str] = []
    with path.open(newline="", encoding="utf-8") as handle:
        for row in csv.DictReader(handle):
            year = int(row["year"])
            category = row["category"].strip()
            unit = row["unit"].strip()
            value = float(row["value"])
            if category not in categories:
                categories.append(category)
            by_year.setdefault(year, []).append(
                {"category": category, "unit": unit, "value": value}
            )
    if len(categories) < 2:
        raise SystemExit(f"{path} needs at least two categories.")
    return categories, by_year


def series_for(by_year: dict[int, list[dict[str, object]]], year: int, categories: list[str]) -> list[dict[str, object]]:
    rows = by_year.get(year)
    if not rows:
        raise SystemExit(f"Missing year {year} in data.csv.")
    found = {str(row["category"]): row for row in rows}
    ordered = []
    for category in categories:
        row = found.get(category)
        if row is None:
            raise SystemExit(f"Missing {year} value for {category}.")
        ordered.append(row)
    return ordered


def label_for(value: float, unit: str) -> str:
    number = int(value) if value == int(value) else value
    return f"{number}%" if unit == "percent" else str(number)


def text(
    x: float,
    y: float,
    body: str,
    *,
    size: float,
    fill: str,
    anchor: str = "middle",
    weight: int = 500,
    halo: bool = False,
) -> str:
    extra = ""
    if halo:
        extra = f' stroke="{HALO}" stroke-width="4" paint-order="stroke" stroke-linejoin="round"'
    return (
        f'<text x="{x:.1f}" y="{y:.1f}" text-anchor="{anchor}" fill="{fill}" '
        f'font-family="IBM Plex Sans, Segoe UI, Helvetica, Arial, sans-serif" '
        f'font-size="{size}" font-weight="{weight}"{extra}>{escape(body)}</text>'
    )


def render(categories: list[str], by_year: dict[int, list[dict[str, object]]]) -> str:
    parts: list[str] = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">',
        "<title>Research milestones waterfall, 2017 to 2026</title>",
        f'<rect width="{W}" height="{H}" fill="{BG}"/>',
    ]

    front = len(LAYERS) - 1
    axis_x = project(0, 0, front)[0] - 28

    grid: list[str] = []
    for tick in (0, 25, 50, 75, 100):
        x0, y0 = project(0, tick, 0)
        x1, _ = project(len(categories) - 1, tick, 0)
        grid.append(
            f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y0:.1f}" stroke="{GRID}" stroke-width="1"/>'
        )
        grid.append(text(axis_x, y0 + 5, f"{tick}%", size=15, fill=MUTED, anchor="end"))
    floor_y = project(0, 0, 0)[1]
    for index, category in enumerate(categories):
        x, top = project(index, 100, 0)
        grid.append(
            f'<line x1="{x:.1f}" y1="{top:.1f}" x2="{x:.1f}" y2="{floor_y:.1f}" stroke="{GRID}" stroke-width="1"/>'
        )
        label_x, label_y = project(index, 0, 0)
        grid.append(text(label_x, label_y + 34, category, size=16, fill=MUTED, weight=500))
    x0, y_top = project(0, 100, 0)
    x1, y_bot = project(len(categories) - 1, 0, 0)
    grid.append(
        f'<rect x="{x0:.1f}" y="{y_top:.1f}" width="{x1 - x0:.1f}" height="{y_bot - y_top:.1f}" '
        f'fill="none" stroke="{GRID}" stroke-width="1.4"/>'
    )
    parts.append(f'<g id="grid">{"".join(grid)}</g>')

    # Value labels are placed after the ribbons so a later (front) label can
    # move up when it would land on one already drawn.
    occupied: list[tuple[float, float, float, float]] = []

    def reserve(x: float, y: float, body: str) -> tuple[float, float]:
        width = max(28.0, len(body) * 8.4)
        height = 18.0
        for lift in (18, 36, 54, 0, 72):
            left = x - width / 2
            top = y - lift - height
            box = (left, top, left + width, top + height)
            hit = any(
                box[0] < other[2] and box[2] > other[0] and box[1] < other[3] and box[3] > other[1]
                for other in occupied
            )
            if not hit:
                occupied.append(box)
                return x, y - lift
        occupied.append((x - width / 2, y - height, x + width / 2, y))
        return x, y - 18

    shapes: list[str] = []
    labels: list[str] = []
    for layer_index, layer in enumerate(LAYERS):
        rows = series_for(by_year, int(layer["year"]), categories)
        points = [project(i, float(row["value"]), layer_index) for i, row in enumerate(rows)]
        floor = [project(i, 0, layer_index) for i in range(len(rows))]
        ridge = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
        area = (
            f"M {floor[0][0]:.1f},{floor[0][1]:.1f} "
            + " ".join(f"L {x:.1f},{y:.1f}" for x, y in points)
            + f" L {floor[-1][0]:.1f},{floor[-1][1]:.1f} Z"
        )
        hex_color = str(layer["hex"])
        shapes.append(f'<path d="{area}" fill="{hex_color}" fill-opacity="{layer["fill"]}"/>')
        shapes.append(
            f'<polyline points="{ridge}" fill="none" stroke="{INK}" stroke-width="2.6" '
            'stroke-linejoin="round" stroke-linecap="round"/>'
        )
        for (x, y), row in zip(points, rows):
            shapes.append(
                f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="{INK}" stroke="{hex_color}" stroke-width="2"/>'
            )
            body = label_for(float(row["value"]), str(row["unit"]))
            lx, ly = reserve(x, y, body)
            labels.append(text(lx, ly, body, size=15, fill=INK, weight=600, halo=True))
        last_x, last_y = points[-1]
        labels.append(
            text(last_x + 16, last_y + 5, str(layer["year"]), size=16, fill=INK, anchor="start", weight=600, halo=True)
        )
    parts.append(f'<g id="layers">{"".join(shapes)}</g>')
    parts.append(f'<g id="labels">{"".join(labels)}</g>')

    legend_x, legend_y = 1124, 36
    legend: list[str] = []
    for index, layer in enumerate(LAYERS):
        y = legend_y + index * 28
        legend.append(
            f'<rect x="{legend_x}" y="{y}" width="18" height="18" rx="2" fill="{layer["hex"]}"/>'
        )
        legend.append(
            text(
                legend_x + 28,
                y + 14,
                f'{layer["hex"]} - {layer["year"]}',
                size=15,
                fill=INK,
                anchor="start",
                weight=500,
            )
        )
    parts.append(f'<g id="legend">{"".join(legend)}</g>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser(description="Render the milestone waterfall SVG.")
    parser.add_argument("--out", type=Path, default=ROOT / "waterfall.svg")
    parser.add_argument("--data", type=Path, default=DATA)
    args = parser.parse_args()
    categories, by_year = load_rows(args.data)
    svg = render(categories, by_year)
    for layer in LAYERS:
        if layer["hex"] not in svg:
            raise SystemExit(f"Palette {layer['hex']} missing from the drawing.")
    args.out.write_text(svg, encoding="utf-8")
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
