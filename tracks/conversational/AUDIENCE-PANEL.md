# Audience panel after a revision

Run this panel when you want to know how a complete draft lands with readers. The [four prompts](prompts/reader-audience-panel.md) supplement the specialist cold readers in the conversational process.

1. Freeze one manuscript revision, labeled by date or commit. Use Markdown with one `## 1. Title`, `## 2. Title` heading per part. Record the intended range of parts and input length.
2. Launch four independent sessions or agents together. Give each the common prompt, one lens, the output contract, and the same manuscript alone. In agent mode, use fresh contexts and individual output paths. Do not pass the outline, decisions, this runbook, siblings' work, or previous scores into the reader sessions.
3. For a long draft, pre-split it in order into bounded batches. Each reader writes scores and evidence to its own checkpoint after each batch. Resume from the last completed part if a run stops. A smaller context may compress earlier turns, so preserve notes and mark limits on whole-book judgments. Use medium reasoning where practical. Parallel runs save elapsed time and each still reads its own copy. Run two at a time if allowance is tight.
4. Confirm present, unique scores, the part ranges actually read, and exact quote matches. Keep missing parts blank. When a quote repeats inside its cited part, show separately labeled matches or ask the reviewer for a more specific quote. Keep unsupported paraphrases visible as comments without linking them to a guessed passage.
5. Have a fresh editor compare scores and first skim points, inspect spread alongside means, and record repeat concerns, lens-specific disagreements, and moments worth protecting. Treat simulated reactions as editorial input. A returning continuity editor can run separately with the previous review and decisions, verifying prior fixes and checking for regressions. Keep its findings outside the engagement averages. Proposed changes remain options until the author decides.

### Coordinator prompt

> Launch the four audience readers now in fresh, independent contexts. Give each worker only the pinned manuscript, the common prompt, its assigned lens, and the JSON output contract. Have each save its own checkpoint and final report. Wait for the four reports, preserving partial work if a worker stops. Verify coverage and citations before comparing scores. Report unanimous strengths, low stretches, sharp disagreements, and any missing work. Build both reviews from the same pinned manuscript and verified reports. Deliver the HTML first for comparison, then the Word manuscript with named comments for reading in context. Leave revision choices with the author.

### 1. Build the HTML comparison first

Start here to compare engagement by part, spot agreement and disagreement, and follow each comment to its evidence.

Use Python 3 and the JSON output contract in the prompt. The bundled example is invented and can be built from the conversational track directory.

```sh
python3 scripts/build_audience_review.py examples/audience-panel/manuscript.md /tmp/audience-review.html examples/audience-panel/reader-*.json
```

For a real run, substitute the pinned manuscript, destination under the book's review folder, and the four report files. The builder creates a single HTML file with a score matrix, separate reviewer reports and the complete manuscript parts. Tap a short quotation to see the surrounding paragraphs and the originating note. **Read all of Part** opens the complete section. **Back to comment** returns to the exact citation. The navigation uses page anchors and CSS. Open the file in a current browser if your preview strips styles.

Read the build messages before circulating the review. Missing scores are visibly blank and omitted from the row mean. Quotes that cannot be found are shown without a passage link. Test an early and late citation, including return from a full part and from the score log, at phone width. The HTML contains the manuscript, so keep real inputs and generated reports in the book's authorized storage.

### 2. Build the commented Word manuscript

After the HTML comparison, use Word to read the novel in order and open notes as they come up. Build one DOCX containing the complete manuscript in 12-point Arial. Numbered parts are Word headings for the Navigation pane. The four audience readers appear as separate comment authors. Add the returning continuity editor as a fifth author when its report is ready. It uses the same JSON schema with an empty `scores` array. For a finding that compares two passages, put the primary one first and include both in `quotes`.

Install Pandoc and Python 3 with `python-docx==1.2.0`, then run from the conversational track directory:

```sh
python3 scripts/build_word_review.py examples/audience-panel/manuscript.md /tmp/audience-review.docx examples/audience-panel/reader-*.json
```

For a real run, substitute the pinned manuscript, a separate DOCX destination, and the reader reports. Use the same manuscript revision as the HTML. The builder uses the first uniquely located quotation in its cited part and includes the other references in the comment body. If a note applies to one known part but its quote cannot be pinned down, the part heading gets a labeled comment. Other unplaced notes are printed for manual review and remain in the original reports.

Before delivering, compare the comment count and author names with the expected panel. Open the DOCX in Word and check that **Review → Show Comments** displays native comments. Test citations early and late in the draft and confirm the numbered parts appear in the Navigation pane. Keep the generated DOCX with the book's reviews because it contains the entire unpublished draft.
