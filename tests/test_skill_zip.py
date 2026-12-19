"""Check the upload artifact against the skill directory on Windows and Unix."""
from pathlib import Path
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "codex-plugin/skills/guanxiang-divination"


class SkillPackage(unittest.TestCase):
    def test_upload_matches_skill(self):
        files = {
            p.relative_to(SKILL).as_posix(): p for p in SKILL.rglob("*")
            if p.is_file() and "__pycache__" not in p.parts and p.name != ".DS_Store"
        }
        with zipfile.ZipFile(ROOT / "downloads/guanxiang-divination.zip") as archive:
            names = [item.filename for item in archive.infolist() if not item.is_dir()]
            self.assertIn("SKILL.md", names)
            self.assertCountEqual(names, files.keys())
            for name in names:
                with self.subTest(name=name):
                    actual = archive.read(name)
                    source = files[name].read_bytes()
                    # Windows Git may check out LF files with CRLF.
                    self.assertEqual(actual, source.replace(b"\r\n", b"\n"))


if __name__ == "__main__":
    unittest.main()
