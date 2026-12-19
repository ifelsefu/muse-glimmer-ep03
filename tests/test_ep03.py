import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "python"))
sys.path.insert(0, str(ROOT / "scripts"))

import export_openwebui_presets as exp
import run_template as rt


class TestMuseEp03(unittest.TestCase):
    def test_all_four_templates_valid(self):
        tdir = ROOT / "templates"
        files = sorted(tdir.glob("*.json"))
        self.assertEqual(len(files), 4)
        for f in files:
            data = json.loads(f.read_text(encoding="utf-8"))
            for key in ("id", "name", "system_prompt", "params", "starter_prompts"):
                self.assertIn(key, data, f"Missing {key} in {f.name}")

    def test_run_template_request_builder(self):
        tpl = rt.load_template("01_code_reviewer", ROOT / "templates")
        req = rt.build_request(tpl, "def add(a, b): return a + b")
        self.assertEqual(req["messages"][0]["role"], "system")
        self.assertIn("code review", req["messages"][0]["content"].lower())
        self.assertEqual(req["temperature"], 0.2)

    def test_openwebui_export_bundle(self):
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "bundle.json"
            bundle = exp.build_openwebui_bundle(ROOT / "templates", out)
            self.assertEqual(len(bundle), 4)
            loaded = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual(loaded[0]["id"], "muse-code-reviewer")


if __name__ == "__main__":
    unittest.main()
