# Day 4 refit (FM_momentum, Day 4 Lab 1, `fm_labs/instructor/Day4_*`): independent verification 1

Verifier: independent, wrote none of the material. Date: 24 December 2026.
Nothing in `/home/user/FM_momentum` or `/home/user/fm_labs` was edited, staged or committed
(22 and 17 lines of `git status` before and after). All work was done on copies in
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/day4_refit_r1/` with a fresh venv built from
the copy's `requirements.txt` (Python 3.13.18, ipykernel 7.4.0, numpy 2.5.5, pandas 3.1.2,
matplotlib 3.11.2, scipy 1.18.1, pytest 9.2.0, nbconvert 7.18.0, yfinance 1.9.0).

Section numbers below are the new ones. "Cell n" is the position in the refitted notebook (first
cell is 0); "H n" is a cell of the notebook at `HEAD`.

## 1. Verdict

- Everything runs. No verified finance, maths, exercise or solution was lost or made wrong.
  Part A of every notebook runs alone. The lab and its solution run, and every expected value in
  the lab, the hands-on steps and the AI session was reproduced with separate code that does not
  import `backtest_tools` or the course samples.
- No Blocker. Three Should-fix items, none of them a builder's defect: a public sample file that
  doubles as the answer to the private lab (the plan asks for the file); real slack of about
  9 minutes at my hands-on estimates, against the 20 required; and a first cut in the cut list that
  raises a `NameError` in class.
- The builders' own work has six Minor defects and nothing more serious.
- Safe to commit. One pre-existing owner action is not part of this refit and is not changed by
  it: a key-like string is still in the public history (section 8). The refit removes every
  signpost to it from the working tree.

### Counts

| Severity | Total | Attributable to builders | Plan, run sheet, cross-day or pre-existing |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Should fix | 3 | 0 | 3 |
| Minor | 11 | 6 | 5 |

Attributable to the builders' own work, by group of the run sheet (section 7 there):

| Builder group | Blocker | Should fix | Minor |
|---|---|---|---|
| A: notebooks 1 and 2 | 0 | 0 | 0 |
| B: notebooks 3, 4 and 5 | 0 | 0 | 0 |
| C: notebook 7 | 0 | 0 | 1 (M1) |
| D: notebook 6, `ai_session/`, `.github/` | 0 | 0 | 1 (M2) |
| Labs (Day 4 Lab 1 and its solution) | 0 | 0 | 2 (M3, M4) |
| Assembler (README, instructor notes, CONTENT_REVIEW, tools, assessment pointers) | 0 | 0 | 2 (M5, M6) |

## 2. Problems

### Should fix

| ID | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|
| S1 | `ai_session/samples/profit_taking_good.py` and `profit_taking_sells_everything.py` (public) against `fm_labs/FM_momentum_lab01.ipynb` step 3b (private) | The profit-taking rule is the lab's baseline rule plus one sale test. I wrapped the public sample in one line, `def trading_algorithm_1(df, share_size=100): return profit_taking_strategy(df, 999.0, share_size)`, and ran the lab's own `check_baseline` on it: it prints "Step 3b: correct". The faulty sample passes too, because its fault never runs at that threshold. The file is in the repository from 09:00; the lab is at 13:30. The AI session notebook also prints the lab's results (249 purchases, 1,520,474.00). This is what plan E.6 and the run sheet ask for, and `Day4_private_notes.md` already lists it ("Public material that comes close to a solution"). It is a route to the answer of step 3b of a lab whose solutions ruling d keeps private. I have not rated it Blocker because the lab is unassessed practice done in pairs with the instructor in the room and the file is specified by the plan; if the owner decides the lab is assessed (open item J), it becomes one | Owner to decide. Cheapest fix that keeps the session: move the two `profit_taking_*.py` samples to `fm_labs` beside the lab and have the instructor hand them out at 15:35; section 6 of the notebook then says "your instructor gives you the file". The session's tests and known values can stay public | Plan E.6 and the run sheet. Not the builders |
| S2 | Run sheet (README, the eight boxes, `Day4_INSTRUCTOR_NOTES.md`) | Walk-through and lecture slots agree with the sheet to within a minute each at the Day 3 pace (section 3). The hands-on slots are budgeted short: notebook 2 exercises 1 and 3 in 13 minutes (exercise 3's second half needs `signal.diff()` and two shifted masks), notebook 7 exercise 1 in 5 (six printed quantities with a range of two standard errors), the lab in 40 with a file and a data folder to upload first, the AI session in 55 with an agent whose running time "nothing has measured". At my hands-on estimates the four blocks need 350.8 of 360 minutes: real slack 9.2, with Block 2 over by 2.3 and Block 3 at 0.4. At the sheet's own hands-on allowances, with my walk-through figures, the slack is 20.7 | Section 3.3: one exercise after class, two small moves to Part B, the lab handed out before lunch, exercise 1 of notebook 7 trimmed. Buffer on the sheet 35, real slack about 26 | Run sheet (allocation step) |
| S3 | `Day4_INSTRUCTOR_NOTES.md`, "If the day runs late", item 1; run sheet section 4 item 1 | "NB7 s2, the 'by hand' part: go straight to `linregress`". I executed Part A of notebook 7 without cells 11 to 13: cell 15 (the `linregress` cell) stops at `assert np.isclose(fit.slope, beta_by_hand)` with `NameError: name 'beta_by_hand' is not defined`, and cell 22 (section 3) uses `beta_by_hand` again. This is the cut to be taken "as soon as the afternoon starts more than 5 minutes late". The run sheet tested the fifth cut (sections 1 to 3, then 5 and 6: I confirm it runs) and not the first. Cuts 2, 3, 4 and 6 leave no later code cell without a name | Reword the first cut: "run the covariance cell (cell 11) without comment, skip the scatter chart (cell 13) and its explanation: saves 3". Or take the chart out of Part A (move e in section 3.3) | Run sheet; copied into the notes by the assembler |

### Minor

| ID | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|
| M1 | Notebook 7 cell 54 (Recap, Part A) | Two recap bullets state results that are only in Part B: "The same happened in 1932 (section G5)" and "so can a positive alpha and a respectable Sharpe ratio (section G6)". Each carries its pointer, so nothing misleads, but a recap of Part A should hold Part A | Move both to the last bullet, "Part B adds ..." | Group C |
| M2 | `ai_session/AI_3_delegating_to_an_agent.ipynb` cell 11, rule 3, against the lab's step 6, rule 3 | The lab says "The sale test comes first, **on every day except the last**". The session's rule 3 leaves those words out, so on a last day that meets the threshold rule 3 ("sell half and do nothing else that day") and rule 6 ("sell everything") both apply. `test_every_share_bought_is_sold` catches an agent that picks rule 3, so nothing wrong is accepted | Add "on every day except the last" to rule 3 in cell 11 and in G1 | Group D |
| M3 | `fm_labs/FM_momentum_lab01.ipynb` cells 31 to 37 | The run sheet says "Steps 6 and 7 leave the participant version: a closing cell says that the extension is this afternoon's AI session". The participant version keeps both steps in full (rules, three tasks, expected results). Step 7b names the function `stop_loss_threshold`; AI session G1 names it `stop_loss_strategy` and gives a different file. The two texts agree on every number | Either cut steps 6 and 7 to the closing cell the run sheet describes, or keep them and use one function name in both places | Labs |
| M4 | `fm_labs/FM_momentum_lab01_data/amd_prices.csv`; lab cell 3; README "The lab" | The lab reads its own copy of the file, byte for byte the same as `data/amd_prices.csv` (`cmp`). The run sheet says the lab reads `data/amd_prices.csv`. A second copy means a folder to upload into every Codespace at 13:30, and a `FileNotFoundError` row in the lab's help table that would not be needed | Read `data/amd_prices.csv`; drop the folder, the README sentence about it and the row in the help tables | Labs |
| M5 | `tools/check_in_class_path.py` | Plan G.1 item A4: "run it in the repository's tests". The script exists and works (57 seconds here, all 16 runs "ok"), and says of itself that it is not part of the test suite | Leave as it is and note the choice, or add a slow-marked test | Assembler |
| M6 | `CONTENT_REVIEW.md` lines 148, 154 to 177, 333, 410; `data/README.md` lines 55 to 62; `tools/build_data.py` lines 310 to 312 | Nothing names a solution file, a commit or a branch, and nothing says how to recover anything (searched). What is left tells a reader only that files once existed: "left over from the deleted sentiment tutorial", "a larger file this repository used to hold", `Lab/Simple_Strategy.ipynb` and `Lab/AMD.csv` in the findings kept as written (the old lab was a participant file with no solutions: I checked `HEAD`, 37 cells, no solution code). Line 148 names the private repository `FM_labs` | Optional: drop "deleted" and "used to hold"; say "a separate labs repository" | Assembler (residue of pre-existing text) |
| M7 | `CONTENT_REVIEW.md` "Owner to confirm: the assessment brief in full"; `data/README.md` redistribution terms "still to be confirmed"; the owner box in `Assessment/assignment.ipynb` | Owner-only questions published in a public repository. Already at `HEAD`; the assessment is not to be improved (ruling h) | Owner to decide the data question and state the outcome; the rest goes when the assessment is redone | Pre-existing |
| M8 | `FM_intro/course_review/DELIVERY_PLAN.md` B.3 (run sheet, line 526 `Lab/Simple_Strategy.ipynb`), D.2 lines 1031 and 1032, E.6 heading "15:43" | Not updated to the amended run sheet (AI session at 15:35, briefing at 16:30, the lab private). The amended sheet says it wins, but nothing in the plan points to it | One line under B.3 and E.6: "amended by `run_sheets/Day4_run_sheet.md`" | Outside the builders' files |
| M9 | Notebooks 2, 5 and 7, "Your turn (after class)" | "Exercise 5 (optional, harder)" although everything after class is optional | Drop "optional" | Pre-existing labels |
| M10 | `Day4_INSTRUCTOR_NOTES.md` line 16; `.devcontainer/devcontainer.json` | The devcontainer lists only the Python and Jupyter extensions (plan A5). The notes list it as to confirm, correctly; recorded here so it is not lost | Add the Copilot extension once its name is confirmed | Plan (instructor to confirm) |
| M11 | Plan F, line 1381, against cut 1 | The Day 6 machine learning session cites "Day 4 notebook 7 section 2 (in class)" for fitting a line by hand. The first cut removes exactly that | Another reason to reword the first cut as in S3 | Cross-day |

Not counted as defects: the en and em dashes, "15 Feb 2026" and the title-case headings in
`Assessment/assignment.ipynb` (ruling h); nine lines over 100 characters in tests and tools.

## 3. Timing

### 3.1 Method and pace

The pace is the one of the second Day 3 verification, which the run sheet also uses:
walk-through = 0.8 minute a code cell, plus 0.5 for a cell of 20 lines or more, plus 0.5 for a
deliberate error, plus 1.5 for each "Predict", plus 1 minute per 350 words of text (collapsed
solutions not counted); lecture = 0.4 minute a cell, 1 minute per 250 words, 1 minute a
prediction; 1.5 minutes to open each notebook and run its setup (0.5 to reopen one). Counts are
of the Part A cells as they stand. Hands-on steps are estimated one by one for three quarters of
the room; these are judgement, and they are where I differ from the sheet.

### 3.2 Slot by slot

| Clock | Slot | Code cells | Words | Predict | Sheet | Sheet's pace | Mine |
|---|---|---|---|---|---|---|---|
| 09:15 | Notebook 1, sections 1 and 2 | 8 | 800 | 0 | 10 | 9.1 | 10.2 |
| 09:25 | Notebook 1, exercise 1 (scroll to the end, run the `bhp` cell, 5 lines, come back) | | | | 5 | 5 | 6 |
| 09:30 | Notebook 1, sections 3 to 5 | 12 | 1,220 | 1 | 16 | 14.5 | 14.6 |
| 09:46 | Notebook 1, exercise 2 | | | | 5 | 5 | 6 |
| 09:51 | Notebook 1, sections 6 to 8 | 7 | 1,060 | 0 | 9 | 8.4 | 8.6 |
| 10:00 | Notebook 2, sections 1 to 4 (walk-through) | 12 | 2,210 | 1 | 19 | 16.8 | 18.9 |
| | Hands-on: share of days long; position on 10 January | | | | 5 | 5 | 5.5 |
| | **Block 1 (75 available)** | | | | **69** | **63.8** | **69.8** |
| 10:45 | Notebook 2, sections 5 to 8 | 13 | 1,840 | 1 | 17 | 16.9 | 17.7 |
| 11:02 | Notebook 2, exercises 1 and 3 | | | | 13 | 13 | 15 |
| 11:15 | Notebook 3, sections 1 to 4, lecture | 10 | 2,930 | 2 | 18 | 18 | 19.2 |
| 11:33 | Notebook 3, exercise 1, show of hands | | | | 2 | 2 | 2 |
| 11:35 | Notebook 4, sections 1 to 3 (walk-through) | 17 | 1,190 | 0 | 17 | 16.3 | 18.5 |
| | Hands-on: what would the short have made? | | | | 4 | 4 | 4.5 |
| 11:56 | Notebook 4, sections 4 to 6 | 7 | 1,290 | 1 | 11 | 10.7 | 10.8 |
| 12:07 | Notebook 5, two results, lecture | | | | 6 | 6 | 6 |
| 12:13 | Notebook 6, running example, sections 1 and 2 | 8 | 790 | 0 | 10 | 9.8 | 10.6 |
| | Hands-on: CAGR | | | | 3 | 3 | 3 |
| | **Block 2 (105 available)** | | | | **101** | **99.7** | **107.3** |
| 13:30 | Lab 1, steps 0 to 5 (with handing out the file and the folder) | | | | 40 | 42 | 45 |
| 14:10 | Notebook 6, sections 3 to 7 (walk-through) | 12 | 1,850 | 2 | 19 | 18.7 | 18.9 |
| | Hands-on: the worst fall of BHP | | | | 3 | 3 | 3.5 |
| 14:32 | Notebook 7, sections 1 to 3 | 10 | 2,000 | 0 | 15 | 14.3 | 15.2 |
| 14:47 | Notebook 7, exercise 1 | | | | 5 | 5 | 7 |
| | **Block 3 (90 available)** | | | | **82** | **83.0** | **89.6** |
| 15:15 | Notebook 7, sections 4 to 6 | 12 | 2,090 | 2 | 20 | 18.9 | 19.1 |
| 15:35 | AI session 3 (lecture and demonstration 10, warm-up 5, exercise A 27, exercise B 11, debrief 5) | | | | 55 | 57 | 58 |
| 16:30 | Assessment briefing | | | | 7 | 7 | 7 |
| | **Block 4 (90 available)** | | | | **82** | **82.9** | **84.1** |
| | **Four blocks (360 available)** | | | | **334** | **329.4** | **350.8** |

Reading of the table:

- **The sheet's walk-through and lecture minutes are honest.** Twelve slots, and the largest
  difference between the sheet's minutes and my count is 1.5 (notebook 4, sections 1 to 3, which
  has 17 code cells in 17 minutes).
- **Real slack: 9.2 minutes at my hands-on estimates** (5.2, -2.3, 0.4 and 5.9 by block), and
  20.7 at the sheet's own hands-on allowances with my walk-through figures. The requirement is 20
  at a realistic pace. The Day 3 pilot found that hands-on steps ran 1 to 2 minutes over each, and
  that the lab had no allowance for handing the file out; I have applied the same here.
- **Block 2 is the tight one**, as the sheet says. It has seven slots and three notebooks to
  open. The standing instruction (start notebook 2 section 5 before the break) helps only when
  Block 1 runs to time, and Block 1 has 5 minutes.
- **No passive stretch over about 30 minutes.** Typing or deciding falls at 09:25, about 09:37
  (prediction), 09:46, about 10:04 (prediction), 10:13, 10:21, about 10:52 (prediction), 11:02,
  two predictions in the lecture, 11:33 (show of hands), about 11:50, about 11:58 (prediction),
  about 12:20, the lab, about 14:17 (prediction), 14:21, 14:26 (prediction), 14:47, about 15:16
  and 15:26 (predictions), 15:43. Longest with nothing typed: 11:15 to about 11:50, 35 minutes,
  with two predictions and a show of hands inside it. Longest with nothing typed or decided:
  about 22 minutes (11:58 to 12:20; and 14:26 to 14:47).
- **All five outcomes are delivered and practised in class**: 1 (notebook 1 exercises, the two
  steps of notebook 2, exercises 1 and 3); 2 (lecture with two predictions and a show of hands;
  notebook 4 section 4 with a prediction); 3 (CAGR and drawdown typed, costs and the table walked
  through); 4 (exercise 1 of notebook 7, two predictions); 5 (exercise A).
- **The documents agree.** README run sheet, the instructor notes' run sheet and the amended run
  sheet have the same 25 rows, clock times and minutes. The eight boxes give 45, 54, 20, 32, 6,
  35, 40 and 55, which is the README contents table and sums to 287; with the lab (40), opening,
  briefing and wrap-up (37) and time in hand (26) that is 390. Block sums on the sheet: 75, 105,
  90, 90.

### 3.3 Recommendation

Five changes. Nothing in them is needed by the lab, the AI session or a later Part A cell; all
five outcomes and every hands-on step but one stay in class.

| # | Change | Cells | Off the sheet | Mine |
|---|---|---|---|---|
| a | Notebook 2: exercise 3 (`lag=2`) goes to "Your turn (after class)"; the instructor gives its result in one sentence (+119% becomes +51%), which section 4 already announces. Exercise 1 stays, 8 minutes | Cells 68 to 70 move below the Part B heading; cell 64 and the box reworded | 5 | 8 |
| b | Notebook 4, section 5: keep the heading, the first paragraph and the table of functions (so no section is renumbered), move the call and its seven checks to the start of G5, where the same function is rerun on 85 shares | Cells 53 to 56 | 2 | 2.4 |
| c | The lab is handed out at 12:26, in the time in hand before lunch, and reads `data/amd_prices.csv` (M4), so that 13:30 starts at step 0 | None | 0 | 3 |
| d | Notebook 7, exercise 1 in class asks for two things, the beta with its standard error and the annual alpha with its t-statistic (the numbers the instructor notes quote); the range of two standard errors and the test of beta against 1 stay in the solution, marked "after class" | Cell 51 reworded | 0 | 2 |
| e | Notebook 7, section 2: the scatter chart goes to G1. The covariance cell stays, so cells 15 and 22 still find `beta_by_hand` (this also repairs S3) | Cell 13 and the first paragraph of cell 14 | 2 | 1.6 |

Resulting run sheet rows: 11:02 hands-on 8 (exercise 1); 11:56 notebook 4 sections 4 to 6 in 9;
14:32 notebook 7 sections 1 to 3 in 13; time in hand 6, 11, 10 and 8.

**Totals after the changes.** O 37; L 30; W 155; H 38; LAB 40; AI 55; B 35. Total 390. In-class
minutes by notebook: 45, 49, 20, 30, 6, 35, 38, and 55 for the AI session.

**Real slack at my pace after the changes: about 26 minutes** (5.2, 8.1, 7.0 and 5.9 by block).
The same edits go into the README, the boxes of notebooks 2, 4 and 7, the instructor notes and
the amended run sheet, and `tools/check_pointers.py` and `tools/check_in_class_path.py` are run
again. If the owner prefers to keep exercise 3 in class, changes b to e alone give about 18.

## 4. Content account

Method: every cell of the seven notebooks at `HEAD` (617 cells) was matched by normalised source
against the 683 cells of the refitted notebooks and the 41 of the AI session; every cell that was
not identical was then read as a word-level difference.

| Notebook at `HEAD` | Cells | Identical | Near (a pointer, a section number, "week" to "Day") | Changed | No close match |
|---|---|---|---|---|---|
| 1 time-series pandas | 115 | 76 | 26 | 12 | 1 |
| 2 signal backtest | 79 | 58 | 18 | 3 | 0 |
| 3 momentum evidence | 63 | 33 | 27 | 3 | 0 |
| 4 cross-sectional momentum | 92 | 60 | 22 | 10 | 0 |
| 5 repeated windows | 90 | 59 | 30 | 1 | 0 |
| 6 costs and performance | 82 | 56 | 14 | 11 | 1 |
| 7 alpha, beta, 2009 | 96 | 60 | 28 | 8 | 0 |
| Total | 617 | 402 | 165 | 48 | 2 |

- **Missing finance, maths, exercises or solutions: none.** All 35 exercises and their 35
  collapsed solutions are present with their old numbers. The five new hands-on steps add five
  solutions.
- **Every code cell is identical or differs only in a comment or a printed string** (seven cells:
  "week" to "Day" in a comment in notebooks 1 and 3; a section number in a comment or a `print` in
  notebooks 4, 5 and 7). The only new code cells in the seven notebooks are the five empty
  hands-on cells and the restatement cell of notebook 4.
- **The 50 changed or unmatched cells are all text**, and each is one of these: a title cell with
  its new box and objectives; "Before you start"; a "Your turn" heading; a recap; or a cell the
  run sheet splits (H 57, 72 and 80 of notebook 1; H 24 and 57 of notebook 2; H 16, 33, 35, 63, 65
  and 72 of notebook 4; H 6, 27, 29, 44, 52 and 54 of notebook 6; H 15, 25, 33, 39 and 65 of
  notebook 7). For every split cell I found both halves. The two "no close match" cells are H 24
  of notebook 1 (now opens section 2 with the introduction of 23 March 2020) and H 27 of notebook
  6 (split three ways between section 4, G1 and G2).
- **Plan B.7 fixes present and working:** notebook 4 cell 40 restates `long_return`,
  `losers_return`, `long_short_return` and loads `benchmarks` (+176.2%, +89.8%, +86.4%, as the
  run sheet expects); notebook 6 Part A no longer needs `ndx_summary`.
- **Restatements of the run sheet, all present:** notebook 1 (23 March 2020 introduced in section
  2; `bt.trading_day_on_or_before` said in half a sentence; the log-axis sentence in section 8;
  the warning in G2); notebook 2 (`bt.plot_trades` described in words; "Before you start" with
  the new labels); notebook 3 (table and exercise 1 with the new labels); notebook 4 (all eight
  text changes); notebook 6 (the pointer to `ai_session/`); notebook 7 ("one case" in section 4;
  the checklist with every new label; the lab named as Day 4 Lab 1 with no file name).
- **Old section 8 of notebook 6** is section 2 of the AI session: its five cells are there, the
  two prompts folded into a collapsed block and "when it fails" into another.
- **New text checked against the data:** CBA's 2020 low is 23 March, 39% below 14 February;
  48.3% and 1,955 days; the positions around 10 January 2020; -$898,383, +$1,761,951 and
  +$863,568; 7.4% by division against a CAGR of 5.0%; BHP's -62.2% on 21 January 2016 and the
  165% needed to recover; 11 of 12 rising years; 113 of 2,756, 2,388, 251 of 252 and 10.5 years in
  notebook 5 Part A.
- `backtest_tools.py`: docstrings and comments only. The 34 public names at `HEAD` are all there
  with unchanged signatures.
- `Assessment/assignment.ipynb`: four changes, all pointers or wording ("week 3" to "Day 3"; the
  owner box no longer mentions item L; "Before you start" now lists the three notebooks with
  sections and says that `ewm` (notebook 1, G3) and markers (notebook 2, G1) were not covered in
  class; the AI paragraph's last sentence). Dates, weights, team size and criteria are untouched.

## 5. Runs

- **Whole notebooks**, fresh kernel, packaged matplotlib settings, no `--allow-errors`: the seven
  notebooks and the AI session exit 0.
- **Copies cut at the Part B heading**: all eight exit 0, and every Part A output equals the
  output of the same cell in the whole run.
- **Stored against fresh outputs**: identical for all seven notebooks, text and images. The AI
  session differs in the folder name (stored `FM_momentum`, here my copy's folder) and one
  `pytest` timing. Execution counts run 1 to n; kernelspec is plain `python3`.
- **Collapsed solutions**: all 39 code blocks in the seven notebooks executed in place in the
  whole notebooks, and the 10 that belong to Part A again in the cut copies, with no error. The
  eight blocks in the AI session are fragments by design (two `assert` lines, three one-line
  fixes, a test file); I applied each to the files and ran the result (section 6).
- **Time-in-hand exercises**: notebook 4 exercise 3 and notebook 6 exercises 2, 4 and 5 run
  straight after Part A alone, as the notebooks say.
- **Cut order**: cut 5 runs; cut 1 fails (S3).
- **The repository's own checks**: `python3 -m pytest` 55 passed (55 at `HEAD`);
  `tools/check_in_class_path.py` 16 runs "ok"; `tools/check_pointers.py` 643 pointers, 0 to look
  at, and it reported all five faults I planted in a copy (a notebook, the README and
  `tools/build_data.py`). My own script checked 476 pointers of the forms "notebook N, section
  M", "notebook N, exercise M" and bare "section M" in the notebooks, the README, the module,
  tests, tools, the AI session files, the lab and the instructor notes against the real headings:
  all resolve.
- **Part A speaks of Part B only as a pointer**: all mentions (about 70) of "G n", "Part B" or "after
  class" inside Part A cells were read. Each is a forward pointer (the two recap bullets of M1
  are the nearest to an exception).
- **Slides**: `jupyter nbconvert 3_momentum_evidence.ipynb --to slides` works; all 68 cells carry
  slide settings, and the two part headings each start a slide.
- **Prose numbers**: every figure of four or more significant digits in a text cell was searched
  for in the executed outputs: 194 checked, 17 not found, all of them roundings, bibliographic
  numbers, or values of the AI session that I recomputed separately.

## 6. AI session 3

- **Built to plan E.6 and the run sheet:** the five timed parts (8, 5, 25, 12, 5), section 6
  without Copilot, G1 to G3, and every file of the materials list, including
  `.github/copilot-instructions.md` with the seven conventions the plan names.
- **Known values, recomputed with my own loop** (no course code): the six-price example gives
  shares 100, 50, 25, 100, 0, 125 and cash flows -1,000, 650, 312.5, -900, 0, 1,250; on AMD for
  2020 and 2021 the baseline is 249 purchases and 1,520,474.00; profit-taking at 20% is 232
  purchases, 43 sales and 435,577.19; the "stuck on one share" reading gives 67 purchases, 17
  sales and 96,981.70; "sells everything" gives 249 purchases and 401,965.00; stop-loss at 10% is
  243 purchases and 1,266,748.57, with ten early sales from 27 February to 23 March 2020, and at
  20% it equals the baseline. The G2 table (73.72, 23.15, 193.08; 2,062,636, 935,250.20, 4,910;
  81.73, 94.10, 71.32) matches. The demonstration's answer of 4 days under water is right.
- **Tests behave as the notebook says.** Before any file: 5 failed, each "does not exist yet".
  With the two lines completed: `profit_taking_good.py` 5 passed;
  `profit_taking_sells_everything.py` 2 failed, 3 passed, returning 100, 100, 100, 100, 0, 200.
  `test_no_lookahead.py` on the sample: 2 failed with 39.8756; after the one-line fix, 2 passed.
  A backtest that simply calls `bt.breakout_signal` and `bt.backtest_signal` passes both, so G3's
  "either can be right" holds. The G1 solution's test file passes on a stop-loss function made
  from the good sample as the solution describes.
- **The look-ahead test is sound.** It hides the day's own close as well as later prices; I
  confirmed the solution's remark that removing only later prices would not catch this fault.
  +119.2% and +3,987.6% recomputed without the module.
- **Product statements, checked today:**
  - Visual Studio Code documentation, "Manage approvals and permissions"
    (https://code.visualstudio.com/docs/agents/run/approvals): three levels, Manual (the default),
    Assisted and Allow all; Allow all skips ordinary confirmations "including for destructive
    actions"; "Manual doesn't mean that every command prompts". The notebook says an agent asks
    "before an action that nothing has approved yet", which is right, and the instructor notes
    tell the instructor to say so if a command runs unasked. The page says the level is chosen in
    a permissions picker in the chat input; the notebook names no control and the notes list
    "where the permission level is shown" as to confirm.
  - GitHub documentation, "Asking GitHub Copilot questions in your IDE"
    (https://docs.github.com/en/copilot/how-tos/chat-with-copilot/chat-in-ide): Ask, Agent and
    Plan, chosen from "the agents dropdown at the bottom of the chat view", the notebook's words.
  - GitHub documentation, "Adding repository custom instructions for GitHub Copilot"
    (https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions):
    the path `.github/copilot-instructions.md`. The page does not say that the file is read by
    Agent in a Codespace; the notebook says "Your instructor will confirm whether it is picked
    up", and G3 says "It may have read" it.
  - Nothing invented: no menu, button or setting name beyond those three sources. Git commands
    are standard and correct, including the remark that `git diff` and `git restore` ignore new
    files.
- **Fallback without Copilot:** workable. The warm-up and exercise B need nothing; exercise A has
  a route with another chat assistant and a route with no assistant, with answers.
- **Failure modes of plan E.9 for this session:** a confident error (the warm-up, and the 96,981.70
  case that passes all five tests), a test edited to pass (`git diff main -- <test file>`), and
  look-ahead in generated code (exercise B). All three are met.
- Cross-day statements hold: the five-part specification is in Day 2's AI session 1, and `pytest`,
  the instruction file and the three parts of an agent are in Day 3's AI session 2.

## 7. The lab

- **Execution** in a copy of the repository with the lab and its folder in the top folder: the
  solution exits 0 and reproduces its stored outputs; the participant version exits 0 and prints
  "not finished yet" for steps 1, 3a, 3b, 4, 5a and 5b.
- **Participant version:** no stored outputs, no execution counts, no solution code (searched
  for the decision chain, `cumsum` and the sale rule). The measures of step 5b are supplied
  complete, as the run sheet specifies.
- **Expected values, recomputed without the lab's code:** 47.37% of days fall; 505 rows, 49.10
  and 143.90; 249 purchases costing 2,062,636; profit 1,520,474; 73.72% on purchases and on peak
  capital; money-weighted return 81.73% a year; buy and hold 193.08% in total and 71.32% a year;
  the worked examples (200, and -300 for three falling days); 2022: 251 days, 136 purchases,
  -341,933, -27.96%, -46.37%, -56.89% and -57.29%; BHP: 250 purchases, 73,405.84, 12.12%, 12.71%,
  24.47% and 11.58%. All agree. They also match the run sheet's list of known values.
- **Doable from Part A:** yes. It uses `.loc` with dates (Day 2, and notebook 1 exercise 1),
  `pct_change`, a comparison and `.mean()` (taught at 10:13 as a hands-on step), `for`, `if` and
  `elif` (Day 1), and CAGR (notebook 6 section 2, at 12:13). What it adds, a loop that carries a
  state and `cumsum`, it teaches itself with a worked example. `brentq` is in a supplied cell.
- **Time:** its own table sums to 40 (2, 3, 5, 4, 13, 2, 11). My estimate for three quarters of
  pairs is 43 once they have the file, and 45 with uploading the file and the folder (S2, M4).
- **Numbering and title** follow plan D.4: "Day 4 Lab 1", `FM_momentum_lab01.ipynb` and `_sol`.
- Differences from the run sheet's specification: M3 and M4.

## 8. Public exposure and hygiene

- **Signposts to old solutions or history: none in the working tree.** I searched README,
  CONTENT_REVIEW, `data/README.md`, the module, tests, tools, the AI session files and every
  notebook for solution file names, commit hashes, branch names, `git show`, "history" and
  "recover". The passages the assembler removed are in `fm_labs/instructor/Day4_private_notes.md`,
  word for word against the diff of CONTENT_REVIEW that I read. What remains is M6.
- **Pre-existing, for the owner, not changed by this refit:** a key-like assignment is in two
  commits of the public history (counted by pattern, value not printed); course decision C11
  leaves revocation to the key's owner. The earlier commits of the working branch, already on the
  remote, still carry the old CONTENT_REVIEW text that names those commits; `origin/main`
  does not. Committing the refit improves the tip and cannot remove what is already pushed.
- **No lab, solution or instructor note in the public repository.** `Lab/Simple_Strategy.ipynb`
  is staged for deletion and `Lab/` is gone. The public README names the lab, says the instructor
  distributes it, and says nothing about instructor notes or owner decisions. See S1 for the
  sample files.
- **Secrets:** none found in either repository's Day 4 files (pattern search of sources, outputs
  and metadata; the private notes contain the words `API_KEY = ...` with no value).
- **Machine paths:** none in any notebook, output or module. The one hit is a quotation in
  CONTENT_REVIEW's old findings (`/home/codespace/`).
- **nbformat:** the seven notebooks, the AI session, the assessment and both lab files validate
  (4.5), with unique cell ids.
- **Files over 1 MB:** `data/ndx_prices.csv` (1.97 MB), unchanged and declared in CONTENT_REVIEW
  (X11). The largest notebook is 726 kB.
- **Em and en dashes:** none outside `Assessment/assignment.ipynb`. **US spelling:** none in prose
  (hits are a paper title, `scipy.optimize`, LICENSE).
- **Stray files:** none tracked or untracked. `output/build_report.json` and `.pytest_cache/` are
  on disk and ignored by `.gitignore`. No `__pycache__` in either repository.
- **"Week" wording:** none left as a course unit; the 12 remaining uses are calendar weeks.
- **Heading style:** exactly `# Part A: In class` and `# Part B: Going further (after class)` in
  all eight notebooks; sections 1 to n and G1 to Gn with no gap; no file renamed, as the run
  sheet rules.
- **Cross-day pointers:** all of them (about 80) name the day and the idea, none a section number in another
  repository. Checked against the working trees of Days 2, 3 and 5: date slicing, `assert`,
  `raise`, `resample`, adjusted prices and annualised volatility are in Day 2's Part A; `brentq`,
  `pytest` and the agent demonstration are in class on Day 3; Day 5 has a risk-free rate of 0.02,
  the Sharpe ratio, `axis=`, covariance and log returns in its Part A.
- `pyflakes` on the module, tests, tools and samples: clean.

### CONTENT_REVIEW.md status table: 30 rows sampled

Correct in status and location (30): E1, E2, E4, E5, E6, E7, E8, E9, E10, E11, E12, E13, E14,
E16, E17, E18, E19, E20, E28, E29, G1, G4, G6, G12, G13, P1, P2, P10, S2, X5. Also correct: the
counts (62 done, 1 done differently, 11 for the owner, 1 not applicable: 75), decision 11, and
the line "All 39 code blocks in collapsed solutions (34 for the exercises, 5 for the hands-on
steps)". The sentence "The refit has not yet had an independent verification round" can now be
updated.

## 9. What I verified as correct

Runs (whole, Part A alone, every solution, time-in-hand exercises, two cuts); the cell-by-cell
content account; plan B.7 and the run sheet's restatements; the run sheet walked against the
real cells; the boxes, README and instructor notes against each other; all pointers, by the
repository's tool and by my own script; prose numbers against outputs; the hands-on steps'
expected values; the AI session's tests, samples and known values; current GitHub and Visual
Studio Code documentation for the agents, the approval levels and the instruction file; lab
execution, every lab value recomputed, no solution code in the participant version; the module's
public names; the assessment diff; `pytest`; nbformat; the hygiene searches; 30 status rows.

## 10. What I did not check

- A real Codespace, and GitHub Copilot itself: Agent, the approval prompts, whether the
  instruction file is picked up, how long one delegation takes, whether `git commit` works
  without setting a name. Documentation only.
- Timings with real participants. The hands-on estimates are judgement.
- Python versions other than 3.13.
- The finance and the factor data were not re-derived from sources: those cells are unchanged
  from the version verified at `HEAD`, which the cell match confirms.
- Statements about Day 1 (FM_intro is being finalised elsewhere): `try` and `except`, sets, the
  correlation, histograms, yfinance with a file as fallback.
- Day 6 statements ("log returns come back on Days 5 and 6").
- External links, the live downloads (switched off), and `tools/build_data.py`, which I parsed
  and ran with `--help` only.
- Other repositories' pointers into this one, and the other files of `fm_labs` (its README still
  describes "FM Intro Labs").
- How the notebooks and the slides look in the editor.
