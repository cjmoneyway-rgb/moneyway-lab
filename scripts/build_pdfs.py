#!/usr/bin/env python3
"""Build draft PDFs for Build It Brick by Brick™ — The Business Systems Masterclass.

  participant-workbook.pdf : contents, workbook, 8 worksheets, scorecard, rubric
  facilitator-pack.pdf     : contents, framework, facilitator guide, 8 lesson plans, AI governance,
                             consent & privacy policy, both example systems, support framework

Two passes: pass 1 renders with placeholder page numbers; pass 2 fills the contents page with the real
page numbers found in pass 1 (the contents page has the same length in both passes).
Requires pandoc 3.x and Node.js with `playwright` + Chromium. Output: program/dist/ (git-ignored).
Usage: python3 scripts/build_pdfs.py [participant|facilitator|all]
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
P = ROOT / "program"
OUT = P / "dist"

BOOKS = {
    "participant-workbook": ("Participant Workbook",
        ["workbook.md", *[f"worksheets/week-0{i}.md" for i in range(1, 9)], "scorecard.md", "evaluation-rubric.md"]),
    "facilitator-pack": ("Facilitator Pack",
        ["README.md", "facilitator-guide.md", *[f"lesson-plans/week-0{i}.md" for i in range(1, 9)],
         "ai-governance.md", "gate-3/consent-and-privacy-policy.md",
         "examples/podcast-operations-example.md", "examples/entrepreneur-operations-example.md",
         "support/optional-four-week-support.md"]),
}

CSS = """
@font-face { font-family: "Bebas Neue"; src: url("file://%(root)s/video/public/fonts/BebasNeue.ttf"); }
@page { size: Letter; }
body { font-family: "Helvetica Neue", Arial, sans-serif; font-size: 11pt; line-height: 1.35; color: #111; orphans: 3; widows: 3; }
h1, h2, h3 { font-family: "Bebas Neue", Impact, "Arial Narrow", sans-serif; letter-spacing: .01em; word-spacing: .25em; break-after: avoid; }
h1 { color: #B30500; font-size: 28pt; margin: 0 0 4pt; break-before: page; }
section.contents h1 { break-before: auto; }
h2 { color: #fff; background: #120000; padding: 5pt 10pt; font-size: 17pt; border-left: 8pt solid #E10600; margin: 12pt 0 6pt; }
h3 { color: #7A0000; font-size: 14pt; margin: 10pt 0 4pt; }
p, li { margin: 3pt 0; }
table { border-collapse: collapse; width: 100%%; margin: 6pt 0; }
thead { display: table-header-group; }
tr { break-inside: avoid; }
th { background: #B30500; color: #fff; text-align: left; }
th, td { border: 1px solid #767676; padding: 4pt 7pt; vertical-align: top; height: 20pt; }
pre { background: #f4f1ef; border-left: 4pt solid #E10600; padding: 8pt; font-size: 9pt; white-space: pre-wrap; break-inside: avoid; }
code { font-family: Menlo, Consolas, monospace; }
blockquote { border-left: 4pt solid #7A0000; margin: 6pt 0; padding: 2pt 10pt; color: #333; break-inside: avoid; }
ul.task-list, li.task-list-item { list-style: none; }
ul.task-list { break-inside: avoid; }
p:has(+ table), p:has(+ pre) { break-after: avoid; }
nav.toc td:last-child { text-align: right; width: 12%%; }
"""

LUA = r"""
function Link(el)
  if el.target:match("^https?:") or el.target:match("^#") then return el end
  return el.content
end
"""

NODE = r"""
const { chromium } = require("playwright");
(async () => {
  const [html, pdf, title] = process.argv.slice(1);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.goto("file://" + html);
  await page.pdf({
    path: pdf, format: "Letter", printBackground: true, tagged: true, outline: true,
    displayHeaderFooter: true, headerTemplate: "<span></span>",
    footerTemplate: '<div style="font-size:8px;width:100%;text-align:center;color:#595959">Moneyway Lab™ · ' + title +
      ' · DRAFT for internal testing, not for distribution · Page <span class=pageNumber></span> of <span class=totalPages></span></div>',
    margin: { top: "0.6in", bottom: "0.7in", left: "0.7in", right: "0.7in" },
  });
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def h1_of(path: Path) -> str:
    m = re.search(r"^# (.+)$", path.read_text(), flags=re.M)
    return re.sub(r"[*_`]", "", m.group(1)).strip()


def contents_md(title: str, entries: list[tuple[str, str]]) -> str:
    rows = "\n".join(f"| {name} | {page} |" for name, page in entries)
    return (f"<section class=\"contents\">\n\n# {title}: Contents\n\n"
            f"*Build It Brick by Brick™ — The Business Systems Masterclass · Moneyway Lab™ · Draft for internal testing.*\n\n"
            f"<nav class=\"toc\">\n\n| Section | Page |\n|---|---:|\n{rows}\n\n</nav>\n\n</section>\n")


def render(name: str, title: str, files: list[Path], contents: str) -> Path:
    toc = OUT / f"{name}-contents.md"
    toc.write_text(contents)
    html = OUT / f"{name}.html"
    subprocess.run(["pandoc", str(toc), *map(str, files), "--from", "gfm", "--to", "html5", "--standalone",
                    "--no-highlight", "--lua-filter", str(OUT / "strip-links.lua"), "--metadata", f"title={title}",
                    "--metadata", "lang=en", "--css", "print.css", "-o", str(html)], check=True)
    text = re.sub(r'<header id="title-block-header">.*?</header>', "", html.read_text(), flags=re.S)
    html.write_text(text)
    pdf = OUT / f"{name}.pdf"
    subprocess.run(["node", "-e", NODE, str(html), str(pdf), title], check=True, cwd=ROOT)
    return pdf


def page_texts(pdf: Path) -> list[str]:
    out = subprocess.run(["pdftotext", "-layout", str(pdf), "-"], check=True, capture_output=True, text=True).stdout
    return [re.sub(r"\s+", " ", p) for p in out.split("\f")]


def find_pages(pdf: Path, headings: list[str]) -> list[int]:
    pages, start, found = page_texts(pdf), 1, []
    for h in headings:
        key = re.sub(r"\s+", " ", h)[:40]
        for i in range(start, len(pages)):
            if key in pages[i]:
                found.append(i + 1); start = i + 1; break
        else:
            raise SystemExit(f"heading not found in {pdf.name}: {h}")
    return found


def build(name: str) -> None:
    title, rel_files = BOOKS[name]
    files = [P / f for f in rel_files]
    heads = [h1_of(f) for f in files]
    render(name, title, files, contents_md(title, [(h, "00") for h in heads]))      # pass 1
    pages = find_pages(OUT / f"{name}.pdf", heads)
    pdf = render(name, title, files, contents_md(title, list(zip(heads, map(str, pages)))))  # pass 2
    if find_pages(pdf, heads) != pages:
        raise SystemExit(f"{name}: page numbers shifted between passes")
    print(f"Built {pdf.relative_to(ROOT)} ({len(page_texts(pdf)) - 1} pages; contents verified)")


def main() -> None:
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    OUT.mkdir(exist_ok=True)
    (OUT / "strip-links.lua").write_text(LUA)
    (OUT / "print.css").write_text(CSS % {"root": ROOT})
    for name in BOOKS:
        if which == "all" or name.startswith(which):
            build(name)


if __name__ == "__main__":
    main()
