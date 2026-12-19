# Conversational track — process

A parallel way to write a novel with an AI collaborator. The author steers in chat, the
AI drafts part by part, and quality comes from rounds of independent cold readers whose
reports are merged into one tiered revision plan that the author decides on.

It was worked out on a full first draft (33 parts, about 103,000 words) and a first
revision cycle in Nov–Dec 2026. The lessons behind each stage are in
[`LESSONS.md`](LESSONS.md).

The author owns every story fact here too. What changes from the canon track is timing:
facts get decided in conversation as the draft reaches them, and they are written down
the moment they're decided.

---

## The files

Keep one folder per book, `books/<slug>/`, with these files at **fixed paths**. Overwrite
them; never make "v2" or "final" copies. Every session starts from `BRIEF.md`, then
reads the files it points to.

| File | Template | What it holds |
|---|---|---|
| `bible/story-bible.md` | [`STORY-BIBLE.md`](templates/STORY-BIBLE.md) | Premise, voice rules, characters, places, objects, timeline, content boundaries, decided backstory |
| `bible/bbp-story-outline.html` | [BBP template](../../templates/BBP-STORY-OUTLINE.html) | Shared act, sequence, chapter, and scene map. Draft status, proposals, and length by act. See the [construction and checkpoint guide](../../docs/bbp-story-outline.md). |
| `bible/outline.md` | [`OUTLINE.md`](templates/OUTLINE.md) | Logline, themes, part-by-part table, ending decision, **Flagged for revision** |
| `bible/character-guardrails.md` | [`CHARACTER-GUARDRAILS.md`](templates/CHARACTER-GUARDRAILS.md) | Global anti-drift rules and, per character, voice, blind spot, edges, never, drift warning |
| `bible/decisions.md` | [`DECISIONS.md`](templates/DECISIONS.md) | Every choice the author made, dated, in their words; and, kept apart, the calls the AI made on its own for the author to confirm |
| `bible/running-lists.md` | [`RUNNING-LISTS.md`](templates/RUNNING-LISTS.md) | Promises made, repeated lines, verbal tics; checked about every five parts |
| `manuscript/part-NN.md` and `manuscript/manuscript.md` | — | One file per part, plus the rebuilt whole |
| `reviews/` | [`EDITORIAL-REVIEW.md`](templates/EDITORIAL-REVIEW.md) | Each reader's full report, and the merged review for each round |
| `revisions/` | [`INSERTS-CHANGELOG.md`](templates/INSERTS-CHANGELOG.md), [`STORY-ECONOMY.md`](templates/STORY-ECONOMY.md) | Before/after logs and cut-pass outputs |
| `BRIEF.md` | [`BRIEF.md`](templates/BRIEF.md) | One page every session starts from: where the book is, what's next, recent decisions, open questions |

If your AI can't write into the place the files live (for example a chat project with
read-only knowledge files), have it produce the updated file whole and re-upload it.
Never let two copies drift.

---

## Stage 0 — Intake

Start from whatever exists: a raw chat transcript, voice-app dialogue, notes, an old draft.

1. Turn it into clean prose in one POV, in the original order. Remove app artifacts
   (timers, speaker tags, typos). Collapse loops where the same exchange repeats.
2. Start `story-bible.md` from what the source actually says.
3. List what the source never says (ages, where, when, who knows what) as **questions to
   the author**. Do not fill them. A missing age is `[UNKNOWN]`, not "probably twenty."

## Stage 0.5 — Setup before Part 1 *(hypothesis, to test on book two)*

A one-time step before any part is drafted. Most of book one's rework traced back to
things that could have been settled here.

1. **A voice sample for each main character.** A few lines of them talking under pressure,
   plus what they would never say. Get the author's reaction before Part 1, and write the
   result as that character's first entry in `character-guardrails.md`. The usual failure
   it heads off: a confidant who talks like a therapist, an older relative who talks like
   a stereotype of his generation.
2. **The hard facts.** A timeline with every main character's age at each key event, and
   any medical, legal or technical detail the story leans on, checked against a real
   source. Write them into the bible's Timeline and a **Facts checked** line. Anything the
   author hasn't decided is `[UNKNOWN]` and goes on the questions list. The same holds
   mid-draft: settle ages and dates before writing any new backstory scene, not after.
3. **The target length.** Set the finished book's length with the author (for example
   90–95k words) and write it in the outline's status line. It's the target after the
   harvest, not a cap on the draft: the draft is expected to run long.

4. **The beginning BBP checkpoint.** Start `bible/bbp-story-outline.html` with the story
   promise, each lead’s starting point, the intended end, and the act jobs you can
   identify. Mark tentative beats and unknowns. Record the target and the decisions
   Part 1 depends on. Update the setup when the author agrees on the premise in Stage 1.

## Stage 1 — Premise and voice calibration

1. Agree on the premise, logline and the one thing the book is *not* about. Write both
   into the bible.
2. Draft the first 3–4 short parts quickly. Their job is to let the author react.
3. Expect the first reactions to be about voice: too clinical, too sanitized, too
   preachy, characters who talk like counselors. Turn each reaction into a **voice rule**
   in the bible, in the author's words, and redraft the opening until it stops drawing
   that note.
4. Set **content boundaries** early as hard rules (what is never on the page, what stays
   a one-sentence offstage fact). Write them in the bible with the exact wording to use.

## Stage 2 — Talk before drafting

When the author raises a question about theme, structure or a character's history:

1. Don't draft yet. Brainstorm two or three options, say how you're thinking, and
   recommend one.
2. Push back on tropes and on choices that would undercut the book's own argument, and
   offer the gentler alternative alongside the risky one.
3. Keep talking until the author says it's clear. Then write the decision into
   `decisions.md` and the bible, and only then draft.

## Stage 3 — Draft part by part

For each part:

1. Read the bible, outline, guardrails and the previous part.
2. Draft full scenes with ordinary life in them (errands, food, work, interruptions), not
   quick snippets. Each scene needs opposing objectives: two people who want different
   things in the same room.
3. Deliver the part as its own file and rebuild `manuscript.md`.
4. Update the bible with every new fact the part created (names, dates, objects, who
   knows what). Update the outline row and the BBP chapter and scene entries from the
   accepted draft.
5. When the author gives a note that's for later ("flag this, keep going"), add it to
   **Flagged for revision** in the outline and keep drafting. Don't stop the draft to
   polish.
6. Add to `running-lists.md` as you go: every promise the text makes to the reader (a
   question raised, an object planted, "I'll tell you later"), every line a character
   repeats, and the narrator's habits. **About every five parts**, check the lists: which
   promises are still open, which lines have spread to characters who never heard them,
   which tics are piling up. Report it to the author in a line or two, fix what the next
   parts depend on, and flag the rest. *(Hypothesis, to test on book two.)*
   Count with [`scripts/count_repeats.py`](scripts/count_repeats.py), not from memory.
   At the same check, fill in the **guardrail checklist** in `running-lists.md` for each
   main character, so the author can see it rather than trust a silent self-check.
7. Log every call you make without the author (a name, a small fact, a choice between
   two readings) in the **AI's calls** section of `decisions.md`, so the author can
   confirm or overturn it. Never mix it with the author's own decisions.

### At each act break *(hypothesis, to test on book two)*

The scene-by-scene checks can't see drift across a whole act. At each act break, read the
act's BBP rows and transition against the previous checkpoint and answer in a few lines
to the author:

- **Who carries the argument?** Are the leads the ones arguing the book's question, or
  have secondary characters started arguing it for them?
- **Who decides?** Are the leads still making the choices that move the story, or are
  things being decided for them?
- **Against the decisions file:** anything that looks like drift but matches a decision in
  `decisions.md` (something withheld on purpose, a slow arc the author chose) is not
  drift. Say so, and leave it.

Fix in the next act what the author agrees with; flag the rest for revision.

Draft generously. Scenes can run long with ordinary life and backstory in them; the
harvest in Stage 12 takes the excess out and keeps it in the bible.

## Stage 4 — Midpoint outline

Run the midpoint BBP checkpoint against the current manuscript and the opening baseline.
Refresh the scene inventory, identify drift and approved departures, and place options for
the back half in story order. Review unresolved setups, POV and agency, and projected act
length. Record which choices the author needs to make before dependent scenes are drafted.

Around the middle, write a synopsis and chapter outline in the form an agent or editor
would expect: logline, premise, themes, a table of parts with one-line summaries, and the
projected remaining parts. Decide the **ending type** with the author (open, closed,
ambiguous) and the **final image**: what the reader sees last, and what is kept from the
reader on purpose. Write both down, so a later reader who wants the hidden thing shown
is checked against the author's choice. Use the BBP chapter inventory to prepare the
synopsis and check the rest of the draft against the author’s recorded decisions.

## Stage 5 — Mid-draft editorial review

Run two cold readers in parallel on the draft so far: a **literary agent**
([`reader-agent.md`](prompts/reader-agent.md)) and a **developmental and line editor**
([`reader-developmental.md`](prompts/reader-developmental.md)). Merge them with
[`editorial-merge.md`](prompts/editorial-merge.md) into: verdicts, where both agree (high
confidence), reader-specific notes, continuity errors, a **Protect** list, and a plan split
into *fix now, because the back half depends on it* and *fix after the full draft*.

The author decides the "fix now" items before drafting continues.

## Stage 6 — Character guardrails

Run a character audit ([`reader-character.md`](prompts/reader-character.md)) and turn it
into `character-guardrails.md`: a few global rules, then one short entry per character
with **voice, blind spot, edges, never, drift warning**. From here on, check every new
scene against it before delivering. The guardrails exist because characters drift toward
being wise, calm and right.

## Stage 7 — Front inserts

When a late arc turns out to need setup that isn't there (a skill, a habit, a history),
don't explain it where it pays off. Go back and seed it with small inserts in earlier
parts. Log every insert in an [`INSERTS-CHANGELOG.md`](templates/INSERTS-CHANGELOG.md) with
**NEW** text and **BEFORE / AFTER** for changes, part by part, so the author can review
them in one place. Write the inserts *before* the late parts that lean on them.

## Stage 8 — Finish the draft

Keep going to the end. Line-level polish waits.

## Stage 9 — Round one: four cold readers

On the complete draft, run four readers **in parallel**, each reading every line and
writing a full report to `reviews/round1-<lens>.md`:

| Reader | Prompt | Lens |
|---|---|---|
| Developmental | [`reader-developmental.md`](prompts/reader-developmental.md) | Shape, pacing, setups and payoffs, repetition, POV balance, ranked problems, cut table |
| Character | [`reader-character.md`](prompts/reader-character.md) | Guardrail breaks, mentors who are never wrong, lines that migrate between characters, voices that merge |
| Continuity | [`reader-continuity.md`](prompts/reader-continuity.md) | Dates, counts, ages, objects, who knows what, sorted by severity |
| Subject matter and sensitivity | [`reader-sensitivity.md`](prompts/reader-sensitivity.md) | Whether the book tilts on the questions it says it won't settle; accuracy (medicine, law, faith practice); content rules |

Start every reader with [`_reader-common.md`](prompts/_reader-common.md) (read every line,
cite part and quote, propose the smallest fix, don't touch decided beats). Readers don't
see each other's reports. Report each one to the author as it lands, in a line or two.

## Stage 10 — The tiered editorial review

Merge the four reports with [`editorial-merge.md`](prompts/editorial-merge.md) in a
**fresh session** that didn't draft the book, so the drafter isn't grading its own work.
The result is one document (template: [`EDITORIAL-REVIEW.md`](templates/EDITORIAL-REVIEW.md)):

- **What's working** — so revision doesn't break it.
- **Tier 1, must fix** — broken rules, contradictions, factual errors.
- **Tier 2, structural** — the big rewrites.
- **Tier 3, character** — guardrail breaks.
- **Tier 4, line pass** — tics, retired lines, speeches that read as written, repeated chapter endings, insider lines a first-time reader can't follow.
- **Tier 5, length** — a cut table by part with word estimates.
- **Decisions needed** — numbered, each with options and a recommendation.
- **Recommended order of revision.**

Nothing changes in the manuscript until the author has answered the decisions. Record the
answers at the bottom of the review and in `decisions.md`.

## Stage 11 — Revise in tier order

1. **Tier 1** first: fast, mechanical, and everything else builds on it.
2. **Tier 2** in story order, folding in Tier 3 items for each part you're already in.
3. **Tier 5** through the story-economy harvest (Stage 12).
4. Remaining **Tier 3** items.
5. **Tier 4** last, chapter by chapter.

After each tier, update the review's status section and the bible. Refresh chapter order,
scene evidence, and counts in the BBP outline after accepted structural changes.

## Stage 12 — Story-economy harvest

The cut pass, treated as a harvest rather than a loss. Drafting generously is part of the
method: it finds the backstory, habits and history the characters need. The harvest takes
off the page whatever isn't working there, and **everything that comes out goes into the
bible**, so the overwriting turns into character knowledge instead of waste.
*(Calling it a harvest is a hypothesis to test on book two.)*

The rule ([`story-economy.md`](prompts/story-economy.md)): **backstory stays
on the page only when it's used under pressure in a present scene** — revealed to
someone, at a cost, changing what happens next. Recaps of scenes the reader saw, "he
thought about" lists, résumé paragraphs about secondary characters, people explaining
themselves and pure logistics come out. Facts that later scenes depend on move into the
bible instead of being lost.

1. Write the **protected beats** list (everything the author has decided to keep) before
   any reader sees the text.
2. Split the manuscript into 4–6 chunks at part boundaries. Run one reader per chunk in
   parallel. Each returns:
   - an **edit list** as JSON: `{"part", "old", "new", "what", "why"}`, where `old` is an
     exact substring of the manuscript;
   - **bible facts** that leave the page;
   - **kept on purpose**, with the reason;
   - **unsure** items for the author.
3. Review the proposals yourself before applying. Override any cut that removes
   backstory-under-pressure or a protected beat, and say so.
4. Apply mechanically with [`scripts/apply_edits.py`](scripts/apply_edits.py): every `old`
   must match exactly once (anything else is skipped and reported, never guessed), seams
   are checked, and protected phrases are confirmed present. Fix skipped edits by hand.

   ```bash
   python3 tracks/conversational/scripts/apply_edits.py books/<slug>/manuscript/manuscript.md \
       books/<slug>/revisions/edits-*.json --protect books/<slug>/revisions/protect.txt \
       --out books/<slug>/revisions/story-economy-<date>/manuscript-trimmed.md
   ```

   The trimmed file is a candidate. It stays in `revisions/` until the author accepts it.
5. Deliver four files: the trimmed manuscript, a **Cut Summary** (words per part and the
   cut list in story order), **Kept On Purpose** (including anything restored), and
   **Story Bible Additions**, which is the harvest: every fact, history and habit that left the page, sorted by character and place. See [`STORY-ECONOMY.md`](templates/STORY-ECONOMY.md).
6. The author reviews the cuts and says which to restore.
7. Make the accepted version canonical before any other work. Apply the accepted edits
   (each names its part) to the `part-NN.md` files, or split the accepted manuscript back
   into parts at the part headings. Rebuild `manuscript.md` from the parts and check that
   it matches the accepted version word for word. Merge the Story Bible Additions into the
   bible and log the pass in `decisions.md`. The next tier works from the part files,
   never from a candidate in `revisions/`, so a later rebuild can't undo the cuts.

## Stage 13 — Round two

On the revised draft, run cold readers again. Same prompts, fresh sessions, no access to
round one. What they still flag is what round one didn't fix.

After the last accepted revision, run the final BBP checkpoint. Tie the outline to the
accepted manuscript revision, reconcile chapter order, POV, timeline, and measured word
counts, and trace the opening promises through the ending. Record the author’s decisions
on deliberately open threads and remaining proposals. Link the verified outline from
`BRIEF.md` for the final handoff.

---

## Hypotheses to test on the next book

Book one's process worked, so these are small changes, not a redesign. Each one says what
it should fix and how to tell.

| Change | Meant to fix (seen in book one) | Tells us it worked |
|---|---|---|
| Setup before Part 1 (Stage 0.5) | Characters drifting toward therapist voice or stereotype, caught by the author mid-draft; an age timeline fixed across every part; a medical detail that was wrong | Fewer character notes from the author during drafting; round one finds no age or fact errors |
| Running lists every five parts (Stage 3) | Promises left unpaid at the end; a line repeated a dozen times and heard by people who never heard it; a narrator habit repeated dozens of times | Round one's continuity and developmental readers find few unpaid promises and no migrated lines |
| Trim as a harvest (Stage 12) | Rich drafted material lost in the cut | The bible grows after the harvest, and later revisions draw on it |
| Act-break check (Stage 3) | Secondary characters arguing the leads' question for them across most of an act, which all four round-two readers caught only at the end | Round two finds no act where the leads stop carrying the argument |
| Fresh-session merge and visible guardrail checklist (Stages 3, 10) | The drafter checking its own work silently, and drift the author had to catch | Character drift shows up on the checklist before the author has to point it out |
| Final image, target length, one-page brief, AI's calls log, counts by script | A hidden ending read as a mistake; length decided late; sessions re-reading everything; the AI's small calls mixed with the author's; tic counts from memory | Fewer readers flag author choices as errors; fewer questions at the start of each session |

Everything else stays as it was: talk before drafting, the author's decision file, both
reader rounds.

---

## Working rhythm

- **One voice to the author.** Report each reader as it lands in a line; deliver the merged
  review once.
- **Parallel where independent, sequential where it isn't.** Readers run side by side;
  merging, deciding and revising run in order.
- **Decided beats are sacred.** Once the author decides something, write it into the
  bible and the protected list so a later pass doesn't undo it.
- **Say what you got wrong.** When a reader catches a rule the drafter broke, say so
  plainly and fix it.
