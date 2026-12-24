# Day 5 refit (FM_portfolio_optimisation and Day 5 Lab 1): independent verification 1

Verifier: independent, wrote none of the material. Date: 24 December 2026.
Nothing in `/home/user/FM_portfolio_optimisation` or `/home/user/fm_labs` was edited, staged or
committed. All work was done on copies in
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/day5_refit_r1/` with a fresh venv built from
the copy's `requirements.txt` plus jupyter, nbconvert, ipykernel and pytest (Python 3.13.18).
`HEAD` is `9b87e2e`, the verified self-study version.

## 1. Verdict

- **No Blocker. Safe to commit.** Everything runs. No verified finance, maths, exercise or
  solution was lost or made wrong. Part A of every notebook runs alone. Every hands-on value, lab
  value and AI-session known value was reproduced with my own code (pandas, NumPy and SciPy only,
  no `portfolio_tools`).
- **The buffer is marginal: about 19 minutes of real slack against the 20 required**, and it sits
  in the wrong place: about 9 before lunch, about 3 to 4 in each of the other three blocks. By the
  Day 3 verifier's pace alone, with the sheet's own hands-on minutes, the figure is 31; the
  difference is my step-by-step estimate of the hands-on steps, the lab and the AI session
  (section 3). Four small moves restore about 26 (section 3.3).
- The public repository no longer names old answer files, branches or commits. The removed text is
  in the private notes. What remains in public git history is the owner's accepted position
  (course decision C23) and is not counted here.

### Counts

| Severity | Total | Attributable to builders | Plan, run sheet or unassigned |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Should fix | 3 | 1 | 2 |
| Minor | 7 | 5 | 2 |

Attributable to the builders' own work, by group (groups as in the run sheet, section 16):

| Builder group | Blocker | Should fix | Minor |
|---|---|---|---|
| morning (notebooks 1 and 2) | 0 | 0 | 0 |
| optimiser (notebook 3) | 0 | 1 (S2) | 0 |
| estimates (notebook 4) | 0 | 0 | 2 (M1, M2) |
| ai_session | 0 | 0 | 1 (M4) |
| lab | 0 | 0 | 0 |
| files that are not notebooks (README, instructor notes, CONTENT_REVIEW, tools) | 0 | 0 | 2 (M3, M5) |

## 2. Problems

### Should fix

| ID | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|
| S1 | Run sheet (README, `Day5_INSTRUCTOR_NOTES.md`, the five "In class today" boxes) | Real slack is about 19 minutes (2.7, 9.0, 4.1 and 2.7 by block), under the 20 of ruling f, and Blocks 3 and 4 have about 3 to 4 each. Block 4 ends at the exit ticket. Under-budgeted slots: notebook 3 opening and section 1 (11 on the sheet, 12.4 to 13.7 mine: the real cells hold about 1,850 words where the sheet counted 1,300); notebook 1 exercises 1 and 2 (17, mine 18.5); the lab (45, mine 48: no minute for handing the file out and saving it in the right folder); the AI session (55, mine 60; the run sheet itself says 58). The instructor notes still say "about 40 minutes, and about 24 if every lecture and walk-through runs 10 per cent over" | Section 3.3: four moves, 7.7 minutes, giving about 26 (4.7, 9.0, 4.8, 7.7). Then restate the slack in the instructor notes | Run sheet design. Not counted against the builders |
| S2 | Notebook 3, cells 1, 17, 26, 114, 127, 139 | "Day 1: functions (notebook 6), dictionaries and list comprehensions (notebook 5), `try` and `except` (notebook 9)"; "a list comprehension, Day 1 notebook 5"; "`.items()` (Day 1 notebook 5)"; "Day 1 notebook 8" twice; "Day 1 notebook 9". Two faults. (a) Ruling g: a notebook number in another repository; notebooks 1, 2 and 4 say "Day 1" with no number. (b) Plan C.1 and C.2: FM_intro notebook 5 and notebook 6 sections 1 to 8 are not taught on Day 1; the pre-work app teaches them. Notebook 2 has it right ("Pre-work app and Day 1 (FM_intro)") | "functions, dictionaries and list comprehensions (the pre-work app); `try` and `except` (Day 1)"; drop the notebook numbers in the other five places and write "the pre-work" for list comprehensions and `.items()` | optimiser |
| S3 | Notebook 3, cell 127 heading "## G6. Adding diversifiers (the lab's written-up answer)"; cell 148 "(the lab used this cap)" | The lab is done with notebook 3 open. The heading tells a participant who scrolls down that the answers to lab steps 1 to 3 are 30 cells below: the same `universes` dictionary, the loop over `mu[members]` and `cov.loc[members, members]`, and the table of 13.32%, 4.02%, 4.00%, 0.959 and 1.488. Exercise 3's collapsed solution is lab step 4. The content is verified `HEAD` material and must stay (ruling i); the signpost is new. The instructor notes say "do not mention it before the lab", which the heading does | Heading back to "G6. Adding diversifiers", with the sentence about the lab kept inside the section (it is already there) and in the lab's closing cell (it is already there). Same wording in the README "Renamed" table and in the CONTENT_REVIEW rows E7 and S3 if wanted | Run sheet section 10 prescribed the title. Not counted against the builders |

### Minor

| ID | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|
| M1 | Notebook 4, cell 109 (Part B, solution of exercise 5) | "like the list comprehension of Day 1": taught in the pre-work app, not on Day 1 (as S2) | "of the pre-work" | estimates |
| M2 | Notebook 4, cell 21 | `vol_offsets` changed from `"CSL": (-26, 2)`, `"RIO": (-26, 3)` to `(-23, 0)` and `(-21, 3)`. A label nudge on one chart; not required by the move (ruling i asks for moves, not restyling). Harmless | Leave, or note it in the change log | estimates |
| M3 | `Day5_INSTRUCTOR_NOTES.md`, "If there is no Plan or no agent" against AI notebook cell 16 | Notes: without Copilot, exercise B "discusses the sources in NB4 G5". Notebook: "discuss notebook 4, section 7". G5 is Part B and holds the table of outside facts; section 7 is what was taught | Make the notes say "NB4 s7 (the sources are in G5)" | files that are not notebooks |
| M4 | AI notebook, cell 27 (answers to G1), version 3 | "It fails check 3 ... It cannot satisfy check 6 either". It also fails the second half of check 4 ("the file imports only what the task allowed"): the specification allows numpy, pandas and scipy, and the file imports `portfolio_tools`. A participant who ticks check 4 for version 3 is told nothing | Add one clause: "and check 4, because `portfolio_tools` is not among the libraries the task allowed" | ai_session |
| M5 | `Day5_INSTRUCTOR_NOTES.md`, "The day in minutes" | "At a realistic pace the slack is estimated at about 40 minutes, and at about 24 if ...": taken from the run sheet's design counts, not from the finished notebooks. With the real cells the same method gives 31 (S1) | Restate after the S1 moves | files that are not notebooks |
| M6 | `/home/user/fm_labs/README.md` | Still "FM Intro Labs - Private Support Repository", no Day 5 row (run sheet section 15, last bullet; plan D.4) | Do in the `fm_labs` pass | Unassigned in the run sheet |
| M7 | Hands-on headings: "(3 minutes)" in notebook 1 section 5 and notebook 3 sections 1 and 6 | Each asks for a written prediction, three or four typed lines and a formatted print. For three quarters of a room new to Python I put them at 3.5 to 4 minutes; the same for the two 4-minute steps of notebook 4 (4.5) and the 5-minute step of notebook 3 (5.5) | No change to the notebooks; allow for it in the buffer (S1) | Run sheet |

### Recorded, not counted

- **Public git history.** `origin/2025` and `origin/db_changes` still exist, and `HEAD`
  (`9b87e2e`, already on `origin/claude/sharp-planck-t3qsvl`) holds the old `CONTENT_REVIEW.md`
  that names them. Course decision C23 accepts old solutions in public history and rewrites
  nothing. The working tree is clean of such text (section 8).
- **AI notebook stored outputs** show `/workspaces/FM_portfolio_optimisation/...` and
  `/usr/local/lib/python3.13/importlib/__init__.py` in two `pytest` reports, the Codespace form,
  as on Day 3. They are not this machine's paths.
- **Notebook 3 is 980,739 bytes**, 2 per cent under the 1 MB limit (975,684 at `HEAD`).

## 3. Timing

### 3.1 Method and pace

The second Day 3 verifier's pace, applied to the real Part A cells: walk-through 0.8 minute a
code cell, plus 0.5 for a cell of 20 lines or more, plus 0.5 for a deliberate error, plus 1.5 for
each "Predict the output", plus 1 minute per 350 words; lecture 0.4 minute a cell, 1 minute per
250 words, 1 minute a prediction; 1.5 minutes to open each notebook and run its first cell.
Hands-on steps, the lab and the AI session estimated step by step for three quarters of the room.
Words exclude collapsed solutions. For notebooks 3 and 4 I counted half the words of the title
cell and "Before you start", since the instructor will not walk a box and a list of
prerequisites; for notebooks 1 and 2 all of them.

### 3.2 Slot by slot

| Clock | Slot | Code cells | Words | Predict | Sheet | Mine |
|---|---|---|---|---|---|---|
| 09:15 | NB1 opening, s1 (lecture), s2, s3 | 8 | 2,110 | 0 | 14 | 14.4 |
| 09:29 | NB1 s4 | 4 | 530 | 1 | 6 | 6.2 |
| 09:35 | NB1 s5 | 2 | 580 | 0 | 4 | 3.7 |
| 09:39 | NB1 hands-on: the range around CBA | | | | 3 | 4.0 |
| 09:42 | NB1 s6 (one deliberate error) | 10 | 980 | 1 | 13 | 12.8 |
| 09:55 | NB1 s7 | 6 | 620 | 0 | 7 | 6.6 |
| 10:02 | NB1 s8, s9 (s9 shown) | 7 | 740 | 0 | 6 | 6.1 |
| 10:08 | NB1 exercises 1 and 2 | | | | 17 | 18.5 |
| | **Block 1 (75 available)** | | | | **70** | **72.3, slack 2.7** |
| 10:45 | NB2 opening, s1 (lecture), s2 | 6 | 1,360 | 1 | 11 | 11.9 |
| 10:56 | NB2 exercise 1 | | | | 5 | 5.5 |
| 11:01 | NB2 s3, s4, s5 | 7 | 1,680 | 1 | 13 | 12.9 |
| 11:14 | NB2 s6 | 4 | 660 | 0 | 6 | 5.6 |
| 11:20 | NB2 exercise 2 | | | | 8 | 8.5 |
| 11:28 | NB2 s7 | 3 | 610 | 0 | 5 | 4.6 |
| 11:33 | NB3 opening (3 code cells before Part A), s1 | 9 | 1,850 | 0 | 11 | 12.4 |
| 11:44 | NB3 hands-on: a portfolio of your own | | | | 3 | 3.5 |
| 11:47 | NB3 s2 (lecture) | 0 | 250 | 0 | 2 | 1.5 |
| 11:49 | NB3 s3 | 7 | 860 | 1 | 10 | 9.5 |
| 11:59 | NB3 s4 ("do not hurry") | 7 | 730 | 0 | 10 | 9.0 |
| 12:09 | NB3 hands-on: no asset above 50% | | | | 5 | 5.5 |
| 12:14 | NB3 s5 | 5 | 570 | 0 | 7 | 5.6 |
| | **Block 2 (105 available)** | | | | **96** | **96.0, slack 9.0** |
| 13:30 | NB3 s6, after running every cell above | 5 | 620 | 0 | 7 | 7.5 |
| 13:37 | NB3 hands-on: 10% a year | | | | 3 | 3.5 |
| 13:40 | NB3 s7 (lecture) | 3 | 830 | 0 | 7 | 6.0 |
| 13:47 | NB3 s8 | 2 | 480 | 1 | 5 | 4.5 |
| 13:52 | Day 5 Lab 1, steps 0 to 5 | | | | 45 | 48.0 |
| 14:37 | NB4 opening, s1 | 4 | 920 | 0 | 6 | 6.4 |
| 14:43 | NB4 s2 | 5 | 480 | 0 | 6 | 5.9 |
| 14:49 | NB4 s3 | 4 | 300 | 0 | 4 | 4.1 |
| | **Block 3 (90 available)** | | | | **83** | **85.9, slack 4.1** |
| 15:15 | NB4 s4 with its hands-on step | 2 | 550 | 1 | 9 | 10.0 |
| 15:24 | NB4 s5 | 2 | 310 | 1 | 4 | 4.0 |
| 15:28 | NB4 s6 with its hands-on step | 1 | 430 | 0 | 6 | 6.5 |
| 15:34 | NB4 s7, s8 (lecture) | 5 | 1,200 | 0 | 7 | 6.8 |
| 15:41 | AI session 4 | | | | 55 | 60.0 |
| | **Block 4 (90 available)** | | | | **81** | **87.3, slack 2.7** |
| | **Four blocks (360 available)** | | | | **330** | **341.5, slack 18.5** |

The AI session, step by step: section 1, 4.5; section 2, 6 (520 words read in pairs, three cells,
finding the four checks in the test file); exercise A, 29.5 (2.5, 10.5, 6.5 with its hard stop,
6, 4); exercise B, 14; debrief with the branch decision and `AI_USE.md`, 7. The lab: step 0 with
the hand-out, 4; steps 1 to 5 as printed except step 2, where a function that returns a
dictionary takes 14 and not 12.

Reading of the table:

- **The day fits, with about 19 minutes in hand; ruling f asks for 20.** With the sheet's own
  minutes for the hands-on steps and the lab, and the AI session at the run sheet's 58, the same
  pace gives 31 (5.2, 11.2, 9.2, 5.7). Treat the truth as between the two, nearer the lower.
- **The afternoon is the tight half**: Block 3 has 4 and Block 4 has 3, and Block 4 ends at the
  exit ticket. The instructor notes are right to say an agent overrun comes out of the time in
  hand, but there are 3 minutes of it, not 9.
- **No passive stretch is over about 30 minutes.** Longest without typing, at my pace: 24 minutes
  from 09:15; 25.5 from the CBA step to exercise 1; 18.5 (NB2 s3 to s6); 17 (NB2 s7 into NB3 s1);
  20 (NB3 s2 to s4); 13 across lunch; 10.5 before the lab; 16.4 before the afternoon break, then
  2 to 3 minutes into section 4 before the typed step; 14 from the 15% cap to section 2 of the AI
  session.
- **Every outcome is practised in class**: 1 (the CBA range, exercise 2 of NB1); 2 (NB1 exercise
  2, NB2 exercises 1 and 2); 3 (the 50% limit typed with `minimize`, the 10% frontier point, lab
  steps 3 and 4); 4 (the three Sharpe ratios and the 15% cap; three remedies are in section 6);
  5 (the AI session).
- **Typed work**: 52 hands-on, 45 lab, about 42 of the AI session: 36 per cent of contact time.
- **Cut order, tested.** For each of the five cuts I removed the code cells and ran the rest of
  that notebook's Part A with every in-class solution: all exit 0 (NB4 s5; NB3 s7; NB4 s6 "Use
  the stable input"; NB1 "Covariance by hand"; NB2 "Three more pairs"). The notes' claim holds.
- **Time-in-hand items, tested from Part A alone**: NB1 exercise 3 runs; NB3 exercise 1 runs;
  NB4 G4 runs without G1 to G3; the table and chart of NB3 G3 run (its last cell, the three-asset
  check, needs G2, as the Part B heading says).

README run sheet, the instructor notes' run sheet, the five boxes and the amended run sheet agree
on every clock time and minute count. Box totals: 70, 48, 70 (48 and 22), 42 (16 and 26), 55.
README blocks sum to 90, 105, 90, 90 plus 15: 390. The lab says 13:52 and 45 minutes; the AI
notebook's hard stop of 16:08 is 15:41 plus 27.

### 3.3 Recommendation: four moves, about 7.7 minutes

Each is a run of cells nothing later in class uses. Moves a and b were tested as code (Part A and
its solutions run without the cells).

| # | Where | What moves | Minutes | Care needed |
|---|---|---|---|---|
| a | NB1 s6, cell 53 from "### Covariance by hand" to cell 57 | `.T` and the covariance by hand, to a new G-section or the top of Part B. Already fourth in the cut order | 2.0 | Cell 57 ends "The next section looks at what those entries say": reword the opening of s7. Recap bullet on NumPy stands |
| b | NB4 s5, cell 41 from "Lower gold's expected return" to the first paragraph of cell 43 | The gold perturbation (one code cell), to the top of G3. Keep RIO with its prediction: it is the one that moves the weights | 1.5 | Cell 45 does not mention gold. `mu.copy()` is then first explained at the RIO cell: move that sentence up |
| c | NB3 s7, cell 88, "### What to call the line" | To G5, leaving one sentence ("we use the familiar name; strictly it belongs to the case where the tangency portfolio is the market portfolio") | 0.7 | CONTENT_REVIEW row E9 cites NB3 s7 for the CAPM condition: change to "s7 and G5". Glossary entry stands |
| d | AI session, exercise A step 5 (3 minutes on the box, 4 mine) | Done once by the instructor on the screen in the debrief, with the prediction kept for everybody; the typed version stays in the notebook as "if you finish early" | 3.5 | The solution text already says section G2 writes the missing test |

Resulting real slack: Block 1, 4.7; Block 2, 9.0; Block 3, 4.8; Block 4, 7.7; about 26 for the
day. Sheet minutes: NB1 68, NB3 69, NB4 41, AI 52; time in hand 37 (7, 9, 8, 13). Carry the edits
into the README run sheet and contents table, the boxes, `Day5_INSTRUCTOR_NOTES.md` and its cut
order (cut 4 disappears), then rerun `tools/check_pointers.py` and
`tools/check_in_class_path.py`. If only one move is made, make d: Block 4 is the one that ends on
the exit ticket.

## 4. Content account

Method: every cell of the four notebooks at `HEAD` (429 cells) was matched by normalised source,
then paragraph by paragraph (line by line for code), against the 471 cells of the four new
notebooks and the 32 of the AI session; every paragraph that was not identical was read as a
word-level diff.

| Old notebook | Cells | Identical | Split, every paragraph identical | Near (pointer, number, "week" to "Day") | Changed | A paragraph with no close match |
|---|---|---|---|---|---|---|
| 1 | 115 | 71 | 9 | 19 | 15 | 1 |
| 2 | 74 | 57 | 1 | 10 | 3 | 3 |
| 3 | 143 | 89 | 0 | 33 | 14 | 7 |
| 4 | 97 | 67 | 0 | 15 | 9 | 6 |
| Total | 429 | 284 | 10 | 77 | 41 | 17 |

- **Missing finance, maths, exercises or solutions: none.** All 20 exercises and their collapsed
  solutions are present (4 in class, 16 after class), with the old-to-new numbers of the README
  table (notebook 1: old 1, 2, 3, 4, 5 are new 3, 1, 4, 5, 2).
- **The 17 cells with an unmatched paragraph**, each read: the four title cells ("Allow about
  ..." replaced by the box) and "Before you start" cells (rewritten for days); the "Your turn"
  introductions; NB3 old cell 18 and 35 (one bridging sentence each, reworded in G1 and section
  3); NB3 old cell 82 ("End of the first sitting", now the lunch note in section 6); NB3 old
  cells 112 to 114 ("Using AI well", now AI session sections 2 and 3 and
  `ai_session/test_my_optimiser.py`); NB4 old cells 23, 52 and 58 (present in cells 22, 80 and
  49, with "week" to "day", a pointer to G3 and the new 15% result worked in); NB4 old cell 96
  ("Next", rewritten). The two sentences about a "risk module later in the course" are gone,
  correctly: course decision C17 dropped that module.
- **Run sheet restatements (plan B.7), all present and tested by the Part A runs**: `n_returns`
  in the annualising cell and `USE_LIVE_DATA` in the setup cell of notebook 1, with the two
  download lines under `if USE_LIVE_DATA:` in section 2; `mark_assets` and `label_axes` in the
  helper cell before Part A of notebook 3; `bounds_50` and `result_50` in the 50% step;
  `weights_trials_capped` only in G3 of notebook 4.
- **The three passages the run sheet brought back into Part A** are there: the label rule and the
  survivorship caution (NB1 cell 9); the definition of the feasible set and the Dirichlet
  explanation (NB3 cells 26 to 28).
- **New text checked for correctness**: the six hands-on steps and their solutions; the bridge
  "The same calculations in the module" (NB3 cell 21); NB4 cell 11 (RIO and BHP from Part A
  figures only: 0.97 points against standard errors of 8.82 and 8.37); NB4 cell 49 (the 15% cap
  worked into the caution about caps); NB4 cell 62 (the basket up 9.6% in 2022); every Part B
  introduction; the AI session; the lab.
- **Changed without need**: M2 only.
- **Module, tests, tools**: `portfolio_tools.py` differs in two docstrings and one comment; no
  code line. `tests/test_reference_values.py` gains 73 lines and loses none.

## 5. Runs, outputs, solutions

- **Whole notebooks**, fresh kernel, packaged Matplotlib settings, no `--allow-errors`: all five
  exit 0. **Truncated at the Part B heading**: all five exit 0. The repository's own
  `tools/check_in_class_path.py` reports the same ten passes.
- **Fresh outputs against stored outputs**: identical in notebooks 1 to 4, whole and Part A
  alone (188 code cells, text and images). The AI session differs only in the folder path, the
  `pytest` timings and a function address.
- **Collapsed solutions**: all 26 code blocks of notebooks 1 to 4 were executed in place in the
  whole notebooks, and the 10 in-class ones in the truncated copies. No error, and no later cell's
  output changed, so no solution rebinds a name that a later cell reads.
- **Hands-on values, recomputed with my own code** (pandas, NumPy, SciPy SLSQP at `ftol=1e-13`):

| Step | Stated | Mine |
|---|---|---|
| NB1 s5 | 13.05%, 21.60%, 6.82%; -0.6% to 26.7% (BHP 3.3% to 38.6%) | 13.051, 21.598, 6.816; -0.58 to 26.68 (3.28 to 38.56) |
| NB1 ex 1 | BHP and RIO 0.844; MQG and GOLD -0.282 | 0.8444; -0.2821 |
| NB1 ex 2 | 8.60%, 9.14%, two routes | 8.597, 9.143, both routes |
| NB2 ex 1 | 7.20%, 0.01018, 10.09% | 7.20, 0.010180, 10.090 |
| NB2 ex 2 | 0.498, 0.948, 44.71%, 17.23%, 12.55% | 0.4979, 0.9481, 44.706, 17.225, 12.550 |
| NB3 s1 | 14.36%, 11.78%, 1.049; correlation -0.21 | 14.361, 11.782, 1.0491; -0.215 |
| NB3 s4 | success; 5.42%; VAF 50.00, GOLD 22.08, TLS 6.28, WOW 5.46 | 5.422; 50.00, 22.08, 6.28, 5.46 |
| NB3 s6 | 10.00%, 6.09%, 1.314; VAF 46.06, GOLD 27.82, RIO 9.42, WES 8.38, MQG 5.06, CBA 3.27 | 6.086, 1.3145; same weights |
| NB4 s4 | 1.648, 0.553, 0.848 (table: 0.912, 1.788) | 1.6484, 0.5529, 0.8480 (0.9123, 1.7879) |
| NB4 s6 | 1.327, 0.694; five assets at the cap | 1.3274, 0.6935; CSL, RIO, WES, VAF, GOLD |

- **Numbers in prose**: every figure of four or more significant digits in every markdown cell of
  the five notebooks and the lab was searched for in the executed outputs. The only misses are
  roundings (1.313 "about"; 12.17 for 12.165; 0.2754 for 0.27536; 1.461 for 1.4605).
- **Part A does not lean on Part B**: proven by the runs; the mentions of G-sections I read in
  Part A are forward pointers.
- **Pointers**: 398 references of the forms "notebook N, section M", "notebook N, exercise M",
  "NBn sM" and bare "section M" in the notebooks, README, CONTENT_REVIEW status table, module,
  tests, checklist, lab, lab solution and instructor notes resolve to real headings. The
  repository's `tools/check_pointers.py` reports 431 checked, 0 to look at.
- **Cross-day pointers**: Day 3's `brentq` is in Part A of its notebook 3, and `pytest` and the
  instruction file in its AI session, as cited. Day 4's log returns, `fig, ax`, `rolling`, short
  selling, survivorship, drawdown, the Sharpe ratio and beta are each in a Part A of the Day 4
  working tree. Day 2's `assert`, `np.isclose`, `np.allclose`, `raise`, `resample`, adjusted prices
  and BHP's volatility are each in a Part A there. The exceptions are S2 and M1.
- **Structure and wording**: every notebook has "# Part A: In class" and "# Part B: Going further
  (after class)" exactly; "Your turn (in class)", "Recap", "Your turn (after class)", "Next" in
  that order; sections 1..n and G1..Gn with no gap. No "week" is left outside the findings kept as
  written in CONTENT_REVIEW.md (one legitimate "over those weeks").

## 6. AI session 4

- **Built to plan E.7 and run sheet section 12**: briefing from old section 12; exercise A in five
  steps; exercise B in three; debrief and `AI_USE.md`; `test_my_optimiser.py` with the fourth
  check; `REVIEW_CHECKLIST.md` with six checks; three samples; `.github/copilot-instructions.md`
  with the five conventions of E.7. Failure modes of E.9 for session 4 are all met (edited test:
  step 4's `git diff main -- ... test_my_optimiser.py`; shortcut: version 3; invented data:
  exercise B; scope: steps 2 and 4).
- **Tests-first exercise is sound.** No file: one collection error, as the notebook shows. With
  `my_optimiser_good.py`: 5 passed. With `my_optimiser_no_risk_free_rate.py`: 3 failed, 2 passed
  (0.2754 and 0.7246; 0.5132; 1.4605), as the answers say. With `my_optimiser_shortcut.py`:
  5 passed. Step 5's solution prints 1.488 and 1.315 with a largest difference of 0.000000. G2's
  sixth test passes on version 1 and fails (largest weight 0.531) on a copy with the bounds fixed
  at 0 and 1, as stated.
- **Known values**: 1/3 and 2/3 and 0.5164 (grid of 100,001 weights: 0.33333, 0.51640); 1.488
  (1.48804); CBA and BHP 0.358 (0.35757); VAF in 2022 -9.7% by both routes (-9.698%); 2.0% is
  `pt.RISK_FREE_RATE`, sourced in `data/README.md`.
- **The repository's own tests do not collect the session's file**: `python3 -m pytest` gives
  36 passed with and without an `ai_session/my_optimiser.py` present.
- **The checklist corrects the plan.** E.7 says `git diff --stat main` lists the two expected
  files; a new file is untracked and does not appear there. The checklist and step 4 say so and
  use `git status --short` for it.
- **Product statements, checked today against current pages.**
  - GitHub Docs, "Asking GitHub Copilot questions in your IDE"
    (https://docs.github.com/en/copilot/how-tos/chat-with-copilot/chat-in-ide): Ask, Agent and
    Plan; "use the agents dropdown at the bottom of the chat view". The notebook's wording
    matches. The page describes no way of handing a plan to Agent; the notebook pastes the plan
    and says the instructor will show a more direct way if there is one.
  - VS Code Docs, "Manage approvals and permissions"
    (https://code.visualstudio.com/docs/agents/run/approvals): Manual is the default; Allow all
    "skips ordinary tool confirmations ... including for destructive actions"; "Manual doesn't
    mean that every command prompts". The notebook says the agent "may ask for approval", which
    is right.
  - GitHub Docs, "Adding repository custom instructions for GitHub Copilot"
    (https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions):
    `copilot-instructions.md` in `.github`. The notebook claims nothing about whether it is
    picked up; it tells participants to attach the file if the plan shows it was not seen.
  - Nothing invented: no menu, button or setting is named beyond Ask, Plan, Agent, the dropdown
    and Allow all. The ten unconfirmed points are listed for the instructor in the private notes.
- **Fallback without Copilot**: workable. No Plan: Ask with a stated first sentence. No agent:
  section G1 (three versions, same checklist), which I ran. No Copilot: G1, and exercise B from
  memory then from the file (M3 for the one mismatch with the notes).

## 7. Lab

- **Execution** against the refitted module, saved beside `portfolio_tools.py`: the solution exits
  0 and reproduces its stored outputs exactly (41 cells). The participant version exits 0 and
  prints "Step 0: correct" and six "not finished yet" lines.
- **Participant version**: no outputs, no execution counts, no solution code (placeholders are
  `None`, `pass` and comments). Check cells hold expected values, which is their purpose.
- **Expected values recomputed with my own code**:

| Step | Stated | Mine |
|---|---|---|
| 1, 2a | 13.32%; 0.959; largest weight 0.5138 (WES) | 13.322; 0.95900; 0.51382 |
| 2b | 4.02% and 0.959; 4.00%, 1.488 and 0.5311 (GOLD) | 4.015, 0.95900; 3.998, 1.48804, 0.53107 |
| 2c | VAF 92.19% and 0.00% | 92.194; 0.000 |
| 3 | frontiers start at 13.32, 4.02, 4.00 and end at RIO; at 11%: about 13, 10 and 7 | 13.35, 9.65, 6.60 |
| 4 | 1.221; four assets at 20% (RIO, WES, VAF, GOLD) | 1.22096; the same four |
| 5 | 0.02; -0.167; +0.236 | 0.0221; -0.1672; 0.2357 |
| 6a | 1.33 points; VAF 32.63%; 0.965 | 1.328; 32.63; 0.96503 |
| Solution | average correlation of two shares 0.33 | 0.3329 |

- **Doable from Part A**: everything it calls is in Part A (`corr.loc[shares, shares]` NB1 s7;
  `.mean(axis=1)` NB1 s6; `pt.portfolio_stats` NB3 s1; the two optimisers s4 and s5;
  `pt.efficient_frontier` s6; `max_weight` s8). The two new ideas (a Series taking a list;
  `.loc["2016":"2020"]` with `.corr`) are taught in the lab with a three-line example each.
- **In the slot**: 45 minutes is tight by about 3 (section 3). The rule for pairs behind at 14:22
  is in the lab and in the notes.
- **Title, numbering, location**: "Day 5 Lab 1"; file names unchanged; both files only in
  `fm_labs`.

## 8. Public exposure and hygiene

- **Route to old answers**: none left in the working tree. A search of every public text file for
  branch names, commit hashes, `git show`, "tutorial", "answers", "history", "recover" and the like
  finds nothing actionable; the old "Other branches" section and the other passages that named them are gone, and
  each is in `fm_labs/instructor/Day5_private_notes.md` (25 entries; I matched the removed lines
  and fragments against it).
- **README**: says the instructor distributes the lab, and nothing about instructor notes, owner
  decisions or the private repository. `data/README.md` no longer carries the owner question.
- **No lab, lab solution or instructor note** in the public repository. `ai_session/samples/` and
  the collapsed solutions are answers to unassessed class work, as the plan specifies. S3 is the
  one signpost.
- **No assessment files** exist in this repository.
- Secrets: none (pattern search of sources, outputs and metadata; nothing printed). Machine
  paths: none. Em and en dashes: none. US spelling: only code identifiers (`scipy.optimize`,
  `minimize`, `loc="upper center"`). Promotional words: none.
- nbformat: all five notebooks and both lab files validate (4.5), cell ids unique, kernelspec
  `python3`, execution counts 1..n in the executed ones. Files over 1 MB: none. Stray files and
  caches: none in either working tree.
- `python3 -m pytest`: 36 passed. Public names of `portfolio_tools`: 30 at `HEAD`, the same 30
  now, every signature unchanged.
- `.devcontainer/devcontainer.json` is unchanged (no Copilot extension; on the instructor's list).

### CONTENT_REVIEW.md status table

About 40 of the 52 rows and all 8 decisions were checked against the notebooks: E1 to E11, E13,
G1 to G9, G11, G12, S3, S4, P2, P5, P6, P7, P9, X4, X7, X8, X9. All correct in status and
location, including the counts in P2 (four in-class exercises, six hands-on steps, 20 exercises)
and "Neither is an optimum" in NB3 s3 for E6.

## 9. What I verified

Runs (whole, Part A alone, with every solution, with each cut, and four time-in-hand items);
stored against fresh outputs; cell-by-cell content account; restatements; every hands-on, lab and
AI value recomputed independently; prose numbers against outputs; pointers; cross-day pointers
against the Day 2, 3 and 4 working trees and plan C; the AI session's tests on all three samples
and the sixth test; three current documentation pages; README, boxes, instructor notes and run
sheet against each other; private notes against the removed text; hygiene; namespace; nbformat;
about 40 status rows.

## 10. What I did not check

- A real Codespace, and GitHub Copilot itself. Documentation only.
- Timings with a class. The estimates rest on the stated pace.
- Python versions other than 3.13.
- The finance and the outside facts of the 2021 to 2022 episode were not re-derived from sources:
  those cells are unchanged from the version verified at `HEAD`, confirmed by the cell match.
- External links in the notebooks, and the live-download path (`USE_LIVE_DATA = True`).
- The rebuilt FM_intro: Day 1 pointers were checked against the plan and an earlier reviewed
  copy, not a final one. Pointers from other repositories into this one.
- The after-class minute estimates (45, 50, 110, 90, 35).
- Every Part A sentence for wording; I read all new and changed text and sampled the rest.
- Visual rendering of charts and tables in VS Code.
- Memory: the one stored note (model tiering and piloting) had no bearing on this check.
