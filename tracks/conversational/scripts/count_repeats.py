#!/usr/bin/env python3
"""Count repeated lines, phrases and tics across a book's parts, so the five-part
check in Stage 3 uses counts instead of memory.

Usage:
  python3 count_repeats.py PART.md [PART2.md ...]
      [--watch WATCH.txt] [--min-words 3] [--max-words 6] [--min-count 4] [--top 25]

Two reports:

1. Watched phrases: one phrase per line in WATCH.txt (blank lines and lines starting
   with # are ignored), e.g. tics and repeated lines from running-lists.md. Each gets a
   total and the parts it appears in. Matching ignores case.
2. Repeated phrases the script finds on its own: word runs of --min-words to
   --max-words words that occur at least --min-count times across the parts, longest
   first, with the parts they occur in. Runs made only of very common words are left
   out. A shorter run is dropped when it is part of a longer run with the same count.

It counts; it doesn't judge. A refrain repeated on purpose will show up too. Decide
what's a tic in running-lists.md.

Exit status: 0, or 2 on bad input.
"""
import argparse
import re
import sys
from collections import defaultdict

COMMON = set("""a an the and or but so of to in on at by for with from as is was were be been
it its he she they them his her their him i you we me my your our this that these those
there then than not no if had has have do did does just up out into over about all
""".split())

WORD = re.compile(r"[A-Za-z']+")


def part_label(path):
    name = path.rsplit("/", 1)[-1]
    m = re.search(r"(\d+)", name)
    if not m:
        return name
    return m.group(1).lstrip("0") or "0"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("parts", nargs="+")
    ap.add_argument("--watch")
    ap.add_argument("--min-words", type=int, default=3)
    ap.add_argument("--max-words", type=int, default=6)
    ap.add_argument("--min-count", type=int, default=4)
    ap.add_argument("--top", type=int, default=25)
    a = ap.parse_args()
    if a.min_words < 2 or a.max_words < a.min_words:
        print("--min-words must be at least 2 and no more than --max-words", file=sys.stderr)
        return 2

    texts = {}
    for p in a.parts:
        try:
            with open(p, encoding="utf-8") as f:
                texts[part_label(p)] = f.read()
        except OSError as e:
            print(f"can't read {p}: {e}", file=sys.stderr)
            return 2

    if a.watch:
        try:
            with open(a.watch, encoding="utf-8") as f:
                watch = [l.strip() for l in f if l.strip() and not l.lstrip().startswith("#")]
        except OSError as e:
            print(f"can't read {a.watch}: {e}", file=sys.stderr)
            return 2
        print("Watched phrases:")
        for phrase in watch:
            pat = re.compile(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)", re.IGNORECASE)
            where = {lab: len(pat.findall(t)) for lab, t in texts.items()}
            where = {k: v for k, v in where.items() if v}
            total = sum(where.values())
            parts = ", ".join(f"{k}({v})" if v > 1 else k for k, v in where.items())
            print(f"  {total:>4}  {phrase}" + (f"  — parts {parts}" if parts else ""))
        print()

    counts = defaultdict(int)
    parts_of = defaultdict(set)
    for lab, t in texts.items():
        words = [w.lower().strip("'") for w in WORD.findall(t)]
        for n in range(a.min_words, a.max_words + 1):
            for i in range(len(words) - n + 1):
                gram = tuple(words[i:i + n])
                if all(w in COMMON for w in gram):
                    continue
                counts[gram] += 1
                parts_of[gram].add(lab)

    found = {g: c for g, c in counts.items() if c >= a.min_count}
    # drop a run that sits inside a longer run with the same count
    keep = []
    for g, c in sorted(found.items(), key=lambda x: (-len(x[0]), -x[1])):
        s = " ".join(g)
        if any(c == kc and f" {s} " in f" {ks} " for ks, kc in keep):
            continue
        keep.append((s, c))
    keep.sort(key=lambda x: (-x[1], -len(x[0])))

    print(f"Repeated phrases ({a.min_words}–{a.max_words} words, {a.min_count}+ times):")
    if not keep:
        print("  none")
    for s, c in keep[:a.top]:
        g = tuple(s.split())
        parts = sorted(parts_of[g], key=lambda p: (not p.isdigit(), int(p) if p.isdigit() else 0, p))
        print(f"  {c:>4}  {s}  — parts {', '.join(parts)}")
    if len(keep) > a.top:
        print(f"  … {len(keep) - a.top} more (raise --top to see them)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
