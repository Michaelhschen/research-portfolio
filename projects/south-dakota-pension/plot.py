"""Draw the four case estimates in portfolios.csv using Python's standard library."""
import csv
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parent
INK, GREY, TEAL = "#172D40", "#4F6474", "#007363"
LEFT, TOP, DX, DY = 98, 121, 119, 58
RIGHT, BOTTOM = LEFT + 7 * DX, TOP + 6 * DY


def make_chart():
    with (ROOT / "portfolios.csv").open(encoding="utf-8", newline="") as source:
        points = {int(r["portfolio"]): (float(r["volatility_pct"]),
                                       float(r["expected_return_pct"]))
                  for r in csv.DictReader(source)}
    if set(points) != {1, 2, 3, 4}:
        raise ValueError("Expected the four case portfolios")

    svg = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", width="980",
                     height="562", viewBox="0 0 980 562", role="img",
                     **{"aria-labelledby": "title description"})
    ET.SubElement(svg, "title", id="title").text = "South Dakota pension case estimates"
    ET.SubElement(svg, "desc", id="description").text = (
        "The proposed portfolio has the lowest estimated volatility. "
        "The portfolio with 5% Bitcoin has the highest expected return.")
    ET.SubElement(svg, "rect", width="980", height="562", fill="white")

    def label(x, y, content, size=18, color=GREY, anchor="start", bold=False):
        ET.SubElement(svg, "text", x=str(x), y=str(y), fill=color, **{
            "font-family": "Arial, Helvetica, sans-serif", "font-size": str(size),
            "font-weight": "bold" if bold else "normal", "text-anchor": anchor
        }).text = content

    def line(x1, y1, x2, y2):
        ET.SubElement(svg, "line", x1=str(x1), y1=str(y1), x2=str(x2),
                      y2=str(y2), stroke="#DBE4EA")

    label(37, 44, "Risk and return across four pension portfolios", 30, INK, bold=True)
    label(37, 74, "South Dakota Retirement System  /  Academic case estimates", 19)
    label(LEFT, TOP - 15, "Expected return", 17, INK, bold=True)
    for i in range(7):
        y = BOTTOM - DY * i
        line(LEFT, y, RIGHT, y)
        label(LEFT - 15, y + 6, f"{i + 7}%", anchor="end")
        x = LEFT + (i + 0.5) * DX
        line(x, TOP, x, BOTTOM)
        label(x, BOTTOM + 29, f"{i + 8}%", anchor="middle")
    label((LEFT + RIGHT) / 2, 537, "Volatility", 18, INK, "middle", True)

    # The axis scales are fixed for this case. Labels face into the plot.
    for key, name, side, color in [
        (1, "60/40 policy", 1, "#215A7D"),
        (2, "5% Bitcoin", -1, GREY),
        (3, "Mercer proposal", -1, GREY),
        (4, "My proposal", 1, TEAL),
    ]:
        risk, ret = points[key]
        x, y = round(LEFT + (risk - 7.5) * DX, 2), round(BOTTOM - (ret - 7) * DY, 2)
        if not (LEFT < x < RIGHT and TOP < y < BOTTOM):
            raise ValueError("Update the axis bounds before drawing this point")
        if key == 4:
            ET.SubElement(svg, "circle", cx=str(x), cy=str(y), r="16", fill="#C9EDE6")
        ET.SubElement(svg, "circle", cx=str(x), cy=str(y), r="9", fill=color,
                      stroke="white", **{"stroke-width": "2"})
        tx, anchor = x + side * 24, "start" if side == 1 else "end"
        width = 190 if key == 3 else 152
        ET.SubElement(svg, "rect", x=str(tx - 5 if side == 1 else tx - width + 5),
                      y=str(y - 23), width=str(width), height="50", fill="white")
        label(tx, y - 3, name, 21, color, anchor, True)
        label(tx, y + 21, f"{ret:.2f}% return", 18, INK, anchor)
    ET.indent(svg)
    ET.ElementTree(svg).write(ROOT / "risk-return.svg", encoding="utf-8")


if __name__ == "__main__":
    make_chart()
