#!/usr/bin/env python3
"""Moneyway Lab™ documentation checks (standard library only).

Run from anywhere:  python3 scripts/check_docs.py
Exit code 0 = all checks passed; 1 = at least one failure. Warnings never fail the run.

Covers the Build It Brick by Brick™ program in program/, the reusable templates in templates/, and
repository-wide checks (links, marks, claims, tables). The archived AI Operator 101 module in
masterclass/archive/ gets only the repository-wide checks.
"""
from __future__ import annotations

import difflib
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PROGRAM = ROOT / "program"
TEMPLATES = ROOT / "templates"
ARCHIVE = ROOT / "masterclass" / "archive"
SKIP_DIRS = {".git", "node_modules", "dist", "out"}
REVIEW_DOCS = {"qa-report.md", "decision-register.md", "gate-2-review-report.md", "build-and-validation.md",
               # Gate 3 review records (not participant or facilitator material)
               "dry-run-plan.md", "independent-curriculum-review.md", "red-team-findings.md", "accessibility-test-report.md",
               "session-timing-and-workload-report.md", "learning-outcome-evaluation.md", "defect-and-remediation-register.md",
               "gate-3-executive-readiness-report.md", "name-conflict-check.md"}

failures: list[str] = []
warnings: list[str] = []
stats: dict[str, int] = {}


def md_files(base: Path = ROOT) -> list[Path]:
    return sorted(
        p for p in base.rglob("*.md")
        if not any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts)
        and not p.is_relative_to(ROOT / "video")
    )


def rel(p: Path) -> str:
    return str(p.relative_to(ROOT))


def strip_code(text: str) -> str:
    """Remove fenced code blocks and inline code so examples aren't checked as links/marks."""
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`\n]*`", "", text)


def section(text: str, heading: str) -> str:
    """Body of the first '## heading...' section (up to the next ## heading)."""
    m = re.search(rf"^## {re.escape(heading)}[^\n]*\n(.*?)(?=^## |\Z)", text, flags=re.M | re.S)
    return m.group(1) if m else ""


def program_docs() -> list[Path]:
    return [f for f in md_files(PROGRAM) if f.name not in REVIEW_DOCS]


def lesson_plans() -> list[Path]:
    return sorted((PROGRAM / "lesson-plans").glob("week-0[1-8].md"))


def worksheets() -> list[Path]:
    return sorted((PROGRAM / "worksheets").glob("week-0[1-8].md"))


EXAMPLES = [PROGRAM / "examples" / "podcast-operations-example.md",
            PROGRAM / "examples" / "entrepreneur-operations-example.md"]


# 1. Relative links resolve (all docs) ----------------------------------------
def check_links() -> None:
    count = 0
    for f in md_files():
        for target in re.findall(r"\]\(([^)\s]+)\)", strip_code(f.read_text())):
            if re.match(r"^(https?:|mailto:|#)", target):
                continue
            count += 1
            if not (f.parent / target.split("#")[0]).resolve().exists():
                failures.append(f"broken link in {rel(f)} -> {target}")
    stats["relative links"] = count


# 2. Lesson plans: 8 weeks, required sections, 75-minute structure ------------
LESSON_PARTS = ["Learning objective", "Teaching example", "Podcast path", "Entrepreneur path",
                "Assignment and output", "Completion check", "Facilitator support", "Human-owned",
                "Run of show", "Connects to the final system"]
SEGMENTS = [("Review & accountability|Welcome & orientation", 10), ("Core methodology", 20),
            ("Industry demonstrations", 15), ("System-building exercise", 25),
            ("Completion check & next assignment", 5)]


def check_lesson_plans() -> None:
    plans = lesson_plans()
    if len(plans) != 8:
        failures.append(f"program: expected 8 lesson plans, found {len(plans)}")
    for f in plans:
        text = f.read_text()
        headings = re.findall(r"^## (.+)$", text, flags=re.M)
        for part in LESSON_PARTS:
            if not any(h.startswith(part) for h in headings):
                failures.append(f"{rel(f)}: missing section '{part}'")
        rows = re.findall(r"^\| (\d+) \| ([^|]+?) \|", section(text, "Run of show"), flags=re.M)
        if [int(m) for m, _ in rows] != [m for _, m in SEGMENTS]:
            failures.append(f"{rel(f)}: run of show minutes {[m for m, _ in rows]} != 10/20/15/25/5")
        for (_, name), (pattern, _) in zip(rows, SEGMENTS):
            if not re.fullmatch(pattern, name.strip()):
                failures.append(f"{rel(f)}: segment '{name.strip()}' should be '{pattern}'")
        if sum(int(m) for m, _ in rows) != 75:
            failures.append(f"{rel(f)}: run of show totals {sum(int(m) for m, _ in rows)} min, expected 75")
        week = f.stem[-1]
        if f"worksheets/week-0{week}.md" not in text:
            failures.append(f"{rel(f)}: doesn't link its worksheet")
        if "support/" in text:
            failures.append(f"{rel(f)}: core lesson depends on optional support material")
    stats["lesson plans"] = len(plans)


# 3. Path differentiation (heuristic: Path B is real business instruction) ----
BUSINESS_TERMS = re.compile(r"offer|quote|customer|order|deposit|inquir|price|invoice|lead", re.I)


def check_paths() -> None:
    worst = 0.0
    for f in lesson_plans():
        text = f.read_text()
        a, b = section(text, "Podcast path"), section(text, "Entrepreneur path")
        if not a.strip() or not b.strip():
            continue
        ratio = difflib.SequenceMatcher(None, a.lower(), b.lower()).ratio()
        worst = max(worst, ratio)
        if ratio > 0.5:
            failures.append(f"{rel(f)}: podcast and entrepreneur sections too similar ({ratio:.2f}); label swap?")
        if not BUSINESS_TERMS.search(b):
            failures.append(f"{rel(f)}: entrepreneur section has no business-operations terms")
    stats["max path similarity (x100)"] = round(worst * 100)


# 4. Worksheets: 8, required sections, paper option ---------------------------
WORKSHEET_PARTS = ["What you're building", "Steps", "Build your brick", "Path hints",
                   "Works on paper", "Completion check", "Adds to your system"]


def check_worksheets() -> None:
    sheets = worksheets()
    if len(sheets) != 8:
        failures.append(f"program: expected 8 worksheets, found {len(sheets)}")
    for f in sheets:
        text = f.read_text()
        headings = re.findall(r"^## (.+)$", text, flags=re.M)
        for part in WORKSHEET_PARTS:
            if not any(h.startswith(part) for h in headings):
                failures.append(f"{rel(f)}: missing section '{part}'")
        if f"Brick {f.stem[-1]} of 8" not in text:
            failures.append(f"{rel(f)}: missing 'Brick N of 8' label")
        if len(re.findall(r"^- \[ \]", section(text, "Completion check"), flags=re.M)) < 3:
            failures.append(f"{rel(f)}: completion check has fewer than 3 items")
        if "support/" in text:
            failures.append(f"{rel(f)}: worksheet depends on optional support material")
    stats["worksheets"] = len(sheets)


# 5. Every worksheet field is completed in both example systems ---------------
def check_completability() -> None:
    examples = {e: e.read_text() for e in EXAMPLES if e.exists()}
    if len(examples) != 2:
        failures.append("program: both example systems are required")
        return
    n = 0
    for f in worksheets():
        rows = [ln for ln in section(f.read_text(), "Build your brick").splitlines() if ln.startswith("|")]
        for field in sorted({x for ln in rows for x in re.findall(r"\*\*([^*]+)\*\*", ln)}):
            n += 1
            for e, t in examples.items():
                if f"**{field}**" not in t:
                    failures.append(f"{rel(f)}: field '{field}' not completed in {e.name}")
    for e, t in examples.items():
        if "FICTIONAL" not in t or "Fictional teaching example" not in t:
            failures.append(f"{rel(e)}: must be clearly labeled fictional")
        for brick in range(1, 9):
            if f"## Brick {brick} " not in t:
                failures.append(f"{rel(e)}: missing Brick {brick}")
    stats["worksheet fields checked against both examples"] = n


# 6. Each brick connects to the final system ----------------------------------
def check_system_connection() -> None:
    wb = (PROGRAM / "workbook.md").read_text()
    glance = section(wb, "Your operating system at a glance")
    for f in worksheets():
        brick = re.match(r"# Week \d Worksheet: (.+)", f.read_text()).group(1).replace(" and ", " + ")
        if brick.split(" + ")[0] not in glance:
            failures.append(f"workbook: brick '{brick}' missing from 'Your operating system at a glance'")
    w8 = (PROGRAM / "worksheets" / "week-08.md").read_text()
    if not all(f"☐{i}" in w8 for i in range(1, 9)):
        failures.append("worksheets/week-08.md: 'Bricks in place' must list all 8 bricks")
    sa = section(wb, "Self-assessment checklist")
    boxes = len(re.findall(r"^- \[ \]", sa, flags=re.M))
    m = re.search(r"/ (\d+)\.", sa)
    if not m or int(m.group(1)) != boxes:
        failures.append(f"workbook: self-assessment has {boxes} items but score says /{m.group(1) if m else '?'}")


# 7. Platform independence -----------------------------------------------------
PLATFORM_TERMS = re.compile(r"Claude Code|CLAUDE\.md|permission mode|/init\b|/memory\b|Shift\+Tab|ChatGPT|"
                            r"Gemini|Copilot|Zapier|Marblism|\bSonny\b|Mission Control OS™ demo", re.I)


def check_platform() -> None:
    for f in program_docs() + md_files(TEMPLATES):
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if PLATFORM_TERMS.search(line) and "archive" not in line.lower() and "not a claude code" not in line.lower():
                failures.append(f"{rel(f)}:{i}: platform-specific term: {line.strip()[:70]}")


# 8. Automation claims must be qualified --------------------------------------
QUALIFIERS = re.compile(r"\bnot\b|n't\b|\bunless\b|\bonly if\b|\bclaims?\b|\bnever\b|\bno\b|\bwithout\b", re.I)


def check_automation() -> None:
    for f in program_docs() + md_files(TEMPLATES):
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if re.search(r"automat", line, re.I) and not QUALIFIERS.search(line):
                failures.append(f"{rel(f)}:{i}: unqualified automation claim: {line.strip()[:70]}")


# 9. Goal-prompt framework is consistent where taught -------------------------
def check_goal_prompt() -> None:
    labels = ["GOAL", "CONTEXT", "LIMITS", "DONE LOOKS LIKE"]
    for f in [PROGRAM / "lesson-plans" / "week-07.md", PROGRAM / "worksheets" / "week-07.md",
              TEMPLATES / "goal-prompt.md"]:
        t = f.read_text()
        for label in labels:
            if label not in t:
                failures.append(f"{rel(f)}: goal-prompt label '{label}' missing")
    for f in md_files():
        if f.name not in REVIEW_DOCS and re.search(r"DONE\s*=", f.read_text()):
            failures.append(f"{rel(f)}: outdated label 'DONE =' (use DONE LOOKS LIKE)")


# 10. Accessibility basics -----------------------------------------------------
def check_accessibility() -> None:
    for f in program_docs() + md_files(TEMPLATES):
        text = f.read_text()
        levels = [len(h) for h in re.findall(r"^(#{1,6}) ", strip_code(text), flags=re.M)]
        for prev, cur in zip(levels, levels[1:]):
            if cur > prev + 1:
                failures.append(f"{rel(f)}: heading level jumps from h{prev} to h{cur}")
                break
        for i, line in enumerate(text.splitlines(), 1):
            if "✅" in line and "HUMAN" not in line:
                failures.append(f"{rel(f)}:{i}: ✅ used without the word HUMAN (don't rely on symbols alone)")
        if re.search(r"!\[\]\(", text):
            failures.append(f"{rel(f)}: image without alt text")


# 11. No real personal data or internal records in student-facing material ----
# Contact data is never exempt: applies to review records as well as teaching material.
def check_privacy() -> None:
    email = re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")
    phone = re.compile(r"\(?\b\d{3}\)?[-. ]\d{3}[-. ]\d{4}\b")
    for f in md_files(PROGRAM) + md_files(TEMPLATES):  # every program file, review records included
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if email.search(line) or phone.search(line):
                failures.append(f"{rel(f)}:{i}: looks like contact data")


# 12. Protected marks carry ™ (outside code) ----------------------------------
MARKS = {
    "CJ Moneyway Media": "CJ Moneyway Media™",
    "Moneyway Lab": "Moneyway Lab™",
    "CJ Moneyway Show": "CJ Moneyway Show™",
    "Built For Purpose": "Built For Purpose™",
    "Build It Brick by Brick": "Build It Brick by Brick™",
    "Legacy Over Likes": "Legacy Over Likes™",
}


def check_marks() -> None:
    for f in md_files():
        text = strip_code(f.read_text())
        for bare, marked in MARKS.items():
            for m in re.finditer(re.escape(bare), text):
                if not text[m.start():].startswith(marked):
                    line = text[:m.start()].count("\n") + 1
                    failures.append(f"{rel(f)}:{line}: '{bare}' without ™")


# 13. Unapproved draft slogans stay out of program and templates --------------
DRAFT_SLOGANS = ["crown on", "stay ready", "no days off", "built different", "block to the boardroom"]


def check_slogans() -> None:
    for f in program_docs() + md_files(TEMPLATES):
        low = f.read_text().lower()
        for s in DRAFT_SLOGANS:
            if s in low:
                failures.append(f"{rel(f)}: unapproved draft slogan '{s}'")


# 14. No real prices set; flag dollar amounts and risky claims ---------------
def check_claims() -> None:
    for line in (ROOT / "brand" / "facts.md").read_text().splitlines():
        if line.startswith("|") and re.search(r"\$\d", line):
            failures.append(f"brand/facts.md: price set without approval: {line.strip()}")
    risky = re.compile(r"guarantee|passive income|10x|get rich|overnight|make \$\d", re.I)
    for f in md_files():
        if f.name in REVIEW_DOCS:
            continue
        for i, line in enumerate(f.read_text().splitlines(), 1):
            if risky.search(line) and not re.search(r"\b(no|not|doesn't|don't|never|isn't)\b", line, re.I):
                failures.append(f"{rel(f)}:{i}: possible unsupported claim: {line.strip()[:80]}")
            if f.is_relative_to(PROGRAM) or f.is_relative_to(TEMPLATES):
                for amt in sorted(set(re.findall(r"\$\d+", line))):
                    warnings.append(f"{rel(f)}:{i}: dollar amount {amt} (confirm it is a labeled example)")


# 15. Tables must not directly follow a paragraph line ------------------------
def check_tables() -> None:
    for f in md_files():
        lines = f.read_text().splitlines()
        fence = False
        for i, line in enumerate(lines):
            if line.startswith("```"):
                fence = not fence
                continue
            if fence or i == 0 or i + 1 >= len(lines):
                continue
            prev = lines[i - 1].strip()
            is_table_start = line.startswith("|") and re.match(r"^\|[\s:|-]+\|$", lines[i + 1])
            if is_table_start and prev and not prev.startswith(("|", "#")):
                failures.append(f"{rel(f)}:{i + 1}: table needs a blank line above it")


# 16. Required Gate 2 deliverables exist --------------------------------------
DELIVERABLES = ["README.md", "workbook.md", "facilitator-guide.md", "ai-governance.md", "scorecard.md",
                "evaluation-rubric.md", "support/optional-four-week-support.md", "build-and-validation.md",
                "gate-2-review-report.md", "decision-register.md", *[str(e.relative_to(PROGRAM)) for e in EXAMPLES],
                *[f"gate-3/{g}" for g in ("dry-run-plan.md", "consent-and-privacy-policy.md", "independent-curriculum-review.md",
                  "red-team-findings.md", "accessibility-test-report.md", "session-timing-and-workload-report.md",
                  "learning-outcome-evaluation.md", "defect-and-remediation-register.md", "name-conflict-check.md",
                  "gate-3-executive-readiness-report.md")]]


def check_deliverables() -> None:
    for d in DELIVERABLES:
        if not (PROGRAM / d).exists():
            failures.append(f"program: missing deliverable {d}")
    for t in ["sop.md", "workflow-map.md", "goal-prompt.md"]:
        if not (TEMPLATES / t).exists():
            failures.append(f"templates: missing {t}")


def count_todos() -> int:
    return sum(f.read_text().count("TODO (CJ)") for f in md_files() if f.name not in REVIEW_DOCS)


def main() -> int:
    print("Moneyway Lab™ doc checks")
    for check in (check_links, check_deliverables, check_lesson_plans, check_paths, check_worksheets,
                  check_completability, check_system_connection, check_platform, check_automation,
                  check_goal_prompt, check_accessibility, check_privacy, check_marks, check_slogans,
                  check_claims, check_tables):
        check()
    stats["TODO (CJ) markers"] = count_todos()
    for k, v in stats.items():
        print(f"  {k}: {v}")
    for w in warnings:
        print(f"WARN  {w}")
    for f in failures:
        print(f"FAIL  {f}")
    print("RESULT:", "PASS" if not failures else f"FAIL ({len(failures)})")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
