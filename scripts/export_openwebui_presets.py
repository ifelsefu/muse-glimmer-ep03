#!/usr/bin/env python3
"""Bundle all JSON templates in templates/ into a single Open WebUI import file."""

from __future__ import annotations

import json
from pathlib import Path


def build_openwebui_bundle(templates_dir: Path, out_file: Path) -> list[dict]:
    bundle = []
    for path in sorted(templates_dir.glob("*.json")):
        tpl = json.loads(path.read_text(encoding="utf-8"))
        bundle.append({
            "id": tpl["id"],
            "name": tpl["name"],
            "base_model_id": tpl.get("base_model", "glimmer_1_5"),
            "meta": {
                "description": tpl["description"],
                "suggestion_prompts": [{"content": p} for p in tpl.get("starter_prompts", [])],
            },
            "params": {
                "system": tpl["system_prompt"],
                "temperature": tpl["params"]["temperature"],
                "num_ctx": tpl["params"]["num_ctx"],
            },
        })
    out_file.write_text(json.dumps(bundle, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return bundle


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    out = root / "openwebui_muse_presets.json"
    bundle = build_openwebui_bundle(root / "templates", out)
    print(f"Exported {len(bundle)} Open WebUI agent presets -> {out}")


if __name__ == "__main__":
    main()
