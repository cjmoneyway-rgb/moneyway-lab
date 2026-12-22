#!/usr/bin/env bash
# Build draft PDFs for Build It Brick by Brick™ — The Business Systems Masterclass.
#   participant-workbook.pdf : workbook + 8 worksheets + scorecard + rubric
#   facilitator-pack.pdf     : framework + facilitator guide + 8 lesson plans + AI governance + both example systems + support framework
# Requires: pandoc (3.x), Node.js with the `playwright` package and its Chromium.
# Output: program/dist/ (git-ignored; do not commit renders). Styling uses DRAFT brand colors/fonts (brand/brand.md).
# Usage: bash scripts/build_workbook_pdf.sh [participant|facilitator|all]   (default: all)
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
P="$ROOT/program"
OUT="$P/dist"
WHICH="${1:-all}"
mkdir -p "$OUT"

# Internal .md links become plain text in print (they'd be dead links in a PDF).
cat > "$OUT/strip-links.lua" <<'LUA'
function Link(el)
  if el.target:match("^https?:") or el.target:match("^#") then return el end
  return el.content
end
LUA

cat > "$OUT/print.css" <<CSS
@font-face { font-family: "Bebas Neue"; src: url("file://$ROOT/video/public/fonts/BebasNeue.ttf"); }
@page { size: Letter; }
body { font-family: "Helvetica Neue", Arial, sans-serif; font-size: 11pt; line-height: 1.45; color: #111; }
h1, h2, h3 { font-family: "Bebas Neue", Impact, "Arial Narrow", sans-serif; letter-spacing: .02em; }
h1 { color: #B30500; font-size: 30pt; margin: 0 0 4pt; break-before: page; }
h1:first-of-type { break-before: auto; }
h2 { color: #fff; background: #120000; padding: 6pt 10pt; font-size: 18pt; border-left: 8pt solid #E10600; break-after: avoid; }
h3 { color: #7A0000; font-size: 14pt; break-after: avoid; }
table { border-collapse: collapse; width: 100%; margin: 6pt 0; break-inside: avoid; }
th { background: #B30500; color: #fff; text-align: left; }
th, td { border: 1px solid #767676; padding: 5pt 7pt; vertical-align: top; height: 22pt; }
pre { background: #f4f1ef; border-left: 4pt solid #E10600; padding: 8pt; font-size: 9pt; white-space: pre-wrap; break-inside: avoid; }
code { font-family: Menlo, Consolas, monospace; }
blockquote { border-left: 4pt solid #7A0000; margin: 6pt 0; padding: 2pt 10pt; color: #333; }
ul.task-list, li.task-list-item { list-style: none; }
p:has(+ table), p:has(+ pre) { break-after: avoid; }
CSS

build() {  # build <name> <title> <files...>
  local name="$1" title="$2"; shift 2
  pandoc "$@" --from gfm --to html5 --standalone --no-highlight \
    --lua-filter "$OUT/strip-links.lua" --metadata title="$title" --metadata lang=en \
    --css print.css -o "$OUT/$name.html"
  sed -i '/<header id="title-block-header">/,/<\/header>/d' "$OUT/$name.html"
  OUT="$OUT" NAME="$name" TITLE="$title" node -e '
  const { chromium } = require("playwright");
  (async () => {
    const { OUT, NAME, TITLE } = process.env;
    const browser = await chromium.launch();
    const page = await browser.newPage();
    await page.goto("file://" + OUT + "/" + NAME + ".html");
    await page.pdf({
      path: OUT + "/" + NAME + ".pdf", format: "Letter", printBackground: true, tagged: true, outline: true,
      displayHeaderFooter: true, headerTemplate: "<span></span>",
      footerTemplate: "<div style=\"font-size:8px;width:100%;text-align:center;color:#595959\">Moneyway Lab™ · " + TITLE +
        " · DRAFT for executive review, not for distribution · <span class=pageNumber></span>/<span class=totalPages></span></div>",
      margin: { top: "0.6in", bottom: "0.7in", left: "0.7in", right: "0.7in" },
    });
    await browser.close();
  })().catch(e => { console.error(e); process.exit(1); });
  '
  echo "Built $OUT/$name.pdf"
}

if [[ "$WHICH" == participant || "$WHICH" == all ]]; then
  build participant-workbook "Participant Workbook" \
    "$P/workbook.md" "$P"/worksheets/week-0{1..8}.md "$P/scorecard.md" "$P/evaluation-rubric.md"
fi
if [[ "$WHICH" == facilitator || "$WHICH" == all ]]; then
  build facilitator-pack "Facilitator Pack" \
    "$P/README.md" "$P/facilitator-guide.md" "$P"/lesson-plans/week-0{1..8}.md "$P/ai-governance.md" \
    "$P/examples/podcast-operations-example.md" "$P/examples/entrepreneur-operations-example.md" \
    "$P/support/optional-four-week-support.md"
fi
