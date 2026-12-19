"""Build a portable manuscript review from a numbered draft and reader JSON."""
import argparse
import html
import json
from pathlib import Path
import re
import statistics

STYLE = """
body{margin:0;background:#fcfaf4;color:#203638;font:18px/1.55 Georgia,serif}
main,.page{width:min(100% - 2rem,56rem);margin:auto}
h1,h2,h3{line-height:1.2}
a{color:#125c62;text-underline-offset:3px}
nav a{display:inline-block;margin:0 1rem .5rem 0}
table{border-collapse:collapse;width:100%;font:15px/1.4 system-ui,sans-serif}
th,td{padding:.55rem;border-bottom:1px solid #cbd9d1;text-align:left}
th{background:#e4eee8}
.matrix,.scores{overflow-x:auto}
td:first-child{min-width:6ch}
article{border-top:2px solid #a9beb0;padding:1rem 0}
.cite{scroll-margin-block:5rem}
.cite:target,mark{background:#f9df9b;color:#203638}
.view,.chapter-bar{display:none}
.view:target,.chapter-bar:target{display:flex}
.view{position:fixed;inset:0;z-index:2;flex-direction:column;background:#fcfaf4}
.bar{display:flex;flex:none;align-items:center;justify-content:space-between;gap:.5rem;
padding:.45rem max(1rem,calc((100vw - 56rem)/2));background:#123b40;color:white;
font:600 15px/1.3 system-ui,sans-serif}
.bar a{display:inline-flex;align-items:center;min-height:44px;color:white}
.chapter-bar{position:fixed;inset:0 0 auto;z-index:3;display:none}
.full .page{margin-top:3.5rem}
.page{overflow:auto;overscroll-behavior:contain;padding:1rem 0 2rem}
.page p.manuscript{white-space:pre-wrap;overflow-wrap:anywhere}
.page blockquote{margin:1rem 0;border-left:3px solid #78a79b;padding-left:.8rem}
.chapter-link{display:inline-flex;align-items:center;min-height:44px}
details{background:#e4eee8;padding:.65rem;border-radius:6px}
summary{cursor:pointer}
body:has(.view:target,.chapter-bar:target){overflow:hidden}
@media print{#passages,#chapters,#returns{display:none!important}}
"""

def escape(value):
    return html.escape(str(value), quote=True)


def read_parts(path):
    draft = path.read_text(encoding="utf-8")
    blocks = re.split(r"(?m)^## +(\d+)\. +([^\n]+)\n", draft)
    if len(blocks) < 4:
        raise ValueError("Use numbered part headings such as '## 1. The Door'.")
    parts = {}
    for i in range(1, len(blocks), 3):
        part = int(blocks[i])
        if part in parts:
            raise ValueError(f"Duplicate manuscript part {part}")
        parts[part] = (blocks[i + 1], re.split(r"\n\s*\n", blocks[i + 2].strip()))
    return parts


def normalized(text):
    return re.sub(r"\s+", " ", text.replace("’", "'").replace("*", "")).strip()


def highlighted(paragraph, quote):
    text = normalized(paragraph)
    start = text.index(quote)
    end = start + len(quote)
    return escape(text[:start]) + "<mark>" + escape(text[start:end]) + "</mark>" + escape(text[end:])


class Review:
    def __init__(self, parts):
        self.parts = parts
        self.passages = []
        self.returns = []
        self.warnings = []

    def note(self, item, reader):
        comment = item["comment"]
        links = [escape(comment)]
        for cite in item.get("quotes", []):
            number, quote = cite["part"], cite["quote"]
            title, paragraphs = self.parts.get(number, ("", []))
            q = normalized(quote)
            matches = [i for i, para in enumerate(paragraphs) if q and q in normalized(para)]
            caption = f'Part {number} · “{quote}”'
            if not matches:
                self.warnings.append(f"{reader}: unresolved citation {caption}")
                links.append(escape(caption))
                continue
            i = len(self.passages) + 1
            back = f'<a href="#cite-{i}">Back to comment</a>'
            full = f'<a class="chapter-link" href="#chapter-{i}">Read all of Part {number}</a>'
            blocks = []
            for match in matches:
                excerpt = []
                for j in range(max(0, match - 1), min(len(paragraphs), match + 2)):
                    content = highlighted(paragraphs[j], q) if j == match else escape(normalized(paragraphs[j]))
                    excerpt.append(f"<p>{content}</p>")
                label = f"<p>Match {len(blocks) + 1} of {len(matches)}</p>" if len(matches) > 1 else ""
                blocks.append(label + "<blockquote>" + "".join(excerpt) + "</blockquote>")
            self.passages.append(
                f'<section id="passage-{i}" class="view">'
                f'<header class="bar">Manuscript context {back}</header>'
                f'<div class="page"><details><summary>{escape(reader)} · Show comment</summary>'
                f'<p>{escape(comment)}</p></details><h2>Part {number}. {escape(title)}</h2>'
                f'{full}{"".join(blocks)}<p>{back}</p></div></section>'
            )
            self.returns.append(
                f'<header class="bar chapter-bar" id="chapter-{i}" data-part="{number}">'
                f'<a href="#passage-{i}">Back to excerpt</a>{back}</header>'
            )
            links.append(f'<a class="cite" id="cite-{i}" href="#passage-{i}">{escape(caption)}</a>')
        return "<br>".join(links)


def build(parts, reports):
    review = Review(parts)
    score_maps = []
    articles = []
    for i, report in enumerate(reports, 1):
        reader = report["reader"]
        scores = {}
        rows = []
        for row in report["scores"]:
            part, score = row["part"], row["score"]
            if part not in parts or part in scores or type(score) is not int or not 1 <= score <= 5:
                raise ValueError(f"{reader}: invalid or duplicate score for part {part}")
            scores[part] = score
            rows.append(f'<tr><td>{part}</td><td>{score}</td><td>{review.note(row, reader)}</td></tr>')
        score_maps.append(scores)
        missing = sorted(parts.keys() - scores.keys())
        if missing:
            review.warnings.append(f"{reader}: no score for parts {missing}")
        sections = []
        for section in report["sections"]:
            notes = "".join(f'<li>{review.note(note, reader)}</li>' for note in section["notes"])
            sections.append(f'<h3>{escape(section["title"])}</h3><ul>{notes}</ul>')
        articles.append(
            f'<article id="reader-{i}"><h2>{escape(reader)}</h2>'
            '<div class="scores"><table><thead><tr><th>Part</th><th>Score</th><th>Reading log</th>'
            f'</tr></thead><tbody>{"".join(rows)}</tbody></table></div>{"".join(sections)}</article>'
        )

    headings = "".join(f'<th><a href="#reader-{i}">{escape(r["reader"])}</a></th>' for i, r in enumerate(reports, 1))
    matrix = []
    chapters = []
    rules = []
    for n, (title, paragraphs) in parts.items():
        values = [scores.get(n) for scores in score_maps]
        available = [v for v in values if v is not None]
        mean = f"{statistics.mean(available):.2f} ({len(available)}/{len(reports)})" if available else "—"
        cells = "".join(f"<td>{v if v is not None else '—'}</td>" for v in values)
        matrix.append(f"<tr><th>{n}. {escape(title)}</th>{cells}<td>{mean}</td></tr>")
        prose = "".join(f'<p class="manuscript">{escape(para)}</p>' for para in paragraphs)
        chapters.append(f'<section class="view full" id="part-{n}"><div class="page"><h2>Part {n}. {escape(title)}</h2>{prose}</div></section>')
        rules.append(f'body:has(.chapter-bar[data-part="{n}"]:target) #part-{n}' + '{display:flex}')

    page = (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        f'<title>Audience review</title><style>{STYLE}{"".join(rules)}</style></head><body>'
        '<main><h1>Audience review</h1><p>Tap a linked quote for the manuscript passage. '
        'Use Back to comment to return to the citation.</p><div class="matrix"><table><thead>'
        f'<tr><th>Part</th>{headings}<th>Mean (readers)</th></tr></thead>'
        f'<tbody>{"".join(matrix)}</tbody></table></div>{"".join(articles)}</main>'
        f'<div id="passages">{"".join(review.passages)}</div>'
        f'<div id="chapters">{"".join(chapters)}</div>'
        f'<div id="returns">{"".join(review.returns)}</div></body></html>'
    )
    return page, review.warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manuscript", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("reports", type=Path, nargs="+")
    args = parser.parse_args()
    parts = read_parts(args.manuscript)
    reports = [json.loads(path.read_text(encoding="utf-8")) for path in args.reports]
    page, warnings = build(parts, reports)
    args.output.write_text(page, encoding="utf-8")
    for warning in warnings:
        print(warning)
    print(f"Wrote {args.output} · {len(parts)} parts · {len(reports)} reports")


if __name__ == "__main__":
    main()
