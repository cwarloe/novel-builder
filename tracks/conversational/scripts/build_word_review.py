"""Build a manuscript-first DOCX with named comments from audience reports."""

import argparse
from collections import defaultdict
from copy import deepcopy
import json
from pathlib import Path
import re
import subprocess
import tempfile

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from docx.text.run import Run


def normalize(text):
    # These substitutions preserve offsets in the Word paragraph.
    return text.translate(str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "\u00a0": " "}))


def notes(report):
    for row in report.get("scores", []):
        yield f'Engagement {row["score"]}/5\n{row["comment"]}', row.get("quotes", []), row["part"]
    for section in report.get("sections", []):
        for note in section["notes"]:
            yield f'{section["title"]}\n{note["comment"]}', note.get("quotes", []), None


def locate(citations, paragraphs_by_part):
    for cite in citations:
        quote = normalize(cite["quote"].strip())
        if not quote:
            continue
        hits = []
        pattern = re.compile(r"(?=(" + re.escape(quote) + r"))")
        for index, paragraph in paragraphs_by_part.get(cite["part"], []):
            if "".join(run.text for run in paragraph.runs) != paragraph.text:
                continue
            for match in pattern.finditer(normalize(paragraph.text)):
                hits.append((index, match.start(1), match.end(1)))
                if len(hits) > 1:
                    break
            if len(hits) > 1:
                break
        if len(hits) == 1:
            return hits[0]
    return None


def split_runs(paragraph, cuts):
    starts, ends = {}, {}
    offset = 0
    for run in paragraph.runs:
        value = run.text
        end = offset + len(value)
        if not value:
            continue
        points = [offset, *sorted(cut for cut in cuts if offset < cut < end), end]
        if len(points) == 2:
            starts[offset], ends[end] = run, run
        else:
            previous = run._element
            for a, b in zip(points, points[1:]):
                piece = Run(deepcopy(run._element), paragraph)
                piece.text = value[a - offset:b - offset]
                previous.addnext(piece._element)
                previous = piece._element
                starts[a], ends[b] = piece, piece
            run._element.getparent().remove(run._element)
        offset = end
    return starts, ends


def format_manuscript(doc, headings):
    styles = {style.name: style for style in doc.styles}
    for style in styles.values():
        if style.type in (WD_STYLE_TYPE.PARAGRAPH, WD_STYLE_TYPE.CHARACTER):
            style.font.name = "Arial"
            style.font.size = Pt(12)
            fonts = style.element.get_or_add_rPr().rFonts
            for key in list(fonts.attrib):
                if "theme" in key.lower():
                    del fonts.attrib[key]
            for key in ("ascii", "hAnsi", "eastAsia", "cs"):
                fonts.set(qn(f"w:{key}"), "Arial")
    for name in ("Normal", "Body Text", "First Paragraph"):
        if name in styles:
            fmt = styles[name].paragraph_format
            fmt.line_spacing = 1.1
            fmt.space_after = Pt(6)
    for level in (1, 2, 3):
        style = styles[f"Heading {level}"]
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.keep_with_next = True
    for p in doc.paragraphs:
        if p.style.name == "Heading 3":
            p.style = styles["Heading 2"]
    for p in headings.values():
        p.style = styles["Heading 1"]
    first = doc.paragraphs[0]
    if first.style.name == "Heading 1" and all(first._p is not p._p for p in headings.values()):
        first.style = styles["Title"]
    for section in doc.sections:
        section.page_width, section.page_height = Inches(8.5), Inches(11)
        section.top_margin = section.bottom_margin = section.left_margin = section.right_margin = Inches(1)


def build(doc, reports):
    paragraphs = doc.paragraphs
    by_part = defaultdict(list)
    heading_indexes = {}
    part = None
    for index, paragraph in enumerate(paragraphs):
        match = re.match(r"^(\d+)\. ", paragraph.text) if paragraph.style.name == "Heading 2" else None
        if match:
            part = int(match[1])
            if part in heading_indexes:
                raise ValueError(f"Repeated manuscript part {part}")
            heading_indexes[part] = index
        if part is not None:
            by_part[part].append((index, paragraph))
    if not heading_indexes:
        raise ValueError("Use numbered Markdown part headings such as '## 1. The Door'.")

    assignments = defaultdict(list)
    chapter_only, skipped = 0, 0
    for report in reports:
        author = report["reader"]
        for text, citations, score_part in notes(report):
            anchor = locate(citations, by_part)
            if anchor is None:
                parts = {cite["part"] for cite in citations}
                if score_part is not None:
                    parts.add(score_part)
                if len(parts) != 1 or next(iter(parts)) not in heading_indexes:
                    print(f"Unplaced comment from {author}: {text}")
                    skipped += 1
                    continue
                number = next(iter(parts))
                index = heading_indexes[number]
                anchor = index, 0, len(paragraphs[index].text)
                text = f"Part {number} note (passage could not be uniquely located)\n{text}"
                chapter_only += 1
            if citations:
                references = "\n".join(f'Part {cite["part"]}: “{cite["quote"]}”' for cite in citations)
                text += f"\n\nEvidence\n{references}"
            index, start, end = anchor
            assignments[index].append((start, end, author, text))

    for index, annotations in assignments.items():
        paragraph = paragraphs[index]
        cuts = {point for start, end, _, _ in annotations for point in (start, end)}
        starts, ends = split_runs(paragraph, cuts)
        for start, end, author, text in annotations:
            initials = "".join(word[0] for word in author.split()[:3])
            comment = doc.add_comment([starts[start], ends[end]], text=text, author=author, initials=initials)
            for p in comment.paragraphs:
                for run in p.runs:
                    run.font.name, run.font.size = "Arial", Pt(12)
    format_manuscript(doc, {number: paragraphs[index] for number, index in heading_indexes.items()})
    print(f"{len(heading_indexes)} parts, {sum(map(len, assignments.values()))} comments, "
          f"{chapter_only} on part headings, {skipped} unplaced")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("reports", type=Path, nargs="+")
    args = parser.parse_args()
    if args.output.suffix.lower() != ".docx" or args.output.resolve() in {
        path.resolve() for path in [args.manuscript, *args.reports]
    }:
        parser.error("Choose a separate .docx output path.")
    reports = [json.loads(path.read_text(encoding="utf-8")) for path in args.reports]
    with tempfile.TemporaryDirectory() as folder:
        base = Path(folder) / "manuscript.docx"
        subprocess.run(["pandoc", "-f", "gfm-smart", str(args.manuscript), "-o", str(base)], check=True)
        document = Document(base)
        build(document, reports)
        document.save(args.output)


if __name__ == "__main__":
    main()
