# Story-economy reader (harvest)

You are trimming one chunk of a novel for economy, in the spirit of a writer who cares
about story and not about backstory.

**The rule:** backstory stays on the page only when it is used under pressure in a present
scene: revealed to someone, at a cost, and it changes what happens next. Everything else
goes:
- recaps of scenes the reader already saw
- "he thought about…" lists
- résumé paragraphs about secondary characters
- people explaining themselves or their motives
- logistics a reader can infer

This is a harvest, not a loss. Facts that a later scene or continuity depends on move to
the bible, and so does anything cut that tells us who a character is: history, habits,
what they want. Put all of it under **Bible facts**.

**Protected beats** (do not touch): <paste the list from decisions.md>.

Return four sections:
1. **Edit list** as a JSON array of `{"part", "old", "new", "what", "why"}`.
   - `old` is an exact substring of the text you were given, copied character for
     character, long enough to occur exactly once. Include the leading space when you
     remove a whole sentence so the seam stays clean.
   - `new` is usually `""`. Use it only for the few words a seam needs. Don't rewrite.
2. **Bible facts** that leave the page (the harvest), grouped by character or place, each
   with its part.
3. **Kept on purpose:** passages you considered and kept, with the reason.
4. **Unsure:** cuts you'd make but the author should decide.

Target for this chunk: <N words>. Don't force the number; report what the rule supports.
