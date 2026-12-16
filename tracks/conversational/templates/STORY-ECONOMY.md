# STORY-ECONOMY HARVEST — outputs

The pass produces four files next to the trimmed manuscript. Shapes below.

## 1. Edit lists (one per chunk, JSON)

```json
[
  {
    "part": "12",
    "old": "exact substring of the manuscript, including leading space if removing a sentence",
    "new": "",
    "what": "short label of what's cut",
    "why": "which rule: recap / thought-list / résumé / self-explanation / logistics"
  }
]
```

`old` must occur exactly once in the manuscript. Make it longer until it does.
`new` is usually empty; keep it to the few words a seam needs.

## 2. Cut Summary.md

```
# <title>: story-economy cut summary
*Pass made <date> on <draft>. Rule: backstory stays on the page only when it is used under
pressure in a present scene. Nothing was rewritten beyond the few words a seam needed.*
**Before:** N words. **After:** N words. **Cut:** N words in N cuts.

## Words per part
| Part | Before | After | Cut |

## Cut list, in story order
### Part n
- what — why (~words)
```

## 3. Kept On Purpose.md

```
## Your decided beats, all untouched
## Restored after review   (proposed cuts you overrode, and why)
## Parts a–b
### Kept on purpose        (item — reason it stays)
### Unsure                 (for the author)
### Inconsistencies noticed (not fixed; not the cut pass's job)
```

## 4. Story Bible Additions.md (the harvest)

```
*Facts that left the page, or are now only implied. Later scenes or continuity depend on
them; the reader doesn't need them told. Each bullet names its part.*
## From Parts a–b
### <Character or place>
- fact (Pn)
### Story Bible lines to update
```
