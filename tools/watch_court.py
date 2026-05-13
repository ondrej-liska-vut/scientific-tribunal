#!/usr/bin/env python3
"""Watch the latest or selected scientific tribunal transcript."""

from __future__ import annotations

import argparse
import os
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "court" / "cases"


def norm(s: str) -> str:
    table = str.maketrans({
        "á": "a", "č": "c", "ď": "d", "é": "e", "ě": "e", "í": "i",
        "ň": "n", "ó": "o", "ř": "r", "š": "s", "ť": "t", "ú": "u",
        "ů": "u", "ý": "y", "ž": "z",
        "Á": "a", "Č": "c", "Ď": "d", "É": "e", "Ě": "e", "Í": "i",
        "Ň": "n", "Ó": "o", "Ř": "r", "Š": "s", "Ť": "t", "Ú": "u",
        "Ů": "u", "Ý": "y", "Ž": "z",
    })
    return s.translate(table).lower().replace("_", "-").strip("/ ")


def cases() -> list[Path]:
    if not CASES.exists():
        return []
    return [p for p in CASES.iterdir() if p.is_dir() and p.name != "TEMPLATE"]


def pick_case(query: str | None) -> Path | None:
    all_cases = cases()
    if not all_cases:
        return None
    if query:
        q = norm(query)
        for p in all_cases:
            if norm(p.name) == q:
                return p
        for p in all_cases:
            if q in norm(p.name) or norm(p.name) in q:
                return p
        # cheap similarity: count shared tokens/chars
        def score(p: Path) -> tuple[int, float]:
            name = norm(p.name)
            common = len(set(q.split("-")) & set(name.split("-")))
            chars = len(set(q) & set(name)) / max(1, len(set(q) | set(name)))
            return common, chars
        best = max(all_cases, key=score)
        if score(best)[0] > 0 or score(best)[1] > 0.45:
            return best
        return None
    with_logs = []
    for p in all_cases:
        log = p / "transcript.log"
        if log.exists():
            with_logs.append((log.stat().st_mtime, p))
    if with_logs:
        return max(with_logs)[1]
    return max(all_cases, key=lambda p: p.stat().st_mtime)


def follow(path: Path) -> None:
    print(f"[watch_court] Watching: {path}", flush=True)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.touch(exist_ok=True)
    with path.open("r", encoding="utf-8", errors="replace") as f:
        f.seek(0, os.SEEK_END)
        while True:
            line = f.readline()
            if line:
                print(line, end="", flush=True)
            else:
                time.sleep(0.25)


def main() -> int:
    parser = argparse.ArgumentParser(description="Watch a scientific tribunal transcript.")
    parser.add_argument("--case", dest="case", help="Case slug or approximate case name")
    parser.add_argument("--list", action="store_true", help="List known cases")
    args = parser.parse_args()

    if args.list:
        all_cases = cases()
        if not all_cases:
            print("No cases found.")
            return 0
        for p in sorted(all_cases):
            print(p.name)
        return 0

    case_dir = pick_case(args.case)
    if not case_dir:
        print("[watch_court] No matching case found.", file=sys.stderr)
        print("[watch_court] Create a case first or run: python tools/watch_court.py --list", file=sys.stderr)
        return 2

    follow(case_dir / "transcript.log")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
