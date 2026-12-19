# [Working title]: BBP story outline (source)

<!--
Copy to books/<slug>/bible/bbp-outline.md. Build with:
  python3 scripts/bbp_outline.py books/<slug>
which writes bible/bbp-story-outline.html (the outline) and bible/bbp-reading-copy.html
(the manuscript with an anchor on every chapter and scene). See docs/bbp-story-outline.md.

Shape: a true BBP 3-3-3. Three acts (key ideas), three sequences in each (explanations),
three beats in each (details): 27 beats. The script warns if the shape is anything else.

How it reads:
- "key: value" lines at the top fill the Setup, final image and checkpoint.
- "# Act N: Key idea" starts an act. "transition:" under an act is the bridge INTO the next act.
- "## Sequence title: one line" starts a sequence inside the act.
- "- Beat title: one line [part-01] [part-02 1-3] [+A]" is a beat. Inside the brackets:
  a chapter file in manuscript/ (without .md), optionally with scene numbers (2, or 1-3),
  or +ID for a proposed chapter from the Proposals list. A beat can hold several chapters,
  part of a chapter, or only proposals (an empty beat while the book is still being planned).
- Chapter numbers follow the order in which files first appear here, so moving a file renumbers the book.
- Scene labels live in bible/scene-labels.json, keyed "file.scene" (for example "part-03.2").
  "--relabel" adds every scene to it with its opening words; then write the labels by hand.
  The script warns when a labeled scene's opening words change.
- Tag tentative answers [OPTION] and open questions [UNKNOWN], as everywhere in the kit.
-->

title: [Working title]
subtitle: [Place, years]
audience: [UNKNOWN] Who is this book for?
setting: [Where and when]
perspective: [POV plan and lead characters]
point_a: [Where the leads start and what they want]
call_to_action: [What puts change in motion]
point_b: [Intended end state; cite the author's decision, or mark [OPTION] or [UNKNOWN]]
transition_in: [Opening action that sets the story in motion]
final_image: [What the reader sees last, and anything withheld on purpose]
checkpoint: [What changed since the last checkpoint, with sources] | [Possible drift or an open author decision] | [Next action and what it depends on]

# Act 1: [Key idea: what changes for the leads across this act]
transition: [What changes, who causes it, and what Act 2 inherits]

## [Sequence 1.1]: [How the choices and consequences connect]
- [Beat 1.1.1]: [What changes here] [part-01]
- [Beat 1.1.2]: [What changes here] [part-02]
- [Beat 1.1.3]: [What changes here] [+A]

## [Sequence 1.2]: [One line]
- [Beat 1.2.1]: [One line]
- [Beat 1.2.2]: [One line]
- [Beat 1.2.3]: [One line]

## [Sequence 1.3]: [One line]
- [Beat 1.3.1]: [One line]
- [Beat 1.3.2]: [One line]
- [Beat 1.3.3]: [One line]

# Act 2: [Key idea]
transition: [Into Act 3]

## [Sequence 2.1]: [One line]
- [Beat 2.1.1]: [One line]
- [Beat 2.1.2]: [One line]
- [Beat 2.1.3]: [One line]

## [Sequence 2.2]: [One line]
- [Beat 2.2.1]: [One line]
- [Beat 2.2.2]: [One line]
- [Beat 2.2.3]: [One line]

## [Sequence 2.3]: [One line]
- [Beat 2.3.1]: [One line]
- [Beat 2.3.2]: [One line]
- [Beat 2.3.3]: [One line]

# Act 3: [Key idea]
transition: [Into the resolution]

## [Sequence 3.1]: [One line]
- [Beat 3.1.1]: [One line]
- [Beat 3.1.2]: [One line]
- [Beat 3.1.3]: [One line]

## [Sequence 3.2]: [One line]
- [Beat 3.2.1]: [One line]
- [Beat 3.2.2]: [One line]
- [Beat 3.2.3]: [One line]

## [Sequence 3.3]: [One line]
- [Beat 3.3.1]: [One line]
- [Beat 3.3.2]: [One line]
- [Beat 3.3.3]: [One line]

# Resolution
challenge: [Question or promise] | [Another]
action: [Who makes what choice, and where] | [Another]
outcome: [Payoff, or an author decision to leave it open] | [Another]

# Proposals (not yet drafted)
- A | [Title] | [Story time] | [POV] | [estimated words, or ?]: [Purpose, what it sets up or pays off, review evidence and votes, decision state]
