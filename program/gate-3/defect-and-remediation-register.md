# Defect and Remediation Register
**Build It Brick by Brick™ — The Business Systems Masterclass · Moneyway Lab™ · Gate 3 · DRAFT · Updated 2026-12-22**

Severity: **High** blocks the outcome or creates risk before distribution · **Medium** weakens quality · **Low** polish.
Source: VI = visual inspection · AT = accessibility test · RT = red team / simulated walkthrough · NC = name check · GD = Gate 2 Executive Decision.

| ID | Defect | Source | Severity | Remediation | Status |
|---|---|---|---|---|---|
| D-01 | Mostly empty pages and unnecessary page breaks (7 pages under 30% full; 99 pages total) | VI / GD §8 | Medium | Removed forced section breaks; headings kept with following text; repeating table headers. Now 82 pages, 0 under 30% full, no content removed | **Fixed** |
| D-02 | No contents page; page cross-references not possible | GD §8 | Medium | Two-pass build generates a contents page from real PDF page numbers and verifies them | **Fixed** |
| D-03 | Solo or co-hosted podcasts had no Path A workflow or tracker example | RT-01 | High | Alternatives added to worksheets 3 and 5, lesson plans 3 and 5, facilitator guide | **Fixed** |
| D-04 | Pre-launch participants couldn't complete Week 8 or the scorecard as written | RT-02 | High | Labeled test cycle; preparation numbers; rubric rows 8 and 9 updated | **Fixed** |
| D-05 | PDF headings extracted without word spaces (assistive technology risk) | AT | High | Heading word spacing set in stylesheet; re-tested | **Fixed** |
| D-06 | Rubric accepted self-reported functionality | RT-03 | High | Rubric row 8 requires shown evidence; Week 8 functionality walkthrough added to guide, lesson plan, worksheet | **Fixed** |
| D-07 | Week 5 relationship practices not tied to the authorized wording | RT-12 / GD §4 | Low | Week 5 lesson plan cites the four authorized practices | **Fixed** |
| D-08 | No digital fill-in format for worksheets | AT | Medium | Choose fillable PDF, shared template, or Markdown before external pilot | Open |
| D-09 | Answer cells sized for short answers only | AT / VI | Low | Add "use extra paper" note or larger cells after dry-run feedback | Open |
| D-10 | Workbook/facilitator text still said "Gate 2 … for executive review" | VI | Low | Updated to internal-testing wording in PDF footers and workbook | **Fixed** |
| D-11 | "Corner Table Talk" matches an existing interview podcast | NC | High (before distribution) | Renamed to **Shopfront Stories** (CEO choice, 2026-12-22) in all program files and PDFs | **Fixed** |
| D-12 | "Brick & Bloom" matches a pending trademark application | NC | Medium (before distribution) | Renamed to **Quiet Ember Candle Co.** (CEO choice, 2026-12-22) in all program files and PDFs | **Fixed** |
| D-13 | Weeks 3 and 8 likely exceed 30–60 min workload guidance (estimate) | RT-04 | Medium | Measure in dry run; adjust guidance or move scorecard setup | Open |
| D-14 | Three overlapping evaluation instruments | RT-05 | Medium | Independent reviewer to judge; option to drop the self-assessment | Open |
| D-15 | Path B examples product-only; service businesses must translate | RT-06 | Medium | Add service-business hints | Open |
| D-16 | Governance enforcement relies on self-attestation outside class | RT-09 | Medium | Independent reviewer to judge sufficiency | Open |
| D-17 | Optional support was described only as "provisional"; not stated as non-guaranteed | GD §7 | Medium | Support framework and README now say potential extension, not a guaranteed benefit, with CFO and CEO approval needed | **Fixed** |
| D-18 | Facilitator prep said recording policy was undecided | GD §6 | Medium | Consent and privacy policy written; facilitator checklist points to it (no recording, no automatic AI transcription by default) | **Fixed** |
| D-19 | PDF visual identity uses DRAFT brand colors and fonts | AT / GD §8 | Low | CEO to approve or replace brand styling (R12) | Open |
| D-20 | No screen-reader or PDF/UA validation | AT | Medium | Proposed tests in accessibility report | Open |
| D-21 | Validator skipped the contact-data scan on review records (found by planting a fake phone number) | Defect injection | Medium | Privacy scan now covers every program file; re-tested: caught | **Fixed** |

**Totals:** 21 defects · 14 fixed · 7 open (no High) (1 High: D-11, before distribution).
