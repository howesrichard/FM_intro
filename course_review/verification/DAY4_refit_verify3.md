# Day 4 refit (FM_momentum, Day 4 Lab 1, `fm_labs/instructor/Day4_*`): independent verification 3

Verifier: independent, wrote none of the material. Date: 24 December 2026. This is the confirming
check after the fix round that followed `DAY4_refit_verify2.md`.

Nothing in `/home/user/FM_momentum`, `/home/user/fm_labs` or `/home/user/FM_intro` was edited,
staged or committed by me. Checksums of the 40 files of the public working tree and of the 7 Day 4
files of `fm_labs` plus the run sheet were taken at the start and at the end and are identical.
(`FM_intro/course_review/DELIVERY_PLAN.md` changed during the review, at 06:54 UTC, in its Day 6
lines only: another agent's work, not mine and not Day 4's.) All work was done on copies in
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/day4_refit_r3/` with a fresh venv built from
the copy's `requirements.txt` (Python 3.13.18, numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2,
scipy 1.18.1, pytest 9.2.0, nbconvert 7.18.0).

"Cell n" is the position in the refitted notebook (first cell is 0). N1 to N7 are the second
report's items. New items are R1 and R2.

## 1. Verdict

- **Safe to commit. No Blocker and no Should-fix item.**
- **All seven items of the second report are fixed**, each confirmed by running or reading the
  result (section 2). The optional move the second report suggested (the `bt.plot_trades` chart
  from notebook 2 section 8 to the start of G1) was also made, and made cleanly.
- **No regression.** The seven notebooks and the AI session run whole and as Part A alone, stored
  outputs equal fresh outputs in all 256 code cells, all 40 collapsed solutions run, the lab and
  its solution run, 55 tests pass, and every number I recomputed with separate code agrees.
- **Real slack is about 25 minutes** (24.9: 5.0, 7.2, 6.8 and 5.9 by block) on the same
  conservative basis as the second report, and it now holds with the hand-outs counted, because
  neither hand-out is in class time any more. The requirement of 20 is met with margin.
- Two Minor items, both wording left by the fix round (R1, R2).

### Counts

| Severity | Total | Attributable to builders or fixers | Run sheet, plan, cross-day or pre-existing |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Should fix | 0 | 0 | 0 |
| Minor | 2 (R1, R2) | 2 | 0 |

Carried forward unchanged from the earlier reports, not counted again: owner questions in public
files (M7; ruling h), the Copilot extension missing from the devcontainer (M10, on the "to confirm"
list), and the key-like string in the public history (owner action, private notes item 1).

Builder-attributable defects by group, this round:

| Group | Blocker | Should fix | Minor |
|---|---|---|---|
| A: notebooks 1 and 2 | 0 | 0 | 0 |
| B: notebooks 3, 4 and 5 | 0 | 0 | 0 |
| C: notebook 7 | 0 | 0 | 0 |
| D: notebook 6, `ai_session/`, `.github/` | 0 | 0 | 0 |
| Labs | 0 | 0 | 0 |
| Assembler (README, instructor notes, CONTENT_REVIEW, tools, run sheet addenda) | 0 | 0 | 2 (R1, R2) |

## 2. The second report's items: status and evidence

What changed since the second report, found by comparing every file with the second round's copy:
notebooks 2, 5 and 7, the AI notebook, `README.md`, `CONTENT_REVIEW.md`, `tools/run_notebooks.py`,
the instructor notes, the private notes and the run sheet (new section 9 and three "superseded"
lines). Nothing else: the lab, its solution, the two private samples, the module, the tests, the
assessment brief and notebooks 1, 3, 4 and 6 are byte for byte the files of round 2.

| ID | Status | Evidence |
|---|---|---|
| N1 slack stated as 25 but 19.7 with hand-outs charged | **Fixed** | The lab is now posted at the 10:30 break (README "The lab", notes "Before the day" and rows 10:24 and 12:19, run sheet change g). Only pairs without an agent save a sample file in class (AI notebook cell 25, notes, README, change h). The chart of `bt.plot_trades` moved to G1 and its minute went to exercise 1 (change i: 10:45 is 16 minutes, 11:01 is 9). The notes now say what the 25 depends on, and that handing both files to the room in class would cost about 4 minutes and leave Block 2 with about 4. My recount: 24.9 (section 4) |
| N2 "39 code blocks" | **Fixed** | `CONTENT_REVIEW.md` line 127: "All 40 code blocks in collapsed solutions (35 for the exercises, 5 for the hands-on steps)". I count 5 + 7 + 4 + 6 + 5 + 7 + 6 = 40, and all 40 ran |
| N3 `FM_labs` named in line 433 | **Fixed** | Now "a separate labs repository" (line 434). A search of the whole public tree for `fm_labs` / `FM_labs` finds nothing |
| N4 "the fifth is optional" | **Fixed** | Notebook 5 cell 78 and notebook 7 cell 93 both say "the fifth is harder" |
| N5 `run_notebooks.py` overwrote the AI session's outputs when the samples were absent | **Fixed, tested** | Without the samples the tool prints a warning naming the two missing files, skips the AI notebook and leaves it byte for byte unchanged (checksum), also when the path is given as `./ai_session/...`. With the samples in place it executes the notebook and reproduces the stored outputs apart from the folder name and `pytest` timings. The docstring and the private notes say the same |
| N6 Git paragraph and AI table without the sample files | **Fixed; see R1** | The paragraph names the two sample files and the row "0 to 8" says when to make them available |
| N7 superseded sections of the run sheet unmarked | **Fixed; see R2** | Sections 2, 4 and 6 each open with "Superseded in part by sections 8 and 9, which win where they differ" |

## 3. New problems

| ID | Severity | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|---|
| R1 | Minor | `fm_labs/instructor/Day4_INSTRUCTOR_NOTES.md` lines 143 to 145 ("Git") | "...harmless as long as nothing is pushed to a public copy. The sample files answer step 3b of the lab. Say so." Before the fix round "Say so" followed the sentence about not pushing. It now follows the sentence about the samples, and reads as an instruction to tell the room that the samples answer the lab | Swap the last two sentences: "...pushed to a public copy. Say so. (The sample files answer step 3b of the lab.)" | Assembler, fix round (residue of N6) |
| R2 | Minor | `FM_intro/course_review/run_sheets/Day4_run_sheet.md` section 8; `DELIVERY_PLAN.md` lines 500 and 1237 | Sections 2, 4 and 6 were marked as superseded, section 8 was not. It still gives the row "12:19, 11, B, The lab file is handed out, saved and opened", change c ("Handed out at 12:19"), change f ("hands them out at 15:35"), exercise 1 at 8 minutes and "Real slack ... 5.2, 7.5, 6.5 and 5.9", all replaced by section 9. Section 9 does say that it wins, so a reader who reaches it is not misled. The plan's two "Amended by" lines say "its addendum", and there are now two | One line under the heading of section 8: "Superseded in part by section 9". "its addenda" in the plan | Assembler (allocation file), fix round (residue of N7) |

Not counted: the dashes and "15 Feb 2026" in `Assessment/assignment.ipynb` (ruling h);
`output/build_report.json` on disk holds a machine path but is ignored by `.gitignore` and is not
in the pushed checkpoint; `CONTENT_REVIEW.md` still names the old lab file
`Lab/Simple_Strategy.ipynb` in its original findings (a participant file, not a solution, accepted
in both earlier rounds) and uses "this week" in four original findings that describe the
repository before the rebuild (unchanged from `HEAD`).

## 4. Timing

### 4.1 Method and pace

As in the first two reports and the second Day 3 verification: walk-through 0.8 minute a code
cell, plus 0.5 for a cell of 20 lines or more, 0.5 for a deliberate error, 1.5 for each "Predict
the output", 1 minute per 350 words (collapsed solutions not counted); lecture 0.4 a cell, 1
minute per 250 words, 1 a prediction; 1.5 to open a notebook and run its setup, 0.5 to reopen one.
Hands-on steps estimated one by one for three quarters of the room.

I recounted all twelve walk-through and lecture slots from the cells as they stand, with my own
script. For the one slot the fix round changed (notebook 2, sections 5 to 8) I use my count. For
every other slot my count is equal to or below the figure the second report used, and I keep the
higher figure, so the headline is conservative.

### 4.2 Slot by slot

| Clock | Slot | Sheet | Conservative | My own count |
|---|---|---|---|---|
| 09:15 | Notebook 1, sections 1 and 2 | 10 | 10.2 | 9.3 |
| 09:25 | Notebook 1, exercise 1 | 5 | 6 | 6 |
| 09:30 | Notebook 1, sections 3 to 5 | 16 | 14.7 | 14.5 |
| 09:46 | Notebook 1, exercise 2 | 5 | 6 | 6 |
| 09:51 | Notebook 1, sections 6 to 8 | 9 | 8.7 | 8.6 |
| 10:00 | Notebook 2, sections 1 to 4, walk-through | 19 | 18.9 | 15.7 |
| | Two hands-on steps | 5 | 5.5 | 5.5 |
| | **Block 1 (75)** | **69** | **70.0** | **65.6** |
| 10:30 | Lab file posted at the break | none | 0 | 0 |
| 10:45 | Notebook 2, sections 5 to 8 (12 cells, 1,719 words, 1 prediction): **changed** | 16 | 16.5 | 16.5 |
| 11:01 | Notebook 2, exercise 1: **changed** | 9 | 8.5 | 8.5 |
| 11:10 | Notebook 3, lecture | 18 | 19.2 | 18.7 |
| 11:28 | Notebook 3, exercise 1, show of hands | 2 | 2 | 2 |
| 11:30 | Notebook 4, sections 1 to 3, walk-through | 17 | 18.5 | 16.9 |
| | Hands-on: the short | 4 | 4.5 | 4.5 |
| 11:51 | Notebook 4, sections 4 to 6 | 9 | 9.0 | 9.0 |
| 12:00 | Notebook 5, two results | 6 | 6 | 6 |
| 12:06 | Notebook 6, example and sections 1 and 2 | 10 | 10.6 | 8.9 |
| | Hands-on: CAGR | 3 | 3 | 3 |
| | **Block 2 (105)** | **94** | **97.8** | **94.0** |
| 13:30 | Lab 1, steps 0 to 5 (file already open) | 40 | 43 | 43 |
| 14:10 | Notebook 6, sections 3 to 7, walk-through | 19 | 19.2 | 18.9 |
| | Hands-on: BHP's worst fall | 3 | 3.5 | 3.5 |
| 14:32 | Notebook 7, sections 1 to 3 | 13 | 12.5 | 12.3 |
| 14:45 | Notebook 7, exercise 1 | 5 | 5 | 5 |
| | **Block 3 (90)** | **80** | **83.2** | **82.7** |
| 15:15 | Notebook 7, sections 4 to 6 | 20 | 19.1 | 19.1 |
| 15:35 | AI session 3 (sample saved only by pairs without an agent) | 55 | 58 | 58 |
| 16:30 | Assessment briefing | 7 | 7 | 7 |
| | **Block 4 (90)** | **82** | **84.1** | **84.1** |
| | **Four blocks (360)** | **325** | **335.1** | **326.4** |

- **Real slack: 24.9 minutes** (5.0, 7.2, 6.8 and 5.9 by block). It agrees with the "about 25
  (5, 7, 7 and 6)" of the instructor notes and the "5.0, 7.2, 6.8 and 5.9" of run sheet section 9.
  If one minute is charged at 12:19 for the people who did not save the lab at the break, 23.9.
  On my own counts throughout, 33.6. So the range is about 24 to 34, and 25 is a fair statement.
- **The tightest block is the first** (5.0), as the notes say, with the standing instruction to
  start notebook 2 section 5 before the break when it does run to time.
- **Slack is above 20, so no cell needs to move.** No recommendation.
- **The 25 depends on two practices** that are outside the notebooks: the lab posted at the 10:30
  break, and no hand-out to the whole room at 15:35. The notes say so in the first paragraph and
  give the cost if they are not followed (about 4 minutes; Block 2 then has about 4). How the lab
  is posted is still on the "Owner to confirm" list ("how the labs are distributed").
- **No passive stretch over about 30 minutes.** Typing or deciding falls at 09:25, about 09:37
  (prediction), 09:46, about 10:04 (prediction), 10:13, 10:21, about 10:52 (prediction), 11:01,
  two predictions in the lecture and a show of hands at 11:28, about 11:44, about 11:53
  (prediction), about 12:13, the lab, about 14:15 (prediction), 14:21, about 14:25 (prediction),
  14:45, about 15:16 and 15:26 (predictions), 15:43. Longest with nothing typed: 11:10 to about
  11:44, 34 minutes, with two predictions and a show of hands inside it. Longest with nothing
  typed or decided: about 20 minutes. Unchanged from round 2 except that exercise 1 of notebook 2
  now starts a minute earlier.
- **No overloaded slot.** The densest is still notebook 4, sections 1 to 3 (15 code cells in 17
  minutes).
- **All five outcomes are delivered and practised in class**, as in round 2. The chart that moved
  is not an outcome: section 8 keeps the functions, the comparison with the hand-built result and
  the twelve-value check, its table sends `bt.plot_trades` to G1, and the assessment brief and the
  README already said that markers are after class (notebook 2, section G1).
- **The documents agree** (compared by script). README run sheet, the instructor notes' run sheet
  and run sheet sections 2 + 8 + 9 have the same clock times and minutes; the README clock is
  continuous from 09:00 to 17:00. The eight boxes give 45, 49, 20, 30, 6, 35, 38 and 55, each
  equal to the sum of its rows and to the README contents table (278). The notes' types sum to
  O 37, L 30, W 154, H 39, lab 40, AI 55, in hand 35: 390, as section 9 says. After-class minutes
  agree between each box and the README. All 46 pointers of the form "NBn sM / Gk / ex k" in the
  instructor notes resolve to a real heading.

## 5. Runs

- **Whole notebooks**, fresh kernel, packaged matplotlib settings, no `--allow-errors`: the seven
  notebooks and the AI session completed (the AI session twice: without the sample files, as the
  public repository holds it, and with them).
- **Copies cut at the Part B heading** (cells 75, 67, 40, 56, 7, 57, 54 and 29): all eight
  completed, and every Part A output equals the same cell's output in the whole run (the AI
  session differs only in the folder name and `pytest` timings).
- **Stored against fresh outputs**: identical for all seven notebooks in all 256 code cells
  (50, 35, 15, 42, 38, 34, 42), text, tables and images, once consecutive pieces of one printed
  output are joined. Execution counts run 1 to n. Kernelspec `python3`. The only stored errors are
  the two cells tagged `raises-exception` (notebook 1 cell 83, notebook 2 cell 76, both in Part
  B). The AI session with the samples in place reproduces its stored outputs apart from the folder
  name and three `pytest` timings.
- **Collapsed solutions**: all 40 code blocks of the seven notebooks executed in place in the
  whole notebooks, and the 10 that belong to Part A again in the cut copies, none with an error.
  The AI session's six one-line solutions are lines of files, so I applied them to the files and
  ran the tests (section 7).
- **The move in notebook 2**: Part A alone no longer calls `bt.plot_trades` and nothing in Part A,
  the hands-on steps or exercise 1 needs it. G1 finds `result`, `entry_days` and `exit_days` from
  Part A. Section 8's table, the recap, the Part B table, cell 74 ("at the start of this section")
  and the README's "Renamed" row ("9: 8, G1 and G2") all point to the new place.
- **Time-in-hand exercises and cuts**: notebook 4 exercise 3 and notebook 6 exercise 2 run
  straight after Part A alone; Part A of notebook 6 without section 7 (cut 3) and of notebook 7
  without section 4 (cut 4) run to the end.
- **Repository checks**: `python3 -m pytest` 55 passed (55 at `HEAD`); `pyflakes` clean on the
  module, tests, tools, the AI files, the public sample and the two private samples;
  `tools/check_pointers.py` 649 pointers, 0 to look at; `tools/check_in_class_path.py` 16 runs
  "ok"; `tools/run_notebooks.py` tested in three states (N5).
- **Values recomputed with my own code, no course module**: notebook 1 exercises 254 rows and
  +42.8%, 63 empty rows and +9.7%; notebook 2 48.3% and 1,955 days, positions 0, 0, 0, 1, 1, 1 on
  8 to 15 January 2020, +119.2%, +3,987.6% and +50.9% for lags 1, 0 and 2, 193 trades, BHP -6.5%
  against +213.8% with 197 trades and 39.5% of days; notebook 4 the short leg -$898,383, the long
  leg +$1,761,951, together +$863,568 (winners NVDA, AMD, AMZN, IDXX, XEL); notebook 6 CAGR 5.0%
  against 7.4% by division over 16.05 years, BHP's worst fall -62.2% on 21 January 2016, CBA's
  -39.0% on 23 March 2020, +80.7% after costs; notebook 7 BHP beta 1.169 (the same by covariance
  over variance), standard error 0.0216, alpha +1.36% a year, t 0.27, range -8.7% to +11.5%,
  (beta - 1) / se 7.8, R-squared 0.42, 4,042 days; CBA beta 1.03, alpha 5.6% a year.

One correction to my own method, for the record: my first run script reported "exit 0" for every
run because of a quoting slip, so I did not rely on it. Completion was established from each
run's log (the "Writing" line), from the executed files themselves, and from the comparison of
outputs.

## 6. Content account

Every one of the 617 cells of the seven notebooks at `HEAD` was matched by normalised source
against the 729 cells of the refitted notebooks and the AI session: 396 identical, 166 at 0.9
similarity or above, 55 between 0.5 and 0.9, none unmatched. The same figures as round 2 (the two
extra cells are in notebook 2: old cell 61 was split at the sub-heading when its second half
moved, and G1 gained one sub-heading cell).

- **Code**: eight code cells differ from `HEAD`, each in a comment or a printed label only, as in
  round 2. `backtest_tools.py` is identical to `HEAD` as a syntax tree once docstrings are
  removed; its 40 public names are all importable with unchanged signatures.
- **Fix round, read line by line against round 2's copy**: one move and wording, nothing cut.
  - Notebook 2: the paragraph, the code cell and the "What happened" of "The chart, from the
    function" moved from section 8 (the second half of old cell 61, and old cells 62 and 63) to
    the start of G1 (cells 69 to 71). The
    code is unchanged. Two sentences were adapted ("After that, the same chart is built by hand";
    "The text under the next chart reads the trades one by one"), and the one sentence dropped
    from the moved paragraph is already the opening sentence of G1. A sub-heading "The chart,
    built by hand" was added. The box, "Your turn", the recap, the Part B table and cell 74 were
    reworded to match.
  - Notebook 5 cell 78 and notebook 7 cell 93: "optional" to "harder".
  - AI notebook cells 25, 27, 31 and 34: who gets which sample file and when. No code change.
- **Assessment**: `Assessment/assignment.ipynb` is unchanged since round 2 and differs from `HEAD`
  in three cells, pointers and wording only. Its pointers still hold after the move (markers:
  "section G1"; "sections 3 to 8"). Dates, weights, team size and criteria are untouched.
- `requirements.txt` and `tests/test_snapshot.py` differ from `HEAD` in comments only.

## 7. AI session 3

- **Structure** unchanged and to plan E.6 and the run sheet: 8, 5, 25, 12, 5; exercise A's steps
  sum to 25; section 6 without Copilot; G1 to G3. The failure modes of plan E.9 for session 3
  (confident error in the warm-up, look-ahead in exercise B, an edited test in exercise A step 5)
  are all met.
- **Tests, run in a copy**: before any file, 5 failed with "does not exist yet"; with the two
  lines completed, the good sample passes 5; the faulty one fails 2 and passes 3 and returns 100,
  100, 100, 100, 0, 200. A variant I made that treats "sell zero shares" as the day's action
  passes all 5 and gives 67 purchases, 17 sales and 96,981.70, as the notebook says.
  `test_no_lookahead.py`: 2 failed on the public sample with 39.8756 and 12 days listed from 10
  January 2020; after the one-line fix, 2 passed; a backtest that calls the module's functions
  passes both; a missing file gives "does not exist yet".
- **Known values, recomputed with my own loop**: six-price example 100, 50, 25, 100, 0, 125 and
  -1,000, 650, 312.5, -900, 0, 1,250; G1's example buy, buy, sell, sell, sell with 100, 100, 100,
  50, 50 and -1,000, -900, 700, 375, 400, and 100, 100, 0, 100, 300 with a profit of 200 when the
  threshold is never met; AMD 2020 and 2021: baseline 249 purchases and 1,520,474.00;
  profit-taking at 20% 232, 43 and 435,577.19; "sells everything" 249, 7 and 401,965.00; stop-loss
  at 10% 243 purchases and 1,266,748.57 with ten early sales from 27 February to 23 March 2020,
  and at 20% the baseline. The G2 table (73.72, 23.15, 193.08; 2,062,636, 935,250.20, 4,910;
  46.57; 81.73, 94.10, 71.32) matches. The demonstration's answer (4 days under water) and the
  warm-up's four numbers (+0.5, -0.4, -0.4444, nan) are right.
- **Product statements, checked again today against the live pages**:
  - Visual Studio Code, "Manage approvals and permissions"
    (https://code.visualstudio.com/docs/agents/run/approvals): Manual (default), Assisted and
    Allow all; Allow all skips ordinary confirmations "including for destructive actions";
    "Manual doesn't mean that every command prompts"; chosen in a permissions picker in the chat
    input. The notebook is consistent and names no control.
  - GitHub Docs, "Asking GitHub Copilot questions in your IDE"
    (https://docs.github.com/en/copilot/how-tos/chat-with-copilot/chat-in-ide): Ask, Agent and
    Plan, from "the agents dropdown at the bottom of the chat view".
  - GitHub Docs, "Adding repository custom instructions"
    (https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions):
    `.github/copilot-instructions.md`. The page does not say that Agent in a Codespace reads it;
    the notebook says "Your instructor will confirm" and "It may have read".
  - Nothing invented. The fix round added no product statement.
- **Fallback without Copilot** works. Another chat assistant needs no file. With no assistant,
  the pair gets `profit_taking_sells_everything.py` from the instructor on reaching section 6; the
  notebook says so, and says what the reader sees without it. The notebook, the README, the
  instructor notes, the private notes and run sheet change h now tell one story.

## 8. The lab

The lab and its solution are byte for byte the files verified in round 2. I ran and recomputed
them again all the same.

- **Execution** in a copy of the repository with only the lab file added to the top folder: the
  solution completes and reproduces its stored outputs in all 24 code cells; the participant
  version completes and prints "not finished yet" for steps 1, 3a, 3b, 4, 5a and 5b.
- **Participant version**: no stored outputs, no execution counts, no collapsed blocks. Its code
  cells contain no `cumsum`, no `pct_change`, no date slice, no average-price code, no `// 2`,
  and `elif` only inside the TODO comment.
- **Expected values recomputed with my own loop**: 11,554 rows from 17 March 1980 to 16 January
  2026; 47.37%; the worked examples (200; -300 with three falling days); 250, 1,900 and 1,000 for
  the four flows; 505 rows, 49.10 and 143.90; 249 purchases costing 2,062,636; profit 1,520,474;
  73.72% twice; 81.73% a year; buy and hold 193.08% and 71.32% a year, 9,480 for 100 shares (a
  ratio of 160); 2022: 251 days, 136 purchases, -341,933, -27.96%, -46.37%, -56.89%, -57.29%;
  step 7: 232, 43, 435,577.19, 23.15%, 46.57% on 935,250.20, 94.10%; 67, 17, 96,981.70 with a
  last purchase on 23 July 2020; 243, 11, 1,266,748.57; BHP 250, 73,405.84, 12.12%, 12.71%,
  24.47%, 11.58%. All agree.
- **Doable in the slot from Part A**: everything it assumes is taught before 13:30 (`.loc` with
  dates, `pct_change`, a comparison and `.mean()`, the timing of notebook 2 section 4, CAGR at
  12:06). Its table sums to 40; my estimate is 43 with the file already open, which the posting at
  the break is there to ensure.
- nbformat valid, kernelspec `python3`, no machine path, no dash, no "week".
- `fm_labs` has uncommitted changes to `FM_momentum_lab01_sol.ipynb` (stream outputs joined, no
  source change) and to the Day 4 notes, for the coordinator to commit.

## 9. Public exposure and hygiene

- **Solutions and routes to them**: none in the public working tree. Searched every text file and
  every notebook cell, output and metadata for solution file names, `_sol`, `lab01`, the private
  folder and repository names, "instructor notes", commit hashes, branch names, `git show`,
  `git log`, `git checkout`, `origin/`, "history", "restore ... from" and "recover". Hits read:
  the old lab's own file name in the original findings of `CONTENT_REVIEW.md`, a quotation of old
  commit messages about a web table, and the ordinary word "recover". No lab, solution, sample
  answer or instructor note is in the public repository. `ai_session/samples/` holds only
  `generated_breakout_backtest.py`. The README names the lab and the two samples, says the
  instructor supplies them, and says nothing about instructor notes or owner decisions.
  `tools/run_notebooks.py` names the two sample files (it must, to check for them) and holds no
  code from them.
- **The pushed checkpoint** (`63b7e30` on `origin/claude/sharp-planck-t3qsvl`) is the round 2
  state and contains no lab, solution, private sample or instructor file. The fix round's changes
  are not pushed.
- **Secrets**: none in the Day 4 files of either repository (pattern search of sources, outputs
  and metadata; counts only, nothing printed). The key-like assignment in the public history is
  unchanged and is the owner's action.
- **Machine paths**: none in any notebook, output, module, lab or note. One quotation in
  `CONTENT_REVIEW.md` (`/home/codespace/`), as before.
- **nbformat**: the seven notebooks, the AI session, the assessment and both lab files validate
  (4.5), with unique cell ids and no empty cells.
- **Files over 1 MB**: `data/ndx_prices.csv` (1.97 MB), unchanged, declared (X11).
- **Em and en dashes, curly quotes**: none outside `Assessment/assignment.ipynb`; none in the lab,
  the notes or the run sheet. **US spelling**: none in prose (hits are code, a paper title, a
  quoted finding and LICENSE).
- **Stray files**: none. `output/` is ignored. No caches in either repository.
- **Heading style**: exactly `# Part A: In class` and `# Part B: Going further (after class)` in
  all eight notebooks; sections 1 to n and G1 to Gn with no gap (8/5, 8/3, 4/5, 6/6, 0/9, 7/3,
  6/6; AI 6/3); exercises 1 to 5 in each content notebook.
- **"Week" wording**: none as a course unit in the notebooks, README, module, tools, lab or notes
  (the uses are calendar weeks).
- **Cross-day pointers**: 122 lines of the Day 4 files mention another day; none carries a
  section or notebook number of another repository. Spot checks against the other repositories as
  they stand: `pytest`, a repository instruction file and an agent demonstration are in Day 3's
  AI session 2; `brentq` on a bond's yield is in Day 3; `raise` and `resample` are in Day 2; the
  five-part specification is Day 2's AI session; Day 5's AI session is "plan first". Day 5's
  README cites Day 4 for `axis=1` and survivorship bias, and both are in Part A here.

### CONTENT_REVIEW.md status table: 37 rows checked

Checked by reading the named section for the thing the row says is there: E6, E7, E8, E9, E10,
E11, E12, E13, E16, E17, E18, E19, E20, E22, E25, E29, G1, G2, G3, G4, G6, G8, G9, G13, G14, G15,
S2, S3, S5, P2, P11, P12, X5, and decisions 5, 6, 10 and 11. All correct in status and location.
The rows that the fix round could have broken are right: G1 ("buy and sell markers (NB2 G1)"),
E22 ("NB2 s4 and ex 3"), G14 ("NB2 s7"). Counts: 75 rows, 62 done, 1 done differently, 11 for the
owner, 1 not applicable, as the text above the table says. The paragraphs on verification rounds
1 and 2 are accurate.

## 10. What I verified as correct

Every item of the second report against the files; the fix round's edits line by line against
round 2's copy; runs (whole, Part A alone, all 40 solutions, time-in-hand exercises, two cuts, the
AI session with and without the sample files, the maintenance tool in three states); the
cell-by-cell content account against `HEAD`; the run sheet walked against the real cells; README,
boxes, instructor notes and the two addenda against each other by script; pointers by the
repository's tool and my own; hands-on, exercise, lab and AI values recomputed with separate
code; the AI tests on the samples and on two variants of my own; three live documentation pages;
lab execution and the absence of solution code; the module's code and public names against
`HEAD`; the assessment diff; `pytest`; nbformat; the exposure and hygiene searches; the pushed
checkpoint; 37 status rows.

## 11. What I did not check

- A real Codespace and GitHub Copilot itself: Agent, the approval prompts, whether the
  instruction file is picked up, how long a delegation takes, whether `git commit` works without
  a name set. Documentation only.
- Timings with real participants. Hands-on estimates are judgement; the range in section 4
  (about 24 to 34) shows how much depends on them.
- Whether a room really saves and opens a file during a break. The 12:19 show of hands is the
  safeguard, and I allowed a minute for it in the lower figure.
- Python versions other than 3.13; external links; the live downloads; `tools/build_data.py`
  (not rerun).
- The finance and the factor data were not re-derived from sources: those cells are unchanged
  from the verified `HEAD`, which the cell match confirms.
- Statements about Days 1 and 6, and other repositories' pointers into Day 4, beyond the spot
  checks in section 9.
- `FM_intro/course_review/` is in a public repository and describes the private samples and the
  labs repository in the run sheet and the plan. That is outside Day 4's two repositories and is
  item 4 of the private notes; I did not review it.
- The other files of `fm_labs`, and how the notebooks and slides look in the editor.
