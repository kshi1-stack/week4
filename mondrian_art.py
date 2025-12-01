"""
Mondrian-style generative artwork using loops and repetition.

This script generates an SVG composed of a rectilinear grid with thick
black lines and a handful of primary-colored rectangles, inspired by
De Stijl compositions. No external dependencies required.

Run:
  python3 mondrian_art.py               # writes mondrian.svg in the cwd
  python3 mondrian_art.py out.svg 42    # custom path and random seed
"""

from __future__ import annotations

import random
import sys
from typing import List, Tuple


SVG_HEADER = (
    "<?xml version=\"1.0\" encoding=\"UTF-8\" standalone=\"no\"?>\n"
)


def choose_color() -> str:
    """Return a Mondrian-like fill color.

    Majority of cells are white; a minority are red, blue, or yellow.
    """
    # Weighted choice: mostly white, few primary colors
    return random.choices(
        population=["#ffffff", "#e21c2a", "#0a61a8", "#f0d400"],
        weights=[70, 12, 10, 8],
        k=1,
    )[0]


def generate_guides(canvas_size: int, min_step: int, max_step: int) -> Tuple[List[int], List[int]]:
    """Create vertical and horizontal guide lines (grid) using repetition.
  
    The guides subdivide the canvas into rectangular cells. Steps are
    generated in a loop until the next step would exceed the canvas size.
    """
    x_guides: List[int] = [0]
    y_guides: List[int] = [0]

    # Build x guides
    position = 0
    while position < canvas_size:
        step = random.randint(min_step, max_step)
        position += step
        if position < canvas_size:
            x_guides.append(position)
    x_guides.append(canvas_size)

    # Build y guides
    position = 0
    while position < canvas_size:
        step = random.randint(min_step, max_step)
        position += step
        if position < canvas_size:
            y_guides.append(position)
    y_guides.append(canvas_size)

    # Ensure uniqueness and ordering
    x_guides = sorted(set(x_guides))
    y_guides = sorted(set(y_guides))
    return x_guides, y_guides


def rectangles_from_guides(x_guides: List[int], y_guides: List[int]) -> List[Tuple[int, int, int, int]]:
    """Convert guides into rectangle cells (x, y, w, h)."""
    rects: List[Tuple[int, int, int, int]] = []
    for yi in range(len(y_guides) - 1):
        for xi in range(len(x_guides) - 1):
            x = x_guides[xi]
            y = y_guides[yi]
            w = x_guides[xi + 1] - x
            h = y_guides[yi + 1] - y
            rects.append((x, y, w, h))
    return rects


def render_svg(
    canvas_size: int = 1024,
    line_width: int = 18,
    min_step: int = 120,
    max_step: int = 360,
) -> str:
    """Render the SVG string for the composition."""
    x_guides, y_guides = generate_guides(canvas_size, min_step, max_step)
    cells = rectangles_from_guides(x_guides, y_guides)

    # SVG setup
    parts: List[str] = [SVG_HEADER]
    parts.append(
        f"<svg xmlns=\"http://www.w3.org/2000/svg\" width=\"{canvas_size}\" height=\"{canvas_size}\" viewBox=\"0 0 {canvas_size} {canvas_size}\">\n"
    )

    # Background
    parts.append(f"  <rect x=\"0\" y=\"0\" width=\"{canvas_size}\" height=\"{canvas_size}\" fill=\"#ffffff\"/>\n")

    # Paint cells: use loops to iterate and fill with weighted colors
    for (x, y, w, h) in cells:
        fill = choose_color()
        parts.append(
            f"  <rect x=\"{x}\" y=\"{y}\" width=\"{w}\" height=\"{h}\" fill=\"{fill}\"/>\n"
        )

    # Draw thick grid lines on top to emulate painted bars
    stroke_color = "#111111"

    # Vertical lines
    for x in x_guides:
        parts.append(
            f"  <line x1=\"{x}\" y1=\"0\" x2=\"{x}\" y2=\"{canvas_size}\" stroke=\"{stroke_color}\" stroke-width=\"{line_width}\"/>\n"
        )

    # Horizontal lines
    for y in y_guides:
        parts.append(
            f"  <line x1=\"0\" y1=\"{y}\" x2=\"{canvas_size}\" y2=\"{y}\" stroke=\"{stroke_color}\" stroke-width=\"{line_width}\"/>\n"
        )

    parts.append("</svg>\n")
    return "".join(parts)


def main() -> None:
    output_path = "mondrian.svg"
    seed: int | None = None

    if len(sys.argv) >= 2:
        output_path = sys.argv[1]
    if len(sys.argv) >= 3:
        try:
            seed = int(sys.argv[2])
        except ValueError:
            seed = None

    if seed is not None:
        random.seed(seed)

    svg_content = render_svg()
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(svg_content)

    print(f"Wrote {output_path}")


if __name__ == "__main__":
    main()



