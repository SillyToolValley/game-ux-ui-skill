import importlib.util
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / ".claude/skills/game-ui-spec/templates/build_pdf.py"


def load_script():
    spec = importlib.util.spec_from_file_location("build_pdf_under_test", SCRIPT)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class LocalLinkTests(unittest.TestCase):
    """A browser prints a relative link as a full path on the author's computer."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.swap = staticmethod(load_script()._local_links)

    def test_relative_link_keeps_only_its_text_without_a_base(self) -> None:
        self.assertEqual(self.swap('see <a href="notes/a.md">the notes</a>', None), "see the notes")

    def test_relative_link_points_at_the_base(self) -> None:
        self.assertEqual(
            self.swap('<a href="notes/a.md">x</a>', "https://example.com/docs/"),
            '<a href="https://example.com/docs/notes/a.md">x</a>',
        )

    def test_web_and_in_page_links_stay(self) -> None:
        for link in ('<a href="https://example.com/a">x</a>', '<a href="#part">x</a>', '<a href="mailto:a@example.com">x</a>'):
            self.assertEqual(self.swap(link, "https://example.com/docs"), link)

    def test_paths_on_this_computer_never_stay(self) -> None:
        for target in ("C:/work/a.md", "file:///C:/work/a.md", "/home/me/a.md"):
            self.assertEqual(self.swap(f'<a href="{target}">x</a>', "https://example.com/docs"), "x")


if __name__ == "__main__":
    unittest.main()
