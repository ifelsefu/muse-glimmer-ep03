#!/usr/bin/env python3
"""batch_summarize.py — Summarize every .md/.txt file in a folder into SUMMARY_REPORT.md locally."""

from __future__ import annotations

import argparse
import os
from pathlib import Path
import requests

from run_template import build_request, load_template

BASE_URL = os.getenv("MUSE_BASE_URL", "http://localhost:8000/v1")


def main() -> None:
    parser = argparse.ArgumentParser(description="Batch summarize local notes with Muse-Glimmer")
    parser.add_argument("folder", help="Folder containing .md or .txt files")
    parser.add_argument("--out", default="SUMMARY_REPORT.md", help="Output Markdown report")
    args = parser.parse_args()

    root = Path(__file__).resolve().parent.parent
    tpl = load_template("03_meeting_and_doc_summarizer", root / "templates")
    src_dir = Path(args.folder)
    files = sorted([p for p in src_dir.iterdir() if p.suffix.lower() in (".md", ".txt")])
    if not files:
        raise SystemExit(f"No .md or .txt files found in {src_dir}")

    sections = ["# Muse Local Batch Summary Report\n"]
    for fpath in files:
        print(f"Summarizing {fpath.name}...", flush=True)
        text = fpath.read_text(encoding="utf-8")
        payload = build_request(tpl, f"Summarize this document:\n\n{text}")
        resp = requests.post(f"{BASE_URL}/chat/completions", json=payload, timeout=180)
        resp.raise_for_status()
        summary = resp.json()["choices"][0]["message"]["content"]
        sections.append(f"## {fpath.name}\n\n{summary}\n")

    Path(args.out).write_text("\n".join(sections), encoding="utf-8")
    print(f"Done! Wrote {args.out}")


if __name__ == "__main__":
    main()
