#!/usr/bin/env python3
"""Create a new scientific tribunal case from a claim."""

from __future__ import annotations

import argparse
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEMPLATE = ROOT / "court" / "cases" / "TEMPLATE"
CASES = ROOT / "court" / "cases"


def slugify(text: str) -> str:
    table = str.maketrans({
        "á": "a", "č": "c", "ď": "d", "é": "e", "ě": "e", "í": "i",
        "ň": "n", "ó": "o", "ř": "r", "š": "s", "ť": "t", "ú": "u",
        "ů": "u", "ý": "y", "ž": "z",
        "Á": "a", "Č": "c", "Ď": "d", "É": "e", "Ě": "e", "Í": "i",
        "Ň": "n", "Ó": "o", "Ř": "r", "Š": "s", "Ť": "t", "Ú": "u",
        "Ů": "u", "Ý": "y", "Ž": "z",
    })
    s = text.translate(table).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    words = [w for w in s.split("-") if w]
    return "-".join(words[:7]) or "novy-pripad"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("claim", nargs="+", help="Claim text")
    parser.add_argument("--slug", help="Optional case slug")
    args = parser.parse_args()
    claim = " ".join(args.claim).strip()
    slug = args.slug or slugify(claim)
    target = CASES / slug
    i = 2
    while target.exists():
        target = CASES / f"{slug}-{i}"
        i += 1
    shutil.copytree(TEMPLATE, target)
    (target / "claim.md").write_text(
        "# Tvrzeni\n\n> " + claim + "\n\n"
        "## Nastaveni\n\n"
        "- output_language: auto\n"
        "- max_reaction_rounds: 1\n"
        "- prefer_scientific_sources: true\n"
        "- require_sources_when_possible: true\n"
        "- use_podklady: true\n\n"
        "## Poznamky uzivatele\n\n",
        encoding="utf-8",
    )
    (target / "transcript.log").write_text("", encoding="utf-8")
    print(target.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
