import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "skills" / "ux-copy" / "scripts" / "validate_i18n.py"
FIXTURES = Path(__file__).resolve().parent / "fixtures"


def run_validator(*args):
    return subprocess.run(
        [sys.executable, str(SCRIPT), *[str(arg) for arg in args]],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


class ValidateI18nTest(unittest.TestCase):
    def test_valid_translation_passes(self):
        result = run_validator(FIXTURES / "base.json", FIXTURES / "edited-ok.json")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS:", result.stdout)

    def test_renamed_placeholder_fails(self):
        result = run_validator(FIXTURES / "base.json", FIXTURES / "edited-bad-placeholder.json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("placeholders changed at greeting", result.stdout)

    def test_template_literal_braces_change_fails(self):
        result = run_validator(FIXTURES / "base.json", FIXTURES / "edited-bad-template.json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("[template]", result.stdout)

    def test_select_branch_rename_fails(self):
        result = run_validator(FIXTURES / "base.json", FIXTURES / "edited-bad-select.json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("[icu_select]", result.stdout)

    def test_vi_plural_only_other_passes(self):
        result = run_validator(
            FIXTURES / "base-vi.json", FIXTURES / "edited-vi-plural.json", "--locale", "vi"
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertNotIn("WARN:", result.stdout)

    def test_vi_plural_extra_one_warns(self):
        result = run_validator(FIXTURES / "base.json", FIXTURES / "edited-ok.json", "--locale", "vi")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("WARN: vi plural at items", result.stdout)

    def test_en_plural_missing_one_warns(self):
        result = run_validator(FIXTURES / "edited-en-plural.json", "--locale", "en")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("WARN: en plural at items", result.stdout)

    def test_plural_branch_change_fails(self):
        result = run_validator(FIXTURES / "base.json", FIXTURES / "edited-vi-plural.json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("placeholders changed at items [icu_plural]", result.stdout)

    def test_single_file_mode_passes(self):
        result = run_validator(FIXTURES / "edited-ok.json", "--locale", "vi")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS: valid JSON | 7 keys", result.stdout)
        self.assertIn("WARN: vi plural at items", result.stdout)

    def test_duplicate_keys_fail(self):
        result = run_validator(FIXTURES / "duplicate.json")
        self.assertEqual(result.returncode, 1)
        self.assertIn("duplicate key: title", result.stdout)

    def test_missing_key_fails(self):
        with self.subTest("key removal"):
            import json
            import tempfile

            data = json.loads((FIXTURES / "edited-ok.json").read_text(encoding="utf-8"))
            del data["price"]
            with tempfile.NamedTemporaryFile("w", suffix=".json", encoding="utf-8", delete=False) as handle:
                json.dump(data, handle, ensure_ascii=False)
                temp_path = Path(handle.name)
            try:
                result = run_validator(FIXTURES / "base.json", temp_path)
            finally:
                temp_path.unlink(missing_ok=True)
            self.assertEqual(result.returncode, 1)
            self.assertIn("missing key after edit: price", result.stdout)


if __name__ == "__main__":
    unittest.main()
