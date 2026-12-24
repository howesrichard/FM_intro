# Delivery plan: six taught days

Prepared 24 December 2026. Status: a design for the course owner to accept or amend. Nothing in any
repository has been changed by this document.

This plan refits the rebuilt material to the delivery format recorded in `COURSE_DECISIONS.md`
(C19 to C22): six consecutive full days of 8 hours, one repository a day, the FM_intro app as
pre-work, a substantial strand on using AI effectively with GitHub Copilot in Codespaces, an
introduction to machine learning on Day 6, and the labs in `fm_labs` brought into scope.

## How this plan was made

- Every notebook in the five later repositories was read section by section in its state on
  24 December 2026 (working trees of branch `claude/sharp-planck-t3qsvl`, including uncommitted
  edits by the teams then verifying them). Cell numbers quoted below are zero-based positions in
  those files and may move by a few cells as the verification edits land. Section numbers are
  stable and are the primary reference.
- Every `_sol` notebook in `fm_labs` (main) and the two on branch `sami/momentum/lab-solutions` was
  executed in a fresh environment (Python 3.13.18, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1,
  matplotlib 3.11.2) against copies of the rebuilt modules. Results are in section D.
- The proposed in-class path of each notebook was executed on its own (only the in-class cells, in
  order, from a fresh kernel) to find where a cell kept in class depends on a cell moved after
  class. Results are in section B.7. The scripts are in
  `/tmp/claude-0/s/423323922360/scratchpad/work/delivery_plan/` (`pathcheck.py`, `runlabs.py`).
- The machine learning notebook was prototyped and run with a fixed seed. Results are in section F.
  The script is `/tmp/claude-0/s/423323922360/scratchpad/work/delivery_plan/ml/ml_prototype.py`.
- GitHub Copilot details were checked against GitHub and Visual Studio Code documentation on
  24 December 2026. Sources are cited in section E.1. Anything not confirmed there is marked
  **instructor to confirm**.

Abbreviations used in the run sheets:

| Code | Activity | What participants do |
|---|---|---|
| O | Opening, wrap-up, administration | Listen, answer a short quiz |
| L | Lecture | Listen and watch; no typing. The instructor presents from the notebook or from slides |
| W | Walk-through | Run and edit the notebook's cells with the instructor, answering "predict the output" prompts before each run |
| H | Hands-on | Work alone or in pairs on named "Your turn" exercises; the instructor circulates |
| LAB | Lab | A longer piece of independent work from `fm_labs`, in pairs |
| AI | Using AI effectively | The day's AI session (section E) |
| ML | Machine learning session | Day 6 only (section F) |
| B | Buffer | Unallocated contingency |

---

## A. Day template

### A.1 The clock

| Time | Minutes | Slot |
|---|---|---|
| 09:00 to 09:15 | 15 | Opening: five-question retrieval quiz on the previous day, today's outcomes, environment check |
| 09:15 to 10:30 | 75 | Block 1 |
| 10:30 to 10:45 | | Break |
| 10:45 to 12:30 | 105 | Block 2 |
| 12:30 to 13:30 | | Lunch |
| 13:30 to 15:00 | 90 | Block 3 |
| 15:00 to 15:15 | | Break |
| 15:15 to 16:45 | 90 | Block 4 |
| 16:45 to 17:00 | 15 | Wrap-up: recap against the outcomes, three-question exit ticket, what is after class, tomorrow |

Contact time is 390 minutes (6.5 hours) in an 8-hour day. The target split for Days 2 to 6 is:

| Activity | Target minutes | Share of contact time |
|---|---|---|
| Opening and wrap-up (O), plus a briefing on the assessed task on Days 2 and 4 | 30 to 47 | 8% to 12% |
| Lecture (L) | 36 to 56 | 9% to 14% |
| Walk-through (W) | 119 to 182 | 31% to 47% |
| Hands-on and lab (H, LAB) | 51 to 70 | 13% to 18% |
| AI session, about two thirds of it hands-on (AI), and on Day 6 the machine learning session (ML) | 50 to 105 | 13% to 27% |
| Buffer (B) | 22 to 34 | 6% to 9% |

### A.2 The rhythm inside a block, and why

1. **New ideas in the morning, doing in the afternoon.** Blocks 1 and 2 carry the day's new
   concepts. Block 3 opens with the lab, straight after lunch, when listening is hardest and doing
   is easiest. The AI session sits in Block 4: it is new and active, and it re-uses the day's own
   functions and known values, so it also consolidates the day.
2. **No lecture segment longer than 20 minutes, and no walk-through longer than 45 minutes without
   a hands-on exercise.** Adults on the third or fourth consecutive full day stop taking in
   material presented at them well before they stop being able to work on a problem.
3. **Retrieval at both ends.** The opening quiz asks about yesterday, and the exit ticket asks
   about today. On six consecutive days there is no weekend in which the material settles, so the
   recall has to be built into the days.
4. **Nothing essential after class.** Participants have eight hours in the room and then need to
   rest. "After class" material is for those who want it, or for the assessed tasks, which are due
   after the course. No in-class segment on a later day depends on after-class work.
5. **A stated cut order.** Each run sheet names what to drop first if the day runs late, so the
   instructor does not have to decide under pressure.
6. **Cumulative load.** Days 3 and 4 are the densest (classes from zero; backtesting statistics).
   Day 5 carries the largest buffer. Day 6 gives its afternoon to the machine learning and AI
   sessions, which are new in kind and do not add to the options material.

### A.3 Assumed pace

The rebuilt notebooks state self-study times of about 9 to 12 minutes per numbered section (for
example 100 minutes for the 8 sections of FM_equity_research notebook 1). In class:

| Mode | Assumed pace |
|---|---|
| Lecture from a notebook section | 3 to 5 minutes per section |
| Walk-through | About 1 minute per code cell plus 1 minute per "predict the output" prompt: 6 to 10 minutes for a section of 5 to 8 code cells, about 0.6 to 0.7 of the self-study time |
| Hands-on, exercises 1 to 3 of a notebook | 6 to 8 minutes each; the room moves on when about three quarters have finished, and the collapsed solution is there for the rest |
| Hands-on, exercises marked harder | 12 to 15 minutes (none is scheduled in class) |
| Lab | 25 to 45 minutes, as stated for each |

The in-class paths below select 20 to 28 sections a day out of the 45 to 75 that each repository
now holds. About half of the rebuilt material moves after class. That is the main consequence of
the new format.

### A.4 Buffer

Each day holds 22 to 34 minutes of unallocated time, split across blocks so that an overrun before
lunch does not consume the afternoon. If a buffer is not needed, the instructor uses the next
"Your turn" exercise of the current notebook. Lunch and breaks are never shortened.

---

## B. Days 2 to 6: outcomes, run sheets and section decisions

Each day has: the outcomes; the run sheet; a decision for every notebook section; the restructured
outline of each notebook; totals; what was sacrificed.

Decision codes in the tables: **L**, **W**, **H** and **LAB** are in class. **AFTER** means kept in
the notebook under a "Going further" part, for after class. **AI** means moved to the day's AI
session. **CUT** means removed from the repository.

A rule for every restructured notebook (implementers must test it; see B.7):

> Part A (in class) runs from a fresh kernel, top to bottom, without any cell of the "Going
> further" part. The "Going further" part may depend on Part A. "Your turn" lists the in-class
> exercises first, under the heading "In class", then the rest under "After class".

### B.1 Day 2: FM_equity_research (data and valuation)

**Outcomes.** By 17:00 a participant can:

1. load a date-indexed price table, say which closing price it holds (adjusted or unadjusted), and
   compare a share with the index on the same basis;
2. read a financial statement and compute EPS and P/E with every input in one currency and dated,
   and check the result against an independent figure;
3. build a small DCF in Python (free cash flow, WACC, terminal value, value per share) and a
   sensitivity table, checking each step with `assert` against a value known in advance;
4. read a valuation from an Excel workbook by label, explain what a cached value is, and write
   results back to a workbook;
5. specify a coding task for an AI assistant and verify what comes back (AI session 1).

**Run sheet.**

| Time | Min | Type | Content |
|---|---|---|---|
| 09:00 | 15 | O | Quiz on Day 1 (`read_csv`, `loc`, `pct_change`, importing your own module, a Git branch). Outcomes. From today AI assistants are allowed with disclosure |
| 09:15 | 10 | W | Notebook 1, sections 1 and 2: the data, selecting by date |
| 09:25 | 10 | W | Notebook 1, section 3: missing values, alignment, `assert` |
| 09:35 | 15 | L 6, W 9 | Notebook 1, section 4: two kinds of closing price; what yfinance returns by default; which series for which job |
| 09:50 | 15 | W | Notebook 1, sections 5 and 6: cumulative return two ways, `np.isclose`; relative performance is a ratio; the unfair comparison. Daily returns, volatility and rebasing to 100 are Day 1 recap: run the cells, do not re-teach |
| 10:05 | 5 | W | Notebook 1, section 7, first two code cells only: `resample("ME").last()` |
| 10:10 | 15 | H | Notebook 1, exercises 1 and 2 |
| 10:25 | 5 | B | |
| 10:45 | 17 | L 3, W 14 | Notebook 2, sections 1 to 3: where fundamentals come from; reading an income statement; never assume a row exists; `.get()` |
| 11:02 | 8 | W | Notebook 2, section 4: EPS and P/E for CBA |
| 11:10 | 15 | W | Notebook 2, section 5: the BHP currency trap, the exchange rate, which rate, reconciling with an independent source. Market capitalisation and enterprise value in 3 minutes |
| 11:25 | 6 | L | Notebook 2, section 6: trailing and forward; `raise`; "not meaningful" |
| 11:31 | 5 | W | Notebook 2, section 9: `ratios.py` and one labelled table |
| 11:36 | 12 | H | Notebook 2, exercises 2 and 3 (P/E at a lower price; book value per share of BHP in AUD) |
| 11:48 | 22 | L 5, W 17 | Notebook 3, sections 1 to 3: what a DCF is; inputs in one place; forecasting free cash flow |
| 12:10 | 8 | W | Notebook 3, section 4: the discount rate |
| 12:18 | 12 | B | |
| 13:30 | 23 | W | Notebook 3, sections 5 to 7: discounting, terminal value, enterprise value to value per share |
| 13:53 | 10 | W | Notebook 3, section 8: the sensitivity table (not "The reverse question") |
| 14:03 | 8 | H | Notebook 3, exercise 1 (a 13% margin) |
| 14:11 | 5 | L | Notebook 3, section 10: from value today to a price target, implied return, rating |
| 14:16 | 15 | W 10, L 5 | Notebook 4, sections 1 to 3: reading by label; cached values and the file nothing has calculated |
| 14:31 | 10 | L | Notebook 6, section 1 (what a report contains) and the instructor's demonstration of section 8 "The same report in one call", with the PDF opened |
| 14:41 | 4 | B | |
| 14:45 | 15 | LAB | Day 2 Lab 1 (new): a bear case for Kurrajong, from inputs to report. Starts before the break |
| 15:15 | 20 | LAB | Day 2 Lab 1, continued |
| 15:35 | 50 | AI | AI session 1: specify and verify |
| 16:25 | 17 | O | Assessed team task: `task_sheet.ipynb` sections 1 and 4 to 11; teams formed; each team's leader creates the repository; workstreams allocated |
| 16:42 | 3 | B | |
| 16:45 | 15 | O | Wrap-up and exit ticket |

**Totals (minutes).** O 47 (opening 15, task briefing 17, wrap-up 15); L 40; W 159; H 35; LAB 35;
AI 50; B 24. Total 390.

**If the day runs late, cut in this order:** notebook 1 section 7 (5); notebook 2 section 9 (5);
notebook 4 sections 1 to 3 (15; the lab still writes and reads a workbook).

**Section decisions.**

| Notebook and section | Decision | Note |
|---|---|---|
| 1, sections 1 to 6 | W (section 4 part L) | |
| 1, section 7 "Changing frequency with `resample`", first part | W | Days 4 and 5 use `resample("ME")` and `resample("YE")` |
| 1, section 7 "Monthly returns", "Calendar-year returns" | AFTER | |
| 1, section 8 "A first rolling window" | AFTER | `rolling` is taught in class on Day 4 (FM_momentum notebook 1 section 5) |
| 1, exercises 1 and 2 | H | |
| 1, exercises 3 to 5 | AFTER | Exercises 4 and 5 need the after-class sections 7 and 8 |
| 2, sections 1 to 6 | W (sections 1 and 6 L) | |
| 2, section 7 "Dividend yield over twelve months" (with franking) | AFTER | Needed for the assessed task's key ratios; say so in the heading note |
| 2, section 8 "ROA and ROE" | AFTER | As above |
| 2, section 9 "From cells to `ratios.py`" | W | The labelled table must be rebuilt so that Part A does not use the dividend and ROE figures (see B.7) |
| 2, exercises 2 and 3 | H | |
| 2, exercises 1, 4 and 5 | AFTER | |
| 3, sections 1 to 8 (not "The reverse question") | W (section 1 L) | |
| 3, section 8 "The reverse question" | AFTER | Day 3 solves the same kind of question with `brentq` |
| 3, section 9 "Using AI well" | AI | Becomes the core of AI session 1; a two-line pointer stays |
| 3, section 10 "From value today to a price target" | L | Its last cell uses `grid_values` from "The reverse question"; fix (B.7) |
| 3, section 11 "The module" | AFTER | One sentence in class |
| 3, exercise 1 | H | |
| 3, exercises 2 to 5 | AFTER | |
| 4, sections 1 to 3 | W, L | |
| 4, section 4 "Python reproduces the workbook" | AFTER | The lab does a short version: write, read back, compare |
| 4, section 5 "Writing to Excel" | LAB | Used in the lab, steps 4 and 5; the section stays as reference |
| 4, section 6 "A CSV with dates: price targets" | AFTER | Needed for the assessed task |
| 4, section 7 "A table from the web, politely" | AFTER | Needed for the assessed task |
| 4, all exercises | AFTER | |
| 5, whole notebook (already optional) | AFTER | Designated extension notebook; for the team member who takes the layout workstream |
| 6, section 1 and section 8 "The same report in one call" | L (demonstration) | The instructor runs the whole notebook before class and shows these two parts |
| 6, sections 2 to 7, 8 "The pages, step by step", 9, 10 | AFTER | The reference for the assessed task. Section 10 is summarised in the task briefing |
| 6, all exercises | AFTER | |
| `task_sheet.ipynb` | O | 17 minutes of briefing in class; the task itself is done after the course (see G.3, question 1) |

**Restructured outlines.** Notebooks 1 to 4 and 6 need physical restructuring; notebook 5 needs
only its "optional" label changed to "Going further: extension notebook".

- **Notebook 1.** Part A: Before you start; 1 The data; 2 Selecting by date; 3 Missing values and
  alignment; `assert`; 4 Two kinds of closing price; 5 Returns; 6 Rebasing and relative
  performance; 7 Month-end prices with `resample` (the present first two code cells of section 7).
  Your turn, in class: exercises 1 and 2. Going further: G1 Monthly and calendar-year returns;
  G2 A first rolling window. Your turn, after class: exercises 3 to 5. Recap. Next.
- **Notebook 2.** Part A: Before you start; 1 Where fundamentals come from; 2 Reading an income
  statement; 3 Company information is a dictionary; 4 EPS and P/E; 5 Currency: the BHP trap;
  6 Trailing and forward P/E, `raise`, "not meaningful"; 7 From cells to `ratios.py` (present
  section 9, with a table of EPS, P/E, market capitalisation and enterprise value only). Your turn,
  in class: exercises 2 and 3. Going further: G1 Dividend yield over twelve months and franking;
  G2 ROA and ROE; G3 The full labelled table (adds the dividend and return rows); G4 The pattern to
  avoid. Your turn, after class: exercises 1, 4 and 5. Recap. Next.
- **Notebook 3.** Part A: Before you start; 1 What a DCF is; 2 Inputs in one place; 3 Forecasting
  free cash flow; 4 The discount rate; 5 Discounting the forecast; 6 Terminal value; 7 From
  enterprise value to value per share; 8 Sensitivity table; 9 From value today to a price target.
  Your turn, in class: exercise 1. Going further: G1 The reverse question; G2 The module. Your
  turn, after class: exercises 2 to 5. Recap. Next. The "Using AI well" section moves to
  `ai_session/AI_1_specify_and_verify.ipynb`.
- **Notebook 4.** Part A: Before you start; 1 Excel and pandas; 2 Reading by label; 3 Cached
  values, not formulas. Going further: G1 Python reproduces the workbook; G2 Writing to Excel;
  G3 A CSV with dates: price targets; G4 A table from the web, politely. Your turn, after class:
  exercises 1 to 5. Recap. Next. Add a note at the top of G3 and G4: "Your team needs this for the
  assessed task."
- **Notebook 6.** No reordering of cells. Add a first cell: "In class the instructor shows
  sections 1 and 8. Work through the rest when your team builds its report." Move section 10 "How
  this maps to the assessed task" to directly after section 1.

**Sacrificed, and why.** (1) The step-by-step building of the PDF (notebook 6 sections 3 to 8 and
all of notebook 5). C13 already says the PDF is the output and not the subject; in class it becomes
a 10-minute demonstration and the last step of the lab. (2) Tables from the web and the dated CSV
(notebook 4 sections 6 and 7), dividend yield, franking, ROA and ROE (notebook 2 sections 7 and 8).
These are needed for the assessed task and are well suited to self-study with the notebook open;
the currency trap and the DCF were judged the better use of the room.

### B.2 Day 3: FM_yield_curve (classes, and a curve built from market yields)

**Outcomes.** By 17:00 a participant can:

1. say what basis a quoted rate is on, and move between a yield, a discount factor, a zero rate
   and a forward rate;
2. write a small class (`__init__`, `self`, a method, `__repr__`, a `raise`) and a child class that
   inherits from it, and read the course's `CashFlows`, `BankBill` and `Bond` classes;
3. find a yield from a price numerically with `scipy.optimize.brentq`, and confirm it by repricing;
4. bootstrap a zero curve from bills and bonds with `YieldCurve`, and check that it reprices every
   input;
5. measure interest-rate risk by bumping the curve (DV01, duration), and write a `pytest` test
   before the code it tests (AI session 2).

**Run sheet.**

| Time | Min | Type | Content |
|---|---|---|---|
| 09:00 | 15 | O | Quiz on Day 2 (adjusted close, the currency trap, terminal value, `assert`). Outcomes |
| 09:15 | 24 | W 18, L 6 | Notebook 1: section 1 (the same 4.80%); section 2 (the bank bill, checking with `assert`, from price back to yield); section 4 (continuous compounding, L); "The three conventions this week" (L); section 6 (discount factors) |
| 09:39 | 5 | H | Notebook 1, exercise 2 (the yield of a bill at 98.80) |
| 09:44 | 19 | W 13, L 6 | Notebook 2: section 1 (zero rates); section 3 (forward rates, to the end of the first worked example); section 4 (interpolation: the idea and one call of `exp_interp`, L) |
| 10:03 | 27 | W | Notebook 3, sections 1 to 4: objects you already use; the problem classes solve; the smallest class; methods and `self` |
| 10:45 | 12 | W | Notebook 3, sections 5 and 6: `__repr__`; rejecting bad input with `raise` |
| 10:57 | 20 | H | Notebook 3, exercises 1 to 3 (the `Holding` class) |
| 11:17 | 12 | W 8, L 4 | Notebook 3, sections 8 to 10: `CashFlows` in three steps (run, do not type); a function that takes an object; the class lives in a module |
| 11:29 | 28 | W | Notebook 4, sections 1 to 3: inheritance and `super().__init__()`; overriding and the finished `BankBill`; a coupon bond and one check of its price |
| 11:57 | 15 | W | Notebook 4, section 4: yield from price with `brentq`. Participants write the price-gap function themselves; "When the bracket is wrong" |
| 12:12 | 8 | L | Notebook 4, sections 5 and 6: polymorphism; a `Portfolio` (demonstration) |
| 12:20 | 10 | B | |
| 13:30 | 30 | LAB | Day 3 Lab 1: a corporate bond class (`FM_yield_curve_lab01`, steps 0 to 3; step 4 is for fast finishers) |
| 14:00 | 20 | W 16, H 4 | Notebook 5: section 2 (`ZeroCurve` from the module and its rules (a) to (f), as a demonstration); sections 4 and 5 (PV and NPV of cash flows and of an instrument); exercise 2 |
| 14:20 | 30 | L 3, W 27 | Notebook 6: section 1 (the problem); section 2 (bills); section 3 (the first bond, by hand); section 5 (`YieldCurve`); section 6 (checking the curve); section 8 (the Reserve Bank of Australia curve: load the prepared inputs, bootstrap, read the curve) |
| 14:50 | 10 | B | |
| 15:15 | 27 | W 18, L 9 | Notebook 7: section 1 (bumping the curve); section 2 (DV01, and DV01 adds up); section 3 (duration); section 5 (Silicon Valley Bank, L) |
| 15:42 | 55 | AI | AI session 2: tests first, and context. Its first 15 minutes are notebook 7 section 6, "From `assert` to `pytest`" |
| 16:37 | 8 | B | |
| 16:45 | 15 | O | Wrap-up and exit ticket |

**Totals (minutes).** O 30; L 36; W 182; H 29; LAB 30; AI 55; B 28. Total 390.

**If the day runs late, cut in this order:** notebook 6 section 8 (7); notebook 7 section 3 (6);
notebook 4 sections 5 and 6 (8). Do not cut the lab or the AI session.

**Section decisions.**

| Notebook and section | Decision | Note |
|---|---|---|
| 1, sections 1, 2, 6 | W | |
| 1, section 3 "Compounding m times a year and the effective annual rate" | AFTER | Finance participants know it; the bond formula on Day 3 restates what it needs |
| 1, section 4 "Continuous compounding" | L | |
| 1, section 5 "Converting between bases", except "The three conventions this week" | AFTER | "The three conventions this week" moves into Part A |
| 1, section 7 "Saving the functions" | AFTER | One sentence in class: the functions are in `rate_tools.py` |
| 1, exercise 2 | H | |
| 1, exercises 1, 3, 4, 5 | AFTER | |
| 2, section 1 "Zero rates" | W | |
| 2, section 2 "Rates for back-to-back periods" | AFTER | Section 3's worked example uses its variable `rate_2y_to_5y`; fix (B.7) |
| 2, section 3 "Forward rates", first part | W | |
| 2, section 3 "The forward rate between each pair of neighbouring nodes" | AFTER | |
| 2, section 4 "Between the nodes: interpolation" | L | |
| 2, sections 5 and 6 (plots; the two ends of the curve) | AFTER | The rules reappear on the `ZeroCurve` class in notebook 5 section 2 |
| 2, all exercises | AFTER | Exercise 5 (a forward bill) is the lead-in to Day 3 Lab 2 |
| 3, sections 1 to 6 | W | |
| 3, section 7 "Attributes or methods? What Python does" | AFTER | |
| 3, sections 8 to 10 | W, L | Skip "Printing a numbered list with `enumerate`", "Looking up a maturity that is not there" and "A caution: exact matches and floats" in class (AFTER) |
| 3, exercises 1 to 3 | H | |
| 3, exercises 4 and 5 | AFTER | |
| 4, sections 1 to 4 (not "Step 3: `set_price` inside the class") | W | In section 3, one check of the price in class ("The link to week 1"); the other two are AFTER |
| 4, "Step 3: `set_price` inside the class" | AFTER | |
| 4, sections 5 and 6 | L | |
| 4, section 7 "From the notebook to the module, and two names for one class" | AFTER | The lab uses the module's classes; one sentence in class on the two names |
| 4, section 8 "Simplifications we are making" | AFTER | |
| 4, all exercises | AFTER | Exercise 3 (`brentq`) is done inside the walk-through of section 4 |
| 5, section 1 "A first curve class" | AFTER | Section 2 uses its variable `teaching_maturities`; fix (B.7) |
| 5, section 2, rules (a) to (f) | W (demonstration) | |
| 5, section 2 "Accumulation factors", "Forward rates"; section 3 "Plotting the curve" | AFTER | |
| 5, sections 4 and 5 | W | |
| 5, sections 6 and 7 (a portfolio; what the class hides) | AFTER | |
| 5, exercise 2 | H | |
| 5, exercises 1, 3, 4, 5 | AFTER | Exercise 4 (`ForwardBankBill`) is the first step of Day 3 Lab 2 |
| 6, sections 1 to 3 | L, W | |
| 6, section 4 "The second bond, and the pattern" | AFTER | Section 5 uses `bond_18m` and the curve built here; fix (B.7) |
| 6, sections 5 and 6 | W | |
| 6, section 7 "What the simple bootstrap cannot do" | AFTER | |
| 6, section 8 "A curve from Reserve Bank of Australia data" | W | Use the committed `bootstrap_inputs_2026-12-16.csv`; "From published yields to bootstrap inputs" is AFTER except its last step |
| 6, sections 9 to 11 (par, zero and forward; the general bootstrap; simplifications) | AFTER | |
| 6, all exercises | AFTER | |
| 7, sections 1 to 3 | W | |
| 7, section 4 "How good is the rule of thumb? (optional)" | AFTER | |
| 7, section 5 "Episode: Silicon Valley Bank, March 2023" | L | |
| 7, section 6 "From `assert` to `pytest`" | AI | Taught as the first 15 minutes of AI session 2 |
| 7, section 7 "Using AI well" | AI | Becomes the core of AI session 2 |
| 7, all exercises | AFTER | Exercise 5 is done in AI session 2 |
| `class_reference.md` | Reference | Shown once, at 11:17 |

**Restructured outlines.** All seven notebooks need restructuring. Notebooks 1 and 2 should be
**merged** into one in-class notebook, because together they are 45 minutes of class time and the
merge removes two "Before you start" and "Recap" passes.

- **Notebook 1 (merged), `1_rates_discount_factors_and_forwards.ipynb`.** Part A: Before you
  start; 1 The same 4.80% is not the same 4.80%; 2 Simple interest and the bank bill;
  3 Continuous compounding; 4 The three conventions today; 5 Discount factors; 6 Zero rates: one
  rate for each maturity; 7 Forward rates; 8 Between the nodes: interpolation. Your turn, in class:
  present notebook 1 exercise 2. Going further: G1 Compounding m times a year and the effective
  annual rate; G2 Converting between bases; G3 Rates for back-to-back periods; G4 The forward rate
  between each pair of nodes; G5 Plotting the curve; G6 The two ends of the curve; G7 Saving the
  functions. Your turn, after class: the other nine exercises. Recap. Next. The file names
  `1_rates_and_compounding.ipynb` and `2_zero_rates_forwards_and_interpolation.ipynb` disappear;
  later notebooks are **not** renumbered (see G.2, decision 6), so the sequence runs 1, 3, 4, 5,
  6, 7 with a one-line note in the README.
- **Notebook 3.** Part A: sections 1 to 6; 7 Building `CashFlows` (present sections 8 and 9 without
  the three subsections named above); 8 A function that takes an object; the class lives in a
  module. Your turn, in class: exercises 1 to 3. Going further: G1 Attributes or methods;
  G2 `enumerate`, a missing maturity, and exact matches on floats. After class: exercises 4 and 5.
- **Notebook 4.** Part A: 1 Inheritance; 2 Overriding, and finishing `BankBill`; 3 A coupon bond;
  4 Yield from price: solving numerically; 5 Polymorphism; 6 Composition: a `Portfolio`. Going
  further: G1 Checking the price three ways; G2 `set_price` inside the class; G3 From the notebook
  to the module, and two names for one class; G4 Simplifications. After class: exercises 1 to 5.
- **Notebook 5.** Part A: 1 `ZeroCurve` and its six rules; 2 Valuing a list of cash flows; 3 PV and
  NPV of an instrument. Your turn, in class: exercise 2. Going further: G1 A first curve class
  (why a class at all); G2 Accumulation factors and forward rates; G3 Plotting the curve; G4 A
  portfolio; G5 What the class hides. After class: exercises 1, 3, 4, 5.
- **Notebook 6.** Part A: 1 The problem; 2 Bills; 3 The first bond, by hand; 4 `YieldCurve`: a
  curve that builds itself; 5 Checking the curve; 6 A curve from Reserve Bank of Australia data.
  Going further: G1 The second bond, and the pattern; G2 What the simple bootstrap cannot do;
  G3 From published yields to bootstrap inputs; G4 Par, zero and forward; G5 The general bootstrap;
  G6 Simplifications. After class: exercises 1 to 5.
- **Notebook 7, renamed in its title only to "7. Duration and DV01".** Part A: 1 What if rates
  rise?; 2 DV01; 3 Duration; 4 Episode: Silicon Valley Bank. Going further: G1 How good is the rule
  of thumb? After class: exercises 1 to 4. Sections 6 and 7 and exercise 5 move to
  `ai_session/AI_2_tests_first_and_context.ipynb`. The file name stays
  `7_duration_dv01_and_testing.ipynb` so that links do not break.

**Sacrificed, and why.** (1) The detail of rates (conversion between bases, back-to-back periods,
plots of the three curves, par against zero against forward). The participants are finance people;
the day's scarce resource is time on classes, which are new to all of them. (2) Two of the three
existing labs (forward bills with an extended bootstrap; the hedge method) become after-class
extensions: each needs 60 minutes or more. (3) Building the curve class and the general bootstrap
by hand: in class the participants use `ZeroCurve` and `YieldCurve` and read their rules, after
having written `Holding` and a child class themselves. This keeps the review's decision 1 ("OOP is
the method, a bootstrapped curve is the product") at the cost of depth on the product.

**ADDENDUM to B.2 (24 December 2026): the amended Day 3 run sheet.** Added after the independent
verification of the Day 3 refit. It replaces the run sheet, the totals and the cut order above for
the taught day; the rest of B.2 stands as the record of the plan. Notebook numbers here are the
**new** ones (1 to 6): the plan's 1 and 2 are now 1, and its 3, 4, 5, 6 and 7 are now 2, 3, 4, 5
and 6. Why it changed: notebook 4 section 1 moved before lunch, the lab needs 35 minutes, and short
hands-on steps were added so that participants never go much longer than 30 minutes without typing something.

| Time | Min | Type | Content |
|---|---|---|---|
| 09:00 | 15 | O | Quiz on Day 2. Outcomes |
| 09:15 | 24 | W 18, L 6 | Notebook 1, sections 1 to 5 |
| 09:39 | 5 | H | Notebook 1, exercise 1 |
| 09:44 | 19 | W 11, L 6, H 2 | Notebook 1, sections 6 to 8, ending with a hands-on interpolation |
| 10:03 | 27 | W | Notebook 2, sections 1 to 4 |
| 10:45 | 9 | W | Notebook 2, sections 5 and 6 |
| 10:54 | 21 | H | Notebook 2, exercises 1 to 3 (the `Holding` class) |
| 11:15 | 13 | W 9, L 4 | Notebook 2, sections 7 and 8 |
| 11:28 | 25 | W 23, H 2 | Notebook 3, sections 1 to 3, with a hands-on bill |
| 11:53 | 15 | W 10, H 5 | Notebook 3, section 4 (participants write the price-gap function) |
| 12:08 | 8 | L | Notebook 3, sections 5 and 6 |
| 12:16 | 3 | B | |
| 12:19 | 11 | W | Notebook 4, section 1 (`ZeroCurve` and its six rules, a demonstration) |
| 13:30 | 35 | LAB | Day 3 Lab 1, steps 0 to 3 |
| 14:05 | 13 | W | Notebook 4, sections 2 and 3 |
| 14:18 | 4 | H | Notebook 4, exercise 1 |
| 14:22 | 20 | L 3, W 17 | Notebook 5, sections 1 to 5 |
| 14:42 | 5 | H | Notebook 5, end of section 5: participants bootstrap a curve themselves |
| 14:47 | 9 | W | Notebook 5, section 6 |
| 14:56 | 4 | B | |
| 15:15 | 30 | W 21, L 6, H 3 | Notebook 6, sections 1 to 4, with a hands-on DV01 |
| 15:45 | 60 | AI | AI session 2: section 1 (14), section 2 (10, participants write a test before any code exists), exercise A (18), exercise B (10), agent demonstration (8) |
| 16:45 | 15 | O | Wrap-up and exit ticket |

**Amended totals (minutes).** O 30; L 33; W 178; H 47; LAB 35; AI 60; B 7. Total 390. The buffer is
well below the 22 to 34 minutes of A.4, so the cut order matters.

**Amended cut order:** notebook 5 section 6 (9); notebook 6 section 3 (6); the balance-sheet
illustration in notebook 6 section 4 (3); notebook 3 section 5 (4). Notebook 3 section 6 is no longer
on the list, because Lab 1 uses `Portfolio`. Do not cut the lab, the hands-on steps or the AI session.

**SECOND ADDENDUM to B.2 (24 December 2026, after the second verification of the Day 3 refit): the
final Day 3 run sheet.** It replaces the run sheet, the totals and the cut order of the addendum
above. Notebook numbers are the new ones (1 to 6). Why it changed: the second verification found that
7 minutes of buffer were too few, with none in Blocks 1 and 4. Nine passages that nothing later in
class depends on moved from Part A to Part B: notebook 1, the chart in section 3 (now G1), and "A slip
to avoid" with the factor charts in section 5 (G8); notebook 2, the deliberate error in section 7
(G2); notebook 3, the solver-against-formula check in section 4 (G5) and the polymorphism
demonstration in section 5 (G6; the heading and a definition stay in class); notebook 5, the forward
chart and "Reading the curve" in section 6 (G4); notebook 6, the zero-shift check and two-curve chart
in section 1 (G2), "DV01 adds up" in section 2 (G3) and the balance-sheet illustration in section 4
(G4).

| Time | Min | Type | Content |
|---|---|---|---|
| 09:00 | 15 | O | Quiz on Day 2. Outcomes |
| 09:15 | 20 | W 15, L 5 | Notebook 1, sections 1 to 5 |
| 09:35 | 5 | H | Notebook 1, exercise 1 |
| 09:40 | 19 | W 11, L 6, H 2 | Notebook 1, sections 6 to 8, ending with a hands-on interpolation |
| 09:59 | 27 | W | Notebook 2, sections 1 to 4 |
| 10:26 | 4 | B | |
| 10:45 | 9 | W | Notebook 2, sections 5 and 6 |
| 10:54 | 21 | H | Notebook 2, exercises 1 to 3 (the `Holding` class) |
| 11:15 | 11 | W 7, L 4 | Notebook 2, sections 7 and 8 |
| 11:26 | 25 | W 23, H 2 | Notebook 3, sections 1 to 3, with a hands-on bill |
| 11:51 | 13 | W 8, H 5 | Notebook 3, section 4 (participants write the price-gap function) |
| 12:04 | 5 | L | Notebook 3, sections 5 and 6 |
| 12:09 | 11 | W | Notebook 4, section 1 (`ZeroCurve` and its six rules, a demonstration) |
| 12:20 | 10 | B | If not needed, go on into notebook 4, section 2 |
| 13:30 | 35 | LAB | Day 3 Lab 1, steps 0 to 3 |
| 14:05 | 13 | W | Notebook 4, sections 2 and 3 |
| 14:18 | 4 | H | Notebook 4, exercise 1 |
| 14:22 | 20 | L 3, W 17 | Notebook 5, sections 1 to 5 |
| 14:42 | 5 | H | Notebook 5, end of section 5: participants bootstrap a curve themselves |
| 14:47 | 7 | W | Notebook 5, section 6 |
| 14:54 | 6 | B | |
| 15:15 | 22 | W 16, L 3, H 3 | Notebook 6, sections 1 to 4, with a hands-on DV01 |
| 15:37 | 60 | AI | AI session 2: section 1 (14), section 2 (10, participants write a test before any code exists), exercise A (18), exercise B (10), agent demonstration (8) |
| 16:37 | 8 | B | |
| 16:45 | 15 | O | Wrap-up and exit ticket |

**Final totals (minutes).** O 30; L 26; W 164; H 47; LAB 35; AI 60; B 28 (4, 10, 6 and 8 by block).
Total 390. The buffer is inside the 22 to 34 minutes of A.4. Lecture is below the 36 to 56 of A.1.
In-class minutes by notebook: 44, 68, 43, 28, 32 and 22, and 60 for the AI session.

**Final cut order:** notebook 5 section 6 (7); notebook 6 section 3 (6). Do not cut notebook 3 section
6 (Lab 1 uses `Portfolio`), the lab, the hands-on steps or the AI session.

**Outcomes.** All five Day 3 outcomes are still delivered in class: 1 in notebook 1, sections 1 to 8;
2 in notebook 2, exercises 1 to 3, notebook 3, sections 1 to 3, and Lab 1; 3 in notebook 3, section 4;
4 in notebook 5, sections 4 to 6; 5 in notebook 6, sections 1 to 3, and AI session 2, section 2.

**Elsewhere in this plan.** These figures also stand in place of the Day 3 row and the totals of B.6,
the Day 3 slot in D.2 (13:30, now 35 minutes) and the time in the heading of E.5 (now 15:37, 60
minutes). Those sections were left as written.

### B.3 Day 4: FM_momentum (backtesting done properly)

*Amended by `course_review/run_sheets/Day4_run_sheet.md` and its addendum, which win where they differ.*

**Outcomes.** By 17:00 a participant can:

1. turn a rule in words into a signal with `shift` and `rolling`, and a signal into a position with
   the one-day lag, and recognise look-ahead bias from its result;
2. say what momentum is (three different ideas), what the long-run evidence is, and why a universe
   of today's index members biases a test;
3. measure a strategy: CAGR, volatility, Sharpe ratio, maximum drawdown, the number of trades and
   the effect of costs, against a benchmark an investor could have held;
4. read a regression of strategy returns on the market (alpha, beta, standard errors) and explain
   the 2009 momentum crash with it;
5. delegate a coding task to an agent with a written specification and acceptance tests, and review
   what it produced (AI session 3).

**Run sheet.**

| Time | Min | Type | Content |
|---|---|---|---|
| 09:00 | 15 | O | Quiz on Day 3 (`self`, inheritance, `brentq`, what a bootstrap must reprice). Outcomes |
| 09:15 | 40 | W | Notebook 1: section 1 (loading; "One series to work on"); section 2 ("Moving a date by months", "Rows are not days, and not months"); section 3 (returns three ways; which one today); section 4 (`shift`); section 5 (`rolling`, a moving average, rolling highs); section 7(a) (two calendars); section 8 ("One chart" with `fig, ax`); section 9 (from returns to an equity curve) |
| 09:55 | 8 | H | Notebook 1, exercises 1 and 2 |
| 10:03 | 27 | W | Notebook 2, sections 1 to 4: the rule in words and a picture; conditions; from conditions to a signal (events and states); from signal to position: who knew what, and when |
| 10:45 | 26 | W | Notebook 2, sections 5 to 7 and 9: strategy returns and the equity curve; the same backtest without the lag; counting trades; the same thing as functions, with the check by hand |
| 11:11 | 12 | H | Notebook 2, exercises 1 and 3 (the rule on BHP; `lag=2`) |
| 11:23 | 20 | L | Notebook 3 as slides: section 2 (three ideas); section 3 (the design, the skip month, the factor, growth of 1 dollar, the t-statistic, has it lasted); section 5 (short selling, a long/short book); section 7 (how a backtest misleads). Exercise 1 as a show of hands |
| 11:43 | 32 | W | Notebook 4: section 1 (the data); section 3 (one formation window: the formation return, winners and losers); section 4 (two portfolios); section 6(a) (survivorship) and 6(b) (the benchmark); section 7 (one function); section 8 (what did we find?) |
| 12:15 | 15 | B | |
| 13:30 | 40 | LAB | Day 4 Lab 1: buying the dip (`Lab/Simple_Strategy.ipynb`, steps 0 to 5) |
| 14:10 | 37 | W | Notebook 6: the two running examples; sections 1 to 5 (total return is not enough, CAGR, volatility, the Sharpe ratio, drawdown); section 6 (one table); section 7 (costs; "A strategy that trades once a year"). Not "The break-even cost" |
| 14:47 | 6 | L | Notebook 5 in two results: "Fingerprints" (113 results of exactly zero) and "2,388 results are not 2,388 observations". The instructor shows the two charts from the executed notebook |
| 14:53 | 7 | B | |
| 15:15 | 28 | L 14, W 14 | Notebook 7: section 1 (the question); section 2 (beta by hand, then SciPy); section 3 (reading the output); section 4(a) (a fund that is 1.5 times the market); section 6 (the 2009 crash: the fall, the rebound, the book's beta, the drawdown); section 8 (before you believe a backtest) |
| 15:43 | 55 | AI | AI session 3: delegating to an agent |
| 16:38 | 7 | O | Assessment briefing: `Assessment/assignment.ipynb`, the task and its rules |
| 16:45 | 15 | O | Wrap-up and exit ticket |

**Totals (minutes).** O 37; L 40; W 176; H 20; LAB 40; AI 55; B 22. Total 390.

**If the day runs late, cut in this order:** notebook 7 section 2 "by hand" (use `bt.alpha_beta`
directly, saves 5); notebook 6 section 7 (6); notebook 4 section 7 (3).

**Section decisions.**

| Notebook and section | Decision | Note |
|---|---|---|
| 1, section 1 (not "Live data (optional)") | W | |
| 1, section 2 "Slicing by date" | AFTER | Taught on Day 2 (FM_equity_research notebook 1 section 2) |
| 1, section 2 "Moving a date by months", "Rows are not days, and not months" | W | |
| 1, sections 3, 4, 5 | W | |
| 1, section 6 `ewm` | AFTER | The assessed task's MACD option needs it; say so in its heading note |
| 1, section 7(a) | W | |
| 1, section 7(b) "Arithmetic aligns too" | AFTER | |
| 1, section 8 "One chart" | W | |
| 1, section 8 "Two panels", "A log axis", "Markers" | AFTER | |
| 1, section 9 | W | |
| 1, exercises 1 and 2 | H | |
| 1, exercises 3 to 5 | AFTER | |
| 2, sections 1 to 7 | W | The core of the day; nothing is cut |
| 2, section 8 "Price chart with buy and sell markers" | AFTER | |
| 2, section 9 (not "A function that refuses to look ahead") | W | |
| 2, section 9 "A function that refuses to look ahead"; section 10 | AFTER | Section 10 is read aloud in one minute |
| 2, exercises 1 and 3 | H | |
| 2, exercises 2, 4, 5 | AFTER | |
| 3, sections 2, 3, 5, 7 | L | The notebook exports as slides (`jupyter nbconvert --to slides`) |
| 3, sections 1 and 8 (already optional), 4, 6, 9 | AFTER | Section 9 is the reference list |
| 3, exercise 1 | L (show of hands) | |
| 3, exercises 2 to 5 | AFTER | |
| 4, section 1 (not "Adjusted prices are not the prices that traded") | W | |
| 4, section 2 "Where the list came from (optional)" | AFTER | |
| 4, section 3 (not "A picture of the formation window"), section 4 | W | |
| 4, section 5 "The chart the original notebook drew" and its two subsections | AFTER | Later cells use `benchmarks`, `benchmark_value`, `long_return` and `long_short_return` from the skipped cells; fix (B.7) |
| 4, section 6(a), 6(b) | W | |
| 4, section 6(c), 6(d) | AFTER | |
| 4, sections 7 and 8 | W | |
| 4, all exercises | AFTER | |
| 5, whole notebook | AFTER, with a 6-minute L of two results | Designated extension notebook |
| 6, sections 1 to 6 (not "The chained momentum strategy") | W | |
| 6, section 6 "The chained momentum strategy" | AFTER | It depends on notebook 5 |
| 6, section 7 (not "The break-even cost") | W | Its second cell uses `ndx_summary` from the chained-strategy cells; fix (B.7) |
| 6, section 7 "The break-even cost" | AFTER | |
| 6, section 8 "Using AI well" | AI | The four deliberately wrong `max_drawdown` functions move to AI session 3 as a review warm-up |
| 6, all exercises | AFTER | |
| 7, sections 1, 2, 3, 4(a), 6, 8 | L, W | |
| 7, section 4(b), 4(c), section 5 "An alpha that is really a bias", section 7 | AFTER | |
| 7, all exercises | AFTER | |
| `Lab/Simple_Strategy.ipynb`, steps 0 to 5 | LAB | Steps 6 and 7 are used in AI session 3 |
| `Assessment/assignment.ipynb` | O | 7 minutes; done after the course |

**Restructured outlines.**

- **Notebook 1.** Part A: Before you start; 1 Loading a price table; 2 Dates: moving by months;
  rows are not days; 3 Returns three ways; 4 `shift`; 5 `rolling`; 6 Alignment: two markets, two
  calendars; 7 One chart with `fig, ax`; 8 From returns to an equity curve. Your turn, in class:
  exercises 1 and 2. Going further: G1 Slicing by date (recap of Day 2); G2 Live data; G3 `ewm`;
  G4 Arithmetic aligns too; G5 Two panels, a log axis, markers. After class: exercises 3 to 5.
- **Notebook 2.** Part A: sections 1 to 7; 8 The same thing as functions (present section 9
  without its last subsection). Your turn, in class: exercises 1 and 3. Going further: G1 Price
  chart with buy and sell markers; G2 A function that refuses to look ahead; G3 What this result is
  and is not. After class: exercises 2, 4, 5.
- **Notebook 3.** Reorder so the four lecture sections come first: 1 What momentum is; 2 The
  evidence; 3 Short selling; 4 How a backtest misleads. Going further: G1 Where systematic
  strategies live; G2 Why might it exist?; G3 Indicators: trend-following or contrarian?; G4 A
  practitioner's version; G5 References.
- **Notebook 4.** Part A: 1 The data; 2 One formation window; 3 Two portfolios; 4 Was that a valid
  test? Survivorship and the benchmark; 5 The same thing as one function; 6 What did we find?
  Going further: G1 Adjusted prices are not the prices that traded; G2 Where the list came from;
  G3 A picture of the formation window; G4 The chart the original notebook drew, and the corrected
  chart; G5 The "cleaning" step; G6 One window, several choices. After class: exercises 1 to 5.
- **Notebook 5.** No reordering. Mark it "Going further: extension notebook" in its title cell and
  in the README, with the sentence "In class you saw two of its results; this is where they come
  from."
- **Notebook 6.** Part A: The two running examples; sections 1 to 5; 6 One table; 7 Costs. Going
  further: G1 A Sharpe ratio is an estimate (it may stay in Part A if time allows); G2 The chained
  momentum strategy; G3 The break-even cost. After class: exercises 1 to 5. "Using AI well" moves
  to `ai_session/AI_3_delegating_to_an_agent.ipynb`.
- **Notebook 7.** Part A: 1 The question; 2 Beta by hand, then with SciPy; 3 Reading the output;
  4 A fund that is 1.5 times the market; 5 The 2009 momentum crash; 6 Before you believe a
  backtest. Going further: G1 Notebook 4's winners; G2 The breakout rule against its own share;
  G3 An alpha that is really a bias; G4 What the crash teaches. After class: exercises 1 to 5.

**Sacrificed, and why.** (1) Notebook 5, "Repeated windows", in full. It is the most original
piece of the rebuilt week (a bug found from its fingerprints; overlapping results that are not
independent) and also the one that needs the most unbroken concentration. Six minutes of lecture
carry its two conclusions; the notebook is the first recommendation for after class. (2) About two
thirds of notebook 7: the regressions of the earlier notebooks' strategies and the "alpha that is
really a bias". The crash itself (C18) is kept. (3) `ewm`, charts with markers and the break-even
cost. The lab is kept at 40 minutes instead of its stated 90 by stopping after step 5.

### B.4 Day 5: FM_portfolio_optimisation

**Outcomes.** By 17:00 a participant can:

1. turn a price table into the inputs of a portfolio model (expected returns, covariance matrix),
   annualised, and say how uncertain the expected returns are;
2. compute the return and risk of a portfolio with `w @ mu` and `np.sqrt(w @ cov @ w)`, and explain
   what correlation does to a two-asset portfolio;
3. find minimum-variance and maximum-Sharpe portfolios with `scipy.optimize.minimize`, read
   `result.success`, and trace an efficient frontier with constraints;
4. show with a split sample why an in-sample optimum disappoints out of sample, and name three
   simple remedies;
5. plan a change with an AI agent before it writes code, and review its work as they would a
   colleague's (AI session 4).

**Run sheet.**

| Time | Min | Type | Content |
|---|---|---|---|
| 09:00 | 15 | O | Quiz on Day 4 (the lag, survivorship, drawdown, what beta is). Outcomes |
| 09:15 | 26 | L 8, W 18 | Notebook 1: section 1 (the question, L); section 2 (the data); section 3 (check and clean); section 4 ("Fact 2: simple returns add across assets"); section 5 (annualising; "How good is the estimate?", L) |
| 09:41 | 31 | W | Notebook 1: section 6 (NumPy for matrices: shapes, `axis=`, broadcasting, `@`, covariance by hand); section 7 (covariance and correlation); section 8 (a first portfolio, two routes); section 9 (into the module, 2 minutes) |
| 10:12 | 15 | H | Notebook 1, exercises 2 and 5 (the highest and lowest correlations; a 60/40 portfolio) |
| 10:27 | 3 | B | |
| 10:45 | 40 | L 5, W 35 | Notebook 2: section 1 (two assets, one formula, L); sections 2 to 6 (the function; the opportunity set; the minimum-variance weight; what correlation does; CBA and BHP); section 8 (the Sharpe ratio with a risk-free rate) |
| 11:25 | 8 | H | Notebook 2, exercise 2 (WES and WOW) |
| 11:33 | 21 | W 18, L 3 | Notebook 3: section 1 (N assets in matrix form, many portfolios at once, the functions); section 2 (what the theory assumes, L); section 4 (twelve assets: the feasible set by simulation) |
| 11:54 | 26 | W | Notebook 3: section 5 (an optimiser instead of luck: minimum variance); section 6 (maximum Sharpe; why these weights?) |
| 12:20 | 10 | B | |
| 13:30 | 25 | W 18, L 7 | Notebook 3: section 7 (how close does simulation get? one chart); section 8 (the efficient frontier); section 9 (a risk-free asset: the capital market line, L); section 10 (constraints change the answer) |
| 13:55 | 40 | LAB | Day 5 Lab 1 (rewritten): does a diversifier earn its place? |
| 14:35 | 18 | L 5, W 13 | Notebook 4: section 1 (the inputs are estimates); sections 2 to 4 (split the sample; two halves, two "optimal" portfolios; out of sample) |
| 14:53 | 7 | B | |
| 15:15 | 21 | W 8, L 13 | Notebook 4: section 5 ("One expected return at a time"; "Which input matters more?"); section 6 (simple remedies); section 7 (episode: when bonds stopped cushioning shares, L); section 8 (what a careful analyst does) |
| 15:36 | 55 | AI | AI session 4: plan first, then review like a colleague |
| 16:31 | 14 | B | The largest buffer of the course, on the fifth consecutive day |
| 16:45 | 15 | O | Wrap-up and exit ticket. Two-minute preview of Day 6 vocabulary (call, put, strike, expiry) |

**Totals (minutes).** O 30; L 41; W 167; H 23; LAB 40; AI 55; B 34. Total 390.

**If the day runs late, cut in this order:** notebook 3 section 7 (3); notebook 4 section 5 (6);
notebook 3 section 9 to a single chart (saves 4).

**Section decisions.**

| Notebook and section | Decision | Note |
|---|---|---|
| 1, sections 1 to 3 (not "The live route") | L, W | The "How good is the estimate?" cells use `n_returns` from the skipped cells of section 5, and section 9 uses `USE_LIVE_DATA` from the live route; fix (B.7) |
| 1, section 4 "Fact 1: log returns add across time (a recall)" | AFTER | Day 4 covered it |
| 1, section 4 "Fact 2" | W | |
| 1, section 5 (first cell), "How good is the estimate?" | W, L | |
| 1, section 5 "Arithmetic mean against compound growth" | AFTER | |
| 1, sections 6 to 9 | W | |
| 1, exercises 2 and 5 | H | |
| 1, exercises 1, 3, 4 | AFTER | |
| 2, sections 1 to 6, 8 | L, W | The slider cell in section 5 stays optional |
| 2, section 7 "From sums to matrices" | AFTER | Notebook 1 section 8 has already shown the matrix route |
| 2, exercise 2 | H | |
| 2, exercises 1, 3, 4, 5 | AFTER | |
| 3, sections 1, 2 | W, L | |
| 3, section 3 "Three assets: from curves to a region" | AFTER | It defines `mark_assets` and `mu_three`, which later in-class cells use; fix (B.7) |
| 3, sections 4 to 6 | W | The core of the day; nothing is cut |
| 3, section 7 (not "The top of the hill is flat") | W | |
| 3, section 7 "The top of the hill is flat" | AFTER | |
| 3, section 8 (not "What is in the frontier portfolios?") | W | |
| 3, section 8 "What is in the frontier portfolios?" | AFTER | |
| 3, sections 9 and 10 | L, W | |
| 3, section 11 "Adding diversifiers" | LAB | The lab does this first; the section stays as the written-up answer under "Going further" |
| 3, section 12 "Using AI well" | AI | Becomes the acceptance tests of AI session 4 |
| 3, section 13 "Going further (optional): closed forms" | AFTER | |
| 3, all exercises | AFTER | Exercise 3 (a 20% cap) is a lab step |
| 4, sections 1 to 4 | L, W | |
| 4, section 5 "One expected return at a time", "Which input matters more?" | W, L | |
| 4, section 5 "Many at once" | AFTER | Section 6 uses its `weights_trials_capped`; fix (B.7) |
| 4, sections 6 to 8 | W, L | |
| 4, all exercises | AFTER | Exercise 5 (a walk-forward test) is the first recommendation for after class |

**Restructured outlines.**

- **Notebook 1.** Part A: Before you start; 1 The question for today; 2 The data; 3 Check and
  clean; 4 Simple returns add across assets; 5 Annualising, and how good the estimate is; 6 NumPy
  for matrices; 7 Covariance and correlation; 8 A first portfolio; 9 Into the module. Your turn, in
  class: exercises 2 and 5. Going further: G1 The live route; G2 Log returns add across time;
  G3 Arithmetic mean against compound growth. After class: exercises 1, 3, 4.
- **Notebook 2.** Part A: sections 1 to 6; 7 The Sharpe ratio with a risk-free rate (present
  section 8). Your turn, in class: exercise 2. Going further: G1 From sums to matrices. After
  class: exercises 1, 3, 4, 5.
- **Notebook 3.** Part A: 1 N assets in matrix form; 2 What the theory assumes; 3 Twelve assets:
  the feasible set by simulation; 4 An optimiser instead of luck: minimum variance; 5 Maximum
  Sharpe; 6 How close does simulation get?; 7 The efficient frontier; 8 A risk-free asset: the
  capital market line; 9 Constraints change the answer. Going further: G1 Three assets: from
  curves to a region; G2 The top of the hill is flat; G3 What is in the frontier portfolios?;
  G4 Adding diversifiers (after the lab); G5 Closed forms. After class: exercises 1 to 5. "Using AI
  well" moves to `ai_session/AI_4_plan_then_review.ipynb`.
- **Notebook 4.** Part A: 1 The inputs are estimates; 2 Split the sample; 3 Two halves, two
  "optimal" portfolios; 4 Out of sample; 5 Perturb one input; 6 Simple remedies; 7 Episode: when
  bonds stopped cushioning shares; 8 What a careful analyst does. Going further: G1 Perturb many
  inputs at once. After class: exercises 1 to 5. Recap.

**Sacrificed, and why.** (1) The three-asset bridge from curves to a region, the closed forms and
the composition of the frontier portfolios: these deepen the picture but the optimiser is the tool
the participants will reuse (thread C15), so it keeps its full 26 minutes. (2) The Monte Carlo
perturbation of all the inputs at once; one perturbed input makes the point in 4 minutes.
(3) Arithmetic mean against compound growth. Day 5 gives up least: its self-study total was the
smallest of the five (6.75 hours).

### B.5 Day 6: FM_options, machine learning, and the AI capstone

*Amended by `course_review/run_sheets/Day6_run_sheet.md` and its addendum, which win where they differ.*

**Outcomes.** By 17:00 a participant can:

1. draw payoff and profit diagrams in code and use put-call parity to check a set of quotes;
2. price a European option with the Black-Scholes functions, explain each input, and check a price
   three ways; say why pricing uses the risk-free rate (from a one-step replication);
3. price the same option by Monte Carlo with a standard error, reproducibly;
4. back out an implied volatility with `brentq` and read a volatility smile from real quotes;
5. explain how a model learns from examples (data, parameters, loss, training, testing), show where
   a trained network fails, and relate that to why a language model can be fluent and wrong.

**Run sheet.**

| Time | Min | Type | Content |
|---|---|---|---|
| 09:00 | 15 | O | Quiz on Day 5 (what `minimize` needs, in-sample against out-of-sample). Outcomes |
| 09:15 | 24 | L 6, W 18 | Notebook 1: section 1 (a fund that wants insurance) and section 2 (vocabulary), L; section 3 (payoff at expiry with `np.maximum`); section 4 (profit is payoff less premium; all four positions); section 6 ("Protective put" only) |
| 09:39 | 11 | W 8, L 3 | Notebook 1, section 7: put-call parity (two portfolios with the same payoff; a put price from a call price; "When parity fails", L) |
| 09:50 | 8 | H | Notebook 1, exercise 2 (four quotes checked against parity) |
| 09:58 | 15 | L | Notebook 2, sections 1 and 2: one step with no interest (replication); one step with interest; what `p` is, and what it is not |
| 10:13 | 17 | W 14, L 3 | Notebook 3: section 1 (the formula you already have); section 2 (the assumptions, L); section 3 (`norm.cdf` only); section 4 (the formula, once, readably) |
| 10:45 | 28 | W 25, L 3 | Notebook 3: section 5 (reading `black_scholes.py`; one function for calls and puts); section 6 (price against the share price and against volatility); section 7 (three checks); section 8 (delta); section 9 (vega: what it is and one number, L) |
| 11:13 | 12 | H | Notebook 3, exercises 1 and 2 (parity with the formula; a table across strikes) |
| 11:25 | 13 | L | Notebook 4, section 3, first cell (the model in one line); notebook 5, section 1 (the recipe and the catch) and section 2 (real-world drift against risk-neutral drift; why the risk-free rate?) |
| 11:38 | 21 | W | Notebook 5: section 3 (pricing in four steps); section 4 (run it again); section 5 (the standard error; a 95% interval) |
| 11:59 | 25 | LAB | Day 6 Lab 1 (revised `FM_options_lab01`): Monte Carlo reproduces Black-Scholes. Your own function, then across strikes with standard errors, then parity |
| 12:24 | 6 | B | |
| 13:30 | 44 | W 33, L 11 | Notebook 6: section 1 (turning the formula around); section 2 (`brentq` again; prices that have no implied volatility, L); section 3 (a real option chain); section 4 (the module's cleaning function only, L); section 5 (the forward from parity, one expiry; the trap of using the spot); section 6 (the smile for one expiry); section 8 (what the smile says, L) |
| 14:14 | 6 | H | Notebook 6, exercise 2 (make your own test data and recover the volatility) |
| 14:20 | 2 | L | Pointers to notebooks 7 and 8 |
| 14:22 | 30 | ML | Machine learning session, sections 1 to 5 |
| 14:52 | 8 | B | |
| 15:15 | 35 | ML | Machine learning session, sections 6 to 10 |
| 15:50 | 40 | AI | AI session 5: capstone delegation, and responsible use |
| 16:30 | 15 | B | |
| 16:45 | 15 | O | Course close: what was built in six days, the two assessed tasks, feedback |

**Totals (minutes).** O 30; L 56; W 119; H 26; LAB 25; ML 65; AI 40; B 29. Total 390.

**If the day runs late, cut in this order:** notebook 6 section 4 and the trap in section 5 (6);
notebook 3 section 9 (3); the lab's parity step (5). Do not cut into the machine learning session.

**Section decisions.**

| Notebook and section | Decision | Note |
|---|---|---|
| 1, sections 1 to 4 | L, W | |
| 1, section 5 "Moneyness, intrinsic value and time value" | AFTER | The vocabulary slide at 09:15 names the three terms |
| 1, section 6 "Protective put" | W | |
| 1, section 6 "Covered call", "Back to the fund" | AFTER | |
| 1, section 7 | W, L | |
| 1, exercise 2 | H | |
| 1, exercises 1, 3, 4, 5 | AFTER | |
| 2, sections 1 and 2 | L | The instructor runs the cells |
| 2, sections 3 to 8 (two steps by hand; u and d from volatility; the tree in code; a faster version; convergence; American options) | AFTER | Designated extension notebook from section 3 on |
| 2, section 9 "Using AI well" | AI | One of the capstone cards of AI session 5 |
| 2, all exercises | AFTER | |
| 3, sections 1 to 9 | W, L | The whole notebook is in class |
| 3, section 10 "Where does sigma come from?" | L | One sentence, as the link to notebook 6 |
| 3, exercises 1 and 2 | H | |
| 3, exercises 3, 4, 5 | AFTER | |
| 4, section 3, first cell | L | |
| 4, everything else | AFTER | Designated extension notebook. Notebook 5's in-class path does not depend on it |
| 5, sections 1 to 5 | L, W | |
| 5, section 6 "Convergence" | LAB | The lab's convergence step shows it |
| 5, section 7 "The module versions", "The put, and parity" | LAB | Used in the lab |
| 5, sections 8 to 10 (an Asian call; Euler against exact; what Monte Carlo is bad at) | AFTER | |
| 5, all exercises | AFTER | Exercises 1 and 2 overlap the lab (see D) |
| 6, sections 1 to 6, 8 | W, L | |
| 6, section 7 "Four expiries (optional)" | AFTER | |
| 6, exercise 2 | H | |
| 6, exercises 1, 3, 4, 5 | AFTER | |
| 7, whole notebook | AFTER | Designated extension notebook. See "Sacrificed" |
| 8, whole notebook (already optional) | AFTER | |
| 9 (new), `9_machine_learning_prices_an_option.ipynb` | ML | Section F |

**Restructured outlines.**

- **Notebook 1.** Part A: 1 A fund that wants insurance; 2 Vocabulary; 3 Payoff at expiry;
  4 Profit is payoff less premium; 5 A protective put; 6 Put-call parity. Your turn, in class:
  exercise 2. Going further: G1 Moneyness, intrinsic value and time value; G2 Covered call, and
  back to the fund. After class: exercises 1, 3, 4, 5.
- **Notebook 2.** Part A: 1 One step, no interest; 2 One step with interest. Then a heading
  "Going further: the rest of this notebook" before present sections 3 to 8. "Using AI well" moves
  to `ai_session/AI_5_capstone_and_responsible_use.ipynb`.
- **Notebook 3.** No reordering. Under "Your turn", put exercises 1 and 2 under "In class".
- **Notebook 4.** No reordering. Mark as "Going further: extension notebook". Add to notebook 5's
  section 2 the one-line model (`S_T = S0 * exp((mu - sigma**2 / 2) * T + sigma * sqrt(T) * Z)`)
  with a pointer to notebook 4, so that notebook 5 stands without it.
- **Notebook 5.** Part A: sections 1 to 5. Going further: G1 Convergence; G2 The module versions,
  the put and parity; G3 An Asian call; G4 An Euler step against the exact step; G5 What Monte
  Carlo is bad at. After class: exercises 1 to 5.
- **Notebook 6.** Part A: sections 1 to 6; 7 What the smile says (present section 8). Your turn, in
  class: exercise 2. Going further: G1 Four expiries. After class: exercises 1, 3, 4, 5.
- **Notebooks 7 and 8.** No reordering. Mark both as extension notebooks.

**Sacrificed, and why.** (1) The binomial model beyond one step: the Cox-Ross-Rubinstein tree in
code, convergence to Black-Scholes and the American put. The review restored this notebook (D2),
and the replication argument is kept as 15 minutes of lecture because it is what justifies the
risk-free drift; the tree itself moves after class. (2) Notebook 4 (simulating share prices and
testing the model on BHP returns) and the Asian option in notebook 5. (3) Notebook 7, discounting
with the Day 3 curve. This is decision C16, and it is the cut the owner is most likely to want
reversed: it shows the days connecting. It was cut because it needs the Day 3 package installed in
the Day 6 Codespace (a guarded import with a flat-rate fall-back), which is a poor thing to debug
at 14:20 on the last day, and because its teaching point is small ("an option needs one discount
factor"). A 2-minute pointer remains. If the owner wants it back, it replaces notebook 6 section 4
and exercise 2 as an 8-minute instructor demonstration of notebook 7 sections 3 and 4.

**What had to leave Day 6 to make room for the 65-minute machine learning session:** the binomial
tree in code (about 55 minutes of self-study time), notebook 4 (55), the Asian option (20), the
curve notebook (30), and the lab's exercises 5 to 7. The 40-minute AI session takes the place the
single "Using AI well" section had.

### B.6 Totals across Days 2 to 6

| Day | O | L | W | H | LAB | AI | ML | B | In class, excluding buffer |
|---|---|---|---|---|---|---|---|---|---|
| 2 Equity research | 47 | 40 | 159 | 35 | 35 | 50 | | 24 | 366 |
| 3 Yield curve | 30 | 36 | 182 | 29 | 30 | 55 | | 28 | 362 |
| 4 Momentum | 37 | 40 | 176 | 20 | 40 | 55 | | 22 | 368 |
| 5 Portfolio optimisation | 30 | 41 | 167 | 23 | 40 | 55 | | 34 | 356 |
| 6 Options, ML, AI | 30 | 56 | 119 | 26 | 25 | 40 | 65 | 29 | 361 |
| Total | 174 | 213 | 803 | 133 | 170 | 255 | 65 | 137 | 1,813 |

*Day 6 was amended by `course_review/run_sheets/Day6_run_sheet.md`, section 10, which wins where it differs from the row above.*

The AI strand is 255 minutes (4 hours 15 minutes) and the machine learning session 65 minutes:
together 16% of the 1,950 contact minutes of Days 2 to 6. In each AI session about two thirds of
the time is hands-on.

The walk-through share is high (41%). Walk-throughs here are active (participants run cells and
commit to a prediction before each one), but if the owner wants more unguided work, the simplest
lever is to convert the last section of each walk-through block into an exercise and accept about
15% less coverage. See G.2, decision 2.

### B.7 What breaks when the in-class path is run on its own

Each in-class path was executed from a fresh kernel with only the in-class cells. Cells that the
committed notebooks already mark as deliberate errors were ignored. The remaining failures are
dependencies of an in-class cell on a cell that this plan moves after class. Each must be fixed
when the notebook is restructured, by moving the defining lines into Part A or by rewriting the
dependent cell.

| Notebook | Failing in-class cell | Error | Cause and fix |
|---|---|---|---|
| FM_equity_research 2 | cell 101 (section 9) | `NameError: dividends_cba` | The labelled table uses the dividend and ROE results of sections 7 and 8. Build the Part A table from EPS, P/E, market capitalisation and enterprise value; the full table goes to G3 |
| FM_equity_research 3 | cell 69 (section 10) | `NameError: grid_values` | Defined in "The reverse question". Define the grid in section 10 or drop its use there |
| FM_yield_curve 1 | cell 64 (section 6) | `NameError: bill_yield_90_day` | Defined in section 5 "A simple rate to continuous". Move the two defining lines into the discount-factor section |
| FM_yield_curve 1 | cell 75 (section 7) | `NameError: effective_annual_rate` | Section 7 moves after class with section 3; no fix needed once it is in "Going further" |
| FM_yield_curve 2 | cell 28 (section 3) | `NameError: rate_2y_to_5y` | Defined in section 2. Restate the one line in section 3 |
| FM_yield_curve 2 | cells 47, 49, 51 (section 4) | `NameError: node_times` | Defined in section 3, "The forward rate between each pair of neighbouring nodes", which moves after class. Move the definition of the teaching nodes to the top of the interpolation section |
| FM_yield_curve 5 | cell 21 (section 2) | `NameError: teaching_maturities` | Defined in section 1. Define the teaching curve's lists at the top of the new section 1 |
| FM_yield_curve 6 | cells 30 and 36 (section 5) | `NameError: bond_18m`; `ValueError: maturity 0.25 is outside the curve` | Section 5 reuses the instruments and the hand-built curve of section 4. Build the instruments in a setup cell of the new section 4 |
| FM_momentum 4 | cells 54, 56, 58, 62, 71 | `NameError: benchmarks`, `benchmark_value`, `long_return`, `long_short_return` | `benchmarks`, `long_return` and `long_short_return` are defined in section 5 (the charts), and the first failure then stops `benchmark_value` from being made. Move the benchmark loading and the two return lines into the new section 3 "Two portfolios" |
| FM_momentum 6 | cell 53 (section 7) | `NameError: ndx_summary` | Defined in "The chained momentum strategy". Move "A strategy that trades once a year" to "Going further" with it, or rebuild it on the breakout example |
| FM_portfolio_optimisation 1 | cells 45, 47 | `NameError: n_returns` | Defined in "Arithmetic mean against compound growth". Define it in the annualising cell |
| FM_portfolio_optimisation 1 | cells 91, 95 (section 9) | `NameError: USE_LIVE_DATA` | Defined in "The live route". Move the switch to the setup cell, as the other repositories do |
| FM_portfolio_optimisation 3 | cells 42, 45, 92, 100 | `NameError: mark_assets` | The plotting helper is defined in section 3. Move it to the setup cell |
| FM_portfolio_optimisation 3 | cell 79 (section 7) | `NameError: mu_three` | Section 7 compares with the three-asset case. Remove the comparison from Part A |
| FM_portfolio_optimisation 4 | cell 57 (section 6) | `NameError: weights_trials_capped` | Defined in "Many at once". Compute the capped portfolio directly in section 6 |

These ran clean as selected: FM_equity_research 1 and 4; FM_yield_curve 3, 4 and 7; FM_momentum 1
and 2; FM_portfolio_optimisation 2; FM_options 1, 3, 5 and 6. Notebooks shown as lecture or
demonstration (FM_equity_research 6; FM_momentum 3, 5, 7; FM_options 2) are run in full by the
instructor and were not path-tested.

**Acceptance test for every restructured notebook** (implementers add it to each repository's
`tools/` as `check_in_class_path.py`): (a) execute the cells above the "Going further" heading plus
the "In class" exercises and their solutions, from a fresh kernel: no error other than the
deliberate ones; (b) execute the whole notebook: the same; (c) the numbers quoted in the text still
match the outputs.

---

## C. Day 1: FM_intro

FM_intro's notebooks are being finalised by another team and are not redesigned here. This section
recommends how the day should run now that the app is pre-work.

### C.1 What the app covers, and the overlap with the notebooks

The app (`python_basics_app/`, on `main` and on branch `Claude-python-basics-app`) has two tracks.
Its own README states which notebook each module follows.

| App module | Follows | Consequence for Day 1 |
|---|---|---|
| 0 Getting started; 1 Running Python | `0_Prereading_2025`, `1_what_is_python` | Not re-taught. Day 1 covers only what a browser app cannot: a Codespace, a notebook and its kernel |
| 2 Data types; 3 Control structures; 4 Strings; 5 Lists, tuples, dictionaries and sets | Notebooks 2 to 5 | Not taught. The notebooks become reference material |
| 6 Functions (defining, `return` against `print`, a bond function, defaults, `*args`, multiple return values, keyword arguments, built-ins, `isinstance`, and Black-Scholes as a stretch problem) | Notebook 6 | Notebook 6 sections 1 to 8 are not taught. Sections 9 (scope and docstrings), 10 (the Black-Scholes capstone, read through once) and 11 (your own module) are taught, because the app has no modules and every later day imports from one |
| 7 The terminal (22 tasks) | Notebook 1 section 3 | Not re-taught |
| 8 Git (20 tasks: commit, undo, ignore, branches, merge, conflicts, clone, push, a rejected push, the feature-branch workflow) | `git_via_terminal/` guides and practice exercises 1 to 4 | Not re-taught. The app's remote is a pretend GitHub, so pull requests, collaborators and review on the real GitHub are new and are taught through the team exercise |

Not in the app, and therefore Day 1's real content: notebooks and kernels; writing and importing
your own module; files and paths (notebook 7); pandas, NumPy and Matplotlib (notebook 8);
`try` and `except`, web APIs, keeping keys out of notebooks, yfinance (notebook 9); pull requests
on GitHub; the equity research practice exercise.

Two things for the FM_intro team to check: (1) notebooks 1 to 5 and the app teach the same content
twice with different examples, so the README should present those notebooks as "the written
version of the app" and say that Day 1 starts at notebook 6 section 9; (2) the app's module 6
includes the Black-Scholes function as a stretch problem with the interface
`black_scholes_call(S, K, T, r, sigma)` returning `(price, delta)` (C9); the app, notebook 6 and
FM_options must keep that one interface.

### C.2 Recommended Day 1 run sheet

| Time | Min | Type | Content |
|---|---|---|---|
| 09:00 | 25 | O | Welcome and course map. Check that everyone has finished the app, has a GitHub account, and can open the FM_intro Codespace. The AI policy for today (none) and why; what changes tomorrow |
| 09:25 | 15 | H | Pre-work check: a short notebook of five problems at the level of the app's module challenges (a function with a default, a loop over a dictionary, reading `git status`). Its purpose is triage: the instructor finds out who needs help today |
| 09:40 | 20 | W | From the app to a Codespace: `0_Prereading_2025` section 3 (working in a notebook) and notebook 1 section 2 (three ways to run Python) |
| 10:00 | 30 | W | Notebook 6: section 9 (scope and docstrings), section 10 (the Black-Scholes capstone, read through), section 11 (writing and importing your own module, `importlib.reload`) |
| 10:45 | 20 | W | Notebook 7: section 1 (the working directory and relative paths), section 2 (`open` and `with`), section 6 (a report computed from a CSV). The `csv` library sections are after class; pandas replaces them an hour later |
| 11:05 | 45 | W | Notebook 8: sections 1 and 2 (what a library is; pandas: DataFrames, `read_csv`, `loc` and `iloc`, missing data, `pct_change`) |
| 11:50 | 15 | H | Notebook 8, the first two "Your turn" exercises |
| 12:05 | 15 | W | Notebook 8, section 3 (NumPy) |
| 12:20 | 10 | B | |
| 13:30 | 25 | W | Notebook 8: section 4 (Matplotlib) and section 5 (from prices to a saved chart: rebasing to 100, annualised volatility, `savefig`) |
| 13:55 | 30 | LAB | Day 1 Lab 1: `FM_intro_lab08`, exercises 4 to 7 and 9 (a DataFrame, transactions, time-series returns, moving averages, correlation) |
| 14:25 | 20 | W 15, L 5 | Notebook 9: sections 1 to 3 (a first request; `try` and `except`); section 4 (keys and `.env`, L) |
| 14:45 | 12 | W | Notebook 9, section 5 (yfinance, the two-level columns, the fall-back to a saved file) |
| 14:57 | 3 | B | |
| 15:15 | 10 | L | Pull requests on GitHub: the instructor demonstrates branch, push, pull request, review, merge, `git pull`, using `git_GitHub_visually.md` |
| 15:25 | 75 | Team exercise | The equity research practice exercise (`git_via_terminal/exercise_equity_research_with_git/`), in teams of three, from the starter notebook. Its task sheet suggests 140 minutes (20, 60, 20, 40); in class the four steps get 12, 35, 10 and 18 |
| 16:40 | 5 | B | |
| 16:45 | 15 | O | Wrap-up and exit ticket |

Totals: O 40; L 15; W 182; H 30; LAB 30; team exercise 75; B 18; total 390. On Day 1 the opening
takes 25 minutes, so Block 1 starts at 09:25.

What deserves the time: pandas (85 minutes with its lab), because every later day stands on it;
the team exercise (75 minutes), because it is the only rehearsal of the Git teamwork that both
assessed tasks require, and because Day 2's assessed task is an extension of it. What becomes a
fast recap: everything the app taught.

The team exercise is compressed from 140 to 75 minutes. To make that work the two fpdf2 guides are
not taught: the starter notebook's PDF skeleton is used as given, and the guides are after-class
reading for whoever takes the layout workstream in the assessed task.

### C.3 What Day 2 needs Day 1 to have covered

| Day 2 uses | Taught in FM_intro | In the Day 1 run sheet |
|---|---|---|
| DataFrames, `read_csv`, `loc` and `iloc`, missing data, `pct_change` | Notebook 8 section 2 | 11:05 |
| NumPy arrays, `np.arange`, `np.linspace` | Notebook 8 section 3 | 12:05 |
| Line charts, rebasing to 100, `savefig`, volatility with the square root of 252 | Notebook 8 sections 4 and 5 | 13:30 |
| `requests.get`, status codes, `try` and `except` | Notebook 9 sections 2 and 3 | 14:25 |
| yfinance, two-level columns, the fall-back pattern | Notebook 9 section 5 | 14:45 |
| Your own module, `importlib.reload`, docstrings, `None` | Notebook 6 sections 9 and 11 | 10:00 |
| `with open(...)`, paths, an output folder | Notebook 7 sections 1 and 2 | 10:45 |
| Dictionaries and `.get()` | App module 5 ("A safe lookup") | Pre-work |
| Bond pricing as present value | App module 6 ("Bond valuation") | Pre-work |
| Branches, pull requests, a shared repository | App module 8; the team exercise | 15:15 |
| fpdf2 basics | The two fpdf2 guides | Not taught on Day 1. Day 2 uses them only in after-class material (notebooks 5 and 6), so nothing in class breaks |

### C.4 The FM_intro labs

See section D. In short: lab 08 is the Day 1 lab; labs 02 to 06 practise what the app now
teaches and leave the timetable; lab 07 does not run against the FM_intro data files.

---

## D. Labs (`fm_labs`)

### D.1 What was run, and what broke

All `_sol` notebooks were executed from a fresh kernel in a folder holding the labs, the rebuilt
modules of FM_yield_curve, FM_options and FM_portfolio_optimisation, `sample_data_lab8/` and (for
lab 07) the reviewed FM_intro `sample_data/`.

| Solution notebook | Result | Detail |
|---|---|---|
| `FM_intro_lab02_sol` to `lab05_sol` | Cannot run unattended | They call `input()` (6, 4, 3 and 2 cells). This is by design, not a fault |
| `FM_intro_lab06_sol` | Runs clean | |
| `FM_intro_lab07_sol` | **Broken** | Reads `sample_data/market_report.txt` and `sample_data/stock_prices.csv`, which exist neither on FM_intro `main` nor in the reviewed FM_intro (which has `bhp_prices.csv`, `portfolio.csv`, `portfolio_report.md`). `KeyError: 'symbol'`: the lab expects a `symbol` column and the reviewed `portfolio.csv` has `ticker`. It also writes to `output/` without creating it. 8 failing cells with no data folder, 4 with the reviewed one |
| `FM_intro_lab08_sol` | Runs clean once `output/` exists | 6 cells fail with `OSError: Cannot save file into a non-existent directory: 'output'` otherwise. Uses its own `sample_data_lab8/` |
| `FM_yield_curve_lab01_sol` | Runs clean against the rebuilt `instrument_classes.py` and `curve_classes_and_functions.py` | Results unchanged in kind (2-year corporate bond at a 150 basis point spread priced at 97.16) |
| `FM_yield_curve_lab02_sol` | Runs clean | NPV of the test cash flows 187.75, inside the lab's stated range of 180 to 195. Two content faults, below |
| `FM_yield_curve_lab03_sol` | Runs clean | Hedge of a 3-year cash flow offsets a 10 basis point shift to the cent |
| `FM_options_lab01_sol` | Runs clean | One wrong number in the lab text, and several inconsistencies with the rebuilt day, below |
| `FM_portfolio_optimisation_lab01_sol` | Runs clean | It imports nothing from the rebuilt module, so it could not break; it contradicts the rebuilt day, below |
| `FM_momentum_lab01_sol` (branch `sami/momentum/lab-solutions`) | **Broken** | It is not a solution: `trading_algorithm_1` returns nothing. `TypeError: 'NoneType' object is not subscriptable`; `KeyError: 'costs_proceeds'`; `TypeError: stop_loss_threshold() got an unexpected keyword argument 'profit_take_percentage'`; `NameError: pl_1`. It also has a bare `pip install` code cell |
| `FM_momentum_assignment_sol` (same branch) | Runs clean | Downloads AAPL from Yahoo each run, so its numbers are not reproducible and it needs the network |

### D.2 Each lab: slot, fit, overlap and what to change

| Lab | Day and slot | Fit with the rebuilt content | Overlap with "Your turn" | Change |
|---|---|---|---|---|
| `FM_intro_lab02` Conditionals and input/output | None | App modules 2 to 4 teach this | App | Leave the timetable. Keep in the repository as extra practice for a participant who struggled with the app. Its first cell speaks of marks ("Worth 1 mark each"): remove unless the labs are assessed (G.3, question 7) |
| `FM_intro_lab03` Loops | None | App module 3 | App | As above |
| `FM_intro_lab04` Strings | None | App module 4 | App | As above |
| `FM_intro_lab05` Lists, tuples, dictionaries, sets | None | App module 5 | App | As above |
| `FM_intro_lab06` Functions | None | App module 6 | App | As above |
| `FM_intro_lab07` File input and output | None | Broken (D.1). Day 1 gives files 20 minutes and then uses pandas | Notebook 7 exercises | Either retire it, or repair it against the reviewed `sample_data/` (column `ticker`; supply the two missing files in a `sample_data_lab7/` folder beside it; create `output/`). Recommended: retire |
| `FM_intro_lab08` NumPy, pandas, Matplotlib | **Day 1, 13:55, 30 minutes** (exercises 4 to 7 and 9; the rest after class) | Fits | Exercises 6 and 7 (returns, moving averages) anticipate Day 2 notebook 1 and Day 4 notebook 1; that is useful first exposure | Add `os.makedirs("output", exist_ok=True)` to the setup cell. Retitle "Day 1 Lab 1" |
| New: `FM_equity_research_lab01` | **Day 2, 14:45, 35 minutes** | To be written (D.3) | Uses the same functions as notebook 3 exercise 1 and notebook 6 exercise 1, joined into one pipeline; those exercises move after class | Write it |
| `FM_yield_curve_lab01` Corporate bond class | **Day 3, 13:30, 30 minutes** (steps 0 to 3; step 4 for fast finishers) | Runs. Its style predates the rebuild: it builds bonds with an empty constructor and setters (`Bond()` then `set_face_value`, `set_ytm`, `set_cash_flows`), where the rebuilt notebooks teach `Bond(face_value=100, maturity=5, coupon=0.0434, frequency=2, ytm=0.0434)`; the explicit `set_cash_flows()` calls are no longer needed because every setter now rebuilds the cash flows | None. Notebook 4 exercise 1 (`ZeroCouponBond(Bond)`) is the same skill on a different class and is a good warm-up for the lab after class | Rewrite the examples in the constructor style; drop the `set_cash_flows()` calls; keep `Bond` as the parent. The solution's `set_ytm()` takes no argument, which changes the parent's signature: say so in the reflection questions or rename it `reprice()`. Retitle "Day 3 Lab 1" |
| `FM_yield_curve_lab02` Forward bills and an extended bootstrap | **After class** (Day 3 extension, about 60 minutes) | Runs. (a) The text says to "start by calling `self.add_zero_rate(0, 0)`"; in the rebuilt `ZeroCurve` today is always on the curve and this call does nothing. (b) The inputs are inconsistent: the 9x12 forward bill and the 1-year bond both determine the discount factor at 1 year, the bond is processed last and overwrites it, and the solution's own output then shows an implied forward rate of 5.646% for a period the lab quotes at 3.6% | Notebook 2 exercise 5 and notebook 5 exercise 4 already build a `ForwardBankBill` class. The lab adds the bootstrap | Start the lab from the class of notebook 5 exercise 4 and use its name, `ForwardBankBill` (the lab says `Forward_bank_bill`). Remove instruction (a). Fix (b) by making the bond an 18-month or 2-year bond only, or by dropping the 9x12 bill. Retitle "Day 3 Lab 2 (extension)" |
| `FM_yield_curve_lab03` A hedge method | **After class** (Day 3 extension, 60 to 90 minutes) | Runs | Notebook 7 exercise 3 (`bump_node`) is the one-node version of the same idea | Rewrite the bumping with `curve.shifted()` and `dv01` where that is simpler; say that it extends notebook 7 exercise 3. The text suggests a 2.5-year bond as the position while the solution hedges a single 3-year cash flow: align them. Retitle "Day 3 Lab 3 (extension)" |
| Momentum lab (branch `FM_momentum_lab01`; rebuilt copy at `FM_momentum/Lab/Simple_Strategy.ipynb`) | **Day 4, 13:30, 40 minutes** (steps 0 to 5). Step 6 is the delegation task of AI session 3; step 7 after class | The copy in FM_momentum is the repaired one (exact rule, a worked example by hand, a `check_baseline` function, three return measures). The branch copy is the unrepaired original with a stub in place of a solution | None | Make the FM_momentum copy the single source. Write a real solution (baseline, both extensions, the measures) into `fm_labs` as `FM_momentum_lab01_sol.ipynb`. Change its stated time from 1.5 hours to "40 minutes in class for steps 0 to 5". Delete `FM_momentum_lab_data/AMD.csv` from the branch in favour of `FM_momentum/data/amd_prices.csv`. Retitle "Day 4 Lab 1" |
| Momentum assignment (`FM_momentum/Assessment/assignment.ipynb`; solution on the branch) | **Day 4, 16:38, 7-minute briefing**; done after the course | The brief still carries "Present and discuss your project and results on the afternoon of 15 Feb 2026" and the open contradictions recorded as FM_momentum decisions 7 and 8. Its MACD option needs `ewm`, which this plan moves after class (notebook 1 G3) | Its Part A is the pattern of notebook 2 with a different rule | Add a line to the brief: "MACD needs `ewm`: notebook 1, Going further, section G3". Make the solution read a committed CSV. Dates and the open items are for the owner |
| `FM_portfolio_optimisation_lab01` "Lab 11" | **Day 5, 13:55, 40 minutes**, rewritten | Runs, but contradicts the rebuilt day in five ways: it defines its own `MultiAssetOptimisation` class (decision 4: functions, not classes); it calls the best of 50,000 random portfolios the "Maximum Sharpe Ratio Portfolio" (decision 5: the optimiser gives the answer, and notebook 3 section 7 shows the best sample is not the optimum); it uses `np.random.seed` (C7); its data are ten invented sector returns with a risk-free rate of 4% (decision 3: ASX data; decision 7: one stated rate, 2.0%); and it tells participants that long-term government bonds have correlations of -0.25 to -0.45 with every equity sector, presented as fact, which is the assumption that notebook 4 section 7 shows failing in 2022 | Its question is notebook 3 section 11 "Adding diversifiers" | Rewrite (D.3). Retitle "Day 5 Lab 1" |
| `FM_options_lab01` "Lab 10A" | **Day 6, 11:59, 25 minutes**, revised | Runs. (a) "Expected: Should be close to $6.04" is wrong: the Black-Scholes price for its parameters is 5.9885, and the solution's own Monte Carlo gives 5.9904. (b) It defines its own `black_scholes_call` that returns a price, with the comment "Don't worry about understanding this formula"; the course function of the same name returns `(price, delta)` (C9) and is taught that morning. (c) It uses `np.random.randn` and `np.random.seed` (C7). (d) It has no standard error, which is the point of notebook 5 section 5 | Exercise 1 steps 2 to 5 repeat the four steps of notebook 5 section 3, taught 20 minutes earlier. Exercise 2 is notebook 5 exercise 2; exercise 4 is "The put, and parity" in notebook 5 section 7 | Revise (D.3). Retitle "Day 6 Lab 1" |

### D.3 Specifications for the new and rewritten labs

**Day 2 Lab 1, `FM_equity_research_lab01.ipynb`: "A bear case for Kurrajong, from inputs to
report" (35 minutes, pairs).** Purpose: one pass through the whole pipeline of the assessed task
on the fictional company, using the day's modules. Steps: (1) load the base inputs with
`market_data.load_fictional_company()`; (2) change three stated assumptions (for example revenue
growth lower by 2 percentage points a year, EBIT margin 11%, WACC 9.5%); (3) forecast with
`dcf.project_free_cash_flows` and value with `dcf.dcf_valuation`; `assert` the level-perpetuity
check from notebook 3 and one bear-case value that the lab states; (4) build the sensitivity table;
(5) write inputs, forecast and sensitivity to `output/kjl_bear_case.xlsx` with `pd.ExcelWriter`,
read the valuation back by label and `assert` it equals the Python value; (6) target price, implied
return and rating with `dcf.target_price`, `dcf.implied_total_return`, `dcf.rating_from_return`;
(7) rebuild the PDF with `report_tools.build_report`, starting from the base content. For step 7
the function `build_kurrajong_content(chart_path)` that now lives in `tests/kurrajong_content.py`
must be made importable from a teaching module (for example `report_tools.kurrajong_content`).
Solutions in `fm_labs`. It replaces nothing in `fm_labs` and uses no new data.

**Day 5 Lab 1, `FM_portfolio_optimisation_lab01.ipynb`: "Does a diversifier earn its place?"
(40 minutes, pairs).** Uses `portfolio_tools` and `data/asx_prices.csv` only. Steps: (1) estimate
`mu` and `cov` for the ten shares (`pt.SHARE_TICKERS`) and find the long-only minimum-variance and
maximum-Sharpe portfolios with `pt.min_variance_weights` and `pt.max_sharpe_weights`, risk-free
rate `pt.RISK_FREE_RATE`; (2) add VAF, then VAF and GOLD, and compare the three universes in one
table (volatility of the minimum-variance portfolio, Sharpe ratio of the maximum-Sharpe portfolio,
largest weight); (3) trace the three efficient frontiers on one chart with `pt.efficient_frontier`;
(4) apply a 20% cap (the present notebook 3 exercise 3) and say what changed; (5) re-estimate the
correlation between VAF and the share basket for 2016 to 2020 and for 2021 to 2022, as a lead-in to
notebook 4 section 7, which follows the lab. Each step ends with an `assert` on a value the lab
states. The lab's reference numbers come from notebook 3 section 11, which becomes the written-up
answer. The old lab's one distinctive skill, extending a correlation matrix with `np.vstack` and
`np.hstack`, is not kept: selecting by label with `cov.loc[members, members]` is the rebuilt day's
method.

**Day 6 Lab 1, `FM_options_lab01.ipynb`: "Monte Carlo reproduces Black-Scholes" (25 minutes in
class, amended to 30 at 11:55; exercises 5 to 7 after class).** Changes: import `black_scholes_call` and
`black_scholes_put` from `black_scholes.py` and delete the lab's own copy; replace every
`np.random.randn` with a generator made by `np.random.default_rng(seed)` and passed to the
function; correct 6.04 to 5.99; fold exercise 1's steps 2 to 5 into a single task ("write
`my_mc_call(S0, K, T, r, sigma, n_paths, rng)` that returns the price **and its standard error**");
exercise 2 reports each strike's Monte Carlo price, standard error, Black-Scholes price and whether
the formula lies within two standard errors; exercise 3 (50 repetitions) compares the spread of
the 50 prices with the standard error from one run; exercise 4 (parity) stays. Exercises 5 to 7
(volatility, maturity, probability of finishing in the money) stay as after-class work.

### D.4 Where the labs live, and how they are numbered

- **Location.** Every lab except the momentum one imports the day's modules, so a lab only runs
  when it sits in that day's repository folder. Recommended: the participant version of each lab is
  committed to the day's repository under `labs/` (as FM_momentum already does under `Lab/`), and
  `fm_labs` holds the solutions and the instructor's notes. `fm_labs` stays private. See G.3,
  question 2.
- **Numbering.** Titles become "Day N Lab k": Day 1 Lab 1 (`FM_intro_lab08`), Day 2 Lab 1 (new),
  Day 3 Labs 1 to 3, Day 4 Lab 1, Day 5 Lab 1, Day 6 Lab 1. "FINMA Python Lab 10A" and "Lab 11"
  disappear. File names keep the pattern `FM_<repository>_labNN.ipynb` and `..._sol.ipynb` (C22
  keeps the rule that existing names are not removed); `FM_momentum/Lab/Simple_Strategy.ipynb` is
  copied, not moved, to `FM_momentum_lab01.ipynb`.
- **README.** `fm_labs/README.md` describes the repository as "a private support repository for
  the main FM_intro repository". Rewrite it for the six days with one table: day, lab, file,
  minutes in class, which notebook sections it follows, where the solution is.
- **Housekeeping.** `test.txt`, `test2.txt` and `test3.txt` at the top level look like leftovers
  and can be deleted. The branch `sami/momentum/lab-solutions` should be merged once the momentum
  solution is real, or closed.

---

## E. The AI strand: "Using AI effectively"

### E.1 Product facts checked on 24 December 2026

GitHub Copilot's features, names and file conventions change quickly. The following were confirmed
in current documentation. Everything else in this section is written tool-neutrally, and product
details that could not be confirmed are marked **instructor to confirm**.

| Fact | Source |
|---|---|
| Copilot Chat in Visual Studio Code offers built-in agents named **Ask** ("optimized for answering questions about your codebase, coding, and general technology concepts"), **Plan** (creates "detailed implementation plans") and **Agent** (works on a task "using tools to read files, edit code, and run commands, and self-correcting when something goes wrong"), chosen from "the agents dropdown at the bottom of the chat view" | GitHub Docs, "Asking GitHub Copilot questions in your IDE": https://docs.github.com/en/copilot/how-tos/chat-with-copilot/chat-in-ide |
| Repository-wide custom instructions are read from `.github/copilot-instructions.md`. Path-specific instructions go in `NAME.instructions.md` files under `.github/instructions/`, with an `applyTo` pattern in the front matter. `AGENTS.md` files are also supported, and "the nearest `AGENTS.md` file in the directory tree will take precedence". On GitHub.com the references list of a chat response shows whether the instructions file was used | GitHub Docs, "Adding repository custom instructions for GitHub Copilot": https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions |
| Visual Studio Code lists `.github/copilot-instructions.md` or `AGENTS.md` as Copilot's project instruction files, and states that its "Local" agent harness "is deprecated and will be removed in February 2027" | Visual Studio Code Docs, "Use custom instructions in VS Code": https://code.visualstudio.com/docs/copilot/customization/custom-instructions |
| In a notebook an agent "can create a Jupyter notebook, edit and run cells, inspect outputs, and iterate on errors". Inline chat in a cell is opened with Ctrl+I (Cmd+I on macOS). Kernel variables can be added to a chat with `#`, and a cell output with "Add Cell Output to Chat". The Jupyter extension is required | Visual Studio Code Docs, "notebooks with AI": https://code.visualstudio.com/docs/agents/guides/notebooks-with-ai |
| Agents ask for approval before actions that nothing has approved. The Copilot permission levels are **Manual** (the default), **Assisted** and **Allow all**; "Allow all skips ordinary tool confirmations", including for destructive actions. Autopilot is a separate mode that keeps the agent working across turns | Visual Studio Code Docs, "Manage approvals and permissions": https://code.visualstudio.com/docs/agents/run/approvals |
| Agent mode was announced as available in Codespaces in public preview in April 2025 | GitHub changelog, 11 April 2025 (seen as a search result, page not opened): https://github.blog/changelog/2025-04-11-vscode-copilot-agent-mode-in-codespaces/ |

**Instructor to confirm, in a dry run on a fresh Codespace with a participant-level account, at
least one week before the course:**

1. that Ask, Plan and Agent all appear for the participants' accounts (an organisation
   administrator can switch agent features off);
2. what the Copilot extension or extensions are now called, so that they can be added to each
   repository's `.devcontainer/devcontainer.json` (the five rebuilt repositories list only
   `ms-python.python` and `ms-toolsai.jupyter`);
3. that the participants' Copilot plan allows enough requests for five sessions, and which models
   it offers;
4. whether `.github/copilot-instructions.md` is picked up in a Codespace without a settings
   change, and whether it shows in the response's references;
5. how the editor presents an agent's edits for review and how they are undone (the documentation
   page on approvals links to a "Review and Undo Changes" page that was not read). The sessions
   below use Git for review and undo (`git status`, `git diff`, `git restore`), which works whatever
   the editor offers;
6. what the plan's terms say about prompts and attached files (for the responsible-use segment on
   Day 6).

### E.2 The progression

| Day | Session (minutes) | Outcome | Finance task | Copilot surface | New idea |
|---|---|---|---|---|---|
| 1 | None | | | None (FM_intro policy) | Do the basics yourself first |
| 2 | 1. Specify and verify (50) | Write a specification an assistant cannot misread, and decide whether to accept its answer by running checks written before asking | A DCF sensitivity table | Ask; inline chat in a cell | Prompt and context; checks first |
| 3 | 2. Tests first, and context (55) | Write a `pytest` test from a known value before asking for code; give the assistant the class and the repository's conventions | Macaulay duration of a `Bond` | Ask with attached files; a repository instruction file; Agent as a demonstration | Tests as the contract; instruction files; first sight of an agent |
| 4 | 3. Delegating to an agent (55) | Say what an agent is; delegate with a written specification, acceptance tests and stated limits; review the result | A profit-taking rule added to the dip-buying strategy; a generated breakout backtest with look-ahead bias | Agent | Model plus tools plus a loop; delegation; review; look-ahead in generated code |
| 5 | 4. Plan first, then review like a colleague (55) | Get and edit a plan before any code; keep an agent inside its scope; catch a shortcut, an invented number and an unrequested dependency | A maximum-Sharpe optimiser; three numbers about the day's data | Plan, then Agent; Ask | Planning; scope creep; invented data |
| 6 | 5. Capstone, and responsible use (40), after the machine learning session | Run a delegation end to end unaided; state the rules of responsible use | A choice of three option-pricing functions | Agent | How language models work (from section F); confidentiality, disclosure, accountability |

The strand follows one rule throughout: **the check exists before the code does**, and it comes
from a value the participant already knows from that day's notebooks.

### E.3 What happens to the five "Using AI well" sections

Each rebuilt repository has one such section (FM_equity_research notebook 3 section 9;
FM_yield_curve notebook 7 section 7; FM_momentum notebook 6 section 8; FM_portfolio_optimisation
notebook 3 section 12; FM_options notebook 2 section 9). They share a template: the task, a weak
and a specified prompt, known values as checks, and "when it fails". None of them runs an
assistant. Decision: each section is **moved** out of its notebook into that day's session
notebook, where its text becomes the briefing and its check cell becomes the acceptance test of a
hands-on exercise. The content notebook keeps a two-line pointer ("Using AI on this: see
`ai_session/`"). This removes five sections from the walk-throughs and ends the rule "exactly one
section per week" in `CROSS_CHECK.md` part 3.2, which C20 supersedes.

### E.4 Session 1 (Day 2, 15:35, 50 minutes): specify and verify

**Outcome.** A participant can write a five-part specification (what goes in, with types and
units; what comes out; the method in one line; the edge cases; what not to do), and accepts or
rejects an assistant's code by running checks written before asking.

**Finance task.** `sensitivity_table(cash_flows, wacc_values, growth_values, net_debt, shares)`,
as if `dcf.py` did not have it.

**Known-good check.** The five `assert` lines already in notebook 3: 3.6283 (base case), 3.8060
and 3.4583 (two corners), 1,000 (a level 100 for ever at 10%), and `NaN` where growth is at or
above the WACC.

| Min | Type | What happens |
|---|---|---|
| 0 to 8 | L | What an assistant is working from: your words plus whatever context it is given (the open file, a selection, attached files). It has not run your notebook and does not know your units. The instructor shows where the context is listed under a response, inline chat in a cell, and the course rule: allowed from today, with disclosure; never paste keys, passwords or personal information |
| 8 to 18 | H | **Exercise A, the weak prompt.** In Ask, with nothing attached, type exactly: `Write a DCF sensitivity table in Python.` Paste the answer into the cell `candidate_weak`. Run `check_candidate(candidate_weak)`, which runs the five checks and prints pass or fail for each. Fill in a three-row table: what did it assume about units, about timing, about impossible cells? |
| 18 to 33 | H | **Exercise B, your specification.** Write your own five-part specification in a markdown cell, without opening the collapsed model answer. Ask again. Run `check_candidate`. If all five pass, ask the assistant to explain the function line by line and mark any line you could not have written |
| 33 to 43 | H | **Exercise C, when it fails.** Run the checks on `ai_session/samples/sensitivity_faulty_1.py` and `sensitivity_faulty_2.py` without reading them. From the numbers alone, use the level perpetuity to say what each fault is (terminal value discounted one year too many; rates treated as percentages). Then give the assistant the failing `assert` and the value returned, and see whether it repairs the function |
| 43 to 50 | O | Write three lines in `AI_USE.md`: which tool, for what, how it was checked. Debrief: which check caught the most |

**The instructor demonstrates:** attaching `dcf.py` to a chat; inline chat on one cell; the list of
references under a response.

**Materials to build.** `ai_session/AI_1_specify_and_verify.ipynb` (the text of notebook 3
section 9, the three exercises, `check_candidate`, the collapsed model specification);
`ai_session/samples/` with `sensitivity_good.py`, `sensitivity_from_weak_prompt.py`,
`sensitivity_faulty_1.py`, `sensitivity_faulty_2.py`, each headed "written by the course team for
this exercise"; `AI_USE.md` template at the repository root. **No repository instruction file on
Day 2**, on purpose: the participants should feel what a missing convention costs before Day 3
supplies one.

**Fallback.** If Copilot is unavailable, pairs treat `sensitivity_from_weak_prompt.py` and
`sensitivity_good.py` as the two answers and do exercises A to C unchanged. The verification is the
lesson and needs no assistant.

### E.5 Session 2 (Day 3, 15:42, 55 minutes): tests first, and context

**Outcome.** A participant can write a `pytest` test from a known value before the code exists,
give an assistant the context it needs (the class definition; a repository instruction file), and
read a failing test report.

**Finance task.** `macaulay_duration(bond)` in `output/duration_tools.py`.

**Known-good check.** The three tests already in notebook 7: Macaulay duration of the 5-year 4.34%
semi-annual par bond is 4.5482 (tolerance 0.0001), found independently by bumping the yield;
modified duration 4.4516; a zero-coupon bond returns its maturity, 3.

| Min | Type | What happens |
|---|---|---|
| 0 to 15 | W | Notebook 7 section 6, "From `assert` to `pytest`": reading two tests; `python3 -m pytest`; writing your first tests; `pytest.approx`; `pytest.raises`; reading a failure |
| 15 to 22 | W | The known value first: modified duration by bumping the yield, then the `%%writefile output/test_duration.py` cell. Run it and watch it fail at the import |
| 22 to 37 | H | **Exercise A, context.** (1) New chat, nothing attached: `Write a duration function for my bond class.` Save the answer as `output/duration_tools.py`, run `python3 -m pytest output/test_duration.py`, and note which attribute names it guessed. (2) New chat with `instrument_classes.py` attached and the specified prompt. Run the tests. Count the rounds until three pass, giving the assistant the failing test and its output each time |
| 37 to 47 | H | **Exercise B, a repository instruction file.** Create `.github/copilot-instructions.md` with six lines of this repository's conventions: rates are decimals; zero rates are continuously compounded, bond yields compound at the coupon frequency, bill yields are simple on actual/365; no new libraries; tests are run with `python3 -m pytest`; never change files under `data/`; Australian spelling. Start a new chat and ask for a small function (the discount factor of a bank bill from its yield and days). Does the answer follow the conventions without being told? Compare your file with `ai_session/copilot-instructions.example.md` |
| 47 to 55 | L | **Demonstration: an agent.** The instructor deletes `duration_tools.py`, selects Agent and asks it to write the function so that the tests pass. The room watches it read files, propose an edit, ask to run `pytest` in the terminal, read the failure and try again. The instructor names the three parts: a model, tools, and a loop. Tomorrow the participants drive |

**Materials to build.** `ai_session/AI_2_tests_first_and_context.ipynb` (notebook 7 sections 6
and 7 and exercise 5, re-cut as above); `ai_session/copilot-instructions.example.md`;
`ai_session/samples/duration_tools_good.py`, `duration_tools_coupon_in_dollars.py`,
`duration_tools_counts_time_zero.py`.

**Fallback.** Without Copilot: exercise A is done on the three sample files (which tests does each
fail, and why?). Exercise B becomes a manual version: paste the six lines at the top of a prompt.
The agent demonstration is replaced by a screen recording made in the dry run, or by the
instructor acting the loop by hand in Ask (paste the failure, copy the fix, rerun), which shows the
same three parts.

### E.6 Session 3 (Day 4, 15:43, 55 minutes): delegating to an agent

*Amended by `course_review/run_sheets/Day4_run_sheet.md` and its addendum: the session starts at 15:35, and the lab and two of its sample files are in the private labs repository.*

**Outcome.** A participant can say what an agent is and what it can do in a Codespace; can
delegate a task with a written specification, acceptance tests and stated limits; and can review
the result with tests, the diff and a look-ahead check.

**Finance tasks.** (A) The profit-taking extension of the dip-buying strategy
(`Lab/Simple_Strategy.ipynb` step 6), whose rules the lab already states exactly in six numbered
points. (B) A breakout backtest "written by an assistant" that contains look-ahead bias.

**Known-good checks.** (A) The lab's `check_baseline` for the baseline rule, and a second worked
example by hand for profit-taking: six illustrative closes supplied in the session notebook, the
trades worked out on paper by the participants before any code exists. (B) Notebook 2's result for
the 20/10 breakout rule on CBA: a total return of +119.2% with the one-day lag, and +3,987.6%
without it, which is the fingerprint of the fault; and a test that a position on day *t* does not
change when the prices after day *t* are removed.

| Min | Type | What happens |
|---|---|---|
| 0 to 8 | L | An agent is a model, a set of tools and a loop: it plans, acts (reads and searches files, edits files, runs terminal commands and tests, runs notebook cells), observes the result and goes round again. It asks before actions that have not been approved: stay on the default permission level and never choose "Allow all". Before delegating: commit, then make a branch, so that the diff is exactly the agent's work. The instructor shows one full delegation, including approving a terminal command and undoing the result with Git |
| 8 to 13 | H | **Warm-up, review by known value.** The four deliberately wrong `max_drawdown` functions from notebook 6. Run each on the six-value case (100, 120, 90, 108, 60, 75; the answer is -0.5) and name the fault from the number it returns |
| 13 to 38 | H | **Exercise A, delegate.** (1) Copy the six rules of the lab's step 6 into `ai_session/SPEC_profit_taking.md` using `SPEC_TEMPLATE.md`: purpose; inputs and outputs with types and units; the rules; the worked example; the acceptance tests; the files that may be created or changed; what must not happen (tests changed, other files changed, libraries added). (2) Work the six-price example by hand and complete the two unfinished `assert` lines in `ai_session/test_profit_taking.py`. (3) `git add`, `git commit`, `git switch -c ai/profit-taking`. (4) In Agent: `Read ai_session/SPEC_profit_taking.md and implement it in ai_session/profit_taking.py. Run python3 -m pytest ai_session/test_profit_taking.py and continue until it passes. Do not change the tests or any other file.` (5) Review with the checklist: `git status` shows only the expected file; read `git diff`; run the tests yourself; `git diff main -- ai_session/test_profit_taking.py` is empty; ask the agent to explain one line you choose; run it on `data/amd_prices.csv` and compare the profit with the baseline from the lab. (6) Commit, or `git restore` and `git switch main` |
| 38 to 50 | H | **Exercise B, look-ahead in generated code.** Run `python3 -m pytest ai_session/test_no_lookahead.py` on `ai_session/samples/generated_breakout_backtest.py`. Two tests fail: the total return is not +119.2%, and positions change when future prices are removed. Find the line, fix it, rerun. If time allows, ask the agent for its own breakout backtest from a one-line prompt and run the same two tests on what it writes |
| 50 to 55 | O | Debrief: which failure modes appeared (a confident error; a test edited to pass; a file changed that should not have been). One line in `AI_USE.md` |

**Materials to build.** `ai_session/AI_3_delegating_to_an_agent.ipynb`; `SPEC_TEMPLATE.md`;
`SPEC_profit_taking.md` (headings only); `test_profit_taking.py` (two asserts to complete);
`test_no_lookahead.py`; `samples/generated_breakout_backtest.py` (multiplies returns by the
unlagged signal; headed "written by the course team to look like an assistant's first answer");
`samples/profit_taking_good.py` and `samples/profit_taking_sells_everything.py`;
`REVIEW_CHECKLIST.md`; `.github/copilot-instructions.md` for FM_momentum (simple returns; a
position is the signal shifted by one day; no look-ahead; `np.random.default_rng`; no new
libraries; do not edit `data/` or `tests/`).

**Fallback.** Exercise B and the warm-up need no assistant. For exercise A without an agent, the
participant is the loop: paste the specification into Ask, save the answer to the file, run the
tests, paste the failure back, and count the rounds. Without Copilot at all, review
`samples/profit_taking_sells_everything.py` against the participant's own tests and checklist.

### E.7 Session 4 (Day 5, 15:36, 55 minutes): plan first, then review like a colleague

**Outcome.** A participant can obtain and edit a plan before any code is written, keep an agent
inside a stated scope, and detect three failure modes: a shortcut that satisfies the test and not
the task, an invented number, and an unrequested dependency or change.

**Finance tasks.** (A) `max_sharpe_weights_ai(mu, cov, risk_free_rate, min_weight=0.0,
max_weight=1.0)` in a new file, written without calling the course's optimiser. (B) Three numbers
about the day's own data.

**Known-good checks.** (A) The three checks already in notebook 3 section 12: on assets A and B
with a 2% risk-free rate the weights are 1/3 and 2/3 and the Sharpe ratio 0.5164; on the twelve
assets the weights sum to 1, are not negative, and give a Sharpe ratio of 1.488 (tolerance
0.0005); no sampled portfolio beats it. Plus: bounds that cannot sum to 1 raise `ValueError`.
(B) Values computed in class from `data/asx_prices.csv`: the correlation of CBA and BHP daily
returns over the sample (0.358, notebook 2), the calendar-2022 return of VAF (notebook 4
section 7), and the risk-free rate the day uses with its stated source (2.0%, notebook 3).

| Min | Type | What happens |
|---|---|---|
| 0 to 6 | L | Reviewing an agent's work is code review: the plan, the diff, the tests, the scope. Three things to look for today |
| 6 to 36 | H | **Exercise A.** (1) Commit and branch. (2) In Plan: `Plan how to add max_sharpe_weights_ai to ai_session/my_optimiser.py so that ai_session/test_my_optimiser.py passes. Do not write code yet.` Read the plan. Strike out anything not asked for (plots, a command-line interface, a new library) and add two lines: "do not import the optimisers in `portfolio_tools`" and "do not edit the tests". (3) Hand the plan to Agent. (4) Review with `REVIEW_CHECKLIST.md`: the tests pass when you run them; `git diff --stat main` lists only the two expected files; the new file does not import `max_sharpe_weights` from `portfolio_tools` (the shortcut); `requirements.txt` is unchanged; no return or covariance figure is typed into the code; the code reads `result.success`. (5) Compare with `pt.max_sharpe_weights` on the twelve assets |
| 36 to 48 | H | **Exercise B, invented data.** In Ask, with nothing attached, ask the three questions and write down each answer and whether a source and a date came with it. Then compute each from the data file. Then ask the agent to compute them from `data/asx_prices.csv` and compare. The point is the difference between an assistant recalling a number and an assistant running code on a file you can name. Rule: a number enters a model from a file with a source and a date, or it does not enter |
| 48 to 55 | O | Debrief and one line in `AI_USE.md` |

**Materials to build.** `ai_session/AI_4_plan_then_review.ipynb`; `test_my_optimiser.py`;
`REVIEW_CHECKLIST.md`; `samples/my_optimiser_good.py`, `samples/my_optimiser_shortcut.py` (calls
the course function and passes every test), `samples/my_optimiser_no_risk_free_rate.py` (fails the
0.5164 check); `.github/copilot-instructions.md` for FM_portfolio_optimisation (annual decimals;
labels come from the table, never a typed list; `scipy.optimize.minimize` with SLSQP; raise on
failure, never return a guess; the risk-free rate is always passed in).

**Fallback.** If Plan is not offered, ask in Ask: "Do not write code. List the steps you would
take and the files you would change." If there is no agent, review the three sample files with
the checklist: finding the shortcut in a file that passes every test is the heart of the exercise.
Exercise B needs only Ask; with no Copilot it is done as a discussion of the notebook 4 episode.

### E.8 Session 5 (Day 6, 15:50, 40 minutes): capstone, and responsible use

*Amended by `course_review/run_sheets/Day6_run_sheet.md` and its addendum, which win where they differ: the session starts at 15:46 and has 44 minutes.*

It follows the machine learning session, whose last section explains why a language model can be
fluent and wrong.

**Outcome.** A participant can run a delegation end to end without a script (specification, tests
first, delegate, review, disclose), and can state the rules of responsible use that apply to
their own work.

| Min | Type | What happens |
|---|---|---|
| 0 to 25 | H | **Capstone, in pairs.** Choose one card. Write the specification and the tests, delegate, review with the Day 4 and Day 5 checklists, write the disclosure. **Card 1:** `american_put_crr(S0, K, T, r, sigma, n_steps)`. Checks from notebook 2: 6.0896 within 0.001 with 1,000 steps; with `r = 0` it equals the European put; with 3 steps it returns 6.4996. **Card 2:** `my_implied_vol(price, S, K, T, r, option_type)` with `brentq`. Checks from notebook 6: price a call and a put at a volatility of 0.30 and recover 0.30; a price below the no-arbitrage bound raises `ValueError`; it agrees with `black_scholes.implied_volatility`. **Card 3:** an up-and-out call by Monte Carlo. Checks from notebook 8 section 4: in-out parity holds to 1e-10 on the same paths; with the barrier far above the share price the answer equals the ordinary call |
| 25 to 35 | L, discussion | **Responsible use.** Confidentiality: what leaves your machine when you attach a file or paste a table; client data, unpublished results and keys never do; your employer's policy decides, not the tool's settings. Disclosure: the course rule, and the question to ask at work. Accountability: the person who signs the number owns it, however it was produced; keep nothing you cannot explain. When not to use an assistant: when the purpose is to learn the thing, and when the data may not be shared |
| 35 to 40 | O | Each participant writes five rules they will follow and reads two to their neighbour |

**Materials to build.** `ai_session/AI_5_capstone_and_responsible_use.ipynb`; `ai_session/cards/`
with one markdown card per task (the task, the known values, where they come from);
`RESPONSIBLE_USE.md` (one page); `.github/copilot-instructions.md` for FM_options (rates are
continuously compounded decimals; `black_scholes_call` returns `(price, delta)` and must not be
changed; every random draw takes an explicit `rng`; no new libraries).

**Fallback.** Without an agent, the participant is the loop, as on Day 4. Without Copilot, pairs
write the specification and the tests for their card and run them against the course's own
function (`binomial_price(..., american=True)`, `black_scholes.implied_volatility`), which is what
the present "Using AI well" section in notebook 2 already does.

### E.9 Failure modes, and where each is met

| Failure mode | Where the participants meet it |
|---|---|
| A confident error: code that runs and returns a plausible wrong number | Session 1 exercise C; session 3 warm-up |
| Guessed conventions (units, attribute names, compounding) | Session 1 exercise A; session 2 exercise A |
| Look-ahead bias in a generated backtest | Session 3 exercise B |
| A test edited or bypassed so that it passes | Session 3 exercise A step 5; session 4 exercise A step 4 |
| A shortcut that satisfies the test, not the task | Session 4, the sample that imports the course function |
| Invented data | Session 4 exercise B |
| Scope creep: extra files, libraries, changes nobody asked for | Session 4 exercise A steps 2 and 4 |
| Confidence outside what the model has seen | Machine learning session sections 7 and 10 |

---

## F. The machine learning session (Day 6, 14:22 and 15:15, 65 minutes)

*Amended by `course_review/run_sheets/Day6_run_sheet.md` and its addendum, which win where they differ: 61 minutes, from 14:21 and 15:15.*

### F.1 Placement, dependencies and the choice of tool

**File.** `FM_options/9_machine_learning_prices_an_option.ipynb`, as suggested. It belongs in
FM_options because its data come from `black_scholes.py`, which the participants used that morning.
It does not depend on notebooks 2, 4, 5, 7 or 8.

**New dependency.** `scikit-learn`, added to `FM_options/requirements.txt` (it runs on a CPU and
pulls in only numpy, scipy, joblib and threadpoolctl). The prototype was run with scikit-learn
1.10.0 on Python 3.13.18. Network weights depend on the library version, so the notebook must
compute every number it quotes in a "What happened" cell from the run, and the implementer should
pin the version tested in `requirements.txt` and in the README's "last tested" line.

**Why `MLPRegressor`.** It is one import, it needs no new concept beyond `fit` and `predict`, it
exposes the loss curve as `loss_curve_`, and the whole notebook runs in about 14 seconds. A
framework such as PyTorch would show the training loop explicitly, which is closer to how language
models are trained, but it adds a large install and a tensor vocabulary for no gain in a 65-minute
session. The training loop is described in words and one diagram instead.

**Why `tanh`.** scikit-learn's default activation is `relu`. Both were prototyped. With `tanh`
the test error is lower (0.059 against 0.102) and the failure outside the training range is
obvious on a chart: the network's price flattens while the true price keeps rising. With `relu`
the network extrapolates along a straight line and happens to stay close for a deep in-the-money
call (which is nearly a straight line), so the failure is easy to miss. The notebook uses `tanh`
for the main model and shows the `relu` comparison under "Going further" with this sentence: how a
network behaves outside its data is decided by its construction, not by finance.

**What it needs from earlier days.**

| Needs | From |
|---|---|
| `black_scholes_call(S, K, T, r, sigma)` returning `(price, delta)`, on arrays | Day 1 notebook 6; Day 6 notebook 3 (in class) |
| Put-call parity; the lower bound `S - K * exp(-r * T)`; a call is worth less at a higher strike | Day 6 notebook 1 section 7 and notebook 3 section 7 (in class) |
| `np.random.default_rng(seed)` | Day 6 notebook 5 section 3 (in class) |
| Fitting a line and reading its coefficients | Day 4 notebook 7 section 2 (in class) |
| In-sample against out-of-sample | Day 5 notebook 4 sections 2 to 4 (in class) |
| A mean absolute error | New; one sentence |

### F.2 Outline, with minutes

Design used throughout: four inputs (share price `S`, strike `K`, time to expiry `T`, volatility
`sigma`), the rate fixed at 5%, and the Black-Scholes call price as the target. Training range:
`S` and `K` from 60 to 140, `T` from 0.1 to 2 years, `sigma` from 0.10 to 0.50. 20,000 training
examples and 5,000 test examples from `np.random.default_rng(42)`. The mean price in the test set
is 20.22.

| # | Section | Min | Type | Content |
|---|---|---|---|---|
| 1 | What machine learning is | 5 | L | A formula goes from inputs to a price by a rule someone derived. A learned model goes from inputs to a price by a rule fitted to examples. Four ingredients, named now and used all session: **data** (examples with known answers), **parameters** (numbers the model can adjust), a **loss** (one number that says how wrong the model is on the examples), **training** (adjusting the parameters to lower the loss). A fifth step makes it honest: **testing** on examples the model never saw |
| 2 | Make the examples | 6 | W | `make_examples(n, rng)` draws the four inputs uniformly and calls the participants' own `black_scholes_call`. Look at five rows. Split into training and test sets. Why the answers here are exact, and why that is unusual |
| 3 | A straight line first | 7 | W | `LinearRegression`: five parameters. Mean absolute error and a chart of price against `S`. Why it fails: a call's payoff has a kink and its value curves; a straight line cannot, so it also predicts negative prices |
| 4 | A small neural network | 9 | W | What it is: two layers of 32 units, 1,249 parameters, each unit a weighted sum passed through a squashing function. `make_pipeline(StandardScaler(), MLPRegressor(hidden_layer_sizes=(32, 32), activation="tanh", max_iter=200, random_state=0))`. Why the inputs are scaled. Fit. Plot `loss_curve_` on a log axis: training is the loss falling |
| 5 | Train against test | 5 | W | The error on examples the network saw and on examples it did not. Here they are nearly equal: plenty of clean data. The standard option priced by the network and by the formula |
| 6 | Overfitting | 7 | W | Now 200 examples with noise of standard deviation 1.00 added, as if they were quotes. A (16, 16) network trained for 10, 30, 100, 300, 1,000 and 3,000 steps. Predict first: what happens to each error? Chart both against the number of steps |
| 7 | Outside the training range | 8 | H | Participants ask the network for a call with `S = 200` (and 160, 180), predict what it will say, then compare with the formula and with the lower bound `S - K * exp(-r * T)`. Then volatility of 0.50 to 0.90 and expiries of 2 to 5 years |
| 8 | Has it learned finance? | 6 | W | Three checks inside the training range: any negative prices? does the price ever rise when the strike rises? does a call network minus a put network equal `S - K * exp(-r * T)`? The formula satisfies all three exactly. The network was never told any of them |
| 9 | What this means for trusting a model | 4 | L | A learned model is an interpolator of its examples. It is as good as its data's coverage, it gives no warning when asked about something outside it, and it does not hold the rules a finance person takes for granted unless they are built in or tested for. Three questions to ask of any model: what data, tested on what, and what happens outside it |
| 10 | From this network to a language model | 8 | L | Section F.4 |

Sections 1 to 5 are 32 minutes (run sheet: 30) and sections 6 to 10 are 33 minutes (run sheet:
35). **Going further** (after class): G1 `relu` against `tanh`; G2 a network that takes `S / K`
instead of `S` and `K` (building one piece of structure in); G3 how many examples are enough;
G4 early stopping and the `alpha` penalty as remedies for section 6. **Your turn, after class:**
(1) train on puts and repeat section 7 for low share prices; (2) widen the training range for `S`
to 20 to 200 and retest; (3) find the test point with the largest error and say where in the input
range it lies.

### F.3 Prototype results

Script: `/tmp/claude-0/s/423323922360/scratchpad/work/delivery_plan/ml/ml_prototype.py`, run on
24 December 2026 with Python 3.13.18, numpy 2.5.5, scikit-learn 1.10.0, seed 42 for the data and
`random_state=0` for the networks. **Total run time: 14.0 seconds** for everything below,
including the put network, the `relu` comparison and four charts. Errors are mean absolute errors
in price units; the mean test price is 20.22.

| Result | Value |
|---|---|
| Linear regression, training and test error | 5.400 and 5.406 |
| Linear regression, R-squared on the test set | 0.880 |
| Linear regression, lowest prediction; share of test predictions below zero | -28.58; 14.0% |
| Network (`tanh`, 32 and 32): parameters; epochs; fit time | 1,249; 156; 3.5 seconds |
| Network, loss at the first and last epoch | 312.98 and 0.00297 |
| Network, training and test error | 0.0577 and 0.0589 |
| Network, worst test error; share of test errors under 0.10 | 1.463; 82.5% |
| Standard option (`S` 100, `K` 100, `T` 1, `sigma` 0.20): network and formula | 10.5137 and 10.4506 |
| Overfitting, 200 noisy quotes (mean absolute noise 0.797), error on the 200 quotes after 10, 30, 100, 300, 1,000, 3,000 steps | 4.492, 1.126, 0.578, 0.340, 0.133, 0.014 |
| The same networks, error on 5,000 true prices | 4.578, 1.362, **0.963**, 1.328, 1.792, 2.203 |
| Outside the range, `S` from 140 to 200: error; worst error (mean true price 76.54) | 8.285; 59.91 |
| `S` 140, 160, 180, 200 with `K` 100, `T` 1, `sigma` 0.20: network | 45.20, 65.69, 83.24, 83.46 |
| The same four by the formula | 45.11, 64.91, 84.88, 104.88 |
| Outside the range, `S` from 20 to 60: error; share of predictions below zero (mean true price 0.56) | 0.127; 53.6% |
| Outside the range, `sigma` from 0.50 to 0.90: error; worst (mean true price 31.54) | 1.854; 13.68 |
| Outside the range, `T` from 2 to 5 years: error; worst (mean true price 32.26) | 3.654; 24.45 |
| Inside the range: test predictions below zero | 4.32% |
| Inside the range: test points where the price rises when the strike rises by 1 (the formula: none) | 2.22% |
| Inside the range: predictions more than 0.01 below the bound `max(S - K * exp(-r * T), 0)` | 7.20% |
| Put network (same design), test error | 0.0532 |
| Parity gap, call network minus put network minus `S - K * exp(-r * T)`, inside the range: mean; worst | 0.0802; 1.764 (the formula: 2.8e-14) |
| Parity gap for `S` from 140 to 200: mean; worst | 8.283; 59.93 |
| `relu` network (Going further): test error; error for `S` 140 to 200; for `S` 20 to 60, with share below zero | 0.1022; 0.334; 0.426 with 64.1% |

The four charts were checked by eye (`ml/ml_prototype.png`): the straight line crosses the true
curve twice and is negative below about `S = 70`; the `tanh` network sits on the formula from 60
to 140 and flattens near 83 beyond about 175; the loss curve falls by five orders of magnitude;
the two overfitting lines part after 100 steps, the training error falling to zero while the test
error doubles. Each behaves as section F.2 claims.

Two things the numbers show that the notebook should say plainly. First, the network is good
inside its range (an average error of about 6 cents on a 20-dollar price) and it is this that
makes the failures instructive: nothing in its in-range accuracy warns of a price of 83.46 where
the formula gives 104.88 and where simple arithmetic gives a floor of 104.88. Second, the
overfitted network's error on its own 200 quotes (0.014) is far below the noise in those quotes
(0.797): it has learned the noise, and a participant who judged it on the data it was trained on
would prefer it.

### F.4 The bridge to language models (section 10, 8 minutes)

The text must be accurate and modest. Proposed content, to be written in the course's own voice:

1. **The same four ingredients.** A language model is also a network with parameters, trained to
   lower a loss on examples. The examples are text. Text is cut into pieces called tokens (words
   and parts of words). Each example is "the text so far" as the input and "the next token" as the
   answer.
2. **The output is a set of probabilities, not one number.** Our network returned a price. A
   language model returns a probability for every token it knows. The loss measures how little
   probability it gave to the token that actually came next. Training lowers that loss over a very
   large amount of text. To write, the model picks a next token from its probabilities, adds it to
   the text, and repeats.
3. **What differs.** The scale (our network has 1,249 parameters; language models have very many
   more, and the notebook gives no figure it cannot cite), the construction of the network, and
   the data. None of that changes the four ingredients.
4. **Why it can be fluent and wrong.** Training rewards a likely continuation, not a true one.
   Often the two coincide, because much of the text it learned from is correct. Where they do not,
   the output reads just as smoothly. The parallel with this afternoon is exact in three respects:
   the option network gave 83.46 for a call worth at least 104.88 with no sign of doubt; it was
   never told put-call parity and holds it only approximately; and it was best exactly where it had
   seen the most examples. An assistant asked for last year's return on a bond fund is in the same
   position as the network asked about `S = 200`: it will produce a number.
5. **Where the parallel stops.** A language model has seen far more varied data than our network,
   so much more of what it is asked lies inside what it has seen. And an assistant can be given
   tools: an agent that runs your tests and reads the result is checking its output against the
   world, which a bare model cannot do. That is why Days 3 to 5 gave the agent tests to run and
   gave you a known value to hold it to.
6. **Two questions to finish** (answered aloud): "Our network scored 0.059 on its test set. Name
   one input for which you would still not trust it, and say why." "You ask an assistant for the
   yield on a named bond on a named date. What are the two ways it can produce a number, and which
   one can you check?"

No claim is made about any particular product's size, training data or internals.

---

## G. Consequences

### G.1 Edits needed, by repository

Sizes: **S** under two hours; **M** about half a day; **L** a day or more. Within each repository
the items are in the order they should be done. One implementer per repository is assumed, plus
one for `fm_labs` who starts after the others have fixed their modules.

**A cost that applies to all five rebuilt repositories: section pointers.** The rebuilt notebooks
refer to each other by section number ("notebook 1, sections 2 and 5"; "week 3 notebook 4
section 4"). A count of the pattern "section N" gives 223 in FM_equity_research, 212 in
FM_yield_curve, 248 in FM_momentum, 187 in FM_portfolio_optimisation and 266 in FM_options. The
outlines in section B renumber sections, so every pointer must be updated, including pointers from
other repositories. Each implementer therefore: (1) writes a map from old to new labels for every
notebook before moving anything, and commits it as `course_review/section_map_<repository>.md` in
FM_intro; (2) restructures; (3) updates pointers in their own repository from all five maps;
(4) runs a small checker (`tools/check_section_pointers.py`, to be written once and copied) that
finds every "notebook N, section M" in a repository and confirms that the heading exists. A lower-
cost alternative is in G.2, decision 5.

#### All five rebuilt repositories (the same in each)

| # | Edit | Size |
|---|---|---|
| A1 | Replace "week N" with "Day N" and "this week" with "today" in the README, notebooks, module docstrings and `data/README.md` (72 to 235 notebook occurrences a repository). "Time: about N minutes" lines in each notebook's first cell are replaced by "In class: N minutes. Going further: about N minutes" | M |
| A2 | README: replace "Contents with times" with (a) the day's outcomes, (b) the run sheet from section B, (c) one table per notebook listing Part A, Going further, and the in-class exercises. "Before you start" names the pre-work app and Day 1 in place of "FM_intro (week 1)" | M |
| A3 | README "Using AI assistants": keep the C5 paragraph, replace its last sentence with a pointer to `ai_session/` and the time of the session | S |
| A4 | Add `tools/check_in_class_path.py` (B.7) and run it in the repository's tests | S |
| A5 | `.devcontainer/devcontainer.json`: add the Copilot extension or extensions (name: instructor to confirm, E.1 item 2) | S |
| A6 | Copy the participant version of the day's lab into `labs/` (D.4), if the owner accepts that | S |
| A7 | After the restructure, rerun the existing checks of quoted numbers (`tools/check_expected_values.py` where it exists; the tests of reference values) | S |

#### FM_equity_research (Day 2)

| # | Edit | Size |
|---|---|---|
| 1 | Restructure notebooks 1, 2, 3, 4 and 6 to the outlines in B.1; relabel notebook 5 as an extension notebook. Fix the two dependencies in B.7 (`dividends_cba` in notebook 2; `grid_values` in notebook 3) | L |
| 2 | Move notebook 3 section 9 into `ai_session/AI_1_specify_and_verify.ipynb`; build the exercises, `check_candidate` and the four files in `ai_session/samples/`; add `AI_USE.md` | M |
| 3 | Make `build_kurrajong_content` importable from a teaching module (it is in `tests/kurrajong_content.py`); write `labs/FM_equity_research_lab01.ipynb` to the specification in D.3 | M |
| 4 | `task_sheet.ipynb`: add "briefed on Day 2 at 16:25; the work is done after the course" (subject to G.3 question 1); point to notebook 2 G1 and G2, notebook 4 G3 and G4 and notebooks 5 and 6 as the material the task needs that was not taught in class | S |
| 5 | A1 to A7 | M |

#### FM_yield_curve (Day 3)

| # | Edit | Size |
|---|---|---|
| 1 | Merge notebooks 1 and 2 into `1_rates_discount_factors_and_forwards.ipynb` to the outline in B.2. Fix the dependencies in B.7 (`bill_yield_90_day`, `rate_2y_to_5y`, `node_times`). Do not renumber notebooks 3 to 7 | L |
| 2 | Restructure notebooks 3, 4, 5 and 6. Fix `teaching_maturities` (notebook 5) and `bond_18m` with the hand-built curve (notebook 6) | L |
| 3 | Notebook 7: Part A is sections 1, 2, 3 and 5. Move sections 6 and 7 and exercise 5 into `ai_session/AI_2_tests_first_and_context.ipynb`; write `ai_session/copilot-instructions.example.md` and the three sample files | M |
| 4 | Revise `FM_yield_curve_lab01` (constructor style, no `set_cash_flows()` calls) and place it in `labs/` | S |
| 5 | `class_reference.md` and the README: update notebook names and section pointers | S |
| 6 | A1 to A7. Other repositories point at "week 3 notebook 1" and "notebook 2": FM_options (notebooks 5, 6, 7) and FM_momentum (the lab) must be updated from this repository's section map | M |

#### FM_momentum (Day 4)

| # | Edit | Size |
|---|---|---|
| 1 | Restructure notebooks 1, 2, 3, 4, 6 and 7 to the outlines in B.3; mark notebook 5 as an extension notebook. Fix the dependencies in B.7 (four names in notebook 4; `ndx_summary` in notebook 6) | L |
| 2 | Move notebook 6 section 8 into `ai_session/AI_3_delegating_to_an_agent.ipynb`; write `SPEC_TEMPLATE.md`, `SPEC_profit_taking.md`, `test_profit_taking.py` with its six-price worked example, `test_no_lookahead.py`, the three sample files, `REVIEW_CHECKLIST.md` and `.github/copilot-instructions.md` | L |
| 3 | `Lab/Simple_Strategy.ipynb`: change the stated time to 40 minutes in class for steps 0 to 5; say that step 6 is done in the AI session and step 7 after class | S |
| 4 | `Assessment/assignment.ipynb`: the note on `ewm`; remove or replace the date "15 Feb 2026" on the owner's instruction | S |
| 5 | Confirm that notebook 3 still exports as slides after the reorder (`jupyter nbconvert 3_momentum_evidence.ipynb --to slides`) | S |
| 6 | A1 to A7 | M |

#### FM_portfolio_optimisation (Day 5)

| # | Edit | Size |
|---|---|---|
| 1 | Restructure notebooks 1 to 4 to the outlines in B.4. Fix the dependencies in B.7 (`n_returns`, `USE_LIVE_DATA`, `mark_assets`, `mu_three`, `weights_trials_capped`) | L |
| 2 | Move notebook 3 section 12 into `ai_session/AI_4_plan_then_review.ipynb`; write `test_my_optimiser.py`, the three sample files, `REVIEW_CHECKLIST.md` and `.github/copilot-instructions.md`; compute and record the three reference numbers for exercise B | M |
| 3 | Write `labs/FM_portfolio_optimisation_lab01.ipynb` to the specification in D.3; move notebook 3 section 11 to "Going further" as its written-up answer | M |
| 4 | A1 to A7 | M |

#### FM_options (Day 6)

| # | Edit | Size |
|---|---|---|
| 1 | Write `9_machine_learning_prices_an_option.ipynb` to section F from the prototype; add `scikit-learn` to `requirements.txt`, pinned to the version tested; add a test that runs the notebook and checks its headline numbers with tolerances | L |
| 2 | Restructure notebooks 1, 2, 5 and 6 to the outlines in B.5; mark notebooks 4, 7 and 8 as extension notebooks; add the one-line model to notebook 5 section 2 | M |
| 3 | Move notebook 2 section 9 into `ai_session/AI_5_capstone_and_responsible_use.ipynb`; write the three cards with their known values (card 3's values from notebook 8 section 4), `RESPONSIBLE_USE.md` and `.github/copilot-instructions.md` | M |
| 4 | Revise `FM_options_lab01` to the specification in D.3 and place it in `labs/` | M |
| 5 | A1 to A7. The README's table of five modules gains a line for notebook 9 | M |

#### fm_labs

| # | Edit | Size |
|---|---|---|
| 1 | Rewrite `README.md` for the six days (D.4) | S |
| 2 | Retitle every lab "Day N Lab k"; remove "Lab 10A" and "Lab 11" | S |
| 3 | `FM_intro_lab08`: create `output/` in the setup cell. `FM_intro_lab07`: retire or repair (D.2). Labs 02 to 06: a first line saying they are optional practice for the pre-work | S |
| 4 | Solutions for the three new or rewritten labs (Day 2, Day 5, Day 6) and a real solution for the momentum lab; update the three yield curve solutions to the constructor style; fix the inputs of yield curve lab 02 | L |
| 5 | Make `FM_momentum_assignment_sol` read a committed CSV; merge or close `sami/momentum/lab-solutions` | S |
| 6 | Add `tools/run_all_solutions.py`, which copies the modules of each day's repository beside its solutions and executes them (the method of D.1), and run it whenever a module changes | S |
| 7 | Delete `test.txt`, `test2.txt`, `test3.txt` if the owner agrees | S |

#### FM_intro (for the team finalising it; not done here)

| # | Edit | Size |
|---|---|---|
| 1 | README: the app is required pre-work; Day 1 starts at notebook 6 section 9; notebooks 1 to 5 are the written version of the app; the Day 1 run sheet (C.2) | M |
| 2 | A pre-work check notebook of five problems (C.2, 09:25) | S |
| 3 | The team exercise's task sheet: the 75-minute timing; the fpdf2 guides as after-class reading | S |
| 4 | `COURSE_DECISIONS.md`: record the decisions of this plan that the owner accepts (G.2), and that `CROSS_CHECK.md` part 3.2 is superseded | S |

### G.2 Decisions made in this plan that the owner may want to overturn

1. **The clock: 09:00 to 17:00, a one-hour lunch, two 15-minute breaks, 390 minutes of contact.**
   The owner gave "8 hours"; the split is assumed. A 45-minute lunch would add 15 minutes a day,
   which should go to buffer.
2. **Walk-throughs carry 41% of the time and unguided exercises 16% (H and LAB).** The notebooks
   were written to be read and run, and a walk-through with predictions is the fastest safe way
   through them. More unguided work means less coverage; the plan favours coverage slightly less
   than the rebuilt notebooks do and slightly more than a workshop would.
3. **About half of each rebuilt repository moves after class.** No in-class segment depends on it.
   The alternative, keeping more by going faster, was rejected for six consecutive days.
4. **The assessed tasks are briefed in class and done after the course.** There is no room for
   them inside the days. If they must be finished within the six days they need evenings, which
   the plan does not assume.
5. **Notebooks are physically reordered and their sections renumbered.** This is cleanest for
   participants ("we stop at Going further") and costs the pointer update described in G.1. The
   cheaper alternative keeps every section's present number, moves the after-class sections to the
   end without renumbering (so a notebook's Part A may read 1 to 6 and 9, with 7 and 8 below), and
   needs no pointer changes. It looks odd but is safe.
6. **FM_yield_curve notebooks 1 and 2 are merged and the others are not renumbered,** so the
   sequence is 1, 3, 4, 5, 6, 7. Renumbering to 1 to 6 would be tidier and would touch every
   pointer to that repository, including those from FM_options.
7. **`pytest` is taught inside AI session 2,** not in the yield curve content. The two belong
   together ("the test is the contract you give the assistant"), and it frees 15 minutes of
   Block 4.
8. **Participants do not drive an agent until Day 4.** Day 2 is chat only and Day 3 shows an agent
   as a demonstration. The order is deliberate: verification before delegation.
9. **Day 2's repository has no instruction file,** so that the participants meet guessed
   conventions before they learn the remedy on Day 3.
10. **Each "Using AI well" section is moved out of its notebook into the day's session.**
11. **FM_momentum notebook 5 (repeated windows) is not taught,** beyond six minutes on its two
    results. It is the notebook most worth an hour of a participant's own time afterwards.
12. **The dip-buying lab is cut from 90 to 40 minutes,** and its extension step becomes the
    delegation exercise of AI session 3.
13. **The portfolio lab is rewritten** instead of repaired, because its premise (bonds reliably
    offset shares) is the one notebook 4 takes apart.
14. **Day 6 drops the curve notebook (C16) and reduces the binomial model to a 15-minute lecture**
    to make room for the machine learning session. B.5 says how to restore the curve as an
    8-minute demonstration.
15. **The machine learning notebook uses scikit-learn's `MLPRegressor` with `tanh`,** for the
    reasons in F.1.
16. **FM_intro labs 02 to 07 leave the timetable.** The app has replaced them.
17. **Participant versions of labs are committed to each day's public repository,** with solutions
    kept in the private `fm_labs`.
18. **"Week" becomes "Day" in every repository.**

### G.3 Questions that need the owner

1. **The two assessed team tasks.** When is the work done and when is it due, given six
   consecutive days? Are both still wanted (the equity research report and the momentum
   assignment), with their open items (FM_equity_research task sheet section 3; FM_momentum
   decisions 7 and 8; the presentation dated 15 February 2026)?
2. **Distribution of labs.** `fm_labs` is private and holds the solutions beside the labs. How do
   participants receive a lab, and may the participant versions live in the public day
   repositories (G.2, decision 17)?
3. **Copilot.** Which plan do participants have, who administers it, and is agent mode enabled for
   them? Sessions 3 to 5 depend on it. Who does the dry run in E.1?
4. **Pre-work.** How is completion of the app checked before Day 1, and what happens to a
   participant who arrives without it? Is creating a GitHub account and opening a Codespace part of
   the pre-work, or the first 25 minutes of Day 1 as assumed? How is the app served to
   participants?
5. **Decision C16** (the Day 3 curve discounting Day 6 options) is cut from class in this plan.
   Accept, or restore as the 8-minute demonstration?
6. **Evenings.** The plan assumes no required work after 17:00. Confirm.
7. **Were the FM_intro labs assessed?** Lab 02 says "Worth 1 mark each". If labs carry marks, the
   retired labs and the new ones need a decision.
8. **Is one new dependency acceptable** (`scikit-learn` in FM_options)?
9. **The class size and the number of instructors.** The hands-on timings assume one instructor
   and one assistant for about 20 to 25 participants; with one instructor alone, add 5 minutes to
   each lab and take it from the buffer.
