#!/usr/bin/env python3
"""Build a book's BBP story outline (a true 3-3-3) and a linked reading copy.

  python3 scripts/bbp_outline.py books/<slug>            # writes bible/bbp-story-outline.html + bible/bbp-reading-copy.html
  python3 scripts/bbp_outline.py books/<slug> --relabel  # also refreshes the opening words in bible/scene-labels.json

Reads bible/bbp-outline.md (copy templates/bbp-outline.md to start) and every chapter file in
manuscript/ (one chapter per file; manuscript.md, the rebuilt whole, is skipped).

Chapter files: the first "# " heading is the title ("# Chapter 3: Title" and "# Part 3: Title" lose
the prefix); the first line in *italics* is the story time and place; "### Name" starts a scene in
that character's point of view; "---" is a scene break. "key: value" lines right under the title
are read as metadata and left out of the counts ("pov: Name" sets the opening POV).

Shape: three acts (key ideas), three sequences each (explanations), three beats each (details).
The Contents column lists the chapters and scenes that carry each beat, linked into the reading
copy, and proposed chapters in place. Chapter numbers follow the order files first appear in the
outline. Warnings print at the end and the script exits 1 if there are any.
See docs/bbp-story-outline.md.
"""
import html, json, re, sys
from pathlib import Path

if len(sys.argv) < 2 or sys.argv[1].startswith("-"):
    print("Usage: python3 scripts/bbp_outline.py books/<slug> [--relabel]")
    sys.exit(2)
BOOK = Path(sys.argv[1])
BIBLE = BOOK / "bible"
MS = BOOK / "manuscript"
OUTLINE = BIBLE / "bbp-outline.md"
LABELS = BIBLE / "scene-labels.json"
OUTLINE_PAGE = "bbp-story-outline.html"
READER_PAGE = "bbp-reading-copy.html"
if not OUTLINE.exists():
    print(f"No {OUTLINE}. Copy templates/bbp-outline.md there first.")
    sys.exit(2)


def esc(s):
    return html.escape(s, quote=True)


def draft(s):
    s = esc(s)
    s = s.replace("[DRAFT]", '<span class="draft">DRAFT</span>')
    return s.replace("[OPTION]", '<span class="draft">OPTION</span>')


def md_inline(s):
    s = esc(s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)
    return s


def parse_file(p):
    if not p.exists():
        return None
    lines = p.read_text(encoding="utf-8").split("\n")
    title, when, scenes, pov, cur = "", "", [], None, None

    def close():
        nonlocal cur
        if cur and " ".join(cur["text"]).strip():
            words = " ".join(cur["text"]).split()
            cur["words"] = len(words)
            cur["opens"] = " ".join(words[:8])
            scenes.append(cur)
        cur = None

    for i, l in enumerate(lines, 1):
        m = re.match(r"^# (?:(?:Chapter|Part)\s+\w+[:.]\s*)?(.+)$", l)
        if m and not title:
            title = m.group(1).strip(); continue
        mm = re.match(r"^([a-z_]+):\s*(.*)$", l)
        if mm and title and not scenes and cur is None:
            # "key: value" lines right under the title are file metadata, not prose ("pov: X" sets the POV)
            if mm.group(1) == "pov":
                pov = mm.group(2).strip() or pov
            continue
        if not when and re.match(r"^\*[^*].*\*$", l.strip()):
            when = l.strip().strip("*").rstrip("."); continue
        m = re.match(r"^### (\w+)", l)
        if m:
            close(); pov = m.group(1); cur = {"pov": pov, "line": i, "text": []}; continue
        if l.strip() == "---":
            close(); cur = None; continue
        if cur is None:
            if not l.strip():
                continue
            cur = {"pov": pov, "line": i, "text": []}
        cur["text"].append(l)
    close()
    return {"title": title, "when": when, "scenes": scenes, "words": sum(s["words"] for s in scenes)}


def parse_outline():
    text = re.sub(r"<!--.*?-->", "", OUTLINE.read_text(encoding="utf-8"), flags=re.S)
    o = {"acts": [], "resolution": {}, "proposals": {}, "warnings": []}
    act = seq = None
    mode = None
    for raw in text.split("\n"):
        l = raw.rstrip()
        if not l.strip() or (l.startswith("# ") and not re.match(r"^# (Act \d+:|Resolution|Proposals)", l)):
            continue
        m = re.match(r"^# Act (\d+): (.+)$", l)
        if m:
            act = {"n": int(m.group(1)), "idea": m.group(2), "seqs": [], "transition": ""}
            o["acts"].append(act); seq = None; mode = "act"; continue
        if l.strip() == "# Resolution":
            mode = "res"; continue
        if l.startswith("# Proposals"):
            mode = "props"; continue
        if mode == "props":
            m = re.match(r"^- ([\w-]+) \| (.+?) \| (.+?) \| (.+?) \| ([^:|]+): (.+)$", l)
            if m:
                digits = re.sub(r"[^\d]", "", m.group(5))   # "2,400" -> 2400; "?" or a placeholder -> 0
                o["proposals"][m.group(1)] = {"code": m.group(1), "title": m.group(2), "when": m.group(3), "pov": m.group(4),
                                              "words": int(digits) if digits else 0, "note": m.group(6)}
            elif l.startswith("- "):
                o["warnings"].append(f"Could not read proposal line: {l[:60]}")
            continue
        m = re.match(r"^## ([^:]+): (.+)$", l)
        if m and mode == "act":
            seq = {"title": m.group(1), "line": m.group(2), "beats": []}
            act["seqs"].append(seq); continue
        m = re.match(r"^- ([^:]+): (.+)$", l)
        if m and mode == "act" and seq is not None:
            body = m.group(2)
            items = []

            def ref(mm):
                r = mm.group(1).strip()
                if re.fullmatch(r"\+[\w-]+", r):
                    items.append(("prop", r[1:])); return ""
                fm = re.fullmatch(r"([\w.-]+)(?:\s+(\d+)(?:-(\d+))?)?", r)
                if fm and (MS / f"{fm.group(1)}.md").exists():
                    idx = None
                    if fm.group(2):
                        idx = list(range(int(fm.group(2)), int(fm.group(3) or fm.group(2)) + 1))
                    items.append(("file", fm.group(1), idx)); return ""
                if fm and re.search(r"\d", fm.group(1)) and fm.group(1) == fm.group(1).lower():
                    o["warnings"].append(f"Beat names [{r}] but manuscript/{fm.group(1)}.md does not exist")
                return mm.group(0)   # any other bracketed text stays in the line ([OPTION], placeholders)

            line = re.sub(r"\s*\[([^\]]+)\]", ref, body).strip()
            line = re.sub(r"\s+(\[)", r" \1", line)
            seq["beats"].append({"title": m.group(1).strip(), "line": line, "items": items}); continue
        m = re.match(r"^(\w+): (.+)$", l)
        if m:
            k, v = m.group(1), m.group(2)
            if mode == "res":
                o["resolution"][k] = v
            elif mode == "act" and k == "transition":
                act["transition"] = v
            else:
                o[k] = v
    return o


CSS = """
[data-theme] { --paper:#ffffff; --ink:#1b1b1b; --on-accent:#ffffff; --font-print:Arial,sans-serif;
  --accent:#1f5f9e; --accent-mid:#bcd4ec; --accent-soft:#dce9f6; --accent-faint:#eef4fa; --accent-ink:#12365c; --line:#8fb0d1; }
body { font-family:var(--font-print); margin:20px; background:var(--paper); color:var(--ink);
  -webkit-print-color-adjust:exact; print-color-adjust:exact; }
h1, h2 { color:var(--accent-ink); }
h3 { font-weight:normal; }
.bbp-table { width:100%; border-collapse:collapse; border:2px solid var(--accent); margin-bottom:20px; table-layout:fixed; }
.bbp-table td { border:1px solid var(--line); padding:10px 12px; vertical-align:top; font-size:11pt; }
.section-header { background:var(--accent-soft); color:var(--accent-ink); font-weight:bold; text-align:center; }
.act-header { background:var(--accent); color:var(--on-accent); font-weight:bold; font-size:12pt; text-align:center; }
.key-idea-cell { background:var(--accent-mid); color:var(--accent-ink); font-weight:bold; vertical-align:middle; }
.explanation-cell { background:var(--accent-faint); vertical-align:middle; }
.transition-cell { background:var(--paper); }
.footer-text { font-size:10pt; font-style:italic; text-align:center; }
.label { display:block; font-size:9pt; font-weight:normal; text-transform:uppercase; color:var(--accent); margin-bottom:4px; }
.meta { display:block; font-size:9pt; font-weight:normal; color:#555; margin-top:6px; }
.draft { font-size:8pt; font-weight:bold; color:#fff; background:#b45309; padding:1px 4px; border-radius:3px; }
.contents ol { margin:4px 0 8px 0; padding-left:22px; font-size:10pt; }
.contents li { margin-bottom:3px; }
.contents a { color:var(--accent-ink); }
.chap { font-size:10pt; margin:6px 0 0; }
.pov { font-size:8pt; font-weight:bold; padding:0 4px; border-radius:3px; margin-right:3px; background:var(--accent-mid); color:var(--accent-ink); }
.pov-2 { background:#f1e3c4; color:#5a3d07; }
.pov-3 { background:#e0d4ee; color:#3a2266; }
.pov-4 { background:#d9eedd; color:#17482c; }
.ln { color:#777; font-size:9pt; }
.prop { margin:6px 0; padding:6px 8px; font-size:9.5pt; background:#fdf3ea; border-left:3px dashed #c25e12; color:#6b3207; }
.balance { width:100%; border-collapse:collapse; margin:6px 0 4px; font-size:10pt; }
.balance td, .balance th { border:1px solid var(--line); padding:5px 8px; text-align:left; }
.balance th { background:var(--accent-soft); color:var(--accent-ink); }
.bar { height:12px; display:flex; background:#fff; border:1px solid var(--line); }
.bar span { display:block; height:100%; } .bar .d { background:var(--accent); } .bar .p { background:#e0b48a; }
td:target { box-shadow: inset 0 0 0 3px #c25e12; }
"""


def build(relabel=False):
    o = parse_outline()
    labels = json.loads(LABELS.read_text(encoding="utf-8")) if LABELS.exists() else {}
    warnings = list(o["warnings"])
    unlabeled = []
    files, order, used = {}, [], {}
    for a in o["acts"]:
        for s in a["seqs"]:
            for b in s["beats"]:
                for it in b["items"]:
                    if it[0] == "file":
                        f = it[1]
                        if f not in files:
                            files[f] = parse_file(MS / f"{f}.md")
                            if files[f] is None:
                                warnings.append(f"{f} is in outline.md but not in manuscript/")
                            order.append(f)
                    elif it[1] not in o["proposals"]:
                        warnings.append(f"Proposal {it[1]} is placed in a beat but not listed under Proposals")
    chno = {f: i + 1 for i, f in enumerate(order)}
    for p in sorted(MS.glob("*.md")):
        if p.stem != "manuscript" and p.stem not in files:
            warnings.append(f"{p.stem} is in manuscript/ but not in bible/bbp-outline.md")

    for a in o["acts"]:
        for s in a["seqs"]:
            for b in s["beats"]:
                for it in b["items"]:
                    if it[0] == "file" and files.get(it[1]):
                        n = len(files[it[1]]["scenes"])
                        for k in (it[2] or list(range(1, n + 1))):
                            if k < 1 or k > n:
                                warnings.append(f"{it[1]} has no scene {k} (it has {n})")
                            used.setdefault(it[1], []).append(k)
    for f, c in files.items():
        if c and sorted(used.get(f, [])) != list(range(1, len(c["scenes"]) + 1)):
            warnings.append(f"{f}: scenes placed {sorted(used.get(f, []))}, manuscript has 1-{len(c['scenes'])}")

    def label_for(f, k, sc):
        key = f"{f}.{k}"
        lab = labels.get(key)
        if relabel:
            labels.setdefault(key, {"label": None})["opens"] = sc["opens"]
            lab = labels[key]
        if not lab or not lab.get("label"):
            unlabeled.append(key)
            return sc["opens"] + "…"
        if lab.get("opens") and lab["opens"] != sc["opens"]:
            warnings.append(f"{key}: opening words changed (was: {lab['opens']})")
        return lab["label"]

    def beat_words(b):
        dw = pw = 0
        for it in b["items"]:
            if it[0] == "file" and files.get(it[1]):
                sc = files[it[1]]["scenes"]
                for k in (it[2] or range(1, len(sc) + 1)):
                    if 1 <= k <= len(sc):
                        dw += sc[k - 1]["words"]
            elif it[0] == "prop" and it[1] in o["proposals"]:
                pw += o["proposals"][it[1]]["words"]
        return dw, pw

    def act_words(a):
        d = p = 0
        for s in a["seqs"]:
            for b in s["beats"]:
                x, y = beat_words(b); d += x; p += y
        return d, p

    TD = sum(act_words(a)[0] for a in o["acts"])
    TP = sum(act_words(a)[1] for a in o["acts"])
    seqs = [len(a["seqs"]) for a in o["acts"]]
    beats = [len(s["beats"]) for a in o["acts"] for s in a["seqs"]]
    if len(o["acts"]) != 3 or any(x != 3 for x in seqs + beats):
        warnings.append(f"Not 3-3-3: acts {len(o['acts'])}, sequences {seqs}, beats {beats}")

    R = []
    R.append('<table class="bbp-table"><colgroup><col style="width:16%"><col style="width:18%">'
             '<col style="width:27%"><col style="width:39%"></colgroup>')
    R.append('<tr><td colspan="4" class="section-header">TITLE</td></tr>')
    R.append(f'<tr><td colspan="4"><strong>{esc(o.get("title",""))}</strong><br>{esc(o.get("subtitle",""))}</td></tr>')
    mx = max(sum(act_words(a)) for a in o["acts"]) or 1
    rows = "".join(
        f'<tr><td>Act {a["n"]}</td><td>{act_words(a)[0]:,}</td><td>{round(100*act_words(a)[0]/(TD or 1))}%</td><td>{act_words(a)[1]:,}</td>'
        f'<td>{sum(act_words(a)):,}</td><td>{round(100*sum(act_words(a))/((TD+TP) or 1))}%</td>'
        f'<td><div class="bar"><span class="d" style="width:{100*act_words(a)[0]/mx:.1f}%"></span><span class="p" style="width:{100*act_words(a)[1]/mx:.1f}%"></span></div></td></tr>'
        for a in o["acts"])
    R.append('<tr><td colspan="4" class="section-header">BALANCE BY ACT</td></tr>')
    R.append(f'<tr><td colspan="4"><table class="balance"><tr><th>Act</th><th>Drafted words</th><th>Share now</th><th>Proposals (est.)</th>'
             f'<th>If all added</th><th>Share then</th><th style="width:28%">Drafted / proposed</th></tr>{rows}'
             f'<tr><th>Book</th><th>{TD:,}</th><th>100%</th><th>{TP:,}</th><th>{TD+TP:,}</th><th>100%</th><th></th></tr></table>'
             f'<span class="meta">{len(order)} chapters drafted · {sum(len(c["scenes"]) for c in files.values() if c)} scenes · '
             f'{len(o["proposals"])} proposals not yet drafted ({", ".join(sorted(o["proposals"]))}) · words counted per scene, headings and date lines excluded</span></td></tr>')
    R.append('<tr><td colspan="4" class="act-header">THE SETUP</td></tr>')
    R.append('<tr><td colspan="2" class="section-header">Setting</td><td colspan="2" class="section-header">Perspective</td></tr>')
    R.append(f'<tr><td colspan="2">{draft(o.get("setting",""))}</td><td colspan="2">{draft(o.get("perspective",""))}</td></tr>')
    R.append('<tr><td colspan="1" class="section-header">Point A (Where they start)</td>'
             '<td colspan="2" class="section-header">Call to Action (How they get from A to B)</td>'
             '<td class="section-header">Point B (Where they end)</td></tr>')
    R.append(f'<tr><td>{draft(o.get("point_a",""))}</td><td colspan="2">{draft(o.get("call_to_action",""))}</td>'
             f'<td>{draft(o.get("point_b",""))}</td></tr>')
    R.append(f'<tr><td colspan="4" class="transition-cell"><span class="label">Transition 1</span>{draft(o.get("transition_in",""))}</td></tr>')

    beat_of = {}
    pov_seen = []

    def pov_class(name):
        if name not in pov_seen:
            pov_seen.append(name)
        return min(pov_seen.index(name) + 1, 4)
    for ai, act in enumerate(o["acts"], 1):
        aw, ap = act_words(act)
        chs = sorted({chno[it[1]] for s in act["seqs"] for b in s["beats"] for it in b["items"] if it[0] == "file"})
        span = f' (Ch {chs[0]}–{chs[-1]})' if chs else ' (no chapters placed yet)'
        R.append(f'<tr><td colspan="4" class="act-header">ACT {act["n"]}{span}</td></tr>')
        R.append('<tr><td class="section-header">Key Idea (Act)</td><td class="section-header">Explanation (Sequence)</td>'
                 '<td class="section-header">Detail (Beat)</td><td class="section-header">Contents (Chapters and scenes)</td></tr>')
        nbeats = sum(len(s["beats"]) for s in act["seqs"])
        first = True
        for si, seq in enumerate(act["seqs"], 1):
            sw = sum(beat_words(b)[0] for b in seq["beats"])
            for bi, b in enumerate(seq["beats"], 1):
                bid = f"beat-{ai}-{si}-{bi}"
                cells = []
                if first:
                    cells.append(f'<td rowspan="{nbeats}" class="key-idea-cell"><span class="label">Key Idea {act["n"]}</span>{draft(act["idea"])}'
                                 f'<span class="meta">{len(act["seqs"])} sequences · {nbeats} beats · {aw:,} words ({round(100*aw/(TD or 1))}%)'
                                 + (f' · about {ap:,} more proposed' if ap else '') + '</span></td>')
                    first = False
                if bi == 1:
                    cells.append(f'<td rowspan="{len(seq["beats"])}" class="explanation-cell"><span class="label">Explanation {ai}.{si}</span>'
                                 f'<strong>{draft(seq["title"])}:</strong> {draft(seq["line"])}<span class="meta">{sw:,} words</span></td>')
                dw, pw = beat_words(b)
                chl, povs, cont = [], [], []
                for it in b["items"]:
                    if it[0] == "file":
                        f = it[1]; c = files.get(f)
                        if not c:
                            cont.append(f'<p class="chap">{esc(f)}: not found</p>'); continue
                        n = chno[f]
                        idx = it[2] or list(range(1, len(c["scenes"]) + 1))
                        chl.append(f'<a href="{READER_PAGE}#ch{n}">Ch {n}</a>')
                        part = "" if it[2] is None else (f", scenes {idx[0]}–{idx[-1]}" if len(idx) > 1 else f", scene {idx[0]}")
                        lis = []
                        for k in idx:
                            if not 1 <= k <= len(c["scenes"]):
                                continue
                            sc = c["scenes"][k - 1]
                            beat_of[(f, k)] = bid
                            if sc["pov"] and sc["pov"] not in povs:
                                povs.append(sc["pov"])
                            lab = label_for(f, k, sc)
                            pv = f'<span class="pov pov-{pov_class(sc["pov"])}">{esc(sc["pov"][0])}</span>' if sc["pov"] else ""
                            lis.append(f'<li value="{k}">{pv}<a href="{READER_PAGE}#ch{n}-s{k}" title="{esc(sc["opens"])}…">{esc(lab)}</a> '
                                       f'<span class="ln">· {sc["words"]:,}w</span></li>')
                        cont.append(f'<p class="chap"><a href="{READER_PAGE}#ch{n}"><strong>Ch {n}. {esc(c["title"])}</strong></a>'
                                    f'<span class="ln"> · {esc(c["when"])}{esc(part)}</span></p><ol>{"".join(lis)}</ol>')
                    else:
                        pr = o["proposals"].get(it[1])
                        if pr:
                            cont.append(f'<div class="prop"><strong>Proposed {esc(pr["code"])}: {esc(pr["title"])}</strong> '
                                        f'({esc(pr["when"])} · {esc(pr["pov"])} · {f"about {pr['words']:,} words" if pr["words"] else "no estimate yet"})<br>{draft(pr["note"])}</div>')
                meta = " · ".join(x for x in [", ".join(chl), " / ".join(povs), f"{dw:,} words" if dw else "",
                                               f"+ about {pw:,} proposed" if pw else ""] if x)
                cells.append(f'<td id="{bid}"><span class="label">Detail {ai}.{si}.{bi}</span><strong>{draft(b["title"])}</strong><br>'
                             f'{draft(b["line"])}<span class="meta">{meta}</span></td>')
                cells.append(f'<td class="contents">{"".join(cont)}</td>')
                R.append("<tr>" + "".join(cells) + "</tr>")
        if act.get("transition"):
            R.append(f'<tr><td colspan="4" class="transition-cell"><span class="label">Transition {ai+1}</span>{draft(act["transition"])}</td></tr>')

    res = o["resolution"]
    R.append('<tr><td colspan="4" class="act-header">THE RESOLUTION</td></tr>')
    R.append('<tr><td colspan="1" class="section-header">Challenge (The questions)</td><td colspan="2" class="section-header">Action (What they choose)</td>'
             '<td class="section-header">Outcome (Where they land)</td></tr>')
    bl = lambda k: "<br>".join("• " + draft(x.strip()) for x in res.get(k, "").split("|") if x.strip())
    R.append(f'<tr><td>{bl("challenge")}</td><td colspan="2">{bl("action")}</td><td>{bl("outcome")}</td></tr>')
    if o.get("final_image"):
        R.append('<tr><td colspan="4" class="section-header">FINAL IMAGE</td></tr>')
        R.append(f'<tr><td colspan="4">{draft(o["final_image"])}</td></tr>')
    if o.get("checkpoint"):
        R.append('<tr><td colspan="4" class="section-header">CHECKPOINT AND HANDOFF</td></tr>')
        R.append('<tr><td colspan="4"><ul>' + "".join(f"<li>{draft(x.strip())}</li>" for x in o["checkpoint"].split("|") if x.strip()) + "</ul></td></tr>")
    R.append('<tr><td colspan="4" class="footer-text">Based on the Beyond Bullet Points story template by Cliff Atkinson<br>'
             f'{esc(o.get("title",""))}: {esc(o.get("subtitle",""))} · {TD:,} words · {len(order)} chapters · 3 acts, 9 sequences, 27 beats</td></tr>')
    R.append("</table>")

    page = ('<!DOCTYPE html>\n<html>\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
            f'<title>BBP Outline - {esc(o.get("title",""))}</title>\n'
            '<meta name="claude:search" content="A Beyond Bullet Points story outline for a novel, laid out three by three by three in one nested table: three acts as key ideas, three sequences in each as explanations, three beats in each as details, and a contents column listing the chapters and scenes that carry each beat, linked into a reading copy of the manuscript. Proposed chapters sit in place; blue printable table styling.">\n'
            f'<style>{CSS}</style>\n</head>\n<body data-theme="blue">\n<h1>Beyond Bullet Points Outline</h1>\n'
            f'<h2>{esc(o.get("title",""))}: {esc(o.get("subtitle",""))}</h2>\n'
            f'<h3>Audience: {draft(o.get("audience",""))}</h3>\n' + "\n".join(R) + "\n</body>\n</html>\n")
    (BIBLE / OUTLINE_PAGE).write_text(page, encoding="utf-8")

    Bk = []
    for f in order:
        c = files.get(f)
        if not c:
            continue
        n = chno[f]
        Bk.append(f'<h2 id="ch{n}">{n}. {esc(c["title"])}</h2><p class="sc">{esc(c["when"])} · {esc(f)}</p>')
        for k, sc in enumerate(c["scenes"], 1):
            lab = (labels.get(f"{f}.{k}") or {}).get("label") or ""
            back = beat_of.get((f, k), "")
            Bk.append(f'<section id="ch{n}-s{k}"><p class="sc"><a href="{OUTLINE_PAGE}#{back}">↑ outline</a> · Ch {n}, scene {k}'
                      f'{" · " + esc(sc["pov"]) if sc["pov"] else ""}{" · " + esc(lab) if lab else ""}</p>')
            for para in re.split(r"\n\s*\n", "\n".join(sc["text"])):
                if para.strip():
                    Bk.append(f"<p>{md_inline(' '.join(para.split()))}</p>")
            Bk.append("</section>")
    reader = ('<!DOCTYPE html>\n<html>\n<head>\n<meta charset="UTF-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n'
              f'<title>{esc(o.get("title",""))}: reading copy</title>\n<meta name="claude:search" content="A plain reading copy of a novel manuscript, with an anchor on every chapter and scene so a story outline can link straight to them.">\n<style>'
              'body{font-family:Georgia,serif;max-width:42em;margin:2em auto;padding:0 1em;line-height:1.55;color:#1b1b1b;background:#fff}'
              'h2{font-family:Arial,sans-serif;color:#12365c;margin-top:2.5em;border-bottom:2px solid #1f5f9e}'
              'section{border-top:1px dashed #8fb0d1;padding-top:.5em;margin-top:1.5em}'
              '.sc{font-family:Arial,sans-serif;font-size:9pt;color:#1f5f9e}:target{background:#fff8e1}'
              '</style>\n</head>\n<body>\n'
              f'<h1>{esc(o.get("title",""))}</h1><p><em>Reading copy built from the manuscript for the BBP outline. Edit the manuscript, not this file.</em></p>\n'
              + "\n".join(Bk) + "\n</body>\n</html>\n")
    (BIBLE / READER_PAGE).write_text(reader, encoding="utf-8")

    if relabel:
        LABELS.write_text(json.dumps(labels, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"Built: {len(order)} chapters, {TD:,} words drafted, {TP:,} proposed; acts " +
          ", ".join(f"{act_words(a)[0]:,}" for a in o["acts"]))
    if unlabeled:
        print(f"Note: {len(unlabeled)} scenes have no label in scene-labels.json yet; their opening words are shown instead.")
    for w in warnings:
        print("WARNING:", w)
    return 1 if warnings else 0


if __name__ == "__main__":
    sys.exit(build(relabel="--relabel" in sys.argv))
