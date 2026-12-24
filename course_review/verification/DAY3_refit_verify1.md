# Day 3 refit (FM_yield_curve and the three yield curve labs): independent verification 1

Verifier: independent, wrote none of the material. Date: 24 December 2026.
Nothing in `/home/user/FM_yield_curve` or `/home/user/fm_labs` was edited, staged or committed.
All work was done on copies in `/tmp/claude-0/s/423323922360/scratchpad/work/verify/day3_refit/`
with a fresh venv (Python 3.13, ipykernel 7.4.0, numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2,
scipy 1.18.1, pytest 9.2.0, nbconvert 7.18.0), built from the copy's `requirements.txt`.

Notebook numbers below are the NEW ones (1 to 6) unless "old" is written.

## 1. Verdict

- Everything runs. No verified finance, maths, exercise or solution was lost or made wrong.
  Part A of every notebook runs alone. The three labs and their solutions run, and every expected
  value in them was reproduced from the mathematics without the course classes.
- One Blocker, and it is not the builders' work: the public repository tells readers that old lab
  solutions are in its git history, names the files and commits, and says how to recover them.
  The refit adds one new signpost to that text (INSTRUCTOR_NOTES.md).
- The day fits: my estimate is about 370 minutes of timetabled content against 390 contact
  minutes. The slack is in the wrong place: Block 2 (before lunch) has about 20 minutes spare and
  Block 3 (after lunch) overruns its content by about 13 minutes, which uses its whole buffer and
  3 minutes more.
- Safe to commit once the solution signposts are removed (problems B1 and S1). The other
  Should-fix items can follow in a fix round.

### Counts

| Severity | Total | Attributable to builders | Plan, cross-day or pre-existing |
|---|---|---|---|
| Blocker | 1 | 0 | 1 |
| Should fix | 8 | 3 | 5 |
| Minor | 13 | 9 | 4 |

Attributable to the builders' own work, by file group:

| Builder group | Blocker | Should fix | Minor |
|---|---|---|---|
| Notebook 1 | 0 | 0 | 1 (M1) |
| Notebooks 2 and 3 | 0 | 0 | 0 |
| Notebooks 4 and 5 | 0 | 0 | 2 (M2, M8) |
| Notebook 6, AI session, README, INSTRUCTOR_NOTES, status table | 0 | 2 (S1, S8) | 5 (M3, M4, M5, M6, M12) |
| Labs | 0 | 1 (S7) | 1 (M11) |

## 2. Problems

### Blocker

| ID | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|
| B1 | `CONTENT_REVIEW.md` line 503 (findings), line 513 (Decision 7), line 152 (status); and the public git history | Line 503 lists `0l_lab_corp_bond_SOLUTION.ipynb`, `2l_lab_yield_curve_hedge_SOLUTION.ipynb`, `FM_yield_curve_lab02_SOLUTION.ipynb`, `FM_yield_curve_lab03_sol.ipynb` and `tutorial/yield_curve_tutorial_answers.ipynb` with the commits that added or removed them, and ends "Anyone who can clone the repository can recover them with `git show`". I confirmed the files are reachable (`git log --all --diff-filter=A`: commits `57e6c76`, `a1ea6f2`, `35cbfd1`, `5561d52`, `fcffa50`). They are solutions to the same three labs: the old files define `CorporateBond`, a forward bank bill class with its own `bootstrap`, and `YieldCurveWithHedge.calculate_hedge`. This text is already at `HEAD` and `HEAD` is already on `origin` | Before the next push: delete the file names, commit hashes and the `git show` sentence from line 503, and shorten Decision 7 and line 152 to "history: owner decision, recorded privately". Move the detail to the private `fm_labs` repository. The underlying exposure (the history itself, and `origin/2025`) needs the owner: either accept it because the labs are in-class practice and not assessed, or purge the history | Pre-existing. Not the builders' work |

### Should fix

| ID | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|
| S1 | `INSTRUCTOR_NOTES.md`, "Owner to confirm", third bullet (new file) | "Lab solutions in this repository's git history, and the old `2025` branch: decisions 7 and 8 in CONTENT_REVIEW.md". The file's first paragraph says participants can read it. It is a new public signpost to B1 | Delete the bullet; keep the item in the private repository | Group: notebook 6, AI, README, status table |
| S2 | Notebook 2 cell 0 (title cell) and cell 1; notebook 3 cells 12 and 17 | "On Day 2 you copied one class as a recipe (`ReportPDF`) ... You were asked to copy the block and use it without knowing how it worked." Plan B.1 gives Day 2 notebook 6 ten minutes of lecture and an instructor demonstration (14:31) and lists "the step-by-step building of the PDF" as sacrificed. Participants will not have copied the class. It is the opening hook of the day's most important notebook | Reword to "On Day 2 you saw a report built by a class, `ReportPDF`, whose first line was `class ReportPDF(FPDF):`" and drop "you copied" in notebook 3 | Cross-day (pre-existing sentences made stale by the Day 2 plan). Not counted against the builders |
| S3 | Notebook 3 cell 45; notebook 3 cell 54; notebook 6 cell 71 ("Next") | Cell 45: "On Day 2 (notebook 3, section 8) you answered a question of this kind by trying a grid of values": plan B.1 moves "The reverse question" after class and the Day 2 refit will renumber it. Cell 54: "`scipy.optimize` returns on Day 4 (the break-even trading cost of a strategy)": plan B.3 moves "The break-even cost" after class (G3). Notebook 6 "Next": "You will keep using `assert`, `pytest` and `brentq` there" (Day 4): `brentq` on Day 4 is only in that after-class section | Cell 45: "Day 2 has an after-class section that answers a question of this kind by trying a grid". Cell 54: drop the Day 4 item or say "after class on Day 4". Notebook 6: "`assert` and `pytest`" | Cross-day. Not counted against the builders |
| S4 | Run sheet, Block 3 (README, INSTRUCTOR_NOTES, plan B.2): 14:00 notebook 4 in 20 minutes | Notebook 4 Part A is 19 code cells after the setup, 2,000 words, 3 predictions and an exercise. At the plan's own pace (1 minute a code cell plus 1 a prediction) that is 22 minutes before the 4-minute exercise. My estimate is 27. With the lab at 35 and notebook 5 at 31 the block needs 93 minutes and has 90 including its buffer | Move notebook 4 section 1 (the `ZeroCurve` demonstration, about 11 minutes) to 12:20, where Block 2 has about 20 minutes spare; or move rules (d) and (e) to Part B | Plan |
| S5 | Run sheet 14:20 to 16:04; notebook 5 cell 51 and notebook 6 cell 50 ("Your turn (in class)" with no exercise) | From 14:20 to 16:04 participants type nothing that is timetabled: notebook 5 (30, walk-through), buffer, break, notebook 6 (27), then the first 22 minutes of the AI session (walk-through). That is 79 contact minutes led from the front, and 49 consecutive minutes from 15:15, against the plan's own rule A.2 item 2 (no walk-through longer than 45 minutes without a hands-on exercise). In class nobody bootstraps a curve or computes a DV01 themselves | Timetable notebook 5 exercise 2 (four instruments, needs only Part A, about 7 minutes) at 14:50 as hands-on, paid for by S4's move. In notebook 6 turn one prediction into a typed task, for example the DV01 of $1,000,000 of the 2-year bond (3 minutes) | Plan (the builders followed it and said so in the notebooks) |
| S6 | `ai_session/AI_2_tests_first_and_context.ipynb` sections 1 and 2; plan B.2 outcome 5 and E.5 | Outcome 5 is "write a `pytest` test before the code it tests". All three test files are complete `%%writefile` cells that participants run (`test_first.py`, `test_wrong_on_purpose.py`, `test_duration.py`). No participant writes a test | In section 2 leave the third test, `test_single_payment_returns_its_maturity`, as a stub for participants to complete (3 minutes), with the full file in a collapsed block | Plan (E.5 specifies the provided cell) |
| S7 | `fm_labs/FM_yield_curve_lab01.ipynb`, "Before you start" and step 2 | The lab says overriding is from "notebook 3, section 2". Step 2b needs `super().set_ytm(...)`, a call to a parent's ordinary method through `super()`. That appears nowhere in Part A of any notebook (search of Part A cells for `super().` other than `super().__init__()`: no hits). Step 2a needs `super().__init__(...)` with arguments; Part A shows only empty brackets (the lab does say so). The lab gives the literal calls, so it is doable, but both are new ideas met inside a 17-minute step by people who first saw a class three hours earlier. My estimate for three quarters of pairs to finish steps 0 to 3 is 35 minutes | Add a four-line worked example of `super().method(...)` to the lab's "Before you start" (or one cell to notebook 3 section 2), and allow 35 minutes (INSTRUCTOR_NOTES already suggests 5 more with one instructor) | Group: labs |
| S8 | `INSTRUCTOR_NOTES.md`, "If the day runs late", item 3 | Cutting notebook 3 sections 5 and 6 removes `Portfolio` before the lab. Lab 1 step 3 task 3 requires `Portfolio()`, `add_instrument` and `total_value()` and its check cell asserts 195.3257. The note only says "NB5 uses `Portfolio`, so say what it holds when you reach it" | Add: "Lab 1 step 3 uses `Portfolio`: if you cut section 6, show `add_instrument` and `total_value()` in one cell before the lab"; or put notebook 3 sections 5 and 6 last in the cut order | Group: notebook 6, AI, README, status table (the cut order itself is the plan's) |

### Minor

| ID | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|
| M1 | Notebook 1 cells 3 and 88 | `# PART A. In class` and `# PART B. Going further (after class)`; the other five notebooks and the AI session use `# Part A: In class` and `# Part B: Going further (after class)` | Use one form everywhere | Notebook 1 |
| M2 | Notebooks 4 and 5, cells 0 to 3 | The "In class today" box and the objectives are separate cells 1 and 2; in notebooks 1, 2, 3, 6 and the AI session they are inside the title cell. The box is a table in notebook 1 and the AI session and bullets elsewhere; notebook 6 and the AI session give clock times and the others do not. Four wordings of the objectives line ("By the end of Part A", "the in-class part", "the class part", "this session") | One layout and one wording | Notebooks 4 and 5 for the cell layout; the wording differences are shared |
| M3 | `README.md`, "Renamed in the six-day refit", row for old notebook 4 | "two of the three price checks are G1". G1 ("Checking the price three ways") holds three checks (sum by hand, annuity formula, par bond); the check kept in class is a fourth, "The link to Day 1" | "the three price checks are G1; the Day 1 check stays in section 3" | Group 4 |
| M4 | `README.md`, same section | "Exercise numbers changed in notebooks 1 and 4" with no map. Actual: old notebook 1 exercises 1, 2, 3, 4, 5 are new 2, 1, 3, 4, 5; old notebook 2 exercises 1 to 5 are new notebook 1 exercises 6 to 10; old notebook 5 exercises 1 and 2 are new notebook 4 exercises 2 and 1. Other repositories' refits need this (ruling 2) | Add the three lines | Group 4 |
| M5 | `CONTENT_REVIEW.md` status table and "Not done" list | E22 says notebook 1 section 8 states the jumps at the nodes: the word appears only in G5 and the recap. E17 gives "NB3 s2" for "an instrument remembers whether its yield or its price was quoted": that is in G3. Line 155 says the lab texts "still use the older style ... being revised": they have been revised. (27 other rows sampled were correct: section 8) | Correct the three entries | Group 4 |
| M6 | AI session cell 39 (table row "It asks for approval before it runs a command"); INSTRUCTOR_NOTES "Read each approval request aloud" | VS Code documentation, "Manage approvals and permissions": "Manual doesn't mean that every command prompts"; built-in rules "allow some commands to run automatically". The agent may run `pytest` without asking | "It asks for approval before an action (it may not ask for every command)", and add to the confirm list | Group 4 |
| M7 | `tools/` | Plan A4 and B.7 ask for `tools/check_in_class_path.py` run in the tests, and G.1 for a pointer checker. Neither exists. I ran both checks by script (sections 4 and 6 below) | Add the two scripts | Not assigned to a group in the brief |
| M8 | Notebook 5 cell 50 (Part A) | "As in notebook 1, the forward rate is constant between nodes and jumps at each node": the jump is shown only in notebook 1 G5, after class | "As notebook 1 section 8 assumed, the forward rate is constant between nodes, so it jumps at each node" | Notebooks 4 and 5 |
| M9 | Notebook 6 cell 51 (recap) | "You then wrote classes: `CashFlows`, and `BankBill`, `Bond` and `Portfolio`". In class `CashFlows` is "run, do not type" and `Portfolio` is shown from the module | "You wrote a class of your own, then read and ran ..." | Pre-existing wording |
| M10 | `fm_labs/README.md`, `test.txt`, `test2.txt`, `test3.txt` | README still describes "FM Intro Labs"; plan G.1 fm_labs items 1 and 7 are not done | Do in the fm_labs pass | Outside the three lab files |
| M11 | Lab 2 step 1 against notebook 3 cell 96 (G3) | The notebook says the module's setters call `_build_cash_flows` "and never a method that a child class is expected to override". Lab 2 tells participants to override `_build_cash_flows`. The lab's reasoning is right; the two sentences read as a contradiction | In the lab: "Notebook 3 G3 says children are not expected to override this helper; here it is the only place the dates live, so we do" | Labs |
| M12 | AI session cell 28, step 1 item 2, and cell 29 | "Copy the code ... into the next cell, below the comment"; the comment says "replace this line with the assistant's code" | One instruction | Group 4 |
| M13 | Notebooks 3, 4, 5, 6 "Your turn (after class)" | Exercises still carry "(optional)" although everything after class is optional | Drop "(optional)", keep "(harder)" | Pre-existing labels |

## 3. Timing: slot by slot

Pace assumptions (mine): walk-through = 0.75 minute a code cell + 1.5 minutes a "Predict the
output" prompt + 1 minute per 400 words of notebook text (the instructor says about 40% of it);
lecture = 1 minute per 250 words + 0.5 minute a cell shown; 1 to 2 minutes to open each new
notebook; exercises 6 to 8 minutes each; no allowance for a participant whose kernel fails.
Counts are of Part A cells in the slot.

| Clock | Slot | Code cells | Words | Predict | Participants do | Plan | My estimate |
|---|---|---|---|---|---|---|---|
| 09:00 | Opening | | | | Quiz | 15 | 15 |
| 09:15 | Notebook 1, sections 1 to 5 | 22 | 2,330 | 1 | Run cells | 24 | 27 |
| 09:39 | Notebook 1, exercise 1 | | | | Type 4 lines | 5 | 6 |
| 09:44 | Notebook 1, sections 6 to 8 | 15 | 1,640 | 2 | Run cells | 19 | 17 |
| 10:03 | Notebook 2, sections 1 to 4 | 16 | 1,480 | 2 | Run cells | 27 | 24 |
| | **Block 1** | | | | | **75** | **74** |
| 10:45 | Notebook 2, sections 5 and 6 | 7 | 500 | 0 | Run cells | 12 | 8 |
| 10:57 | Notebook 2, exercises 1 to 3 | | | | Write the `Holding` class | 20 | 21 |
| 11:17 | Notebook 2, sections 7 and 8 | 10 | 1,010 | 0 | Run cells | 12 | 12 |
| 11:29 | Notebook 3, sections 1 to 3 | 15 | 1,900 | 0 | Run cells (182 lines of class code) | 28 | 23 |
| 11:57 | Notebook 3, section 4 | 8 | 810 | 0 | Write `price_gap` (5 minutes) | 15 | 14 |
| 12:12 | Notebook 3, sections 5 and 6 | 7 | 860 | 1 | Watch | 8 | 7 |
| 12:20 | Buffer | | | | | 10 | 0 |
| | **Block 2** | | | | | **105** | **85** |
| 13:30 | Lab 1, steps 0 to 3 | | | | Write a child class | 30 | 35 |
| 14:00 | Notebook 4, sections 1 to 3, exercise 1 | 19 | 2,000 | 3 | Run cells; type 6 lines | 20 | 27 |
| 14:20 | Notebook 5, sections 1 to 6 | 21 | 2,890 | 3 | Run cells | 30 | 31 |
| 14:50 | Buffer | | | | | 10 | 0 |
| | **Block 3** | | | | | **90** | **93** |
| 15:15 | Notebook 6, sections 1 to 4 | 22 | 2,400 | 3 | Run cells | 27 | 30 |
| 15:42 | AI session: section 1 | 9 | 1,420 | 0 | Run cells | 15 | 13.5 |
| | AI session: section 2 | 3 | 440 | 1 | Run cells | 7 | 5 |
| | AI session: exercise A | | 1,100 | | Two chats, paste, run tests, iterate | 15 | 18 |
| | AI session: exercise B | | 650 | | Write six lines, ask, compare | 10 | 11 |
| | AI session: agent demonstration | | 380 | | Watch, fill a table | 8 | 9 |
| 16:37 | Buffer | | | | | 8 | 0 |
| | **Block 4** | | | | | **90** | **86.5** |
| 16:45 | Wrap-up | | | | Exit ticket | 15 | 15 |
| | **Day** | | | | | **390** | **about 370** |

Reading of the table:

- **The day fits**, with about 20 minutes in hand, all of it in Block 2.
- **Block 1 has no slack.** Section 2 of notebook 1 alone is 9 code cells and 760 words. If the
  opening overruns, notebook 2 sections 1 to 4 ("the most important half hour of the day") is
  what gets squeezed. Block 2 can absorb it.
- **Block 3 is overloaded** (S4). Notebook 4 in 20 minutes is not plausible, and the lab needs
  about 35. The 10-minute buffer goes and the break starts about 3 minutes late, with no time for
  the "time in hand" exercise that INSTRUCTOR_NOTES names for 14:50.
- **Hands-on share.** Timetabled doing is 29 (exercises) + 30 (lab) + 25 (AI exercises A and B)
  = 84 minutes, 22% of contact time, and none of it falls between 14:20 and 16:04 (S5).
- **Outcomes of plan B.2.** Outcomes 1, 2 and 3 are delivered and practised (exercise 1 of
  notebook 1; `Holding`; the lab's child class; `price_gap` with the repricing check in notebook 3
  cells 47 to 49). Outcome 4 (bootstrap with `YieldCurve` and check it reprices) is walked through
  only. Outcome 5: DV01 and duration are walked through only, and no participant writes a `pytest`
  test (S6).
- **Cut order.** Tested: notebook 6 Part A with section 3 removed still runs (the notes' claim
  is right). Cutting notebook 5 section 6 breaks nothing in notebook 6, which loads the curve from
  the file. Cutting notebook 3 sections 5 and 6 conflicts with the lab (S8).

README run sheet, INSTRUCTOR_NOTES run sheet and plan B.2 agree on every clock time and minute
count once the plan's old notebook numbers are mapped (old 1+2 to 1, 3 to 2, 4 to 3, 5 to 4,
6 to 5, 7 to 6). The README contents table sums to 302 in-class minutes; with the lab (30),
opening and wrap-up (30) and buffers (28) that is 390. Every "In class today" box agrees with it
(48, 71, 51, 20, 30, 27, 55).

## 4. Lost-or-changed-content account

Method: every cell of the seven notebooks at `HEAD` (690 cells) was matched by normalised source
against the 759 cells of the six new notebooks and the AI session, then every non-identical cell
was read as a word-level diff.

| Old notebook | Cells | Identical | Near (pointer, number or wording of a reference) | Changed | No close match |
|---|---|---|---|---|---|
| 1 rates and compounding | 94 | 57 | 23 | 13 | 1 |
| 2 zero rates, forwards, interpolation | 86 | 49 | 20 | 13 | 4 |
| 3 classes and objects | 105 | 74 | 23 | 8 | 0 |
| 4 inheritance, bills and bonds | 108 | 63 | 31 | 14 | 0 |
| 5 the zero curve class | 104 | 54 | 40 | 9 | 1 |
| 6 bootstrapping | 100 | 48 | 33 | 19 | 0 |
| 7 duration, DV01 and testing | 93 | 56 | 22 | 13 | 2 |
| Total | 690 | 401 | 192 | 89 | 8 |

- **Missing finance, maths, exercises or solutions: none.** All 30 exercises and their collapsed
  solutions are present (29 in the notebooks; old notebook 7 exercise 5 is G1 of the AI session).
- **The 8 cells with no close match** are the title, "Before you start", recap and "Next" cells
  that a merge or a split must rewrite (old 1 "Next"; old 2 title, "Before you start", one "What
  happened" whose text was split between section 8 and G6, recap; old 5 the opening of section 1,
  now G1; old 7 a "What happened" folded into exercise A, and "Next"). Their content is in the new
  cells.
- **Changes required by the move (judged correct):**
  - Plan B.7 fixes, all present: `bill_yield_90_day` and the continuous-rate lines now in
    notebook 1 section 5; `rate_2y_to_5y` stated in section 7; `node_times` at the top of
    section 8; `teaching_maturities` at the top of notebook 4 section 1; `bond_18m` built in
    notebook 5 section 4 (the hand calculation is G1, and its assert moved with it).
  - Name clashes from the merge: the chart loops of old notebook 1 section 6 use `chart_values`
    because `discount_factors` is now the teaching curve's list; `principal` became
    `amount_invested` in G3.
  - Notebook 3: `price_gap` is written by participants, so the chart cell before it uses
    `set_ytm` on one bond, and a provided `price_gap` follows; in Part B the notebook-built class
    is `NotebookBond`, because `Bond` means the module's class after section 6.
  - `math.isclose` is explained at its new first use (notebook 1 section 5; notebook 2 section 8;
    notebooks 4 and 6) because the old first use moved to Part B.
  - `%xmode Minimal` and `%xmode Context` added around deliberate errors (no machine paths).
  - AI session: `!{sys.executable}` became `!"{sys.executable}"` (survives a path with a space).
- **Changes not required but harmless:** `week_one_bond` renamed `day_one_bond`; a sentence
  introducing the effective annual rate added to notebook 1 section 3; "Predict the output" added
  in notebook 5 section 4.
- **New text checked for correctness:** notebook 5 section 4 (the fourth instrument is given to
  the class without a hand calculation; table values 0.990099, 0.979432, 0.957392, 0.933965 and
  forwards 3.9801 to 4.9548 match the outputs); notebook 4 section 1 opening; all Part B
  introductions; the AI session (section 7).
- Modules: docstrings and comments only (notebook numbers, "week" to "Day"); no code line changed.

## 5. Part A stands alone, outputs, solutions

- Whole notebooks, fresh kernel, packaged matplotlib settings, no `--allow-errors`: all seven
  exit 0.
- Copies truncated at the Part B heading: all seven exit 0.
- Fresh outputs against stored outputs: identical for notebooks 1, 3, 4, 5 and 6 (text and
  images). Notebook 2 differs only in two memory addresses (`<__main__.TermDeposit object at
  0x...>`), as it must. The AI session differs only in `pytest` timings, the line wrapping of the
  dots, and the folder name in three reports (stored: `/workspaces/FM_yield_curve`, the Codespace
  path, as CONTENT_REVIEW.md declares).
- Collapsed solutions: all 40 code blocks executed in place in the full notebooks and the 6
  in-class ones in the truncated copies. No errors, apart from notebook 2 exercise 4, whose
  solution is a method to paste into a class and cannot run as a separate cell (unchanged from
  `HEAD`; the method is one line and its stated total, 4.50, is right).
- Numbers quoted in prose: every figure with four or more significant digits in every markdown
  cell was searched for in the executed outputs (including solution outputs). The only misses are
  display roundings (for example $10,491.71 printed as 10,491.7066).
- Nothing in Part A uses a Part B name or speaks of Part B as already seen: all 60 mentions of
  "G n", "Part B" or "after class" inside Part A cells were read; each is a forward pointer.
- Section pointers: 313 references of the forms "notebook N, section M", "notebook N, exercise M"
  and bare "section M" in the notebooks, README, INSTRUCTOR_NOTES, `class_reference.md`,
  `data/README.md`, modules, tests and the six lab files were checked against the real headings.
  All resolve (the 4 the script flagged are references to Day 1 or Day 2 notebooks or a false
  match).
- Consistency: numbering 1 to 6 with no gap; `git mv` renames staged; no "week" outside the
  findings kept as written in CONTENT_REVIEW.md; module docstrings, test names, `data/README.md`,
  `tools/build_data.py`, `pyproject.toml` and `class_reference.md` cite the new numbers.

## 6. AI session 2

- **Built to plan E.5:** yes. Sections 1 and 2 are old notebook 7 sections 6 and 7 re-cut;
  exercise A (weak prompt, then specified prompt with files, rounds table); exercise B (six-line
  instruction file, known value first, compare with the example); the agent demonstration with
  the three parts named; all three sample files and `copilot-instructions.example.md` exist.
- **Tests-first exercise is sound.** Before any file: collection error at the import, as the text
  says. With `duration_tools_good.py`: 3 passed. With `duration_tools_coupon_in_dollars.py`:
  2 failed, 1 passed, returns 4.9944 and 4.8883. With `duration_tools_counts_time_zero.py`:
  3 failed (about -3.2e16, and `ZeroDivisionError`). All as the notebook states.
- **Known-good check is correct.** Independently: price 100.0000, Macaulay duration 4.548205
  (closed form for a par bond gives 4.548205), modified 4.451605, and by bumping the yield
  4.451606. Exercise B: 0.987966 (right), 0.987801, 0.987893, 0.988181; the smallest gap is
  0.000073, about $730 on $10,000,000, as stated.
- **pytest runs with the kernel's interpreter:** `!"{sys.executable}" -m pytest ...` in every
  cell; 119 passed.
- **Product statements.** Every statement specific to Copilot is either in plan E.1 or deferred to
  the instructor: Ask and Agent by name; `.github/copilot-instructions.md`; `AGENTS.md` also
  supported; the references list on GitHub's website with "your instructor will say what to expect
  in the Codespace"; attaching a file "your instructor will show you how". No invented menu or
  button names. I re-checked today:
  - GitHub Docs, "Adding repository custom instructions for GitHub Copilot"
    (https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions):
    the file is `copilot-instructions.md` in the `.github` directory; "the nearest `AGENTS.md`
    file in the directory tree will take precedence"; the references list of a response shows
    whether the file was used.
  - GitHub Docs, "Asking GitHub Copilot questions in your IDE"
    (https://docs.github.com/en/copilot/how-tos/chat-with-copilot/chat-in-ide): Ask, Agent and
    Plan, chosen from "the agents dropdown at the bottom of the chat view".
  - VS Code Docs, "Use custom instructions in VS Code"
    (https://code.visualstudio.com/docs/copilot/customization/custom-instructions):
    `.github/copilot-instructions.md` or `AGENTS.md`; "Check the response's References section,
    where available"; instructions "don't apply to inline suggestions as you type".
  - VS Code Docs, "Manage approvals and permissions"
    (https://code.visualstudio.com/docs/agents/run/approvals): Manual is the default; but "Manual
    doesn't mean that every command prompts" (M6).
- **Fallback without Copilot:** workable. Section 6 replaces exercise A with the three samples
  and has answers; exercise B has a manual version; the demonstration has the recording or the
  loop acted by hand.
- **Honest about failure modes:** yes. "One good answer does not prove that the file did it",
  "An instruction file is a request, not a lock", "Three passes are strong evidence and not
  proof", and the plausible wrong 4.99 is the debrief point. Plan E.9's entry for session 2
  (guessed conventions) is met in exercise A.
- Gap: participants do not write a test (S6).

## 7. Labs

- **Execution** against the refitted modules: the three `_sol` notebooks exit 0 and reproduce
  their stored outputs exactly. The three participant versions exit 0 and print only "not
  finished yet" messages.
- **Participant versions:** no outputs stored, no execution counts, no solution code. Check cells
  hold expected values, which is their purpose.
- **Expected values recomputed from the mathematics** (my own pricing, bootstrap with log-linear
  interpolation, and bumping; no course classes):
  - Lab 1: 100.0000; 97.1614; 95.3257; 96.2380; 2.8386; 1.8357; 195.3257; ratings 97.7834,
    95.6240, 93.5199, 89.4720, 83.7782; 14.0052, 2.2166, 2.1595; yield 4.8575% and 185.75 basis
    points at 96.50. All agree.
  - Lab 2: discount factors 0.992556, 0.984678, 0.976379, 0.967670, 0.928853; zero rates 2.9888,
    3.0880, 3.1872, 3.2864, 3.6902; bond price 101.4197; forward bill 99.0099 and 99.1572;
    `DF(1.5)` 0.948063; PV 189.0031; forward 1 to 2 years 4.0941%; step 5: 100.1953, 100.6883,
    0.4930, 3.2975%, 5.6460%. All agree.
  - Lab 3: nodes 0.992556, 0.984252, 0.965873, 0.924390, 0.883502; position price 1,021.1798,
    value 1,021.7928, DV01 0.2434; bumped 2-year bond 99.981142; hedge 0.0000, -0.2507, 0.0375,
    -4.9780, -5.0313; single quantity -8.4508 (with the module's two-sided DV01); scenarios
    -2.3343, -0.9380, -1.3893, -23.0001 and nets 0.0000, -0.0004, -0.0009, -0.0090; step 6:
    883.5019 and 0.0000, -0.0067, 0.3809, 0.3876, -9.5969. All agree. I also checked the claim
    that the step 6 hedge pays exactly 1,000 at 3 years and nothing on any other date: it does.
- **Lab 2 input change:** 3.75% throughout the text, code, expected table and check cell of both
  files; no "4.20" remains. The new inputs are consistent (one instrument per end date) and step 5
  now teaches the old inconsistency on purpose.
- **Numbering and titles against plan D.4:** "Day 3 Lab 1", "Day 3 Lab 2 (extension)", "Day 3
  Lab 3 (extension)"; file names unchanged. Plan D.2 changes are made: constructor style, no
  `set_cash_flows()` calls, `set_ytm(ytm)` keeps the parent's signature, `ForwardBankBill`, no
  `add_zero_rate(0, 0)`, lab 3 position and solution aligned on the 2.5-year bond.
- **Lab 1 in 30 minutes after only the in-class morning.** Doable in about 35. What it needs
  that was not taught in class:
  1. `super().set_ytm(...)`: calling a parent's method from an override. Not in any Part A (S7).
  2. `super().__init__(...)` with arguments. Part A has empty brackets only; the lab says so.
  3. `Portfolio.add_instrument` and `total_value()`: notebook 3 section 6, a lecture
     demonstration at 12:12 and third in the cut order (S8).
  Everything else it uses is in class: the `Bond` constructor by keyword (notebook 3 section 3),
  `set_ytm` (section 5), overriding (section 2), `raise` (notebook 2 section 6, step 4 only).
- **Old-style calls:** the three lab solutions as committed at `fm_labs` `HEAD` (empty
  constructors, setters, `set_cash_flows()` calls) still run to completion on the refitted
  modules.

### The three module friction points

| Point | Recommendation | Reason, exact change if wanted, and risk |
|---|---|---|
| 1. Setters and constructors call the private `_build_cash_flows()` and so bypass a child's public `set_cash_flows()` | **Leave the modules.** | It is deliberate and is pinned by `tests/test_instruments.py::test_subclass_set_cash_flows_is_not_called_by_the_base_class`. I tried the change on a copy: a `_rebuild()` helper in `Bank_bill` and `Bond` that calls `self.set_cash_flows()` when a child has overridden it, used in place of the 8 direct calls. Result: that test fails, and the OLD lab 2 solution fails with `AttributeError: 'Forward_bank_bill' object has no attribute 'start_date'`, because the parent's constructor now calls the child's method before the child has set its attributes. The new labs are unaffected either way. Instead: add one line to `class_reference.md` ("to change the cash flows in a child class, override `_build_cash_flows`") and reconcile the sentence in notebook 3 G3 with lab 2 (M11) |
| 2. Inherited `set_price` leaves a child's `credit_spread` stale | **Leave the modules.** | This is a property of the lab's child class, not a fault of `Bond`, and it is the teaching point of lab 1 step 4b. A module fix would need a hook (for example `Bond._after_quote()` called at the end of `set_ytm`, `set_price` and `_reprice`), which adds a concept the day does not teach. I checked that the other inherited setters do not have the problem: after a yield quote they reprice at the same yield, so the spread stays right. Zero compatibility risk in leaving it |
| 3. `Portfolio` cannot hold quantities or short positions | **Leave for now.** | Nothing in class needs it; lab 3, an after-class extension, keeps quantities in a list beside the portfolio and works. Course decision 6 keeps the portfolio a plain list. If it is wanted later: add `quantity=1.0` to `add_instrument`, `add_bond` and `add_bank_bill`; keep parallel lists `bond_quantities` and `bank_bill_quantities`; multiply in `_build_cash_flows` and `total_value`. Defaults keep every present number. Risks: code that appends to `portfolio.bonds` directly leaves the quantity lists out of step; `YieldCurve.bootstrap()` must ignore quantities and should reject zero or negative ones; FM_options installs these modules from the tag, so it is a `v1.1.0` change, not one to slip into this refit |

## 8. Repository hygiene and public exposure

- **Route to solutions:** B1 and S1 above. Nothing else in README, INSTRUCTOR_NOTES or
  CONTENT_REVIEW says how to obtain solutions.
- **No lab or lab solution is in the public repository** (`git ls-files` and the working tree: no
  lab file). `ai_session/samples/duration_tools_good.py` and the collapsed solution in G1 are
  answers to the unassessed AI exercise, as plan E.5 specifies.
- **Instructor-only material in public:** INSTRUCTOR_NOTES.md says of itself that participants
  can read it. It holds the quiz and exit-ticket questions and the cut order, no answers to
  assessed work. Acceptable, apart from S1.
- Secrets: none found (pattern search of every text file and every notebook source, output and
  metadata). Machine paths: none; the only absolute paths in stored outputs are
  `/workspaces/FM_yield_curve/...` and `/usr/local/lib/python3.13/importlib/__init__.py` in the
  AI session's `pytest` reports. Lab files: none.
- Stray files: none (no caches, no `output/`, no `.github/`). Files over 1 MB: none (largest is
  notebook 1 at 446 kB). `.gitignore` covers `output/`.
- nbformat: all 7 notebooks and all 6 lab notebooks validate (4.5), cell ids unique, kernelspec
  plain `python3`, execution counts 1..n in the executed ones.
- Em and en dashes: none in either repository's Day 3 files. US spelling: none in prose (hits are
  code identifiers such as `scipy.optimize`, `color=`, `license`).
- `python -m pytest`: 119 passed. `pycodestyle --max-line-length=100` and `pyflakes` on modules,
  tests, tools and samples: clean, as CONTENT_REVIEW claims.
- `pip install` of the copy into a clean venv: works; the three modules import from
  site-packages and the README example prints 0.936131.
- Public names: the namespaces of `rate_tools` (20 names), `instrument_classes` (16) and
  `curve_classes_and_functions` (21) at `HEAD` and now are identical, including every class
  member and every signature.
- `.devcontainer/devcontainer.json` is unchanged and has no Copilot extension; INSTRUCTOR_NOTES
  lists this as to confirm (plan A5).

### CONTENT_REVIEW.md status table: 30 rows sampled

Correct as claimed (27): E1, E2, E3 (assert in notebook 4 G4; the named test exists), E9, E12,
E13, E15 (`MiniCurve` only in notebook 4 G1), E16, E18 (test pins 113.50), E19, E20, E23, G2,
G3, G5, G7, G10, G14, G15, G16 (119), G19, P7, P15, P17 (linters clean), P21, S7, X8.
Wrong location (2): E17 and E22 (M5). Loose (1): P3 says "three or four" prediction prompts a
notebook; notebook 6 has four prompts and a fifth mention in its title cell. The "Not done" list
has one stale line about the labs (M5).

## 9. What I verified as correct

Runs (whole, Part A alone, solutions, cut-order claim); cell-by-cell content account; plan B.7
fixes; plan outlines against real headings; run sheets against the plan; all pointers; prose
numbers against outputs; the AI session's tests, samples and known values; current GitHub and
VS Code documentation for the instruction file path, the agents and approvals; lab execution,
independent recomputation of every lab value, no leaks in participant versions; old lab
solutions on the new modules; namespaces; pip install; pytest; nbformat; hygiene searches;
30 status rows.

## 10. What I did not check

- A real Codespace, and GitHub Copilot itself (Ask, Agent, attaching files, whether the
  instruction file is picked up, whether `pytest` prompts for approval). Documentation only.
- Timings with real participants; the estimates rest on the stated pace assumptions.
- Python versions other than 3.13.
- The finance and the Silicon Valley Bank figures were not re-derived from sources: those cells
  are unchanged from the version verified at `HEAD`, which I confirmed by the cell match.
- Links to external pages inside the notebooks (ASX guide, Federal Reserve pages).
- The live-download cell in notebook 5 G3 (switched off by default).
- Other repositories' pointers into this one (FM_options, FM_momentum), and Day 1 and Day 2
  notebook section numbers cited from here, beyond the three cases in S2 and S3.
- The other labs and files in `fm_labs`.
- Visual rendering of the notebooks and charts in VS Code.
