# Day 6 refit (FM_options, Day 6 Lab 1, `fm_labs/instructor/Day6_*`): independent verification 1

Verifier: independent, wrote none of the material. Date: 24 December 2026. Nothing in
`/home/user/FM_options` or `/home/user/fm_labs` was edited, staged or committed (`git status` line
counts 24 and 17 before and after; the Day 6 files are byte-identical to my copies at the end; other
days' files in `fm_labs` changed during the run, by other agents). All work was done on copies in
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/day6_refit_r1/` (`new` = working tree, `head` =
`git archive HEAD`, `labs`) with a fresh venv from the copy's `requirements.txt` plus jupyter,
nbconvert, ipykernel, pytest (Python 3.13.18, numpy 2.5.5, scipy 1.18.1, scikit-learn 1.10.0), and a
second venv that also has the Day 3 package installed from a copy of `FM_yield_curve` at `HEAD`.

## 0. Two runs of this verification

This report was first written at 03:30 UTC by an earlier run of this same verification step. The step
was started again at 06:22 UTC. In the second run I did not take the first report on trust:

- **Same material.** Every tracked, modified and untracked file of `/home/user/FM_options`, the two lab
  files and the two `Day6_*` instructor files are byte-identical to the copies the first run verified
  (`cmp`, file by file). The public repository's `HEAD` is still `cff37b5`; its reflog shows a
  work-in-progress commit made and undone by the coordinator at 06:22, which left the working tree as
  it was (24 lines of `git status`, as before).
- **Run again in the second run:** all ten notebooks whole and the Part A cuts (all exit 0); stored
  against fresh outputs with stream text joined and image bytes hashed (no difference except the
  folder name in the AI session's first cell, and notebook 7 without the Day 3 package; with the
  package, notebook 7 is identical); every collapsed solution inserted and run, whole and Part A
  (exit 0 except notebook 7, as described in section 5); `pytest` (162 passed and 27 skipped; 189
  passed with the Day 3 package); the lab's participant and solution files (participant: four "not
  finished yet", no error, no stored output; solution: stored equals fresh); public names of the five
  modules against `HEAD`; the searches for solution and history signposts, key-like strings, machine
  paths, dashes, US spelling and files over 1 MB; the pace counts.
- **Recomputed again with formulas of my own** (`scripts/indep2.py`, no course module imported): every
  expected value in the lab (exercises 1 to 7 and the check cells' constants), the hands-on values of
  notebooks 1, 2 and 9, the five rows of notebook 9 section 7 with their floors, and 0.2411 for card 2.
- **Read again in full:** notebook 9 Part A and G1, the AI session with its cards, templates and
  one-page handout, the lab as handed out, the README, the private instructor notes, every hands-on
  step and its solution, and plan E.1, E.8 and F.4.
- **Product statements fetched again** from GitHub Docs and Visual Studio Code Docs (section 6): confirmed.
- **Carried over from the first run without repeating:** the cell-by-cell and sentence-by-sentence
  content match against `HEAD` (section 4), the planted-fault test of `tools/check_pointers.py`, the
  mutation tests of the capstone cards, the reading of all 190 cross-day sentences, the 34 rows of the
  status table (in the second run I checked the locations named in about 15 rows, E1 to E9 and G1 to G15, against the notebooks' headings, and found them right), and
  the tests of the cut list.

The second run changed three things in this report: the timing headline (section 3.4: my central
estimate of real slack is about 25 minutes, in a range of 16 to 35), one more Minor item (M15), and a
note on the weight of S1.

## 1. Verdict

- **No Blocker.** Everything runs, whole and as Part A alone. Stored outputs equal fresh outputs
  (text and image bytes) in all ten notebooks and in the lab solution. Every collapsed solution
  runs. Every expected value of the new hands-on steps, of the lab, of the three capstone cards and
  of the AI session's table of faults was recomputed independently and agrees. No verified content
  was lost: all 701 cells at `HEAD` are accounted for and nothing was cut. Part A depends on Part B
  nowhere. No lab, solution or instructor note is in the public repository. No secret.
- **Three Should-fix items**: one leftover branch name in `CONTENT_REVIEW.md` (S1); the day's slack is
  real in total but almost all of it is after lunch (S2); notebook 3 still says that participants
  "typed" and "wrote" the Black-Scholes function on Day 1 (S3).
- **Fifteen Minor items.**
- **The day fits.** At the Day 3 verifier's pace the content needs about 325 of the 360 minutes
  between the opening and the close, which gives 35 minutes of slack (run sheet: 26). That method
  counts cells and words, and it is generous to notebook 9, where every idea is new: allowing about
  61 minutes there in place of 51, **real slack is about 25 minutes** (section 3.4). It is unevenly
  placed: about 5 minutes in Block 1, 2 in Block 2, 9 in Block 3, 10 in Block 4. If the machine
  learning session is taught to its full budget of 71 minutes, the total is about 16.
- **Safe to commit.** S1 is a one-line edit; S2 is an edit to the private notes; S3 is four
  sentences.

| Severity | Count |
|---|---|
| Blocker | 0 |
| Should fix | 3 |
| Minor | 15 |

## 2. Problems

| ID | Severity | File and location | Evidence | Suggested fix |
|---|---|---|---|---|
| S1 | Should fix | `CONTENT_REVIEW.md` line 288, finding E15, "Suggested fix" column | "Better: rebuild from the `jason` branch barrier notebook, which plots whole paths." Ruling c: nothing public may name the branches that hold the old lab and assessment files. Every other mention of that branch, of `2025` and of the ten commit hashes was removed and is verbatim in `Day6_private_notes.md` (checked token by token against `git diff HEAD`); this one was missed, and it is not in the private notes. The branch holds an old lab and a task sheet, not a solution (per the private notes), and decision C23 accepts the history, so this is not a Blocker | Replace with "Better: rebuild it with a chart of whole paths." and add the removed sentence to `Day6_private_notes.md` under "Finding E15" |
| S2 | Should fix | Run sheet (README, boxes, `Day6_INSTRUCTOR_NOTES.md`): placement of the time in hand | Section 3 below. Real slack before lunch is about 7 minutes (5.4 in Block 1, 1.6 in Block 2), and the lab, the only place outcome 3 is practised, is the last thing before lunch. About 20 minutes of slack are hidden inside the machine learning budgets. The cut list in the notes is ordered for the whole day: its first and third items (NB6) are after lunch, where no cut is likely to be needed | No content move is needed. In the private notes: (1) give the cut order by half-day. Morning: NB3 s9 the vega number (2), NB3 s8 hands-on delta (3), lab exercise 4 (7). Afternoon: NB6 s5 the trap (2), NB6 s6 vendor comparison and hands-on (4), the 14:19 pointers (2). (2) Say that the 10:23 time in hand belongs to Block 2: if Block 1 is on time, start NB3 s1 and s2 then. (3) Say that NB9 walks in about 51 minutes, so Blocks 3 and 4 each hold about 14 minutes, not 4 and 10. Optional: restate the NB9 box as 30 + 31 and show the 10 minutes as time in hand |
| S3 | Should fix | `3_black_scholes.ipynb` cell 0 ("On Day 1 you typed the Black-Scholes formula into a function and trusted it"), cell 6 ("On Day 1 you wrote `black_scholes_call(...)`", "Code you wrote on Day 1 therefore runs unchanged"), cell 12 ("On Day 1 you called `norm.cdf` and moved on") | Plan C.1 and C.2: on Day 1 the Black-Scholes capstone is "read through once" (10:00), and in the pre-work app it is a stretch problem. Notebook 1 was reworded for this ("On Day 1 you met a function that holds the Black-Scholes formula"); notebook 3 kept the self-study wording. Ruling g: a cross-day pointer must be true however the other day is taught | "On Day 1 you met the Black-Scholes formula as a function and trusted it"; "On Day 1 you used `black_scholes_call(...)`"; "Code written for the Day 1 function therefore runs unchanged"; "Day 1 called `norm.cdf` and moved on" |
| M1 | Minor | `9_machine_learning_prices_an_option.ipynb` cell 32 | "(If you have restarted the kernel since the break, run sections 2 to 4 again first.)" The imports are in "Before you start", so a restarted kernel stops at `NameError: np` | "run the notebook again from the top as far as section 4 (about ten seconds)" |
| M2 | Minor | `8_extensions_optional.ipynb` cell 7 | "they are not how the numbers are spoken" became "they are not convenient to read". The brief for notebook 8 was words and pointers only | Restore the `HEAD` wording, or accept |
| M3 | Minor | `6_implied_volatility.ipynb` cell 13 | "the module refuses a volatility that is not positive, as you saw in notebook 3, section 5". In class notebook 3 section 5 now only says so; the three refused inputs are in Part B (G2) | "as notebook 3, section 5, says" |
| M4 | Minor | `6_implied_volatility.ipynb` cell 32 (Part A) | Quotes "the 118 rows whose strike was listed once" and "the five expiries with merged series", which only G1 (Part B) prints. Not wrong; kept from `HEAD` | Add "(G1 counts them)" after "118 rows", or leave |
| M5 | Minor | `3_black_scholes.ipynb` section 3 heading | "The normal distribution in ten minutes" in a slot that gives the section under five | "The normal distribution, briefly", or leave |
| M6 | Minor | Notebooks 1 (ex 6), 2 (ex 5), 5 (ex 5): "(optional, harder)"; notebook 8: "Exercise n (optional)" | Day 3's fix round removed "(optional)" from after-class exercises (everything after class is optional) and kept "(harder)" | Follow Day 3, or leave as a known difference |
| M7 | Minor | `CONTENT_REVIEW.md` lines 7, 214, 270 | "the old files, which no longer exist", "the deleted binomial tree notebook", "left over from the deleted barrier notebook". No file, commit or branch is named; same residue as Day 3's N6 | Leave, or drop "deleted" |
| M8 | Minor | `CONTENT_REVIEW.md` ("The tag `v1.0.0` ... does not exist yet"), `README.md` Getting help, notebook 7 cell 16 | An owner item stated publicly. The install command in notebook 7 cannot work until the tag exists (the private notes list it) | Create the tag at release; then delete the three sentences |
| M9 | Minor | `FM_intro/course_review/DELIVERY_PLAN.md` B.5, B.6, D.3, E.8 heading, F heading | Still show the lab at 25 minutes, machine learning at 65 and AI session 5 at "15:50, 40 minutes". The amended run sheet says it wins, but the plan does not point to it | One line in B.5 pointing to `run_sheets/Day6_run_sheet.md` |
| M10 | Minor | `README.md`; `requirements.txt` | Plan F.1 asks for a "last tested" line. Only scikit-learn is fixed; the network's digits can also move with numpy and scipy, which are open-ended (`>=`) | One README line: "Last tested with Python 3.13, numpy 2.5, scipy 1.18, scikit-learn 1.10.0" |
| M11 | Minor | AI session cell 12, `git add -A` | It also commits the lab file that participants saved in the repository's top folder an hour earlier. The private notes say so; nothing public does | Tell participants at the lab to keep the file out of commits, or add a neutral pattern such as `*_lab*.ipynb` to `.gitignore` (owner's choice: it names nothing private) |
| M12 | Minor | Hands-on budgets: NB1 plot (4), NB1 exercise 1 (8), NB5 own seed (3) | My estimates for three quarters of the room are 5, 9 and 4: the plot needs six typed lines with a legend after a sketch on paper; exercise 1 part 2 needs the four trades worked out; the seed step is seven lines and a show of hands. Already counted in section 3 | None needed if S2 is done |
| M13 | Minor | AI session, step budgets (3, 4, 6, 5, 5, 2) | Fits card 2 only, and tightly: step 4 includes a commit, a branch and an agent run under Manual approvals; step 5 has 13 checklist lines in 5 minutes. My estimate is 29 to 30 minutes for card 2. Cards 1 and 3 rest on after-class material (the tree; `simulate_gbm_paths` and notebook 8 section 4); the cards and the notes say so. The overrun is covered by the 10 minutes at 16:35, as designed | None. The notes already steer pairs to card 2 |
| M14 | Minor | `/home/user/fm_labs/README.md`, `test*.txt` | Not updated for six days or for "Day 6 Lab 1" (carried over from Day 3's M10; outside this day's files) | With the other `fm_labs` edits of plan G.1 |

| M15 | Minor | `2_binomial_model.ipynb` cell 90, Part B | A heading "## Using AI on this" is left between G7 and "Your turn (after class)", holding two lines that point to card 1 of "today's AI session". It is not a G section, the README's structure has no such heading, and "today's" is read after class. The old section's content is in the AI session, as the plan asks | Fold the two lines into the end of G7 as a sentence ("Asking an assistant for this pricer, and checking it, is card 1 of AI session 5"), and drop the heading |

Note on S1: the branch it names holds the earlier, unsolved version of today's lab and a task sheet,
which the owner moved out of the public repository on purpose. Naming it breaks ruling c and decision
C24 as written. It is not a route to a solution (the private notes record that the old lab has
scaffolds and no answers), so it is not a Blocker, but it should be fixed before the commit and not
after.

Nothing wrong was found in: the finance and mathematics of any new passage; the product statements
(section 6); the lab and its solution; the tests; the two tools.

## 3. Timing

### 3.1 Method

Pace as in `DAY3_refit_verify2.md`: walk-through 0.8 minute a code cell, plus 0.5 for a cell of 20
lines or more, 0.5 for a deliberate error, 1.5 for each "Predict the output", 1 minute per 350 words;
lecture 0.4 minute a cell, 1 minute per 250 words, 1 minute a prediction; 1.5 minutes to open each
notebook; hands-on steps estimated one by one for three quarters of the room. Counts are of Part A
cells as they stand (`scripts/pace.py`). The "In class today" box and the objectives are not counted
as read aloud. For lecture sections that are taught from the board (NB9 s1, s9, s10) I allowed more
than the word count gives: 3, 2 and 7 minutes against 0.8, 0.9 and 2.0 plus the two questions.

### 3.2 Slot by slot

| Slot | Budget | Mine | Counted |
|---|---|---|---|
| 09:15 NB1 s1 to s5 | 31 | 31.2 | opening 1.5; title and "Before you start" 1.7; s1 2.8 (L); s2 2.5 (L); s3 9.7; s4 10.9; s5 2.1 |
| 09:46 NB1 hands-on | 4 | 5.0 | |
| 09:50 NB1 s6 | 8 | 7.3 | 5.0 walked, "When parity fails" 2.3 lectured |
| 09:58 NB1 exercise 1 | 8 | 9.0 | |
| 10:06 NB2 s1, s2 | 13 | 12.6 | opening 1.5; before 2.4; s1 3.4; s2 5.3 |
| 10:19 NB2 hands-on | 4 | 4.5 | |
| **Block 1 (75)** | **68** | **69.6** | **slack 5.4** (run sheet 7) |
| 10:45 NB3 s1 to s4 | 16 | 16.8 | opening 1.5; before 2.5; s1 2.5; s2 1.3; s3 4.7; s4 4.3 |
| 11:01 NB3 exercise 1 | 6 | 6.5 | with the scroll to below section 10 and back |
| 11:07 NB3 s5 to s7 | 14 | 15.3 | s5 7.6 (with opening `black_scholes.py`); s6 4.4; s7 3.3 |
| 11:21 NB3 s8 to s10 | 8 | 8.6 | s8 3.4; hands-on 3.5; s9 1.3; s10 0.4 |
| 11:29 NB5 s1, s2 | 10 | 9.2 | opening 1.5; before 1.8; s1 0.5; s2 5.4 |
| 11:39 NB5 s3 to s5 | 13 | 12.0 | s3 4.2; s4 2.9; s5 4.9 |
| 11:52 NB5 hands-on | 3 | 4.0 | |
| 11:55 Lab | 30 | 31.0 | 3.5 + 12 + 9 + 6.5 |
| **Block 2 (105)** | **100** | **103.4** | **slack 1.6** (run sheet 5) |
| 13:30 NB6 s1, s2 | 16 | 16.3 | opening 1.5; before 2.4; s1 2.6; s2 9.8 |
| 13:46 NB6 exercise 1 | 6 | 6.0 | |
| 13:52 NB6 s3 to s6 | 21 | 21.2 | s3 3.2; s4 1.7 (L); s5 9.3; s6 7.0 |
| 14:13 NB6 hands-on | 3 | 3.5 | |
| 14:16 NB6 s7 and pointers | 5 | 4.4 | |
| 14:21 NB9 s1 to s5 | 35 | 24.2 | opening 1.5; before 1.2; s1 3.0; s2 2.1 + hands-on 2.5; s3 4.5; s4 4.8; s5 1.1 + hands-on 3.5 |
| **Block 3 (90)** | **86** | **75.6** | **slack 14.4** (run sheet 4) |
| 15:15 NB9 s6 to s10 | 36 | 27.1 | s6 4.7; s7 hands-on 8.5 and chart 1.1; s8 3.8; s9 2.0; s10 7.0 |
| 15:51 AI session 5 | 44 | 49.0 | 2 + 30 + 2 + 10 + 5 |
| **Block 4 (90)** | **80** | **76.1** | **slack 13.9** (run sheet 10) |
| **Day (360 between opening and close)** | **334** | **324.7** | **slack 35.3** (run sheet 26) |

The options notebooks come out within a minute or two of the run sheet's own estimates (186.0 there,
about 189 here with my longer hands-on steps). The difference is in notebook 9: it was built well
inside its budget (Part A is 16 code cells and 3,100 words; it executes in 10 seconds), so the 71
minutes carry about 20 minutes that the run sheet does not show as time in hand. That is a good
place for slack, because the material is new in kind, but it is after lunch.

### 3.3 Assessment

- **Fits.** Real slack is above the 20 minutes of ruling f under the stated method. No content move
  to Part B is needed. If the owner wants the slack visible and before lunch, see S2.
- **Passive stretches.** The longest stretch with nothing typed is 09:15 to 09:46, 31 minutes, with
  two predictions and participants running cells for 23 of them: at the limit of "about 30", not
  over it. The others: 11:29 to 11:52 (23), 13:52 to 14:13 (21), 15:31 to 15:51 (20, ending with two
  questions answered aloud). No lecture segment is longer than 14 minutes.
- **Overloaded slots.** NB3 s5 to s7 (15.3 in 14) and the lab (31 in 30) are the two that I expect to
  run over; both are in Block 2.
- **Outcomes.** All five are delivered in class and each is practised by a typed step: 1 (NB1
  hands-on and exercise 1), 2 (NB2 hands-on; NB3 exercise 1 and section 7; NB5 section 2), 3 (NB5
  hands-on; the lab), 4 (NB6 exercise 1 and hands-on), 5 (NB9, three hands-on steps; the capstone).
- **Agreement of the four sources.** README run sheet, the six "In class today" boxes, the lab's own
  table, the private notes and the amended run sheet agree on every clock time and minute. Sums
  checked: Block 1 90 with the opening, Block 2 105, Block 3 90, Block 4 90, close 15; boxes 51, 17,
  44, 26, 49, 71, 44; contents table minutes equal the boxes. Every reference in the README, the
  cards and the notes resolves (`tools/check_pointers.py`: 1,052 pointers, none to look at; five
  faults that I planted in a copy were all reported).
- **Cut list.** The first three cuts were tested by me: Part A of NB6 without the trap cell, without
  the vendor comparison and the hands-on, and without all three; Part A of NB3 without the vega cell,
  and without it and the hands-on. All run. The numbers the notes quote for each cut are right.

### 3.4 Second look: notebook 9, and the headline number

The pace formula gives section 4 of notebook 9 (what a unit is, the training loop, 1,249 parameters,
one unit worked by hand, the loss curve) 3.8 minutes walked, and the first run allowed 4.8. For a room
that has never seen a neural network, with the loop drawn on the board as the private notes ask, 8 to 9
minutes is more likely, which is what the notes budget. The same applies in a smaller way to sections
1, 6 and 9. My estimate for notebook 9 taught properly is about 30 minutes before the break and 31
after it, 61 in all, against 51 by the formula and 71 in the budget.

| | By the formula | My central estimate | Notebook 9 at full budget |
|---|---|---|---|
| Block 1 | 5.4 | 5.4 | 5.4 |
| Block 2 | 1.6 | 1.6 | 1.6 |
| Block 3 | 14.4 | 8.6 | 3.6 |
| Block 4 | 13.9 | 10.0 | 5.0 |
| **Day** | **35.3** | **25.6** | **15.6** |

So the day meets ruling f (at least 20 minutes of real slack) at a realistic pace, with about 5
minutes to spare, and no content has to move. If the owner wants the margin to hold even with notebook
9 at full budget, the cheapest change is one of these, not both: move notebook 6's "The trap: using
the spot" (the last subsection of section 5, 2 minutes) and the vendor comparison in section 6 (2 minutes) to G1 and
G2 of that notebook, which brings the day to about 20 in the worst case; or shorten notebook 9's box
to 30 + 31 and show the 10 minutes as time in hand, which changes no content. The morning remains the
tight half whichever is chosen: S2 stands.

## 4. Content account

Method: every cell at `HEAD` (701 in eight notebooks) matched against every cell of the nine
notebooks and the AI session by normalised text, then sentence by sentence
(`scripts/match.py`, `scripts/match_delta.py`).

| Notebook | Cells at `HEAD` | Identical | Near (ratio 0.9 or more) | Changed | Where the content is now |
|---|---|---|---|---|---|
| 1 | 94 | 61 | 27 | 6 | Part A s1 to s6; G1 (old s5), G2 (covered call, the fund), G3 (rate rise); exercises 2 to 6 |
| 2 | 101 | 68 | 24 | 9 | Part A s1, s2; G1 to G7; old s9 in the AI session (cells 6 to 8, 13) |
| 3 | 89 | 51 | 27 | 11 | Part A s1 to s10; G1 to G4; exercise 1 in class, 2 to 5 after |
| 4 | 80 | 59 | 18 | 3 | In place |
| 5 | 85 | 54 | 23 | 8 | Part A s1 to s5; G1 to G6 |
| 6 | 99 | 72 | 20 | 7 | Part A s1 to s7; G1 (filters by hand), G2 (four expiries) |
| 7 | 59 | 27 | 27 | 5 | In place |
| 8 | 94 | 79 | 14 | 1 | In place |

- 362 sentences at `HEAD` are not in the new files word for word. 276 have a close counterpart and
  differ only by "week" to "Day", renumbered pointers, tense, or "(after class)". I read all 276
  word-level differences. The other 86 are the old objectives, "Before you start" lists, "Time:"
  lines, recaps and "Next" cells, rewritten for Part A and a taught day; the one sentence of
  substance among them ("With any other drift the simulation ... breaks put-call parity") is now in
  notebook 5's "What Part B added". Two edits go beyond the brief: M2, and nothing else.
- **Nothing was cut.** The two cells with no match are the "Next" cells of notebooks 6 and 8.
- **Code and outputs.** Of the 292 code cells at `HEAD`, 276 have the same source; every one of
  their stored outputs is unchanged except where a module's docstring or printed message changed
  "week 3" to "Day 3" (three cells). The 16 with changed source: variable `week_1_price` renamed, the
  `assert len(clean) == len(step_c)` moved to G1 as the run sheet asked, `%xmode` lines moved with
  the cells around them, the check cell that became card 1's (three checks became four), and comment
  wording. All G-section outputs of notebooks 5 and 6 equal `HEAD`.
- New: notebook 9 (80 cells), the AI session (29 cells), eight hands-on steps, NB1 exercise 1, the
  three sentences in NB1 section 2, the model line in NB5 section 2, the 120-word opening of NB6
  section 4, cards, `SPEC.md`, templates, `RESPONSIBLE_USE.md`, `.github/copilot-instructions.md`,
  two tools, one test file.

## 5. What I verified, by running

1. **Runs.** All ten notebooks whole (exit 0; 3 to 38 seconds each), the seven with a Part B cut at
   the heading (exit 0), and both again with every collapsed Python block inserted as a cell after
   its `<details>` cell (71 blocks whole, 28 in Part A). The only failure is the intended
   `ValueError` in the solution to notebook 7 exercise 4, and, without the Day 3 package, notebook 7's
   package-only solutions. Notebook 7 was also run with the package: stored outputs equal fresh.
   Inserting the solutions changes the output of no original cell (no name is clobbered).
   `tools/check_in_class_path.py` on a copy: all "ok".
2. **Stored against fresh outputs.** Text and image bytes identical in every code cell of notebooks
   1 to 6, 8, 9, of 7 (with the package), of the AI session (apart from the folder name of my copy
   and pytest's timing) and of the lab solution.
3. **Hands-on steps and in-class exercises**, recomputed with my own formulas, importing no course
   module (`scripts/indep.py`): NB1 floor -12.31; 23.90 against 23.9016 and -14.15 against -14.1475;
   parity put 17.3975, dear by 0.6025, loan 114.1475. NB2 `p` 0.504237, put 4.7158, both sides
   4.8771. NB3 bumped delta 0.727897; put 13.6018 with delta -0.6074, call 5.2395. NB5 seed 7:
   10.2280, 0.1455, 9.94 to 10.51. NB6 round trip; 5180 put, 12.15, 24.49%, neighbours' average
   24.69%. Each step uses only names and functions that Part A has shown by that point.
   Claims "needs only Part A" tested: NB2 exercise 1, NB3 exercises 2 to 5, NB9 exercise 3 run after
   Part A alone.
4. **Notebook 9.** Fixed seed reproduces every number: 20.22; 19.8756; -28.58 and 14.0%; 5.400 and
   5.406; 1,249 parameters, 156 passes, 312.98 to 0.0030; 0.0577 and 0.0589, 82.5%, 1.46; 10.5137;
   the six overfitting rows; 65.69, 83.24, 83.46, 27.94, 21.33 with their floors; 4.3%, -0.26, 2.2%,
   0.0074; 0.0541, 0.0802, 1.76; all of Part B and the three exercise solutions. Prose claims checked
   against outputs or by a calculation of my own: 160 + 1,056 + 33; 15,600 adjustments (batches of
   200); "half the average squared error plus a penalty" and "divides it by twice the number of
   examples" (the library's definitions); "almost every unit in the second layer has reached a flat
   part" at 200 (31 of 32 units beyond 0.95 in size; the output's slope there is -0.02); "from about
   175 it goes flat" (81.35 at 175, 83.24 at 180). Run time: Part A 10 seconds, whole notebook 38
   seconds through nbconvert, on a CPU. The five charts were looked at.
   **Bridge to language models (section 10):** accurate and modest. It says what is shared
   (parameters, a loss, training on examples; tokens; a probability for every next token; sampling
   and repeating), what differs (scale, construction, data, further training on judged answers), why
   output can be fluent and wrong, and where the comparison stops (wider coverage; tools). It gives
   no size, names no product and does not say a language model is "just" this network. It follows
   plan F.4 item by item.
5. **AI session.** For each card, the finished tests pass on the course's own version; with tests
   written and no function all three fail with `AttributeError`, as cell 11 says. Faults rebuilt by
   me: card 1 without the exercise test 5.5715 (fails 1 and 3), with 0.5 for `p` 6.9719 (fails all
   three), without the test at the first node 6.0896, 7.9636, 6.4996 (passes all three); card 2
   priced as a call (fails 1), no bound check (fails 2 only because of the message); card 3 final
   price only 5.3082 (fails 1 and 3), undiscounted 4.4520 (fails all three). Card values: 6.0896,
   7.9636, 6.4996 from my own tree; 4.2349 with standard error 0.0224. Part B: 40.0000 against
   35.1229 and 35.1772; 38.3471 and 39.9950 without the first-node test; both extra tests pass.
6. **Lab.** The participant file runs top to bottom as handed out (four "not finished yet", no
   error, no stored output, no solution code). The solution runs; stored equals fresh. Recomputed
   independently: 5.9885 and delta 0.4816 (the old "6.04" is the 110 strike of exercise 2); 5.9287
   and 0.1072; the five strikes with their standard errors; 10.4591, 0.2133, 0.2059; 10.4577,
   5.5802, 4.8775, 4.8771; the 0.09 (0.0903 in theory); the after-class values. It imports from
   `black_scholes.py`, uses `default_rng` passed in, and has no `np.random.randn` or
   `np.random.seed`. It needs only NB5 Part A and NB1 and NB3 Part A.
7. **Hygiene, public repository.** No lab, solution or instructor file; no mention of instructor
   notes, private notes or owner decisions apart from M8; solution and history signposts: S1 only.
   Key-like strings: none. Machine paths: one, `/workspaces/FM_options/black_scholes.py` in the
   traceback of notebook 6's deliberate error, unchanged from `HEAD` and what a Codespace shows.
   nbformat 4.5 valid, unique cell ids, execution counts in order, kernelspec `python3`. Largest
   file: the option chain CSV, 1.96 MB, unchanged; no notebook over 1 MB. No em or en dashes. No US
   spelling in prose (`color`, `math`, `optimize` are code). "Week" survives only as a length of time
   and in the quoted findings of `CONTENT_REVIEW.md`. `python -m pytest`: 162 passed, 27 skipped
   without the Day 3 package; 189 passed with it. Public names of all five modules identical to
   `HEAD`; `binomial.py`, `monte_carlo.py`, `option_chain.py` byte-identical; the other two and the
   tests differ in wording only. There is no assessment file in this repository; the README mentions
   "the assessed tasks" only in the 16:45 row.
8. **Heading style and structure.** Exactly `# Part A: In class` and
   `# Part B: Going further (after class)` in the seven files that have them; sections 1..n, G1..Gn;
   "Your turn (in class)", "Recap", "Your turn (after class)", "Next" in that order; notebooks 4, 7,
   8 carry the "After class: extension notebook" box. README matches the shape of Day 3's.
9. **Cross-day pointers.** All 190 distinct sentences that name Days 1 to 5 were read. Day 3 names
   are the final ones. Checked in the other repositories' working trees: Day 4's fitted line with
   beta on daily returns is in Part A of its notebook 7 (NB9 section 1 is right); `brentq`, `zip` and
   the bootstrap are in Day 3 Part A; `assert`, `raise`, `sqrt(252)`, `rolling` in Day 2 Part A;
   in-sample against out-of-sample and broadcasting in Day 5 Part A; commit and branch before
   delegating in AI sessions 3 and 4. Exception: S3.
10. **`CONTENT_REVIEW.md` status table.** 34 of the 79 rows checked against the files (E1 to E5, E8,
    E9, E12 to E15, E19, E20, G1 to G8, G11, G13 to G15, S1, S2, P1 to P3, P5, P7, P12, X3, X9, D3,
    D9): every status and location is right, including the exercise counts in P1 and the test counts.
11. **Private files.** `Day6_INSTRUCTOR_NOTES.md` is marked private, agrees with the run sheet, and
    every number in it (prices, counts, 162 and 27) is right. `Day6_private_notes.md` holds the
    removed text; every removed commit hash, branch name and old file name is in it.

## 6. Product statements against current documentation (24 December 2026)

| Statement in the session or notes | Source read | Result |
|---|---|---|
| Agents named Ask, Plan and Agent, chosen from the agents dropdown at the bottom of the chat view | GitHub Docs, "Asking GitHub Copilot questions in your IDE" | Confirmed |
| Permission levels Manual (default), Assisted, Allow all; "Allow all ... skips the ordinary confirmations, including for destructive actions" | Visual Studio Code Docs, "Manage approvals and permissions" | Confirmed. The page also says "Manual doesn't mean that every command prompts"; the notebook's "read each request before you approve it" is consistent with that |
| `.github/copilot-instructions.md` holds repository conventions; "a request, not a lock" | Plan E.1 (not re-read today) | As recorded in the plan |

Nothing is invented: no other button, menu or setting is named. What a subscription does with
prompts is marked "for your instructor to confirm". Section 6 gives both fallbacks (chat without
Agent; no assistant at all), and both keep the specification and tests first.

## 7. What I did not check

- In the second run: the content match against `HEAD`, the mutation tests of the cards, the planted
  faults in the pointer tool and the cut-list tests were not repeated (section 0). They stand on the
  first run, on byte-identical files.

- A real Codespace, GitHub Copilot itself, how long a delegation takes, and whether Git in a new
  Codespace commits without asking for a name.
- Notebook 9's digits on another machine or with other numpy and scipy versions (M10).
- The times with a class. The pace is the Day 3 verifier's; my hands-on estimates are judgements.
- The live download in notebook 4; the `pip install ...@v1.0.0` line (the tag does not exist).
- Which part of Days 4 and 5 teaches a table built from a list of dictionaries, which the lab's
  exercise 2 uses (the lab gives the skeleton and the five keys).
- The public history of the repository, other days' repositories, and `fm_labs` beyond the two lab
  files and the two Day 6 instructor files.
- The pointer tool was tested with five planted faults, not exhaustively.

## 8. Defects attributable to the builders, by group

| Group | Blocker | Should fix | Minor |
|---|---|---|---|
| Notebooks 1 to 3 | 0 | 1 (S3) | 2 (M5, half of M6 and M12 counted here) |
| Notebooks 5 and 6 | 0 | 0 | 2 (M3, M4) |
| Notebooks 4, 7, 8 | 0 | 0 | 1 (M2) |
| Notebook 9 | 0 | 0 | 1 (M1) |
| AI session | 0 | 0 | 2 (M11, M13) |
| Assembler (README, `CONTENT_REVIEW.md`, requirements, private notes, lab) | 0 | 1 (S1) | 3 (M7, M8, M10) |
| Design (amended run sheet), not a builder | 0 | 1 (S2) | 2 (M9, M12) |
| Carried over, outside this day's files | 0 | 0 | 2 (M6, M14) |

M15 belongs to the builders of notebooks 1 to 3 (one more Minor in that row).

Builders' totals: 0 Blocker, 2 Should fix, 12 Minor. The lab and its solution, the tests and the two
tools have no defect.
