#!/usr/bin/env python3
"""Measure text height and contrast in a screenshot of a running game.

``ui-ref audit`` reads HTML. An engine build only gives pixels, so ``ui-ref measure`` works on a
capture: how tall the characters really are, how much contrast they have at the typical and at
the worst spot near them, and whether two areas can still be told apart without colour.

Box one line of text, in one colour and size, at a time. A flat picture does not hold what is behind a letter, so the worst spot is an estimate from the
pixels around the text. 8-bit, non-interlaced PNG files are decoded with the standard library.
Other formats go through the optional browser extra, which converts them to PNG first.
"""

from __future__ import annotations

import argparse
import base64
import json
import math
import re
import struct
import zlib
from collections import Counter
from pathlib import Path
from typing import Any

Pixel = tuple[int, int, int]
Box = tuple[int, int, int, int]

# Character heights in a capture, (floor, recommended), at the given capture height. Sources are
# in the skill's references/platform-numbers.md.
HEIGHT_FLOORS: dict[str, list[tuple[int, float, float]]] = {
    "tv": [(1080, 26, 26)],
    "desktop": [(1080, 18, 18)],
    "handheld": [(720, 9, 12), (800, 9, 12), (1080, 14, 18)],
}
CLEARANCE = 2  # px around a character that belong to its antialiasing or outline
INK_TOLERANCE = 40  # RGB distance from the plate-to-text blend that still counts as text
CORE_SHARE = 0.9  # how far along that blend a pixel must be to be the text colour itself
BAND = 3  # px beyond the clearance that count as "right behind" the text
SPECK = 1  # shapes of this many pixels or fewer are noise
STRAY = 3  # pixels per slice around the line that may be noise; a count, because a share would hide a thin stripe
SMALLEST_CAPTURE = 600  # px; a shorter image is taken for a crop of the screen
OUTLINE = 4  # px around a letter in which an outline can sit
STRAY_BETWEEN = 1  # the same between the letters, where anything thin is already left out
MERGE_RATIO = 1.25  # below this two areas read as one in greyscale


class UnsupportedImage(ValueError):
    pass


def parse_box(value: str) -> Box:
    match = re.fullmatch(r"\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*", value or "")
    if not match:
        raise SystemExit(f"A box is x,y,width,height in pixels, got {value!r}")
    x, y, w, h = (int(part) for part in match.groups())
    if w < 1 or h < 1:
        raise SystemExit(f"Box has no area: {value!r}")
    return x, y, w, h


def parse_hex(value: str) -> Pixel:
    match = re.fullmatch(r"#?([0-9a-fA-F]{6})", value or "")
    if not match:
        raise SystemExit(f"Colour must look like #RRGGBB, got {value!r}")
    raw = match.group(1)
    return int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)


def to_hex(color: Pixel) -> str:
    return "#" + "".join(f"{channel:02x}" for channel in color)


def luminance(color: Pixel) -> float:
    def channel(value: int) -> float:
        scaled = value / 255
        return scaled / 12.92 if scaled <= 0.04045 else ((scaled + 0.055) / 1.055) ** 2.4

    return 0.2126 * channel(color[0]) + 0.7152 * channel(color[1]) + 0.0722 * channel(color[2])


def grey(color: Pixel) -> float:
    """Display grey 0-255: what a greyscale filter shows."""
    return 0.2126 * color[0] + 0.7152 * color[1] + 0.0722 * color[2]


def contrast(first: float, second: float) -> float:
    return (max(first, second) + 0.05) / (min(first, second) + 0.05)


# --------------------------------------------------------------------------------------
# Pixels
# --------------------------------------------------------------------------------------

def round_down(ratio: float) -> float:
    """Two decimals, never upwards, so 4.4977 is not shown or judged as 4.5."""
    return math.floor(ratio * 100 + 1e-6) / 100


def read_png(data: bytes, box: Box | None = None, ignore_alpha: bool = False) -> tuple[int, int, list[list[Pixel]]]:
    """Return (image width, image height, rows of RGB inside the box). 8-bit, non-interlaced."""
    try:
        return _decode_png(data, box, ignore_alpha)
    except (struct.error, zlib.error, IndexError) as exc:
        raise UnsupportedImage("the PNG is damaged or incomplete") from exc


def _decode_png(data: bytes, box: Box | None, ignore_alpha: bool) -> tuple[int, int, list[list[Pixel]]]:
    if data[:8] != b"\x89PNG\r\n\x1a\n":
        raise UnsupportedImage("not a PNG file")
    position, compressed, palette, clear, header = 8, [], b"", b"", None
    while position + 8 <= len(data):
        length, kind = struct.unpack(">I4s", data[position:position + 8])
        body = data[position + 8:position + 8 + length]
        position += 12 + length
        if kind == b"IHDR":
            header = struct.unpack(">IIBBBBB", body)
        elif kind == b"PLTE":
            palette = body
        elif kind == b"tRNS":
            clear = body
        elif kind == b"IDAT":
            compressed.append(body)
        elif kind == b"IEND":
            break
    if header is None or not compressed:
        raise UnsupportedImage("PNG has no image data")
    width, height, depth, color_type, _, _, interlace = header
    channels = {0: 1, 2: 3, 3: 1, 4: 2, 6: 4}.get(color_type)
    if depth != 8 or interlace or channels is None:
        raise UnsupportedImage("only 8-bit, non-interlaced PNG is read directly")
    x, y, w, h = box or (0, 0, width, height)
    if x + w > width or y + h > height:
        raise SystemExit(f"Box {x},{y},{w},{h} is outside the {width}x{height} image")
    raw = zlib.decompress(b"".join(compressed))
    stride = width * channels
    previous = bytearray(stride)
    rows: list[list[Pixel]] = []
    for index in range(y + h):
        start = index * (stride + 1)
        method, line = raw[start], bytearray(raw[start + 1:start + 1 + stride])
        if len(line) != stride:
            raise UnsupportedImage("PNG data ends early")
        _unfilter(method, line, previous, channels)
        previous = line
        if index < y:
            continue
        cells = [line[i:i + channels] for i in range(x * channels, (x + w) * channels, channels)]
        if not ignore_alpha and _see_through(cells, color_type, clear):
            raise UnsupportedImage("the box has see-through pixels, so their final colour is unknown. Save the capture "
                                   "without transparency, or add --ignore-alpha if it already looks right")
        if color_type == 3:
            rows.append([(palette[c[0] * 3], palette[c[0] * 3 + 1], palette[c[0] * 3 + 2]) for c in cells])
        elif channels < 3:
            rows.append([(c[0], c[0], c[0]) for c in cells])
        else:
            rows.append([(c[0], c[1], c[2]) for c in cells])
    return width, height, rows


def _see_through(cells: list[bytearray], color_type: int, clear: bytes) -> bool:
    if color_type in (4, 6):
        return any(cell[-1] != 255 for cell in cells)
    if not clear:
        return False
    if color_type == 3:
        return any(cell[0] < len(clear) and clear[cell[0]] != 255 for cell in cells)
    key = bytes(clear[1::2])  # 16-bit samples, of which an 8-bit image uses the low byte
    return any(bytes(cell) == key for cell in cells)


def _unfilter(method: int, line: bytearray, above: bytearray, step: int) -> None:
    size = len(line)
    if method == 0:
        return
    if method == 1:
        for i in range(step, size):
            line[i] = (line[i] + line[i - step]) & 255
    elif method == 2:
        for i in range(size):
            line[i] = (line[i] + above[i]) & 255
    elif method == 3:
        for i in range(size):
            left = line[i - step] if i >= step else 0
            line[i] = (line[i] + ((left + above[i]) >> 1)) & 255
    elif method == 4:
        for i in range(size):
            left = line[i - step] if i >= step else 0
            up = above[i]
            corner = above[i - step] if i >= step else 0
            guess = left + up - corner
            to_left, to_up, to_corner = abs(guess - left), abs(guess - up), abs(guess - corner)
            if to_left <= to_up and to_left <= to_corner:
                nearest = left
            elif to_up <= to_corner:
                nearest = up
            else:
                nearest = corner
            line[i] = (line[i] + nearest) & 255
    else:
        raise UnsupportedImage(f"unknown PNG filter {method}")


_TO_PNG_JS = """
async (dataUrl) => {
  const img = new Image(); img.src = dataUrl; await img.decode();
  const c = document.createElement('canvas'); c.width = img.naturalWidth; c.height = img.naturalHeight;
  c.getContext('2d').drawImage(img, 0, 0);
  return c.toDataURL('image/png').split(',')[1];
}
"""


def png_bytes(image: Path) -> bytes:
    """PNG bytes for any image the browser can read; PNG files that decode here pass through."""
    data = image.read_bytes()
    if data[:8] == b"\x89PNG\r\n\x1a\n" and data[24:25] == b"\x08" and data[28:29] == b"\x00":
        return data
    import ui_ref_anchor

    mime = {".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".webp": "image/webp"}.get(image.suffix.lower(), "image/png")
    url = f"data:{mime};base64," + base64.b64encode(data).decode("ascii")

    def work(page: Any) -> Any:
        page.set_content("<!doctype html><title>convert</title>")
        return page.evaluate(_TO_PNG_JS, url)

    try:
        return base64.b64decode(ui_ref_anchor._with_page((400, 300), work))
    except ui_ref_anchor.BrowserError as exc:
        raise SystemExit(f"{image.name} cannot be read as an image. Save the capture as PNG.") from exc
    except ui_ref_anchor.BrowserUnavailable as exc:
        raise SystemExit(f"{image.name} is not an 8-bit, non-interlaced PNG. Save it as one, or: {exc}") from exc


# --------------------------------------------------------------------------------------
# Measurements
# --------------------------------------------------------------------------------------

def _is_ink(pixel: Pixel, ink: Pixel, plate: Pixel, share: float) -> bool:
    """True when the pixel lies on the straight blend from plate to ink and at least `share` of the
    way along it, but not past the ink. A bright backdrop near the text colour is off that line."""
    span = [a - b for a, b in zip(ink, plate)]
    offset = [a - b for a, b in zip(pixel, plate)]
    length = sum(value * value for value in span)
    if not length:
        return False
    along = sum(a * b for a, b in zip(offset, span)) / length
    nearest = min(along, 1.0)
    stray = sum((a - nearest * b) ** 2 for a, b in zip(offset, span))
    return along >= share and stray <= INK_TOLERANCE ** 2


def _ink_mask(rows: list[list[Pixel]], ink: Pixel, plate: Pixel) -> list[list[bool]]:
    """Pixels in the text colour, plus the half-blended ones right beside them. Half-blended pixels
    further away belong to a gradient or a glow, not to a letter."""
    height, width = len(rows), len(rows[0])
    known = {pixel: (_is_ink(pixel, ink, plate, CORE_SHARE), _is_ink(pixel, ink, plate, 0.5))
             for pixel in {pixel for row in rows for pixel in row}}
    mask = [[known[pixel][0] for pixel in row] for row in rows]
    core = [(y, x) for y in range(height) for x in range(width) if mask[y][x]]
    for y, x in core:
        for ny in range(max(0, y - 1), min(height, y + 2)):
            for nx in range(max(0, x - 1), min(width, x + 2)):
                mask[ny][nx] = mask[ny][nx] or known[rows[ny][nx]][1]
    return mask


def _average(colors: list[Pixel]) -> Pixel:
    count = len(colors)
    return tuple(round(sum(color[i] for color in colors) / count) for i in range(3))  # type: ignore[return-value]


def _bucket(color: Pixel) -> Pixel:
    return color[0] >> 4, color[1] >> 4, color[2] >> 4


def _dominant(colors: list[Pixel]) -> Pixel:
    key = Counter(map(_bucket, colors)).most_common(1)[0][0]
    return _average([color for color in colors if _bucket(color) == key])


def find_text_color(rows: list[list[Pixel]], plate: Pixel) -> Pixel | None:
    """The colour that is both common in the box and far from the plate."""
    pixels = [pixel for row in rows for pixel in row]
    plate_light = luminance(plate)
    groups: dict[Pixel, list[Pixel]] = {}
    for pixel in pixels:
        groups.setdefault(_bucket(pixel), []).append(pixel)
    best, best_score = None, 0.0
    for members in groups.values():
        share = len(members) / len(pixels)
        if share < 0.004:
            continue
        color = _average(members)
        score = (contrast(luminance(color), plate_light) - 1) * share ** 0.5
        if score > best_score:
            best, best_score = color, score
    return best


def _runs(flags: list[bool]) -> list[tuple[int, int]]:
    found, start = [], None
    for index, flag in enumerate([*flags, False]):
        if flag and start is None:
            start = index
        elif not flag and start is not None:
            found.append((start, index))
            start = None
    return found


def _drop_strays(mask: list[list[bool]]) -> tuple[int, bool]:
    """Clear specks, and every shape that reaches the edge of the box. Returns the pixels in the
    latter (text has background on all sides, so those are scenery or letters the box cut off), and
    whether a wide, mostly filled shape remains: a button or a panel, not a letter."""
    height, width = len(mask), len(mask[0])
    seen = [[False] * width for _ in range(height)]
    cut, shapes = 0, []
    for top in range(height):
        for left in range(width):
            if not mask[top][left] or seen[top][left]:
                continue
            shape, stack, on_edge = [], [(top, left)], False
            seen[top][left] = True
            while stack:
                y, x = stack.pop()
                shape.append((y, x))
                on_edge = on_edge or y in (0, height - 1) or x in (0, width - 1)
                for ny in range(max(0, y - 1), min(height, y + 2)):
                    for nx in range(max(0, x - 1), min(width, x + 2)):
                        if mask[ny][nx] and not seen[ny][nx]:
                            seen[ny][nx] = True
                            stack.append((ny, nx))
            speck = len(shape) <= SPECK
            if speck or on_edge:
                for y, x in shape:
                    mask[y][x] = False
                cut += 0 if speck else len(shape)
                continue
            shapes.append(shape)
    if not shapes:
        return cut, False
    line = max(y for shape in shapes for y, _ in shape) - min(y for shape in shapes for y, _ in shape) + 1
    return cut, any(_is_plate(shape, line) for shape in shapes)


def _is_plate(shape: list[tuple[int, int]], line: int) -> bool:
    """A button: as tall as most of the line, clearly wider than tall, mostly filled, and solid along
    its top and bottom. Letters that touch each other, a hyphen, or the closed box in 목 are not."""
    top, left = min(y for y, _ in shape), min(x for _, x in shape)
    tall, wide = max(y for y, _ in shape) - top + 1, max(x for _, x in shape) - left + 1
    if tall < 8 or tall < line * 0.6 or wide < tall * 1.5 or len(shape) < tall * wide * 0.7:
        return False
    filled = [0] * tall
    for y, _ in shape:
        filled[y - top] += 1
    return min(filled[1], filled[2], filled[-2], filled[-3]) >= wide * 0.8


def _has_blob(rows: list[list[Pixel]], mask: list[list[bool]], ink: Pixel, plate: Pixel, height: int) -> bool:
    """Whether the full text colour fills a square more than half as tall as the line. Strokes stay under that even
    in very heavy fonts, so it is a light patch of the same colour that the letters disappear into."""
    largest, above = 0, [0] * (len(mask[0]) + 1)
    for pixels, row in zip(rows, mask):
        current = [0]
        for x, inked in enumerate(row):
            solid = inked and _is_ink(pixels[x], ink, plate, CORE_SHARE)
            current.append(1 + min(above[x], above[x + 1], current[x]) if solid else 0)
        largest, above = max(largest, max(current)), current
    return largest >= 8 and largest > height / 2


def _worst_nearby(rows: list[list[Pixel]], mask: list[list[bool]], ink_light: float, cell: int) -> float | None:
    """Lowest contrast in a narrow band around the text, looked at in slices along the line so that a
    bright patch behind one letter is not averaged away.

    Small letters have strokes too faint for the mask. Between the letters, anything under 3 px thick
    is therefore read as a stroke, not background: a pixel there counts at the best contrast of the
    3x3 square around it that is lowest overall. Around the line, single pixels count, which is where a
    thin stripe behind the text shows. A patch smaller than a letter can still hide: this is an estimate."""
    height, width = len(mask), len(mask[0])
    inked_rows = [y for y in range(height) if any(mask[y])]
    inked_columns = [x for x in range(width) if any(row[x] for row in mask)]
    top, bottom, left, right = inked_rows[0] - 1, inked_rows[-1] + 1, inked_columns[0] - 1, inked_columns[-1] + 1
    against = [[contrast(ink_light, luminance(pixel)) for pixel in row] for row in rows]
    squares: dict[tuple[int, int], float] = {}
    for y in range(max(1, top - 1), min(height - 1, bottom + 2)):
        for x in range(max(1, left - 1), min(width - 1, right + 2)):
            free = [against[ny][nx] for ny in (y - 1, y, y + 1) for nx in (x - 1, x, x + 1) if not mask[ny][nx]]
            if len(free) >= 6:
                squares[y, x] = max(free)

    distance = [[0 if inked else -1 for inked in row] for row in mask]
    front = [(y, x) for y in range(height) for x in range(width) if mask[y][x]]
    slices: dict[tuple[bool, int], list[float]] = {}
    for step in range(1, CLEARANCE + BAND + 1):
        following = []
        for y, x in front:
            for ny in range(max(0, y - 1), min(height, y + 2)):
                for nx in range(max(0, x - 1), min(width, x + 2)):
                    if distance[ny][nx] >= 0:
                        continue
                    distance[ny][nx] = step
                    following.append((ny, nx))
                    between = top <= ny <= bottom and left <= nx <= right
                    if between and step > 1:
                        near = [squares[sy, sx] for sy in (ny - 1, ny, ny + 1) for sx in (nx - 1, nx, nx + 1) if (sy, sx) in squares]
                        if near:
                            slices.setdefault((True, nx // cell), []).append(min(near))
                    elif not between and step > CLEARANCE:
                        slices.setdefault((False, nx // cell), []).append(against[ny][nx])
        front = following
    if sum(len(values) for (between, _), values in slices.items() if not between) < 20:
        return None
    return min((sorted(values)[STRAY_BETWEEN if between else STRAY]
                for (between, _), values in slices.items() if len(values) >= 8), default=None)


def _outline_contrast(rows: list[list[Pixel]], mask: list[list[bool]], ink_light: float, cell: int) -> float | None:
    """What a letter is set off by at its own edge: going outwards from the text, the best contrast met
    within OUTLINE px, at the place where that is lowest. Above the contrast nearby, it is an outline."""
    height, width = len(mask), len(mask[0])
    best = {(y, x): 1.0 for y in range(height) for x in range(width) if mask[y][x]}
    front = dict(best)
    slices: dict[int, list[float]] = {}
    for step in range(1, OUTLINE + 1):
        following: dict[tuple[int, int], float] = {}
        for (y, x), met in front.items():
            for ny in range(max(0, y - 1), min(height, y + 2)):
                for nx in range(max(0, x - 1), min(width, x + 2)):
                    if (ny, nx) not in best:
                        following[ny, nx] = min(met, following.get((ny, nx), met))
        front = {at: max(met, contrast(ink_light, luminance(rows[at[0]][at[1]]))) for at, met in following.items()}
        best.update(front)
    for (_, x), met in front.items():
        slices.setdefault(x // cell, []).append(met)
    return min((sorted(values)[STRAY] for values in slices.values() if len(values) >= 8), default=None)


def measure_text(rows: list[list[Pixel]], text: Pixel | None = None) -> dict[str, Any]:
    """Height and contrast of ONE line of text. `rows_of_ink` above 1 means there is a gap between
    rows of ink: several lines, or one line of letters made of separate parts. Pixels cannot tell
    which, so the caller has to say."""
    height, width = len(rows), len(rows[0])
    border = [*rows[0], *rows[-1], *(row[0] for row in rows), *(row[-1] for row in rows)]
    plate = _dominant(border)
    ink = text or find_text_color(rows, plate)
    if ink is None:
        return {"text_found": False, "plate": to_hex(plate)}
    mask = _ink_mask(rows, ink, plate)
    cut, plate_like = _drop_strays(mask)
    bands = _runs([any(row) for row in mask])
    if not bands:
        return {"text_found": False, "plate": to_hex(plate), "edge_pixels": cut}
    if plate_like or _has_blob(rows, mask, ink, plate, bands[-1][1] - bands[0][0]):
        return {"text_found": False, "plate": to_hex(plate), "edge_pixels": cut, "solid": to_hex(ink)}

    ink_light = luminance(ink)
    result: dict[str, Any] = {
        "text_found": True, "text": to_hex(ink), "plate": to_hex(plate), "height_px": bands[-1][1] - bands[0][0],
        "rows_of_ink": len(bands), "edge_pixels": cut,
        "contrast": round_down(contrast(ink_light, luminance(plate))), "contrast_worst": None,
    }
    if not cut:
        worst = _worst_nearby(rows, mask, ink_light, max(8, result["height_px"]))
        result["contrast_worst"] = round_down(worst) if worst is not None else None
        edge = _outline_contrast(rows, mask, ink_light, max(8, result["height_px"]))
        if worst is not None and edge is not None and edge >= max(worst, result["contrast"]) * 1.2:
            result["contrast_outline"] = round_down(edge)
    return result


def compare_areas(first: list[list[Pixel]], second: list[list[Pixel]]) -> dict[str, Any]:
    one, two = (_dominant([pixel for row in rows for pixel in row]) for rows in (first, second))
    greys = [round(grey(color)) for color in (one, two)]
    ratio = round_down(contrast(*(luminance((value, value, value)) for value in greys)))
    return {"first": to_hex(one), "second": to_hex(two), "first_grey": greys[0], "second_grey": greys[1],
            "contrast": ratio, "merges": ratio < MERGE_RATIO}


def height_floor(platform: str, image_height: int) -> tuple[float, float]:
    base, floor, recommended = min(HEIGHT_FLOORS[platform], key=lambda row: abs(row[0] - image_height))
    factor = image_height / base
    return round(floor * factor, 1), round(recommended * factor, 1)


def command_measure(args: argparse.Namespace) -> int:
    import ui_ref_cli

    root = ui_ref_cli.project_root_from_args(args)
    image = Path(args.image)
    image = image if image.is_absolute() else root / image
    if not image.is_file():
        raise SystemExit(f"Image not found: {args.image}")
    data = png_bytes(image)
    try:
        _, image_height, rows = read_png(data, parse_box(args.box), args.ignore_alpha)
        other = read_png(data, parse_box(args.versus), args.ignore_alpha)[2] if args.versus else None
    except UnsupportedImage as exc:
        raise SystemExit(f"Cannot read {image.name}: {exc}") from exc

    failures: list[str] = []
    if other is not None:
        report: dict[str, Any] = compare_areas(rows, other)
        if report["merges"]:
            failures.append("the two areas merge without colour; add an edge, a shape, or a value step")
        lines = [f"{report['first']} (grey {report['first_grey']}) vs {report['second']} (grey {report['second_grey']}): "
                 f"{report['contrast']}:1 without colour"]
    else:
        report = measure_text(rows, parse_hex(args.text) if args.text else None)
        if not report["text_found"]:
            if report.get("solid"):
                raise SystemExit(f"What stands out in {report['solid']} is a solid shape, not text. If it is a button, "
                                 "draw the box inside it, around the text only. If it is the scene, the text disappears into it there.")
            hint = " Everything in the text colour touches the edge of the box; leave a few pixels around the text." if report.get("edge_pixels") else ""
            raise SystemExit(f"No text found on {report['plate']}.{hint} Draw the box close around one label, or give --text #RRGGBB.")
        worst, several = report["contrast_worst"], report["rows_of_ink"] > 1 and not args.single_line
        lines = [f"Text {report['text']} on {report['plate']}",
                 f"Height: {report['height_px']} px top to bottom" + (f", over {report['rows_of_ink']} rows of ink" if several else ""),
                 f"Contrast: {report['contrast']}:1 typical, "
                 + (f"{worst}:1 at the worst spot nearby" if worst is not None else "worst spot not measured")]
        if "contrast_outline" in report:
            lines.append(f"Outline: the letters are edged at {report['contrast_outline']}:1 or better, so that is what counts")
        if several:
            failures.append("height not measured: there are gaps between rows of ink. Box one line at a time, or add "
                            "--single-line if this is one line whose letters have separate parts, such as an accent or 목")
        elif args.platform and not args.capture_height and image_height < SMALLEST_CAPTURE:
            failures.append(f"height not judged: this image is {image_height} px tall, so it looks like a crop, and the floor "
                            "depends on the height of the whole screen. Measure the full capture, or add --capture-height")
        elif args.platform:
            floor, recommended = height_floor(args.platform, args.capture_height or image_height)
            report["height_floor_px"], report["height_recommended_px"] = floor, recommended
            if report["height_px"] < floor:
                failures.append(f"{report['height_px']} px is under the {floor:g} px {args.platform} floor at this capture height")
            elif report["height_px"] < recommended:
                lines.append(f"Above the {floor:g} px floor, under the recommended {recommended:g} px")
        if report["edge_pixels"]:
            failures.append("worst spot not measured: something in the text colour reaches the edge of the box. If it is a "
                            "letter, make the box larger. If it is the scene, the text can disappear into it there")
        elif worst is None:
            failures.append("worst spot not measured: too little background in the box. Leave a few pixels around the text")
        lowest = report.get("contrast_outline") or (worst if worst is not None else report["contrast"])
        if lowest < args.min_contrast:
            failures.append(f"contrast {lowest}:1 is under {args.min_contrast:g}:1")
    report["failures"] = failures
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print("\n".join([*lines, *(f"FAIL: {failure}" for failure in failures)]))
        if other is None:
            print("Check the two colours against the image: outlined text and busy boxes can pick the wrong one (--text fixes it).")
            print("The worst spot is an estimate. A fail is worth acting on; over a busy scene a pass is not proof, so look at it.")
            print("Height is ink height. Guidelines count from the top of a tall letter to the bottom of a hanging one, so all-caps "
                  "text measures short. For that number, measure a word like \"Agy\" in the same style.")
    return 1 if failures else 0


def register_measure_command(sub: Any) -> None:
    measure = sub.add_parser("measure", help="Measure text height and contrast in a screenshot, including engine captures.")
    measure.add_argument("image", help="Native-size screenshot. 8-bit, non-interlaced PNG needs nothing extra; other formats need the browser extra.")
    measure.add_argument("--box", required=True, help="x,y,width,height around one line of text in one colour and size, with a few pixels of background.")
    measure.add_argument("--text", default=None, help="Text colour as #RRGGBB when detection picks the wrong one.")
    measure.add_argument("--capture-height", type=int, default=None, help="Height of the whole screen in px, when the image is a crop.")
    measure.add_argument("--single-line", action="store_true", help="The box holds one line, even if its letters have separate parts (accents, 목, 三).")
    measure.add_argument("--versus", default=None, help="Second x,y,width,height: compare the two areas without colour instead.")
    measure.add_argument("--ignore-alpha", action="store_true", help="Use the colours as stored in a PNG with transparency. Engine captures often carry an unused alpha channel.")
    measure.add_argument("--platform", default=None, choices=sorted(HEIGHT_FLOORS), help="Also check the height against this floor.")
    measure.add_argument("--min-contrast", type=float, default=4.5, help="Lowest acceptable contrast. Default 4.5; 3 for large or disabled text.")
    measure.add_argument("--json", action="store_true", help="Print the result as JSON.")
    measure.set_defaults(func=command_measure)
