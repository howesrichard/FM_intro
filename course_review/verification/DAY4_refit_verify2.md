# Day 4 refit (FM_momentum, Day 4 Lab 1, `fm_labs/instructor/Day4_*`): independent verification 2

Verifier: independent, wrote none of the material. Date: 24 December 2026. This is the confirming
check after the fix round that followed `DAY4_refit_verify1.md`.

Nothing in `/home/user/FM_momentum`, `/home/user/fm_labs` or `/home/user/FM_intro` was edited,
staged or committed. Checksums of all 47 Day 4 files were taken at the start and at the end of the
review and are identical. All work was done on copies in
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/day4_refit_r2/` with a fresh venv built from
the copy's `requirements.txt` (Python 3.13.18, numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2,
scipy 1.18.1, pytest 9.2.0, nbconvert 7.18.0, ipykernel 7.4.0, yfinance 1.9.0).

"Cell n" is the position in the refitted notebook (first cell is 0). "H n" is a cell at `HEAD`.
S1 to S3 and M1 to M11 are the first report's items. New items are N1 to N7.

## 1. Verdict

- **Safe to commit. No Blocker.** Everything runs, no verified content was lost or made wrong,
  Part A of every notebook runs alone, and the public repository no longer holds anything that
  answers the lab.
- **All three Should-fix items and M1 to M6, M8, M9 and M11 of the first report are fixed**, each
  confirmed by running or reading the result (section 2). The fix round introduced no regression
  in any notebook, the lab or the tests.
- **One Should-fix item remains, and it is about a number, not about content (N1).** The
  documents say that about 25 minutes of real slack are left. Counted on the same conservative
  basis as the first report, with the two hand-outs charged for the time they take, I get about
  20 (19.7): the requirement is met only on rounding, and the tightest block is the second, not
  the first. The remedy needs no notebook edit: post the lab file at the 10:30 break. That gives
  about 23 to 24.
- Six Minor items, all small wording or housekeeping left over from the fix round (N2 to N7).
- For the coordinator: the working tree under review is already on the public remote. Commit
  `63b7e30` ("WIP checkpoint") is on `origin/claude/sharp-planck-t3qsvl`, one ahead of the local
  `HEAD`, and its 39 files are byte for byte the working tree I verified. It does not contain the
  two private sample files or any lab file.

### Counts

| Severity | Total | Attributable to builders or fixers | Run sheet, plan, cross-day or pre-existing |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Should fix | 1 (N1) | 0 | 1 |
| Minor | 6 (N2 to N7) | 6 | 0 |

Carried forward unchanged, not counted again: M7 (owner questions in public files), M10 (the
Copilot extension in the devcontainer, to confirm), and the key-like string in the public history
(owner action, private notes item 1).

Builder-attributable defects by group (run sheet section 7), this round:

| Group | Blocker | Should fix | Minor |
|---|---|---|---|
| A: notebooks 1 and 2 | 0 | 0 | 0 |
| B: notebooks 3, 4 and 5 | 0 | 0 | 1 (N4, notebook 5) |
| C: notebook 7 | 0 | 0 | 1 (N4, notebook 7; counted once with B) |
| D: notebook 6, `ai_session/`, `.github/` | 0 | 0 | 1 (N5) |
| Labs | 0 | 0 | 0 |
| Assembler (README, instructor notes, CONTENT_REVIEW, tools) | 0 | 0 | 4 (N2, N3, N6, N7) |

## 2. The first report's items: status and evidence

| ID | Status | Evidence |
|---|---|---|
| S1 public samples answer lab step 3b | **Fixed** | `ai_session/samples/` in the public tree holds only `generated_breakout_backtest.py`. The two `profit_taking_*.py` files are in `fm_labs/FM_momentum_ai_session3_samples/`, byte for byte the files of round 1 (`cmp`). Neither is in the pushed checkpoint commit or anywhere in the public history (`git log --all -- ai_session`). A search of the public tree for the baseline loop (`shares_held`, `cost_of_holding`, `trading_algorithm`, `check_baseline`, a `def` of either rule) finds only the one-line fix quoted in the AI notebook's answers. The AI notebook runs without the files (exit 0): section 6 then reports "ai_session/samples/profit_taking_sells_everything.py does not exist yet" five times, as its text says, and G2 prints "Nothing to compare yet". With the files in place a fresh run reproduces the stored outputs exactly, apart from the folder name and `pytest` timings |
| S2 slack 9 minutes | **Fixed in substance; see N1** | All five recommended changes are in the notebooks, README, boxes, instructor notes and run sheet addendum. On the first report's own accounting the slack is 25.2. With the hand-outs charged, 19.7 |
| S3 first cut raises `NameError` | **Fixed** | Cut 1 now says to run the covariance cell without comment, and says why. Nothing is skipped, so nothing can fail. I also executed Part A with cut 3 (notebook 6 without cells 49 to 54) and cut 4 (notebook 7 without cells 24 to 32): both exit 0. Cuts 2 and 5 skip no code that defines a name |
| M1 recap of notebook 7 states Part B results | **Fixed** | Cell 53: the two bullets hold Part A only, and a last bullet says what Part B adds |
| M2 rule 3 without "except the last" | **Fixed** | AI notebook cells 11 and 30 now read "The sale test comes first, on every day except the last", as the lab's step 6 does |
| M3 lab steps 6 and 7; two function names | **Fixed (second option)** | Steps 6 and 7 stay, and the run sheet addendum records that. `stop_loss_strategy` is the one name in the lab, its solution (cells 41, 43, 50) and AI session G1. The solution runs |
| M4 second copy of the data | **Fixed** | Lab and solution read `data/amd_prices.csv`. The folder `FM_momentum_lab01_data` is gone from `fm_labs`. README, help tables and notes updated |
| M5 `check_in_class_path.py` not in the tests | **Recorded** | CONTENT_REVIEW says it is run by hand and why. I ran it: 16 runs "ok", exit 0 |
| M6 residue naming old files | **Mostly fixed; see N3** | "deleted", "used to hold", "has since been removed" are gone from CONTENT_REVIEW line 334, `data/README.md` and `tools/build_data.py`. Line 149 says "a separate labs repository". Line 433 still names `FM_labs` |
| M7 owner questions in public files | Unchanged, pre-existing | Owner; assessment not to be improved (ruling h) |
| M8 plan not pointing to the amended sheet | **Fixed** | `DELIVERY_PLAN.md` B.3 and E.6 each carry an "Amended by" line |
| M9 "optional, harder" | **Fixed in the headings; see N4** | Five headings and one code comment now say "(harder)" |
| M10 devcontainer lacks Copilot | Unchanged, to confirm | Listed in the notes under "To confirm" |
| M11 Day 6 cites the line fitted by hand | **Resolved** | The covariance cell stays in class and the cut list says never to skip it |

## 3. New problems

| ID | Severity | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|---|
| N1 | Should fix | `Day4_INSTRUCTOR_NOTES.md` lines 10 to 12; run sheet addendum "Real slack"; README row 12:19 | "About 25 minutes are left (5, 8, 6 and 6 by block). The tightest block is the first." That figure follows the first report's table, which moved the lab hand-out into the time in hand at 12:19 and charged it nothing. Saving a file into a Codespace and opening it takes a room about 3 minutes wherever it is put. The fix round added a second hand-out (two sample files at 15:35), about 1 minute. With both charged, and exercise 1 of notebook 2 at 8.5 minutes, the four blocks need 340.3 of 360: real slack 19.7 (5.0, 3.0, 6.8, 4.9). Block 2 is the tightest. Section 4 has the table | Section 4.3. No notebook changes: post the lab file at the 10:30 break; have only pairs without an agent save the samples in class. Then about 23.7 (5.0, 6.0, 6.8, 5.9). Correct the sentence in the notes and the addendum either way | Run sheet and the first report's arithmetic. Not the builders |
| N2 | Minor | `CONTENT_REVIEW.md` line 127 | "All 39 code blocks in collapsed solutions (34 for the exercises, 5 for the hands-on steps)". There are now 40: the solution of notebook 7 exercise 1 was split into an in-class block and an after-class block. All 40 run (section 5) | "40 (35 for the exercises, 5 for the hands-on steps)" | Assembler, fix round |
| N3 | Minor | `CONTENT_REVIEW.md` line 433 | "has it been superseded by one in `FM_labs` (not reviewed)?" still names the private repository. Line 149 was changed, this one was missed. It names no file, commit or branch | "one in a separate labs repository" | Assembler, residue of M6 |
| N4 | Minor | Notebook 5 cell 78; notebook 7 cell 93 | "The first four are core; the fifth is optional" (notebook 5) and "Exercises 2 to 4 are the core; the fifth is optional" (notebook 7), under headings that now say "Exercise 5 (harder)". Everything after class is optional | "the fifth is harder" in both | Groups B and C, residue of M9 |
| N5 | Minor | `tools/run_notebooks.py`; AI notebook cells 25 and 34 | The tool re-executes the AI notebook in place. In the public repository the two sample files are absent, so a re-run replaces the stored outputs of cells 26 and 35 with the "does not exist yet" and "Nothing to compare yet" versions. The sentences "(The report saved below is from a run with the file in place.)" and "(The table saved below was made with the course team's version.)" are then false. I confirmed both outcomes by running with and without the files. The tool's docstring mentions the files but does not stop or warn; the instruction to put them in first is only in the private notes | In `run_notebooks.py`, print a warning and skip the AI notebook when either sample is missing | Group D and assembler, fix round |
| N6 | Minor | `Day4_INSTRUCTOR_NOTES.md`, "Git" paragraph and the AI minute-by-minute table | "`git add -A` also takes in the lab, if it is saved in the repository". Since the fix round it also takes in the two sample files, saved in `ai_session/samples/` at 15:35, before step 3's commit, and those are the files that answer lab step 3b. The minute-by-minute table has no line for handing them out | Add "and the two sample files" to the Git paragraph, and "hand out the two sample files" to the row "0 to 8" (or to the pairs who reach section 6: see N1) | Assembler, fix round |
| N7 | Minor | Run sheet (`FM_intro/course_review/run_sheets/Day4_run_sheet.md`) sections 2 to 6 | Kept as written by design, with the addendum winning. The section 6 headings still give the old clock and minutes (for example "Notebook 2 ... 54 minutes", "Notebook 7 (14:32 to 14:52 ...)"), and section 4 still lists the cut that fails. A reader who stops before section 8 gets the superseded day | One line at the top of sections 2, 4 and 6: "superseded in part by section 8" | Assembler (allocation file), fix round |

Not counted: the dashes and "15 Feb 2026" in `Assessment/assignment.ipynb` (ruling h);
`output/build_report.json` on disk holds a machine path but is ignored by `.gitignore` and is not
in the pushed commit.

## 4. Timing

### 4.1 Method and pace

As in the first report and the second Day 3 verification: walk-through 0.8 minute a code cell,
plus 0.5 for a cell of 20 lines or more, 0.5 for a deliberate error, 1.5 for each "Predict the
output", 1 minute per 350 words (collapsed solutions not counted); lecture 0.4 a cell, 1 minute
per 250 words, 1 a prediction; 1.5 to open a notebook and run its setup, 0.5 to reopen one.
Hands-on steps are estimated one by one for three quarters of the room, a minute or so over the
sheet where the Day 3 pilot found that.

I recounted every Part A slot from the cells as they now stand. For the two slots the fix round
changed I use my count. For unchanged slots my count was equal to or below the first report's
(by up to 2.6 minutes, notebook 2 sections 1 to 4, where I find 9 code cells and not 12), and I
kept the higher figure so that the result is conservative. On my own counts throughout, the day
has about 6 minutes more than shown here.

### 4.2 Slot by slot

| Clock | Slot | Sheet | Mine |
|---|---|---|---|
| 09:15 | Notebook 1, sections 1 and 2 (7 code cells, 820 words) | 10 | 10.2 |
| 09:25 | Notebook 1, exercise 1 | 5 | 6 |
| 09:30 | Notebook 1, sections 3 to 5 (12 cells, 1,245 words, 1 prediction) | 16 | 14.7 |
| 09:46 | Notebook 1, exercise 2 | 5 | 6 |
| 09:51 | Notebook 1, sections 6 to 8 (7 cells, 1,070 words) | 9 | 8.7 |
| 10:00 | Notebook 2, sections 1 to 4, walk-through | 19 | 18.9 |
| | Two hands-on steps | 5 | 5.5 |
| | **Block 1 (75)** | **69** | **70.0** |
| 10:45 | Notebook 2, sections 5 to 8 (13 cells, 1,850 words, 1 prediction) | 17 | 17.7 |
| 11:02 | Notebook 2, exercise 1 (four quantities, about 8 lines) | 8 | 8.5 |
| 11:10 | Notebook 3, lecture | 18 | 19.2 |
| 11:28 | Notebook 3, exercise 1, show of hands | 2 | 2 |
| 11:30 | Notebook 4, sections 1 to 3, walk-through (15 cells, 1,350 words) | 17 | 18.5 |
| | Hands-on: the short | 4 | 4.5 |
| 11:51 | Notebook 4, sections 4 to 6 (5 cells, 1,230 words, 1 prediction): **changed** | 9 | 9.0 |
| 12:00 | Notebook 5, two results | 6 | 6 |
| 12:06 | Notebook 6, example and sections 1 and 2 | 10 | 10.6 |
| | Hands-on: CAGR | 3 | 3 |
| 12:19 | Lab file handed out, saved, opened | in the buffer | 3 |
| | **Block 2 (105)** | **94** | **102.0** |
| 13:30 | Lab 1, steps 0 to 5 (file already open) | 40 | 43 |
| 14:10 | Notebook 6, sections 3 to 7, walk-through (12 cells, 1,950 words, 2 predictions) | 19 | 19.2 |
| | Hands-on: BHP's worst fall | 3 | 3.5 |
| 14:32 | Notebook 7, sections 1 to 3 (7 cells, 1,885 words): **changed** | 13 | 12.5 |
| 14:45 | Notebook 7, exercise 1 (two printed lines): **changed** | 5 | 5 |
| | **Block 3 (90)** | **80** | **83.2** |
| 15:15 | Notebook 7, sections 4 to 6 | 20 | 19.1 |
| 15:35 | AI session 3 | 55 | 58 |
| | Two sample files handed out and saved | none | 1 |
| 16:30 | Assessment briefing | 7 | 7 |
| | **Block 4 (90)** | **82** | **85.1** |
| | **Four blocks (360)** | **325** | **340.3** |

- **Real slack: 19.7 minutes** (5.0, 3.0, 6.8 and 4.9 by block). On the first report's accounting
  (hand-outs free, exercise 1 at 7) the same cells give 25.2 (5.0, 7.5, 6.8, 5.9), which is the
  "about 25" in the notes and the addendum. Both are honest readings of the same day; the
  difference is whether saving a file counts as time. It does.
- **The sheet's walk-through and lecture minutes still agree with the content**: the largest
  difference in 13 slots is 1.5 (notebook 4, sections 1 to 3). The two changed slots agree to
  within half a minute (9 against 9.0; 13 against 12.5).
- **Block 2 is the tightest**, with 3.0, not Block 1. If it runs over, the hand-out slips to
  13:30 and Block 3 absorbs it (6.8).
- **No passive stretch over about 30 minutes.** Typing or deciding falls at 09:25, about 09:37
  (prediction), 09:46, about 10:04 (prediction), 10:13, 10:21, about 10:52 (prediction), 11:02,
  two predictions in the lecture and a show of hands at 11:28, about 11:44, about 11:53
  (prediction), about 12:13, the lab, about 14:15 (prediction), 14:21, about 14:25 (prediction),
  14:45, about 15:16 and 15:26 (predictions), 15:43. Longest with nothing typed: 11:10 to about
  11:44, 34 minutes, with two predictions and a show of hands inside it. Longest with nothing
  typed or decided: about 20 minutes (11:53 to 12:13; 14:25 to 14:45).
- **No overloaded slot.** The densest is notebook 4, sections 1 to 3: 15 code cells in 17 minutes.
- **All five outcomes are still delivered and practised in class.** Outcome 1 lost exercise 3
  (`lag=2`), whose result the instructor gives in one sentence and which cell 64 states; exercise
  1 and the two hands-on steps remain. Outcome 4 keeps exercise 1 of notebook 7 (two quantities)
  and two predictions.
- **The documents agree.** README run sheet (29 rows with breaks), the instructor notes' run
  sheet and the run sheet with its addendum applied have the same clock times and minutes
  (compared by script). The clock is continuous from 09:00 to 17:00. The eight boxes give 45, 49,
  20, 30, 6, 35, 38 and 55, each equal to the sum of its rows and to the README contents table
  (278). Totals 37 + 30 + 155 + 38 + 40 + 55 + 35 = 390. Block sums 75, 105, 90, 90. After-class
  minutes agree between each box, each Part B heading and the README (notebook 2 now 45).

### 4.3 Recommendation (slack is at the limit)

No cell needs to move. Two changes to how files are distributed, and one optional move.

| # | Change | Where | Minutes gained | Block |
|---|---|---|---|---|
| a | Post the lab file at the 10:30 break and ask for it to be saved and opened before 13:30 (the lab holds no solutions, and rule 3b is still written in class). 12:19 stays "time in hand" | README "The lab" ("at the morning break"); notes "Before the day" and rows 10:24 and 12:19; addendum change c | 3 | 2 |
| b | At 15:35 make the two sample files available, and have only pairs who reach section 6 (no agent) save them in class. Everyone else saves `profit_taking_good.py` after class for G2 | Notes "Before the day" and AI table; AI notebook cell 25 ("your instructor gives it to you when you reach this section") | 1 | 4 |
| c (optional, not executed by me) | Notebook 2, "The chart, from the function": the second half of cell 61 and cells 62 and 63 go to the start of G1, where the same chart is built by hand. Section 8's table already sends `bt.plot_trades` to G1 | Notebook 2; box 17 becomes 16 | 1.2 | 2 |

**Resulting real slack:** with a and b, 23.7 (5.0, 6.0, 6.8, 5.9); with c as well, 24.9. Totals
on the sheet do not change for a and b (B stays 35). Whatever is chosen, the sentence in the
notes should give the figure that matches it and name Block 2 as the tightest.

## 5. Runs

- **Whole notebooks**, fresh kernel, packaged matplotlib settings, no `--allow-errors`: the seven
  notebooks and the AI session exit 0.
- **Copies cut at the Part B heading** (cells 75, 69, 40, 56, 7, 57, 54 and 29): all eight exit 0,
  and every Part A output equals the same cell's output in the whole run (the AI session differs
  only in the folder name and `pytest` timings).
- **Stored against fresh outputs**: identical for all seven notebooks, text, tables and images,
  in all 256 code cells. Execution counts run 1 to n. Kernelspec `python3`. The only stored
  errors are the two cells tagged `raises-exception` (notebook 1 cell 83, notebook 2 cell 74,
  both in Part B).
- **Regression checks for the moves**: notebook 4 no longer defines `window` in Part A, and no
  Part A cell, hands-on step or time-in-hand exercise uses it (Part A alone runs; exercise 3 runs
  straight after Part A alone). G1 to G4 of notebook 4 do not use it before G5 defines it (the
  whole notebook runs). Notebook 7's scatter cell in G1 finds `pair`, `alpha_by_hand` and
  `beta_by_hand` from Part A. Notebook 2's exercise 3 in Part B finds `signal` and `result`.
- **Collapsed solutions**: all 40 code blocks in the seven notebooks executed in place in the
  whole notebooks, and the 10 that belong to Part A again in the cut copies, with no error. The
  two blocks of notebook 7 exercise 1 run in order and print 1.17 (0.022), +1.4% (0.27), then
  4042, 7.8, -8.7% to +11.5% and 0.42.
- **Time-in-hand exercises**: notebook 4 exercise 3 and notebook 6 exercises 2, 4 and 5 run
  straight after Part A alone.
- **Repository checks**: `python3 -m pytest` 55 passed (55 at `HEAD`); `pyflakes` clean on the
  module, tests, tools, samples and the two private samples; `tools/check_in_class_path.py` 16
  runs "ok"; `tools/check_pointers.py` 651 pointers, 0 to look at (the tool is byte for byte the
  one whose fault detection the first report tested). My own script checked 495 pointers of the
  forms "notebook N, section M", "notebook N, exercise M", "NBn sM" and bare "section M" in the
  notebooks, README, module, tests, tools, AI files, lab and instructor notes against the real
  headings: all resolve (three reported hits were read and are not faults).
- **Hands-on and exercise values recomputed without `backtest_tools`**: 48.3% and 1,955 days;
  positions 0, 0, 0, 1, 1, 1 on 8 to 15 January 2020; +119.2%, +3,987.6% and +50.9% for lags 1,
  0 and 2; BHP under the rule -6.5% against +213.8%, 197 trades, 39.5% of days; CAGR 5.0% against
  7.4% by division over 16.05 years; BHP's worst fall -62.2% on 21 January 2016, CBA's -39.0% on
  23 March 2020; BHP beta 1.169, standard error 0.0216, alpha +1.36% a year, t 0.27, range -8.7%
  to +11.5%, (beta - 1) / se 7.8, R-squared 0.42; CBA beta 1.03 and alpha 0.0002 a day, 5.6% a
  year; notebook 1 exercises 254 rows and +42.8%, 63 empty rows and +9.7%. The short-leg step of
  notebook 4 (-$898,383, +$1,761,951, +$863,568) was read from its executed solution; its cells
  are unchanged since the first report recomputed them.

## 6. Content account

Every one of the 617 cells of the seven notebooks at `HEAD` was matched by normalised source
against the 727 cells of the refitted notebooks and the AI session: 396 identical, 166 at 0.9
similarity or above, 55 between 0.5 and 0.9, none unmatched.

- **Code**: of the 221 cells that are not identical, 213 are text cells. Eight code cells differ,
  each in a comment or a printed label only ("week" to "Day"; a section number; "# Exercise 5: write your code
  here"). The code of `backtest_tools.py` is identical to `HEAD` once docstrings and comments are
  removed (compared as syntax trees); its 34 public names are importable with unchanged
  signatures.
- **Fix round, read line by line against round 1's copy** (cell-level diff of all seven
  notebooks, the AI notebook, the lab and its solution): four moves and one split, nothing cut.
  - Notebook 2: exercise 3, its empty cell and its solution moved from cells 68 to 70 to cells 82
    to 84, word for word. Cell 64 and the box reworded.
  - Notebook 4: the call, the sentence before the asserts, the seven asserts and "What happened"
    moved from section 5 to the start of G5 (cells 80 to 83), word for word. The old G5 text is
    kept under a new sub-heading. One sentence added to cell 52 and one to cell 54.
  - Notebook 7: the scatter cell and both paragraphs about it moved to G1 (cells 55 to 57), word
    for word. One pointer sentence added to cell 12.
  - Notebook 7, exercise 1: the solution's code is split into two blocks with every line kept,
    and every sentence of the old explanation is in one of the two halves.
  - Notebook 7 recap: two bullets shortened and their Part B content moved to a new last bullet.
- **Assessment**: `Assessment/assignment.ipynb` differs from `HEAD` in three cells, pointers and
  wording only (Day for week; the owner box; "Before you start" with sections; the AI paragraph).
  Each section it names exists and holds what it says. Dates, weights, team size and criteria are
  untouched. No change since round 1.
- **Pointers into the moved material are right**: notebook 5 "Before you start" ("section G5 for
  the function call"), notebook 7 ("sections 2, 3, 5 and G5"), notebook 5 exercise 1 ("Notebook
  4, section G5"), CONTENT_REVIEW "Moved after class".

## 7. AI session 3

- **Structure** unchanged from round 1 and still to plan E.6 and the run sheet: 8, 5, 25, 12, 5;
  exercise A's steps sum to 25; section 6 without Copilot; G1 to G3.
- **Tests, run again on the moved samples** in a copy with the two files put back: before any
  file, 5 failed with "does not exist yet"; with the two lines completed, the good sample passes
  5, the faulty one fails 2 and passes 3 and returns 100, 100, 100, 100, 0, 200. A version I made
  that treats "sell zero shares" as the day's action passes all 5 and gives 67 purchases, 17
  sales and 96,981.70, as the notebook says. `test_no_lookahead.py`: 2 failed on the sample with
  39.8756; after the one-line fix, 2 passed; a backtest that calls the module's functions passes
  both. The G1 solution's test file passes (run from the top folder and from `ai_session/`) on a
  stop-loss function made from the good sample as the solution describes.
- **Known values, recomputed with my own loop** (no course code, no samples): six-price example
  100, 50, 25, 100, 0, 125 and -1,000, 650, 312.5, -900, 0, 1,250; G1's example buy, buy, sell,
  sell, sell with 100, 100, 100, 50, 50 and -1,000, -900, 700, 375, 400; AMD 2020 and 2021:
  baseline 249 purchases and 1,520,474.00; profit-taking at 20% 232, 43 and 435,577.19; "sells
  everything" 249 and 401,965.00; stop-loss at 10% 243 purchases and 1,266,748.57 with ten early
  sales from 27 February to 23 March 2020, and at 20% the baseline. The G2 table (73.72, 23.15,
  193.08; 2,062,636, 935,250.20, 4,910; 73.72, 46.57, 193.08; 81.73, 94.10, 71.32) matches. The
  demonstration's answers (4 days under water; -0.5, -0.4, -0.4444) are right.
- **Product statements, checked today against the live pages**:
  - Visual Studio Code, "Manage approvals and permissions"
    (https://code.visualstudio.com/docs/agents/run/approvals): Manual (default), Assisted and
    Allow all; Allow all skips ordinary confirmations "including for destructive actions";
    "Manual doesn't mean that every command prompts"; the level is chosen in a permissions picker
    in the chat input. The notebook's wording is consistent, and it names no control.
  - GitHub Docs, "Asking GitHub Copilot questions in your IDE"
    (https://docs.github.com/en/copilot/how-tos/chat-with-copilot/chat-in-ide): Ask, Agent and
    Plan, from "the agents dropdown at the bottom of the chat view".
  - GitHub Docs, "Adding repository custom instructions"
    (https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions):
    `.github/copilot-instructions.md`. The page does not say that Agent in a Codespace reads it;
    the notebook says "Your instructor will confirm" and "It may have read".
  - Nothing invented. The fix round added no product statement.
- **Fallback without Copilot** still works, now with a hand-out. The route with another chat
  assistant needs no file. The route with no assistant needs `profit_taking_sells_everything.py`
  from the instructor; the notebook says so and says what the reader sees without it.
- Failure modes of plan E.9 for this session are all still met.

## 8. The lab

- **Execution** in a copy of the repository with only the lab file added to the top folder (no
  data folder): the solution exits 0 and reproduces its stored outputs in all 24 code cells; the
  participant version exits 0 and prints "not finished yet" for steps 1, 3a, 3b, 4, 5a and 5b.
- **Participant version**: no stored outputs, no execution counts, no collapsed blocks. Its code
  cells contain no `cumsum`, no `pct_change`, no date slice, no average-price code, no `// 2`,
  and `elif` only inside the TODO comment. 147 code lines exist only in the solution.
- **Expected values recomputed with my own loop**: 47.37%; 11,554 rows; 505 rows, 49.10 and
  143.90; 249 purchases costing 2,062,636; profit 1,520,474; 73.72% twice; 81.73% a year; buy and
  hold 193.08% and 71.32% a year (9,480 for 100 shares); the worked examples (200; -300 with
  three falling days); 250, 1,900 and 1,000 for the four flows; 2022: 251 days, 136 purchases,
  -341,933, -27.96%, -46.37%, -56.89%, -57.29%; step 7: 232, 43, 435,577.19, 23.15%, 46.57% on
  935,250.20, 94.10%; 67, 17, 96,981.70 with a last purchase on 23 July 2020; 243, 11,
  1,266,748.57; deepest close below the average price -19.6% on 12 March 2020; BHP 250,
  73,405.84, 12.12%, 12.71%, 24.47%, 11.58%. All agree.
- **Doable in the slot from Part A**: unchanged from round 1. Everything it assumes is taught
  before 13:30 (`.loc` with dates, `pct_change`, a comparison and `.mean()`, CAGR at 12:06). Its
  table sums to 40; my estimate is 43 with the file already open.
- **M3 and M4** confirmed fixed (section 2). nbformat valid, kernelspec `python3`.
- `fm_labs` has uncommitted changes to `FM_momentum_lab01_sol.ipynb` (stream outputs merged; no
  source change) and to the instructor notes ("26" to "25") made after its last commit.

## 9. Public exposure and hygiene

- **Solutions and routes to them**: none in the public working tree or in the pushed checkpoint.
  Searched README, CONTENT_REVIEW, `data/README.md`, the module, tests, tools, `.github`, the AI
  files and every notebook cell and output for solution file names, `_sol`, the private folder
  name, commit hashes, branch names, `git show`, `git log`, `git checkout`, "recover" and
  "history". Hits read: a quotation of old commit messages about a web table (not about answers),
  yfinance's `history()`, and N3. No lab, solution, sample answer or instructor note is in the
  public repository; `Lab/` is gone. The README names the lab and the two hand-out samples, says
  the instructor distributes them, and says nothing about instructor notes or owner decisions.
- **Secrets**: none in the Day 4 files of either repository or in the pushed checkpoint (pattern
  search of sources, outputs and metadata; counts only). Pre-existing and unchanged: a key-like
  assignment is in six commits of the public history, reachable from `origin/main` and four other
  remote branches. Owner action, recorded in the private notes; value not printed.
- **Machine paths**: none in any notebook, output, module or lab. One quotation in CONTENT_REVIEW
  (`/home/codespace/`), as before.
- **nbformat**: the seven notebooks, the AI session, the assessment and both lab files validate
  (4.5), with unique cell ids and no empty cells.
- **Files over 1 MB**: `data/ndx_prices.csv` (1.97 MB), unchanged, declared (X11).
- **Em and en dashes, curly quotes**: none outside `Assessment/assignment.ipynb`. **US
  spelling**: none in prose (hits are code, a paper title and LICENSE).
- **Stray files**: none. `output/` is ignored. No caches in either repository.
- **Heading style**: exactly `# Part A: In class` and `# Part B: Going further (after class)` in
  all eight notebooks; sections 1 to n and G1 to Gn with no gap; exercises 1 to 5 in each.
- **"Week" wording**: none as a course unit (13 uses, all calendar weeks).
- **Cross-day pointers**: 125 mentions of other days in the Day 4 files; none carries a section
  or notebook number of another repository. The fix round changed none of them.

### CONTENT_REVIEW.md status table: 39 rows sampled

Correct in status and location: E1, E4, E5, E6, E7, E8, E9, E10, E11, E12, E13, E14, E16, E17,
E18, E19, E20, E21, E22, E28, E29, G2, G4, G6, G7, G8, G9, G12, G13, G14, G15, P10, P11, P12, S2,
S5, X3, X5, X7, and decisions 6 and 11. The rows that touch moved material are still right (E13
"NB4 G5", E22 "NB2 s4 and ex 3", S5 "the table in NB4 s5"). Counts: 75 rows, 62 done, 1 done
differently, 11 for the owner, 1 not applicable. The paragraph on verification round 1 is
accurate. One stale number: N2.

## 10. What I verified as correct

Every item of the first report against the files; runs (whole, Part A alone, all 40 solutions,
time-in-hand exercises, two cuts, the AI session with and without the hand-out files); the
fix round's edits line by line against round 1's copy; the cell-by-cell content account against
`HEAD`; the run sheet walked against the real cells; README, boxes, instructor notes and addendum
against each other by script; pointers by the repository's tool and my own; hands-on, exercise,
lab and AI values recomputed with separate code; the AI tests on the samples; three live
documentation pages; lab execution and the absence of solution code; the module's code and
public names against `HEAD`; the assessment diff; `pytest`; nbformat; the exposure and hygiene
searches; the pushed checkpoint against the working tree; 39 status rows.

## 11. What I did not check

- A real Codespace and GitHub Copilot itself: Agent, the approval prompts, whether the
  instruction file is picked up, how long a delegation takes, whether `git commit` works without
  a name set. Documentation only.
- Timings with real participants. Hands-on and hand-out estimates are judgement; the range in
  section 4 (about 20 to 26) shows how much depends on them.
- Recommendation c of section 4.3 was not executed.
- Python versions other than 3.13; external links; the live downloads; `tools/build_data.py`
  (not rerun).
- The finance and the factor data were not re-derived from sources: those cells are unchanged
  from the verified `HEAD`, which the cell match confirms.
- Statements about Days 1 and 6, and other repositories' pointers into Day 4. I read the
  mentions of Day 4 in the Day 5 and Day 6 working trees: all name the day and an idea, and the
  one the fix round could have broken (Day 6, "on Day 4 you fitted a straight line") still holds
  in class. Two of them (two-panel charts "from Day 4") point at material that is in Part B here;
  that is for those days' verifiers.
- `FM_intro/course_review/` is in a public repository and describes the private samples and the
  labs repository in the run sheet and the plan. That is outside Day 4's two repositories and is
  item 4 of the private notes; I did not review it.
- The other files of `fm_labs`, and how the notebooks and slides look in the editor.
