# Conversational track

Draft part by part with an AI collaborator in conversation, then revise from rounds of
parallel cold readers merged into one tiered review. A parallel method to the canon track;
see [`../README.md`](../README.md) for when to use which.

- [`PROCESS.md`](PROCESS.md) — the stages, in order
- [BBP story outline](../../docs/bbp-story-outline.md) — shared story map for setup, midpoint, and final reconciliation
- [`LESSONS.md`](LESSONS.md) — what the first book taught, in the author's words
- [`templates/`](templates/) — one-page brief, story bible, outline, character guardrails, decisions, running lists, editorial review, front-inserts changelog, story-economy harvest outputs
- [`prompts/`](prompts/) — collaborator, five cold readers (agent, developmental, character, continuity, sensitivity), editorial merge, story-economy harvest
- [`scripts/apply_edits.py`](scripts/apply_edits.py) — applies cut-pass edit lists safely (exact single matches, seam checks, protected phrases)
- [`scripts/count_repeats.py`](scripts/count_repeats.py) — counts watched phrases and finds repeated phrases across parts, for the five-part check

Start a book: make `books/<slug>/bible/`, copy the five bible templates
(`STORY-BIBLE`, `OUTLINE`, `CHARACTER-GUARDRAILS`, `DECISIONS`, `RUNNING-LISTS`) into it,
copy the [BBP outline source](../../templates/bbp-outline.md) to `bible/bbp-outline.md` and build
`bible/bbp-story-outline.html` from it with `scripts/bbp_outline.py` (see the [guide](../../docs/bbp-story-outline.md)),
copy `BRIEF.md` to the book's folder,
and begin at Stage 0 of `PROCESS.md`. The changes marked *hypothesis* in `PROCESS.md` are
untested; see its last section.
