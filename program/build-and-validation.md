# Curriculum Validation and PDF Build
**Build It Brick by Brick™ — The Business Systems Masterclass · Moneyway Lab™**

## Run the checks
```bash
python3 scripts/check_docs.py      # exit 0 = PASS; warnings never fail the run
```
Standard library only (Python 3.9+). Run after any documentation change.

### What the checker verifies
| # | Check | Scope |
|---|---|---|
| 1 | Every relative link resolves | All Markdown (except `video/`) |
| 2 | All Gate 2 deliverables and templates exist | `program/`, `templates/` |
| 3 | 8 lesson plans, each with: objective, teaching example, podcast path, entrepreneur path, assignment/output, completion check, facilitator support, human-owned, run of show, system connection | `program/lesson-plans/` |
| 4 | Each run of show is exactly 10 / 20 / 15 / 25 / 5 = 75 minutes, with the standard segment names | lesson plans |
| 5 | Each lesson plan links its worksheet, and no core lesson or worksheet depends on the optional support material | lesson plans, worksheets |
| 6 | Path differentiation: the podcast and entrepreneur sections aren't near-duplicates (similarity ≤ 0.50), and the entrepreneur section uses business-operations terms (a heuristic, not proof of quality) | lesson plans |
| 7 | 8 worksheets, each with: what you're building, steps, build your brick, path hints, works on paper, completion check (≥3 items), adds to your system, "Brick N of 8" | `program/worksheets/` |
| 8 | **Completability:** every bold field in every worksheet's "Build your brick" table is filled in in **both** example systems, which are labeled fictional and contain Bricks 1–8 | worksheets, examples |
| 9 | **System connection:** every brick appears in the workbook's "Your operating system at a glance"; the Week 8 worksheet lists all 8 bricks; the self-assessment count matches its score line | workbook |
| 10 | **Platform independence:** no Claude Code, CLAUDE.md, permission modes, slash commands, or named AI/automation products in the program or templates | `program/`, `templates/` |
| 11 | Automation claims are qualified ("not," "unless," "without," "never"…) | `program/`, `templates/` |
| 12 | Goal-prompt labels (GOAL · CONTEXT · LIMITS · DONE LOOKS LIKE) are consistent where taught; no outdated "DONE =" | Week 7, template |
| 13 | **Accessibility basics:** no skipped heading levels; ✅ never appears without the word HUMAN; no images without alt text | `program/`, `templates/` |
| 14 | **Privacy:** no email addresses or phone numbers in student-facing material | `program/`, `templates/` |
| 15 | Protected marks carry ™ (outside code) | All Markdown |
| 16 | No unapproved draft slogans | `program/`, `templates/` |
| 17 | No price set in `brand/facts.md`; risky income/result claims fail; dollar amounts in the program are warned | All Markdown |
| 18 | Tables have a blank line above them (otherwise they render as raw text) | All Markdown |

Review documents (`decision-register.md`, `gate-2-review-report.md`, this file, archived QA reports) are excluded from some content checks
because they discuss defects by name.

### Checking the checker (defect injection)
Copy the repository to a scratch folder, plant one defect per check (e.g., change a 25-minute segment to 26, rename "Works on paper,"
remove a field from an example, add a product name, add "sent automatically," add an email address, drop a ™, break a link), run the checker
on the copy, and confirm each defect is reported. Never run injection edits on the real working tree.

## Build the PDFs
```bash
bash scripts/build_workbook_pdf.sh            # both
bash scripts/build_workbook_pdf.sh participant
bash scripts/build_workbook_pdf.sh facilitator
```
Requires `pandoc` 3.x and Node.js with `playwright` and its Chromium. Output goes to `program/dist/`, which is **git-ignored**: don't commit renders.

| PDF | Contents |
|---|---|
| `participant-workbook.pdf` | Contents page, workbook, Week 1–8 worksheets, scorecard, rubric |
| `facilitator-pack.pdf` | Contents page, framework, facilitator guide, Week 1–8 lesson plans, AI governance, consent and privacy policy, both example systems, support framework |

Build details (`scripts/build_pdfs.py`; `build_workbook_pdf.sh` is a wrapper): two passes, so the contents page shows real page numbers, verified
after the second pass; internal `.md` links print as plain text; each document starts on a new page, with no other forced breaks; headings stay
with the text after them; table header rows repeat across pages; PDFs are **tagged** (structure for screen readers) and include a bookmark
outline; the footer marks every page "DRAFT for internal testing, not for distribution · Page N of M." Styling uses DRAFT brand colors
and the Bebas Neue font file from `video/public/fonts/` (read only; `video/` isn't modified).

### Visual inspection
Rasterize the pages (e.g., `pdftoppm -r 50 -png file.pdf out/p`) and look at every page for tables rendering as raw text, cut-off cells, empty
pages, heading orphans, and unreadable contrast. Measured contrast of the print styles (WCAG ratio, AA needs 4.5:1): body 18.9, h1 7.2,
h2 bar 20.5, h3 11.5, table header 7.2, blockquote 12.6, code 16.8, footer 7.0. Gate 3 accessibility results:
[`gate-3/accessibility-test-report.md`](gate-3/accessibility-test-report.md).

## What these checks don't prove
Document checks don't show that the program teaches well, that sessions fit 75 minutes in practice, that between-session work is reasonable,
that the PDFs work with every screen reader, or that names and content are legally clear. **Passing checks doesn't make the program ready to
sell or deliver.** An internal dry run, an independent review, and a Gate 4 CEO decision are required (decision register).
