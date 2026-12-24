# Day 2 refit (FM_equity_research, Day 2 Lab 1, instructor notes): independent verification 1

Verifier: independent, wrote none of the material. Date: 24 December 2026.
Nothing in `/home/user/FM_equity_research` or `/home/user/fm_labs` was edited, staged or committed.
All work was done on copies in `/tmp/claude-0/s/423323922360/scratchpad/work/verify/day2_refit_r1/`
with a fresh venv built from the copy's `requirements.txt` (Python 3.13.18, ipykernel 7.4.0,
numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2, scipy 1.18.1, pytest 9.2.0, nbconvert 7.18.0,
fpdf2 2.9.0, openpyxl 3.1.5, yfinance 1.9.0). `HEAD` is `a2417a9`.

## 1. Verdict

- Everything runs. Every notebook and the AI session run whole and as Part A alone from a fresh
  kernel, stored outputs equal fresh outputs, every collapsed solution executes, and every value
  in the new hands-on steps, the AI session and the lab was reproduced without the course modules.
- No verified finance, maths, exercise or solution was lost or made wrong. All 702 cells at `HEAD`
  are accounted for.
- No Blocker. The working tree holds no secret, no lab, no solution to assessed work and no
  instructor note, and names no file, commit or branch that holds answers.
- The day fits, but only just. At a realistic pace my estimate of real slack is **about 19
  minutes**, not the 39 on the run sheet and in the instructor notes, and it is all in the
  morning: the block after lunch has none. Three small moves bring it to about 30 (section 3).
- Three Should-fix items, none of them a builder's defect: the timing (plan), a product risk in
  the AI session (plan and Copilot), and residual wording about a credential in the public
  CONTENT_REVIEW.md (pre-existing exposure; the key itself is still in the public history and
  its revocation is an open owner action, course decision C11).
- **Safe to commit.**

### Counts

| Severity | Total | Attributable to builders | Plan, cross-day or pre-existing |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Should fix | 3 | 0 | 3 |
| Minor | 11 | 6 | 5 |

Attributable to the builders' own work, by group:

| Builder group | Blocker | Should fix | Minor |
|---|---|---|---|
| 1 Notebooks 1 and 2 | 0 | 0 | 0 |
| 2 Notebooks 3 and 4 | 0 | 0 | 1 (M5) |
| 3 Notebooks 5 and 6, task sheet, README, CONTENT_REVIEW, tools | 0 | 0 | 3 (M4, M8, M9) |
| 4 AI session | 0 | 0 | 0 |
| 5 Lab and instructor notes | 0 | 0 | 2 (M6, M7) |

## 2. Problems

### Blocker

None.

### Should fix

| ID | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|
| S1 | Run sheet (`course_review/run_sheets/Day2_run_sheet.md` section 2, "Real slack"); README run sheet; `fm_labs/instructor/Day2_INSTRUCTOR_NOTES.md` "Real slack" and first paragraph ("the real slack is about 39 minutes") | Section 3 below. The 38.8 minutes counts every hands-on step, exercise, the lab (38) and the AI session (55) at their nominal minutes and allows nothing for the Codespace that has stopped over a 60-minute lunch. With those at a realistic length the day has about 19 minutes: Block 1 has 6, Block 2 has 12, Block 3 has minus 1, Block 4 has 2.5 | Three moves, section 3.3: (1) notebook 2 exercise 1 becomes the "time in hand" exercise; (2) notebook 3 sections 7 and 8 are timetabled before lunch; (3) team leaders create the repository after class. Result about 30 minutes: 6, 10, 8 and 6.5. Correct the "39" in the instructor notes either way | Plan (allocation). Not the builders: every box, README row and note agrees with the run sheet they were given |
| S2 | `ai_session/AI_1_specify_and_verify.ipynb` cell 12 (exercise A step 2), cell 16 (exercise B step 2); instructor notes "To confirm: GitHub Copilot" | Exercises A and B rest on "with **Ask** selected ... and nothing attached", so that the assistant must guess. Visual Studio Code's documentation read today says "Agents can use workspace search and file-reading tools to gather relevant context automatically" and "VS Code can include or suggest editor context, such as the active file or selection" (it adds "Attach important files explicitly instead of assuming that opening a file adds its contents"). Ask is one of the built-in agents. The workspace holds `dcf.py` with the finished function, the four samples, and the open notebook itself, which contains the model specification and all five known values. If the assistant reads any of them the weak prompt may pass every check and exercise A loses its point. The notebook hedges ("If the chat shows a file as already attached, take it off") and the notes cover the symptom ("If the weak prompt passes every check in somebody's chat"), but the confirm list asks only "whether the open file is attached without being asked" | Add a row to the confirm list: "With Ask and nothing attached, does the answer to the weak prompt draw on the workspace (look at the references)? If it does, decide before the day how exercise A is run: from the shipped sample, or in a chat that cannot see the repository". Add one sentence to exercise A step 3: "If the answer uses the names of `dcf.py` or passes all five checks, look at what the response says it used: the assistant read more than your prompt" | Plan E.4 and the product. Not counted against group 4, which invented nothing and deferred every unconfirmed detail to the instructor |
| S3 | `CONTENT_REVIEW.md` lines 7, 19, 96, 159, 212, 226, 408 (new text), read with lines 304 and the E6 and P15 rows (old findings) | The refit removed the file name, the commit, the fork count and the recovery commands, and moved them verbatim to the private notes (35 of the 37 blocks there are word for word in the `HEAD` file; the other two are short rewordings). What is left still says "**Most serious single issue.** The handling of a credential (E1)", "Secrets: searched for (E1)", "A credential was not handled as the course teaches", while rows S3, E6 and P15 name `example_files/API_examples.ipynb` and NewsAPI. Together they tell a reader that the pre-review version of that notebook, which is in the public history, held a NewsAPI credential. I confirmed, without printing it, that a key-like assignment is present in 62 of the 74 commits reachable in the local clone, and that the working tree has none | Delete the "Most serious single issue" sentence and the "Secrets" line; reduce E1 and D2 to "With the course owner" with no description; keep the detail only in `Day2_private_notes.md`. The real remedy is the open owner action of course decision C11: the key's owner revokes it. Note that `HEAD`'s CONTENT_REVIEW.md, which is already pushed, still carries the full text, as the private notes say | Pre-existing exposure. Ruling c is about solution files, and group 3 went further than it asked; not counted against them |

### Minor

| ID | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|
| M1 | Notebook 1 cell 101 (recap) | The two recap statements about Part B material were dropped and replaced by "Part B: calendar-year returns and rolling windows." Lost: "`\"YE\"` year-end prices" and "`rolling(n)` computes a summary over the latest `n` rows, uses nothing after the current row, and leaves the first `n - 1` values missing". Notebooks 2, 4 and 6 keep such bullets under "**Part B adds:**" | Restore the two sentences under "Part B adds:" | Plan (the run sheet asked for the one-line pointer) |
| M2 | Notebook 2 cells 1 and 21 ("Day 1, dictionaries: missing keys and `.get()`"), cell 76 (`None` "from Day 1"); notebook 3 cell 1 ("Present value. Day 1, functions: pricing a bond"); notebook 5 cell 1 (f-string formats, "Day 1"); notebooks 5 and 6 (list comprehensions, `str.replace`, `strftime`, "Day 1") | Plan C.3 puts dictionaries and `.get()` and bond valuation in the pre-work app, not in the Day 1 run sheet, and Day 1 (FM_intro) has not been refitted, so none of these can be confirmed. The pointers do name the day and the idea, as ruling g asks | When Day 1 is settled, change the ones that are pre-work to "the pre-work app" or "FM_intro" | Cross-day |
| M3 | Notebook 4 cell 36 against cell 51 | Part A: "It sets two traps", then shows one. Part B: "G1. Two more traps with cached values", of which G1.1 is the first trap by another route. Two, or three | G1: "The same trap by another route, and a second trap" | Plan (the run sheet gave the title) |
| M4 | Notebook 6 cell 5, table column "Where you met it" | Eight of the eleven rows point to Part B sections (G1, G3, G5, G6 of this notebook; notebook 4 G2, G4, G5), which nobody has met in class | "Where it is built" | Group 3 |
| M5 | Notebook 3 cell 76, notebook 4 cell 50 | Their Part B headings add "In class, stop here and open notebook 4" (and "notebook 6"). Notebooks 1, 2 and 6 and the AI session have no such line | Add the line to notebooks 1 and 2, or remove it from 3 and 4 | Group 2 |
| M6 | `fm_labs/FM_equity_research_lab01.ipynb` step 3 and "If you get stuck" | "You used or wrote each of them in notebook 3." In Part A `dcf.cost_of_equity` is neither called nor written as a function (the cost of equity is one line of arithmetic in section 4), and `wacc` and `dcf_valuation` are written in cells, not called from the module. The lab gives every argument list, so it is doable. The help form `dcf.wacc?` is not taught on Day 2 | "Each is the module's version of a calculation you made in notebook 3"; keep `?` only if Day 1 teaches it | Group 5 |
| M7 | `fm_labs/FM_equity_research_lab01_sol.ipynb` cell 29 | "The forecast table starts from revenue of 864.0". Its first column is FY2026A, 800.0; 864.0 is FY2027F | "shows FY2027 revenue of 864.0" | Group 5 |
| M8 | `README.md`, "The lab" | "The labs are not in this repository; the instructor distributes it." | "The lab is not in this repository; the instructor distributes it." | Group 3 |
| M9 | `tools/check_in_class_path.py`, `tests/` | Plan G.1 item A4 asks for the check to run in the repository's tests. It is a separate script ("not part of the test suite") and needs nbconvert, which is not in `requirements.txt`. The script works: all seven files pass whole and as Part A | Leave as it is and record the decision, or add a slow-marked test | Group 3 (a defensible departure from the plan) |
| M10 | Notebooks 1 and 6 | nbformat 4.4 with no cell ids; the other notebooks are 4.5. Both validate. Unchanged from `HEAD` | Normalise when next executed | Pre-existing |
| M11 | `CONTENT_REVIEW.md` line 186 | A machine path, `/home/user`, inside an old finding. Unchanged from `HEAD` | Reword | Pre-existing |

## 3. Timing

### 3.1 Method and pace

Counts are of Part A cells in each slot (code cells, words of text outside collapsed solutions,
"Predict the output" prompts, deliberate errors). Two estimates are given.

- **Pace**: the run sheet's own rule, which is the second Day 3 verifier's. Walk-through 0.8 minute
  a code cell, plus 0.5 for a cell of 20 lines or more, 0.5 for a deliberate error, 1.5 for a
  prediction and 1 minute per 350 words; lecture 1 minute per 250 words and 0.4 a cell; 1.5
  minutes to open a notebook. Hands-on steps at their nominal minutes.
- **Mine**: the same for walk-throughs, with hands-on work re-timed for three quarters of a room
  of novices: each "now do exercise n" costs half a minute of scrolling; the three-task steps
  (two asserts, "is the row there?", "read back what you wrote") take 4 minutes, not 3;
  exercise 2 of notebook 1 takes 8; exercises 1 and 2 of notebook 2 take 15 (book value per
  share in A$ is five steps); exercise 1 of notebook 3 takes 9 (two calls with seven and five
  arguments); the lab takes 33 before the break (step 3 is five calls with 17 dictionary look-ups
  in 9 minutes; step 5 is a four-sheet `with` block, a read-back and an assert in 6) and 9.5 after
  it; the AI session takes 58 (three live demonstrations, two cells and 400 words in 8 minutes);
  the briefing takes 20 (2,600 words of task sheet and map, teams formed, a repository created,
  workstreams allocated); and 3 minutes go at 13:30 to restarting Codespaces that stopped during
  lunch and running notebook 3 again.

### 3.2 Slot by slot

| Clock | Slot | Code cells | Words | Predict | Sheet | Pace | Mine |
|---|---|---|---|---|---|---|---|
| 09:00 | Opening, quiz | | | | 15 | 15 | 15 |
| 09:15 | Notebook 1, sections 1 and 2 | 7 | 720 | 1 | 11 | 10.7 | 10.7 |
| 09:26 | Notebook 1, exercise 1 | | | | 6 | 6 | 6.5 |
| 09:32 | Notebook 1, section 3 and "two asserts" | 6 (1 error) | 550 | | 10 | 9.9 | 10.9 |
| 09:42 | Notebook 1, section 4 | 10 | 1,270 | | 13 | 11.6 | 11.6 |
| 09:55 | Notebook 1, exercise 2 | | | | 7 | 7 | 8 |
| 10:02 | Notebook 1, sections 5 and 6 and "BHP relative" | 13 | 1,220 | 1 | 19 | 18.4 | 18.9 |
| 10:21 | Notebook 1, section 7 | 2 | 230 | | 3 | 2.3 | 2.3 |
| | **Block 1 (75)** | | | | **69** | **65.9** | **68.9** |
| 10:45 | Notebook 2, sections 1 and 2 and "is the row there?" | 8 | 930 | | 15 | 13.6 | 14.6 |
| 11:00 | Notebook 2, sections 3 and 4 | 9 | 1,130 | | 11 | 10.4 | 10.4 |
| 11:11 | Notebook 2, section 5 | 9 | 1,010 | 1 | 12 | 11.6 | 11.6 |
| 11:23 | Notebook 2, section 6 | 7 | 920 | 1 | 10 | 9.7 | 9.7 |
| 11:33 | Notebook 2, section 7 | 3 | 260 | | 3 | 3.1 | 3.1 |
| 11:36 | Notebook 2, exercises 1 and 2 | | | | 13 | 13 | 15 |
| 11:49 | Notebook 3, section 1 (lecture) | 0 | 510 | | 5 | 3.5 | 3.5 |
| 11:54 | Notebook 3, sections 2 and 3 | 7 (1 long) | 790 | | 9 | 8.3 | 8.3 |
| 12:03 | Notebook 3, section 4 and "WACC at 60 per cent" | 3 | 440 | | 7 | 6.7 | 6.7 |
| 12:10 | Notebook 3, sections 5 and 6 | 7 (1 error) | 880 | 1 | 11 | 10.1 | 10.1 |
| | **Block 2 (105)** | | | | **96** | **90.0** | **93.0** |
| 13:30 | Notebook 3, section 7 (and restart) | 3 (1 long) | 310 | | 4 | 3.8 | 6.8 |
| 13:34 | Notebook 3, section 8 | 3 | 580 | 1 | 6 | 5.6 | 5.6 |
| 13:40 | Notebook 3, exercise 1 | | | | 8 | 8 | 9 |
| 13:48 | Notebook 3, section 9 | 3 | 420 | | 4 | 3.6 | 3.6 |
| 13:52 | Notebook 4, sections 1 and 2 and "one more value" | 9 | 990 | | 14 | 13.5 | 14.0 |
| 14:06 | Notebook 4, section 3 | 5 | 460 | 1 | 7 | 6.8 | 6.8 |
| 14:13 | Notebook 4, section 4 and "read back" | 1 | 150 | | 5 | 4.2 | 5.2 |
| 14:18 | Notebook 6, sections 1 and 3 | 2 | 750 | | 8 | 7.4 | 7.4 |
| 14:26 | Lab, steps 1 to 6 | | | | 30 | 30 | 33 |
| | **Block 3 (90)** | | | | **86** | **82.9** | **91.4** |
| 15:15 | Lab, step 7 | | | | 8 | 8 | 9.5 |
| 15:23 | AI session 1 | | | | 55 | 55 | 58 |
| 16:18 | Briefing on the assessed task | | | | 17 | 17 | 20 |
| | **Block 4 (90)** | | | | **80** | **80** | **87.5** |
| 16:45 | Wrap-up, exit ticket | | | | 15 | 15 | 15 |

| Block | Available | Sheet buffer | Slack at the pace | Slack, my estimate |
|---|---|---|---|---|
| 1 | 75 | 6 | 9.1 | 6.1 |
| 2 | 105 | 9 | 15.0 | 12.0 |
| 3 | 90 | 4 | 7.1 | -1.4 |
| 4 | 90 | 10 | 10.0 | 2.5 |
| **Day** | **360** | **29** | **41.2** | **19.2** |

Reading of the table:

- My count at the run sheet's pace (41) agrees with its own figure (38.8): the walk-throughs are
  timed honestly. The difference between 39 and 19 is entirely in the hands-on work, the lab, the
  AI session, the briefing and the lunch restart.
- **Real slack: about 19 minutes**, just under the 20 of ruling f, and badly placed. The morning
  has 18 of it. Block 3 overruns by a minute and Block 4 has two and a half.
- **No passive stretch is near 30 minutes.** The longest runs without a prediction, a typed step
  or an exercise are 11:49 to 12:06 (17 minutes) and 13:48 to 14:02 (14 minutes). Participants
  type or decide in about 51 + 38 + 39 = 128 timetabled minutes, a third of contact time.
- **Every outcome is delivered and practised in class**: 1 (exercises 1 and 2 of notebook 1, two
  hands-on steps), 2 (a hands-on step, exercises 1 and 2 of notebook 2), 3 (the WACC step,
  exercise 1 of notebook 3, lab steps 2 to 4 and 6), 4 (two hands-on steps, a prediction, lab
  step 5, where the `ExcelWriter` block is typed), 5 (exercises A to C of the AI session).
- **The cut list holds.** Tested: notebook 4 Part A with section 3 removed still runs, including
  the "read back" step (`value_per_share_from_sheet` is defined in section 2.5). Notebook 1
  section 7 is the last section and nothing in class uses it. The other three cuts are
  participants' own cells.
- README run sheet, the six "In class today" boxes, the AI session's box, the lab's own table,
  the instructor notes and the amended run sheet agree on every clock time and minute count
  (69, 64, 54, 26, 0, 8; lab 30 + 8; AI 8, 11, 16, 12, 8; briefing 17; buffers 6, 9, 4, 10;
  total 390). The task sheet's added line says 16:18.

### 3.3 Recommendation

| Move | Minutes | Why it is safe |
|---|---|---|
| a. Notebook 2 exercise 1 (P/E at a lower price) becomes the "time in hand" exercise; exercise 2 alone is done at 11:36 in 8 minutes | 7 out of Block 2 | It is second on the cut list; nothing uses it. Exercise 2 keeps the currency practice |
| b. Notebook 3 sections 7 and 8 are timetabled at 12:14 and 12:18, before lunch, not as a standing instruction | 9.4 from Block 3 to Block 2 | The kernel is still alive, so the level-perpetuity check and the sensitivity table are seen once, in one sitting. After lunch the room restarts, runs the notebook and goes straight to exercise 1 |
| c. Teams are formed and workstreams allocated at 16:18; each leader creates the repository after class | 4 out of Block 4 | Nothing later in the day needs the repository |

Resulting content and slack, my estimate: Block 1 68.9 (6.1); Block 2 95.4 (9.6); Block 3 82.0
(8.0); Block 4 83.5 (6.5); **day 30.2 minutes**. If move a is not wanted, move b alone still
repairs Block 3 (8.0) at the cost of Block 2 (2.6), with the day unchanged at 19.

## 4. Content account

Method: every cell of the seven notebooks at `HEAD` (702 cells) was matched by normalised source
against the 803 cells of the six notebooks, the task sheet and the AI session; cells that were
split were matched paragraph by paragraph (code line by line); every paragraph without an exact
match was read as a word-level diff.

| Notebook at `HEAD` | Cells | Identical | Split or moved, every paragraph intact | A paragraph changed |
|---|---|---|---|---|
| 1 prices and returns | 119 | 95 | 1 | 23 |
| 2 statements and ratios | 128 | 103 | 3 | 22 |
| 3 DCF valuation | 94 | 77 | 0 | 17 |
| 4 Excel, CSV and web tables | 135 | 93 | 3 | 39 |
| 5 fpdf2 layout guide | 93 | 61 | 0 | 32 |
| 6 building the report | 120 | 82 | 2 | 36 |
| task sheet | 13 | 7 | 1 | 5 |
| Total | 702 | 518 | 10 | 174 |

- **Missing finance, maths, exercises or solutions: none.** All 30 exercises and their collapsed
  solutions are present. Nothing was cut.
- **The 174 changed cells**, all read: "week" to "Day" and "today"; FM_intro notebook and section
  numbers replaced by "Day 1" and the idea; section numbers re-pointed (for example notebook 2
  section 7 to G1, notebook 4 section 6 to G4, notebook 3 section 10 to 9); headings renumbered;
  "optional" to "extension" for notebook 5; the "Time: about n minutes" lines replaced by the
  boxes; objectives trimmed to Part A; title, "Before you start", "Your turn" and recap cells
  restated.
- **Plan B.7 fixes, both present and correct.** Notebook 2: the two asserts that need
  `dividends_cba` left old cell 101 and are the first code cell of G3. Notebook 3: the three
  `cautious_target` statements left old cell 69 and are the last cell of G1, with the sentence
  about 1.93% growth, A$3.49, 10.6% and Hold as its "What happened" (recomputed: 1.933%, 3.49,
  10.6%).
- **Old notebook 3 section 9** is in the AI session: the task, the weak prompt, the specified
  prompt as the collapsed model specification, the check cell (now cell 8), the five-step "When
  it fails" list, and the recap bullet.
- **Changes beyond the move, judged correct**: notebook 4 "The two cells that would use the
  network" corrected to three (there are three, and were at `HEAD`); notebook 6 exercise 2
  "Part A" and "Part B" renamed "First step" and "Second step"; notebook 6 exercise 4 `prices`
  to `kjl_prices` and `DateOffset(years=1)` to `months=12` (the verification items carried
  over); notebook 2 cell 42 reworded to agree with notebook 1.
- **Only loss**: two recap sentences of notebook 1 (M1).
- **New text and code checked**: the seven hands-on steps, notebook 4 section 4, notebook 6
  section 3, `kurrajong_report.py` (the function body is identical to `HEAD`'s
  `tests/kurrajong_content.py`; only the docstrings differ), the AI session, the lab.
- Modules: docstrings only ("week" wording). The public namespaces of `dcf`, `market_data`,
  `ratios`, `report_tools` and `tests/kurrajong_content` at `HEAD` and now are identical: 70
  names, every signature and class member.
- `task_sheet.ipynb`: pointers and "week" wording, the AI sentence re-pointed to the session, and
  the one line under the title that the run sheet allows. No date, weight, team size or criterion
  changed.

## 5. What was run

- **Whole notebooks**, fresh kernel, packaged matplotlib settings, no `--allow-errors`: all eight
  exit 0.
- **Part A alone** (copies cut at the Part B heading, in a folder with no `output/`): all exit 0.
  Notebook 5 has no Part A.
- **Stored against fresh outputs**: identical text and images in every notebook. The only
  difference is the AI session's "Working folder" line (the name of my copy).
- **Collapsed solutions**: 41 code blocks inserted after their cells and executed in the whole
  notebooks, 13 of them again in the Part A copies. All run, apart from three fragments that are
  not meant to run alone (the second step of notebook 6 exercise 2, unchanged from `HEAD`, and
  the two repair snippets of the AI session, which reproduce `sensitivity_good.py`).
- **"Time in hand" claims**: notebook 1 exercise 3, notebook 2 exercise 5 and notebook 4
  exercise 1 each run on Part A alone, as the notebooks say.
- **Hands-on steps, recomputed independently**: two silent asserts (3 rows dropped); 253.2 /
  161.4 gives 156.9 and 56.9%, and 92 is the gap in points; `True`, `False`, 58.8 billion
  (58,760,000,000 in the file); WACC at 60% equity 8.04%; terminal growth 0.025; `NaN` for the
  uncalculated formula; A$3.6283 read back. Each step uses only names defined earlier in Part A
  (shown by the Part A runs with the solutions in place).
- **In-class exercises**: 59.40 and 254 days; 55.4% and 111.4%; 24.5x, 23.6x, 22.0x, 21.2x;
  A$14.13 and 4.07x; 1,128.69, A$4.14, up 14.2%.
- `python -m pytest`: 58 passed, also with warnings as errors (58 at `HEAD`).
  `tools/check_expected_values.py`: 338 checks pass. `tools/check_in_class_path.py`: all pass.
  `tools/check_pointers.py`: 485 pointers, none to look at.
- **Pointers, by my own script**: 442 references of the forms "notebook N, section M", bare
  "section M", "exercise N" and "NBn sM" in the notebooks, the lab files, README,
  CONTENT_REVIEW status table, `data/README.md`, the modules and the instructor notes were
  checked against the real headings. All resolve (four hits are the task sheet's own section 12
  and old findings about FM_intro). All 60 or so mentions of Part B inside Part A cells were
  read: each is a forward pointer.
- **Consistency**: every notebook has exactly `# Part A: In class` and
  `# Part B: Going further (after class)`, the box as a table in the title cell, "By the end of
  Part A you will be able to:", "Your turn (in class)", "Recap", "Your turn (after class)",
  "Next". No "week" survives outside "52-week" and the old findings. No file was renamed.
- **Cross-day pointers**: Day 3 uses `brentq` in class (notebook 3 Part A), teaches classes from
  `ReportPDF`, and its AI session uses `pytest`: true. Day 3's own statements about Day 2
  (`assert`, `raise`, `np.isclose`, the five-part specification, "Day 2 has an example that ...
  tries a grid") are true of the refitted Day 2. Day 4 has `rolling` and `resample` in Part A and
  Day 5 has `resample` in Part A in their working trees today. Day 1 pointers: M2.

## 6. The AI session

- **Built to plan E.4 and the run sheet**: sections 1 and 2 (lecture, three demonstrations, the
  checks first), exercises A, B and C with the stated minutes, disclosure and debrief, Part B G1
  and G2, the four samples each headed "Written by the course team for this exercise",
  `AI_USE.md`. No instruction file, on purpose.
- **Known-good checks, recomputed without `dcf.py`**: 3.6283, 3.8060, 3.4583, 1,000 and `NaN`;
  terminal value 1,183.83 and its present value 769.41; 379.08 and 620.92.
- **Samples, recomputed from my own formula for each fault**: mid-year timing gives 3.8541,
  4.0141, 3.7004 and 1,048.8088 (1,000 x 1.10 to the power 0.5); one year too many gives 3.3106,
  3.5105, 3.1210 and 943.5526; rates divided by 100 gives 575.1896, 575.4199, 574.9594 and
  100,000. Each faulty sample fails checks 1 to 4 and passes check 5, as the notebook and the
  notes say. The two repairs make each file equal to the good one.
- **G2**: `swapped_table` passes all five checks and fails the sixth, as stated; the three
  checked cells do lie on one diagonal; A$5.69 is the 8.0% and 3.5% cell.
- **Product statements**, checked today:
  - GitHub Docs, "Asking GitHub Copilot questions in your IDE"
    (https://docs.github.com/en/copilot/how-tos/chat-with-copilot/chat-in-ide): Ask, Agent and
    Plan, switched with "the agents dropdown at the bottom of the chat view"; a response shows
    "the files that Copilot Chat used".
  - Visual Studio Code Docs, "notebooks with AI"
    (https://code.visualstudio.com/docs/agents/guides/notebooks-with-ai): inline chat in a cell
    with Ctrl+I, Cmd+I on macOS.
  - Visual Studio Code Docs, chat context
    (https://code.visualstudio.com/docs/copilot/chat/copilot-chat-context): files are attached by
    `#`, by drag and drop or from the chat input; "Agents can use workspace search and
    file-reading tools to gather relevant context automatically" (S2).
  - The notebook states only those facts. How to attach a file, how to take one off and where
    the references are shown are left to "your instructor will show you". No menu or button
    name is invented.
- **Fallback without Copilot**: workable. Every paste cell ships loading a sample, exercise B has
  a comparison task, exercise C is repaired by hand, and the notebook runs end to end as shipped.
- **Timing**: 58 minutes is more likely than 55 (section 3.1).

## 7. The lab

- **Execution** against the refitted modules, in a fresh copy of the repository: the solution
  exits 0 and reproduces its stored outputs exactly; the participant version exits 0 and prints
  only "not finished yet" messages. Both PDFs have two pages; the workbook has the four sheets.
- **Participant version**: no outputs, no execution counts, no solution code. The check cells
  hold expected values, which is their purpose.
- **Every expected value recomputed from the arithmetic, no course modules**: cost of equity
  11.2%, WACC 9.45%, first-year FCFF 52.016, enterprise value 815.41, value per share 2.5771
  (down 29.0%; enterprise value down 20.5%); table from 1.94 to 4.60, the bear value between
  2.55 and 2.86, seven cells above A$3.30; target 2.71, return -13.03% (price -17.88%, dividend
  4.85%), Sell; extension tables 848.0, 52.0, 221.3, 594.1, 815.4, 515.4, 2.58, terminal share
  73%; forward P/E 11.0x and 12.5x on net income of 52.696; Sell up to a margin of 11.8% and Hold
  at 11.9%. The instructor notes' diagnostic values (2.8089 with 51.488, 3.0196 with 57.952,
  2.8622, minus 1.47 for rates typed as percentages, 1,062.09 and 943.55, 3.11, 3.29 and 3.34
  with a Hold each) also agree.
- **Doable from Part A**: yes. It uses notebook 3 sections 2 to 9, notebook 4 sections 2 and 4
  and notebook 6 section 3, and teaches `copy()` and a one-column table itself. Wording: M6.
  Time: about 42 minutes, not 38.
- Nothing from the lab is in the public repository.

## 8. Public exposure and hygiene

- **Route to solutions**: none. No public file names a lab file, a solution file, the private
  repository, a commit or a branch. The README names the lab's title and says the instructor
  distributes it. It says nothing about instructor notes or owner decisions.
- **Secrets**: none in the working tree (pattern search of every text file and of every
  notebook's source, outputs and metadata, and of the two private notes; values never printed).
  The history and the residual wording: S3. Outside this repository: course decision C11 in
  FM_intro's `COURSE_DECISIONS.md`, on a pushed branch of a public repository, names the two
  repositories with committed keys; that is for the FM_intro pass.
- Machine paths: none in notebooks, modules or lab files; one in an old finding (M11).
- nbformat: all eight public notebooks and both lab notebooks validate; kernelspec plain
  `python3`; execution counts 1 to n.
- Files over 1 MB: none (largest 403 kB). Stray files: none; no `output/`, cache or checkpoint in
  the repository. `.gitignore` covers `output/`, `*.pdf` and `.env`.
- Em and en dashes: none, apart from the deliberate characters in notebook 5's printing example
  and one quoted in an old finding. US spelling: none in prose.
- `pyflakes` and `pycodestyle --max-line-length=100` on the new Python files: clean, apart from
  the intended unused import in the two-line re-export `tests/kurrajong_content.py`.
- `.devcontainer/devcontainer.json` is unchanged and has no Copilot extension; the instructor
  notes list it to confirm.

### CONTENT_REVIEW.md status table: 31 rows sampled

Correct in status and location: E2, E3, E4, E5, E7, E9, E10, E11, E12 (95 formulas, no `RAND()`),
E13, E14, E18, G1, G2, G3, G5, G8, G9, G11, G12, G15, G17 (EV / EBIT is notebook 2 exercise 5),
P3, P4, P9, P10, P12, P13, P16, P17, X2. The counts (64, 2, 5 of 71) and the figures in "How the
rewrite was checked" (58 tests, 338 checks) are right. None wrong.

## 9. What I did not check

- A real Codespace, and GitHub Copilot itself: documentation only. Whether Ask reads the
  workspace unprompted (S2) is the first thing for the dry run.
- Timings with real participants. Section 3 rests on the stated assumptions.
- FM_intro as it will be taught on Day 1 (M2), and other repositories' pointers into this one.
- The live-download cells (off by default); the runs were not made with the network blocked.
- External links. Rendering in Visual Studio Code. Python versions other than 3.13.
- The finance of the unchanged cells was not derived again: they are word for word the version
  verified at `HEAD`, which the cell match confirms.
- Whether `fm_labs` is private on GitHub, and what is on `origin` beyond the local refs.
- The other labs and files of `fm_labs`.

Memory: one stored note was read (builders on Opus, verification on the strongest model, pilot
one day first). No fact in this report came from it.
