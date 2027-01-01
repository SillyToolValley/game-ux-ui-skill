import contextlib
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock
from urllib.parse import urlparse
from urllib.request import url2pathname

import ui_ref_anchor
import ui_ref_cli


def png_stub(width: int, height: int) -> bytes:
    # A PNG signature plus IHDR size fields is enough for the dependency-free dimension reader.
    return b"\x89PNG\r\n\x1a\n" + b"\x00" * 8 + width.to_bytes(4, "big") + height.to_bytes(4, "big")


class AnchorWorkflowTests(unittest.TestCase):
    def setUp(self) -> None:
        self._temp = tempfile.TemporaryDirectory()
        self.root = Path(self._temp.name)
        (self.root / "hero.png").write_bytes(png_stub(1920, 1080))
        (self.root / "other.png").write_bytes(png_stub(1280, 720) + b"x")
        # Tests never launch a browser: palette extraction reports the extra as missing.
        patcher = mock.patch.object(
            ui_ref_anchor, "extract_palette", side_effect=ui_ref_anchor.BrowserUnavailable("no browser")
        )
        patcher.start()
        self.addCleanup(patcher.stop)

    def tearDown(self) -> None:
        self._temp.cleanup()

    def run_cli(self, *arguments: str) -> tuple[int, str]:
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            result = ui_ref_cli.main(["--project-root", str(self.root), *arguments])
        return result, output.getvalue()

    def add_hero(self, *extra: str) -> tuple[int, str]:
        return self.run_cli("anchor", "add", "hero.png", "--screen", "Level Up", "--game", "Study Game", *extra)

    def test_add_hero_writes_metadata_and_anatomy_template(self) -> None:
        result, output = self.add_hero("--source-url", "https://example.com/press")
        self.assertEqual(result, 0)
        folder = self.root / "ui_anchor" / "level-up"
        meta = json.loads((folder / "anchor.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["hero"]["file"], "hero.png")
        self.assertEqual((meta["hero"]["width"], meta["hero"]["height"]), (1920, 1080))
        self.assertEqual(meta["hero"]["sha256"], ui_ref_cli.file_sha256(folder / "hero.png"))
        self.assertEqual(meta["hero"]["source_url"], "https://example.com/press")
        self.assertIsNone(meta["hero"]["palette"])
        anatomy = (folder / "ANATOMY.md").read_text(encoding="utf-8")
        self.assertIn("Study Game", anatomy)
        self.assertIn("keep, change, drop", anatomy)
        self.assertIn("Palette not extracted", output)

    def test_second_hero_is_refused_without_force(self) -> None:
        self.add_hero()
        with self.assertRaises(SystemExit) as raised:
            self.run_cli("anchor", "add", "other.png", "--screen", "level-up")
        self.assertIn("already has a hero", str(raised.exception))

    def test_force_replaces_hero_and_keeps_previous_anatomy(self) -> None:
        self.add_hero()
        folder = self.root / "ui_anchor" / "level-up"
        (folder / "ANATOMY.md").write_text("my notes", encoding="utf-8")
        result, _ = self.run_cli("anchor", "add", "other.png", "--screen", "level-up", "--game", "Second", "--force")
        self.assertEqual(result, 0)
        self.assertEqual((folder / "ANATOMY.previous.md").read_text(encoding="utf-8"), "my notes")
        meta = json.loads((folder / "anchor.json").read_text(encoding="utf-8"))
        self.assertEqual(meta["hero"]["game"], "Second")
        self.assertEqual(meta["hero"]["width"], 1280)

    def test_support_needs_hero_and_borrow_and_is_capped(self) -> None:
        with self.assertRaises(SystemExit):
            self.run_cli("anchor", "add", "other.png", "--screen", "level-up", "--role", "support", "--borrow", "x")
        self.add_hero()
        with self.assertRaises(SystemExit) as raised:
            self.run_cli("anchor", "add", "other.png", "--screen", "level-up", "--role", "support")
        self.assertIn("--borrow", str(raised.exception))
        for index in range(ui_ref_anchor.MAX_SUPPORTS):
            result, _ = self.run_cli("anchor", "add", "other.png", "--screen", "level-up", "--role", "support", "--borrow", f"gap {index}")
            self.assertEqual(result, 0)
        with self.assertRaises(SystemExit) as raised:
            self.run_cli("anchor", "add", "other.png", "--screen", "level-up", "--role", "support", "--borrow", "one more")
        self.assertIn("supports", str(raised.exception))
        meta = json.loads((self.root / "ui_anchor" / "level-up" / "anchor.json").read_text(encoding="utf-8"))
        self.assertEqual([s["file"] for s in meta["supports"]], ["support-1.png", "support-2.png"])

    def test_compare_starts_numbered_rounds_with_sheet_and_critique(self) -> None:
        self.add_hero()
        (self.root / "build.png").write_bytes(png_stub(1920, 1080) + b"candidate")
        for expected in ("01", "02"):
            result, output = self.run_cli("compare", "build.png", "--screen", "level-up")
            self.assertEqual(result, 0)
            round_dir = self.root / "ui_anchor" / "level-up" / "rounds" / expected
            html = (round_dir / "compare.html").read_text(encoding="utf-8")
            self.assertIn('src="../../hero.png"', html)
            self.assertIn('src="candidate.png"', html)
            self.assertIn("Content-Security-Policy", html)
            self.assertTrue((round_dir / "critique.md").exists())
            self.assertEqual(json.loads((round_dir / "round.json").read_text(encoding="utf-8"))["round"], int(expected))
            self.assertIn(f"Round {expected}", output)

    def test_compare_flags_aspect_mismatch_and_round_cap(self) -> None:
        self.add_hero()
        (self.root / "tall.png").write_bytes(png_stub(1080, 1920))
        output = ""
        for _ in range(ui_ref_anchor.ROUND_SOFT_CAP + 1):
            _, output = self.run_cli("compare", "tall.png", "--screen", "level-up")
        self.assertIn("Aspect ratios differ", output)
        self.assertIn("exceeds the usual cap", output)

    def test_compare_refuses_what_is_not_an_image(self) -> None:
        self.add_hero()
        (self.root / "build.html").write_text("<p>hi</p>", encoding="utf-8")
        with self.assertRaises(SystemExit) as raised:
            self.run_cli("compare", "build.html", "--screen", "level-up")
        self.assertIn("ui-ref shot", str(raised.exception))
        self.assertFalse((self.root / "ui_anchor" / "level-up" / "rounds" / "01").exists())

    def test_compare_links_file_names_with_special_characters(self) -> None:
        (self.root / "shot #1 100%.png").write_bytes(png_stub(1920, 1080))
        self.run_cli("compare", "shot #1 100%.png", "--against", "hero.png", "--out", "sheet.html")
        self.assertIn('src="shot%20%231%20100%25.png"', (self.root / "sheet.html").read_text(encoding="utf-8"))

    def test_own_game_critique_skips_originality(self) -> None:
        self.assertIn("our assets, not a clone", ui_ref_anchor.critique_template("hud", 1, "x"))
        self.assertIn("your own screen", ui_ref_anchor.critique_template("hud", 1, "x", own_game=True))

    def test_ultrawide_anchor_is_shot_at_its_own_size(self) -> None:
        for size, expected in (((3440, 1440), (3440, 1440)), ((3840, 2160), (1920, 1080))):
            (self.root / "wide.png").write_bytes(png_stub(*size))
            self.run_cli("anchor", "add", "wide.png", "--screen", f"w{size[0]}", "--own-game")
            (self.root / "b.html").write_text("<p>hi</p>", encoding="utf-8")
            with mock.patch.object(ui_ref_anchor, "take_screenshot") as shot:
                shot.side_effect = lambda url, out, *rest: (out.parent.mkdir(parents=True, exist_ok=True), out.write_bytes(png_stub(*size)))
                self.run_cli("shot", "b.html", "--screen", f"w{size[0]}")
            self.assertEqual(shot.call_args.args[2], expected)

    def test_compare_escapes_game_title(self) -> None:
        self.run_cli("anchor", "add", "hero.png", "--screen", "hud", "--game", "<script>alert(1)</script>")
        (self.root / "build.png").write_bytes(png_stub(1920, 1080))
        self.run_cli("compare", "build.png", "--screen", "hud")
        html = (self.root / "ui_anchor" / "hud" / "rounds" / "01" / "compare.html").read_text(encoding="utf-8")
        self.assertNotIn("<script>alert(1)</script>", html)

    def test_adhoc_compare_requires_output_inside_project(self) -> None:
        with self.assertRaises(SystemExit):
            self.run_cli("compare", "hero.png", "--against", "other.png", "--out", "../outside.html")
        result, _ = self.run_cli("compare", "hero.png", "--against", "other.png", "--out", "review/sheet.html")
        self.assertEqual(result, 0)
        html = (self.root / "review" / "sheet.html").read_text(encoding="utf-8")
        self.assertIn('src="../other.png"', html)
        self.assertIn('src="../hero.png"', html)

    def test_show_reports_anatomy_progress(self) -> None:
        self.add_hero()
        _, output = self.run_cli("anchor", "show")
        self.assertIn("level-up", output)
        self.assertIn("TODO left", output)
        (self.root / "ui_anchor" / "level-up" / "ANATOMY.md").write_text("done", encoding="utf-8")
        _, output = self.run_cli("anchor", "show", "--screen", "level-up")
        self.assertIn("anatomy: complete", output)

    def test_missing_anchor_and_bad_inputs_fail_clearly(self) -> None:
        with self.assertRaises(SystemExit) as raised:
            self.run_cli("compare", "hero.png", "--screen", "nope")
        self.assertIn("No anchor registered", str(raised.exception))
        with self.assertRaises(SystemExit):
            self.run_cli("anchor", "add", "missing.png", "--screen", "hud")
        (self.root / "notes.txt").write_text("x", encoding="utf-8")
        with self.assertRaises(SystemExit):
            self.run_cli("anchor", "add", "notes.txt", "--screen", "hud")
        with self.assertRaises(SystemExit):
            ui_ref_anchor.parse_viewport("wide")
        self.assertEqual(ui_ref_anchor.parse_viewport("1280x800"), (1280, 800))

    def test_browser_commands_explain_missing_extra(self) -> None:
        (self.root / "build.html").write_text("<p>hi</p>", encoding="utf-8")
        with mock.patch.object(ui_ref_anchor, "_with_page", side_effect=ui_ref_anchor.BrowserUnavailable("install the browser extra")):
            for command in (("shot", "build.html", "--out", "a.png"), ("audit", "build.html")):
                with self.assertRaises(SystemExit) as raised:
                    self.run_cli(*command)
                self.assertIn("install the browser extra", str(raised.exception))

    def test_audit_turns_raw_measurements_into_findings(self) -> None:
        raw = {
            "texts": 3, "small": [{"el": "div", "text": "HP", "size": 14}], "near": [], "contrast": [],
            "contrastUnknown": 2, "unsafe": [], "clipped": [], "targets": [], "interactive": 1, "focused": None,
            "pageOverflow": False, "viewport": [1920, 1080], "sizes": {"14": 1, "30": 2},
        }
        (self.root / "build.html").write_text("<p>hi</p>", encoding="utf-8")
        with mock.patch.object(ui_ref_anchor, "_with_page", return_value=raw):
            report = ui_ref_anchor.run_check("file:///x", "tv", (3840, 2160), 0, {})
            result, output = self.run_cli("audit", "build.html", "--platform", "tv")
        self.assertEqual(report["thresholds"]["minText"], 52)
        self.assertEqual({f["rule"] for f in report["failures"]}, {"text-size", "initial-focus"})
        self.assertTrue(any("over images" in line for line in report["not_assessed"]))
        self.assertEqual(result, 1)
        self.assertIn("FAIL text-size", output)
        self.assertIn("NOT ASSESSED", output)

    def test_second_round_offers_the_previous_candidate(self) -> None:
        self.add_hero()
        (self.root / "build.png").write_bytes(png_stub(1920, 1080))
        for _ in range(2):
            self.run_cli("compare", "build.png", "--screen", "level-up")
        rounds = self.root / "ui_anchor" / "level-up" / "rounds"
        self.assertNotIn('data-toggle="previous"', (rounds / "01" / "compare.html").read_text(encoding="utf-8"))
        self.assertIn('src="../01/candidate.png"', (rounds / "02" / "compare.html").read_text(encoding="utf-8"))
        critique = (rounds / "02" / "critique.md").read_text(encoding="utf-8")
        self.assertIn("closer to the anchor than round 01", critique)
        self.assertIn("Best round so far", critique)

    def test_unusable_previous_round_does_not_stop_the_next(self) -> None:
        self.add_hero()
        (self.root / "build.png").write_bytes(png_stub(1920, 1080))
        rounds = self.root / "ui_anchor" / "level-up" / "rounds"
        self.run_cli("compare", "build.png", "--screen", "level-up")
        for number, content in ((2, "{}"), (3, "not json"), (4, None)):
            last = rounds / f"{number - 1:02d}"
            (last / "round.json").write_text(content, encoding="utf-8") if content else (last / "candidate.png").unlink()
            with self.subTest(content):
                result, output = self.run_cli("compare", "build.png", "--screen", "level-up")
                self.assertEqual(result, 0)
                self.assertIn("no Previous toggle", output)
                self.assertNotIn('data-toggle="previous"', (rounds / f"{number:02d}" / "compare.html").read_text(encoding="utf-8"))
                self.assertIn("was not compared", (rounds / f"{number:02d}" / "critique.md").read_text(encoding="utf-8"))

    def test_round_that_lost_its_record_is_not_overwritten(self) -> None:
        self.add_hero()
        (self.root / "build.png").write_bytes(png_stub(1920, 1080))
        self.run_cli("compare", "build.png", "--screen", "level-up")
        first = self.root / "ui_anchor" / "level-up" / "rounds" / "01"
        (first / "round.json").unlink()
        (self.root / "build.png").write_bytes(png_stub(1280, 720))
        self.run_cli("compare", "build.png", "--screen", "level-up")
        self.assertEqual((first / "candidate.png").read_bytes(), png_stub(1920, 1080))
        self.assertTrue((first.parent / "02" / "round.json").is_file())

    def test_own_finished_screen_keeps_its_look(self) -> None:
        (self.root / "shop.png").write_bytes(png_stub(1920, 1080))
        self.run_cli("anchor", "add", "shop.png", "--screen", "lobby", "--game", "Ours", "--own-game", "--no-palette")
        anatomy = (self.root / "ui_anchor" / "lobby" / "ANATOMY.md").read_text(encoding="utf-8")
        self.assertIn("| Palette | TODO | TODO | Keep |", anatomy)
        self.assertNotIn("Change everything", anatomy)

    def test_screen_reader_labels_are_a_warning_not_clipped_text(self) -> None:
        raw = {
            "texts": 0, "small": [], "near": [], "contrast": [], "contrastUnknown": 0, "unsafe": [], "clipped": [],
            "unseen": [{"el": "span.sr", "text": "Lobby"}], "targets": [], "interactive": 1, "focused": None,
            "pageOverflow": False, "viewport": [1920, 1080], "sizes": {},
        }
        with mock.patch.object(ui_ref_anchor, "_with_page", return_value=raw):
            report = ui_ref_anchor.run_check("file:///x", "desktop", (1920, 1080), 0, {})
        self.assertEqual(report["failures"], [])
        self.assertEqual([w["rule"] for w in report["warnings"]], ["text-not-seen"])

    def test_handheld_floor_follows_resolution(self) -> None:
        raw = {
            "texts": 0, "small": [], "near": [], "contrast": [], "contrastUnknown": 0, "unsafe": [], "clipped": [],
            "targets": [], "interactive": 0, "focused": None, "pageOverflow": False, "viewport": [0, 0], "sizes": {},
        }
        with mock.patch.object(ui_ref_anchor, "_with_page", return_value=raw):
            small = ui_ref_anchor.run_check("file:///x", "handheld", (1280, 720), 0, {})["thresholds"]
            deck = ui_ref_anchor.run_check("file:///x", "handheld", (1280, 800), 0, {})["thresholds"]
            full_hd = ui_ref_anchor.run_check("file:///x", "handheld", (1920, 1080), 0, {})["thresholds"]
        self.assertEqual((small["minText"], small["warnText"]), (12, 16))
        self.assertEqual((deck["minText"], deck["warnText"]), (12, 16))
        self.assertEqual((full_hd["minText"], full_hd["warnText"]), (19, 24))

    def test_stress_text_adds_a_failure(self) -> None:
        clean = {"failures": [], "warnings": [], "not_assessed": ["x"], "platform_label": "PC", "text_sizes": {},
                 "text_elements": 1, "interactive_elements": 0}
        spilled = {"expanded": 4, "spilled": [{"el": "button", "text": "PLAY", "length": 4, "tested": 8}]}
        (self.root / "build.html").write_text("<p>hi</p>", encoding="utf-8")
        with mock.patch.object(ui_ref_anchor, "run_check", return_value=clean), \
                mock.patch.object(ui_ref_anchor, "run_stress", return_value=spilled):
            result, output = self.run_cli("audit", "build.html", "--stress-text")
        self.assertEqual(result, 1)
        self.assertIn("FAIL text-expansion", output)


class BrowserTests(unittest.TestCase):
    """What only a real browser can show. Skipped where none is installed."""

    @classmethod
    def setUpClass(cls) -> None:
        try:
            ui_ref_anchor._with_page((200, 200), lambda page: None)
        except Exception as exc:
            raise unittest.SkipTest(f"no browser: {exc}")

    def page(self, body: str) -> str:
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        path = Path(temp.name) / "page.html"
        path.write_text(f"<!doctype html><meta charset=utf-8><style>body{{margin:0;font:20px Arial;background:#fff;color:#000}}button{{font:inherit}}</style>{body}", encoding="utf-8")
        return path.as_uri()

    def test_compare_sheet_shows_each_image_in_its_place(self) -> None:
        def flat(color: str) -> str:
            return f"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='400' height='200'%3E%3Crect width='400' height='200' fill='{color}'/%3E%3C/svg%3E"

        url = self.page("")
        Path(url2pathname(urlparse(url).path)).write_text(ui_ref_anchor.compare_html(
            "t", flat("red"), flat("blue"), "a", "c", None, None, "", previous_src=flat("lime")), encoding="utf-8")
        on_top = """() => { const f = document.querySelector('figure.b .frame').getBoundingClientRect();
            return document.elementsFromPoint(f.x + f.width * .45, f.y + f.height * .8).filter(e => e.tagName === 'IMG').map(e => e.className); }"""

        def work(page):
            page.goto(url)
            seen = [page.evaluate(on_top)]
            page.locator("label", has_text="Previous").click()
            seen.append(page.evaluate(on_top))
            page.click("button[data-mode=overlay]")
            seen.append(page.evaluate(on_top))
            seen.append(page.evaluate("() => getComputedStyle(document.querySelector('.prev')).opacity"))
            return seen

        self.assertEqual(ui_ref_anchor._with_page((1000, 700), work), [["top"], ["prev"], ["prev", "under"], "0.5"])

    def test_stress_text_finds_what_leaves_a_fixed_box(self) -> None:
        box = "width:84px;height:30px;white-space:nowrap;"
        url = self.page(f"""
            <button id=fixed style="{box}padding:0">JOIN</button>
            <div style="display:flex;{box}"><span id=flex style="flex:none">JOIN</span></div>
            <div style="position:relative;{box}"><b id=placed style="position:absolute;left:0">JOIN</b></div>
            <button id=short style="width:34px;padding:0">OK</button>
            <div style="overflow:hidden;width:84px;height:16px"><span id=tall style="display:inline-block;line-height:22px;margin-top:-3px;white-space:nowrap">JOIN</span></div>
            <button id=roomy style="width:300px">JOIN</button>
            <div id=grows style="display:inline-block">JOIN</div>
            <button id=hidden style="{box}padding:0;visibility:hidden">JOIN</button>
            <button id=logo translate=no style="{box}padding:0">JOIN</button>""")
        found = ui_ref_anchor.run_stress(url, (800, 600), 0)
        self.assertEqual({item["el"] for item in found["spilled"]}, {"button#fixed", "span#flex", "b#placed", "button#short", "span#tall"})

    def test_contrast_just_under_the_floor_fails(self) -> None:
        report = ui_ref_anchor.run_check(self.page("<p style='color:#e70078'>Almost</p>"), "desktop", (1920, 1080), 0, {})
        self.assertEqual([(item["ratio"], item["need"]) for finding in report["failures"] for item in finding["items"]], [(4.49, 4.5)])

    def test_only_real_screen_reader_text_is_excused(self) -> None:
        hidden = "position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)"
        url = self.page(f"""<span id=reader style="{hidden}"><i id=nested style="font-size:8px">Nested</i></span>
            <div id=crushed style="width:1px;height:1px;overflow:hidden">Crushed</div><div style="display:none"><span style="{hidden}">Off</span></div><p>Fine</p>""")
        report = ui_ref_anchor.run_check(url, "desktop", (800, 600), 0, {})
        rules = {finding["rule"]: [item["el"] for item in finding["items"]] for finding in report["failures"] + report["warnings"]}
        self.assertEqual(rules.get("text-not-seen"), ["i#nested"])
        self.assertEqual(rules.get("clipped-text"), ["div#crushed"])


if __name__ == "__main__":
    unittest.main()
