# Day 2 (FM_equity_research): amended run sheet and notebook outlines

Prepared 24 December 2026 by the allocation step of the six-day refit. Design only: nothing in any
repository was changed when this file was written. It amends `DELIVERY_PLAN.md` section B.1 and is the
specification the Day 2 builders work to. Where it differs from B.1, this file wins. It applies the
coordinator rulings (a) to (k), in particular (e) learning by doing and (f) at least 20 minutes of
real slack.

Abbreviations: O opening, briefing and wrap-up; L lecture; W walk-through; H hands-on; LAB lab; AI
the AI session; B buffer ("time in hand" in anything a participant reads).

Cell numbers are zero-based positions in the notebooks at HEAD (`a2417a9`). "Old" means the
notebook at HEAD; "new" means after the refit.

---

## 1. How the day was timed

Pace: the second Day 3 verifier's (the stricter of the two). Walk-through: 0.8 minute a code cell,
plus 0.5 for a cell of 20 lines or more, plus 0.5 for a deliberate error, plus 1.5 for each
"Predict the output", plus 1 minute per 350 words of text. Lecture: 0.4 minute a cell, 1 minute per
250 words, 1 minute a prediction. 1.5 minutes to open each new notebook and run its first cell.
Hands-on steps estimated one by one for three quarters of the room.

Findings on the plan's own run sheet (B.1), timed at that pace:

1. **The morning is generous and the afternoon is not.** The plan's morning content (notebooks 1 and
   2, notebook 3 sections 1 to 4) needs about 137 of 180 minutes. The plan's afternoon (notebook 3
   sections 5 to 8 and 10, notebook 4 sections 1 to 3, notebook 6, the lab, the AI session, the task
   briefing) needs about 175 of 180 once the lab is given 38 minutes and the AI session 55 (both were
   about 10 per cent short on Day 3). Notebook 4 sections 1 to 3 alone need 24 minutes against the 15
   allowed.
2. **Two stretches had nothing typed.** 10:45 to 11:36 in notebook 2 was 51 minutes with two
   predictions and no typed step before the first exercise, and 13:30 to 14:03 was a 33-minute
   walk-through, again with predictions only.
3. **The lab used things that were not taught in class**: `pd.ExcelWriter` and reading a written
   workbook back (notebook 4 section 5 was after class), and `build_report` with a content
   dictionary (notebook 6 was a watched demonstration).

What this run sheet changes:

- Notebook 3 sections 5 and 6 (discounting, terminal value) move before lunch, where there is room.
- Notebook 1 exercises are done where their section ends, not in one block at 10:10.
- Seven small hands-on steps are added (section 4 below). The longest stretch without a
  prediction, a typed step or an exercise is now about 14 minutes.
- Four passages beyond the plan move to Part B (section 5 below), all from the afternoon or from
  notebook 2: the labelled summary table of notebook 2, the forecast-sheet read and the
  "copy that lost its values" experiment of notebook 4, and "values that change every time".
- Two short passages are new in Part A so that the lab uses only what was taught: notebook 4
  section 4 (write two sheets, read one back, `assert`) and notebook 6 section 3 (the finished
  report in one call).
- The lab is 38 minutes (30 before the break for steps 1 to 6, 8 after it for step 7 and the
  check). The AI session is 55 minutes.

---

## 2. Run sheet

| Time | Min | Type | Content | Pace estimate |
|---|---|---|---|---|
| 09:00 | 15 | O | Quiz on Day 1 (`read_csv`, `loc`, `pct_change`, importing your own module, a Git branch). Today's outcomes. From today AI assistants are allowed, with disclosure | 15 |
| 09:15 | 11 | W | Notebook 1, sections 1 and 2: the snapshot, selecting by date (one prediction) | 10.6 |
| 09:26 | 6 | H | Notebook 1, exercise 1 (BHP's close on the last day of FY2026) | 6 |
| 09:32 | 10 | W 7, H 3 | Notebook 1, section 3: missing values, alignment, `assert`; ends with **hands-on: two asserts of your own** | 10.0 |
| 09:42 | 13 | L 5, W 8 | Notebook 1, section 4: two kinds of closing price, what yfinance returns by default, which series for which job, `load_prices` | 11.8 |
| 09:55 | 7 | H | Notebook 1, exercise 2 (BHP price return and total return over five years) | 7 |
| 10:02 | 19 | W 16, H 3 | Notebook 1, sections 5 and 6: returns compound (one prediction), `np.isclose`, rebasing, relative performance is a ratio, the unfair comparison; includes **hands-on: BHP relative to the index**. Volatility and correlation are Day 1 recap: run the cells, do not re-teach | 18.6 |
| 10:21 | 3 | W | Notebook 1, section 7: month-end prices with `resample("ME").last()` | 2.1 |
| 10:24 | 6 | B | Time in hand | |
| 10:30 | 15 | | *Break* | |
| 10:45 | 12 | L 2, W 10 | Notebook 2, sections 1 and 2: where fundamentals come from; reading an income statement; never assume a row exists | 11.5 |
| 10:57 | 3 | H | Notebook 2, section 2: **hands-on: is the row there?** | 3 |
| 11:00 | 11 | W | Notebook 2, sections 3 and 4: company information and `.get()`; EPS and P/E for CBA | 10.6 |
| 11:11 | 12 | W | Notebook 2, section 5: the BHP currency trap (one prediction), which rate, reconciling with an independent figure, market capitalisation and enterprise value | 11.7 |
| 11:23 | 10 | W | Notebook 2, section 6: trailing and forward P/E; `raise`; "not meaningful" (one prediction) | 9.8 |
| 11:33 | 3 | W | Notebook 2, section 7: from cells to `ratios.py` | 3.2 |
| 11:36 | 13 | H | Notebook 2, exercises 1 and 2 (P/E at a lower price; book value per share of BHP in AUD) | 13 |
| 11:49 | 5 | L | Notebook 3, section 1: what a DCF is, and what it is not | 3.6 |
| 11:54 | 3 | W | Notebook 3, section 2: inputs in one place | 3.1 |
| 11:57 | 6 | W | Notebook 3, section 3: forecasting free cash flow | 5.5 |
| 12:03 | 7 | W 4, H 3 | Notebook 3, section 4: the discount rate; ends with **hands-on: the WACC at 60 per cent equity** | 6.3 |
| 12:10 | 2 | W | Notebook 3, section 5: discounting the forecast | 2.2 |
| 12:12 | 9 | W | Notebook 3, section 6: terminal value (a deliberate error, one prediction) | 8.0 |
| 12:21 | 9 | B | Time in hand. If not needed, go on into notebook 3, section 7 | |
| 12:30 | 60 | | *Lunch* | |
| 13:30 | 4 | W | Notebook 3, section 7: from enterprise value to value per share; the level-perpetuity check | 3.9 |
| 13:34 | 6 | W | Notebook 3, section 8: the sensitivity table (one prediction) | 5.7 |
| 13:40 | 8 | H | Notebook 3, exercise 1 (a 13 per cent margin) | 8 |
| 13:48 | 4 | L | Notebook 3, section 9: from value today to a price target, implied return, rating | 3.8 |
| 13:52 | 14 | W 12, H 2 | Notebook 4, sections 1 and 2: Excel and pandas; reading by label; includes **hands-on: one more value by its label** | 13.9 |
| 14:06 | 7 | W | Notebook 4, section 3: cached values, not formulas; the file nothing has calculated (one prediction) | 6.6 |
| 14:13 | 5 | W 2, H 3 | Notebook 4, section 4: writing to Excel; **hands-on: read back what you wrote** | 4.2 |
| 14:18 | 8 | L 3, W 5 | Notebook 6, sections 1 to 3: what a report contains (L); the finished report in one call, run by everyone, PDF opened (W). Section 2 is not presented now: it is used in the 16:18 briefing | 7.5 |
| 14:26 | 30 | LAB | Day 2 Lab 1: a bear case for Kurrajong, steps 1 to 6 | 30 |
| 14:56 | 4 | B | Time in hand (the lab carries on) | |
| 15:00 | 15 | | *Break* | |
| 15:15 | 8 | LAB | Day 2 Lab 1, step 7 (rebuild the PDF) and the check against the stated values | 8 |
| 15:23 | 55 | AI | AI session 1: specify and verify | 55 |
| 16:18 | 17 | O | Assessed team task: `task_sheet.ipynb` sections 1 and 4 to 11, with notebook 6 section 2 as the map; teams formed; each leader creates the repository; workstreams allocated | 17 |
| 16:35 | 10 | B | Time in hand | |
| 16:45 | 15 | O | Wrap-up against the outcomes, exit ticket, what is after class, Day 3 | 15 |

### Totals by activity (minutes)

| | O | L | W | H | LAB | AI | B | Total |
|---|---|---|---|---|---|---|---|---|
| Opening and wrap-up | 30 | | | | | | | 30 |
| Block 1 (09:15 to 10:30) | | 5 | 45 | 19 | | | 6 | 75 |
| Block 2 (10:45 to 12:30) | | 7 | 70 | 19 | | | 9 | 105 |
| Block 3 (13:30 to 15:00) | | 7 | 36 | 13 | 30 | | 4 | 90 |
| Block 4 (15:15 to 16:45) | 17 | | | | 8 | 55 | 10 | 90 |
| **Day** | **47** | **19** | **151** | **51** | **38** | **55** | **29** | **390** |

In-class minutes by notebook: notebook 1, 69; notebook 2, 64; notebook 3, 54 (32 before lunch and
22 after); notebook 4, 26; notebook 5, 0; notebook 6, 8; lab 38; AI session 55. Notebooks sum to 221,
which is L + W + H.

Participants type, predict or decide in 51 (H) + 38 (LAB) + about 39 of the AI session = 128
minutes, 33 per cent of contact time, plus eight predictions inside the walk-throughs.

### Real slack at the verifier's pace

| Block | Available | Content at the pace | Real slack | Buffer on the sheet |
|---|---|---|---|---|
| 1 | 75 | 66.1 | 8.9 | 6 |
| 2 | 105 | 91.5 | 13.5 | 9 |
| 3 | 90 | 83.6 (53.6 and 30 of lab) | 6.4 | 4 |
| 4 | 90 | 80 | 10 | 10 |
| **Day** | **360** | **321.2** | **38.8** | **29** |

The lab is counted at 38 minutes and the AI session at 55, which are already the realistic
figures, not the plan's 35 and 50. If the lab needed 42 and the AI session 58 the day would still
have about 32 minutes. Block 3 is the tight one, so two standing instructions go in the
instructor notes: (1) when Block 2 runs to time at 12:21, do notebook 3 section 7 before lunch;
(2) the lab starts at 14:26 whatever has happened: if notebook 6 has not been reached, show its
section 3 as the first two minutes of the lab's step 7 after the break.

### If the day runs late, cut in this order

Nothing here is needed by the lab, the AI session or a later slot.

1. Notebook 1, section 7, month-end prices (3 minutes). Days 4 and 5 show `resample` again when
   they use it.
2. Notebook 2, exercise 1, P/E at a lower price (6 minutes). Keep exercise 2: it practises the
   currency conversion.
3. Notebook 4, section 3, cached values (7 minutes). Say in two sentences that pandas reads the
   value Excel last saved, and go to section 4.
4. Notebook 3, exercise 1, a 13 per cent margin (8 minutes). The lab's steps 2 and 3 practise the
   same thing.
5. Notebook 1, the hands-on step in section 6, BHP relative to the index (3 minutes).

That is 27 minutes. **Never cut:** notebook 1 sections 3 and 5 (`assert`, `np.isclose`: every later
check uses them); notebook 3 sections 2 to 9 (the lab and the AI session use all of it; the level
perpetuity in sections 6 and 7 is the AI session's main check); notebook 4 section 4 and notebook 6
section 3 (the lab's steps 5 and 7); notebook 2 section 6 (`raise` is assumed by Day 3).

---

## 3. Outcomes, and where each is delivered and practised

| Outcome (B.1) | Taught | Practised by participants |
|---|---|---|
| 1. Load a date-indexed price table, say which close it holds, compare a share with the index on the same basis | Notebook 1, sections 1 to 6 | Exercises 1 and 2; the two asserts; BHP relative to the index |
| 2. Read a statement; EPS and P/E in one currency and dated; check against an independent figure | Notebook 2, sections 2 to 6 | "Is the row there?"; exercises 1 and 2 |
| 3. Build a small DCF and a sensitivity table, checking each step with `assert` | Notebook 3, sections 1 to 9 | The WACC step; exercise 1; lab steps 1 to 4 and 6 |
| 4. Read a valuation from a workbook by label, explain a cached value, write results back | Notebook 4, sections 1 to 4 | "One more value by its label"; the prediction in section 3; "read back what you wrote"; lab step 5 |
| 5. Specify a coding task for an AI assistant and verify what comes back | AI session 1 | Exercises A, B and C of the session |

---

## 4. The hands-on steps added (ruling e)

Each is a `### Hands-on: <title> (<n> minutes)` subsection inside the named section, in the form
Day 3 uses (see `/home/user/FM_yield_curve/6_duration_and_dv01.ipynb`, "Hands-on: twice the
holding"): a short task in markdown, an empty code cell containing only
`# Hands-on: write your code here`, a collapsed `<details><summary>Solution</summary>` cell, then a
"**What happened:**" line. Every solution must be executed by the builder in a scratch copy and the
quoted result checked. Each uses only names defined earlier in Part A. Expected results below were
computed from the data and modules at HEAD on 24 December 2026; the builder confirms them.

| # | Where | Task | Expected result |
|---|---|---|---|
| H1 | Notebook 1, end of section 3 (after old cell 31) | "Two asserts of your own (3 minutes)". (a) Write an `assert`, with a message, that `BHP.AX` has no missing closes in `prices`. (b) The text says `dropna()` removed three rows: write an `assert` that `len(prices) - len(aligned)` equals 3. Then decide: what would you see if you changed the 3 to a 2? Try it, read the last line, and change it back | Both pass silently. With 2: `AssertionError` followed by the participant's own message. The solution cell holds only the two passing asserts |
| H2 | Notebook 1, section 6, after "Relative performance is a ratio" (after old cell 73, before "The unfair comparison") | "BHP relative to the index (3 minutes)". Predict first: BHP ended at 253.2 and the index at 161.4; did BHP outperform by about 57 per cent or by about 92 per cent? Then compute `relative_bhp` from `rebased` as the cell above did for CBA, and print the last value and the relative return | Ratio x 100 on the last day 156.9; relative return 56.9%. 92 is the difference of the two lines in points, which is not a return |
| H3 | Notebook 2, section 2, after "Never assume a row exists" (after old cell 20, before the optional live cell) | "Is the row there? (3 minutes)". (a) With `in`, test whether `EBIT` is a row of `income` (BHP) and of `income_cba`. (b) Print BHP's `Total Revenue` for FY2026 in billions with one decimal. (c) Decide without running it: what would `income_cba.loc["EBIT"]` do? | `True`, `False`; 58.8 (58,760,000,000; the currency is still the open question of section 2); a `KeyError` |
| H4 | Notebook 3, end of section 4 (after old cell 26) | "The WACC at 60 per cent equity (3 minutes)". Predict: with more debt in the mix, is the WACC above or below 9.0%? Then call your `wacc` function with the same costs and `weight_equity` 0.60, store it as `wacc_60` (not in `inputs`, not as `wacc_value`) and print it as a percentage | 8.04% (0.60 x 10.6% + 0.40 x 4.2%). Lower, because debt is the cheaper source. The "What happened" line adds one caution: in practice more debt also raises the cost of equity and of debt, which this arithmetic leaves out |
| H5 | Notebook 4, section 2.3, after old cell 17 first paragraph (before "2.4 Why by label") | "One more value by its label (2 minutes)". Read the terminal growth rate from `inputs_sheet` by its label, store it as `terminal_growth_from_sheet`, and `assert` with `np.isclose` that it is 0.025. The labels were printed in the cell above | 0.025; the assert passes |
| H6 | Notebook 4, section 3.2 (old cells 34 to 36): a prediction, not a typed step | Insert "**Predict the output** before you run the next cell. The file holds two typed numbers and the formula `=B1+B2`. Nothing has calculated it. What will pandas show for the total: 5, the text `=B1+B2`, or something else?" between old cells 34 and 35 | `NaN`. The existing "What happened" paragraph of old cell 36 already explains it |
| H7 | Notebook 4, new section 4 (see the outline) | "Read back what you wrote (3 minutes)". Read the `Valuation` sheet of `output/kjl_from_class.xlsx` with `pd.read_excel(..., index_col=0)` (the headings of a file written by pandas are in its first row, so `header` is not needed), take the value per share by its label, and `assert` with `np.isclose` that it equals `value_per_share_from_sheet` | A$3.6283; the assert passes |

Existing in-class exercises and predictions that stay where they are: notebook 1 predictions in
sections 2 and 5; notebook 2 predictions in sections 5 and 6; notebook 3 predictions in sections 6
and 8. Exercises: notebook 1 exercises 1 and 2; notebook 2 new exercises 1 and 2; notebook 3
exercise 1.

**Longest stretches without a prediction, a typed step or an exercise:** 11:00 to about 11:14
(notebook 2 sections 3 and 4 and the start of 5); 11:49 to 12:06 (notebook 3 sections 1 to 4, before
the WACC step), 17 minutes; 13:48 to about 14:02. None is near 30.

---

## 5. What moves to Part B beyond the plan, and why

| # | Passage | Minutes | Goes to | Why it is safe |
|---|---|---|---|---|
| a | Notebook 2, old section 9 from "### One labelled table for both companies" (old cells 104 to 110 first half) | 4.3 | G3, intact | The plan asked for a new, shorter table in Part A. Moving the verified table whole is a move and not a rewrite (ruling i), and nothing in class uses the table. Exercises 1 and 2 use only `ratios.describe_pe` and `ratios.usd_to_aud` |
| b | Notebook 4, old section 2.5 "The forecast sheet" (end of old cell 19 from the "### 2.5" heading, cells 20 to 22, start of cell 23 up to the "### 2.6" heading) | 2.0 | Start of G2 | `dcf_sheet` is used only by old section 4, which is G2 |
| c | Notebook 4, old section 3.2 from "**Predict the output.** We load the Kurrajong workbook" (second half of old cell 36, cells 37 to 40, first part of cell 41 up to the "### 3.3" heading) | 3.2 | G1 | The three-cell workbook (kept) already shows what a missing cached value is. Old cell 63 refers back to this prediction and is in G2, after G1 |
| d | Notebook 4, old section 3.3 "Trap 2: values that change every time" (rest of old cell 41) | 0.6 | G1 | Text only |

Moved by the plan and kept as moved: notebook 1 "Monthly returns", "Calendar-year returns" and
section 8; notebook 2 sections 7 and 8 and "The pattern to avoid"; notebook 3 "The reverse
question", section 9 (to the AI session) and section 11; notebook 4 sections 4 to 7; notebook 5
whole; notebook 6 sections 2 to 9.

Nothing is CUT from the repository. The plan marks nothing CUT on Day 2.

---

## 6. File map (old to new)

No notebooks merge on Day 2, so the numbering ruling changes no file name.

| Old file | New file | Change |
|---|---|---|
| `1_prices_and_returns.ipynb` | `1_prices_and_returns.ipynb` | Part A and Part B |
| `2_statements_and_ratios.ipynb` | `2_statements_and_ratios.ipynb` | Part A and Part B; exercises renumbered |
| `3_dcf_valuation.ipynb` | `3_dcf_valuation.ipynb` | Part A and Part B; "Using AI well" leaves |
| `4_excel_csv_and_web_tables.ipynb` | `4_excel_csv_and_web_tables.ipynb` | Part A and Part B; new section 4 |
| `5_fpdf2_layout_guide.ipynb` | `5_fpdf2_layout_guide.ipynb` | Extension notebook: Part B only, sections G1 to G6 |
| `6_building_the_report.ipynb` | `6_building_the_report.ipynb` | Part A (3 sections) and Part B |
| `task_sheet.ipynb` | `task_sheet.ipynb` | Pointers and "week" wording only |
| (new) | `ai_session/AI_1_specify_and_verify.ipynb` | Built to plan E.4; takes old notebook 3 section 9 |
| (new) | `ai_session/samples/sensitivity_good.py`, `sensitivity_from_weak_prompt.py`, `sensitivity_faulty_1.py`, `sensitivity_faulty_2.py` | Each headed "written by the course team for this exercise" |
| (new) | `AI_USE.md` | Three-line disclosure template |
| (new) | `kurrajong_report.py` | Teaching module holding `build_kurrajong_content(chart_path)`, moved from `tests/kurrajong_content.py`, which becomes a two-line re-export so that the test import and the public name stay |
| (new) | `tools/check_in_class_path.py`, `tools/check_pointers.py` | Copied from FM_yield_curve and adapted |
| (new, private) | `/home/user/fm_labs/FM_equity_research_lab01.ipynb` and `FM_equity_research_lab01_sol.ipynb` | Day 2 Lab 1 |
| (new, private) | `/home/user/fm_labs/instructor/Day2_INSTRUCTOR_NOTES.md`, `Day2_private_notes.md` | Rulings b and c |

The README section "Renamed in the six-day refit" says that no file was renamed and gives the
section and exercise map below.

### Section map (old label to new label)

| Notebook | Old | New |
|---|---|---|
| 1 | Sections 1 to 6 | 1 to 6 |
| 1 | Section 7, up to and including the note on `"ME"` and `"YE"` | 7 "Month-end prices with `resample`" |
| 1 | Section 7, "Monthly returns" and "Calendar-year returns" | G1 "Monthly and calendar-year returns" |
| 1 | Section 8 | G2 "A first rolling window" |
| 1 | Exercises 1 to 5 | 1 to 5 (1 and 2 in class) |
| 2 | Sections 1 to 6 | 1 to 6 |
| 2 | Section 7 | G1 "Dividend yield over twelve months" |
| 2 | Section 8 | G2 "ROA and ROE" |
| 2 | Section 9, up to and including the `importlib.reload` cell | 7 "From cells to `ratios.py`" |
| 2 | Section 9, "One labelled table for both companies" | G3 "One labelled table for both companies" |
| 2 | Section 9, "The pattern to avoid" | G4 "The pattern to avoid" |
| 2 | Exercise 2; 3; 1; 4; 5 | Exercise 1; 2 (in class); 3; 4; 5 (after class) |
| 3 | Sections 1 to 7 | 1 to 7 |
| 3 | Section 8, up to "The reverse question" | 8 "Sensitivity table" |
| 3 | Section 8, "The reverse question" | G1 "The reverse question" |
| 3 | Section 9 "Using AI well" | `ai_session/AI_1_specify_and_verify.ipynb` |
| 3 | Section 10 | 9 "From value today to a price target" |
| 3 | Section 11 | G2 "The module" |
| 3 | Exercises 1 to 5 | 1 to 5 (1 in class) |
| 4 | Sections 1; 2.1 to 2.4; 2.6 | 1; 2.1 to 2.4; 2.5 |
| 4 | Section 2.5 | G2.1 |
| 4 | Sections 3.1; 3.2 up to the three-cell workbook | 3.1; 3.2 |
| 4 | Section 3.2 from the workbook copy; 3.3 | G1.1; G1.2 |
| 4 | (new) | 4 "Writing to Excel, and reading it back" |
| 4 | Section 4 (4.1 to 4.6) | G2 (G2.2 to G2.7) |
| 4 | Section 5 (5.1 to 5.4) | G3 (G3.1 to G3.4) |
| 4 | Section 6 (6.1 to 6.4) | G4 (G4.1 to G4.4) |
| 4 | Section 7 (7.1 to 7.8) | G5 (G5.1 to G5.8) |
| 4 | Exercises 1 to 5 | 1 to 5 (all after class) |
| 5 | Sections 1 to 6 (and n.m) | G1 to G6 (and Gn.m) |
| 6 | Section 1 | 1 |
| 6 | Section 10 | 2 "How this maps to the assessed task" |
| 6 | (new) | 3 "The finished report in one call" |
| 6 | Sections 2 to 9 | G1 to G8 |
| 6 | Exercises 1 to 5 | 1 to 5 (all after class) |

---

## 7. Final outline of every notebook

Every notebook follows the Day 3 shape (reference: `/home/user/FM_yield_curve/2_classes_and_objects.ipynb`):
title cell with the "In class today" box and the Part A objectives; "Before you start" and the
setup cell; a markdown cell that is exactly `# Part A: In class`; sections 1 to n; "Your turn (in
class)"; "Recap"; a markdown cell that begins exactly `# Part B: Going further (after class)`
followed by the line "Nothing in class depends on this part. It uses the variables of Part A, so run
Part A first."; sections G1 to Gn; "Your turn (after class)"; "Next". "Week N" becomes "Day N" and
"this week" becomes "today" throughout. Pointers to FM_intro name Day 1 and the idea, not a section
number (ruling g). Pointers to Day 3 name the day and the idea.

### Notebook 1: `1_prices_and_returns.ipynb`

**In class today box:** 69 minutes. 09:15 sections 1 and 2 (11, together); 09:26 exercise 1 (6,
hands-on); 09:32 section 3 with its hands-on step (10); 09:42 section 4 (13, together); 09:55
exercise 2 (7, hands-on); 10:02 sections 5 and 6 with a hands-on step (19); 10:21 section 7 (3).
Part B: about 35 minutes with its three exercises.

**Objectives (Part A):** the first five of the present six, with the sixth reduced to "Turn daily
prices into month-end prices with `resample`". Rolling windows are named in the Part B line.

**Part A**

| New section | Source (old cells) | Notes |
|---|---|---|
| Before you start, setup | 1, 2 | "four parts of Day 1" (verification item M3); Day 1 pointers by idea |
| 1 The data for today | 3 to 7 | Heading "The data for this week" becomes "The data for today" |
| 2 Selecting by date | 8 to 18 | |
| 3 Missing values and alignment; `assert` | 19 to 31, then H1 | |
| 4 Two kinds of closing price | 32 to 50 | Unchanged. "Section 6 shows what goes wrong" stays true |
| 5 Returns | 51 to 65 | "the subject of week 5" becomes "Day 5"; "Later weeks" becomes "Later days" |
| 6 Rebasing and relative performance | 66 to 73, then H2, then 74 to 77 | |
| 7 Month-end prices with `resample` | 78 to 81, and the first paragraph of 82 (the note on `"ME"` and `"YE"`) | Split old cell 82 at "### Monthly returns" |
| Your turn (in class) | 101 reworded; 102 to 107 | Exercise 1 (done after section 2) and exercise 2 (done after section 4). The intro says when each is done |
| Recap | 117 | Keep all bullets that describe Part A. The `resample` bullet keeps month-end prices; its `"YE"` and `rolling` halves move to a one-line pointer "Part B: calendar-year returns and rolling windows" |

**Part B**

| New section | Source (old cells) | Notes |
|---|---|---|
| G1 Monthly and calendar-year returns | rest of 82, 83 to 88 | Uses `monthly` and `aligned` from Part A |
| G2 A first rolling window | 89 to 100 | "Section 5 gave one volatility figure" stays true. "Week 4 turns windows like these into trading rules" becomes "Day 4". Add one line under the heading: "Day 4 teaches rolling windows in class" |
| Your turn (after class) | 108 to 116 | Exercises 3, 4 (needs G1), 5 (needs G2). Exercise 3 needs only Part A and is the "time in hand" exercise |
| Next | 118 | |

**B.7 restatements:** none (the plan's path ran clean, and no Part A cell uses `monthly_returns`,
`yearly_returns`, `ma_200` or `rolling_volatility`).

### Notebook 2: `2_statements_and_ratios.ipynb`

**In class today box:** 64 minutes. 10:45 sections 1 and 2 (12, together); 10:57 hands-on in
section 2 (3); 11:00 sections 3 and 4 (11); 11:11 section 5 (12); 11:23 section 6 (10); 11:33
section 7 (3); 11:36 exercises 1 and 2 (13, hands-on). Part B: about 45 minutes with its three
exercises. The box says that Part B sections G1 and G2 (dividend yield, ROA and ROE) are needed for
the assessed task's key ratios.

**Objectives (Part A):** as now, with the third reduced to "compute EPS, trailing and forward P/E,
market capitalisation and enterprise value, with every figure in one currency and labelled with its
date" (dividend yield, ROA and ROE are named in the Part B line).

**Part A**

| New section | Source (old cells) | Notes |
|---|---|---|
| Before you start, setup | 1, 2 | Setup cell unchanged: `load_dividends` stays imported for Part B |
| 1 Where fundamentals come from | 3 | |
| 2 Reading an income statement | 4 to 20, then H3, then 21 | |
| 3 Company information is a dictionary | 22 to 29 | In the field table: "Section 7 works out which one to believe" becomes "Part B, section G1, works out which one to believe" |
| 4 EPS and P/E for a company that reports in AUD | 30 to 39 | Old cell 36: reword "Notebook 1 dropped the last row because the index had no value for it yet" to match notebook 1 ("because the index has no value for it in this snapshot"), verification item M4 |
| 5 Currency: the BHP trap | 40 to 59 | Last line "Section 8 uses that" becomes "Part B, section G2, uses that" |
| 6 Trailing and forward P/E; "not meaningful" | 60 to 74 | "Exercise 2 asks what it means" becomes "Exercise 1 asks" |
| 7 From cells to `ratios.py` | 98 to 103, with cell 101 split | See B.7 below. In old cell 102 "exercise 1 invites you to" becomes "exercise 3 invites you to" |
| Your turn (in class) | 111 intro reworded; 114 to 119 | New exercise 1 (old 2) and new exercise 2 (old 3). Both solutions use only Part A names (`ratios`, `price_cba`, `diluted_eps_cba`, `forward_eps_cba`, `balance`, `balance_date_rate`, `price_bhp`, `as_at`, `info`) |
| Recap | 126 | Part A bullets. The dividend, franking, ROA and ROE bullets and the last bullet's "never print results from variables that a failed run could have left stale" move into a short "Part B adds" list |

**Part B**

| New section | Source (old cells) | Notes |
|---|---|---|
| G1 Dividend yield over twelve months | 75 to 90 | Add under the heading: "Your team needs this for the assessed task." "`raise` from section 6" and "the `lastDividendValue` trap from section 3" stay true |
| G2 ROA and ROE | 91 to 97 | Same note. "following the table in section 6" stays true |
| G3 One labelled table for both companies | New first cell holding the two asserts taken out of old cell 101; then 104 to 110 first half | Cells 105, 107 and 109 unchanged |
| G4 The pattern to avoid | rest of 110 | "the last-payment mistake of section 7" becomes "of section G1" |
| Your turn (after class) | 111 second half; 112, 113; 120 to 125 | New exercise 3 (old 1, payout ratio, needs G1), 4 (needs G1), 5 (harder; needs only Part A). In old cell 111 "following the table in section 6" stays true |
| Next | 127 | |

**B.7 restatement:** old cell 101 fails in Part A with `NameError: dividends_cba`. Split it. Part A
keeps the six asserts that use Part A names and the final `print`. The two lines
`assert np.isclose(ratios.calculate_trailing_dividends(dividends_cba, as_at), 5.05)` and
`assert round(ratios.calculate_grossed_up_yield(0.04), 5) == 0.05714` become the first code cell of
G3 with a one-line introduction ("The module's dividend functions agree with the cells of G1 too")
and their own `print`. In old cell 102 the sentence about `float("nan")` stays in Part A. In old
cell 98 the bullet list of what `ratios.py` adds stays as it is. No other Part A cell depends on
old sections 7 and 8.

### Notebook 3: `3_dcf_valuation.ipynb`

**In class today box:** 54 minutes. 11:49 section 1 (5, lecture); 11:54 sections 2 and 3 (9,
together); 12:03 section 4 with a hands-on step (7); 12:10 sections 5 and 6 (11); lunch; 13:30
sections 7 and 8 (10); 13:40 exercise 1 (8, hands-on); 13:48 section 9 (4, lecture). Part B: about
40 minutes with its four exercises. The box names the lab (14:26) and the AI session (15:23) as the
two places this notebook is used again today.

**Objectives (Part A):** the present list without the last bullet ("specify the same task for an AI
assistant", which is the AI session's objective).

**Part A**

| New section | Source (old cells) | Notes |
|---|---|---|
| Before you start, setup | 1, 2 | "There is one chart, in section 8" becomes "in Part B, section G1". "Week 3 (FM_yield_curve) treats discounting properly" becomes "Day 3". "section 11 puts the two side by side" becomes "Part B, section G2". Setup comment "the chart in section 8" becomes "the chart in section G1" |
| 1 What a DCF is, and what it is not | 3 | |
| 2 Inputs in one place | 4 to 8 | "notebook 6 uses for the report" stays true |
| 3 Forecasting free cash flow | 9 to 19 | |
| 4 The discount rate | 20 to 26, then H4 | |
| 5 Discounting the forecast | 27 to 31 | |
| 6 Terminal value | 32 to 42 | "Exercise 5 shows" stays true (after class). "treat the result as a range (section 8)" stays true |
| 7 From enterprise value to value per share | 43 to 49 | |
| 8 Sensitivity table | 50 to 55, and the first paragraph of 56 | Split old cell 56 at "### The reverse question" |
| (pointer) | New two-line cell after section 8 | "**Using AI on this.** Today's AI session, `ai_session/AI_1_specify_and_verify.ipynb`, asks an assistant to write this sensitivity table and checks the answer against the values above." Not a numbered section |
| 9 From value today to a price target | 64 to 70, with cells 69 and 70 split | See B.7 below |
| Your turn (in class) | 76 reworded; 77 to 79 | Exercise 1. Uses `dcf.project_free_cash_flows`, `dcf.dcf_valuation`, `wacc_value`, `dcf_result`: all Part A |
| Recap | 92 | Drop the "With an AI assistant" bullet (it goes to the AI session's recap). The reverse-question bullet becomes a pointer to G1 and says "Day 3 does it in one call with `brentq`" |

**Part B**

| New section | Source (old cells) | Notes |
|---|---|---|
| G1 The reverse question | rest of 56, 57 to 60, then the lines taken out of old cells 69 and 70 | "Week 3 introduces `scipy.optimize.brentq`" becomes "Day 3 uses". The chart is saved to `output/dcf_implied_growth.png` as now |
| G2 The module | 71 to 75 | "from sections 3 to 10" becomes "from sections 3 to 9". Uses `expected_dps` from Part A section 9 |
| Your turn (after class) | 80 to 91 | Exercises 2 to 5; "The bridge in section 7" stays true |
| Next | 93 | |

**B.7 restatement:** old cell 69 fails in Part A with `NameError: grid_values`. Split it. Part A
keeps everything down to and including the first `print` (target, implied return, rating). The
comment line and the three statements that compute and print `cautious_target` and
`cautious_return` move, unchanged, to a new code cell at the end of G1, after old cell 60. In old
cell 70 the Part A text keeps "**What happened**: 21.5% is above 15% ... exactly as the hand
calculation did." and "Keep the chain of reasoning in view. The rating rests on the target, the
target on the value per share, and the value per share on a table that runs from A$2.53 to A$5.69. A
report that shows its sensitivity table lets the reader see that for themselves." The sentence "at
the 1.93% terminal growth the market seems to be pricing in, the same method gives a target of
A$3.49, an implied total return of 10.6% and a rating of Hold" becomes the "What happened" of the
new G1 cell. The numbers do not change. Old cells 61 to 63 (section 9) leave the notebook: the AI
session group takes them from `git show HEAD:3_dcf_valuation.ipynb`.

### Notebook 4: `4_excel_csv_and_web_tables.ipynb`

**In class today box:** 26 minutes. 13:52 sections 1 and 2 with a hands-on step (14); 14:06
section 3 (7); 14:13 section 4 with a hands-on step (5). Part B: about 70 minutes with its five
exercises. The box says "Your team needs Part B sections G4 and G5 for the assessed task."

**Objectives (Part A):** the first two of the present six, plus "Write DataFrames to an Excel
workbook, read one back and check it". The other three are named in the Part B line.

**Part A**

| New section | Source (old cells) | Notes |
|---|---|---|
| Before you start, setup | 1 to 3 | Setup cell unchanged (Part B needs every import). The table of prerequisites points to today's notebooks 1 and 3 by new section labels and to Day 1 by idea |
| 1 Excel and pandas | 4 to 8 | Fix the pronoun in old cell 4 (verification item M2): "`pd.ExcelFile` is used in a `with` block for the same reason as `open()`" |
| 2 Reading by label: 2.1 to 2.3 | 9 to 16, first paragraph of 17, then H5 | |
| 2.4 Why by label and never by position | rest of 17, 18, 19 up to the rule | Split old cell 19 before "### 2.5 The forecast sheet" |
| 2.5 The valuation sheet | the "### 2.6" heading from old cell 23, cells 24 to 26 | Renumbered from 2.6. In old cell 26 "These are the numbers of notebook 3, section 7" stays true |
| 3 Cached values, not formulas: 3.1 | 27 to 32, first sentence block of 33 | |
| 3.2 A file that nothing has calculated | rest of 33, 34, H6 prediction, 35, first two paragraphs of 36 | Heading drops "Trap 1:" because trap 2 is now in Part B; add "(Part B, section G1, shows a second way to lose the values, and a second trap.)" |
| 4 Writing to Excel, and reading it back | New (see below) | |
| Your turn (in class) | New short cell | "The hands-on steps of this notebook are in sections 2 and 4, and the lab that follows uses all of it. If there is time in hand, do exercise 1 in Part B." (Exercise 1 needs only `inputs_sheet`, which is Part A; checked) |
| Recap | 133 | Part A bullets only; the rest under "Part B adds" |

**New section 4 (about 120 words and two code cells, then H7).** Text: a colleague who works in Excel
may want your tables; `to_excel` is the Excel counterpart of `to_csv`; to put several sheets in one
workbook open a `pd.ExcelWriter` in a `with` block and pass it to each `to_excel` call; whenever you
write a file that someone will rely on, read it back and compare. Cell 1:

```python
with pd.ExcelWriter("output/kjl_from_class.xlsx") as writer:
    inputs_sheet.to_excel(writer, sheet_name="Inputs")
    valuation_sheet.to_excel(writer, sheet_name="Valuation")

with pd.ExcelFile("output/kjl_from_class.xlsx") as written:
    print(written.sheet_names)
```

"What happened": one workbook, two sheets; pandas wrote numbers, not formulas (one sentence; Part B
section G3 says more). Then H7. Names used here (`writer`, `written`, `valuation_read_back_in_class`
in the solution) must not collide with Part B: old section 5 uses `written_workbook` and
`valuation_read_back`, so the hands-on solution uses a different name.

**Part B**

| New section | Source (old cells) | Notes |
|---|---|---|
| G1 Two more traps with cached values: G1.1 A copy that lost its values | "Predict the output" half of old cell 36, 37 to 40, first part of 41 | In old cell 41 "(section 4 shows that the Python functions give the same answers)" becomes "(section G2 shows ...)" |
| G1.2 Values that change every time | rest of 41 (old 3.3) | |
| G2 Python reproduces the workbook: G2.1 The forecast sheet | "### 2.5" part of old cell 19, 20 to 22, first paragraph of 23 | |
| G2.2 to G2.7 | 42 to 65 (old 4.1 to 4.6) | Old cell 63's "the Predict question in section 3" becomes "in section G1". Old cell 42 "You now have the same valuation twice" stays |
| G3 Writing to Excel (G3.1 to G3.4) | 66 to 78 (old section 5, whole) | Add a first line: "Part A, section 4, wrote two sheets and read one back. This section writes the results of G2 and looks at what is in the file." "the mirror image of section 3" stays true |
| G4 A CSV with dates: price targets | 79 to 90 | Add under the heading: "Your team needs this for the assessed task." |
| G5 A table from the web, politely | 91 to 117 | Same note |
| Your turn (after class) | 118 to 132 | Exercises 1 to 5 |
| Next | 134 | Notebook 5 is "the extension notebook", not "optional" |

**B.7 restatements:** the plan's path ran clean. With this outline: Part A section 3.1 (old cell 32)
needs `valuation_sheet`, which is why old 2.6 stays in Part A; new section 4 needs `inputs_sheet`,
`valuation_sheet` and `value_per_share_from_sheet`, all Part A. G2 needs `dcf_sheet`, now read at
the top of G2. G1 needs `path`, `openpyxl` and `pd`. Nothing in Part A needs `dcf_sheet`,
`forecast`, `dcf_result` or `sensitivity`.

### Notebook 5: `5_fpdf2_layout_guide.ipynb` (extension notebook)

Not taught in class. Title becomes "5. fpdf2 layout guide (extension notebook)". The box reads "In
class today: not taught. This is the extension notebook for the team member who takes the layout
workstream of the assessed task: about 45 minutes." There is no Part A. After "Before you start" and
the setup cell comes the cell `# Part B: Going further (after class)` with the line "This notebook
has no Part A. It needs nothing from another notebook's kernel." Sections 1 to 6 become G1 to G6
(G2.1 to G2.4, G3.1 to G3.6, G4.1 to G4.3), "Your turn" becomes "Your turn (after class)", exercises
1 to 5 keep their numbers. Words: "optional" becomes "extension"; "Week 3 teaches classes" becomes
"Day 3 teaches classes"; "week 1's two guides" becomes "Day 1's two fpdf2 guides" (they are
after-class reading on Day 1, so say "in the FM_intro repository", not "taught on Day 1"). No cell
moves. `tools/check_in_class_path.py` must treat a notebook whose Part B heading comes before any
numbered section as "whole notebook only".

### Notebook 6: `6_building_the_report.ipynb`

**In class today box:** 8 minutes. 14:18 section 1 (3, lecture) and section 3 (5, everyone runs the
two cells and opens the PDF). Section 2 is used in the 16:18 briefing on the assessed task. Part B,
about 75 minutes, builds the same report step by step and is the reference when your team builds its
own.

**Objectives (Part A):** list what a research report contains and say where each part was produced
today; build the finished two-page report with one function call; say what the assessed task asks
beyond this example. The other two present objectives are named in the Part B line.

**Part A**

| New section | Source (old cells) | Notes |
|---|---|---|
| Before you start, setup | 1, 2, first paragraph of 3 | The prerequisites table is re-pointed with the section map above (for example "Notebook 2, sections 4 to 9" becomes "Notebook 2, sections 4 to 7 and G1 to G3"; "Notebook 3, sections 7, 8 and 10" becomes "7, 8 and 9"; "Notebook 4, sections 2, 6 and 7" becomes "2, G4 and G5"). "In week 1 your team wrote `EAR_generator.ipynb`" becomes "On Day 1". "Notebook 5 is optional" becomes "Notebook 5 is the extension notebook". Setup cell: add `from kurrajong_report import build_kurrajong_content` |
| 1 What a research report contains | rest of 3 | Re-point the "Where you met it" column with the section map (this notebook's own sections 2, 4, 6, 7 become G1, G3, G5, G6; notebook 3 section 10 becomes 9; notebook 4 sections 4, 6, 7 become G2, G4, G5). "By the end of section 8" becomes "By the end of section 3 you will have the finished report, and Part B builds it step by step" |
| 2 How this maps to the assessed task | the "## 10." part of old cell 101, moved | Split old cell 101 at "## 10. How this maps". Re-point: "Section 9" becomes "Section G8"; "the step-by-step cells of section 8" becomes "of section G7"; "(notebook 2 section 5)" stays. Nothing about the task's terms is changed |
| 3 The finished report in one call | New (see below) | |
| Your turn (in class) | New short cell | "There is no exercise here: the lab that follows changes the valuation and rebuilds this report." |
| Recap | 118 | Part A bullets; the rest under "Part B adds" |

**New section 3 (about 130 words and two code cells).** Text: the module `kurrajong_report.py` does
everything Part B does step by step, and returns one dictionary, `content`, that holds every piece
of the report; `build_report(content, path)` lays out the pages. Cell 1:

```python
demo_content = build_kurrajong_content("output/kjl_price_chart_in_class.png")

print(len(demo_content), "pieces:")
print(list(demo_content))
print(demo_content["rating"], demo_content["target_price"], f"{demo_content['implied_total_return']:.1%}")
```

Cell 2:

```python
demo_report_path = build_report(demo_content, "output/KJL_report_in_class.pdf")
print("Wrote", demo_report_path)
```

Then: "Open `output/KJL_report_in_class.pdf` from the file explorer. Find five of the parts listed in
section 1." Expected output: 21 keys; Buy, 3.85, 21.5%. The names `demo_content` and
`demo_report_path` are used so that Part B's `content` and `report_path` are untouched. The builder
confirms the three printed values and the key count against the function.

**Part B**

| New section | Source (old cells) | Notes |
|---|---|---|
| G1 The disclaimer | 4 to 7 | |
| G2 Gathering the pieces | 8 to 26 | |
| G3 Key data and ratios | 27 to 38 | Uses `ratios.calculate_trailing...`, ROE: notebook 2 Part B sections G1 and G2 |
| G4 Valuation block | 39 to 50 | |
| G5 The chart | 51 to 60 | |
| G6 Text | 61 to 70 | |
| G7 Assembling | 71 to 94 and the first part of 95 | "Week 3 teaches classes properly and comes back to this exact block" becomes "Day 3 teaches classes and starts from this block". "The same report in one call" stays here, unchanged, with one added line: "Part A, section 3, did this through `kurrajong_report.py`." |
| G8 Before a report leaves your hands | rest of 95, 96 to 100, first part of 101 | |
| Your turn (after class) | 102 to 117 | Exercises 1 to 5. Fix verification items S1 (exercise 4 statement: `prices` becomes `kjl_prices`) and M1 (exercise 4 solution: `pd.DateOffset(years=1)` becomes `pd.DateOffset(months=12)`), then re-execute the solution |
| Next | 119 | |

**B.7 restatements:** none of the old cells is used in Part A. Part A's two new cells need only the
setup cell and `kurrajong_report.py`. Part B is unchanged in order, so it runs as before; it must
not read `demo_content`.

### `task_sheet.ipynb`

Pointers and wording only (ruling h). Not restructured, not polished. Changes allowed: "week 1" and
"week 2" become "Day 1" and "Day 2" (2 occurrences); pointers re-mapped (notebook 4 section 7
becomes section G5; notebook 4 section 3 on empty formulas becomes sections 3 and G1; notebook 5
section 5 becomes section G5; notebook 2 section 5 stays); one added line under the title: "Briefed
on Day 2 at 16:18. The material the task needs that is not taught in class: notebook 2 Part B (G1,
G2), notebook 4 Part B (G4, G5), notebook 5 and notebook 6 Part B." Section 3 "Owner to confirm" and
every date, weight, team size and criterion stay exactly as they are.

### `ai_session/AI_1_specify_and_verify.ipynb` (new; plan E.4, 55 minutes)

| Part | Section | Minutes | Type | Content |
|---|---|---|---|---|
| A | Box, objectives, Before you start, setup | | | Setup adds the repository root to `sys.path` as AI session 2 does, imports `dcf`, rebuilds `forecast`, `inputs`, `wacc_values`, `growth_values` from `dcf.py` (the notebook 3 base case), and defines `check_candidate(function)`, which runs the five checks and prints pass or fail for each without stopping |
| A | 1 What an assistant is working from | 8 | L | Your words plus the context it is given; it has not run your notebook and does not know your units. The course rule: allowed from today, with disclosure; never paste keys, passwords or personal information. The instructor demonstrates attaching `dcf.py`, inline chat in a cell, and the list of references under a response (product details only as plan E.1 records; anything else "your instructor will show you") |
| A | 2 The checks come first | (inside 1) | W | The text and check cell of old notebook 3 section 9 ("A known value to check against"): 3.6283, 3.8060, 3.4583, 1,000, and `NaN` where growth is at or above the WACC. `check_candidate(dcf.sensitivity_table)` shows five passes |
| A | 3 Exercise A: the weak prompt | 11 | H | In Ask, with nothing attached, type exactly `Write a DCF sensitivity table in Python.` Paste the answer into the `candidate_weak` cell, run `check_candidate(candidate_weak)`, fill a three-row table (units, timing, impossible cells). The cell ships loading `samples/sensitivity_from_weak_prompt.py` so the notebook runs without an assistant |
| A | 4 Exercise B: your specification | 16 | H | Write a five-part specification in a markdown cell (the collapsed model answer is the specified prompt of old section 9). Ask again, run `check_candidate`. If all five pass, ask for a line-by-line explanation and mark any line you could not have written. Ships loading `samples/sensitivity_good.py` |
| A | 5 Exercise C: when it fails | 12 | H | Run the checks on `samples/sensitivity_faulty_1.py` (terminal value discounted one year too many) and `sensitivity_faulty_2.py` (rates treated as percentages) without reading them; diagnose each from the level perpetuity; then give the assistant the failing `assert` and the value returned. The five-step "When it fails" list of old section 9 is the method |
| A | 6 Disclose | 8 | O | Three lines in `AI_USE.md`: which tool, for what, how it was checked. Debrief: which check caught the most |
| A | Recap | | | Includes the bullet removed from notebook 3's recap |
| B | G1 Write it yourself | | | Write `sensitivity_table` by hand and pass the five checks |
| B | G2 A sixth check | | | Add a check of your own (for example that values fall as the WACC rises) and say which fault it would catch that the five do not |

No repository instruction file on Day 2 (plan E.4). Fallback without Copilot: the two shipped
samples stand in for the two answers.

---

## 8. Day 2 Lab 1 (new; plan D.3; private, `/home/user/fm_labs`)

`FM_equity_research_lab01.ipynb` and `FM_equity_research_lab01_sol.ipynb`: "Day 2 Lab 1: a bear
case for Kurrajong, from inputs to report". 38 minutes in pairs: steps 1 to 6 before the break (30),
step 7 and the check after it (8). The instructor distributes it; participants save it in the
top folder of FM_equity_research, beside the modules. Shape and level of detail:
`/home/user/fm_labs/FM_yield_curve_lab01.ipynb` and its `_sol`.

It uses only what Part A taught: notebook 3 sections 2 to 9, notebook 4 sections 2 and 4, notebook 6
section 3. "Before you start" names those sections and gives the base `inputs` dictionary of
notebook 3 ready-made (participants do not retype it).

| Step | Minutes | Task | Check stated in the lab |
|---|---|---|---|
| 1 | 2 | Run the setup: imports, `company = market_data.load_fictional_company()`, the base `inputs` | The four asserts of notebook 3 section 2 |
| 2 | 4 | Make `bear = inputs.copy()` and change three assumptions: revenue growth 2 percentage points lower every year (6, 5, 4, 3, 2 per cent), EBIT margin 11 per cent, equity beta 1.2 | |
| 3 | 9 | Cost of equity and WACC with `dcf.cost_of_equity` and `dcf.wacc`; forecast with `dcf.project_free_cash_flows`; value with `dcf.dcf_valuation` | Level perpetuity: `dcf.dcf_valuation([100] * 5, 0.10, 0.0, 0, 1)["enterprise_value"]` is 1,000. Bear case: cost of equity 11.2%, WACC 9.45%, first-year FCFF 52.016, enterprise value 815.41, value per share A$2.5771 |
| 4 | 3 | `dcf.sensitivity_table` on the bear forecast for the notebook's two grids | The cell at the bear WACC is not on the grid, so the check is that the table falls as the WACC rises, as in notebook 3 section 8 |
| 5 | 6 | Write inputs (as a one-column DataFrame), forecast and sensitivity to `output/kjl_bear_case.xlsx` with `pd.ExcelWriter`, plus a `Valuation` sheet from `pd.DataFrame({"value": bear_result})`; read the valuation back by label and `assert` it equals the Python value | `np.isclose(read_back.loc["value_per_share", "value"], bear_result["value_per_share"])` |
| 6 | 6 | Target, implied total return and rating with `dcf.target_price` (rounded to the cent), `dcf.implied_total_return`, `dcf.rating_from_return` | Target A$2.71, implied total return -13.0%, rating Sell |
| 7 | 8 | After the break. Start from `build_kurrajong_content(...)`, take a copy, replace the rating, target, implied return and the sensitivity table (formatted with `report_tools.format_numbers`), and rebuild as `output/KJL_bear_report.pdf` with `report_tools.build_report`. Then answer in one sentence: which parts of the page still describe the base case? | The file exists and has two pages. The commentary, the forecast table and the valuation table are still the base case: a report whose text and numbers disagree is not finished, which is the point carried into the assessed task |
| Extension (after class) | | Replace the forecast and valuation tables too; find the EBIT margin at which the rating becomes Hold | |

The bear-case numbers above were computed from `dcf.py` at HEAD; the lab builder recomputes every
one and states them in the lab exactly as the solution prints them. The lab must not be copied into
the public repository (ruling d). The public README names the lab and says the instructor
distributes it.

---

## 9. Builder groups

| Group | Files it owns | Reads only |
|---|---|---|
| 1 Prices and ratios | `1_prices_and_returns.ipynb`, `2_statements_and_ratios.ipynb` | |
| 2 DCF and Excel | `3_dcf_valuation.ipynb`, `4_excel_csv_and_web_tables.ipynb` | |
| 3 Report and repository | `5_fpdf2_layout_guide.ipynb`, `6_building_the_report.ipynb`, `task_sheet.ipynb`, `kurrajong_report.py`, `tests/kurrajong_content.py`, `README.md`, `CONTENT_REVIEW.md`, `data/README.md`, `requirements.txt`, module docstrings ("week" wording only), `tools/` | Sections 2, 6 and 7 of this file for the README |
| 4 AI session | `ai_session/` (all), `AI_USE.md` | Old notebook 3 section 9 from `git show HEAD:3_dcf_valuation.ipynb` |
| 5 Lab | `/home/user/fm_labs/FM_equity_research_lab01.ipynb`, its `_sol`, `/home/user/fm_labs/instructor/Day2_INSTRUCTOR_NOTES.md`, `Day2_private_notes.md` | The repository's modules; `tests/kurrajong_content.py` at HEAD for the function |

Shared passages and how they are kept apart:

- Old notebook 3 section 9 goes to the AI session. Group 2 deletes old cells 61 to 63 and leaves the
  pointer cell. Group 4 takes the text from `git show HEAD:3_dcf_valuation.ipynb` and never opens
  the working copy of notebook 3.
- `kurrajong_report.py` is created by group 3 only. Group 5 executes the lab in a scratch folder
  with the modules copied in; if `kurrajong_report.py` is not yet in the repository it makes its
  scratch copy from `git show HEAD:tests/kurrajong_content.py` (the function is the same) and never
  writes the file into the repository.
- Pointers from one group's notebook to another group's notebook use the section map in section 6
  of this file, which is final.

---

## Addendum, 24 December 2026: the run sheet after the first independent verification

This addendum replaces the rows from 11:36 onward in section 2, the totals, the slack table and the cut
order. Everything else above stands as the record of the design. The day's README, the "In class today"
boxes, the lab and the instructor notes follow this version.

**Why.** An independent verifier timed the refitted day at a realistic pace. The walk-throughs agree
with the estimates above. The hands-on work, the lab (about 42 minutes), the AI session (58), the
briefing (20) and restarting Codespaces after lunch (3) do not: real slack was about 19 minutes, not
38.8, and Block 3 overran by a minute. Three moves repair it.

1. **Notebook 2, one exercise is done in class, not two.** The P/E at a lower price moves to Part B as
   exercise 2, for time in hand. Book value per share, which practises the currency conversion, becomes
   exercise 1 and is done at 11:36 in 8 minutes. The two exercises swap numbers. 3, 4 and 5 keep theirs.
   HEAD's exercises 1, 2, 3, 4, 5 are now 3, 2, 1, 4, 5.
2. **Notebook 3, sections 7 and 8 are timetabled before lunch**, at 12:16 and 12:20. After lunch
   everyone runs the notebook again (3 minutes) and goes straight to exercise 1.
3. **The briefing takes 13 minutes on the sheet, not 17.** Teams are formed and workstreams allocated at
   16:18. Each leader creates the repository after class.

The verifier's report gives 12:14 and 12:18 for move 2. That subtracts 7 minutes from the sheet for move
1, which is the saving at the realistic pace. The sheet saves 5 (13 to 8), so the clock times are 12:16
and 12:20.

| Time | Min | Type | Content |
|---|---|---|---|
| 11:36 | 8 | H | Notebook 2, exercise 1 (book value per share of BHP in AUD) |
| 11:44 | 5 | L | Notebook 3, section 1 |
| 11:49 | 3 | W | Notebook 3, section 2 |
| 11:52 | 6 | W | Notebook 3, section 3 |
| 11:58 | 7 | W 4, H 3 | Notebook 3, section 4, with the WACC at 60 per cent equity |
| 12:05 | 2 | W | Notebook 3, section 5 |
| 12:07 | 9 | W | Notebook 3, section 6 |
| 12:16 | 4 | W | Notebook 3, section 7 |
| 12:20 | 6 | W | Notebook 3, section 8 |
| 12:26 | 4 | B | Time in hand |
| 12:30 | 60 | | *Lunch* |
| 13:30 | 3 | W | Restart, and run notebook 3 down to the end of section 8 |
| 13:33 | 8 | H | Notebook 3, exercise 1 |
| 13:41 | 4 | L | Notebook 3, section 9 |
| 13:45 | 14 | W 12, H 2 | Notebook 4, sections 1 and 2 |
| 13:59 | 7 | W | Notebook 4, section 3 |
| 14:06 | 5 | W 2, H 3 | Notebook 4, section 4 |
| 14:11 | 8 | L 3, W 5 | Notebook 6, sections 1 and 3 |
| 14:19 | 30 | LAB | Day 2 Lab 1, steps 1 to 6 |
| 14:49 | 11 | B | Time in hand (the lab carries on) |
| 15:00 | 15 | | *Break* |
| 15:15 | 8 | LAB | Day 2 Lab 1, step 7 |
| 15:23 | 55 | AI | AI session 1 |
| 16:18 | 13 | O | Assessed team task: the briefing, teams formed, workstreams allocated |
| 16:31 | 14 | B | Time in hand |
| 16:45 | 15 | O | Wrap-up |

**Totals (minutes).** O 43, L 19, W 154, H 46, LAB 38, AI 55, B 35: 390. In class by notebook: 1, 69;
2, 59; 3, 57 (42 before lunch, 15 after); 4, 26; 5, 0; 6, 8: 219, which is L + W + H.

| Block | Available | Realistic content (verifier) | Real slack | Buffer on the sheet |
|---|---|---|---|---|
| 1 | 75 | 68.9 | 6.1 | 6 |
| 2 | 105 | 95.4 | 9.6 | 4 |
| 3 | 90 | 82.0 | 8.0 | 11 |
| 4 | 90 | 83.5 | 6.5 | 14 |
| **Day** | **360** | **329.8** | **30.2** | **35** |

**Standing instructions.** (1) Finish notebook 3 section 8 before lunch. If it does not fit, do it at
13:33 and take its 6 minutes from the time in hand at 14:49. (2) The lab starts at 14:19, and at 14:26
at the latest.

**Cut order.** (1) Notebook 1 section 7, 3 minutes. (2) Notebook 4 section 3, 7 minutes. (3) Notebook 3
exercise 1, 8 minutes. (4) The hands-on step of notebook 1 section 6, 3 minutes. That is 21 minutes. The
"never cut" list is unchanged, and notebook 2 exercise 1 joins it.

**Other decisions.** `tools/check_in_class_path.py` stays a separate script and is not part of the test
suite: it needs nbconvert, which participants do not install. Pointers to dictionaries and `.get()`,
`None`, bond pricing, f-string formats, list comprehensions and `str.replace` now say "the pre-work app",
which teaches all of them in its present form. Check them again when Day 1 is settled.
