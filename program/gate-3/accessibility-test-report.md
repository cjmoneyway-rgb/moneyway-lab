# Accessibility Test Report
**Build It Brick by Brick™ — The Business Systems Masterclass · Moneyway Lab™ · Gate 3 · DRAFT · Tested 2026-12-22**

Scope: the revised Participant Workbook PDF (25 pages) and Facilitator Pack PDF (57 pages), and their Markdown sources.
Tools: `scripts/check_docs.py`, PDF structure inspection (pikepdf), text extraction (pdftotext), font inspection (pdffonts), contrast
calculation (WCAG 2.x formula), and page-by-page visual review.

> **Not a conformance certification.** These are automated and structural checks. **No one using a screen reader or other assistive technology has
> tested the PDFs yet**, and no formal PDF/UA validator has been run.

## 1. Results
| Area | Test | Result | Type |
|---|---|---|---|
| Heading hierarchy | No skipped heading levels in any source file (validator) and in the PDF tag tree (H1 → H2 → H3 only) | **Pass**: 0 jumps in either PDF | Completed |
| Reading order | All 82 workbook headings and 170 facilitator-pack headings found in source order in the PDFs' extracted text | **Pass** | Completed |
| Heading text | Headings extract with correct word spacing | **Fail → fixed**: display-font headings extracted as run-together words ("Youroperatingsystemataglance"). Fixed in the stylesheet; re-tested pass (D-05) | Completed |
| Tagged structure | PDFs are tagged (StructTreeRoot, MarkInfo), with document language "en," a document title, and a bookmark outline | **Pass** | Completed |
| Tables | Tables are tagged as Table/TH/TD; header rows repeat when a table breaks across pages | **Pass** (workbook 24 tables, 78 header cells; pack 71 tables, 229 header cells) | Completed |
| Lists | Tagged as L/LI | **Pass** | Completed |
| Images | No images used; nothing needs alt text. Source checker blocks empty alt text | **Pass** | Completed |
| Fonts | All fonts embedded | **Pass** (0 not embedded) | Completed |
| Color contrast | Body 18.88:1, H1 7.15:1, H2 20.47:1, H3 11.49:1, table header 7.15:1, blockquote 12.63:1, code 16.79:1, footer 7.00:1 | **Pass** (AA needs 4.5:1; all ≥ 7.0:1, which also meets AAA for normal text) | Completed |
| Not color alone | Every HUMAN ✅ label includes the word HUMAN; the checker blocks a ✅ without it | **Pass** | Completed |
| Page numbering | Footer "Page N of M" correct on 25/25 and 57/57 pages | **Pass** | Completed |
| Contents and cross-references | Contents page numbers generated from the built PDF and re-verified on a second pass; no raw file-link syntax left in the PDFs; 0 broken links in sources | **Pass** | Completed |
| Print readability | Body 11 pt; tables keep rows together; no mostly-empty pages (none under 30% full) | **Pass** | Completed |
| Worksheet usability (paper) | Every worksheet has a "Works on paper" option; answer cells are 20 pt high | **Partly**: cells suit short answers; long answers need extra paper (D-09) | Completed (visual) |
| Worksheet usability (digital) | PDFs aren't fillable forms; digital users write in a copy of the Markdown worksheet or a notebook | **Open** (D-08) | Completed (finding) |
| Screen-reader navigation | Use with NVDA, JAWS, or VoiceOver by a real user | **Not tested** | Proposed |
| PDF/UA | Formal validation (e.g., veraPDF or PAC) | **Not run** | Proposed |
| Cognitive load | Plain language, one task per step | Reviewed by the developer only | Proposed (dry run clarity cards; independent review) |

## 2. Before and after (document production corrections)
| PDF | Before (Gate 2) | After | Mostly empty pages (under 30% full) |
|---|---|---|---|
| Participant Workbook | 33 pages | 25 pages, plus a contents page | 4 → 0 |
| Facilitator Pack | 66 pages (consent policy not yet included) | 57 pages, plus a contents page; consent policy added | 3 → 0 |

How: each worksheet and lesson plan still starts on a new page, but the forced page breaks before every Steps/Build section were removed, headings
stay with the text that follows, and table header rows repeat across pages. **No instructional content was removed.** The validator checks
the same sections and fields before and after.

## 3. Branding
Uses the protected marks (™) as approved. Colors (#B30500, #120000, #7A0000) and Bebas Neue headings come from `brand/brand.md`, where they are
labeled **DRAFT**, so the PDFs' visual identity is also draft (open decision R12). No logos or corporate artwork are used or altered.

## 4. Recommended next tests
1. A screen-reader user reads Week 1 and Week 3 worksheets and the contents page, and reports navigation problems.
2. Run a PDF/UA validator and record results here.
3. Decide on a digital fill-in format (fillable PDF, a shared document template, or Markdown) before any external pilot.
