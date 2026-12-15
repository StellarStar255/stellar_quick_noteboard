"""Monochrome line icons for the writing workspace."""

from PySide6.QtGui import QIcon, QPixmap


_PATHS = {
    "sidebar": "M3 4H21V20H3Z M9 4V20",
    "book": "M6 3H20V21H6Q3 21 3 18V6Q3 3 6 3Z M3 18Q3 15 6 15H20 M9 3V10L12 8L15 10V3",
    "page": "M5 3H15L20 8V21H5Z M14 3V9H20 M9 13H16 M9 17H14",
    "search": "M17 10A7 7 0 1 1 3 10A7 7 0 0 1 17 10 M15 15L21 21",
    "outline": "M4 5H5 M9 5H21 M4 12H5 M9 12H21 M4 19H5 M9 19H17",
    "history": "M3 5V10H8 M3 10A9 9 0 1 1 5 18 M12 7V12L16 14",
    "save": "M4 3H16L21 8V21H3V3Z M8 3V9H15V3 M8 21V14H16V21",
    "pin": "M4 3H20V6L18 7V13L21 16H3L6 13V7L4 6V3Z M12 16V22",
    "sun": "M17 12A5 5 0 1 1 7 12A5 5 0 0 1 17 12 M12 1V3 M12 21V23 M1 12H3 M21 12H23 M4 4L6 6 M18 18L20 20 M4 20L6 18 M18 6L20 4",
    "moon": "M21 14A9 9 0 0 1 10 3A9 9 0 1 0 21 14Z",
    "settings": "M3 6H7 M12 6H21 M3 18H12 M17 18H21 M12 6A2.5 2.5 0 1 1 7 6A2.5 2.5 0 1 1 12 6 M17 18A2.5 2.5 0 1 1 12 18A2.5 2.5 0 1 1 17 18",
    "update": "M4 4V10H10 M4 10A8 8 0 0 1 19 8 M20 20V14H14 M20 14A8 8 0 0 1 5 16",
    "indent": "M3 4H21 M3 20H21 M12 9H21 M12 15H21 M4 9L7 12L4 15",
}


def line_icon(name, color):
    # Render at 3x so Qt can scale to fractional and Retina display sizes.
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="72" height="72" '
           f'viewBox="0 0 24 24"><path d="{_PATHS[name]}" fill="none" '
           f'stroke="{color}" stroke-width="1.8" stroke-linecap="round" '
           'stroke-linejoin="round"/></svg>')
    pixmap = QPixmap()
    pixmap.loadFromData(svg.encode(), "SVG")
    icon = QIcon(pixmap)
    icon.addPixmap(pixmap, QIcon.Mode.Selected)
    return icon
