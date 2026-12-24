# Day 4 run sheet (amended): FM_momentum, backtesting done properly

Written at the ALLOCATE step of the six-day refit, 24 December 2026. It amends section B.3 of
`course_review/DELIVERY_PLAN.md` and is binding on the builders, the labs builder and the
assembler of Day 4. Where this file and the plan differ, this file wins. Where this file is
silent, the plan and the refit brief apply.

Cell numbers in this file are positions in the notebooks as committed at HEAD of FM_momentum
(first cell is 0). "A" after a cell number means the first part of a cell that has to be split,
"B" the second part and "C" the third. Every split is at a heading or a paragraph break that is
quoted. "Tested" below means that the code cells listed for a Part A were executed in order in a
fresh interpreter with the build environment; the builders repeat the test with the two notebook
executions the brief requires.

## 1. What changed from plan B.3, and why

1. **The clock was rebalanced across the four blocks.** Timed with the Day 3 verifier's pace
   (section 3), the plan's morning is comfortable and its last block is not: notebook 7 needs about
   39 minutes against the 28 given, and Block 4 would overrun by about 11 minutes. So notebook 6
   starts before lunch (sections 1 and 2), notebook 5's six-minute lecture moves to straight after
   notebook 4 (it answers notebook 4's last line), and notebook 7 starts before the afternoon break
   (sections 1 to 3 and exercise 1). Block 4 then holds only the 1.5 times fund, the 2009 crash,
   the checklist, the AI session and the assessment briefing.
2. **Hands-on steps were added so that no stretch of about 30 minutes passes without typing or
   deciding** (section 5). Six new small steps, two existing exercises moved to the middle of
   notebook 1, and notebook 7 exercise 1 brought into class.
3. **More material moves to Part B** to leave real slack (section 4): notebook 1 rolling
   volatility; notebook 4 the rerun on 85 shares; notebook 6 the second running example, "A Sharpe
   ratio is an estimate" and "A strategy that trades once a year"; notebook 7 the wrong order of
   arguments, the rolling beta, 1932, the drawdown and the literature note.
4. **The lab is not in the public repository.** Day 4 Lab 1 lives only in the private labs
   repository and the instructor distributes it. Its extension step is the delegation exercise of
   AI session 3.
5. **No file is renamed.** Notebooks stay 1 to 7. Sections are renumbered inside each notebook
   (section 6).

The five outcomes of plan B.3 are unchanged and each is still taught and practised in class:
outcome 1 in notebooks 1 and 2 (two exercises and two hands-on steps); outcome 2 in notebook 3 and
notebook 4 section 4; outcome 3 in notebook 6 (two hands-on steps), notebook 2 section 7 and
notebook 4 section 4; outcome 4 in notebook 7 (exercise 1 and two predictions); outcome 5 in AI
session 3.

## 2. Run sheet

*Superseded in part by sections 8 and 9, which win where they differ.*

Types: O opening, briefing and wrap-up; L lecture; W walk-through; H hands-on; LAB; AI; B buffer.
"Pace" is the realistic estimate of section 3.

| Time | Min | Type | Content | Pace |
|---|---|---|---|---|
| 09:00 | 15 | O | Quiz on Day 3 (`self`, inheritance, `brentq`, what a bootstrap must reprice). Today's outcomes | 15 |
| 09:15 | 10 | W | Notebook 1, sections 1 and 2: loading a price table; moving a date by months; rows are not days | 9.1 |
| 09:25 | 5 | H | Notebook 1, exercise 1 (a financial-year slice of BHP) | 5 |
| 09:30 | 16 | W | Notebook 1, sections 3 to 5: returns three ways; `shift` (one prediction); `rolling` | 14.5 |
| 09:46 | 5 | H | Notebook 1, exercise 2 (a 63-day return two ways) | 5 |
| 09:51 | 9 | W | Notebook 1, sections 6 to 8: two calendars; one chart with `fig, ax`; the equity curve | 8.4 |
| 10:00 | 24 | W 19, H 5 | Notebook 2, sections 1 to 4: the rule; conditions (one prediction); the signal (hands-on, 2); from signal to position (hands-on, 3) | 21.8 |
| 10:24 | 6 | B | If not needed, start notebook 2 section 5 | |
| 10:30 | | | *Break* | |
| 10:45 | 17 | W | Notebook 2, sections 5 to 8: strategy returns and the equity curve; without the lag (one prediction); counting trades; the same thing as functions | 16.9 |
| 11:02 | 13 | H | Notebook 2, exercises 1 and 3 (the rule on BHP; `lag=2`) | 13 |
| 11:15 | 20 | L | Notebook 3, sections 1 to 4, as slides: three ideas; the evidence (two predictions); short selling; how a backtest misleads. Exercise 1 as a show of hands | 20 |
| 11:35 | 21 | W 17, H 4 | Notebook 4, sections 1 to 3: the data; one formation window; two portfolios (hands-on, 4: what did the short make?) | 20.3 |
| 11:56 | 11 | W | Notebook 4, sections 4 to 6: survivorship and the benchmark (one prediction); one function; what did we find? | 10.7 |
| 12:07 | 6 | L | Notebook 5 in two results, shown from the executed notebook: 113 results of exactly zero (G3); 2,388 results are not 2,388 observations (G6) | 6 |
| 12:13 | 13 | W 10, H 3 | Notebook 6, the running example and sections 1 and 2: total return is not enough; CAGR (hands-on, 3) | 12.8 |
| 12:26 | 4 | B | | |
| 12:30 | | | *Lunch* | |
| 13:30 | 40 | LAB | Day 4 Lab 1: buying the dip (distributed by the instructor) | 42 |
| 14:10 | 22 | W 19, H 3 | Notebook 6, sections 3 to 7: volatility; the Sharpe ratio; drawdown (one prediction; hands-on, 3); one table (one prediction); costs | 21.7 |
| 14:32 | 15 | L 2, W 13 | Notebook 7, sections 1 to 3: the question; beta by hand, then SciPy; reading the output | 14.3 |
| 14:47 | 5 | H | Notebook 7, exercise 1 (alpha and beta of BHP) | 5 |
| 14:52 | 8 | B | If not needed, notebook 6 exercise 2 | |
| 15:00 | | | *Break* | |
| 15:15 | 20 | W 18, L 2 | Notebook 7, sections 4 to 6: a fund that is 1.5 times the market (one prediction); the 2009 crash (one prediction); before you believe a backtest | 18.9 |
| 15:35 | 55 | AI | AI session 3: delegating to an agent | 57 |
| 16:30 | 7 | O | Assessment briefing: `Assessment/assignment.ipynb`, the task and its rules | 7 |
| 16:37 | 8 | B | | |
| 16:45 | 15 | O | Wrap-up and exit ticket | 15 |

**Totals (minutes).** O 37; L 30; W 159; H 43; LAB 40; AI 55; B 26 (6, 4, 8 and 8 by block).
Total 390.

**Block sums.** Block 1: 10+5+16+5+9+24+6 = 75. Block 2: 17+13+20+21+11+6+13+4 = 105. Block 3:
40+22+15+5+8 = 90. Block 4: 20+55+7+8 = 90. With the opening and wrap-up, 390.

**In-class minutes by notebook** (for the README contents table and the "In class today" boxes):
notebook 1, 45; notebook 2, 54; notebook 3, 20; notebook 4, 32; notebook 5, 6; notebook 6, 35;
notebook 7, 40; AI session 3, 55. That is 287; with the lab (40), O (37) and B (26), 390.

**Participant-facing version, for the README.** Same rows, with the columns Time, Min, Activity,
Notebook and section, breaks and lunch shown, "Time in hand" for B, and **Hands-on**, **Lab** and
**AI session 3** in bold, as in the FM_yield_curve README. No "Type" and no "Pace" column.

## 3. Timing: the method and the result

Pace, from the second Day 3 verification: walk-through = 0.8 minute a code cell, plus 0.5 for a
cell of 20 lines or more, plus 0.5 for a deliberate error, plus 1.5 for each "Predict the output",
plus 1 minute per 350 words of text; lecture = 0.4 minute a cell, 1 minute per 250 words, 1 minute
a prediction; 1.5 minutes to open each notebook and run its first cell (0.5 to reopen one);
hands-on steps estimated one by one for three quarters of the room. Counts are of the cells listed
for Part A in section 6.

**The plan's path at this pace** (before any change): notebook 1, 33 against the plan's 40;
notebook 2, 34 against 53; notebook 3, 20 against 20; notebook 4, 28 against 32; notebook 6, 32
against 37; notebook 5, 6 against 6; notebook 7, 39 against 28. Lab 42 against 40; AI session 57
against 55. By block: Block 1 fits; Block 2 has about 26 minutes spare; Block 3 about 12; Block 4
is about 11 minutes over. The plan also has four stretches of 40 minutes or more with nothing
typed (09:15 to 09:55; 10:03 to 11:11 across the break; 11:23 to 12:15; 14:10 to 15:43 across the
break).

**The amended path at this pace:**

| Block | Available | Content at pace | Real slack | Buffer on the sheet |
|---|---|---|---|---|
| 1 (09:15 to 10:30) | 75 | 9.1 + 5 + 14.5 + 5 + 8.4 + 21.8 = 63.8 | 11.2 | 6 |
| 2 (10:45 to 12:30) | 105 | 16.9 + 13 + 20 + 20.3 + 10.7 + 6 + 12.8 = 99.7 | 5.3 | 4 |
| 3 (13:30 to 15:00) | 90 | 42 + 21.7 + 14.3 + 5 = 83.0 | 7.0 | 8 |
| 4 (15:15 to 16:45) | 90 | 18.9 + 57 + 7 = 82.9 | 7.1 | 8 |
| Day | 360 | 329.4 | 30.6 | 26 |

The lab is counted at 42 and the AI session at 57 although they are timetabled at 40 and 55, to
allow for handing the lab out and for the Git steps. Real slack is about 30 minutes and every
block has at least 5. Two standing instructions keep the tight blocks safe: if Block 1 runs to
time, start notebook 2 section 5 before the break; and the first cut (section 4) is taken as soon
as Block 3 starts more than 5 minutes late.

**Longest stretch with nothing typed or decided:** about 22 minutes (from the prediction in
notebook 4 section 4 at about 11:58, through notebook 5's lecture, to the CAGR step at about
12:20). Longest with nothing typed: about 30 minutes (the same stretch, from the short-profit step
at about 11:50). After lunch: the lab ends at 14:10, a prediction falls at about 14:15, the
drawdown step at about 14:20, a prediction at about 14:24, exercise 1 of notebook 7 at 14:47; then
predictions at about 15:16 and 15:26, and the AI warm-up at 15:43.

## 4. If the day runs late, cut in this order

*Superseded in part by sections 8 and 9, which win where they differ.*

Nothing on this list is needed by the lab or by AI session 3.

1. Notebook 7, section 2, the "by hand" part (covariance over variance and the scatter chart): go
   straight to `scipy.stats.linregress` and say that beta is the slope of the cloud. Saves 5.
2. Notebook 5's two results: say the two conclusions in two sentences. Saves 4.
3. Notebook 4, section 5 (the same thing as one function). Saves 3.
4. Notebook 6, section 7 (costs): say that 193 trades at 10 basis points took the total return
   from +119% to +81%. Saves 3.
5. Notebook 7, section 4 (the 1.5 times fund): ask the prediction aloud and give the answer.
   Saves 5.
6. Notebook 1, exercise 1. Saves 5.

**Never cut:** notebook 2 sections 1 to 6 (the lab's step 3 and AI exercise B rest on the one-day
lag and on +119.2% against +3,987.6%); notebook 6 section 5 (the AI warm-up uses the six-value
drawdown case); the lab; the AI session; the 2009 crash in notebook 7 (outcome 4).

## 5. Hands-on steps

Format of every new step, as in FM_yield_curve notebook 6 section 2: a heading
`### Hands-on: <name> (<n> minutes)`; a cell that says "**Predict, then type it yourself.**" and
states the task; one empty code cell `# Hands-on: write your code here`; a collapsed
`<details><summary>Solution</summary>` cell with the code and one sentence giving the result; then
the notebook goes on. The solution is executed by the builder and its numbers quoted from the
output. A step uses only names that Part A has defined above it, and it defines no name that a
later cell needs: the cell that follows it in the notebook computes the same thing under the
notebook's own names, so Part A runs whether or not the participant typed anything. Expected
results below were computed from the committed data; the builder confirms each one by execution.

| # | Where | Min | What participants predict or type | Expected result |
|---|---|---|---|---|
| H1 | Notebook 1, after section 2 (09:25) | 5 | Existing exercise 1, unchanged | 254 rows, 1 July 2020 to 30 June 2021, total return +42.8% |
| H2 | Notebook 1, after section 5 (09:46) | 5 | Existing exercise 2, unchanged | 63 empty rows; latest 63-day return +9.7%; the two ways agree |
| H3 | Notebook 2, section 3, after the cell that prints `signal.value_counts()` | 2 | Predict: is the rule long on more or fewer than half of the 4,045 days? Type one line that prints the share of days on which `signal` is 1.0 | `signal.mean()` is 48.3% (1,955 days) |
| H4 | Notebook 2, section 4, after the convention box and before the cell that builds `position` | 3 | Predict: the signal turned to 1.0 at the close of 10 January 2020; what is the position on 10 January and on 13 January? Type `my_position = signal.shift(1).fillna(0.0)` and show `signal` and `my_position` side by side for 8 to 15 January 2020 | signal 0, 0, 1, 1, 1, 1 and position 0, 0, 0, 1, 1, 1 on 8, 9, 10, 13, 14 and 15 January |
| H5 | Notebook 2, end of Part A (11:02) | 13 | Existing exercises 1 and 3, unchanged | BHP: about -6.5% against +214% buy and hold, 197 trades. `lag=2`: about +51% against +119% |
| H6 | Notebook 3, end of the lecture | 1 to 2 | Existing exercise 1 as a show of hands (five rules to classify) | As its solution |
| H7 | Notebook 4, section 3, after "both portfolios open at exactly $1,000,000" | 4 | Predict: the losers' shares bought for $1.0 million are worth about $1.9 million two years later. Had we sold them short instead (notebook 3, section 3), did the short make or lose money, and roughly how much? Type `CAPITAL - losers_value.iloc[-1]`, `long_value.iloc[-1] - CAPITAL` and their sum | Short leg -$898,383; long leg +$1,761,951; together +$863,568 |
| H8 | Notebook 6, section 2, after the hand check of a doubling and before the cell that computes both CAGRs | 3 | Predict: +119.2% over 4,045 trading days (16.05 years) is 7.4% a year by simple division; is the CAGR above or below that? Type the formula with `strategy_total` and `n_days` as `my_cagr` | 5.0% a year |
| H9 | Notebook 6, section 5, after the CBA maximum drawdowns | 3 | Predict: is BHP's worst fall from a peak, 2010 to 2025, deeper or shallower than CBA's -39%? Type `bhp_returns = bt.simple_returns(prices["BHP.AX"])`, then `bt.max_drawdown(bhp_returns)` and `bt.drawdown(bhp_returns).idxmin()` | -62.2%, lowest on 21 January 2016 |
| H10 | Notebook 7, after section 3 (14:47) | 5 | Existing exercise 1, unchanged | BHP: beta about 1.17 (standard error 0.022), alpha about +1.4% a year with a t-statistic of 0.27, R-squared 0.42 |

Existing "Predict the output" prompts that stay in Part A and count as deciding: notebook 1
section 4; notebook 2 sections 2 and 6; notebook 3 section 2 (two); notebook 4 section 4;
notebook 6 sections 5 and 6; notebook 7 sections 4 and 5.

## 6. Final outline of every notebook

*Superseded in part by sections 8 and 9, which win where they differ.*

Structure of each notebook (refit brief, ruling 1; headings exactly as in ruling a): title cell
with the "In class today" box (clock times and minutes from section 2, and which parts are
worked through together, hands-on or lecture) and objectives for Part A only; "Before you start"
and the setup cell; `# Part A: In class`; sections `## 1.` to `## n.`; `## Your turn (in class)`;
`## Recap`; `# Part B: Going further (after class)` with its two-line note; sections `## G1.` to
`## Gn.`; `## Your turn (after class)`; `## Next`. Exercises keep the numbers they have now.
A move is a move: prose, code and collapsed solutions are kept, and only numbering, pointers and
the restatements listed here change.

### File map

| Now | After the refit | In class | Going further (estimate) |
|---|---|---|---|
| `1_time_series_pandas.ipynb` | same name | 45 | 45 |
| `2_signal_backtest.ipynb` | same name | 54 | 35 |
| `3_momentum_evidence.ipynb` | same name | 20 | 45 |
| `4_cross_sectional_momentum.ipynb` | same name | 32 | 55 |
| `5_repeated_windows.ipynb` | same name (extension notebook) | 6 (lecture) | 80 |
| `6_costs_and_performance.ipynb` | same name | 35 | 40 |
| `7_alpha_beta_and_the_2009_crash.ipynb` | same name | 40 | 60 |
| (new) | `ai_session/AI_3_delegating_to_an_agent.ipynb` | 55 | 30 |
| `Lab/Simple_Strategy.ipynb` | leaves the public repository; Day 4 Lab 1 in the private labs repository | 40 | |
| `Assessment/assignment.ipynb` | same name; pointers and "week" wording only | 7 (briefing) | |

No notebook is merged, so the numbering ruling changes nothing: 1 to 7 stay 1 to 7. The README
section "Renamed in the six-day refit" says that no file was renamed and gives the section map of
this file in short form (old section to new label), because other days point at sections here.

### Section map (old label to new label), all notebooks

Every builder updates the pointers inside their own notebooks from this whole table.

| Notebook | Old | New |
|---|---|---|
| 1 | 1 | 1 ("Live data (optional)" to G2) |
| 1 | 2 "Slicing by date" (with the `KeyError` and `bt.trading_day_on_or_before`) | G1 |
| 1 | 2 "Moving a date by months", "Rows are not days, and not months" | 2 |
| 1 | 3, 4 | 3, 4 |
| 1 | 5 | 5 (rolling volatility to G5) |
| 1 | 6 `ewm` | G3 |
| 1 | 7(a) and the introduction of `axis=1` | 6 |
| 1 | 7(b) "Arithmetic aligns too" (a table times a Series) | G4 |
| 1 | 8 introduction and "One chart" | 7 |
| 1 | 8 "Two panels", "A log axis", "Markers" | G5 |
| 1 | 9 | 8 |
| 2 | 1 to 7 | 1 to 7 |
| 2 | 8 "Price chart with buy and sell markers" | G1 |
| 2 | 9 (to the end of "The chart, from the function") | 8 |
| 2 | 9 "A function that refuses to look ahead" | G2 |
| 2 | 10 | G3 |
| 3 | 1 | G1 |
| 3 | 2 | 1 |
| 3 | 3 | 2 |
| 3 | 4 | G2 |
| 3 | 5 | 3 |
| 3 | 6 | G3 |
| 3 | 7 | 4 |
| 3 | 8 | G4 |
| 3 | 9 | G5 |
| 4 | 1 | 1 ("Adjusted prices are not the prices that traded" to G1) |
| 4 | 2 | G2 |
| 4 | 3 | 2 ("A picture of the formation window" to G3) |
| 4 | 4 | 3 (which now also gives the short profit and the three returns) |
| 4 | 5 and its two subsections | G4 |
| 4 | 6 introduction, 6(a), 6(b) | 4 |
| 4 | 6(c) | G5 |
| 4 | 6(d) | G6 |
| 4 | 7 | 5 (the rerun on 85 shares to G5) |
| 4 | 8 | 6 |
| 5 | 1 to 9 | G1 to G9 |
| 6 | "The two running examples" | "The running example" (the second example to G2) |
| 6 | 1, 2, 3 | 1, 2, 3 |
| 6 | 4 | 4 ("A long/short return needs no risk-free rate subtracted" to G2; "A Sharpe ratio is an estimate" to G1) |
| 6 | 5 | 5 |
| 6 | 6 | 6 ("The chained momentum strategy" to G2) |
| 6 | 7 | 7 ("A strategy that trades once a year" to G2; "The break-even cost" to G3) |
| 6 | 8 "Using AI well" | AI session 3 |
| 7 | 1 | 1 |
| 7 | 2 | 2 (the wrong order of arguments and "Why `linregress`?" to G1) |
| 7 | 3 | 3 |
| 7 | 4 introduction and 4(a) | 4 |
| 7 | 4(b) | G2 |
| 7 | 4(c) | G3 |
| 7 | 5 | G4 |
| 7 | 6, to the end of "Why: the book's beta had turned negative" | 5 |
| 7 | 6 "Beta through time", "It had happened before", "The drawdown", "What the literature says" | G5 |
| 7 | 7 | G6 |
| 7 | 8 | 6 |

A pointer from Part A to something now in Part B is allowed only as a pointer ("section G5 has
more"); the Part A sentence must make sense without it. Pointers to other days name the day and
the idea, not a section number (ruling g): for example "`brentq`, Day 3" and "the Sharpe ratio
again on Day 5".

### Notebook 1, `1_time_series_pandas.ipynb` (09:15 to 10:00, 45 minutes)

Part A:

| New | Title | From (cells at HEAD) |
|---|---|---|
| 1 | Loading a price table | old 1: cells 4 to 9, 12, 13 |
| 2 | Dates: moving by months; rows are not days | old 2: cells 24 to 30 |
| 3 | Returns three ways | old 3: cells 31 to 41 |
| 4 | `shift`: moving values in time | old 4: cells 42 to 48 |
| 5 | `rolling`: a moving window | old 5: cells 49 to 56 and 57A (to the end of "the window includes today") |
| 6 | Alignment: two markets, two calendars | old 7: cells 68 to 71 and 72A (to the end of "Exercise 5 looks at this") |
| 7 | One chart with `fig, ax` | old 8: cells 78, 79 and 80A (to the end of the paragraph on `series.plot(ax=ax)`) |
| 8 | From returns to an equity curve | old 9: cells 87 to 95 |

Your turn (in class): exercises 1 and 2 (cells 96 to 103). The box and the heading say that
exercise 1 is done after section 2 and exercise 2 after section 5. Recap: the bullets for Part A;
one line pointing to Part B for `ewm`, panels, a log axis and markers.

Part B:

| New | Title | From |
|---|---|---|
| G1 | Slicing by date (a recap of Day 2) | old 2: cells 14 to 23 |
| G2 | Live data | old 1: cells 10 and 11 |
| G3 | `ewm`: exponentially weighted averages | old 6: cells 60 to 67. Heading note: the MACD option of the assessed task needs this section |
| G4 | Arithmetic aligns too | old 7(b): cells 72B to 77 |
| G5 | Rolling volatility, two panels, a log axis, markers | old 5: cells 57B, 58, 59; old 8: cells 80B to 86 |

Your turn (after class): exercises 3, 4 and 5 (cells 104 to 112).

Restatements. Code: none; Part A as listed runs alone (tested). Text: (a) section 2 introduces
23 March 2020 itself, since the sentence that did so is in G1: CBA's lowest close of 2020, at the
bottom of a fall of more than a third in a month, and the weeks this notebook keeps returning to;
(b) the two mentions of `bt.trading_day_on_or_before` in section 2 say in half a sentence what it
does and point to G1; (c) section 8's last chart uses a log axis before G5 explains one: add one
sentence (on a log axis equal percentage moves are equal distances; G5 shows why); (d) G2 says
that switching the download on changes `prices`, so Part A must be run again from "One series to
work on"; (e) "Charts in sections 5 to 7 use the `plt` calls" and "Section 8 introduces" become
sections 5 and 7.

### Notebook 2, `2_signal_backtest.ipynb` (10:00 to 10:24 and 10:45 to 11:15, 54 minutes)

Part A:

| New | Title | From |
|---|---|---|
| 1 | The rule in words and in a picture | old 1: cells 6 to 8 |
| 2 | Conditions | old 2: cells 9 to 15 |
| 3 | From conditions to a signal | old 3: cells 16 to 21, then hands-on H3 |
| 4 | From signal to position: who knew what, and when | old 4: cells 22 to 26, with hands-on H4 between the text of cell 24 and cell 25 (split cell 24 before "Now the same step on CBA") |
| 5 | Strategy returns and the equity curve | old 5: cells 27 to 34 |
| 6 | The same backtest without the lag | old 6: cells 35 to 42 |
| 7 | Counting trades | old 7: cells 43 to 45 |
| 8 | The same thing as functions | old 9: cells 49 to 56 and 57A ("It is the same chart...", reworded) |

Setup cells 0 to 5 stay before Part A, including the switched-off live download. Your turn (in
class): exercises 1 and 3 (cells 63 to 65 and 69 to 71). Recap.

Part B: G1 Price chart with buy and sell markers (old 8: cells 46 to 48); G2 A function that
refuses to look ahead (old 9: cells 57B to 60); G3 What this result is and is not (old 10:
cell 61). Your turn (after class): exercises 2, 4 and 5.

Restatements. Code: none (tested). Text: in section 8, the table row for `bt.plot_trades` points
to G1, "`bt.plot_trades` draws the chart of section 8" becomes a sentence that says what the
chart shows (the close, with a marker on each day whose close was traded) and that G1 builds it
by hand, and "It is the same chart as the one you drew by hand" moves to G1 or is dropped; "Before
you start" uses notebook 1's new labels (`shift` section 4, `rolling` section 5, `fig, ax`
section 7, a log axis and markers G5, returns and the equity curve sections 3 and 8); the log-axis
sentence in section 5 no longer points to "notebook 1 section 8" as a prerequisite.

### Notebook 3, `3_momentum_evidence.ipynb` (11:15 to 11:35, 20 minutes, lecture as slides)

Part A: 1 What momentum is: three ideas often run together (old 2: cells 7 to 9); 2 The evidence
(old 3: cells 10 to 26); 3 Short selling in five lines and one example (old 5: cells 29 to 34);
4 How a backtest misleads (old 7: cells 38 to 40). Your turn (in class): exercise 1, as a show of
hands (cells 46 to 48). Recap.

Part B: G1 Where systematic strategies live (old 1: cells 3 to 6); G2 Why might it exist? (old 4:
cells 27 and 28); G3 Indicators: trend-following or contrarian? (old 6: cells 35 to 37); G4 A
practitioner's version (old 8: cells 41 and 42); G5 References (old 9: cells 43 and 44). Your
turn (after class): exercises 2 to 5.

Restatements. Code: none (tested: Part A runs alone). Text: the table "Where each idea appears"
and exercise 1's solution use the new labels (the stochastic oscillator is G3; the dip-buying
rule is today's lab). All 63 cells carry slide metadata: after the reorder the Part A cells must
still export as slides with `jupyter nbconvert 3_momentum_evidence.ipynb --to slides`, the two new
part headings each start a slide, and the builder says in the report how Part B appears in the
export.

### Notebook 4, `4_cross_sectional_momentum.ipynb` (11:35 to 12:07, 32 minutes)

Part A:

| New | Title | From |
|---|---|---|
| 1 | The data | old 1: cells 4 to 15 and 16A (to the end of "less innocent than it looks") |
| 2 | One formation window | old 3: cells 24 to 32, 35B (from "A sanity check before moving on") and 36 |
| 3 | Two portfolios | old 4: cells 37 to 41; hands-on H7; then one new restatement cell (below) |
| 4 | Was that a valid test? Survivorship and the benchmark | old 6: cells 53 to 62 and 63A (to the end of "not a clean result either") |
| 5 | The same thing as one function | old 7: cells 68 to 71 and 72A (to the end of "the long return minus the losers' return") |
| 6 | What did we find? | old 8: cell 75 |

Your turn (in class): no numbered exercise; the hands-on step is in section 3; with time in hand,
exercise 3. Recap.

Part B: G1 Adjusted prices are not the prices that traded (cells 16B to 18); G2 Where the list
came from (old 2: cells 19 to 23); G3 A picture of the formation window (cells 33, 34, 35A);
G4 The chart the original notebook drew, and the corrected chart (old 5: cells 42 to 52);
G5 The "cleaning" step (old 6(c): cells 63B to 65A, then the rerun on 85 shares, cells 72B to 74);
G6 One window, several choices (old 6(d): cells 65B to 67). Your turn (after class): exercises
1 to 5.

Restatements (plan B.7). Code: one new cell at the end of section 3, after H7, with two lines of
text before it (a long/short result is quoted per dollar of one side: the long leg's return
minus the losers' return):

```python
long_return = long_value.iloc[-1] / CAPITAL - 1
losers_return = losers_value.iloc[-1] / CAPITAL - 1
long_short_return = long_return - losers_return

benchmarks = bt.load_prices("ndx_benchmarks")     # the index and two funds, used in section 4

print(f"Winners, held long:  {long_return:+.1%}")
print(f"Losers, held long:   {losers_return:+.1%}")
print(f"Long/short return:   {long_short_return:+.1%}")
```

Expected: +176.2%, +89.8%, +86.4%. With it, Part A as listed runs alone (tested). The cells of
G4 that define the same names stay as they are. Text: section 1's "sections 3 to 5" and "section
6" become sections 2 and 3, and section 4 and G5; section 2's "Section 6 asks whether they are
good ones" becomes G6; section 3's "the bookkeeping warned about in section 1" is said in one
clause with a pointer to G1, its pointer to notebook 1 for a table times a Series becomes "labels
are matched, as in notebook 1 section 6 (G4 there has more)", and "Section 5 is about that
distinction" becomes the lead-in to H7; section 4's "Section 3 asserted" becomes section 2 and
"The original chart compared the portfolios with `^NDX`" says that the earlier version of this
notebook did so (its chart is in G4); section 5's table and "the identity from section 5" use the
new labels; G4's prediction about the short leg notes that the answer was worked out in class.

### Notebook 5, `5_repeated_windows.ipynb` (12:07 to 12:13, 6 minutes, lecture; extension notebook)

No reordering and no cell moved. The title cell says "Going further: extension notebook" and "In
class you saw two of its results; this is where they come from." Its box says: 6 minutes,
lecture, the instructor shows two results from the executed notebook. After the setup cells:
`# Part A: In class` with one new text cell, "The two results shown in class", which states them
with their numbers (113 of the 2,756 outcomes of the original loop are exactly zero, the mark of
a holding window cut short by the end of the data; and the 2,388 valid windows overlap, so that
neighbouring windows share 251 of 252 holding days and the sample holds about ten independent
one-year results, not 2,388) and points to G3 and G6. Then
`# Part B: Going further (after class)`, with old sections 1 to 9 as G1 to G9 in the same order,
"Your turn (after class)" with exercises 1 to 5, the recap (of the extension) and Next. Pointers
inside the notebook and to notebooks 1, 3 and 4 use the new labels.

### Notebook 6, `6_costs_and_performance.ipynb` (12:13 to 12:26 and 14:10 to 14:32, 35 minutes)

Part A:

| New | Title | From |
|---|---|---|
| (unnumbered) | The running example | cells 4, 5 and 6A (to the end of "the growth of 1 holding the share") |
| 1 | Total return is not enough | old 1: cells 9 to 11 |
| 2 | CAGR: growth per year | old 2: cells 12 to 19, with hands-on H8 between cells 14 and 15 |
| 3 | Volatility: how much the value moves about | old 3: cells 20 to 22 |
| 4 | The Sharpe ratio: return per unit of risk | old 4: cells 23 to 26, 27A (the first paragraph, "Always say which rate you used"), and 29B (the paragraph "One more limit...", which leads into section 5) |
| 5 | Drawdown: the fall from the previous peak | old 5: cells 30 to 37, then hands-on H9 |
| 6 | One table | old 6: cells 38 to 43 and 44A (to the end of "not a verdict on trend following") |
| 7 | Costs | old 7: cells 48 to 51 and 52A (to the end of "all the compounding that would have followed"), then the paragraph "The general point: costs bite on rules that trade often..." from cell 54 |

Then a two-line pointer, "Using AI on this: see `ai_session/`", where old section 8 was. Your turn
(in class): no numbered exercise; hands-on steps in sections 2 and 5; with time in hand,
exercise 2. Recap. The box shows the two sittings (12:13, sections 1 and 2; 14:10, sections 3
to 7).

Part B: G1 A Sharpe ratio is an estimate (cells 27C from the heading, 28, 29A); G2 The chained
momentum strategy (the second running example, cells 6B, 7, 8; the paragraph "A long/short return
needs no risk-free rate subtracted", cell 27B; old 6's subsection, cells 44B to 47; "A strategy
that trades once a year", cells 52B, 53 and 54A); G3 The break-even cost (cells 54B from the
heading, 55 to 58). Your turn (after class): exercises 1 to 5.

Old section 8, "Using AI well" (cells 59 to 63), leaves this notebook for AI session 3.

Restatements (plan B.7). Code: none. `ndx_summary` is no longer needed in Part A because "A
strategy that trades once a year" goes to G2 with the chained strategy; `daily`, `windows` and
`prices_full` are now made in G2; `years` and `n_days` (section 2) are still made in Part A for
G1. Part A as listed runs alone (tested). Text: the title cell and objectives drop the second
example, the break-even cost and the AI bullet from Part A; "Before you start" keeps `brentq`
(Day 3) as needed for G3 only; "section 4" for the risk-free rate in G2 still resolves.

### Notebook 7, `7_alpha_beta_and_the_2009_crash.ipynb` (14:32 to 14:52 and 15:15 to 15:35, 40 minutes)

Part A:

| New | Title | From |
|---|---|---|
| 1 | The question | old 1: cell 4 |
| 2 | Beta by hand, then with SciPy | old 2: cells 5 to 14 and 15A (to the end of "section 3 reads them") |
| 3 | Reading the output | old 3: cells 18 to 24 |
| 4 | A fund that is 1.5 times the market | old 4 introduction and 4(a): cells 25 to 32 |
| 5 | The 2009 momentum crash | old 6: cells 51 to 64 and 65A (the two paragraphs before "### Beta through time") |
| 6 | Before you believe a backtest | old 8: cell 78 |

Your turn (in class): exercise 1 (cells 80 to 82), done after section 3 at 14:47. Recap. The box
shows the two sittings (14:32, sections 1 to 3 and exercise 1; 15:15, sections 4 to 6).

Part B: G1 The order of the arguments, and why `linregress` (cells 15B, 16, 17); G2 Notebook 4's
winners (old 4(b): cells 33 to 38); G3 The breakout rule against its own share (old 4(c): cells
39 to 43); G4 An alpha that is really a bias (old 5: cells 44 to 50); G5 More on the 2009 crash:
beta through time, 1932, the drawdown (cells 65B to 72); G6 What the crash teaches (old 7: cells
73 to 77). Your turn (after class): exercises 2 to 5.

Restatements. Code: none; Part A as listed runs alone, and so does sections 1 to 3 followed by
sections 5 and 6 (tested, for the cut list). Text: section 4's opening "Three cases" becomes one
case in class with two more in G2 and G3; section 5 and G5 use notebook 3's new labels; the
checklist of section 6 uses the new labels of every notebook (for example survivorship is
notebook 4 section 4 and G4 of this notebook; independent observations are notebook 5 sections
G6 and G7; the break-even cost is notebook 6 section G3), and its last paragraph says that the
lab was this afternoon's Day 4 Lab 1, names no lab file, and keeps the pointer to the assessment.

### AI session 3, `ai_session/AI_3_delegating_to_an_agent.ipynb` (15:35 to 16:30, 55 minutes)

Built to plan E.6, with E.1 to E.3 and E.9, in the shape of FM_yield_curve's
`ai_session/AI_2_tests_first_and_context.ipynb`.

| Minute | Clock | Type | Part A section |
|---|---|---|---|
| 0 to 8 | 15:35 | L | 1 What an agent is: a model, tools and a loop; approvals; commit and branch before delegating; the instructor's demonstration |
| 8 to 13 | 15:43 | H | 2 Warm-up, review by known value: the four wrong `max_drawdown` functions. Holds the five cells of notebook 6's old section 8 (cells 59 to 63): its text becomes the briefing, its check cell the test |
| 13 to 38 | 15:48 | H | 3 Your turn (in class), exercise A: delegate the profit-taking rule (specification, worked example by hand, two `assert` lines completed, commit and branch, the agent, the review checklist) |
| 38 to 50 | 16:13 | H | 4 Your turn (in class), exercise B: look-ahead in generated code |
| 50 to 55 | 16:25 | O | 5 Debrief, and one line in `AI_USE.md` |
| | | | 6 If Copilot is not available. Recap |

Part B: G1 A second delegation: the stop-loss rule (the other extension of the lab's old step 6,
with its rules stated in full); G2 Compare the baseline, the extension and buy and hold (the
lab's old step 7, with the supplied measures); G3 Ask the agent for its own breakout backtest and
run the two look-ahead tests on it. Next.

Because the lab is not in the public repository, this notebook states the six rules of the
profit-taking rule itself, in full, and gives the lab's results as known values: on AMD for 2020
and 2021 with 100 shares a purchase, the baseline profit is 1,520,474.00 on 249 purchases, and
profit-taking at 20% gives 435,577.19. Two acceptance tests follow from them: the six-price
worked example, and "with a threshold too high ever to be met, the function reproduces the
baseline profit". Materials as listed in plan E.6. The repository's `pytest.ini` collects only
`tests/`, so the session's own test files are run by path.

### Day 4 Lab 1 (13:30 to 14:10, 40 minutes), for the labs builder

Participant file and solution live only in the private labs repository, named by the pattern of
plan D.4. Title "Day 4 Lab 1: buying the dip". Content: the present steps 0 to 5 and the
discussion, cut to fit 40 minutes: steps 0 to 2, 6 minutes (run and read); step 3, the baseline
function with `check_baseline`, 22 minutes; step 4, 1 minute; step 5, measures, supplied complete,
run on the worked example and on the participant's period, 8 minutes; one discussion question in
the room, 3 minutes. Steps 6 and 7 leave the participant version: a closing cell says that the
extension is this afternoon's AI session. The lab is saved in the top folder of FM_momentum, so it
reads `data/amd_prices.csv` and `data/asx_prices.csv` (not `../data/`). Pointers use the new
labels (the one-day lag is notebook 2 section 4; adjusted prices are notebook 1 section 1; ideas
for the last discussion question are in notebook 5). Its AI paragraph points to AI session 3. The
solution holds the baseline, both extensions, the measures and the check values, executed. Known
values: worked example profit 200; default period 505 rows, 249 purchases, profit 1,520,474.00,
ROI 73.72%, money-weighted return 81.73% a year, buy and hold +193.08%.

### For the assembler

README rewritten for a taught day in the shape of the FM_yield_curve README: the five outcomes;
the participant-facing run sheet of section 2; the contents table from the file map; the lab
(named, 13:30, 40 minutes, in pairs, distributed by the instructor, saved in the top folder); AI
session 3 (15:35, 55 minutes); the standard AI paragraph ending with the session's time; glossary;
"Renamed in the six-day refit" (no file renamed; the section map in short form). Nothing about
instructor notes or owner decisions. `Lab/` is removed from the public repository with `git rm`;
`data/amd_prices.csv` stays (notebook 1, the lab and the AI session read it).
`Assessment/assignment.ipynb`: only "week N" to "Day N", the AI paragraph's last sentence (now
AI session 3), the note that MACD needs `ewm` (notebook 1, section G3) and the notebook pointers
in "Before you start". `tools/`: `check_in_class_path.py` and `check_pointers.py` as in
FM_yield_curve; `run_notebooks.py` drops the lab and adds the AI session. "week" wording in the
README, `data/README.md`, module docstrings and tools. Instructor notes and the private notes go
to the private labs repository only. Existing public files are brought into line with the
coordinator's ruling on references to old solution material; the passages concerned are listed in
the coordinator's task notes, not here.

## 7. Builder groups

Four disjoint groups. No group edits a file of another, the README, `tools/`, `tests/`,
`backtest_tools.py`, `data/`, `CONTENT_REVIEW.md`, `Lab/` or `Assessment/`.

| Group | Files | Why together |
|---|---|---|
| A | notebooks 1 and 2 | Block 1 and the first half of Block 2; notebook 2's prerequisites are notebook 1's new labels |
| B | notebooks 3, 4 and 5 | The lecture, the single window and its extension; notebook 4's hands-on step rests on notebook 3's short-selling section |
| C | notebook 7 | Split across two blocks; the checklist points at every other notebook |
| D | notebook 6 and everything under `ai_session/`, plus `.github/copilot-instructions.md` | Notebook 6's old section 8 moves into the new AI session notebook |

## 8. Addendum, 24 December 2026: after the first independent verification

Sections 1 to 7 are kept as written. Where this addendum differs, it wins. The README, the "In class
today" boxes, the lab and the instructor notes follow it.

**Why.** The verifier (`DAY4_refit_verify1.md`) found the walk-through and lecture minutes honest and
the hands-on minutes short: real slack was about 9 minutes (5.2, -2.3, 0.4 and 5.9 by block), against
the 20 required. The first cut of section 4 also stopped notebook 7 with a `NameError`, and a public
sample file of the AI session answered step 3b of the lab.

| Change | From | To |
|---|---|---|
| a | Notebook 2, exercise 3 (`lag=2`), in class | "Your turn (after class)". The instructor gives its result in one sentence (+119% becomes +51%). Exercise 1 has 8 minutes |
| b | Notebook 4, section 5: the call to `bt.momentum_window` and its seven checks | The start of G5. The heading, the first paragraph and the table of functions stay, so no section is renumbered |
| c | The lab handed out at 13:30 with a data folder | Handed out at 12:19, one file, which reads `data/amd_prices.csv` |
| d | Notebook 7, exercise 1: six quantities | In class two things: beta with its standard error, alpha with its t-statistic. The range and the test of beta against 1 are marked "after class" |
| e | Notebook 7, section 2: the scatter chart and its text | The start of G1. The covariance cell stays |
| f | `profit_taking_good.py` and `profit_taking_sells_everything.py` in the public `ai_session/samples/` | The private labs repository. The instructor hands them out at 15:35, after the lab |

**Amended clock.** Rows not listed are unchanged.

| Time | Min | Type | Content |
|---|---|---|---|
| 11:02 | 8 | H | Notebook 2, exercise 1 |
| 11:10 | 20 | L | Notebook 3, sections 1 to 4, and exercise 1 |
| 11:30 | 21 | W 17, H 4 | Notebook 4, sections 1 to 3 |
| 11:51 | 9 | W | Notebook 4, sections 4 to 6 |
| 12:00 | 6 | L | Notebook 5, two results |
| 12:06 | 13 | W 10, H 3 | Notebook 6, the running example and sections 1 and 2 |
| 12:19 | 11 | B | The lab file is handed out, saved and opened |
| 14:32 | 13 | L 2, W 11 | Notebook 7, sections 1 to 3 |
| 14:45 | 5 | H | Notebook 7, exercise 1 |
| 14:50 | 10 | B | |

**Totals (minutes).** O 37; L 30; W 155; H 38; LAB 40; AI 55; B 35 (6, 11, 10 and 8 by block). Total
390. Block sums: 75; 17+8+20+21+9+6+13+11 = 105; 40+22+13+5+10 = 90; 90.

**In class by notebook:** 45, 49, 20, 30, 6, 35, 38, and 55 for the AI session (278); with the lab (40),
O (37) and B (35), 390.

**Real slack** at the verifier's pace: about 25 minutes (5.2, 7.5, 6.5 and 5.9 by block), counted again
on the edited notebooks. The verifier's estimate was 26: changes b and e save 1.8 and 1.1 minutes, not
2.4 and 1.6. The tightest block is now the first.

**Cut order, replacing section 4.** (1) Notebook 7, section 2: run the covariance cell without comment
and say that beta is the slope of the cloud (2 minutes). The cell itself is never skipped: later cells
use `beta_by_hand`, and Day 6 refers to fitting this line by hand. (2) Notebook 5's two results in two
sentences (4). (3) Notebook 6, section 7 (3). (4) Notebook 7, section 4 (5). (5) Notebook 1, exercise 1
(5). Notebook 4, section 5, takes about a minute now and is off the list. "Never cut" is unchanged.

**The lab keeps steps 6 and 7** in the participant version, which differs from section 6: step 6 states
the rules that AI session 3 delegates and step 7 is for after class. The stop-loss function is
`stop_loss_strategy` in both the lab and the AI session.

## 9. Second addendum, 24 December 2026: after the second independent verification

Section 8 is kept as written. Where this addendum differs, it wins.

**Why.** The second verifier (`DAY4_refit_verify2.md`) confirmed the fixes of section 8, and counted the
time a room needs to save and open a file, which section 8 left out. With that counted, real slack was
19.7 minutes (5.0, 3.0, 6.8 and 4.9 by block), against the 20 required.

| Change | From | To |
|---|---|---|
| g | The lab file handed out at 12:19 (change c) | Posted at the 10:30 break, to be saved and opened before 13:30. 12:19 is time in hand |
| h | The two sample files handed out to everyone at 15:35 (change f) | Made available at 15:35. In class, only pairs who reach section 6 (no agent) save one. Everyone else saves `profit_taking_good.py` after class, for G2 |
| i | Notebook 2, section 8, "The chart, from the function" | The start of G1, where the same chart is then built by hand. The minute goes to exercise 1 |

**Amended clock.** Rows not listed are as in section 8.

| Time | Min | Type | Content |
|---|---|---|---|
| 10:45 | 16 | W | Notebook 2, sections 5 to 8 |
| 11:01 | 9 | H | Notebook 2, exercise 1 |
| 12:19 | 11 | B | |

**Totals (minutes).** O 37; L 30; W 154; H 39; LAB 40; AI 55; B 35 (6, 11, 10 and 8 by block). Total
390. Block sums are unchanged (75, 105, 90, 90), and so are the minutes by notebook (278).

**Real slack** at the verifier's pace, files included: about 25 minutes (5.0, 7.2, 6.8 and 5.9 by
block). This replaces the figure in section 8. The tightest block is the first. Without change g it
would be the second.
