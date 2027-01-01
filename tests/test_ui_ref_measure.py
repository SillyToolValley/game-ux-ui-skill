import contextlib
import io
import json
import struct
import tempfile
import unittest
import zlib
from pathlib import Path

import ui_ref_cli
import ui_ref_measure as measure

NAVY, CREAM, SKY = (0, 13, 56), (252, 244, 212), (58, 160, 222)


def encode_png(rows: list[list[tuple[int, int, int]]], filters: tuple[int, ...] = (0,)) -> bytes:
    """Encode RGB rows, cycling through the given PNG filter types."""
    width, height = len(rows[0]), len(rows)
    body, above = bytearray(), bytes(width * 3)
    for index, row in enumerate(rows):
        line = bytes(channel for pixel in row for channel in pixel)
        method = filters[index % len(filters)]
        body.append(method)
        for i, value in enumerate(line):
            left = line[i - 3] if i >= 3 else 0
            up, corner = above[i], above[i - 3] if i >= 3 else 0
            guess = left + up - corner
            paeth = min((left, up, corner), key=lambda c: abs(guess - c))
            body.append((value - {0: 0, 1: left, 2: up, 3: (left + up) // 2, 4: paeth}[method]) & 255)
        above = line

    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    header = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + chunk(b"IDAT", zlib.compress(bytes(body))) + chunk(b"IEND", b"")


def raw_png(width: int, height: int, color_type: int, body: bytes, *extra: tuple[bytes, bytes]) -> bytes:
    def chunk(kind: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data))

    header = struct.pack(">IIBBBBB", width, height, 8, color_type, 0, 0, 0)
    return (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", header) + b"".join(chunk(*item) for item in extra)
            + chunk(b"IDAT", zlib.compress(body)) + chunk(b"IEND", b""))


def label(ink, plate, height=14, count=5):
    """A box with `count` solid characters, `height` px tall, and 8 px of plate around them."""
    rows = [[plate] * (count * 10 + 16) for _ in range(height + 16)]
    for index in range(count):
        for y in range(8, 8 + height):
            for x in range(8 + index * 10, 8 + index * 10 + 6):
                rows[y][x] = ink
    return rows


class MeasureTests(unittest.TestCase):
    def setUp(self) -> None:
        self._temp = tempfile.TemporaryDirectory()
        self.addCleanup(self._temp.cleanup)
        self.root = Path(self._temp.name)

    def run_cli(self, *arguments: str) -> tuple[int, str]:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            result = ui_ref_cli.main(["--project-root", str(self.root), "measure", *arguments])
        return result, output.getvalue()

    def test_png_reader_handles_every_filter_and_crops(self) -> None:
        rows = [[((x * 37 + y * 11) % 256, (x * 5) % 256, (y * 71) % 256) for x in range(23)] for y in range(15)]
        width, height, decoded = measure.read_png(encode_png(rows, (0, 1, 2, 3, 4)))
        self.assertEqual((width, height), (23, 15))
        self.assertEqual(decoded, rows)
        _, _, crop = measure.read_png(encode_png(rows, (4, 3)), (5, 6, 7, 8))
        self.assertEqual(crop, [row[5:12] for row in rows[6:14]])

    def test_text_height_and_contrast(self) -> None:
        result = measure.measure_text(label(NAVY, CREAM, height=14))
        self.assertEqual((result["height_px"], result["rows_of_ink"]), (14, 1))
        self.assertGreater(result["contrast"], 15)
        self.assertEqual(result["contrast"], result["contrast_worst"])

    def test_worst_spot_sees_the_bright_part_behind_light_text(self) -> None:
        rows = label(CREAM, NAVY)
        for row in rows:
            for x in range(46, len(row)):
                if row[x] == NAVY:
                    row[x] = SKY
        result = measure.measure_text(rows, CREAM)
        self.assertGreater(result["contrast"], 10)
        self.assertLess(result["contrast_worst"], 3)

    def test_tight_box_reports_worst_spot_as_not_assessed(self) -> None:
        rows = [row[7:-11] for row in label(NAVY, CREAM, count=2)[7:-7]]
        self.assertIsNone(measure.measure_text(rows, NAVY)["contrast_worst"])
        (self.root / "tight.png").write_bytes(encode_png(rows))
        code, output = self.run_cli("tight.png", "--box", f"0,0,{len(rows[0])},{len(rows)}", "--text", "#000d38")
        self.assertEqual(code, 1)
        self.assertIn("too little background", output)

    def test_gradient_behind_text_does_not_count_as_letters(self) -> None:
        white = (255, 255, 255)
        ramp = [[(x * 2,) * 3 for x in range(120)] for _ in range(30)]
        glow = [[(max(0, 210 - 5 * abs(x - 60) - 7 * abs(y - 15)),) * 3 for x in range(120)] for y in range(30)]
        for name, rows in (("ramp", ramp), ("glow", glow)):
            with self.subTest(name):
                self.assertFalse(measure.measure_text(rows, white)["text_found"])
                for start in (40, 52, 64, 90):
                    for y in range(10, 20):
                        rows[y][start:start + 6] = [white] * 6
                self.assertLessEqual(measure.measure_text(rows, white)["height_px"], 12)
                (self.root / "scene.png").write_bytes(encode_png(rows))
                code, _ = self.run_cli("scene.png", "--box", "0,0,120,30", "--text", "#ffffff")
                self.assertEqual(code, 1)
        full = [[(max(0, 255 - 5 * abs(x - 60) - 7 * abs(y - 15)),) * 3 for x in range(120)] for y in range(30)]
        self.assertLess(measure.measure_text(full, white)["contrast_worst"], 4.5)

    def test_button_is_not_taken_for_text(self) -> None:
        dark, button, grey = (24, 24, 24), (235, 235, 235), (150, 150, 150)
        rows = [[button if 6 <= x < 76 and 5 <= y < 30 else dark for x in range(82)] for y in range(35)]
        (self.root / "empty.png").write_bytes(encode_png(rows))
        for y in range(11, 24):
            for start in range(18, 60, 10):
                rows[y][start:start + 6] = [grey] * 6
        (self.root / "button.png").write_bytes(encode_png(rows))
        for name in ("empty.png", "button.png"):
            with self.subTest(name), self.assertRaises(SystemExit) as raised:
                self.run_cli(name, "--box", "0,0,82,35")
            self.assertIn("solid shape", str(raised.exception))
        code, output = self.run_cli("button.png", "--box", "0,0,82,35", "--text", "#969696")
        self.assertEqual(code, 1)
        self.assertIn("13 px top to bottom", output)
        self.assertIn("2.48:1 at the worst spot", output)

    def test_bright_patch_behind_one_letter_is_found(self) -> None:
        white = (255, 255, 255)
        rows = [[(200,) * 3 if 60 <= x < 72 else (20,) * 3 for x in range(120)] for _ in range(40)]
        for start in range(12, 108, 10):
            for y in range(10, 30):
                rows[y][start:start + 4] = [white] * 4
        self.assertLess(measure.measure_text(rows, white)["contrast_worst"], 2)

    def test_thin_stripe_behind_a_letter_is_found(self) -> None:
        white, dark = (255, 255, 255), (24, 24, 24)
        rows = [[(136,) * 3 if x in (12, 13) else dark for x in range(25)] for _ in range(50)]
        for y in range(10, 40):
            rows[y][11:15] = [white] * 4
        self.assertLess(measure.measure_text(rows, white)["contrast_worst"], 4)

    def test_letter_sized_patch_behind_a_letter_is_found(self) -> None:
        white, dark = (255, 255, 255), (24, 24, 24)
        rows = [[(180,) * 3 if (x - 49) ** 2 + (y - 17) ** 2 <= 100 else dark for x in range(99)] for y in range(34)]
        for start in (10, 24, 38, 52, 66, 80):
            for y in range(8, 26):
                rows[y][start:start + 4] = [white] * 4
        self.assertLess(measure.measure_text(rows, white)["contrast_worst"], 3)

    def test_patch_in_the_text_colour_is_not_a_pass(self) -> None:
        white, dark = (255, 255, 255), (24, 24, 24)
        for shade in (238, 245, 255):
            rows = [[(shade,) * 3 if (x - 49) ** 2 + (y - 17) ** 2 <= 100 else dark for x in range(99)] for y in range(34)]
            for start in (10, 24, 38, 52, 66, 80):
                for y in range(8, 26):
                    rows[y][start:start + 4] = [white] * 4
            self.assertFalse(measure.measure_text(rows, white)["text_found"])

    def test_closed_syllable_and_hyphen_are_not_a_button(self) -> None:
        white, blue = (255, 255, 255), (47, 109, 181)
        rows = [[blue] * 90 for _ in range(60)]
        for y in range(10, 26):  # a bold closed box, wider than tall, over a stem: the shape of 모
            for x in range(10, 44):
                if y < 17 or y > 18 or x < 17 or x > 36:
                    rows[y][x] = white
        for y in range(26, 50):
            rows[y][24:30] = [white] * 6
        for y in range(28, 36):
            rows[y][56:78] = [white] * 22
        self.assertTrue(measure.measure_text(rows, white)["text_found"])

    def test_outline_is_what_counts_for_outlined_text(self) -> None:
        white, green, ink = (255, 255, 255), (0, 138, 0), (5, 10, 40)
        rows = [[green] * 70 for _ in range(40)]
        for start in (12, 30, 48):
            for y in range(8, 32):
                rows[y][start:start + 10] = [ink] * 10
            for y in range(11, 29):
                rows[y][start + 3:start + 7] = [white] * 4
        result = measure.measure_text(rows, white)
        self.assertLess(result["contrast"], 4.6)
        self.assertGreater(result["contrast_outline"], 15)
        self.assertNotIn("contrast_outline", measure.measure_text(label(CREAM, NAVY), CREAM))

    def test_height_is_not_judged_on_a_crop(self) -> None:
        (self.root / "crop.png").write_bytes(encode_png(label(CREAM, NAVY)))
        size = label(CREAM, NAVY)
        box = ("crop.png", "--box", f"0,0,{len(size[0])},{len(size)}", "--platform", "handheld")
        code, output = self.run_cli(*box)
        self.assertEqual(code, 1)
        self.assertIn("looks like a crop", output)
        code, output = self.run_cli(*box, "--capture-height", "720")
        self.assertEqual(code, 0, output)

    def test_faint_strokes_are_not_taken_for_background(self) -> None:
        white, dark, faint = (255, 255, 255), (24, 24, 24), (125, 125, 125)
        rows = [[dark] * 70 for _ in range(34)]
        for start in (10, 28, 46):
            for y in range(10, 24):
                rows[y][start:start + 2] = [white] * 2
                rows[y][start + 12:start + 14] = [white] * 2
            for y in (10, 11, 16, 17, 22, 23):
                rows[y][start + 2:start + 12] = [faint] * 10
        result = measure.measure_text(rows, white)
        self.assertEqual(result["contrast_worst"], result["contrast"])

    def test_worst_spot_uses_colours_that_are_there(self) -> None:
        green = (0, 138, 0)
        rows = label(green, (0, 0, 0))
        for row in rows:
            row[33:] = [(255, 255, 255) if pixel == (0, 0, 0) else pixel for pixel in row[33:]]
        result = measure.measure_text(rows, green)
        self.assertEqual((result["contrast"], result["contrast_worst"]), (4.63, 4.53))

    def test_height_of_several_rows_needs_a_decision(self) -> None:
        for gap_rows, small in ((8, 6), (2, 7)):
            rows = label(NAVY, CREAM, height=20)[:-8] + [[CREAM] * 66] * gap_rows + label(NAVY, CREAM, height=small)[8:]
            (self.root / "two.png").write_bytes(encode_png(rows + [[CREAM] * 66] * (1080 - len(rows))))
            box = f"0,0,66,{len(rows)}"
            code, output = self.run_cli("two.png", "--box", box, "--platform", "desktop")
            self.assertEqual(code, 1)
            self.assertIn("Box one line at a time", output)
            code, output = self.run_cli("two.png", "--box", box, "--platform", "desktop", "--single-line")
            self.assertEqual(code, 0, output)
            self.assertIn(f"{20 + gap_rows + small} px top to bottom", output)

    def test_specks_are_ignored(self) -> None:
        rows = label(NAVY, CREAM)
        rows[0][0] = rows[2][60] = NAVY
        result = measure.measure_text(rows)
        self.assertEqual((result["height_px"], result["rows_of_ink"], result["edge_pixels"]), (14, 1, 0))
        self.assertIsNotNone(result["contrast_worst"])

    def test_see_through_pixels_are_refused(self) -> None:
        rgba = b"\x00" + bytes((255, 255, 255, 0)) + bytes((0, 0, 0, 255))
        with self.assertRaises(measure.UnsupportedImage):
            measure.read_png(raw_png(2, 1, 6, rgba))
        self.assertEqual(measure.read_png(raw_png(2, 1, 6, rgba), ignore_alpha=True)[2], [[(255, 255, 255), (0, 0, 0)]])
        self.assertEqual(measure.read_png(raw_png(2, 1, 6, rgba), (1, 0, 1, 1))[2], [[(0, 0, 0)]])
        palette = (b"PLTE", bytes((255, 255, 255, 0, 0, 0)))
        self.assertEqual(measure.read_png(raw_png(2, 1, 3, b"\x00\x00\x01", palette))[2], [[(255, 255, 255), (0, 0, 0)]])
        for data in (raw_png(2, 1, 3, b"\x00\x00\x01", palette, (b"tRNS", b"\x00")),
                     raw_png(1, 1, 2, b"\x00\x01\x02\x03", (b"tRNS", bytes((0, 1, 0, 2, 0, 3))))):
            with self.assertRaises(measure.UnsupportedImage):
                measure.read_png(data)

    def test_damaged_png_is_reported(self) -> None:
        for data in (raw_png(4, 2, 2, b"\x00\x01"), raw_png(1, 1, 3, b"\x00\x05", (b"PLTE", b"\x00\x00\x00")),
                     encode_png(label(NAVY, CREAM))[:60]):
            with self.assertRaises(measure.UnsupportedImage):
                measure.read_png(data)

    def test_contrast_is_never_rounded_up_to_a_pass(self) -> None:
        self.assertEqual(measure.measure_text(label((231, 0, 120), (255, 255, 255)))["contrast"], 4.49)

    def test_cut_off_letter_does_not_change_the_contrast(self) -> None:
        rows = label(NAVY, CREAM)
        for y in range(4, 26):  # a taller last letter, which the box cuts
            rows[y][48:54] = [NAVY] * 6
        result = measure.measure_text([row[:-14] for row in rows])
        self.assertEqual(result["height_px"], 14)
        self.assertGreater(result["contrast"], 15)
        self.assertIsNone(result["contrast_worst"])
        self.assertGreater(result["edge_pixels"], 0)

    def test_greyscale_merge_matches_the_greys_shown(self) -> None:
        result = measure.compare_areas([[(255, 0, 0)] * 4] * 4, [[(54, 54, 54)] * 4] * 4)
        self.assertEqual(result["first_grey"], result["second_grey"])
        self.assertTrue(result["merges"])

    def test_greyscale_merge(self) -> None:
        yellow, wood = [[(224, 180, 60)] * 4] * 4, [[(196, 182, 160)] * 4] * 4
        self.assertTrue(measure.compare_areas(yellow, wood)["merges"])
        self.assertFalse(measure.compare_areas(yellow, [[NAVY] * 4] * 4)["merges"])

    def test_floor_picks_the_requirement_for_the_capture_height(self) -> None:
        self.assertEqual(measure.height_floor("handheld", 720), (9, 12))
        self.assertEqual(measure.height_floor("handheld", 800), (9, 12))
        self.assertEqual(measure.height_floor("handheld", 1080), (14, 18))
        self.assertEqual(measure.height_floor("tv", 2160), (52, 52))

    def test_command_reports_and_fails(self) -> None:
        (self.root / "good.png").write_bytes(encode_png(label(NAVY, CREAM, height=14)))
        box = "0,0,66,30"
        code, output = self.run_cli("good.png", "--box", box)
        self.assertEqual(code, 0, output)
        self.assertIn("14 px", output)
        (self.root / "faint.png").write_bytes(encode_png(label(CREAM, SKY)))
        code, output = self.run_cli("faint.png", "--box", box, "--json")
        self.assertEqual(code, 1)
        self.assertEqual(len(json.loads(output)["failures"]), 1)

    def test_bad_input_fails_clearly(self) -> None:
        (self.root / "blank.png").write_bytes(encode_png([[CREAM] * 40] * 20))
        for arguments, message in (
            (("blank.png", "--box", "0,0,40,20"), "No text found"),
            (("blank.png", "--box", "30,0,40,20"), "outside"),
            (("blank.png", "--box", "wide"), "x,y,width,height"),
            (("missing.png", "--box", "0,0,1,1"), "not found"),
        ):
            with self.subTest(message), self.assertRaises(SystemExit) as raised:
                self.run_cli(*arguments)
            self.assertIn(message, str(raised.exception))


if __name__ == "__main__":
    unittest.main()
