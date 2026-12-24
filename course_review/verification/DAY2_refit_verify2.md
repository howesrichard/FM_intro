# Day 2 refit (FM_equity_research, Day 2 Lab 1, instructor notes): independent verification 2

Verifier: independent, wrote none of the material and none of the fixes. Date: 24 December 2026.
Nothing in `/home/user/FM_equity_research` or `/home/user/fm_labs` was edited, staged or committed
(`git status` shows the same 23 lines in the public repository before and after; the Day 2 files of
both repositories are byte-identical to my copies at the end of the work). All work was done on
copies in `/tmp/claude-0/s/423323922360/scratchpad/work/verify/day2_refit_r2/` with a fresh venv
built from the copy's `requirements.txt` plus jupyter, nbconvert, ipykernel, pytest and pyflakes
(Python 3.13.18, ipykernel 7.4.0, numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2, scipy 1.18.1,
pytest 9.2.0, nbconvert 7.18.0, fpdf2 2.9.0, openpyxl 3.1.5, lxml 6.2.1, yfinance 1.9.0).
`HEAD` is `a2417a9`.

To see exactly what the fix round changed I diffed every notebook, lab and text file cell by cell
against the first verifier's pre-fix copy (`work/verify/day2_refit_r1/repo` and `.../labs`). I took
that copy as the pre-fix state; I did not make it. The session was paused for about three hours
part-way through; I compared the live repositories with my copies afterwards and the Day 2 files had
not changed.

## 1. Verdict

- **Every first-round item is fixed, or settled by a recorded decision.** S1 (timing): the three
  moves were made and every document agrees. S2 (AI session): the confirm row and the sentence
  were added. S3 (credential wording): the residual sentences are gone from the working tree.
  M1 and M3 to M11 are fixed or decided. M2 is fixed in part (section 3, N2 and N6).
- **No Blocker and no Should fix.** Everything runs whole and as Part A alone; stored outputs equal
  fresh ones; every collapsed solution runs; every value in the hands-on steps, the in-class
  exercises, the AI session and the lab was recomputed without the course modules and agrees.
- **Two small regressions from the fix round** (both Minor): a pointer in notebook 2 still says
  "Exercise 1" for the exercise that became exercise 2 (N1), and three places now say that list
  comprehensions were taught in "the pre-work app", which does not teach them (N2).
- **The day fits with real slack of about 30 minutes** at my pace (6.1, 9.1, 8.0 and 6.5 by
  block), against 35 on the run sheet. No block is short and no passive stretch is over about
  18 minutes.
- **Safe to commit.** What an edit cannot change is unchanged: a key-like string is still in the
  public history (62 of 75 commits reachable locally, counted without printing; none in `HEAD` or
  the working tree). Its revocation is the open owner action of course decision C11.

### Counts of new problems

| Severity | Total | Attributable to builders | Plan, cross-day or pre-existing |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Should fix | 0 | 0 | 0 |
| Minor | 6 | 2 | 4 |

Attributable to the builders' own work (fix round), by group:

| Builder group | Blocker | Should fix | Minor |
|---|---|---|---|
| 1 Notebooks 1 and 2 | 0 | 0 | 1 (N1) |
| 2 Notebooks 3 and 4 | 0 | 0 | 0 |
| 3 Notebooks 5 and 6, task sheet, README, CONTENT_REVIEW, tools | 0 | 0 | 1 (N2) |
| 4 AI session | 0 | 0 | 0 |
| 5 Lab and instructor notes | 0 | 0 | 0 |

## 2. First-round items: status and evidence

| ID | Status | Evidence |
|---|---|---|
| S1 real slack about 19 minutes, Block 3 over | Fixed | The addendum to `Day2_run_sheet.md` makes the three moves. Notebook 2: the book-value exercise is exercise 1 (8 minutes at 11:36) and the P/E at a lower price is exercise 2 in Part B. Notebook 3: sections 7 and 8 are at 12:16 and 12:20; a cell after section 8 marks lunch and says to rerun if a cell gives a `NameError`; 13:30 is a 3-minute restart. Briefing 13 minutes, repository created after class. README run sheet, the seven boxes, the lab, the task sheet's line, the instructor notes and the addendum agree on every clock time and minute (section 4). The "39" is gone from the notes. My re-timing: 29.7 minutes |
| S2 Ask may read the workspace | Fixed as suggested | AI session cell 15: "**If the answer uses the names in `dcf.py`, or passes all five checks**, look at what the response says it used: the assistant read more than your prompt." Instructor notes, "To confirm": a new row that names the risk, quotes the documentation and asks for a decision before the day. I re-read the three documentation statements today (section 6). The dry run itself is still to be done, as the notes say |
| S3 credential wording in public `CONTENT_REVIEW.md` | Fixed in the working tree. History: owner action, unchanged | "Most serious single issue", "Secrets: searched for (E1)" and "A credential was not handled as the course teaches" are gone; E1 and D2 read "With the course owner" in every column; "where API keys go" left the "three points" sentence (now "two points"); G10's location no longer says "See E1"; the two "NewsAPI" lines under "not checked" are reworded. Each removed string is in `fm_labs/instructor/Day2_private_notes.md` (checked by exact search, 11 strings). Rows E6, P15, S3 and the overlap table still name the removed NewsAPI example, which by itself says nothing about a key. `HEAD`'s copy of the file, already pushed, still has the old wording (5 lines) |
| M1 two recap sentences of notebook 1 | Fixed | Cell 101: "**Part B adds:**" with the `resample("YE")` bullet and the `rolling(n)` bullet, the second word for word as at `HEAD` |
| M2 "Day 1" for things taught in the pre-work app | Fixed in part | Dictionaries and `.get()`, `None` (notebook 2 cell 76), bond pricing, f-string formats, `str.replace`, text, lists and dictionaries now say "the pre-work app". I checked each against the app's lesson sources (`FM_intro/python_basics_app/lessons_src`, modules 4 to 6): all are there. List comprehensions are not (N2). The remaining "Day 1" pointers: N6 |
| M3 "two traps" against "two more traps" | Fixed | Notebook 4 G1 is "The same trap by another route, and a second trap"; README contents row matches. Part A still says "It sets two traps" and points to G1 for the second: consistent |
| M4 "Where you met it" | Fixed | Notebook 6 cell 5: "Where it is built" |
| M5 "In class, stop here" in two notebooks only | Fixed | The line is under the Part B heading of notebooks 1, 2, 3, 4 and 6 and the AI session, each naming what comes next (notebook 2, 3, 4, 6, the lab, the briefing). All six are true of the run sheet |
| M6 lab step 3 wording, `dcf.wacc?` | Fixed | "Each is the module's version of a calculation you made in notebook 3"; the help row says `help(dcf.wacc)` (Day 1). `help()` is in FM_intro notebook 6 section 9, which plan C.2 teaches at 10:00 on Day 1 |
| M7 "starts from revenue of 864.0" | Fixed | Solution cell 29: "shows FY2027 revenue of 864.0" |
| M8 "The labs are ... distributes it" | Fixed | "The lab is not in this repository; the instructor distributes it." |
| M9 in-class check outside the tests | Decided and recorded | Addendum "Other decisions" and `CONTENT_REVIEW.md` line 129 give the reason (needs nbconvert). The script passes on all seven files |
| M10 nbformat 4.4 without cell ids | Fixed | All eight public notebooks and both lab notebooks are nbformat 4.5 with an id on every cell, and validate |
| M11 machine path in an old finding | Fixed | No `/home/`, `/tmp/`, `/root/` or `/workspaces/` in any public file, lab file or Day 2 note |

Regressions looked for and not found: Part A independence; stored outputs; the content of every
`HEAD` cell (section 5); the clock arithmetic of every block; numbering; public names (55 names of
the five modules, signatures and class members identical at `HEAD` and now); `task_sheet.ipynb`
(identical to the first-round copy; against `HEAD` only pointers, "week" wording, the AI sentence
and the one line under the title); modules, tests and tools (identical to the first-round copies).

## 3. New problems

| ID | Severity | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|---|
| N1 | Minor | `2_statements_and_ratios.ipynb` cell 70 (section 6, "What happened") | "**Always say which.** Exercise 1 asks what it means when the forward figure is the lower one." After the swap, exercise 1 is book value per share. The forward and trailing P/E question is exercise 2, in Part B. `tools/check_pointers.py` cannot see it, because an exercise 1 exists | "Exercise 2, in Part B, asks ..." | Group 1 (fix round) |
| N2 | Minor | `5_fpdf2_layout_guide.ipynb` cell 1 (prerequisites table) and cell 34; `6_building_the_report.ipynb` cell 60 (G4); `Day2_run_sheet.md` addendum, "Other decisions" | The three cells say list comprehensions come from "the pre-work app", and the addendum says the app "teaches all of them in its present form". The app's lessons do not mention list comprehensions: no "comprehension" in `python_basics_app/lessons.json` or `lessons_src/`, and the only comprehension-shaped text is inside hidden checking code. They are taught in FM_intro notebook 5, section 5 (reviewed version), which plan C.1 makes reference material, not Day 1 teaching. All three cells are after-class material, so nothing in class breaks | "FM_intro notebook 5 (the written version of the app's lists module)", or one sentence where first used: "`[f(x) for x in items]` builds a list in one line". Correct the addendum's sentence | Group 3 (fix round); the addendum's claim is the allocation step's |
| N3 | Minor | `FM_intro/course_review/DELIVERY_PLAN.md` B.1 (line 134), B.6 (Day 2 row: 47, 40, 159, 35, 35, 50, 24), D.3 ("35 minutes"), E.4 heading ("15:35, 50 minutes") | None points to `run_sheets/Day2_run_sheet.md`, which now gives 43, 19, 154, 46, 38, 55, 35 and a session at 15:23 for 55 minutes. B.3 and E.6 carry such a line for Day 4 | Add "*Amended by `course_review/run_sheets/Day2_run_sheet.md` and its addendum, which win where they differ.*" under B.1 and E.4 | Plan |
| N4 | Minor | Run sheet section 3 (outcomes table), outcome 2 | After move 1 no participant computes an EPS or a P/E in class. Outcome 2 is taught in notebook 2 sections 4 to 6 and practised on a neighbouring ratio: exercise 1 converts book value per share at the balance-date rate, dates it and compares it with Yahoo's 14.26. The table still lists "exercises 1 and 2". This follows from the first report's own recommendation | Leave the timetable. Update the table's cell to "exercise 1 (exercise 2 with time in hand)", and at 12:26 use the time in hand for exercise 2 first, as the notes already say | Plan and verifier 1 |
| N5 | Minor | `data/README.md` line 7 | "Whether these files may be redistributed with the course is for the course owner to confirm." An owner question in a public file. Unchanged from `HEAD` | Owner decides; then state the outcome and keep the open question in the private notes | Pre-existing |
| N6 | Minor | Notebooks 1 to 6, about 70 "Day 1" pointers | Those I could map go to FM_intro notebooks 6 to 9 and the team exercise, which is where plan C.2 puts Day 1. Some name things that C.2 does not list for the room (`groupby`, `pd.concat`, `strftime`, `corr`, boolean filters). Day 1 is not refitted, so none can be settled now. Each names the day and the idea, as ruling g asks | Check again when Day 1 is settled, as the addendum already says | Cross-day |

## 4. Timing

### 4.1 Method and pace

The same as the first report, so the two are comparable. Walk-through: 0.8 minute a code cell, plus
0.5 for a cell of 20 lines or more, 0.5 for a deliberate error, 1.5 for a prediction and 1 minute
per 350 words; lecture 1 minute per 250 words and 0.4 a cell; 1.5 minutes to open a notebook. Hands-on
re-timed for three quarters of a room of novices: half a minute of scrolling for each "now do
exercise n"; three-task steps 4 minutes, not 3; notebook 1 exercise 2 takes 8; notebook 2 exercise 1
takes 8.5 (two rows, a division, the choice of rate, a conversion, a second ratio, dates in the
label); notebook 3 exercise 1 takes 9; the lab 33 before the break and 9.5 after; the AI session 58;
the briefing 16 without the repository; 3 minutes for the restart at 13:30. I recounted the cells
and words of every Part A section from the current files; Part A content is unchanged from round 1
apart from the recap, the boxes and the lunch cell of notebook 3.

### 4.2 Slot by slot

| Clock | Slot | Sheet | Pace | Mine |
|---|---|---|---|---|
| 09:15 | Notebook 1, sections 1 and 2 | 11 | 10.7 | 10.7 |
| 09:26 | Notebook 1, exercise 1 | 6 | 6 | 6.5 |
| 09:32 | Notebook 1, section 3 and "two asserts" | 10 | 9.9 | 10.9 |
| 09:42 | Notebook 1, section 4 | 13 | 11.6 | 11.6 |
| 09:55 | Notebook 1, exercise 2 | 7 | 7 | 8 |
| 10:02 | Notebook 1, sections 5 and 6 and "BHP relative" | 19 | 18.4 | 18.9 |
| 10:21 | Notebook 1, section 7 | 3 | 2.3 | 2.3 |
| | **Block 1 (75)** | **69** | **65.9** | **68.9** |
| 10:45 | Notebook 2, sections 1 and 2 and "is the row there?" | 15 | 13.6 | 14.6 |
| 11:00 | Notebook 2, sections 3 and 4 | 11 | 10.4 | 10.4 |
| 11:11 | Notebook 2, section 5 | 12 | 11.6 | 11.6 |
| 11:23 | Notebook 2, section 6 | 10 | 9.7 | 9.7 |
| 11:33 | Notebook 2, section 7 | 3 | 3.1 | 3.1 |
| 11:36 | Notebook 2, exercise 1 | 8 | 8 | 8.5 |
| 11:44 | Notebook 3, section 1 (lecture) | 5 | 3.5 | 3.5 |
| 11:49 | Notebook 3, sections 2 and 3 | 9 | 8.3 | 8.3 |
| 11:58 | Notebook 3, section 4 and "WACC at 60 per cent" | 7 | 6.7 | 6.7 |
| 12:05 | Notebook 3, sections 5 and 6 | 11 | 10.1 | 10.1 |
| 12:16 | Notebook 3, section 7 | 4 | 3.8 | 3.8 |
| 12:20 | Notebook 3, section 8 | 6 | 5.6 | 5.6 |
| | **Block 2 (105)** | **101** | **94.4** | **95.9** |
| 13:30 | Restart, rerun notebook 3 | 3 | 3 | 3 |
| 13:33 | Notebook 3, exercise 1 | 8 | 8 | 9 |
| 13:41 | Notebook 3, section 9 | 4 | 3.6 | 3.6 |
| 13:45 | Notebook 4, sections 1 and 2 and "one more value" | 14 | 13.5 | 14.0 |
| 13:59 | Notebook 4, section 3 | 7 | 6.8 | 6.8 |
| 14:06 | Notebook 4, section 4 and "read back" | 5 | 4.2 | 5.2 |
| 14:11 | Notebook 6, sections 1 and 3 | 8 | 7.4 | 7.4 |
| 14:19 | Lab, steps 1 to 6 | 30 | 30 | 33 |
| | **Block 3 (90)** | **79** | **76.5** | **82.0** |
| 15:15 | Lab, step 7 | 8 | 8 | 9.5 |
| 15:23 | AI session 1 | 55 | 55 | 58 |
| 16:18 | Briefing | 13 | 13 | 16 |
| | **Block 4 (90)** | **76** | **76** | **83.5** |

| Block | Available | Buffer on the sheet | Slack at the pace | Slack, my estimate |
|---|---|---|---|---|
| 1 | 75 | 6 | 9.1 | 6.1 |
| 2 | 105 | 4 | 10.6 | 9.1 |
| 3 | 90 | 11 | 13.5 | 8.0 |
| 4 | 90 | 14 | 14.0 | 6.5 |
| **Day** | **360** | **35** | **47.2** | **29.7** |

Reading of the table:

- **Real slack: about 30 minutes**, above the 20 of ruling f, with at least 6 in every block. No
  further move is needed. The instructor notes say 30.2 (6.1, 9.6, 8.0, 6.5); the half-minute of
  difference is my allowance for scrolling to notebook 2's exercise.
- **Clock arithmetic**: every row of the addendum adds up (11:36 to 12:30, 13:30 to 15:00, 15:15 to
  16:45), and so do the totals: O 43, L 19, W 154, H 46, LAB 38, AI 55, B 35, which is 390; by
  notebook 69, 59, 57, 26, 0 and 8, which is 219 and equals L + W + H.
- **Block 2 is the one with the thin buffer on the sheet** (4 minutes after 101 of content).
  Standing instruction 1 covers it: if section 8 does not fit before lunch it goes to 13:33 and its
  6 minutes come from the 11 in hand at 14:49. That still leaves Block 3 with about 2 minutes at my
  pace, so the instruction is workable but should stay the exception.
- **The restart at 13:30** is now followed by an exercise, not a walk-through, so every pair needs
  a live kernel before it starts. The notebook says what to do (rerun; expect the stop at the
  deliberate error in section 6). Three minutes is a floor for a Codespace that has stopped; a
  slower pair loses the difference from its own 8 minutes, not from the room's.
- **No passive stretch is near 30 minutes.** The longest runs without a prediction, a typed step or
  an exercise are 11:44 to about 12:02 (18 minutes), 11:00 to about 11:14 and 09:42 to 09:55.
  Participants type or decide in 46 + 38 + about 39 = 123 timetabled minutes, 32 per cent of contact
  time, plus eight predictions.
- **Every outcome is delivered in class.** 1: exercises 1 and 2 of notebook 1 and two hands-on
  steps. 2: taught in notebook 2 sections 2 to 6; practised in "is the row there?" and exercise 1
  (see N4). 3: the WACC step, exercise 1 of notebook 3, lab steps 2 to 4 and 6. 4: two hands-on
  steps, a prediction, lab step 5. 5: exercises A to C of the AI session.
- **The cut list holds** (21 minutes: 3, 7, 8, 3). Tested again: notebook 1 Part A without section 7
  and notebook 4 Part A without section 3 both run from a fresh kernel. The other two cuts are
  participants' own cells. Notebook 2 exercise 1 is correctly on the "never cut" side.
- **"Time in hand" claims**, each run on Part A alone with the solution in place: notebook 1
  exercise 3 (90.2 and 102.8), notebook 2 exercise 2 (24.5x, 23.6x, 22.0x, 21.2x) and exercise 5
  (EV / EBIT 8.3x), notebook 4 exercise 1 (0.1060 twice). All run.
- **Agreement**: README run sheet and contents table (69, 59, 57, 26, 0, 8; Part B 35, 50, 40, 70,
  45, 75, 30), the boxes of the six notebooks and the AI session (8, 11, 16, 12, 8), the lab's own
  table (2, 4, 9, 3, 6, 6, then 8; 14:19 and 15:15), the task sheet's line (16:18), the instructor
  notes (run sheet, lab clock 14:19 to 14:49, AI minute ranges 0 to 8, 8 to 19, 19 to 35, 35 to 47,
  47 to 55, cut order, standing instructions) and the addendum agree on every time and count.

## 5. Content account

Method as in round 1: every cell of the seven notebooks at `HEAD` (702 cells) matched by normalised
source against the cells of the six notebooks, the task sheet and the AI session; split cells
matched paragraph by paragraph (code line by line); every paragraph without an exact match listed
with a word-level diff.

| Notebook at `HEAD` | Cells | Identical | Split or moved, every paragraph intact | A paragraph changed |
|---|---|---|---|---|
| 1 prices and returns | 119 | 95 | 1 | 23 |
| 2 statements and ratios | 128 | 104 | 2 | 22 |
| 3 DCF valuation | 94 | 77 | 0 | 17 |
| 4 Excel, CSV and web tables | 135 | 93 | 3 | 39 |
| 5 fpdf2 layout guide | 93 | 61 | 0 | 32 |
| 6 building the report | 120 | 82 | 2 | 36 |
| task sheet | 13 | 7 | 1 | 5 |
| Total | 702 | 519 | 9 | 174 |

- I ran the same script on the first-round copy and compared the two lists of changed paragraphs.
  They differ in ten places, all of them fix-round edits: "Day 1" to "the pre-work app" (seven),
  the notebook 2 "Your turn" introduction, the prerequisites rows of notebooks 5 and 6, and
  "Where it is built". No paragraph that matched in round 1 fails to match now. The first report's
  reading of the 174 changed cells therefore stands.
- **Missing finance, maths, exercises or solutions: none.** All 30 exercises and their collapsed
  solutions are present. The moved exercise of notebook 2 (old 2, new 2) is intact with its
  solution and its two paragraphs of explanation; `HEAD`'s exercises 1, 2, 3, 4, 5 are now 3, 2,
  1, 4, 5, as the README's table says.
- The one loss found in round 1 (two recap sentences of notebook 1) is restored.
- New since round 1 and read in full: the lunch cell of notebook 3; the "In class, stop here" lines;
  the notebook 2 "Your turn" cells; the AI session sentence; the changed boxes.

## 6. What was run

- **Whole notebooks**, fresh kernel, packaged matplotlib settings, no `--allow-errors`: the six
  notebooks, the task sheet and the AI session exit 0. The only errors are the three cells tagged
  `raises-exception`.
- **Part A alone** (copies cut at the Part B heading, no `output/` folder): all exit 0. Notebook 5
  has no Part A.
- **Stored against fresh outputs**: identical text and images in every notebook. Two differences
  that are not differences: the AI session's "Working folder" line (my folder's name) and one line
  of notebook 5 that the kernel delivered in two pieces.
- **Collapsed solutions**: 41 code blocks inserted after their cells and executed in the whole
  notebooks, 12 again in the Part A copies. All run, apart from the three fragments that are not
  meant to run alone (the second step of notebook 6 exercise 2, unchanged from `HEAD`, and the two
  repair snippets of the AI session).
- **Hands-on steps and in-class exercises, recomputed from the data files and plain arithmetic**:
  3 rows dropped and no missing BHP close; 59.40 and 254 days; 55.4% and 111.4%; rebased 253.2 and
  161.4, ratio 156.9, 56.9%, gap 92 points; `True`, `False`, 58.76 billion; book value US$9.73,
  A$14.13 at 0.68824, 4.07x on A$57.55 (Yahoo's field 14.26); WACC at 60% equity 8.04%; 1,128.69,
  A$4.14, up 14.2%; 0.025; A$3.6283 read back. Each solution uses only names defined earlier in
  Part A (shown by the Part A runs).
- **Lab**, in a fresh copy of the repository: the solution exits 0 and reproduces its stored outputs
  exactly; the participant version exits 0 and prints only "not finished yet". Both PDFs have two
  pages; the workbook has the four sheets. The participant file has no outputs, no execution counts
  and no solution code.
- **Lab values, recomputed without the modules**: cost of equity 11.2%, WACC 9.45%, FCFF 52.016
  (then 55.417, 58.481, 61.126, 63.275), enterprise value 815.41, value per share 2.5771 (down
  29.0%; enterprise value down 20.5%), terminal share 73%; table 1.94 to 4.60 with 2.86 and 2.55
  either side; target 2.7057 rounded to 2.71; return -13.03% (-17.88% and 4.85%); Sell; Sell to
  11.8% and Hold at 11.9%; forward P/E 11.0x and 12.5x. The notes' diagnostics also agree: 2.8089
  with 51.488, 3.0196 with 57.952, 2.8622 at 9.00%, -1.47 for rates typed as percentages, 1,062.09
  and 943.55, and 3.11, 3.29 and 3.34 with a Hold each.
- `python -m pytest`: 58 passed, also with warnings as errors. `tools/check_expected_values.py`:
  338 checks pass. `tools/check_in_class_path.py`: all pass. `tools/check_pointers.py`: 486 pointers,
  none to look at (it cannot catch N1).
- **Pointers read by me**: every "exercise n" mention in the notebooks; every "Day n" mention; the
  section references of the lab against the real headings.
- **Cross-day pointers**, against the working trees today. Day 3: `brentq` is in Part A of its
  notebooks 3 and 5; notebook 2 opens from `ReportPDF`; `pytest` is in its AI session. Day 3's own
  statements about Day 2 (`assert`, `raise`, `np.isclose`, `ReportPDF`, the grid example, the
  five-part specification) are true of this Day 2. Day 4 has `rolling` in Part A of notebooks 1 and
  2 and `resample` in Part A of notebook 7; Day 5 has diversification and `resample` in Part A.
  Day 1: N6.

## 7. The AI session

- Built to plan E.4 and the run sheet; unchanged since round 1 apart from two lines.
- **Known-good checks, recomputed**: 3.6283, 3.8060, 3.4583, 1,000 and `NaN`; 1,183.83 and 769.41;
  379.08 and 620.92.
- **Samples, from my own formula for each fault**: mid-year 3.8541, 4.0141, 3.7004 and 1,048.8088;
  one year too many 3.3106, 3.5105, 3.1210 and 943.5526 (564.47 is 620.92 / 1.10); rates as
  percentages 575.1896, 575.4199, 574.9594 and 100,000. Each fails checks 1 to 4 and passes 5.
- **G1 and G2 solutions executed**: G1 passes five; `swapped_table` passes five and fails the sixth;
  A$5.69 is the 8.0% and 3.5% cell.
- **Product statements, read again today**:
  - GitHub Docs, "Asking GitHub Copilot questions in your IDE": Ask, Agent and Plan, switched with
    "the agents dropdown at the bottom of the chat view"; the files used are shown under "Used n
    references".
  - Visual Studio Code Docs, "notebooks with AI": inline chat in a cell with Ctrl+I, Cmd+I on a Mac.
  - Visual Studio Code Docs, chat context page: "Agents can use workspace search and file-reading
    tools to gather relevant context automatically"; files are attached with `#`, by drag and drop
    or from Add Context.
  - Visual Studio Code Docs, chat overview page: "VS Code can include or suggest editor context,
    such as the active file or selection" and "Attach important files explicitly instead of
    assuming that opening a file adds its contents to the request". The first report cited these
    to the context page; they are on the overview page.
  - The notebook states only those facts and leaves the rest to "your instructor will show you". No
    menu or button name is invented.
- **Fallback without Copilot**: the notebook runs end to end as shipped, with a sample loaded in
  every paste cell.

## 8. Public exposure and hygiene

- **Route to solutions**: none. Searched every public file, notebook outputs included, for lab and
  solution file names, the private repository's name, `git show`, `git log`, `git checkout`,
  `origin/`, "recover", "purge", commit hashes, "instructor notes" and "private notes": no hit. The
  README names the lab and says the instructor distributes it, and says nothing about instructor
  notes or owner decisions.
- **Labs, solutions and instructor notes**: none in the public repository.
- **Secrets**: none in the working tree, the lab files or the Day 2 notes (pattern search of text
  files and of notebook sources, outputs and metadata; values never printed). History: section 1.
- Machine paths: none. nbformat: all valid, 4.5, plain `python3`, execution counts 1 to n.
- Files over 1 MB: none (largest 397 kB). Stray files: none; no `output/`, cache or checkpoint.
- Em and en dashes: only the deliberate characters in notebook 5's printing example and one quoted
  in an old finding. US spelling: only code names (`normalize`, `optimize`) and quotations.
- "Week": only "52 weeks", "the same week" in a prediction, and old findings.
- Heading style: every notebook has exactly `# Part A: In class` (notebook 5 has none, by design)
  and `# Part B: Going further (after class)`.
- `.devcontainer/devcontainer.json` is unchanged and lists no Copilot extension; the notes list it
  to confirm.

### CONTENT_REVIEW.md status table: 32 rows sampled

Correct in status and location: E2, E4, E5, E7, E9, E10, E11, E12 (95 formulas, no `RAND()`), E13,
E14, G1, G2, G3, G4, G5, G7, G8, G9, G11, G12, G14, G15, G16, G17 (EV / EBIT is notebook 2
exercise 5, which kept its number), P8, P9, P10, P12, P13, P16, P17, X2. The counts (64, 2 and 5 of
71) are right, and so is the new paragraph on the first verification (no blocker, three, eleven).
None wrong.

## 9. What I did not check

- A real Codespace, and GitHub Copilot itself: documentation only. Whether Ask reads the workspace
  unprompted is still the first thing for the dry run.
- Timings with real participants. Section 4 rests on the stated assumptions.
- FM_intro as it will be taught on Day 1 (N6). The app was checked from its lesson source files,
  not by running it.
- The live-download cells (off by default). External links. Rendering in Visual Studio Code,
  including whether "Run All" stops at a cell tagged `raises-exception`. Python versions other
  than 3.13.
- The finance of unchanged cells was not derived again: the cell match shows they are the verified
  text.
- Whether `fm_labs` is private on GitHub, what is on `origin` beyond the local refs, and the other
  files of `fm_labs`.

Memory: one stored note was read (builders on Opus, verification on the strongest model, pilot one
day first). No fact in this report came from it.
