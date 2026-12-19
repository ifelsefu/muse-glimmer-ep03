#!/usr/bin/env python3
"""run_template.py — Run any Muse JSON agent template locally against a file or prompt."""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import requests

BASE_URL = os.getenv("MUSE_BASE_URL", "http://localhost:8000/v1")


def load_template(template_name: str, templates_dir: Path) -> dict:
    for p in sorted(templates_dir.glob("*.json")):
        if template_name in p.stem:
            return json.loads(p.read_text(encoding="utf-8"))
    raise FileNotFoundError(f"Template '{template_name}' not found in {templates_dir}")


def build_request(tpl: dict, user_input: str, model_override: str | None = None) -> dict:
    return {
        "model": model_override or os.getenv("MUSE_MODEL", tpl.get("base_model", "glimmer_1_5")),
        "messages": [
            {"role": "system", "content": tpl["system_prompt"]},
            {"role": "user", "content": user_input},
        ],
        "temperature": tpl["params"]["temperature"],
        "max_tokens": tpl["params"]["max_tokens"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a custom Muse-Glimmer agent template")
    parser.add_argument("--template", required=True, help="Template name/prefix, e.g. 01_code_reviewer")
    parser.add_argument("--input", help="Optional path to a local file to analyze")
    parser.add_argument("--prompt", default="", help="Prompt text")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    tpl = load_template(args.template, root / "templates")

    content = args.prompt
    if args.input:
        file_text = Path(args.input).read_text(encoding="utf-8")
        content = f"{args.prompt}\n\n--- FILE: {args.input} ---\n{file_text}".strip()
    if not content:
        raise SystemExit("Provide --prompt and/or --input <file>")

    resp = requests.post(f"{BASE_URL}/chat/completions", json=build_request(tpl, content), timeout=180)
    resp.raise_for_status()
    print(resp.json()["choices"][0]["message"]["content"])


if __name__ == "__main__":
    main()
