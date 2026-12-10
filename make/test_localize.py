"""Regression test for Icon= paths in desktop launchers."""
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))
import localize


class LauncherTilesTest(unittest.TestCase):
    def test_only_theme_icon_names_are_removed(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            shell = root / "Teal-Shell"
            icons = shell / "devices/symbolic"
            icons.mkdir(parents=True)
            printer = icons / "printer.svg"
            printer.touch()
            # The old code appended .svg even to an absolute PNG path.
            logo = root / "hp_logo.png"
            logo.touch()
            outside = root / "hp_logo.png.svg"
            outside.touch()
            desktop = root / "printer.desktop"
            desktop.write_text(f"[Desktop Entry]\nIcon=printer\n[Desktop Action HP]\nIcon={logo}\n")
            with patch.object(localize.glob, "glob", side_effect=[[str(desktop)], [], []]):
                localize.keep_launchers_tiles(shell)
            self.assertFalse(printer.exists())
            self.assertTrue(logo.exists())
            self.assertTrue(outside.exists())


if __name__ == "__main__":
    unittest.main()
