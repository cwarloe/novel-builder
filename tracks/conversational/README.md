# Conversational track

Draft part by part with an AI collaborator in conversation, then revise from rounds of
parallel cold readers merged into one tiered review. A parallel method to the canon track;
see [`../README.md`](../README.md) for when to use which.

- [`PROCESS.md`](PROCESS.md) — the stages, in order
- [`LESSONS.md`](LESSONS.md) — what the first book taught, in the author's words
- [`templates/`](templates/) — story bible, outline, character guardrails, decisions, running lists, editorial review, front-inserts changelog, story-economy harvest outputs
- [`prompts/`](prompts/) — collaborator, five cold readers (agent, developmental, character, continuity, sensitivity), editorial merge, story-economy harvest
- [`scripts/apply_edits.py`](scripts/apply_edits.py) — applies cut-pass edit lists safely (exact single matches, seam checks, protected phrases)

Start a book: make `books/<slug>/bible/`, copy the five bible templates
(`STORY-BIBLE`, `OUTLINE`, `CHARACTER-GUARDRAILS`, `DECISIONS`, `RUNNING-LISTS`) into it,
and begin at Stage 0 of `PROCESS.md`. The changes marked *hypothesis* in `PROCESS.md` are
untested; see its last section.
