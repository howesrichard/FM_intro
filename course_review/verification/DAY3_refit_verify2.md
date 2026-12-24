# Day 3 refit (FM_yield_curve, the three yield curve labs, `fm_labs/instructor/`): independent verification 2

Verifier: independent, wrote none of the material and none of the fixes. Date: 24 December 2026.
Nothing in `/home/user/FM_yield_curve` or `/home/user/fm_labs` was edited, staged or committed
(`git status` line counts were 24 and 7 before and after; no file in either tree is newer than my
first script). All work was done on copies in
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/day3_refit_r2/` with a fresh venv built from
the copy's `requirements.txt` plus jupyter, nbconvert, ipykernel, pytest, pycodestyle and pyflakes
(Python 3.13.18, ipykernel 7.4.0, numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2, scipy 1.18.1,
pytest 9.2.0, nbconvert 7.18.0).

To see exactly what the fix round changed I diffed every notebook, lab and text file cell by cell
against the first verifier's pre-fix copy (`work/verify/day3_refit/new` and `.../labs`). I took that
copy as the pre-fix state; I did not make it.

## 1. Verdict

- **Every first-round item is fixed except M10, which the fixer declared as not done.** B1 is fixed
  as far as an edit can fix it: the working tree no longer names a solution file, a commit that
  holds one, a branch, or a way to recover anything. The underlying exposure (the public history
  itself, which already contains the old text) is unchanged and is an owner decision, now recorded
  only in the private repository.
- **No regression found.** Everything runs; stored outputs equal fresh ones; every collapsed
  solution runs and every stated value was reproduced independently; the two moved passages are
  intact in Part B; the labs run and lab 1 fits 35 minutes.
- **No new Blocker. One new Should-fix: the day has no real slack.** The run sheet shows 7 minutes
  of buffer; at my pace the content needs 360.1 of the 360 minutes outside the opening and
  wrap-up, and Block 4 overruns by about 5 minutes with no buffer in it. Section 4 gives a tested
  list of nine moves to Part B that restores 28 minutes of buffer on the run sheet (about 20 at my
  pace).
- **Safe to commit.** The buffer change is a further round of edits and can follow.

### Counts of new problems

| Severity | Count |
|---|---|
| Blocker | 0 |
| Should fix | 1 (N1) |
| Minor | 8 (N2 to N9) |

## 2. First-round items: status and evidence

| ID | Status | Evidence |
|---|---|---|
| B1 solution signposts in public `CONTENT_REVIEW.md` | Fixed in the working tree. Underlying history: owner decision, unchanged | Search of every file of the public working tree, notebook outputs included, for `SOLUTION`, `_sol`, `tutorial_answers`, `git show`, `git log`, the five commit hashes, `c503301`, `origin/2025`, `2025` branch, `recover`, `purge`: no hit. The only commit hashes left are `1c65943` (the error-fix commit on `main`) and `2b9e66c` (the packaging commit); neither holds a solution. The removed text is in `fm_labs/instructor/Day3_private_notes.md`, verbatim, with the options for the owner. What an edit cannot change: `HEAD`, which the first report says is already on `origin`, still contains the old text, and the old solution files are still in the public history. See N6 for the small residue |
| S1 signpost in public `INSTRUCTOR_NOTES.md` | Fixed | The file is gone from the public tree (it was never committed). `fm_labs/instructor/Day3_INSTRUCTOR_NOTES.md` opens "**Private.**"; its history bullet points to `Day3_private_notes.md`. No public file mentions instructor notes (search for `INSTRUCTOR_NOTES`, `instructor notes`, `private_notes`: no hit) |
| S2 "you copied `ReportPDF`" | Fixed | Notebook 2 cell 0: "The report on Day 2 was built by a class called `ReportPDF`"; cell 1: "you do not need to look at it again". Notebook 3 cells 12 and 17 no longer say "copied". Search for `copied` and `recipe` in all seven notebooks: no hit |
| S3 stale cross-day pointers | Fixed | Notebook 3 cell 48: "Day 2 has an example that answers a question of this kind"; cell 57: "The Day 4 material uses the same solver"; notebook 6 "Next": "The Day 4 material uses `assert`, `pytest` and the same solver, `brentq`". None now claims that something was done in class on another day |
| S4 notebook 4 in 20 minutes | Fixed as suggested | Section 1 is at 12:19 (11 minutes), sections 2 and 3 at 14:05 (13), exercise 1 at 14:18 (4). Notebook 4 cell 27 marks the stop for lunch and tells participants to re-run if the kernel stopped. README, the notebook's box, the private notes and the plan addendum agree |
| S5 long stretches with nothing typed | Fixed | Four new typed steps with collapsed solutions (notebook 1 section 8, notebook 3 section 2, notebook 5 section 5, notebook 6 section 2) and two in the AI session. Longest stretch of contact time without a timetabled hands-on step is now about 36 minutes (10:03 to 10:54, either side of the break), inside the plan's 45-minute rule. Each step executed: section 5 below |
| S6 no participant writes a test | Fixed | AI session cell 23 leaves `test_single_payment_returns_its_maturity` as `pytest.fail("the third test has not been written yet")`; the solution is collapsed in cell 24. Sequence tested: section 6 below |
| S7 lab 1 needs `super().method(...)` | Fixed | Lab 1 step 2b has a five-line `ReportingCashFlows` example (I ran it: it works) and explains the recursion trap; step 2a explains why the brackets are no longer empty; "Before you start" lists what is new and adds `Portfolio`. Steps sum to 2 + 4 + 10 + 11 + 8 = 35. Same text in the solution file |
| S8 cut order removes `Portfolio` before the lab | Fixed | Private notes: notebook 3 section 6 is off the cut list and under "Never cut what the lab needs". The four listed cuts each tested by me: Part A with the section removed still runs (notebook 5 without section 6; notebook 6 without section 3; notebook 6 without the illustration; notebook 3 without section 5) |
| M1 heading style | Fixed | All seven notebooks: exactly `# Part A: In class` and `# Part B: Going further (after class)` |
| M2 layout of the box and objectives | Fixed | In all seven the box is in the title cell, is a table with clock times, and the objectives line reads "By the end of Part A you will be able to:" |
| M3 README "two of the three price checks" | Fixed | "the three price checks are G1 (the Day 1 check stays in section 3)" |
| M4 exercise renumbering map | Fixed | Three-row table in the README. Checked against `HEAD` by matching exercise text: old notebook 1 exercise 2 is new exercise 1; old notebook 2 exercises 2 to 4 are new 7 to 9; old notebook 5 exercises 1 and 2 are new notebook 4 exercises 2 and 1 |
| M5 three wrong status entries | Fixed | E17 now "NB3 s2; the remembering is NB3 G3"; E22 now puts the jumps in NB1 G5 and NB5 s6; the `FM_labs` line says the labs have been revised |
| M6 "asks for approval before it runs a command" | Fixed | AI session cell 39: "It asks for approval before an action (it may not ask for every command)". Private notes add it to the confirm list and to the demonstration script |
| M7 the two tools | Fixed | Both exist and work: section 5 below. One small mismatch between a docstring and the code (N4) |
| M8 "jumps at each node" attributed to notebook 1 Part A | Fixed | Notebook 5 cell 49: "The curve assumes, as in notebook 1, section 8, that the forward rate is constant between nodes, so it jumps at each node" |
| M9 "You then wrote classes: `CashFlows` ..." | Fixed | Notebook 6 recap: "You wrote a class of your own, `Holding`, and in the lab a child class of `Bond`. You read and ran the classes of the course" |
| M10 `fm_labs/README.md`, `test*.txt` | Not done, as declared | README still describes "FM Intro Labs"; the three `.txt` files are still there |
| M11 lab 2 against notebook 3 G3 | Fixed | Both sides reworded and `class_reference.md` gained two lines. A small gap remains in the notebook sentence (N9) |
| M12 two instructions for one cell | Fixed | "Paste the code ... in place of the comment line"; the comment says "replace this line with the assistant's code" |
| M13 "(optional)" on after-class exercises | Fixed | No "(optional)" left in any notebook; "(harder)" kept on six exercises |

Regressions looked for and not found: Part A independence; stored outputs; pointers (567 checked by
the tool, plus 58 in the labs by my own script); numbering; README, boxes, private notes and plan
addendum against each other; clock arithmetic of every block; `pycodestyle --max-line-length=100`
and `pyflakes` on modules, tests, tools and samples (clean); `python -m pytest` (119 passed).

## 3. New problems

| ID | Severity | Location | Evidence | Suggested fix |
|---|---|---|---|---|
| N1 | Should fix | Run sheet (README, the seven boxes, `Day3_INSTRUCTOR_NOTES.md`, plan addendum) | 7 minutes of buffer against the 22 to 34 of plan A.4, none of it in Block 1 or Block 4. At my pace the content takes 360.1 of 360 minutes; Block 4 needs 95 of its 90. An overrun there comes out of the exit ticket | The nine moves in section 4: buffer 28 on the run sheet, about 20 at my pace |
| N2 | Minor | Notebook 2 cell 54 | "**Hands-on now (20 minutes).**" The box, cell 76, the README and the plan say 21 | "21 minutes" |
| N3 | Minor | Notebook 5 cell 31 | "Hands-on: bootstrap a curve yourself (5 minutes)": four tasks, about 12 typed lines, the first time participants build a `Portfolio` and a `YieldCurve` themselves. My estimate for three quarters of the room is 7 minutes | Allow 7 (covered by section 4), or say "copy the cells of section 4 and change them" |
| N4 | Minor | `tools/check_pointers.py`, docstring | It says the script reads "the modules, the tests and the tools". The glob list has `*.py` and `tests/*.py` but not `tools/*.py`: a wrong pointer I planted in `tools/build_data.py` was not reported (seven other planted faults were) | Add `"tools/*.py"` to the list, or drop "and the tools" |
| N5 | Minor | `CONTENT_REVIEW.md` line 133 | Edited sentence no longer parses: "Every name that could be imported before can still be imported (...), and so do notebooks written for the old modules." | "..., and notebooks written for the old modules still run." |
| N6 | Minor | `CONTENT_REVIEW.md` lines 11, 122, 123, 152, 483 to 485, 495, 496; also 241, 315, 404 | Six copies of "An owner decision about repository history is recorded privately", under a heading "Repository history", and three pre-existing lines saying files were "moved out", "deleted or renamed in January 2026" or "no longer exist on `main`". No file, commit or branch is named, but the text tells a reader that the history holds something | Delete the "Repository history" section; make rows 7 and 8 "Not applicable to this version". Leave the three finding lines or drop "on `main`" |
| N7 | Minor | `data/README.md` lines 40, 69, 94, 101 to 114; `CONTENT_REVIEW.md` lines 153 and 154 | Owner-only items published in the public repository: "For the course owner to confirm before this repository is shared more widely ... Whether ASX's terms allow those three numbers to be committed to a course repository has not been checked", and "The tag `v1.0.0` ... has not been created. Owner to confirm". Already at `HEAD`, not from this round. The README's `pip install ...@v1.0.0` line cannot work until the tag exists | Owner to decide the data question; then state the outcome, and keep the open question in the private notes. Create the tag at release |
| N8 | Minor | `FM_intro/course_review/DELIVERY_PLAN.md` B.6 (Day 3 row: 36, 182, 29, 30, 55, 28), D.2 line 973 ("Day 3, 13:30, 30 minutes"), E.5 heading ("15:42, 55 minutes") | Not updated to the addendum (33, 178, 47, 35, 60, 7; lab 35; AI at 15:45 for 60). The addendum says the rest of B.2 stands as a record, but B.6, D.2 and E.5 are outside B.2 | One line in each pointing to the addendum, or update the numbers |
| N9 | Minor | Notebook 3 cell 99 (G3), `class_reference.md` lines 73 to 74 | The cell says overriding `set_cash_flows` is a trap because "the parent's constructor will call the child's version, possibly before the child is ready for it", then recommends overriding `_build_cash_flows`, which the parent's constructor also calls before the child is ready. Lab 2 handles it ("store `self.start`; then call `super().__init__(...)`. The order matters") | Add to the cell: "set whatever the helper needs before you call `super().__init__(...)`" |

## 4. Buffer

### 4.1 The amended run sheet against the content

Pace (mine): walk-through = 0.8 minute a code cell, plus 0.5 for a cell of 20 lines or more, plus
0.5 for a deliberate error, plus 1.5 for each "Predict the output", plus 1 minute per 350 words of
text; lecture or demonstration = 0.4 minute a cell, 1 minute per 250 words, 1 minute a prediction;
1.5 minutes to open each new notebook and run its first cell; hands-on steps estimated one by one
for three quarters of the room. Counts are of Part A cells as they now stand.

| Slot | Plan | Mine | Plan minus mine |
|---|---|---|---|
| 09:15 Notebook 1, sections 1 to 5 (22 code cells, 2,340 words) | 24 | 26.7 | -2.7 |
| 09:39 Notebook 1, exercise 1 | 5 | 6.0 | -1.0 |
| 09:44 Notebook 1, sections 6 to 8, with `DF(4)` | 19 | 20.4 | -1.4 |
| 10:03 Notebook 2, sections 1 to 4 | 27 | 23.2 | +3.8 |
| **Block 1 (75 available)** | **75** | **76.3** | **-1.3** |
| 10:45 Notebook 2, sections 5 and 6 | 9 | 8.1 | +0.9 |
| 10:54 Notebook 2, exercises 1 to 3 | 21 | 21.0 | 0 |
| 11:15 Notebook 2, sections 7 and 8 | 13 | 12.3 | +0.7 |
| 11:28 Notebook 3, sections 1 to 3, with the 180-day bill | 25 | 24.7 | +0.3 |
| 11:53 Notebook 3, section 4, with `price_gap` | 15 | 14.2 | +0.8 |
| 12:08 Notebook 3, sections 5 and 6 | 8 | 7.4 | +0.6 |
| 12:19 Notebook 4, section 1 (11 code cells, 1,140 words, 2 predictions) | 11 | 12.4 | -1.4 |
| **Block 2 (105 available)** | **102** | **100.1** | **slack 4.9** |
| 13:30 Lab 1 | 35 | 35.0 | 0 |
| 14:05 Notebook 4, sections 2 and 3 | 13 | 11.6 | +1.4 |
| 14:18 Notebook 4, exercise 1 | 4 | 5.0 | -1.0 |
| 14:22 Notebook 5, sections 1 to 5 | 20 | 20.1 | -0.1 |
| 14:42 Notebook 5, bootstrap a curve yourself | 5 | 7.0 | -2.0 |
| 14:47 Notebook 5, section 6 (8 code cells, 1,070 words) | 9 | 9.9 | -0.9 |
| **Block 3 (90 available)** | **86** | **88.7** | **slack 1.3** |
| 15:15 Notebook 6, sections 1 to 4, with the DV01 step | 30 | 33.0 | -3.0 |
| 15:45 AI session, section 1 | 14 | 13.8 | +0.2 |
| AI session, section 2 with the third test | 10 | 10.3 | -0.3 |
| AI session, exercise A | 18 | 18.0 | 0 |
| AI session, exercise B | 10 | 11.0 | -1.0 |
| AI session, agent demonstration | 8 | 9.0 | -1.0 |
| **Block 4 (90 available)** | **90** | **95.1** | **slack -5.1** |
| **Four blocks (360 available)** | **353** | **360.1** | **slack -0.1** |

**The real slack is nil.** The 7 minutes on the run sheet are used by slots that are budgeted a
little short, mostly notebook 1 sections 1 to 5, notebook 6, and the new hands-on steps. The first
verifier's faster pace (0.75 minute a cell, 400 words a minute of text) would give about 8 minutes;
neither figure is near 22. The distribution is also wrong: Block 4, which ends at the exit ticket,
is 5 minutes over with no buffer, while Block 2 has 5 spare. The lab's 35 minutes has no allowance
for handing the file out and saving it in the right folder.

### 4.2 Recommendation: nine moves to Part B

Each is a whole run of cells that nothing later in class depends on. All five outcomes, the lab,
every hands-on step and the whole AI session stay. I tested the code side on copies: with these
cells taken out, Part A of notebooks 1, 2, 3, 5 and 6 runs alone from a fresh kernel; with the
cells placed at the start of Part B, notebooks 1, 3, 5 and 6 run whole (notebook 2 whole was not
tested).

| # | Notebook, section, cells | What moves | Minutes off the run sheet | Mine | Type | Care needed |
|---|---|---|---|---|---|---|
| a | Notebook 1, section 5, cells 44 to 48 ("A slip to avoid", "How the factors behave") | `1 / 0.96` against 1.04; the two charts of factors against maturity | 3 | 3.1 | W | The two headings sit at the end of cells 43 and 45: split them off |
| b | Notebook 1, section 3, cell 33 and the log-scale sentence | The chart of the approach to the limit | 1 | 0.7 | L | Keep the table and `exp` cell |
| c | Notebook 2, section 7, cells 62 to 64 | The deliberate `ValueError` in `add_cash_flow` (they have just done `raise` in exercise 3) | 2 | 2.2 | W | To G2 |
| d | Notebook 3, section 4, cells 55 (second half), 56, 57 (first paragraph): "Checking the solver against a formula" | `brentq` on the bill against the algebra | 2 | 1.5 | W | Cell 56 starts with `%xmode Context`, which undoes the `%xmode Minimal` of cell 54: leave that line in Part A |
| e | Notebook 3, section 5, cells 59 to 64 | The polymorphism loop and the `isinstance` prediction. Keep the heading and its first paragraph, so the numbering and the lab's "notebook 3, section 6" stand | 3 | 3.3 | L | Section 6 explains `isinstance` itself. Reword the fourth objective, "polymorphism again" in section 6, and the recap bullet |
| f | Notebook 5, section 6, cells 48 and 49 | The forward-rate chart and "Reading the curve" (370 words); the instructor says the two-borrowers point in two sentences | 2 | 2.3 | W | Load, bootstrap, the repricing check, the node table and the first chart stay. Adjust the last recap bullet |
| g | Notebook 6, section 1, cells 13 to 18 | The zero-shift check and the chart of the two curves | 3 | 3.0 | W | `curve_up` (cell 12) stays. Cell 18 is the "What happened" of the chart: check that cell 19 still reads on from cell 12 |
| h | Notebook 6, section 2, cells 34 (from "### DV01 adds up") to 36 | The portfolio DV01 | 2 | 1.5 | W | The hands-on step and its "What happened" stay. Recap: drop "and adds up across a portfolio" or point to Part B |
| i | Notebook 6, section 4, cells 48 (from "### An illustration") to 50 | The invented balance sheet. Already third in the cut order | 3 | 2.7 | L | Keep lesson 2 as one sentence in the lecture |
| | **Total** | | **21** | **20.3** | | |

Resulting run sheet:

| Time | Min | Type | Content |
|---|---|---|---|
| 09:00 | 15 | O | Quiz, outcomes |
| 09:15 | 20 | W 15, L 5 | Notebook 1, sections 1 to 5 |
| 09:35 | 5 | H | Notebook 1, exercise 1 |
| 09:40 | 19 | W 11, L 6, H 2 | Notebook 1, sections 6 to 8 |
| 09:59 | 27 | W | Notebook 2, sections 1 to 4 |
| 10:26 | 4 | B | |
| 10:45 | 9 | W | Notebook 2, sections 5 and 6 |
| 10:54 | 21 | H | Notebook 2, exercises 1 to 3 |
| 11:15 | 11 | W 7, L 4 | Notebook 2, sections 7 and 8 |
| 11:26 | 25 | W 23, H 2 | Notebook 3, sections 1 to 3 |
| 11:51 | 13 | W 8, H 5 | Notebook 3, section 4 |
| 12:04 | 5 | L | Notebook 3, sections 5 and 6 |
| 12:09 | 11 | W | Notebook 4, section 1 |
| 12:20 | 10 | B | If not needed, go on into notebook 4 section 2 |
| 13:30 | 35 | LAB | Day 3 Lab 1 |
| 14:05 | 13 | W | Notebook 4, sections 2 and 3 |
| 14:18 | 4 | H | Notebook 4, exercise 1 |
| 14:22 | 20 | L 3, W 17 | Notebook 5, sections 1 to 5 |
| 14:42 | 5 | H | Notebook 5, bootstrap a curve yourself |
| 14:47 | 7 | W | Notebook 5, section 6 |
| 14:54 | 6 | B | |
| 15:15 | 22 | W 16, L 3, H 3 | Notebook 6, sections 1 to 4 |
| 15:37 | 60 | AI | AI session 2 |
| 16:37 | 8 | B | |
| 16:45 | 15 | O | Wrap-up and exit ticket |

**Totals after the moves.** O 30; L 26; W 164; H 47; LAB 35; AI 60; B 28 (4, 10, 6 and 8 by
block). Total 390. Buffer is inside the 22 to 34 of A.4 and every block has some. Lecture is 26
against a target of 36 to 56, as it already was (33). In-class minutes by notebook become 44, 68,
43, 28, 32, 22 and 60.

At my pace the real slack becomes about 20 minutes: 2.5 in Block 1, 11.9 in Block 2, 3.6 in Block 3
and 2.1 in Block 4. The afternoon stays the tight half, so two standing instructions are worth
writing into the notes: when Block 2 runs to time, start notebook 4 section 2 before lunch (the
notes already allow it); and the first cut stays the rest of notebook 5 section 6 (7 minutes).
The new cut order would be: notebook 5 section 6 (7); notebook 6 section 3 (6).

The same edits have to be carried into the README run sheet and contents table, the seven boxes,
`Day3_INSTRUCTOR_NOTES.md` and the plan addendum, and `tools/check_pointers.py` and
`tools/check_in_class_path.py` should be run afterwards.

## 5. What was run

- **pytest**: 119 passed.
- **Whole notebooks**, fresh kernel, packaged matplotlib settings, no `--allow-errors`: all seven
  exit 0. **Part A alone** (copies cut at the Part B heading): all seven exit 0.
- **Stored against fresh outputs** (text and image hashes, every code cell): identical in
  notebooks 1, 3, 4, 5 and 6. Notebook 2 differs in two memory addresses. The AI session differs in
  the folder name (stored outputs show `/workspaces/FM_yield_curve`, the Codespace), `pytest`
  timings and the wrapping of the dots. Execution counts run 1 to n in all seven.
- **Collapsed solutions**: all 41 code blocks of the six notebooks were inserted after their
  exercise and the notebooks run whole (41 blocks) and as Part A alone (10 blocks). No error except
  notebook 2 exercise 4, a method meant to be pasted into a class (unchanged from `HEAD`). No output
  of any other cell changed with the solutions present, so no solution overwrites a name that later
  cells use. The AI session's solutions were run in the sequence test below.
- **New hands-on steps**, each recomputed without the course classes:

| Step | Uses only | Stated | Recomputed |
|---|---|---|---|
| Notebook 1, section 8: `DF(4)` | `exp_interp` and the two lists of cells 73 and 81 | 0.822423, below 0.823645 | sqrt(0.868489 x 0.778801) = 0.822423 |
| Notebook 3, section 2: 180-day bill | `BankBill(days=...)`, `set_price` (cells 22 and 24) | 97.4904; 5.1994% at 97.50 | 97.4904; 5.1994% |
| Notebook 3, section 4: `price_gap` | `Bond` by keyword (section 3) | 2.9004, 0.1230, -2.5629; then 5.0451% | same; 5.0451% by bisection |
| Notebook 4, exercise 1 | `CashFlows`, `pv` (section 2) | 2,741.29 | 1,000 x (0.958870 + 0.913931 + 0.868489) = 2,741.29 |
| Notebook 5, section 5: bootstrap | cells 19 to 29 | price 99.2279; `DF(1)` 0.953618; three reprice | 99.2279; 0.953618 |
| Notebook 6, section 2: DV01 | `Bond`, `dv01` (cells 26 to 30) | $909.92; $193.57 for the 2-year bond | 909.92; 193.57, from the CSV zero rates with my own bump |
| AI session, section 2: third test | `Bond` by keyword and `pytest.approx`, both in the same cell | 3, whatever the yield | passes with the good sample and with the hand solution |

- **The two tools.** `tools/check_pointers.py`: 567 pointers checked, 0 to look at, exit 0. With
  eight planted faults (a wrong section in a list, a wrong G section, a wrong bare section, a wrong
  exercise, a wrong section in the README, a broken link, a wrong pointer in a test file and one in
  a tool) it reported seven and missed the one in `tools/` (N4). It does not read the labs or the
  private notes, which are in the other repository; I checked those by script (58 pointers in the
  six lab files, all resolve) and the 26 `NB` references in the notes against the real headings (all exist).
  `tools/check_in_class_path.py`: 14 lines of `ok` (seven notebooks, whole and Part A alone), exit
  0, a few minutes, and it left the repository copy unchanged (it works in a temporary
  folder). With a notebook broken on purpose it printed `FAILED` with the error and exited 1. It is
  not part of the test suite, and its docstring says why. Both do what they claim.

## 6. The AI session: tests first

State before any code, as the notebook is written (stub in place) and with the third test written:
both give a collection error, `ModuleNotFoundError: No module named 'duration_tools'`, as cell 27
says. With the empty `duration_tools.py` of exercise A: `cannot import name 'macaulay_duration'`,
as cell 31 says.

State after code:

| Test file | Code | Result |
|---|---|---|
| Third test written | `duration_tools_good.py` | 3 passed |
| Third test written | `duration_tools_coupon_in_dollars.py` | 2 failed, 1 passed; returns 4.9944 and 4.8883 |
| Third test written | `duration_tools_counts_time_zero.py` | 3 failed; about -3.2e16, and `ZeroDivisionError` |
| Third test written | The hand solution of G1 | 3 passed |
| Stub left in | `duration_tools_good.py` | 2 passed, 1 failed with "the third test has not been written yet" |

The participant's test is two lines. Everything it needs is in the cell it is written in (two
`Bond(...)` calls by keyword and two `pytest.approx` asserts directly above), `coupon=0` is
accepted by `Bond`, and three variants a participant might write (positional arguments, `== 3`
with no `approx`, no `ytm`) also pass. Four minutes is enough. Section 6 copies
`ai_session/samples/duration_tests_finished.py` over the test file, so the no-Copilot route does
not depend on the participant's test; that file equals the notebook's cell with the solution
pasted in, apart from its docstring. The agent demonstration's reset step says the cell "holds all
three tests, yours included", which is right.

## 7. Content preservation

- Every cell of the seven notebooks at `HEAD` (690) matched against the 770 cells of the six
  notebooks and the AI session: 394 identical, 206 near, 76 changed, 14 with no close match. The
  first round had 401, 192, 89 and 8 with a different matcher; the first report accounted for each.
- The fix round's own changes, read line by line in the cell diff against the pre-fix copy, are of
  four kinds only: wording the items required; the new hands-on steps and their solutions; time
  boxes; and the two moves. No sentence, code line or exercise was deleted.
- **Notebook 5, the higher-price prediction**: prompt, code cell and "What happened" are in G1
  under "What a higher price does" (cells 63 to 65), unchanged except "the same bond" to "the
  1-year bond of section 3". It uses `value_of_first_coupon` and `df_1y`, both from Part A, and
  prints 0.957392 and 0.961188 (recomputed: 0.961188).
- **AI session, `pytest.raises`**: the paragraph, the `show_test` cell and "What happened" are G2
  (cells 49 to 51), unchanged except the heading level. The recap and notebook 6 exercise 4 now
  point to G2.
- Two old code cells are now inside collapsed solutions, which is what the fix intended: the
  $2,000,000 bond of notebook 6 and the third test of the AI session.

## 8. Labs

- The three solutions exit 0 against the modules and reproduce their stored outputs exactly. The
  three participant versions exit 0 and print only "not finished yet" lines; they hold no stored
  outputs, no execution counts and no solution code.
- The fix round changed text only: lab 1 and its solution (times, "What is new here", the
  `super().method(...)` example, the note on arguments) and one paragraph of lab 2 and its
  solution. Lab 3 is untouched.
- Lab 1 values recomputed without the course classes: 100.0000, 97.1614, 95.3257, 96.2380,
  2.8386, 1.8357, 195.3257, and the five rating prices. All agree.
- **Lab 1 in 35 minutes: doable.** From the morning's Part A it needs `Bond` by keyword (notebook
  3 section 3), inheritance and `super().__init__()` (section 1), overriding (section 2), and
  `Portfolio` with `add_instrument` and `total_value()` (section 6, kept off the cut list). The two
  new ideas are taught in the lab. I walked the steps as a participant would: with step 2a done
  and 2b still `pass`, check 2a passes and check 2b says "not finished yet"; storing the two
  attributes before or after `super().__init__(...)` both work; calling `self.set_ytm` inside
  `set_credit_spread` also gives the right numbers. The private notes put the one-minute
  `super().method(...)` explanation at 13:46, which is where step 2b starts (2 + 4 + 10 minutes).

## 9. Public exposure

- No lab or lab solution is in the public repository: no file whose name contains lab, sol, answer
  or instructor. `ai_session/samples/` holds the three sample answers and the finished test file
  of the unassessed AI exercise, as plan E.5 specifies.
- Solution files, commits or branches holding answers, how to recover them: nothing left (B1).
- Instructor notes: not in the public tree, not mentioned in it.
- Owner-only decisions still in public text: the data terms of use and the missing tag (N7), and
  the "recorded privately" lines (N6).
- Machine paths in stored outputs: only `/workspaces/FM_yield_curve/...` and
  `/usr/local/lib/python3.13/importlib/__init__.py` in the AI session's `pytest` reports.

## 10. Hygiene

- nbformat 4.5 valid for the seven notebooks and the six lab files; cell ids unique; kernelspec
  `python3`; no empty cells.
- "Week": none in either repository's Day 3 files outside the findings kept as written in
  `CONTENT_REVIEW.md`. Self-study wording: only the README's sentence about the refit.
- Em and en dashes: none, including in notebook JSON and the private notes.
- Stray files: none (no caches, `output/`, checkpoints or `.github/` in the public tree; the
  `.github/` in `fm_labs` is tracked). Largest file 447 kB.
- No stale clock time or duration from the old run sheet anywhere in the public tree, the labs or
  the private notes (searched for 15:42, 14:00, 14:20, 12:12, 12:20, 11:17, 11:29, 11:57, 10:57,
  14:50 and the old minute counts).
- README against the notebooks and the plan addendum: every row of the run sheet agrees in time,
  minutes and content. Block sums are 75, 105, 90 and 90. Type totals recomputed from the rows: O
  30, L 33, W 178, H 47, LAB 35, AI 60, B 7, total 390. The contents table (48, 70, 48, 28, 34, 30,
  60 = 318) agrees with the seven boxes, and 318 + 35 + 30 + 7 = 390. The only disagreement is N2.

## 11. What I did not check

- A real Codespace, and GitHub Copilot itself (Ask, Agent, attaching files, the instruction file,
  approvals). The product statements were checked against documentation in round one, not again.
- Timings with real participants. Section 4 rests on the stated pace.
- Whether `fm_labs` is in fact private on GitHub, and what is on `origin` for either repository.
  The public history was not examined again; B1's underlying exposure is taken from round one.
- The finance and the Silicon Valley Bank figures: unchanged cells, not re-derived.
- External links; the live-download cell of notebook 5 G3 (off by default).
- Labs 2 and 3 values were not recomputed again (the fix round changed one paragraph of text in
  lab 2 and nothing in lab 3; both solutions reproduce their stored outputs).
- Python versions other than 3.13. `pip install` of the package (unchanged files).
- The recommended moves as prose: I tested that the code runs with the cells moved, not the
  reworded text, and not notebook 2 as a whole with move c.
- Rendering in VS Code. Other repositories' pointers into this one. The other files of `fm_labs`.
- My cell-match script was stopped before it finished the last 18 cells of old notebook 7; those
  are covered by the cell diff of the fix round, which is complete.

Memory: no fact in this report came from the stored notes.
