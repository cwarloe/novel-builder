# Using a BBP story outline throughout development

A BBP story outline lays a whole book out on one page, from its opening promise to its last scene. It adapts Cliff Atkinson's Beyond Bullet Points to fiction as a true **3-3-3**:

| BBP level | In a novel | How many |
| --- | --- | --- |
| Key idea | Act | 3 |
| Explanation | Sequence | 3 in each act |
| Detail | Beat | 3 in each sequence (27 in all) |
| Contents | The chapters and scenes that carry the beat | As many as the beat needs |

The shape is fixed and the chapters are not. A beat can hold one chapter, part of one, several, or only a proposal while the book is still being planned. That keeps the structure readable while chapters are drafted, split, moved, and cut.

## The page

The outline is one table in the BBP layout:

- **Title** and **balance by act**: drafted words per act, proposed words, each act's share now and if every proposal were added, and a bar for each act.
- **The Setup**: setting, perspective, Point A, call to action, Point B, and Transition 1.
- **Three acts**. Each act shows its key idea, three sequences, three beats, and a Contents column. Each beat's contents list its chapters with their story time, place, and word count, and number each scene with a POV badge and a short label. Every chapter and scene links into the reading copy. A proposed chapter appears in a dashed box where it would go, with its story time, POV, word estimate, and review notes. A transition row closes each act.
- **Resolution**: challenge, action, and outcome, side by side.
- **Final image** and **checkpoint**.

A second page, the **reading copy**, holds the manuscript in story order. Every chapter and every scene has an anchor, and each one links back to its beat in the outline. A reader can open the outline, follow a beat to its scene, read it, and come back.

## Build it

Keep the outline as text and rebuild the page whenever the manuscript or the plan changes:

```bash
cp templates/bbp-outline.md books/<slug>/bible/bbp-outline.md   # once
python3 scripts/bbp_outline.py books/<slug>
python3 scripts/bbp_outline.py books/<slug> --relabel          # after drafting, to refresh scene openings
```

The script writes `bible/bbp-story-outline.html` (the outline) and `bible/bbp-reading-copy.html` (the reading copy). It counts words from `manuscript/`, so the balance is always the draft's actual balance. [`templates/BBP-STORY-OUTLINE.html`](../templates/BBP-STORY-OUTLINE.html) is the same page built from the empty skeleton. Copy and edit it by hand if you can't run Python. The counts then won't update themselves.

### The source file

`bible/bbp-outline.md` is plain text. [`templates/bbp-outline.md`](../templates/bbp-outline.md) explains the syntax in a comment at the top. In short:

```text
title: ...
setting: ...                     (also subtitle, audience, perspective, point_a,
                                  call_to_action, point_b, transition_in, final_image)
checkpoint: changed | drift | next

# Act 1: Key idea
transition: what Act 2 inherits

## Sequence title: one line
- Beat title: one line [part-01] [part-02 1-3] [+A]

# Resolution
challenge: ... | ...
action: ... | ...
outcome: ... | ...

# Proposals (not yet drafted)
- A | Title | Story time | POV | 2,400: purpose, review notes and votes, decision state
```

In a beat's brackets, a name is a chapter file in `manuscript/` (without `.md`). Numbers after it pick scenes (`2` or `1-3`). `+A` places proposal A. Any other bracketed text, such as `[OPTION]` or `[UNKNOWN]`, stays in the line. Chapter numbers follow the order files first appear in the outline, so moving a file renumbers the book.

### Chapter files

One chapter per file in `manuscript/`. The script reads:

- the first `# ` heading as the title (a leading `Chapter 3:` or `Part 3:` is dropped);
- the first line in *italics* as the story time and place;
- `key: value` lines right under the title as metadata (`pov: Name` sets the opening POV). They are not counted;
- `### Name` as the start of a scene in that character's POV, and `---` as a scene break.

### Scene labels

`bible/scene-labels.json` holds a short, hand-written label for each scene, keyed `file.scene` (for example `part-03.2`). `--relabel` adds every scene with its opening words. Write the labels yourself. The page shows the opening words until a label exists, and the script warns when a labeled scene's opening words change, because the label may no longer fit.

### Warnings

The script prints a warning and exits 1 when:

- a chapter file in `manuscript/` is not in the outline, or the outline names a file that doesn't exist;
- a chapter is split across beats and some of its scenes are not placed;
- a labeled scene's opening words have changed;
- a beat places a proposal that isn't listed, or a proposal line can't be read;
- the outline is not 3-3-3.

A clean build means the page matches the files. It does not mean the story works. The checkpoints below are for that.

## What the view helps you see

| View | What to record | Question it answers |
| --- | --- | --- |
| Setup and resolution | Audience, setting, perspective, starting state, call to action, end state, challenges, actions, outcomes | Does the ending answer the book the opening promised? |
| Acts, sequences, and beats | An act's dramatic job, each sequence's turn, the three beats that carry it, and the handoff into the next act | What changes here, who makes it change, and what has to happen next? |
| Contents | Chapters and scenes in story order, story time, place, POV, and measured words | Where does a turn actually happen? Which character sees it, drives it, or knows about it? |
| Revision in context | A proposal's place, the problem it would solve, review evidence, and the author's decision | What would an insert, move, merge, or cut do to the surrounding story? |
| Balance by act | Drafted and proposed words and each act's share | Where would the book gain or lose weight under the current plan? |

A proposal can make the value concrete. An editor may ask to show an event currently reported in Chapter 12. Place the proposed chapter in the beat where the event happens, note the later passage it would affect, and record which readers raised the issue. The author can then judge whether putting the event onstage earns its space or repeats a turn the draft already delivers.

## Construct the outline

1. Copy `templates/bbp-outline.md` to `books/<slug>/bible/bbp-outline.md`. Use the checkpoint line to record the manuscript revision, the update date, and the decision and review sources.
2. Write the setup and resolution from the brief and approved material. Record what changes for each lead if their starting points or outcomes differ. Mark a planned answer `[OPTION]` and an unresolved question `[UNKNOWN]`. Cite the author's decision for any locked ending, withheld revelation, protected beat, or intentional ambiguity.
3. Give each act a key idea, each sequence a turn, and each beat one change. Group beats by what causes the next development. Write each act's transition as a consequence that creates a new condition, choice, or problem. Beats can stay empty while their chapters are unwritten.
4. Place chapters and scenes in the beats they carry. Split a chapter across beats by scene number when its scenes do different jobs. Treat the draft as evidence of what is on the page. If it conflicts with locked canon, cite both locations and follow the track's contradiction rules.
5. List proposed chapters under Proposals with a stable ID, and place each one in its beat with `+ID`. Record the intended change, what it sets up or pays off, review evidence and disagreements, and an estimate if you have one (`?` if not). Record the author's decision in the book's decision record. Use these states as the manuscript changes:

   | State | In the manuscript? | Count it as |
   | --- | --- | --- |
   | Drafted, including newly written chapters | Yes | Drafted chapters and measured words |
   | Approved, unwritten | No | A proposal marked approved in its note, with estimated words |
   | Proposed | No | An optional proposal with estimated words |
   | Declined, deferred, or superseded | No | Decision history. Take it out of the Proposals list. |

   When a proposal is drafted, replace its `+ID` with the chapter file and remove its Proposals line.
6. Rebuild after inserts, cuts, moves, or drafting. The page counts drafted words from the manuscript and adds proposal estimates as a scenario ("if all added"). If two proposals compete for the same slot, keep only one listed at a time. Percentages show distribution and help start a pacing discussion. The story may call for uneven acts.

## Use it at three checkpoints

| Checkpoint | Update the outline | Discuss with the author and collaborators | Carry forward |
| --- | --- | --- | --- |
| **Beginning** | Establish the story promise, POV plan, start and intended end, the three acts' key ideas, likely turning points, and length target. Leave beats open where the story is still being discovered. | What is each lead trying to do? Which decisions are theirs? What must the opening plant? Which decisions does the next writing task depend on? | A dated baseline, open questions, and the next approved work. |
| **Middle** | Rebuild the drafted side from the actual manuscript through the latest part. Compare it with the baseline and decisions. Place remaining chapters and possible fixes as proposals in their beats. | Who carries the central question and who makes consequential choices? Where did POV, pacing, timeline, knowledge, or setup and payoff drift? Which approved departures should the rest of the outline now reflect? | A current map of the back half, decisions before dependent drafting, and flagged items for later. Repeat a smaller check at act breaks and after structural edits. |
| **End** | Reconcile the outline against the accepted manuscript after revisions. Verify order, scene placement, POV, timeline, and final counts. Resolve or explicitly defer proposals. | What happened to each opening promise and planted thread? Do the leads' actions earn the outcome and final image? Is anything left open by design? Did revisions create continuity gaps or remove needed setup? | A verified outline tied to the accepted manuscript and a record of any remaining author decisions. |

## Use it in handoffs

The drafter or collaborator updates the outline and rebuilds after accepting new pages. Before writing or reviewing a section, check its act, sequence, and beat, the previous transition, and the decisions the section depends on. At a checkpoint, summarize what changed, what may be drift, the supporting locations, and the next decision or action. If a change was authorized, cite the decision and update the outline. If two authoritative sources conflict, report both and pause dependent work.

Keep the outline beside the book's other records. The manuscript establishes what is on the page, the bible and decision records establish what the author has locked, and reviews supply evidence and proposals. The BBP view brings those together. On the conversational track, the existing midpoint synopsis serves the agent/editor format. Build or refresh it from the same chapter inventory. Keep independent cold reads independent and reconcile their findings in the outline after their reports come back.
