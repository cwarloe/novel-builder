# Tracks — two ways to build a novel with this kit

The kit now holds two methods. They share a goal (the author owns the story; the
machine never quietly invents it) and differ in how the work moves.

| | **Canon track** (the original kit) | **Conversational track** |
|---|---|---|
| Where it lives | `KERNEL.md`, `HOW-TO.md`, `templates/`, `prompts/` | [`tracks/conversational/`](conversational/) |
| Order of work | Lock canon module by module, then draft one scene ID at a time | Draft part by part in conversation, steer as you go, then revise in tiers |
| Source of truth | Locked bible files with IDs; ledger; open-questions file | A living story bible, outline and guardrails file at fixed paths, plus a decision log |
| Who reviews | Auditor mode against locked canon | Parallel cold readers, merged into one tiered editorial review |
| Best for | Books with hard continuity (time travel, multiple eras, objects that move) and authors who want to plan before prose | Character-driven books where the author finds the story by reacting to pages, and wants a full draft fast |
| Pilot | `books/the-watch/` | A contemporary new-adult novel, drafted Nov–Dec 2026 (kept private) |

## Picking one

- If you can't react to a scene until its world is fixed (dates, rules, eras), use the
  canon track.
- If you know who the people are and what hurts, and you'll know the rest when you see
  it, use the conversational track.
- You can switch mid-book. The usual switch is conversational for a first draft, then
  canon-track tools (`check_ids.py`, `voice_check.py`, the auditor's epistemic-leak and
  timeline checks) for the revision.

## What both tracks keep

- **Plausible is not canon.** A fact the author hasn't given is a question, not a guess.
- **Contradictions are reported with both locations**, never silently resolved.
- **`VOICE-TELLS.md`** applies to prose from either track.
- **Kit vs book.** Nothing story-specific goes into `tracks/` or `templates/`. Each book's
  facts live under `books/<slug>/`.
