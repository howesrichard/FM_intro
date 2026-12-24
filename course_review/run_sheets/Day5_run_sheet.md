# Day 5 run sheet (amended): FM_portfolio_optimisation

Status: design for the six-day refit, written before any notebook was changed. It amends section
B.4 of `course_review/DELIVERY_PLAN.md` and overrides it where the two differ. Builders work from
this file. Cell numbers are positions (counting from 0) in the notebooks at HEAD (`9b87e2e`), which
`git show HEAD:<file>` returns whatever the working tree looks like.

Contents: 1 what changed and why; 2 timing; 3 the run sheet; 4 totals; 5 hands-on steps; 6 cut
order; 7 time in hand; 8 to 11 the four notebooks; 12 the AI session; 13 the lab; 14 maps of
sections, exercises and files; 15 files that are not notebooks; 16 builder groups; 17 what was and
was not checked.

## 1. What changed from plan B.4, and why

The five outcomes of B.4 are unchanged. The order of the day is unchanged. Three things differ.

1. **Hands-on is 52 minutes, up from 23, plus a lab of 45 (was 40).** Six small typed steps and
   one extra in-class exercise are placed so that no stretch of the in-class path is longer than
   26 minutes without participants typing something themselves (section 5). The plan had 57
   minutes of walk-through at the start of the day and 40 after the first break.
2. **More moves to Part B than the plan listed**, to pay for the hands-on time and leave real
   slack. Each is a whole run of cells that nothing later in class, in the lab or in the AI session
   uses (tested: section 17). They are: notebook 1, the table that gathers every estimate;
   notebook 2, the two limiting cases of correlation; notebook 3, the four functions written out,
   the uniform shortcut, the whole of "How close does simulation get?" and "The risk-free rate
   matters"; notebook 4, the 45 pairs of shares, the model check of the out-of-sample figures,
   "Which input matters more?", and three subsections of the 2021 to 2022 episode.
3. **Three passages the plan moved after class come back into Part A**, because Part A does not
   read without them: in notebook 1 the rule "labels come from the table" and the caution about
   survivorship (they sat under "The live route"); in notebook 3 the definition of the feasible set
   and the explanation of random weights that sum to 1 (they sat in "Three assets").

Section numbers barely move. Notebooks 1 and 4 keep every Part A section number. Notebook 2 has one
change (8 becomes 7). Notebook 3 is renumbered 1 to 8 (section 14). No file is renamed.

## 2. Timing

**Method.** The second Day 3 verifier's pace (`DAY3_refit_verify2.md`, section 4.1), applied to the
Part A cells of each slot as designed below: walk-through 0.8 minute a code cell, plus 0.5 for a
cell of 20 lines or more, plus 0.5 for a deliberate error, plus 1.5 for each "Predict the output",
plus 1 minute per 350 words of text; lecture 0.4 minute a cell shown, 1 minute per 250 words,
1 minute a prediction; 1.5 minutes to open each notebook and run its first cell; hands-on steps
estimated one by one for three quarters of the room.

**The plan's own path at this pace.** Blocks 1 to 4 need about 67, 83, 88 and 77 minutes of the 75,
105, 90 and 90 available (with the lab at 45 and the AI session at 58, which is what they are
likely to take). That is about 45 minutes of slack for the day, but only 2 in Block 3, and the
path holds only 23 minutes of exercises in a day of 390. Day 5 was not short of time; it was short of
doing, and Block 3 was full.

**The amended path.** "Sheet" is the minutes on the run sheet; "estimate" is the pace above.

| Slot | Code cells | Words | Predict | Sheet | Estimate |
|---|---|---|---|---|---|
| NB1 opening, s1, s2, s3 | 8 | 1,830 | 0 | 14 | 13.7 |
| NB1 s4 | 4 | 530 | 1 | 6 | 6.2 |
| NB1 s5 | 2 | 540 | 0 | 4 | 3.1 |
| NB1 hands-on (CBA) | | | | 3 | 3.0 |
| NB1 s6 | 10 | 980 | 1 | 13 | 12.8 |
| NB1 s7 | 6 | 620 | 0 | 7 | 6.6 |
| NB1 s8, s9 | 7 | 740 | 0 | 6 | 6.1 |
| NB1 exercises 1 and 2 | | | | 17 | 17.0 |
| **Block 1 (75 available)** | | | | **70** | **68.5** |
| NB2 opening, s1, s2 | 6 | 1,160 | 1 | 11 | 11.4 |
| NB2 exercise 1 | | | | 5 | 5.0 |
| NB2 s3, s4, s5 | 7 | 1,610 | 1 | 13 | 11.4 |
| NB2 s6 | 4 | 640 | 0 | 6 | 5.5 |
| NB2 exercise 2 | | | | 8 | 8.0 |
| NB2 s7 | 3 | 610 | 0 | 5 | 4.7 |
| NB3 opening, s1 | 9 | 1,300 | 0 | 11 | 11.2 |
| NB3 hands-on (a portfolio of your own) | | | | 3 | 3.0 |
| NB3 s2 | 0 | 250 | 0 | 2 | 1.0 |
| NB3 s3 | 8 | 900 | 1 | 10 | 10.0 |
| NB3 s4 | 7 | 700 | 0 | 10 | 7.6 |
| NB3 hands-on (a 50% limit) | | | | 5 | 5.0 |
| NB3 s5 | 5 | 570 | 0 | 7 | 5.6 |
| **Block 2 (105 available)** | | | | **96** | **89.4** |
| NB3 s6 | 5 | 560 | 0 | 7 | 6.1 |
| NB3 hands-on (a point on the frontier) | | | | 3 | 3.0 |
| NB3 s7 | 3 | 920 | 0 | 7 | 4.9 |
| NB3 s8 | 2 | 450 | 1 | 5 | 4.4 |
| Lab 1 | | | | 45 | 45.0 |
| NB4 opening, s1 | 4 | 700 | 0 | 6 | 5.6 |
| NB4 s2 | 5 | 480 | 0 | 6 | 5.9 |
| NB4 s3 | 4 | 300 | 0 | 4 | 4.1 |
| **Block 3 (90 available)** | | | | **83** | **79.0** |
| NB4 s4, with its hands-on step | 2 | 480 | 1 | 9 | 8.9 |
| NB4 s5 | 2 | 290 | 1 | 4 | 3.9 |
| NB4 s6, with its hands-on step | 1 | 550 | 0 | 6 | 6.4 |
| NB4 s7, s8 | 6 | 1,100 | 0 | 7 | 6.0 |
| AI session 4 | | | | 55 | 58.0 |
| **Block 4 (90 available)** | | | | **81** | **83.2** |
| **Four blocks (360 available)** | | | | **330** | **320.1** |

The sheet shows 30 minutes of time in hand (5, 9, 7 and 9 by block). At the verifier's pace the
slack is about 40 minutes: 6.5, 15.6, 11.0 and 6.8 by block. The Day 3 plan proved optimistic by
about 10 per cent; adding 10 per cent to every lecture and walk-through estimate here (about 16
minutes) still leaves about 24, and every block stays inside its time. The tightest are Block 1
and Block 4. The counts of cells and words are of the designed Part A and are close, not exact:
the builders' final notebooks will differ by a cell or a few dozen words.

## 3. The run sheet

O is opening or wrap-up, L lecture, W walk-through (participants run each cell and commit to each
"Predict the output" first), H hands-on (participants type), B time in hand.

| Time | Min | Type | Notebook and section | Content |
|---|---|---|---|---|
| 09:00 | 15 | O | | Quiz on Day 4 (the lag, survivorship, drawdown, what beta is). Today's outcomes |
| 09:15 | 14 | L 4, W 10 | NB1 s1 to s3 | The question for today (L). The data: twelve assets, adjusted prices, the label rule. Check and clean: two missing prices, `ffill`, the rebased chart |
| 09:29 | 6 | W | NB1 s4 | Simple returns add across assets (one prediction) |
| 09:35 | 4 | W 2, L 2 | NB1 s5 | Annualising; how good the estimate is (L) |
| 09:39 | 3 | H | NB1 s5, hands-on | Annualise CBA yourself and give its range |
| 09:42 | 13 | W | NB1 s6 | NumPy for matrices: shapes, `axis=`, broadcasting, `@`, covariance by hand (one prediction, one deliberate error) |
| 09:55 | 7 | W | NB1 s7 | Covariance and correlation; the heat map |
| 10:02 | 6 | W 3, L 3 | NB1 s8, s9 | A first portfolio, two routes. Into the module (shown by the instructor; everyone runs the cells) |
| 10:08 | 17 | H | NB1 exercises 1 and 2 | The highest and lowest correlations (7); a 60/40 portfolio by two routes (10) |
| 10:25 | 5 | B | | |
| 10:30 | 15 | | | *Break* |
| 10:45 | 11 | L 3, W 8 | NB2 s1, s2 | Two assets, one formula (L). The function (one prediction) |
| 10:56 | 5 | H | NB2 exercise 1 | A 30/70 mix by hand, checked with the function |
| 11:01 | 13 | W | NB2 s3 to s5 | The opportunity set; the minimum-variance weight; what correlation does (one prediction) |
| 11:14 | 6 | W | NB2 s6 | CBA and BHP |
| 11:20 | 8 | H | NB2 exercise 2 | WES and WOW |
| 11:28 | 5 | L 2, W 3 | NB2 s7 | The Sharpe ratio with a risk-free rate |
| 11:33 | 11 | W | NB3 s1 | N assets in matrix form; many portfolios at once |
| 11:44 | 3 | H | NB3 s1, hands-on | A portfolio of your own with `pt.portfolio_stats` |
| 11:47 | 2 | L | NB3 s2 | What the theory assumes |
| 11:49 | 10 | W | NB3 s3 | Random weights that sum to 1; the feasible set of twelve assets by simulation (one prediction) |
| 11:59 | 10 | W | NB3 s4 | An optimiser instead of luck: minimum variance. Do not hurry this |
| 12:09 | 5 | H | NB3 s4, hands-on | Run `minimize` again with no asset above 50% |
| 12:14 | 7 | W | NB3 s5 | Maximum Sharpe; why these weights? |
| 12:21 | 9 | B | | If not needed, go on into NB3 s6 |
| 12:30 | 60 | | | *Lunch* |
| 13:30 | 7 | W | NB3 s6 | The efficient frontier (kernels may have stopped over lunch: run all cells above first) |
| 13:37 | 3 | H | NB3 s6, hands-on | The frontier portfolio that expects 10% a year |
| 13:40 | 7 | L | NB3 s7 | A risk-free asset: the capital market line; two-fund separation |
| 13:47 | 5 | W | NB3 s8 | Constraints change the answer (one prediction) |
| 13:52 | 45 | LAB | Day 5 Lab 1 | Does a diversifier earn its place? In pairs |
| 14:37 | 6 | L 4, W 2 | NB4 s1 | The inputs are estimates |
| 14:43 | 6 | W | NB4 s2 | Split the sample |
| 14:49 | 4 | W | NB4 s3 | Two halves, two "optimal" portfolios. End on the prediction that opens s4: everyone writes a guess before the break |
| 14:53 | 7 | B | | If not needed, start NB4 s4 |
| 15:00 | 15 | | | *Break* |
| 15:15 | 9 | W 5, H 4 | NB4 s4 | Out of sample. Participants compute the in-sample and out-of-sample Sharpe ratios themselves before the table |
| 15:24 | 4 | W | NB4 s5 | Perturb one input (one prediction) |
| 15:28 | 6 | W 2, H 4 | NB4 s6 | Simple remedies. Participants try a 15% cap out of sample |
| 15:34 | 7 | L | NB4 s7, s8 | Episode: when bonds stopped cushioning shares. What a careful analyst does |
| 15:41 | 55 | AI | AI session 4 | Plan first, then review like a colleague (about 42 minutes hands-on) |
| 16:36 | 9 | B | | An overrun of the agent comes out of this, not out of the exit ticket |
| 16:45 | 15 | O | | Wrap-up and exit ticket. Two-minute preview of Day 6 vocabulary (call, put, strike, expiry) |

## 4. Totals

| Block | O | L | W | H | LAB | AI | B | Total |
|---|---|---|---|---|---|---|---|---|
| Opening | 15 | | | | | | | 15 |
| Block 1 | | 9 | 41 | 20 | | | 5 | 75 |
| Block 2 | | 7 | 68 | 21 | | | 9 | 105 |
| Block 3 | | 11 | 24 | 3 | 45 | | 7 | 90 |
| Block 4 | | 7 | 11 | 8 | | 55 | 9 | 90 |
| Wrap-up | 15 | | | | | | | 15 |
| **Day** | **30** | **34** | **144** | **52** | **45** | **55** | **30** | **390** |

In-class minutes by notebook: 70, 48, 70 and 42 (total 230). Typed work in the day: 52 hands-on,
45 lab and about 42 of the AI session, 139 minutes or 36 per cent of contact time. Lecture is 34
against the template's 36 to 56, because sections the plan lectured now carry a typed step.

## 5. The hands-on steps

Each small step sits inside its section under a heading `### Hands-on: <name> (<n> minutes)`, with
a sentence that asks for a prediction where one is given, an empty code cell containing only
`# Hands-on: write your code here`, and a collapsed solution. The model is
`FM_yield_curve/6_duration_and_dv01.ipynb`, section 2. Each solution was computed for this sheet in
the build venv; the builder executes it again and quotes the output. No step may rebind a name that
a later cell uses.

| # | Clock | Where | Participants do | Expected result |
|---|---|---|---|---|
| H1 | 09:39 | NB1, end of s5 | Predict: BHP's range was 3.3% to 38.6%; is CBA's wider or narrower? Then type CBA's annualised mean and volatility from `returns["CBA"]`, its standard error `cba_vol / np.sqrt(years)`, and the range of plus or minus two standard errors | 13.05%, 21.60%, 6.82%; range -0.6% to 26.7%. Narrower, because CBA is less volatile, and it includes zero |
| E1 | 10:08 | NB1 exercise 1 (old 2) | Two nested loops over `tickers` for the highest and lowest correlation | BHP and RIO 0.844; MQG and GOLD -0.282 |
| E2 | 10:15 | NB1 exercise 2 (old 5) | A 60/40 portfolio as a labelled Series; return and volatility by two routes with an `assert` | 8.60% and 9.14% |
| E3 | 10:56 | NB2 exercise 1 | 30% in A and 70% in B by hand, then `pt.two_asset_portfolio` | 7.20%; variance 0.01018; 10.09% |
| E4 | 11:20 | NB2 exercise 2 | WES and WOW: correlation, threshold, minimum-variance weight, its volatility and return | 0.498; 0.948; 44.71%; 17.23%; 12.55% |
| H2 | 11:44 | NB3, end of s1 | Predict: CBA alone has a Sharpe ratio of 0.512; will half CBA and half GOLD be higher? Build the weights as a Series indexed by `tickers`, `assert` they sum to 1, call `pt.portfolio_stats(w, mu, cov, rf)` | Return 14.36%, volatility 11.78%, Sharpe ratio 1.049 |
| H3 | 12:09 | NB3, end of s4 | Predict: with no asset allowed above 50%, is the lowest volatility above or below 4.00%? Type `bounds_50 = [(0, 0.5)] * n_assets`, call `minimize` again with it (result in `result_50`), read `result_50.success`, print the volatility and the labelled weights | Success `True`; volatility 5.42%; VAF 50.00%, GOLD 22.08%, TLS 6.28%, WOW 5.46%. Higher: a tighter limit cannot lower the minimum. Agrees with `pt.min_variance_weights(cov, max_weight=0.5)` |
| H4 | 13:37 | NB3, end of s6 | Predict from the frontier chart: roughly what volatility does an expected return of 10% a year cost? Then type `w_ten = pt.target_return_weights(mu, cov, 0.10)`, print its labelled weights and `pt.portfolio_stats(w_ten, mu, cov, rf)` | Return 10.00%, volatility 6.09%, Sharpe ratio 1.314; VAF 46.06%, GOLD 27.82%, RIO 9.42%, WES 8.38%, MQG 5.06%, CBA 3.27% |
| LAB | 13:52 | Day 5 Lab 1 | Section 13 | Section 13 |
| H5 | 15:17 | NB4 s4, before the table | The prediction already in the section, then type three lines with `pt.portfolio_sharpe_ratio`: `w_first` on the first-half inputs, `w_first` on the second-half inputs, `w_equal` on the second-half inputs | 1.648, 0.553, 0.848 |
| H6 | 15:29 | NB4 s6, "Weight caps" | Predict: the 25% cap gave 0.912 out of sample; will a 15% cap do better? Type `w_cap_15 = pt.max_sharpe_weights(mu_first, cov_first, rf, max_weight=0.15)` and its Sharpe ratio on both halves | In sample 1.327; out of sample 0.694. Worse than the 25% cap, better than no cap (0.553): a cap limits how wrong you can be and does not tell you what is right |
| AI | 15:46 | AI session 4 | Section 12 | Section 12 |

**Longest stretches without typing** (contact minutes): 09:15 to 09:39, 24 (one prediction);
09:42 to 10:08, 26 (one prediction); 11:01 to 11:20, 19; 11:28 to 11:44, 16; 11:47 to 12:09, 22;
12:14 to 12:30 and 13:30 to 13:37, 23 across lunch; 13:40 to 13:52, 12 (one prediction); 14:37 to
14:53 and 15:15 to 15:17, 18 across the break; 15:34 to 15:46, 12. If Block 2 runs late and NB3 s5 moves
after lunch, do exercise 1 of NB3's after-class list (the 60/40 portfolio against the frontier,
5 minutes) at 13:30 before s5.

## 6. If the day runs late, cut in this order

1. **NB4 s5, "Perturb one input" (4 minutes).** Say its result in one sentence: moving RIO's
   expected return by a quarter of a standard error brings BHP into the portfolio.
2. **NB3 s7, the capital market line, reduced to its chart (saves 4).** Show the chart, say that the
   slope of the line is the Sharpe ratio and that the name "capital market line" is a courtesy
   here. Two-fund separation is read after class.
3. **NB4 s6, "Use the stable input" and "Two more, named only" (2).** Keep the hands-on cap and the
   equal-weight benchmark.
4. **NB1 s6, "Covariance by hand" (2).** `returns.cov()` in s7 does the job.
5. **NB2 s6, "Three more pairs" (2).** Exercise 2 is a fourth pair.

Never cut: NB1 s9 (it defines `tickers` and `rf`, which the exercises use); NB2 s7 (the known
value 0.5164 of the AI session); NB3 s3 to s6 and s8 (the lab uses the optimisers, the frontier and
`max_weight`, and the AI session uses the known value 1.488); the lab; NB4 s2 to s4 (outcome 4);
the year-by-year table in NB4 s7 (the AI session's second known value); the AI session. Cutting a
hands-on step is the last resort and never two in a row.

## 7. Time in hand

| Block | If the time is not needed |
|---|---|
| 1 (5) | NB1 exercise 3 (the inputs on 2021 to 2025 only) |
| 2 (9) | Go on into NB3 s6, the efficient frontier |
| 3 (7) | Start NB4 s4; or show the chart in NB3 G3 (random search against the optimiser) |
| 4 (9) | NB4 G4, "Which input matters more?", as a two-minute demonstration, before the AI session |

## 8. Notebook 1, `1_from_prices_to_inputs.ipynb`

In class 70 minutes. Going further about 45 minutes with its exercises (builder to restate).

**Front matter.** Title cell with the introduction, the "In class today" box (the six rows of
section 3 for this notebook, with which are lecture and which hands-on) and objectives for Part A
only: load, check and fill a price file; say why portfolio work uses simple returns; annualise a
mean and a volatility and say how uncertain the mean is; read a covariance and a correlation
matrix; use shapes, `axis=`, broadcasting and `@`; compute a portfolio's return and volatility two
ways. "Before you start" (cell 2, with the import paragraph of cell 4), then the setup cell: cell 5
plus the line `USE_LIVE_DATA = False` with a comment that it stays off in class and that G1
explains it.

**Part A: In class**

| New | Title | Source at HEAD |
|---|---|---|
| 1 | The question for today | Cell 3 |
| 2 | The data | Cells 6 to 9. In cell 7, after the `read_csv` line, the two lines `if USE_LIVE_DATA:` and the download from cell 11, with a comment pointing to G1. After cell 9: one sentence giving the rule "every label is taken from the table itself (`prices.columns`, later `mu.index`), never from a separately typed list; G1 shows what goes wrong otherwise", and the second paragraph of cell 14 (selection with hindsight) |
| 3 | Check and clean | Cells 15 to 24 |
| 4 | Simple returns add across assets | Cells 25 to 28; the first paragraph of cell 29 with one sentence recalling that Day 4 showed log returns add across time (G2 checks it); cell 31 from "This is the fact that decides" (the "Fact 2" label goes); cells 32 to 35 |
| 5 | Annualising, and how good the estimate is | Cell 36; cell 37 with the added line `n_returns = len(returns)`; the first two paragraphs of cell 38; from cell 44 "The convention for today" (replace the figure 18.54% with a pointer to G3), "A note on the 252" and "How good is the estimate?"; cell 45; the first three paragraphs of cell 46; then hands-on H1 |
| 6 | NumPy for matrices | Cells 49 to 69 |
| 7 | Covariance and correlation | Cells 70 to 82 |
| 8 | A first portfolio | Cells 83 to 87 |
| 9 | Into the module | Cells 88 to 96 |

**Your turn (in class).** Exercise 1 is old exercise 2 (cells 101 to 103). Exercise 2 is old
exercise 5 (cells 110 to 112), without "(harder)" in its heading. Both use `tickers`, so they come
after section 9.

**Recap** (cell 113): the bullets on the volatility drag and the CAGR shrink to one clause that
points to G3; the rest stands.

**Part B: Going further (after class)**

| New | Title | Source at HEAD |
|---|---|---|
| G1 | The live route | Cell 10 (reworded: the switch is in the setup cell and the download in section 2); the `print` line of cell 11; cells 12 and 13; the first paragraph of cell 14 |
| G2 | Log returns add across time | Cell 29 from "Fact 1"; cell 30; the first sentence of cell 31 |
| G3 | Arithmetic mean against compound growth | Cell 38 from "Arithmetic mean against compound growth"; cells 39 to 43; the first paragraph of cell 44; the last paragraph of cell 46; cells 47 and 48 (the table of every estimate) |

**Your turn (after class).** Exercise 3 is old 1; exercise 4 is old 3 (it now points to G2 and G3);
exercise 5 is old 4.

**B.7 restatements.** `n_returns` defined in the annualising cell (cells 45 and 47 use it).
`USE_LIVE_DATA` defined in the setup cell (cells 91 and 95 use it). Nothing else in Part A reads a
Part B name: `growth` (cell 23), `log_returns` (cell 28) and `standard_error` (cell 45) are all
made in Part A.

## 9. Notebook 2, `2_two_assets_by_hand.ipynb`

In class 48 minutes. Going further about 50 minutes with its exercises.

**Front matter.** Title, introduction, box, objectives for Part A (the fourth objective at HEAD
stands; the first drops "and from a 2 x 2 covariance matrix"; add "compute a Sharpe ratio with a
stated risk-free rate"). "Before you start" (cell 1) and the setup cell (cell 2).

**Part A: In class**

| New | Title | Source at HEAD |
|---|---|---|
| 1 | Two assets, one formula | Cells 3 to 7 |
| 2 | The function | Cells 8 to 14, then a line "Stop here for exercise 1 (5 minutes)" |
| 3 | The opportunity set | Cells 15 to 19 |
| 4 | The minimum-variance weight | Cells 20 to 24 |
| 5 | What correlation does | Cells 25 to 28; cell 29 as far as the end of statement 2 ("Three statements" becomes "Two statements", with a pointer to G2 for the limiting cases); from cell 32 "Try it (optional): a slider for the correlation"; cell 33 |
| 6 | Back to the opening question: CBA and BHP | Cells 34 to 42, then "Stop here for exercise 2 (8 minutes)" |
| 7 | The Sharpe ratio with a risk-free rate | Cells 50 to 56 (old section 8). The definition of the risk-free rate is already here; the aside about the riskless weight "in section 5" points to G2 |

**Your turn (in class).** Exercise 1 (cells 57 to 59) and exercise 2 (cells 60 to 62), numbers
unchanged.

**Recap** (cell 72): the bullet on correlations of -1 and +1 and the bullet on the matrix form
become pointers to G2 and G1.

**Part B: Going further (after class)**

| New | Title | Source at HEAD |
|---|---|---|
| G1 | From sums to matrices | Cells 43 to 49 (old section 7) |
| G2 | The two limiting cases | The third statement of cell 29; cells 30 and 31; cell 32 as far as the end of the arbitrage paragraph (its "section 8" becomes "section 7") |

**Your turn (after class).** Exercises 3, 4 and 5, numbers unchanged. Exercise 4 points to G2.

**B.7 restatements.** None. Section 7 uses `fine_weights`, `fine_returns`, `fine_vols` (section 4)
and `weights`, `mix_returns`, `mix_vols`, `min_index` (section 3), all in Part A.

## 10. Notebook 3, `3_many_assets_and_the_efficient_frontier.ipynb`

In class 70 minutes (48 before lunch, 22 after). Going further about 110 minutes with its exercises.

**Front matter.** Title, introduction, box, objectives for Part A (the five at HEAD, with "draw the
capital market line and state two-fund separation" kept). "Before you start" (cell 1; the pointer
to notebook 2 becomes "the Sharpe ratio (section 7)" and "the matrix form (notebook 1 section 8;
notebook 2 G1)"; `pytest` is "taught in Day 3's AI session"). Setup (cells 2 and 3), the inputs
table (cells 4 and 5), then a cell of chart helpers: cell 25 (`mark_assets` and `label_axes`) with
the third paragraph of cell 24 above it and a sentence saying the cell is run, not studied.

**Part A: In class**

| New | Title | Source at HEAD |
|---|---|---|
| 1 | N assets in matrix form | Cells 6 to 17 and the first paragraph of cell 18. Then a short bridge: the module holds the four calculations as `pt.portfolio_return`, `pt.portfolio_volatility`, `pt.portfolio_sharpe_ratio` and `pt.portfolio_stats(weights, mu, cov, risk_free_rate)`, which returns the tuple (return, volatility, Sharpe ratio) for one portfolio or many; the two bullets of cell 20 (no default for `risk_free_rate`; not Day 4's `sharpe_ratio`); "G1 writes them out". Then hands-on H2 |
| 2 | What the theory assumes | Cell 23 ("section 9" becomes "section 7") |
| 3 | Twelve assets: the feasible set by simulation | Opens with the boxed definition of the feasible set and the paragraph on dominated portfolios from cell 34 (drop "Section 7 comes back to these three assets"). "Random weights that sum to 1": cell 27 from "To see where" (reworded for twelve assets), cell 28, the first paragraph and the three bullets of cell 29, and one sentence that `pt.sample_weights(n_assets, n_portfolios, rng, alpha)` wraps the call. Then cells 35 to 38, the first paragraph of cell 39, the second and third sentences of cell 41, cells 42 to 48 |
| 4 | An optimiser instead of luck: minimum variance | Cells 49 to 63, then hands-on H3 |
| 5 | Maximum Sharpe | Cells 64 to 73 |
| 6 | The efficient frontier | Cells 83 to 92; cell 93 as far as the end of the two points of wording ("the result of section 7" becomes "G3"); then hands-on H4. Opens with a note in place of "End of the first sitting": in class lunch falls about here, so run every cell above first |
| 7 | A risk-free asset: the capital market line | Cells 96 to 100; cell 101 as far as the end of "Two-fund separation" |
| 8 | Constraints change the answer | Cells 104 to 107 |

After section 8, two lines: "Using AI on this: see `ai_session/AI_4_plan_then_review.ipynb`, today
at 15:41."

**Your turn (in class).** No exercise at the end: the hands-on steps are in sections 1, 4 and 6,
and the lab follows section 8. With time in hand, exercise 1.

**Recap** (cell 141): drop the bullet on AI assistants; mark the simulation-convergence clause as
G3.

**Part B: Going further (after class)**

| New | Title | Source at HEAD |
|---|---|---|
| G1 | The four functions written out | The second half of cell 18 ("The functions"); cells 19 to 22 |
| G2 | Three assets: from curves to a region | The first two paragraphs of cell 24; cell 26; the first paragraph of cell 27; the last paragraph of cell 29; cell 30; cell 31; cells 32 and 33; the first paragraph of cell 34; then the uniform shortcut: the second paragraph of cell 39, cell 40, the first sentence of cell 41 |
| G3 | How close does simulation get? | Cells 74 to 79; cell 80; cells 81 and 82 ("The top of the hill is flat" stays a subsection), without the "End of the first sitting" note |
| G4 | What is in the frontier portfolios? | Cell 93 from that heading; cells 94 and 95 |
| G5 | The risk-free rate matters | Cell 101 from that heading; cells 102 and 103 |
| G6 | Adding diversifiers (the lab's written-up answer) | Cells 108 to 111, with an opening line that the lab did this first |
| G7 | Closed forms | Cells 115 to 125 (the "optional" banner goes: all of Part B is optional) |

**Your turn (after class).** Exercises 1 to 5, numbers unchanged (cells 126 to 140). Pointers:
exercise 1 "notebook 1 exercise 2" and "section 7"; exercise 2(c) "G7"; exercise 3 gains "the lab
used this cap"; exercise 4 "section 6" and "section 8"; exercise 5 "section 6".

**Moved out.** Cells 112 to 114 ("Using AI well") go to the AI session (section 12). They are not
kept in this notebook.

**B.7 restatements.** `mark_assets` and `label_axes` in the helper cell after setup (cells 42, 45,
92 and 100 use them). `mu_three` is no longer needed in Part A: the whole of old section 7 is in
G3, after G2 where `mu_three`, `cov_three`, `sharpes_3` and `vols_3` are made. Part A uses only the
module's `pt.sample_weights` and `pt.portfolio_*` functions, so the notebook's own copies (cells 19
and 30) can live in Part B. `shares` is made in G6 and used in G7: keep that order. Hands-on H3
must use new names (`bounds_50`, `result_50`), because `bounds`, `start`, `constraints` and
`result` are used again in sections 5 and 6. Hands-on H4 uses `w_ten` and rebinds nothing.

## 11. Notebook 4, `4_what_goes_wrong.ipynb`

In class 42 minutes (16 before the break, 26 after). Going further about 90 minutes with its
exercises.

**Front matter.** Title, introduction, box, objectives for Part A (the five at HEAD; the third
becomes "show how far one small change in one input moves the weights"). "Before you start"
(cell 1), setup (cell 2), the two reference portfolios (cells 3 to 5).

**Part A: In class**

| New | Title | Source at HEAD |
|---|---|---|
| 1 | The inputs are estimates | Cells 6 to 9; the first sentence of cell 10; from cell 12, two sentences on RIO and BHP using only figures Part A has (the gap of 0.97 points against standard errors above 8) and the closing two sentences ("The standard errors are a calculation..."); a pointer to G1 |
| 2 | Split the sample | Cells 13 to 23 |
| 3 | Two halves, two "optimal" portfolios | Cells 24 to 32 |
| 4 | Out of sample | Cells 33 to 35; hands-on H5; cell 36; cell 37 without its "Model check" paragraph; cell 39 |
| 5 | Perturb one input | Cell 40 (the two headings become one); cells 41 to 43; the first paragraph of cell 44; one sentence that G3 perturbs all twelve at once |
| 6 | Simple remedies | The first two sentences of cell 56. "Weight caps": "A cap is a way of saying 'I do not believe my estimates that much'", hands-on H6, then the second paragraph of cell 58. "An equal-weight benchmark" and "Use the stable input" from cell 58; cell 59; cell 60 |
| 7 | Episode: when bonds stopped cushioning shares (2021 to 2022) | Cells 61 to 70; cell 71 as far as the end of "The fall in bonds"; one sentence that the basket itself rose in 2022 because three of its ten shares are resource companies (G5); from cell 78 the paragraph "The usual account of the cause" and "The lesson, tied to the model" |
| 8 | What a careful analyst does | Cell 79 |

**Your turn (in class).** No exercise at the end: the hands-on steps are in sections 4 and 6, and
the AI session follows.

**Recap of the day** (cell 95): the bullet on the 45 pairs points to G1; "with the right means and
a stale covariance matrix" points to G4; "week" becomes "day".

**Part B: Going further (after class)**

| New | Title | Source at HEAD |
|---|---|---|
| G1 | Can the data rank two shares? | Cell 10 from its second paragraph; cell 11; cell 12 |
| G2 | A model check on the out-of-sample figures | The "Model check" paragraph of cell 37; cell 38 |
| G3 | Perturb many inputs at once | Cell 44 from "Many at once"; cells 45 to 52; then "Caps across the 200 trials": the rest of cell 56, cell 57, the first paragraph of cell 58 |
| G4 | Which input matters more? | Cells 53 to 55 |
| G5 | More on the episode | "Falling together": cell 71 from that heading, cells 72 to 75, the first paragraph of cell 76. "An honest caveat about our basket": the rest of cell 76, cell 77, the first paragraph of cell 78. "Outside facts": the table and the two paragraphs after it from cell 78 |

**Your turn (after class).** Exercises 1 to 5, numbers unchanged (cells 80 to 94). Exercise 5 (the
walk-forward test) is named as the first to do.

**B.7 restatements.** `weights_trials_capped` is no longer read in Part A: its cell (57) is in G3
with the trials, and the caps subsection of section 6 uses `w_capped_first` from section 4 and the
participant's own `w_cap_15` (hands-on H6). `stats_row` (cell 36), `positions` (cell 9), `standard_errors`
(cell 7), `total_weight_change` (cell 29), `shares`, `bonds`, `gold` and `compound_return`
(cell 62) are all made in Part A. `daily_pair` and `monthly` are made and used in G5.

## 12. AI session 4, `ai_session/AI_4_plan_then_review.ipynb`

15:41, 55 minutes. Built to plan E.7 with E.1 to E.3 and E.9; the shape is
`FM_yield_curve/ai_session/AI_2_tests_first_and_context.ipynb`.

| Minute | Type | What |
|---|---|---|
| 0 to 5 | L | Reviewing an agent's work is code review: the plan, the diff, the tests, the scope. Three things to look for today |
| 5 to 35 | H | Exercise A: plan, edit the plan, hand it to the agent, review with the checklist, compare with `pt.max_sharpe_weights` |
| 35 to 48 | H | Exercise B: three numbers, recalled against computed |
| 48 to 55 | O | Debrief; one line in `AI_USE.md` |

- **The briefing is old section 12 of notebook 3** (cells 112 to 114 at HEAD): the task, the weak
  and the specified prompt, the known values, "when it fails". Its check cell (113) becomes
  `ai_session/test_my_optimiser.py`, with the fourth check of E.7 (bounds that cannot sum to 1
  raise `ValueError`). The test file draws its own sample with `pt.sample_weights` and a seeded
  generator, because it cannot read the notebook's `sharpes_even`.
- **Known values, all met in Part A today:** weights 1/3 and 2/3 and Sharpe ratio 0.5164 on assets
  A and B (notebook 2 section 7); Sharpe ratio 1.488 on the twelve assets (notebook 3 section 5);
  the CBA and BHP correlation 0.358 (notebook 1 section 7 gives 0.3576, notebook 2 section 6
  0.358); VAF in calendar 2022, -9.7% (notebook 4 section 7, the year-by-year table); the
  risk-free rate 2.0%, the average RBA cash rate target over 2016 to 2025 (`data/README.md`;
  notebook 1 section 9 and notebook 2 section 7).
- **Files:** the notebook; `ai_session/test_my_optimiser.py`; `ai_session/REVIEW_CHECKLIST.md`;
  `ai_session/samples/my_optimiser_good.py`, `my_optimiser_shortcut.py` (passes every test by
  calling the course function) and `my_optimiser_no_risk_free_rate.py` (fails the 0.5164 check);
  `.github/copilot-instructions.md`. `pytest.ini` has `testpaths = tests`, so the repository's own
  test run does not collect the session's test file, which fails until a participant's
  `my_optimiser.py` exists. That must stay true.
- **Part A and Part B.** Part A is the session. Part B holds the fallback (reviewing the three
  samples with the checklist) written as an after-class exercise as well, and anything that does
  not fit 55 minutes.

## 13. Day 5 Lab 1, `FM_portfolio_optimisation_lab01.ipynb` (private, `fm_labs`)

13:52, 45 minutes, pairs. Rewritten to plan D.3; the shape is `fm_labs/FM_yield_curve_lab01.ipynb`
and its `_sol`. It uses `portfolio_tools` and `data/asx_prices.csv` only, and nothing beyond Part A
of notebooks 1 to 3: selecting by label (`mu[members]`, `cov.loc[members, members]`; notebook 1
section 7 did it with `corr.loc[shares, shares]`), `pt.min_variance_weights`,
`pt.max_sharpe_weights` with `max_weight`, `pt.portfolio_stats`, `pt.efficient_frontier`.

| Step | Minutes | Task | Reference value for the `assert` |
|---|---|---|---|
| 0 | 3 | Save the file beside `portfolio_tools.py`; run the standard opening cell | Twelve tickers; `rf` is 0.02 |
| 1 | 9 | Ten shares: minimum-variance and maximum-Sharpe portfolios | Volatility 13.32%; Sharpe ratio 0.959 |
| 2 | 12 | Add VAF, then VAF and GOLD; one table of three universes (minimum-variance volatility, maximum Sharpe ratio, largest weight) | 4.02% and 0.959; 4.00% and 1.488 |
| 3 | 8 | Three efficient frontiers on one chart | Each frontier's first volatility equals the minimum-variance volatility of step 2 |
| 4 | 6 | A 20% cap on the twelve assets; what changed | Sharpe ratio 1.221; four assets at 20% |
| 5 | 7 | The correlation of VAF with the equal-weight share basket, 2016 to 2020 and 2021 to 2022 | -0.17 and +0.24 |

Step 3 is the one a pair that is behind at 14:22 leaves out (the instructor shows the chart). Step 5
is not skipped: it opens notebook 4 section 7. The written-up answer is notebook 3, G6. The lab
builder recomputes every value; those above are from notebook 3 at HEAD (old section 11 and
exercise 3) and from a calculation for this sheet (step 5: -0.167 and 0.236).

## 14. Maps

**Files.** No notebook is renamed: `1_from_prices_to_inputs`, `2_two_assets_by_hand`,
`3_many_assets_and_the_efficient_frontier` and `4_what_goes_wrong` keep their names. New:
`ai_session/` and `.github/copilot-instructions.md`. Rewritten in the private repository:
`FM_portfolio_optimisation_lab01.ipynb` and `_sol`.

**Sections.**

| Notebook | Old | New |
|---|---|---|
| 1 | 1 to 9 | 1 to 9, unchanged |
| 1 | 2, "The live route" | G1 (the label rule and the survivorship caution stay in section 2) |
| 1 | 4, "Fact 1: log returns add across time" | G2 |
| 1 | 5, "Arithmetic mean against compound growth" and the table of every estimate | G3 |
| 2 | 1 to 6 | 1 to 6, unchanged |
| 2 | 5, the limiting cases (correlation of -1 and +1) | G2 |
| 2 | 7 "From sums to matrices" | G1 |
| 2 | 8 "The Sharpe ratio again, now with a risk-free rate" | 7 |
| 3 | 1 | 1 ("The functions" to G1) |
| 3 | 2 | 2 |
| 3 | 3 "Three assets" | G2 (random weights and the definition of the feasible set to section 3; the chart helpers to the setup) |
| 3 | 4 | 3 (the uniform shortcut to G2) |
| 3 | 5 | 4 |
| 3 | 6 | 5 |
| 3 | 7 "How close does simulation get?", with "The top of the hill is flat" | G3 |
| 3 | 8 | 6 ("What is in the frontier portfolios?" to G4) |
| 3 | 9 | 7 ("The risk-free rate matters" to G5) |
| 3 | 10 | 8 |
| 3 | 11 "Adding diversifiers" | G6 |
| 3 | 12 "Using AI well" | `ai_session/AI_4_plan_then_review.ipynb` |
| 3 | 13 "Going further (optional): closed forms" | G7 |
| 4 | 1 to 8 | 1 to 8, unchanged |
| 4 | 1, the 45 pairs of shares | G1 |
| 4 | 4, "Model check" | G2 |
| 4 | 5, "Many at once", and the capped trials of 6 | G3 |
| 4 | 5, "Which input matters more?" | G4 |
| 4 | 7, "Falling together", the caveat about the basket, "Outside facts" | G5 |

**Exercises.**

| Notebook | Old | New |
|---|---|---|
| 1 | 2 | 1 (in class) |
| 1 | 5 | 2 (in class) |
| 1 | 1, 3, 4 | 3, 4, 5 (after class) |
| 2 | 1, 2 | 1, 2 (in class) |
| 2 | 3, 4, 5 | 3, 4, 5 (after class) |
| 3 | 1 to 5 | 1 to 5 (after class) |
| 4 | 1 to 5 | 1 to 5 (after class) |

## 15. Files that are not notebooks

Not assigned to a notebook builder. They follow the notebooks, from this sheet.

- `README.md`: rewritten to the shape of `FM_yield_curve/README.md`: outcomes (B.4), the run sheet
  of section 3 in participant wording (no type codes), the contents table (70 and 45;
  48 and 50; 70 and 110; 42 and 90, the after-class figures as the builders restate them), the
  lab (named; the instructor distributes it), the AI session, the standard AI paragraph, the
  Codespace steps, glossary additions, and "Renamed in the six-day refit" holding the section and
  exercise maps of section 14. Nothing about instructor notes or owner decisions.
- `/home/user/fm_labs/instructor/Day5_INSTRUCTOR_NOTES.md` (private): sections 3, 5, 6 and 7 of
  this sheet with what to lecture and demonstrate, common participant errors, the AI session
  minute by minute, the Copilot items to confirm (E.1) and owner items.
- `CONTENT_REVIEW.md`: its line 3, its status-table rows and above all its "Other branches" section
  name old tutorial answer files, the branches and commits that hold them and how they were
  extracted. Ruling c applies: each such statement becomes a neutral sentence, and the removed
  text goes verbatim to `/home/user/fm_labs/instructor/Day5_private_notes.md`.
- `tools/check_in_class_path.py` and `tools/check_pointers.py`, copied from `FM_yield_curve/tools`
  and adapted; `tests/test_reference_values.py` rerun, with the new hands-on values added.
- `portfolio_tools.py` docstrings and comments, `data/README.md`, `requirements.txt` comment,
  `tests/`: "week" becomes "Day" (comments and docstrings only; no code).
- `.devcontainer/devcontainer.json`: the Copilot extension is "instructor to confirm" (E.1 item 2);
  not changed without a confirmed name.
- `/home/user/fm_labs/README.md`: the Day 5 row.

## 16. Builder groups

| Group | Files | Why together |
|---|---|---|
| morning | Notebooks 1 and 2 | Notebook 2 points to notebook 1's sections throughout; both are light moves |
| optimiser | Notebook 3 | The heaviest restructure of the day |
| estimates | Notebook 4 | Independent of the others' moves |
| ai_session | `ai_session/` and `.github/copilot-instructions.md` | New files. It takes old section 12 of notebook 3 from HEAD with `git show`, so it shares no working file with the optimiser group |
| lab | `fm_labs/FM_portfolio_optimisation_lab01.ipynb` and `_sol` | New files in the private repository |

## 17. What was and was not checked

- Read: every cell of the four notebooks at HEAD; plan sections A, B.4, B.6, B.7, D, E.1 to E.3,
  E.7, E.9, G.1 and G.2; the timing sections of both Day 3 verification reports; the Day 3 README,
  instructor notes, notebook 6 and lab as the model.
- Run, in the build venv, with the code cells of each designed Part A executed in order from an
  empty namespace, then the Part B cells after them: all four designs run with no error once
  `n_returns` and `USE_LIVE_DATA` are restated in notebook 1 and the chart helpers are moved up in
  notebook 3. This was a plain `exec` of the code cells, without the deliberate-error cell, not an
  nbconvert run, and without the new hands-on cells.
- Computed: every expected result in section 5 and the two correlations of lab step 5.
- Not done: no notebook, module, README or lab was changed. The lab's reference values other than
  step 5 are quoted from notebook 3 and were not recomputed. The cut order was reasoned from the
  dependencies above and was not executed cut by cut. Timings rest on the stated pace, not on a
  room. Nothing about GitHub Copilot was tested.

## 18. Addendum, 24 December 2026: after the first independent verification

Sections 1 to 17 are kept as written. Where this addendum differs, it wins.

**Why.** The verifier (`DAY5_refit_verify1.md`) timed the finished notebooks at about 19 minutes of
real slack (2.7, 9.0, 4.1 and 2.7 by block) against the 20 required. Four moves were estimated to
restore about 26 (4.7, 9.0, 4.8 and 7.7). Counted again after the edit, by the same method, the
figure is about 25 (4.5, 9.0, 4.5 and 7.2).

| Move | From | To |
|---|---|---|
| a | NB1 s6, "Covariance by hand" | NB1 G4, a new section. `.T` is introduced in one clause in s7, which uses it |
| b | NB4 s5, the change to gold's expected return | The start of NB4 G3. The RIO test stays, with its prediction and the sentence on `mu.copy()` |
| c | NB3 s7, "What to call the line" | The end of NB3 G5. One sentence stays in s7 |
| d | AI session 4, exercise A step 5, typed by everyone | Shown once by the instructor in the debrief. Everyone still writes the prediction. Pairs who finish early type it |

**Amended clock.** Rows not listed are unchanged.

| Time | Min | Type | Where |
|---|---|---|---|
| 09:42 | 11 | W | NB1 s6 |
| 09:53 | 7 | W | NB1 s7 |
| 10:00 | 6 | W 3, L 3 | NB1 s8, s9 |
| 10:06 | 17 | H | NB1 exercises 1 and 2 |
| 10:23 | 7 | B | |
| 13:40 | 6 | L | NB3 s7 |
| 13:46 | 5 | W | NB3 s8 |
| 13:51 | 45 | LAB | Day 5 Lab 1. The rule for pairs still on step 2 applies at 14:21 |
| 14:36 | 6 | L 4, W 2 | NB4 s1 |
| 14:42 | 6 | W | NB4 s2 |
| 14:48 | 4 | W | NB4 s3 |
| 14:52 | 8 | B | |
| 15:24 | 3 | W | NB4 s5 |
| 15:27 | 6 | W 2, H 4 | NB4 s6 |
| 15:33 | 7 | L | NB4 s7, s8 |
| 15:40 | 52 | AI | AI session 4: section 1 at 15:40, section 2 at 15:45, exercise A at 15:50 (22 minutes, hard stop for the agent at 16:07), exercise B at 16:12, debrief at 16:25 |
| 16:32 | 13 | B | |

**Totals.** Opening and wrap-up 30, lecture 33, walk-through 141, hands-on 52, lab 45, AI session 52,
time in hand 37 (7, 9, 8 and 13 by block): 390. In-class minutes by notebook: 68, 48, 69 (48 and 21)
and 41 (16 and 25). Typed work: 52 hands-on, 45 lab and about 39 of the AI session, 35 per cent of
contact time.

**Cut order.** Cut 4 of section 6 has gone, because the passage is now in Part B. The order is NB4 s5
(3), NB3 s7 down to its chart (saves 3), the end of NB4 s6 (2), NB2 s6 "Three more pairs" (2).

**Other changes.** NB3 G6 is titled "Adding diversifiers" only (section 10 gave a longer title): the
longer one told participants, during the lab, where the lab's answer is. For the same reason NB3 exercise 3
no longer says that the lab used its cap.
