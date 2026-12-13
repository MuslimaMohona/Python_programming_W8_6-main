from svgwrite import Drawing
from svgwrite.shapes import Rect, Circle


def drawSquare(PDwg: Drawing, left: int, top: int, sideLength: int,
               color: str, strokeColor: str) -> None:
    PDwg.add(Rect(
        insert=(left, top),
        size=(sideLength, sideLength),
        fill=color,
        stroke=strokeColor
    ))
    return None


def drawCircle(PDwg: Drawing, centerX: int, centerY: int, radius: int,
               color: str, stroke: str) -> None:
    PDwg.add(Circle(
        center=(centerX, centerY),
        r=radius,
        fill=color,
        stroke=stroke
    ))
    return None


def saveSvg(PDwg: Drawing, Filename: str) -> None:
    PDwg.saveas(Filename, pretty=True, indent=2)
    return None
