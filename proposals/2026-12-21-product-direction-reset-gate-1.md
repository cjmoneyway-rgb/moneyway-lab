# Moneyway Lab™ Product Direction Reset: Gate 1 Architecture Proposal

> **APPROVED with refinements: Gate 1 Executive Decision, 2026-12-22.** Gate 2 materials are in `program/`, and decisions are recorded in
> `program/decision-register.md`. Refinement to D2: "Moneyway Lab™ Podcast Operations" is the educational Path A; the internal operating
> system of The CJ Moneyway Show™ stays separate under CJ Moneyway Media™ and Mission Control OS™ (§7 below is out of scope for this repository's curriculum).
> This proposal is preserved as written below.

**Status (historical): PROPOSAL FOR CJ'S REVIEW.** Nothing in the curriculum has been rewritten yet. Gate 2 waits until CJ approves this architecture.
Not approved for sale, publication, pricing, scheduling, or enrollment. PR #3 stays in draft.

Prepared 2026-12-21 · Applies to draft PR #3 (`claude/moneyway-lab-masterclass-system-px5jjz`) · `video/` not touched.

---

## 0. Organizational framing

- **Moneyway Lab™ is an initiative, not a department.** This proposal sets up no department, staff assignments, or reporting lines.
  Possible future lanes (AI education, automation training, AI literacy, software, Mission Control OS™ demonstrations,
  pilots, licensing, partnerships, digital courses) are **development lanes, not operations**. None of them is built here.
- **The split (DECIDED by CJ, 2026-12-21; see D2):** there are two separate workstreams.
  1. **Moneyway Lab™ program:** the educational product (the shared method, with podcast and entrepreneur paths). This proposal covers it.
  2. **Podcast Operations:** one **internal** operating system for The CJ Moneyway Show™. It is not a course and not sold.
  The two stay separate. Real guest names, contact details, agreements, and show records belong only to internal
  operations and never appear in course materials. Course examples stay fictional. Whether the course may teach
  a *de-identified* version of the show's practices is still Decision D5. Internal operations scope: §7.

## 1. Product architecture

### Purpose
Moneyway Lab™ helps people build a basic operating system around what they are trying to create.

### One method, two paths
```
                    ONE SHARED METHOD (taught first, every week)
VISION → OUTCOME → RESPONSIBILITIES → WORKFLOW → TOOLS → EXECUTION → CHECKPOINT → IMPROVEMENT
                          │                                   │
          ┌───────────────┘                                   └───────────────┐
   PODCAST PATH                                                    ENTREPRENEUR PATH
   beginning / intermediate podcasters                             beginning entrepreneurs
   plan · produce · release · distribute · learn                   offer · relationships · work ·
                                                                   content · follow-up · measurement
```
Each week has the same pattern: **teach the method → show the podcast application → show the entrepreneur application →
the participant builds one brick for their own path.**

### Build It Brick by Brick™: one brick per week
| Week | Brick (tangible output) | Method stage |
|---|---|---|
| 1 | **Vision & Outcome Card** | VISION, OUTCOME |
| 2 | **Responsibility Map** | RESPONSIBILITIES |
| 3 | **Core Workflow Map** (trigger → done, with checkpoints) + start the **Weekly Scorecard** | WORKFLOW, CHECKPOINT |
| 4 | **Source-of-Truth Sheet** + **Tool List** (tools you already have) | TOOLS |
| 5 | **Relationship & Follow-Up Tracker** with follow-up rules | EXECUTION |
| 6 | **Content / Communication Process** + 4-week calendar | EXECUTION |
| 7 | **AI Assist Card** (where AI helps, review boundaries, what never goes in) | TOOLS (selective), CHECKPOINT |
| 8 | **System Test Report** + **Next-Step Plan** | CHECKPOINT, IMPROVEMENT |

At the end of Week 8, the eight bricks together are the participant's **basic operating system**, stored wherever they
already work (paper binder, Google Docs/Sheets, Notion, or similar). The system requires no custom software, paid
integrations, org chart, or AI agents.

### Core vs. optional support
- **8-week core:** delivers the complete basic system for the chosen path. Nothing essential is held back.
- **Optional 4-week implementation support:** office hours for refining, troubleshooting, and extending the system
  (e.g., a second workflow, connecting a tool the participant already pays for). It adds **no new essential lesson**.
  A completion check in the Gate 2 validator will confirm that each core brick is taught inside Weeks 1–8.

### Proposed repository layout (Gate 2; folder names pending CJ, see D2)
```
program/core/                   README, week-01 … week-08, workbook, facilitator-guide,
                                decision-register, qa-report
program/implementation-support/ optional 4-week office-hours guide (no new essentials)
program/examples/               fictional podcast + fictional entrepreneur, used in every week
templates/                      one blank template per brick (9 files)
masterclass/archive/ai-operator-101/   original draft kept intact for reference (not deleted)
scripts/                        validator + PDF build, generalized for the new structure
```

## 2. Audit of draft PR #3 (AI Operator 101)

### Gap: the original eight-week podcast curriculum was not found
I searched this repository (all branches), the `moneyway-journal` repository, and CJ's Google Drive and Notion (keyword
searches for eight-week, podcast curriculum, course, and Week 8). **I found no eight-week podcast curriculum.** So this
proposal **does not claim alignment** with it and does not reconstruct it from memory. The weekly structure below
evaluates the starting structure in the directive. If the original curriculum exists, CJ should supply it (Decision **D4**)
before Gate 2, so its methodology can be kept where the source supports it.

Related items the search turned up but I did **not** use:
- CJ's own podcast operating files in Drive (a guest registry and a guest release-communications tracker). They show
  an existing working practice (e.g., guest emails before and after release), but they contain **real guest names and
  email addresses**. No real data goes into course materials. Whether CJ's practice can be taught (with fictional data
  only) is Decision **D5**.
- Notion pages about Rob Cressy's "Unlimited Method." I did not read or use them. Per the directive, nothing from
  Rob Cressy's course language, exercises, templates, or branding will be used.
- A Notion draft, `Moneyway Lab — Systems vs Prompts Teaching Brief` (Notion page title as written) It looks related, but I did not read or rely on
  it. CJ can point to it if it should inform Gate 2.

### What to reuse (keep, adapt to be tool-agnostic)
| Asset in PR #3 | Reuse as | Where |
|---|---|---|
| Lesson structure: objective → explanation → worked example → exercise → expected output → completion check | The structure for all 8 weeks (add podcast and entrepreneur applications plus a "human-owned" section) | Every week |
| SOP vs end goal (Lesson 1) | "Repeat work gets a workflow; new work gets a defined outcome" | Weeks 1, 3 |
| AI / TOOL / HUMAN ✅ step labels and the four human-approval triggers (sending, money, personal info, live systems) | Checkpoint labels on every workflow step. The triggers widen to the full protected-decision list: spending, publishing, outreach, partnerships, sensitive data | Weeks 3, 5, 6, 7 |
| `templates/sop.md` (trigger, owner, steps, decision, done-when) | Core of the **Workflow Map** template | Week 3 |
| Brick & Bloom wholesale inquiry flow (form → qualify → reply → status) | Seed for the entrepreneur workflow (inquiry → qualification → offer → delivery → follow-up) | Weeks 3, 5 |
| "Facts live in one place" and the "Used in" regenerate checklist (`brand/facts.md` pattern) | **Source-of-Truth Sheet** (tool-agnostic) | Week 4 |
| Organized context files (audience, offer, story, tone) | Vision card fields (audience, offer) and reference docs in the source of truth | Weeks 1, 4 |
| GOAL · CONTEXT · LIMITS · DONE LOOKS LIKE (Moneyway Lab™ original) | A drafting brief for AI, **only** inside Week 7. "DONE LOOKS LIKE" also shapes the Week 1 outcome statement | Weeks 1, 7 |
| Low / medium / high risk tiers (Lesson 3) | Deciding what AI may draft and what a person must own | Week 7 |
| Plan → Build → Review → Test loop | A test cycle: run the system for real, review it, fix it | Week 8 |
| Workbook layout: steps → completed example → your turn → templates → final assignment → self-assessment | Workbook layout, with paired podcast and entrepreneur examples | Workbook |
| Facilitator guide: outcomes, prep checklist, timed run of show, talking points, troubleshooting, offline fallback, privacy, facilitator rules | Per-week facilitator pages | Facilitator guide |
| "Every exercise works on paper, without AI" | A core program principle | All |
| `scripts/check_docs.py`: link, ™ mark, draft-slogan, unset-price, risky-claim, and table checks; defect-injection test approach | Keep all of these. Generalize module paths and add week checks (see §5) | Validation |
| `scripts/build_workbook_pdf.sh` (pandoc → Chromium PDF) | Keep. Parameterize the source, title, and footer | PDF |
| Decision register and QA report formats | Keep for the new program | Governance |
| `brand/`, `facts.md`, `inbox/`, root `CLAUDE.md` | Repository operations. Keep them, and update the references from AI Operator 101 to the new program | Repo |

### What to replace (teaches Claude Code operation, not system-building)
| Content in PR #3 | Why it's replaced | Replacement |
|---|---|---|
| Lesson 2: CLAUDE.md, memory types, `/init`, `/memory`, `~/.claude` paths | Tool-specific setup. Participants don't need Claude Code to have a system | Week 4: a tool-agnostic "system home" and source-of-truth rules |
| Lesson 3: permission modes, Shift+Tab, `--permission-mode`, Auto/Bypass | Product operating instructions | The risk tiers stay (Week 7). The rest moves to the archive |
| `templates/CLAUDE-starter.md` | Claude Code-specific | Becomes an optional appendix, "If you use an AI tool with project instructions," or moves to the archive (D7) |
| Course name "AI Operator 101" and the line "Most people talk to AI. Operators run it." | Positions AI operation as the product | A new working title is needed (D3) |
| 90-minute single-workshop run of show and Claude Code demo scripts | Wrong format and focus | Eight weekly sessions (length pending D6) |
| QA items verifying Claude Code platform details; decision D3 (re-verify the platform) | No longer core | Archived with the module |

### What to remove from the core (keep in the archive, don't delete)
Lessons 02 and 03 in full, the Claude Code demo scripts, and the `CLAUDE-starter` template. They move to
`masterclass/archive/ai-operator-101/`, and the source log stays with them. Anything from Lessons 01 and 04 that is
reused keeps its attribution in `masterclass/sources/`.

### What's missing (must be created in Gate 2)
- Every podcast-path application (no podcast methodology exists in the repo).
- Every entrepreneur-path application (offer definition, lead qualification, delivery, customer follow-up).
- A fictional podcast example (PR #3 has only the fictional candle shop).
- Templates for 6 of the 9 bricks: vision card, responsibility map, relationship tracker, content process,
  AI assist card, test report/next-step plan, plus the weekly scorecard.
- Measurement. PR #3 has none. **A design issue in the starting structure:** if measuring begins in Week 8, there's
  no baseline. Recommendation: start a two-number Weekly Scorecard in Week 3 so Week 8 compares about 5 weeks of data.
- An explicit TOOLS step. The starting structure has no week named for tools. Recommendation: Week 4 covers
  "information + tools you already have," and Week 7 covers AI as one tool.
- The optional 4-week implementation-support guide.
- An accessibility pass (flagged open in PR #3's QA report).

## 3. Eight-week core: evaluation and proposal

**Evaluation of the starting structure:** keep the order. It follows the method, and AI comes in Week 7, after
participants have a working process to assist. Three adjustments are proposed: (1) Week 1 includes an **offer statement**
for entrepreneurs, because offer is the entrepreneur's equivalent of the show concept; (2) Week 3 starts the **scorecard**;
(3) Week 4 carries the **TOOLS** step.

Fictional examples used all eight weeks (names checked against nothing yet; no trademark search run):
- **Podcast path:** *Corner Table Talk* (fictional), a biweekly interview show about neighborhood small businesses, one host plus a volunteer editor.
- **Entrepreneur path:** *Brick & Bloom Candle Co.* (fictional, carried over from PR #3), a one-person candle maker taking custom and wholesale orders.

---

### Week 1 — Vision, audience/customer, and outcome
- **Objective:** Say in plain words what you are building, who it's for, and what "working" looks like in 90 days.
- **Teaching example:** A food truck owner writes, "Lunch for office workers on Elm St.; done looks like 3 days a week, sold out by 1:30, with no 10 p.m. prep." The outcome is something they can check, not a wish.
- **Podcast path:** *Corner Table Talk* defines its listener ("people who want to support local shops"), its promise, its cadence (biweekly), and a 90-day outcome: "6 episodes released on schedule, every guest thanked within a week."
- **Entrepreneur path:** Brick & Bloom writes an **offer statement** (who buys, what problem, what they get, how they buy) for one offer, custom event candles, and a 90-day outcome: "every inquiry answered within 2 business days; 10 orders delivered on time."
- **Assignment / output:** the **Vision & Outcome Card** (one page: vision, audience or customer, show concept or offer, 90-day outcome, "done looks like").
- **Completion check:** A peer can read the card and say who it serves and how you'll know it's working. The outcome is observable, not a feeling.
- **Facilitator support:** a blank card and two completed cards, path breakouts, and a 2-minute peer read-back. Watch for outcomes stated as income promises and redirect to process outcomes.
- **Human-owned:** the vision, audience, offer, and what counts as success. AI may help reword; it doesn't choose.

### Week 2 — Map the work and recurring responsibilities
- **Objective:** List the work you actually do, how often, and who owns it, so nothing depends on memory.
- **Teaching example:** A household lists recurring chores with frequency and owner, then spots what nobody owns (the recycling).
- **Podcast path:** booking guests, prep, recording, editing, show notes, publishing, sharing, guest thank-you, and checking listens. Each gets a frequency (per episode, weekly) and an owner (host, editor, "nobody yet").
- **Entrepreneur path:** answering inquiries, quoting, making product, shipping, invoicing, posting, following up, and bookkeeping. Each gets a frequency and an owner (owner, helper, tool, "nobody yet").
- **Assignment / output:** the **Responsibility Map** (task · frequency · owner · time it takes · keep / simplify / stop).
- **Completion check:** at least 10 recurring tasks, each with one named owner; every "nobody yet" is circled; one task is marked to stop or simplify.
- **Facilitator support:** a sticky-note mapping activity (works on paper), plus prompts for hidden work (waiting, chasing, re-finding files).
- **Human-owned:** who owns what, and what to stop doing. Responsibility is never assigned to "AI."

### Week 3 — One simple workflow from trigger to completion
- **Objective:** Write one repeatable workflow from what starts it to what "done" means, with checkpoints marked.
- **Teaching example:** Making a doctor's appointment: trigger (a symptom), steps, a decision ("in network?"), done (the appointment is on the calendar and confirmed). The PR #3 lesson on repeat work vs. new work fits here.
- **Podcast path:** guest intake → interview preparation → recording → release → follow-up. Each step is labeled TOOL / HUMAN ✅ / AI-draft, with a decision ("guest fits the show?").
- **Entrepreneur path:** inquiry → qualification ("event date and quantity fit?") → offer/quote → delivery → follow-up. HUMAN ✅ comes before any quote or message is sent.
- **Assignment / output:** the **Core Workflow Map** (trigger, 5–8 steps, owner per step, one decision, checkpoints, done-when) and the **Weekly Scorecard**, started with two numbers. Podcast example: days from recording to release; guests followed up within 7 days. Entrepreneur example: inquiries answered within 2 business days; orders delivered on time.
- **Completion check:** The map has a trigger, a decision, a done-when, and a HUMAN ✅ before anything that sends, spends, publishes, or uses personal data. The participant ran the workflow once (or walked through it with a past real case) and logged the first scorecard entry.
- **Facilitator support:** the workflow template (from PR #3's SOP worksheet), a walk-through demonstration, and help narrowing the scope ("one workflow, not the whole business").
- **Human-owned:** the checkpoints and the decision rules.

### Week 4 — Information, files, decisions, source of truth (and tools)
- **Objective:** Decide where each kind of information lives, which copy is official, and which tools you'll use, starting with what you already have.
- **Teaching example:** A family keeps one shared calendar as the official schedule. A date on a sticky note doesn't count until it's on the calendar. PR #3's "facts live in one place" and its "Used in" checklist fit here.
- **Podcast path:** One home for episodes (status, files, show notes), one guest list, one place for official links and show description. A naming rule like `E012-guestlastname-final.mp3`.
- **Entrepreneur path:** One home for prices and policies, one customer/order list, one folder per order, and a decision log ("raised wax cost → new price effective…"). Prices come from one sheet only.
- **Assignment / output:** the **Source-of-Truth Sheet** (information type → official home → who updates it → privacy level) and the **Tool List** (what each existing tool is for, and what's missing; no purchase required).
- **Completion check:** Every item in the Week 3 workflow points to an official home; there's one naming rule; sensitive data (contacts, payments) is marked; no new paid tool is required.
- **Facilitator support:** a "where does this live?" sorting exercise, plus a privacy reminder. Steer people away from tool shopping.
- **Human-owned:** which copy is official, who can see sensitive data, and any decision to buy a tool (spending).

### Week 5 — Relationship and follow-up process
- **Objective:** Track the people your work depends on and set rules so follow-up happens on time.
- **Teaching example:** A coach keeps a simple list of players' parents with "last contact" and "next step," and checks it every Monday.
- **Podcast path:** guests (invited → booked → recorded → released → thanked → stay-in-touch), plus listeners who write in. Follow-up rules, for example: confirm with the guest before recording; send the release link after the episode goes live.
- **Entrepreneur path:** leads and customers (inquiry → quoted → ordered → delivered → follow-up → repeat/referral), plus referral partners such as event planners. Follow-up rules, for example: check in 3 days after a quote; ask for a review 1 week after delivery.
- **Assignment / output:** the **Relationship & Follow-Up Tracker** (name · stage · last contact · next step · due date), 3–5 follow-up rules, and approved message templates. Fictional data in class.
- **Completion check:** The tracker has stages matching the Week 3 workflow, every row has a next step and a date, the rules have timing, and outreach templates are marked HUMAN ✅ before sending.
- **Facilitator support:** a tracker template (sheet or paper), and message-template review in pairs. Remind participants that real contact data stays out of class and out of AI tools unless they're permitted.
- **Human-owned:** every message actually sent, relationship judgment, partnership decisions, and contact data.

### Week 6 — Content or communication process
- **Objective:** Build a repeatable process that turns your work into communication on a pace you can keep.
- **Teaching example:** A church volunteer team writes the weekly bulletin from one checklist and one deadline.
- **Podcast path:** a per-episode release kit (title, description, show notes, 1–3 clips or quotes, where it gets shared) and a distribution checklist, on a 4-week calendar tied to the release cadence.
- **Entrepreneur path:** a communication rhythm about the offer: one customer-story post, one behind-the-scenes post, and one reminder to existing customers each month, with a checklist from idea to approved to posted.
- **Assignment / output:** the **Content / Communication Process** (steps, owner, approval point, channel) and a **4-week calendar**.
- **Completion check:** The process has an approval step before publishing, the calendar matches the capacity on the Responsibility Map, and one item has been produced in draft.
- **Facilitator support:** calendar template, a capacity check ("can you really do this every week?"), and examples at a beginner pace.
- **Human-owned:** what gets published, when, and where; claims made in public; use of guests' or customers' names and images.

### Week 7 — Use AI selectively on a proven process; set human-review boundaries
- **Objective:** Choose one or two steps in a process you've already run where AI can help clarify, draft, organize, compare, or check, and set the review rules.
- **Teaching example:** Using AI to turn messy meeting notes into a checklist, then checking it against the original notes. The AI version is a draft until a person checks and tests it.
- **Podcast path:** AI drafts interview questions from the guest's public bio, or drafts show notes from the episode outline. The host verifies facts, names, and tone, and approves before publishing.
- **Entrepreneur path:** AI drafts a quote-reply email from the price sheet, or compares two supplier options against stated criteria. The owner checks every price against the Source-of-Truth Sheet and sends it personally.
- **Assignment / output:** the **AI Assist Card** (which step · what AI does · the brief, using GOAL · CONTEXT · LIMITS · DONE LOOKS LIKE · who reviews · what never goes into an AI tool · risk tier), plus one tested before/after example.
- **Completion check:** AI is attached only to steps that already exist in the participant's workflow; every AI step has a named human reviewer; the "never goes in" list includes personal and payment data; no step is called "automated" unless a real connection and confirmation exist.
- **Facilitator support:** a demonstration in one general AI chat tool (no specific product required), a paper alternative for participants without AI access, and the risk-tier table from PR #3.
- **Human-owned:** final review of every AI draft; deciding which data never goes into AI; any choice to connect AI to accounts.

### Week 8 — Test, find bottlenecks, measure, present the next step
- **Objective:** Run the whole system for a real week, find where it slows down, compare the scorecard to Week 3, and choose the next improvement.
- **Teaching example:** A bakery times each step on a busy morning and finds that everyone waits on one oven, so they fix the oven bottleneck, not the whole bakery.
- **Podcast path:** Run one episode cycle end to end. Find the bottleneck (e.g., editing takes 9 days). Compare days-to-release with Week 3. Plan: batch-record two episodes.
- **Entrepreneur path:** Run inquiry → follow-up on live or recent orders. Find the bottleneck (e.g., quotes wait on cost math). Compare response time. Plan: a pre-priced quote sheet.
- **Assignment / output:** the **System Test Report** (what ran, where it stuck, scorecard before/after, what to change) and a one-page **Next-Step Plan**, presented to the cohort in 3 minutes.
- **Completion check:** All eight bricks exist; the system ran at least once end to end; one bottleneck is named with evidence; the next step is one change with an owner and a date.
- **Facilitator support:** a presentation template, a feedback protocol, and a reminder that results are reported as observed, not promised. Explain the optional support period without upselling essentials.
- **Human-owned:** judging the results, deciding what to change, and any spending, hiring, partnership, or launch decision.

---

## 4. Week-by-week comparison with PR #3

| Week | Proposed brick | Retained from PR #3 | Changed | Removed | Missing / new |
|---|---|---|---|---|---|
| 1 | Vision & Outcome Card | Audience/offer file ideas; "done looks like" | Moves from AI context to the participant's own vision | — | Offer statement; 90-day outcome; both path examples |
| 2 | Responsibility Map | — | — | — | Entirely new |
| 3 | Core Workflow Map + Scorecard | SOP vs end goal; SOP template; AI/TOOL/HUMAN ✅; wholesale flow | Steps become owned steps and checkpoints, not AI instructions | AI-centric framing of Lesson 1 | Podcast workflow; scorecard |
| 4 | Source-of-Truth Sheet + Tool List | Facts in one place; "Used in" checklist; organized files | Generalized from `CLAUDE.md`/`brand/` to any tool | CLAUDE.md, memory types, `/init`, `/memory` | Naming rules, privacy levels, tool list |
| 5 | Relationship & Follow-Up Tracker | CRM statuses idea from the wholesale flow | Becomes a simple tracker (no CRM required) | — | Follow-up rules; guest lifecycle; customer lifecycle |
| 6 | Content / Communication Process | Approval-before-publishing rule | Expanded into a process and calendar | Fall-caption prompt as the main teaching | Release kit; communication rhythm; capacity check |
| 7 | AI Assist Card | Goal prompt (4 parts); risk tiers; "AI drafts, people approve"; "don't assume AI can send" | AI becomes one assist on a proven step, not the product | Permission modes, Plan mode, Shift+Tab, Bypass/Auto | "Never goes in" list; before/after test |
| 8 | System Test Report + Next-Step Plan | Plan → Build → Review → Test; self-assessment format | Applied to the whole system | 90-min close + exit quiz | Bottleneck analysis; scorecard comparison; presentation |

## 5. Gate 2 validation plan (what will be checked, and what can't be)
**Automated (extend `check_docs.py`):** links, ™ marks, draft slogans, unset prices, risky claims, and tables (all kept); each
week file has all 8 required sections (objective, teaching example, podcast path, entrepreneur path, assignment/output, completion check,
facilitator support, human-owned); each brick has a template; no core week depends on implementation-support content;
no "automated"/"automatically" claim without a nearby qualifier; no Claude Code operating terms in the core; examples
are marked fictional; podcast and entrepreneur sections differ in substance (not just a label swap; heuristic).
**Rendered:** workbook PDF built and page images inspected.
**Can't be verified by document checks:** whether the program works for real learners, session timing in practice,
how well the entrepreneur instruction lands, accessibility with assistive tech, and legal/IP clearance. **Passing the checks
does not mean the program is ready to sell or deliver.**

## 6. Decisions for CJ
| # | Decision | Options | Recommendation |
|---|---|---|---|
| **D1** | **Teach the two paths together in one cohort, or separately?** | (a) One cohort: method taught together, path breakouts each week; (b) separate podcast and entrepreneur cohorts; (c) self-paced with path tracks | **(a) for a pilot.** It fits "one method," keeps small pilot cohorts viable, and lets participants learn from the other path. Risk: one path feels secondary. Mitigation: equal example time, path-specific breakouts, and facilitators who can support both paths. Revisit after the pilot. |
| **D2** | **What does "divide it" mean?** | — | **DECIDED (CJ, 2026-12-21): (b).** Podcast Operations is one internal operating system for The CJ Moneyway Show™, separate from the educational product. Open sub-decisions are D11–D13. |
| D3 | Working title for the program (AI Operator 101 retires) | CJ to name | Use "Moneyway Lab™ Core Program (working title)" until decided |
| D4 | Supply the original eight-week podcast curriculum, if it exists | Upload to `inbox/` or point to its location | Needed before Gate 2 to keep its methodology |
| D5 | May CJ's own podcast practices (seen in Drive) inform the podcast path, using fictional data only? | Yes / No / Only after CJ walks through them | Only after CJ walks through them; never use real guest data |
| D6 | Session format and length | e.g., 60, 75, or 90 min weekly; live or recorded | 75 min (25 teach, 40 build, 10 share), validated in a dry run |
| D7 | Fate of the Claude Code material | Archive / optional appendix / separate future module | Archive now; consider it as a separate future module |
| D8 | Fictional examples: keep Brick & Bloom; approve *Corner Table Talk* | Approve / rename | Approve after a basic name search before any publication |
| D9 | Include the optional 4-week implementation support? | Yes / No / Decide after the pilot | Draft it in Gate 2; offering it is a later decision (no price or date) |
| D10 | Where Gate 2 work is pushed | Update PR #3's own branch, or keep working on `claude/happy-cannon-3glzgd` and retarget | Needs CJ's go-ahead to push to the PR #3 branch |

| D11 | Where the show's operating system lives | (a) `podcast-operations/` folder in this repo, **structure only** (SOPs, checklists, templates, stage definitions), with live records staying in the existing Google Sheets; (b) a separate private repository; (c) Notion | **(a) or (b), structure only.** Never commit real guest contact data, agreements, or email content to Git. Git history is permanent. |
| D12 | Which existing show files are the official sources of truth (e.g., the guest registry and the guest release-communications tracker in Drive) | CJ confirms the list | Confirm before anything is mapped |
| D13 | Who owns the show's operating system and approves changes to it | CJ names an owner | Keep within existing roles. No new department or assignment is created here |

Open items carried over from PR #3's decision register (brand colors, fonts, slogans, bio, prices, dates, legal review)
stay open. They aren't resolved by this proposal.

## 7. Podcast Operations: internal operating system for The CJ Moneyway Show™ (scope proposal only)
**Not started.** It will be built after CJ approves this scope and answers D11–D13. It is separate from the course, and nothing from it is sold or published.

The same method applies, with CJ's real show as the subject:

| Piece | What it documents | Source |
|---|---|---|
| Show vision and outcome | Show purpose, audience, cadence, and what "working" means | CJ supplies it (not invented) |
| Responsibility map | Who does each recurring show task (CJ, team members, tools) | CJ and the team confirm it |
| Guest lifecycle workflow | From pitch or application through booking, prep, recording, release, communications, and stay-in-touch, with HUMAN ✅ before every outreach | Mapped from how the show actually runs today, confirmed with CJ |
| Source-of-truth map | Which sheet or folder is official for guests, episodes, release dates, and agreements | Existing Drive files (D12) |
| Release & distribution checklist | Per-episode steps from final edit to published and shared | CJ and the team confirm it |
| Weekly operating scorecard | 2–3 numbers the show already tracks or can track | CJ chooses them |
| AI assist boundaries | Where AI may draft (e.g., prep notes, show-notes drafts) and what never goes into AI tools | CJ approves |

Boundaries: no outreach, publishing, scheduling, CRM or email access, account connections, or spending happen as part of building this.
Documenting a process does not automate it. Real records stay where they already live.
