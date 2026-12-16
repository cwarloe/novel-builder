#!/usr/bin/env python3
"""Apply story-economy edit lists to a manuscript, safely.

Usage:
  python3 apply_edits.py MANUSCRIPT.md EDITS.json [EDITS2.json ...]
      [--out TRIMMED.md] [--protect PROTECT.txt] [--dry-run]

Each EDITS file is a JSON array of {"part", "old", "new", "what", "why"}.
Every "old" must occur exactly once in the manuscript as it stands when that
edit is applied. Edits that match zero or several times are skipped and
reported; nothing is guessed.

PROTECT.txt holds one protected phrase per line (blank lines and lines starting
with # are ignored). After applying, every phrase must still be present.

After applying, the script checks the seams the cuts left behind:
doubled spaces, a space before punctuation, a paragraph that starts lowercase,
an empty paragraph between headings, and unbalanced double quotes in a
paragraph.

Exit status: 0 clean, 1 if any edit was skipped, a protected phrase is gone,
or a seam check fired; 2 on bad input.
"""
import argparse
import json
import re
import sys


def words(text):
    return len(re.findall(r"\S+", text))


def load_edits(paths):
    edits = []
    for path in paths:
        try:
            with open(path, encoding="utf-8") as f:
                data = json.load(f)
        except (OSError, json.JSONDecodeError) as e:
            print(f"error: can't read {path}: {e}", file=sys.stderr)
            sys.exit(2)
        if not isinstance(data, list):
            print(f"error: {path} is not a JSON array", file=sys.stderr)
            sys.exit(2)
        for i, e in enumerate(data):
            if not isinstance(e, dict) or "old" not in e:
                print(f"error: {path}[{i}] has no 'old'", file=sys.stderr)
                sys.exit(2)
            e.setdefault("new", "")
            e["_src"] = f"{path}[{i}]"
            edits.append(e)
    return edits


def seam_problems(text):
    problems = []
    paras = re.split(r"\n\s*\n", text)
    for n, p in enumerate(paras, 1):
        s = p.strip()
        if not s:
            continue
        snippet = s[:70].replace("\n", " ")
        if not s.startswith("#") and "  " in s.replace("\n", " ").strip():
            problems.append(f"para {n}: doubled space: {snippet}")
        if re.search(r"\s[,.;:!?](?!\.)", s):
            problems.append(f"para {n}: space before punctuation: {snippet}")
        first = s.lstrip("*_>\"'“‘- ")
        if first and first[0].islower() and not s.startswith(("#", "|", "-", "*", ">")):
            problems.append(f"para {n}: starts lowercase: {snippet}")
        straight = s.count('"')
        if straight % 2 == 1:
            problems.append(f"para {n}: odd number of straight quotes: {snippet}")
        if s.count("“") != s.count("”"):
            problems.append(f"para {n}: unbalanced curly quotes: {snippet}")
    for m in re.finditer(r"^(#+ .*)\n\s*\n(#+ )", text, re.M):
        problems.append(f"empty section under heading: {m.group(1)[:70]}")
    return problems


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("manuscript")
    ap.add_argument("edits", nargs="+")
    ap.add_argument("--out", help="write the trimmed manuscript here")
    ap.add_argument("--protect", help="file of protected phrases, one per line")
    ap.add_argument("--dry-run", action="store_true", help="report only")
    args = ap.parse_args()

    try:
        with open(args.manuscript, encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"error: {e}", file=sys.stderr)
        return 2

    protect = []
    if args.protect:
        with open(args.protect, encoding="utf-8") as f:
            protect = [l.strip() for l in f if l.strip() and not l.startswith("#")]
        missing_before = [p for p in protect if p not in text]
        for p in missing_before:
            print(f"warning: protected phrase not in the manuscript before edits: {p!r}")

    before_words = words(text)
    seams_before = set(seam_problems(text))
    edits = load_edits(args.edits)
    applied, skipped = 0, []
    cut_by_part = {}

    for e in edits:
        old, new = e["old"], e["new"]
        count = text.count(old) if old else 0
        if count != 1:
            skipped.append((e["_src"], count, e.get("what", old[:60])))
            continue
        text = text.replace(old, new, 1)
        applied += 1
        part = str(e.get("part", "?"))
        cut_by_part[part] = cut_by_part.get(part, 0) + words(old) - words(new)

    after_words = words(text)
    status = 0

    print(f"Before: {before_words:,} words. After: {after_words:,} words. "
          f"Cut: {before_words - after_words:,} words in {applied} edits.")
    if cut_by_part:
        print("\nWords cut per part:")
        for part in sorted(cut_by_part, key=lambda p: (not p.isdigit(), int(p) if p.isdigit() else 0, p)):
            print(f"  {part:>4}  {cut_by_part[part]:,}")

    if skipped:
        status = 1
        print(f"\nSkipped {len(skipped)} edits (old must match exactly once):")
        for src, count, what in skipped:
            print(f"  {src}: matched {count} times: {what}")

    gone = [p for p in protect if p not in text]
    if gone:
        status = 1
        print("\nProtected phrases missing after edits:")
        for p in gone:
            print(f"  {p!r}")

    strip = lambda p: re.sub(r"^para \d+: ", "", p)
    seen = {strip(p) for p in seams_before}
    new_seams = [p for p in seam_problems(text) if strip(p) not in seen]
    if new_seams:
        status = 1
        print(f"\nSeam checks ({len(new_seams)} new since the edits):")
        for p in new_seams:
            print(f"  {p}")

    if args.out and not args.dry_run:
        with open(args.out, "w", encoding="utf-8") as f:
            f.write(text)
        print(f"\nWrote {args.out}")
    return status


if __name__ == "__main__":
    sys.exit(main())
