# Day 6 amended run sheet: FM_options, machine learning and AI session 5

Status: design for the six-day refit. It amends plan section B.5 (and F, E.8, D.3 where stated) by
applying the coordinator's rulings on learning by doing and on buffer before anything is built.
Builders work from this file. Where it differs from `DELIVERY_PLAN.md`, this file wins.

Cell numbers below are 0-based cell indexes of the notebooks in `/home/user/FM_options` at `HEAD`
(cell 0 is the title cell). "s" is a section, "G" a Part B section.

## 1. What changed from plan B.5, and why

Timing method: the Day 3 verifier's second-round pace. Walk-through: 0.8 minute a code cell, plus
0.5 for a cell of 20 lines or more, plus 0.5 for a deliberate error, plus 1.5 for each "Predict the
output", plus 1 minute per 350 words of text. Lecture or demonstration: 0.4 minute a cell, 1 minute
per 250 words, 1 minute a prediction. 1.5 minutes to open each notebook and run its first cell.
Hands-on steps estimated one by one for three quarters of the room.

| Plan slot | Plan minutes | At that pace | Finding |
|---|---|---|---|
| Notebook 1, sections 1 to 4 and the protective put | 24 | 31.0 | 7 short. 15 code cells and 2,800 words |
| Notebook 1, section 7 | 11 | 10.3 | fits |
| Notebook 1, exercise 2 | 8 | cannot run | The plan calls it "four quotes checked against parity". The real exercise 2 builds a moneyness table with the `moneyness` function of section 5, which the plan moves after class |
| Notebook 2, sections 1 and 2 | 15 | 13.4 | fits |
| Notebook 3, sections 1 to 4 | 17 | 15.0 | fits |
| Block 1 | 75 | 77.7 | 3 over before any hands-on step is added, and 09:58 to 11:13 is 60 contact minutes with nothing typed |
| Notebook 3, sections 5 to 9 | 28 | 22.2 | generous |
| Notebook 3, exercises 1 and 2 | 12 | 14 | Exercise 2 is a seven-column table and uses intrinsic and time value (notebook 1 section 5, moved after class) |
| Notebooks 4 and 5, lecture | 13 | 12.3 | fits. Opening notebook 4 for one cell costs 1.5 of it |
| Notebook 5, sections 3 to 5 | 21 | 16.0 | generous, but two passages lean on notebook 4, which is not taught |
| Lab | 25 | 30 | No allowance for handing the file out and saving it beside the modules (Day 3 needed 35 for a 30-minute lab) |
| Notebook 6, sections 1 to 6 and 8 | 44 | 39.4 | fits only if section 4's thirteen by-hand cells are skipped; 44 minutes with nothing typed |
| Machine learning | 65 | not built | The plan's own section minutes sum to 65 with one hands-on step in 65 minutes |
| AI session 5 | 40 | 44 | Day 3's session ran 10 per cent over its plan |

Changes made here:

1. **Eight small hands-on steps and two decision points added** (section 4), so that the
   longest stretch of the in-class path with nothing typed is 31 minutes (09:15 to 09:46, with two
   "Predict the output" prompts inside it) and every other stretch is 23 minutes or less.
2. **Notebook 1's in-class exercise is new**: the plan's description had no exercise behind it.
   It checks four quotes against parity and finds the arbitrage in a fifth. The old exercise 2
   goes after class with section 5.
3. **Notebook 3's exercise 2 goes after class** and a 3-minute delta-by-bumping step takes its
   place in section 8. Exercise 1 moves up to straight after section 4.
4. **Notebook 6's in-class exercise (old exercise 2) moves up** to straight after section 2, which
   is all it needs.
5. **Moved to Part B beyond what the plan moved** (each is a whole run of cells that nothing later
   in class, the lab, the machine learning session or the AI session depends on):

   | Notebook | Cells at HEAD | What | Minutes saved |
   |---|---|---|---|
   | 1 | 69 (from "**Predict the output**"), 70, 71 (up to "### When parity fails") | Parity when the interest rate rises | 2.7 |
   | 2 | 21 (from "### A put, both ways"), 22, 23, 24 | The put by replication. The hands-on step prices the put by the shortcut | 1.1 |
   | 3 | 24 (last sentence), 25, 26 (first paragraph) | d2 "from the sentence" | 1.2 |
   | 3 | 33 (from "**3. Input checks**", shortened), 34, 35 (up to "### One function for calls and puts") | The three bad inputs in `try` and `except` | 1.9 |
   | 3 | 59, 60 (first paragraph) | The tree's delta (the tree is after class now) | 1.3 |
   | 3 | 65 (last paragraph), 66 to 71 | Vega by bumping, across strikes, and the chart. Plan: "one number" | 4.5 |
   | 5 | 18 (from "### Why one step was enough"), 19, 20 | Uses `simulate_gbm_paths` of notebook 4 | 1.2 |
   | 5 | 31 (from "### Back to the three step counts"), 32 to 35 | Depends on the cells above and on notebook 4's chart | 2.1 |
   | 6 | 29 to 41 | The three cleaning filters by hand. Plan: "the module's cleaning function only" | 6.8 |

6. **Notebook 4 is not opened in class.** Its one-line model is restated in notebook 5 section 2,
   as the plan allows. This saves the 1.5 minutes of opening a notebook for one cell.
7. **Lab 30 minutes (plan 25), AI session 44 (plan 40), machine learning 71 (plan 65)**: the plan's
   figures plus about 10 per cent, and for machine learning plus two short hands-on steps.
8. **Buffer 26 minutes, in every block (7, 5, 4, 10).** Because every slot below is budgeted at the
   verifier's pace (rounded up) and the lab, machine learning and AI slots carry the 10 per cent,
   the 26 is real slack, not paper slack. The builders of notebook 9 and of the AI session must
   hold their Part A to the minutes given here (section 6.9 and 6.10 say how).

Nothing verified is lost: every cell at `HEAD` is in Part A, in Part B or in the AI session file.
Nothing is CUT.

## 2. Outcomes (unchanged from plan B.5)

By 17:00 a participant can:

1. draw payoff and profit diagrams in code and use put-call parity to check a set of quotes;
2. price a European option with the Black-Scholes functions, explain each input, and check a price
   three ways; say why pricing uses the risk-free rate (from a one-step replication);
3. price the same option by Monte Carlo with a standard error, reproducibly;
4. back out an implied volatility with `brentq` and read a volatility smile from real quotes;
5. explain how a model learns from examples (data, parameters, loss, training, testing), show where
   a trained network fails, and relate that to why a language model can be fluent and wrong.

Where each is practised, not only shown: 1 in notebook 1 (the protective put chart; exercise 1);
2 in notebook 2 (the put by the shortcut) and notebook 3 (exercise 1; delta by bumping); 3 in
notebook 5 (your own seed) and the lab; 4 in notebook 6 (exercise 1; reading the smile); 5 in
notebook 9 (three hands-on steps) and the AI capstone.

## 3. Run sheet

L is lecture, W is walk-through (participants run cells and commit to each "Predict the output"
before running it), H is hands-on, LAB the lab, ML the machine learning notebook, AI the AI
session, B time in hand, O opening and close. "NB" is a notebook.

| Time | Min | Type | Where | Content |
|---|---|---|---|---|
| 09:00 | 15 | O | | Quiz on Day 5 (what `minimize` needs; in-sample against out-of-sample). Today's outcomes |
| 09:15 | 31 | L 6, W 25 | NB1 s1 to s5 | s1 a fund that wants insurance and s2 vocabulary (lecture, 8 with opening the notebook); s3 payoff at expiry with `np.maximum` (10; prediction: built-in `max` on an array); s4 profit is payoff less premium, all four positions (11; prediction: profit at 105); s5 a protective put, the numbers (2) |
| 09:46 | 4 | H | NB1 s5 | Hands-on: predict the shape, then plot the protective put against the share alone. Floor at -12.31 |
| 09:50 | 8 | W 5, L 3 | NB1 s6 | Put-call parity: two portfolios with the same payoff; a put price from a call price; "When parity fails" (lecture) |
| 09:58 | 8 | H | NB1 exercise 1 | Four quotes checked against parity; a fifth quote that breaks it (0.60 of riskless cash) |
| 10:06 | 13 | L | NB2 s1, s2 | One step with no interest (replication); one step with interest; the shortcut; what `p` is and is not (prediction: the analyst's 80%). The instructor runs the cells and participants run along |
| 10:19 | 4 | H | NB2 s2 | Hands-on: price the one-step put with `p`, 4.7158, and check parity against the call, 4.8771 |
| 10:23 | 7 | B | | If not needed, start NB3 s1 and s2 |
| 10:30 | | | | Break |
| 10:45 | 16 | W 14, L 2 | NB3 s1 to s4 | The formula you already have; the assumptions (lecture); the normal distribution; the formula once, readably, with the put |
| 11:01 | 6 | H | NB3 exercise 1 | A put and a call from the module, and parity between them to 1e-10 |
| 11:07 | 14 | W | NB3 s5 to s7 | Reading `black_scholes.py`, one function for calls and puts (prediction and deliberate error); price against the share price and against volatility; three checks |
| 11:21 | 8 | W 3, H 3, L 2 | NB3 s8 to s10 | Delta by bumping; hands-on: the delta of the Day 1 option by bumping, 0.7279; vega: what it is and one number (lecture); where sigma comes from (one sentence) |
| 11:29 | 10 | L | NB5 s1, s2 | The recipe and the catch; real-world drift against risk-neutral drift (prediction: which drift reproduces 10.45); the model in one line; why the risk-free rate |
| 11:39 | 13 | W | NB5 s3 to s5 | Pricing in four steps; run it again (prediction); the standard error, a 95% interval, checking the claim with 200 runs |
| 11:52 | 3 | H | NB5 s5 | Hands-on: your own seed. Price, standard error, interval; is 10.45 inside? Show of hands |
| 11:55 | 30 | LAB | Day 6 Lab 1 | Monte Carlo reproduces Black-Scholes, in pairs: 3 minutes to hand out and save the file; exercise 1 (your own function, returning price and standard error; 5.99); exercise 2 (five strikes, each with its standard error); exercise 4 (parity). Exercise 3 is for fast finishers; 5 to 7 are after class |
| 12:25 | 5 | B | | |
| 12:30 | | | | Lunch |
| 13:30 | 16 | W 14, L 2 | NB6 s1, s2 | Turning the formula around; `brentq` again, from a cell to a function (prediction: a call at 12.00), the module function; prices that have no implied volatility (lecture, deliberate error) |
| 13:46 | 6 | H | NB6 exercise 1 | Make your own test data and recover the volatility (the round trip) |
| 13:52 | 21 | W 19, L 2 | NB6 s3 to s6 | A real option chain; cleaning with the module function (lecture: the three filters and their reasons, 14,900 rows); the forward from parity for one expiry, and the trap of using the spot; the smile for one expiry (prediction: what would the chart look like if Black-Scholes were exactly right?) |
| 14:13 | 3 | H | NB6 s6 | Hands-on: predict, then read the implied volatility at 85% of the forward off the smile |
| 14:16 | 3 | L | NB6 s7 | What the smile says |
| 14:19 | 2 | L | | Pointers to what is after class: the tree (NB2 Part B), simulating paths (NB4), the Day 3 curve (NB7), the other Greeks, hedging and barriers (NB8) |
| 14:21 | 35 | ML | NB9 s1 to s5 | What machine learning is (lecture, 5); make the examples, with a typed check of one row (8); a straight line first (prediction, 7); a small neural network (9); train against test, with hands-on: price an option of your own with the network and with the formula (6) |
| 14:56 | 4 | B | | If NB9 s5 has not been reached, it moves to 15:15: Block 4 has 10 minutes in hand |
| 15:00 | | | | Break |
| 15:15 | 36 | ML | NB9 s6 to s10 | Overfitting (prediction, 8); hands-on: outside the training range, `S = 200` (8); has it learned finance? (6); what this means for trusting a model (lecture, 4); from this network to a language model (lecture, 10, ending with two questions answered aloud) |
| 15:51 | 44 | AI | AI session 5 | Choose a card and open the files (2); capstone in pairs: specification, tests first, delegate, review, disclosure (25); two pairs report (2); responsible use (10); five rules each, two read to a neighbour (5) |
| 16:35 | 10 | B | | An overrun of the capstone comes out of this, not out of the course close |
| 16:45 | 15 | O | | Course close: what was built in six days, the two assessed tasks, feedback |

### Totals (minutes)

| Activity | Block 1 | Block 2 | Block 3 | Block 4 | Day |
|---|---|---|---|---|---|
| O (opening 09:00, close 16:45) | | | | | 30 |
| L | 22 | 14 | 9 | | 45 |
| W | 30 | 44 | 33 | | 107 |
| H | 16 | 12 | 9 | | 37 |
| LAB | | 30 | | | 30 |
| ML | | | 35 | 36 | 71 |
| AI | | | | 44 | 44 |
| B | 7 | 5 | 4 | 10 | 26 |
| Block total | 75 | 105 | 90 | 90 | 360 |

Total 390. In-class minutes by file: notebook 1, 51; notebook 2, 17; notebook 3, 44; notebook 4,
0; notebook 5, 26; notebook 6, 49; notebooks 7 and 8, 0; notebook 9, 71; AI session 5, 44. Those
sum to 302; with the pointers (2), the lab (30), opening and close (30) and time in hand (26) that
is 390.

Inside the 71 minutes of machine learning: L 19 (s1 5, s9 4, s10 10), H 13 (s2 2, s5 3, s7 8),
W 39. Inside the 44 of the AI session: H 27, L and discussion 12, O 5. Timetabled doing across the
day: 37 + 30 + 13 + 27 = 107 minutes, 27 per cent of contact time.

### At the verifier's pace, slot by slot

| Slot | Budget | Estimate | Counted |
|---|---|---|---|
| NB1 s1 to s5 | 31 | 31.3 | opening 1.5; cells 0 to 2, 2.0; s1 2.7 (L); s2 2.5 (L, with the three added sentences); s3 9.7; s4 10.7; s5 cells 48 to 52a, 2.2 |
| NB1 hands-on | 4 | 4.0 | three plot lines and one read-off |
| NB1 s6 | 8 | 7.5 | cells 61 to 75 less the moved passage |
| NB1 exercise 1 | 8 | 8.0 | |
| NB2 s1, s2 | 13 | 12.3 | opening 1.5; cells 1 to 5, 1.9; s1 3.4; s2 cells 13 to 21a, 5.5 (lecture pace) |
| NB2 hands-on | 4 | 4.0 | |
| NB3 s1 to s4 | 16 | 16.2 | opening and cells 1 to 4, 3.7; s1 2.5; s2 1.3; s3 4.7; s4 4.0 |
| NB3 exercise 1 | 6 | 6.0 | |
| NB3 s5 to s7 | 14 | 14.2 | s5 6.6; s6 4.4; s7 3.2 |
| NB3 s8 to s10 | 8 | 8.2 | s8 3.3; hands-on 3.0; s9 cells 63 to 65a, 1.5; s10 0.4 |
| NB5 s1, s2 | 10 | 9.9 | opening and cells 1 to 3, 3.5; s1 0.5; s2 4.9; the model line 1.0 |
| NB5 s3 to s5 | 13 | 12.7 | s3 cells 10 to 18a, 4.4; s4 2.9; s5 cells 24 to 31a, 5.4 |
| NB5 hands-on | 3 | 3.0 | |
| Lab | 30 | 30 | 3 + 11 + 9 + 7 |
| NB6 s1, s2 | 16 | 16.4 | opening and cells 1 to 4, 3.6; s1 2.6; s2 10.2 |
| NB6 exercise 1 | 6 | 6.0 | |
| NB6 s3 to s6 | 21 | 21.1 | s3 3.2; s4 1.5; s5 9.4; s6 7.0 |
| NB6 hands-on | 3 | 3.0 | |
| NB6 s7 | 3 | 2.2 | |

The notebook estimates sum to 186.0 against a budget of 187 (the 2 minutes of pointers at 14:19
are extra to both). The lab, machine learning and AI session budgets already carry the 10 per
cent. Real slack is therefore about the 26 minutes shown, unless the machine learning notebook is
built longer than its 71 minutes.

## 4. Learning by doing: every typed step and decision point

Each hands-on step is a heading `### Hands-on: <what> (N minutes)` inside its section, a
"predict, then type it yourself" instruction, an empty code cell `# Hands-on: write your code here`
and a collapsed solution with a "what you should see" paragraph, as in Day 3
(`/home/user/FM_yield_curve/5_bootstrapping_a_zero_curve.ipynb`, cells 31 to 33). Each uses only
what Part A has taught by that point. Each solution must be executed by the builder after the
Part A cells above it, and its stated numbers must be the ones it prints. Every hands-on step uses
its own variable names (prefix `my_` or as given) and must not reassign a name that a later cell
of the notebook reads.

| Clock | Where | What participants type or decide | Expected result |
|---|---|---|---|
| about 09:30 | NB1 s3 (existing) | Predict: what does the built-in `max(S_T - K, 0)` do on an array? | An error; `np.maximum` is the element-by-element version |
| about 09:41 | NB1 s4 (existing) | Predict: the share finishes at 105. Is the call exercised, and what is the profit? | Exercised; profit -5.45 |
| 09:46 | NB1 s5, new, after cell 52's first paragraph | Predict the shape of the protective put's profit line. Then plot `share_profit` (dashed grey) and `protective_put_profit` against `S_T` on one chart with a line at zero, and print the lowest value of `protective_put_profit` | Flat at -12.31 for every price at or below 90 (10 for the fall to the strike plus the 2.31 premium), then rising one for one, parallel to the share and 2.31 below it. "Flat, then rising with slope 1 is the shape of a call: section 6 turns that into an equation" |
| 09:58 | NB1 exercise 1, new | Share at 100, `r = 0.05`, `T = 1`. Quotes: call 80 at 24.59, put 80 at 0.69, call 120 at 3.25, put 120 at 17.40. (1) For each strike compute `C - P` and `S0 - K * np.exp(-r * T)`; do the quotes satisfy parity to within 0.01? (2) Another market quotes the 120 put at 18.00 with the 120 call still at 3.25. Which is dear? Name the four trades and compute the cash received today; `assert` that the cash at expiry is zero for every price in `S_T` | (1) 23.90 against 23.9016 and -14.15 against -14.1475: both hold. (2) Parity gives a put of 17.3975, so 18.00 is dear by 0.6025: sell the put, buy the call, short the share, lend `120 * exp(-0.05)` = 114.1475; cash today 0.6025 |
| about 10:14 | NB2 s2 (existing) | Predict: the analyst is sure of an 80% chance of a rise. Is her value the price? | No: 15.2197 against the copy's 9.5929 |
| 10:19 | NB2 s2, new, after cell 21's second paragraph | The put with strike 100 pays 0 if the share goes up and 10 if it goes down. Price it with the shortcut (`p_hand` is already defined), then check `replication_price - my_put_price` against `S0 - K * np.exp(-r * T)` with an `assert` | `p_hand` 0.504237; put 4.7158; call less put 4.8771 on both sides |
| 11:01 | NB3 exercise 1 (existing, unchanged) | A put and its delta for share 100, strike 110, six months, 3%, 30%; the call; `assert` parity to 1e-10 | Put 13.60, delta -0.61; call 5.24 |
| about 11:09 | NB3 s5 (existing) | Decide: what should `black_scholes(..., "c")` do? | It raises `ValueError` |
| 11:24 | NB3 s8, new, after cell 58 | The Day 1 option (share 100, strike 95, one year, 5%, 20%) has a delta of 0.728 according to the formula (section 1). Confirm it by bumping the share price by 0.01 each way and repricing: three lines, then an `assert` against `delta` from section 1 to within 1e-6. Use the names `my_price_up`, `my_price_down`, `my_bumped_delta`; do not reassign `h` | 0.727897 by the bump; the formula gives 0.727897 |
| about 11:33 | NB5 s2 (existing) | Predict: with `mu = 0.15`, above or below 10.45? Which drift reproduces 10.45? | Above (18.03); only `mu = r` |
| about 11:44 | NB5 s4 (existing) | Predict: will three runs with one generator give equal prices? | No: 10.3452, 10.7439, 10.6588 |
| 11:52 | NB5 s5, new, after cell 31's first two paragraphs | Choose your own seed. Repeat the four steps with 10,000 paths in one cell, with the names `my_rng`, `my_z`, `my_prices`, `my_discounted`, `my_price`, `my_se`. Print the price, the standard error and the 95% interval. Is 10.4506 inside? The instructor counts hands | With seed 7: 10.2280, standard error 0.1455, interval 9.94 to 10.51, which contains 10.4506. About one participant in twenty should find that their interval misses, and that is what 95% means |
| 11:55 | Lab | Section 7 | |
| about 13:41 | NB6 s2 (existing) | Predict: the standard call trades at 12.00. Above or below 20%? At 8.00? | 24.11% and 13.38% |
| 13:46 | NB6 exercise 1 (old exercise 2, unchanged) | For `S0 = 100`, `K = 90`, `T = 0.5`, `r = 0.03` price a call and a put at `sigma = 0.30`, recover the volatility from each, `assert` both are 0.30 to 1e-8 | Both 0.30000000 |
| about 14:08 | NB6 s6 (existing) | Predict: if Black-Scholes were exactly right, what would the chart of implied volatility against strike look like? | A horizontal line |
| 14:13 | NB6 s6, new, after cell 69 | Predict: the implied volatility is 29.26% at 80% of the forward and 20.12% at 90%. What is it at 85%? Then find the option in `smile` nearest `strike_over_forward = 0.85` with the `idxmin` pattern of the cell above (names `my_level`, `my_nearest`) and print its strike, type, mid price and implied volatility | Strike 5180 put, mid 12.15, implied volatility 24.49% (checked on the Part A cells without the by-hand filters). A straight line between the two neighbours would give 24.69%: the smile is slightly curved here. The builder confirms the figures from the run |
| about 14:31 | NB9 s2, new | Type one line: price row 0 of the examples with your own `black_scholes_call` from this morning and `assert` it equals the target in that row to 1e-10 | Equal: the "answers" the network will learn from are this morning's formula |
| about 14:36 | NB9 s3 | Predict before fitting: will a straight line ever give a negative price? | Yes: 14.0% of test predictions in the prototype |
| about 14:51 | NB9 s5, new | Choose an option of your own inside the training range (`S` and `K` from 60 to 140, `T` from 0.1 to 2, `sigma` from 0.10 to 0.50). Price it with the network and with the formula and print the difference | The solution uses `S` 110, `K` 100, `T` 0.5, `sigma` 0.30 and states the two prices from the run. Most of the room is within about 0.1; the test error is about 0.06 |
| about 15:17 | NB9 s6 | Predict: as training goes on, what happens to the error on the 200 quotes and to the error on true prices? | The first falls towards zero; the second falls, then rises |
| 15:23 | NB9 s7 (plan F.2, H 8) | Predict, then ask the network for calls with `S` = 160, 180, 200 (`K` 100, `T` 1, `sigma` 0.20); compare with the formula and with the bound `S - K * np.exp(-r * T)`. Then a volatility of 0.70 and an expiry of 4 years | Prototype: 65.69, 83.24, 83.46 against 64.91, 84.88, 104.88; the last is below the arithmetic floor of 104.88 |
| about 15:49 | NB9 s10 | Two questions answered aloud (plan F.4 item 6) | |
| 15:53 | AI session 5 | The capstone | Section 6.10 |

Longest stretches with nothing typed: 09:15 to 09:46 (31 minutes, two predictions inside);
11:29 to 11:52 (23, two predictions); 13:52 to 14:13 (21, one prediction); 15:31 to 15:53 (22,
with the two questions answered aloud at the end).

## 5. If the day runs late, cut in this order

"Cut" means the instructor says the point in a sentence and the room does not run the cells; the
cells stay in Part A for afterwards. Nothing below is needed by the lab, by notebook 9 or by any
AI capstone card, and each leaves every later Part A cell runnable (builders: test this by
executing Part A with the named cells skipped).

| Order | Cut | Minutes | Why it is safe |
|---|---|---|---|
| 1 | NB6 s5, "The trap: using the spot" (the last cell of the section and its "What happened") | 2 | Defines only `naive_*` and `forward_*`, which nothing later reads. Say the lesson aloud |
| 2 | NB3 s9, the vega number | 2 | NB6 s7 computes its own vega |
| 3 | NB6 s6, the comparison with the vendor's implied volatility (one cell) and the hands-on reading of the smile | 4 | The chart and the table of levels stay |
| 4 | NB3 s8 hands-on (delta by bumping) | 3 | The bump for the standard call has just been walked through |
| 5 | The lab's exercise 4 (parity) | 7 | Plan B.5. Exercises 1 and 2 are the outcome |
| 6 | The 14:19 pointers | 2 | Said again in the course close |

Never cut: notebook 1 exercise 1; notebook 2 (it is what justifies the risk-free drift);
notebook 5 section 5 (the lab needs the standard error); notebook 6 section 2, including "Prices
that have no implied volatility" (capstone card 2 and notebook 9 section 7 use the lower bound);
notebook 9 section 7; the capstone. Lunch and breaks are not shortened.

**Time in hand.** 10:23: start notebook 3 sections 1 and 2. 12:25: lab exercise 3. 14:56:
notebook 9 section 5 if not reached, otherwise nothing. 16:35: a second pair reports on its card.

## 6. Notebook outlines

### 6.0 Rules for every notebook

- Structure, in this order: title cell (introduction, the box "> **In class today: N minutes**"
  with a table of clock time, minutes, what and how, taken from section 3 above, a sentence on
  Part B's length, and "**By the end of Part A you will be able to:**" with objectives for Part A
  only); `## Before you start`; `# Part A: In class`; sections `## 1.` to `## n.`;
  `## Your turn (in class)`; `## Recap` (Part A only); `# Part B: Going further (after class)`
  with the standard opening paragraph ("In class, stop here and open ... The rest of this notebook
  is for afterwards ... run Part A first"); sections `## G1.` to `## Gn.`;
  `## Your turn (after class)`; `## Next`. Heading wording exactly "Part A: In class" and
  "Part B: Going further (after class)". Model: `/home/user/FM_yield_curve/2_classes_and_objects.ipynb`.
- A move is a move. Keep prose, code and exercises as they are. Change only numbering, pointers,
  "week" wording, the sentences that lead into or out of a moved passage, and the restatements
  listed for the notebook. Where a markdown cell holds the end of one passage and the heading of
  the next, split the cell at the heading.
- Part A must not speak of Part B, of notebook 4 or of notebook 2's tree as something already
  seen. Forward pointers ("Part B, G2, shows ...") are fine.
- Exercises are numbered consecutively, in-class first. Collapsed solutions stay with their
  exercises.
- Words: "week N" becomes "Day N"; "the week's standard example" becomes "the day's standard
  example"; "this week" becomes "today"; "Time: about N minutes" goes (the box replaces it).
- Pointers inside this repository use the new labels in the map of section 8. Pointers to other
  days name the day and the idea, with no notebook or section number, except Day 3, where the new
  notebook name may be given: `1_rates_discount_factors_and_forwards` (continuous compounding,
  discount factors, zero and forward rates), `2_classes_and_objects`,
  `3_inheritance_bills_and_bonds` (`brentq` for a bond's yield), `4_the_zero_curve_class`
  (`ZeroCurve`), `5_bootstrapping_a_zero_curve`, `6_duration_and_dv01`; `pytest` is taught in
  Day 3's AI session. Day 1 is "Day 1" (the pre-work app is not cited by module).
- Tests: execute the whole notebook in place; execute a copy truncated at the Part B heading from
  a fresh kernel; execute every collapsed solution (in-class ones after Part A, after-class ones
  after the whole notebook); execute Part A with each cut of section 5 skipped; check that every
  number in the prose is in an output.

### 6.1 Notebook 1, `1_payoffs_and_parity.ipynb` (in class 51 minutes; 09:15 to 10:06)

Box rows: 09:15, 8, sections 1 and 2, lecture; 09:23, 23, sections 3 to 5, worked through
together; 09:46, 4, hands-on at the end of section 5; 09:50, 8, section 6, worked through
together and lecture; 09:58, 8, exercise 1, hands-on.

| Part A | Source at HEAD | Notes |
|---|---|---|
| 1. A fund that wants insurance | s1, cells 3 to 7 | |
| 2. Vocabulary | s2, cell 8 | Add three sentences at the end naming **moneyness** (in, at, out of the money), **intrinsic value** (what exercising now would pay: `max(S0 - K, 0)` for a call, `max(K - S0, 0)` for a put) and **time value** (price less intrinsic value), with a pointer to Part B, G1. Notebook 3 Part A uses the three terms |
| 3. Payoff at expiry | s3, cells 9 to 23 | "The week's standard example" heading becomes "The day's standard example" |
| 4. Profit is payoff less premium | s4, cells 24 to 40 | Cell 40's last sentence points to "exercise 2" (old exercise 1) |
| 5. A protective put | s6, cells 48 to 51 and cell 52 up to "### Covered call" | Retitle. Keep the "Combining positions" paragraph as the section's opening. Then the new hands-on step "Hands-on: plot the protective put (4 minutes)" (section 4 above) |
| 6. Put-call parity | s7, cells 61 to 68, cell 69's first paragraph, cell 71 from "### When parity fails", cells 72 to 75 | Cell 75's "Notebook 6 tests parity on real option quotes" stands |
| Your turn (in class): Exercise 1 | new | Section 4 above. Self-contained apart from `S0`, `r`, `T`, `S_T`. Collapsed solution with the numbers given there |
| Recap | cell 92 | Bullets 1 to 3, 6 and 7 stay; in bullet 5 keep the protective put; the bullets on moneyness and on the covered call go to the end of Part B as "What Part B added" or are folded into G1 and G2, as Day 3 did |

| Part B | Source at HEAD | Notes |
|---|---|---|
| G1. Moneyness, intrinsic value and time value | s5, cells 41 to 47 | Defines `moneyness`, `strikes` |
| G2. A covered call, both strategies on one chart, and back to the fund | cell 52 from "### Covered call", cells 53 to 60 | "Section 7 turns that observation into an equation" becomes "section 6 turned" |
| G3. Parity when the interest rate rises | cell 69 from "**Predict the output**", cell 70, cell 71 up to "### When parity fails" | |
| Your turn (after class): Exercises 2 to 6 | old exercises 1, 2, 3, 4, 5 | Exercise 3 (old 2) uses `moneyness` from G1: say so. Old exercise 5's "section 7" becomes "section 6" |
| Next | cell 93 | "In class: notebook 2" |

Restatements needed: none. Part A reads `S0, K, T, r, sigma, S_T, call_payoff, put_payoff,
call_premium, put_premium, share_profit, put_90_premium, protective_put_profit,
present_value_of_strike, put_from_call`, all defined in Part A. G2 reads `share_profit` and
`protective_put_profit` from Part A. The hands-on solution reassigns nothing.

### 6.2 Notebook 2, `2_binomial_model.ipynb` (in class 17 minutes; 10:06 to 10:23)

Box rows: 10:06, 13, sections 1 and 2, lecture with the cells run together; 10:19, 4, hands-on at
the end of section 2. Say in the box that from Part B on this is the day's designated extension
notebook (about 85 minutes).

| Part A | Source at HEAD | Notes |
|---|---|---|
| Before you start | cells 1 to 5 | Cell 1: "You will write the important parts of it yourself in sections 4 and 5" becomes "in Part B". Cell 5 "By section 7 the tree will reproduce both" becomes "In Part B (G6)" |
| 1. One step, no interest | s1, cells 6 to 12 | |
| 2. One step with interest | s2, cells 13 to 20 and cell 21 up to "### A put, both ways" | Cell 15 "from section 4 on `u`, `d` and `p` will come from the volatility" becomes "in Part B, from G3 on". Then "Hands-on: price the put with `p` (4 minutes)" (section 4 above) |
| Your turn (in class) | new, two lines | "The hands-on step is at the end of section 2. If you are ahead, do exercise 1 under Your turn (after class): it needs only Part A" |
| Recap | cell 99, bullets 1 and 2 | The other bullets go to Part B |

| Part B | Source at HEAD |
|---|---|
| G1. A put, both ways | cell 21 from "### A put, both ways", cells 22 to 24 |
| G2. Two steps by hand | s3, cells 25 to 31 |
| G3. Choosing u and d from volatility | s4, cells 32 to 39 |
| G4. The tree in code | s5, cells 40 to 51 |
| G5. A faster version | s6, cells 52 to 57 |
| G6. Convergence to Black-Scholes | s7, cells 58 to 68 |
| G7. American options: the payoff of having a tree | s8, cells 69 to 80 |
| Using AI on this | two lines pointing to `ai_session/AI_5_capstone_and_responsible_use.ipynb` (card 1) |
| Your turn (after class): Exercises 1 to 5 | unchanged numbers |
| Next | "In class: notebook 3" |

Old section 9 "Using AI well" (cells 81 to 83) moves whole to the AI session file (section 6.10).
The recap bullet on using an assistant moves with it. Restatements needed: none (G1 redefines
`put_up` and `put_down` itself; the hands-on solution uses `my_put_price`).

### 6.3 Notebook 3, `3_black_scholes.ipynb` (in class 44 minutes; 10:45 to 11:29)

Box rows: 10:45, 16, sections 1 to 4; 11:01, 6, exercise 1; 11:07, 14, sections 5 to 7; 11:21, 8,
sections 8 to 10 with the hands-on step in section 8. Section numbers do not change.

| Part A | Source at HEAD | Notes |
|---|---|---|
| Before you start | cells 1 to 4 | "Notebook 2 of this week: ... the tree that converges ..., and the American put" becomes: notebook 2 Part A (the copying portfolio, its delta, `p`); the tree is in notebook 2 Part B and is used here as a function only |
| 1. The formula you already have | cells 5 to 9 | Cell 9: "the value the tree in notebook 2 was converging to" becomes a forward pointer to notebook 2 Part B |
| 2. The assumptions | cell 10 | |
| 3. The normal distribution in ten minutes | cells 11 to 19 | Whole. It is also where `np.random.default_rng` is first used today |
| 4. The formula, once, readably | cells 20 to 23, cell 24 less its last sentence, cell 26 from "Now the put", cells 27 and 28 | Cell 24: "notebook 4 explains where it comes from" stays as a pointer to an after-class notebook |
| 5. Reading `black_scholes.py` | cells 29 to 32, cell 33 with point 3 shortened to two sentences that point to G2, cell 35 from "### One function for calls and puts", cells 36 to 39 | |
| 6. Price against the share price | cells 40 to 47 | Cell 44: "(notebook 2, section 4)" becomes "(notebook 2, Part B, G3)" |
| 7. Three checks | cells 48 to 54 | Cell 54: "as you saw in notebook 2" becomes "as notebook 2 Part B shows" |
| 8. Delta | cells 55 to 58, cell 60's last sentence, cells 61 and 62; the new hands-on step after cell 58 | Cell 58 may mention the tree's delta only as a pointer to G3 |
| 9. Vega | cells 63, 64 and cell 65's first paragraph, plus cell 71's last paragraph ("Delta and vega are two of the Greeks ...") | |
| 10. Where does sigma come from? | cell 72 | "the yield curve you built in week 3" becomes Day 3; "Notebook 4 estimates it from past prices" becomes "(after class)" |
| Your turn (in class): Exercise 1 | old exercise 1, cells 73 to 75 | Done at 11:01, after section 4 |
| Recap | cell 88 | Unchanged apart from wording; "Next" splits into its own cell at the end |

| Part B | Source at HEAD |
|---|---|
| G1. d2 from the sentence | cell 24's last sentence, cell 25, cell 26's first paragraph |
| G2. Input checks that raise `ValueError` | cell 33 from "**3. Input checks**", cell 34, cell 35 up to "### One function" |
| G3. The tree's delta | cell 59, cell 60's first paragraph |
| G4. More on vega: the bump check, across strikes, and the chart | cell 65's last paragraph, cells 66 to 70, cell 71's first paragraph |
| Your turn (after class): Exercises 2 to 5 | old 2 to 5. Exercise 2: "notebook 1, section 5" becomes "notebook 1, Part B, G1" |
| Next | "In class: notebook 5. Notebook 4 is after class" |

Restatements needed: G4's cell 66 sets `h = 0.0001`; it now runs after everything in Part A, which
is harmless, but the hands-on step in section 8 must not depend on `h` (it writes 0.01 itself).
Cell 70 reads `share_prices` (section 6, Part A). `binomial_tree` stays in the import cell for G3.

### 6.4 Notebook 4, `4_simulating_share_prices.ipynb` (in class 0; after class about 80 minutes)

No reordering and no Part A or Part B headings. Add to the title cell the box
"> **After class: extension notebook.** Nothing today depends on it. Notebook 5 restates the one
line it needs (section 2)", and reword the introduction, "Before you start" and "Next" for a
taught day. Section and exercise numbers unchanged. Pointers to notebooks 1, 2, 3, 5 and 6 use the
new labels.

### 6.5 Notebook 5, `5_monte_carlo_pricing.ipynb` (in class 26 minutes; 11:29 to 11:55)

Box rows: 11:29, 10, sections 1 and 2, lecture; 11:39, 13, sections 3 to 5, worked through
together; 11:52, 3, hands-on at the end of section 5. Then the lab.

| Part A | Source at HEAD | Notes |
|---|---|---|
| Title, Before you start | cells 0 to 3 | "In notebook 4 you simulated share prices" must go: notebook 4 is not taught. The fifth objective (the Asian option) moves to Part B. "Before you start" lists notebook 4 as optional background only. The import cell is unchanged |
| 1. The recipe and the catch | cell 4 | "Notebook 4 already did steps 1 and 2" becomes a sentence that stands alone |
| 2. Real-world drift against risk-neutral drift | cells 5 to 9 | **Add before the experiment**, under "### The model in one line": `S_T = S0 * exp((mu - sigma**2 / 2) * T + sigma * sqrt(T) * Z)` with `Z` a standard normal draw (notebook 3, section 3), `mu` the growth rate of the expected share price and `sigma` the volatility; one sentence that `simulate_terminal_prices` in `monte_carlo.py` is this line; a pointer to notebook 4 (after class) for where it comes from, including the `- sigma**2 / 2`. Cell 9 "The reason is the argument of notebook 2" becomes "notebook 2, section 2" |
| 3. Pricing in four steps | cells 10 to 17, cell 18 up to "### Why one step was enough" | Cell 12 "the exact step of notebook 4" becomes "the model line of section 2"; cell 10 and 14 pointers to notebook 4 become "(notebook 4, after class)" or go |
| 4. Run it again | cells 21 to 23 | "Notebook 4 section 3 showed that a generator moves on" becomes a plain statement |
| 5. The standard error | cells 24 to 30, cell 31's first two paragraphs; then "Hands-on: your own seed (3 minutes)" | Cell 28 "notebook 3 section 3" stands |
| Your turn (in class) | two lines | "The hands-on step is at the end of section 5. The lab follows" |
| Recap | cell 83 | Bullets 1 to 3, 5, 6 stay; "one exact step is enough", the square-root law, the Asian option and "which method when" go to Part B |

| Part B | Source at HEAD |
|---|---|
| G1. One step or many, and the 20 paths of notebook 4 | cell 18 from "### Why one step was enough", cells 19, 20; cell 31 from "### Back to the three step counts", cells 32 to 35 |
| G2. Convergence | s6, cells 36 to 40 |
| G3. The module versions, the put and parity | s7, cells 41 to 47 |
| G4. An option the formula cannot price: an Asian call | s8, cells 48 to 62 |
| G5. An Euler step against the exact step | s9, cells 63 to 65 |
| G6. What Monte Carlo is bad at | s10, cell 66 |
| Your turn (after class): Exercises 1 to 5 | unchanged numbers; say that exercises 1 and 2 overlap the lab |
| Next | "In class: the lab, then notebook 6 after lunch" |

Restatements needed: G1's cell 19 sets `n_paths = 100_000` and makes new `rng`, `times`, `paths`,
`final_prices`, `discounted`; G2's loop and G3's cells set their own `n_paths` and `rng`, so the
new order is expected to run, but **G3's cell 42 asserts on `mc_price`, `standard_error` and
`payoffs` from Part A sections 3 and 5**. Nothing between may reassign them: check G1 and G2, and
write the hands-on step with the `my_` names so that a participant's cell cannot break cell 42.
Run the whole notebook and compare every G-section output with `HEAD`: all must be identical.

### 6.6 Notebook 6, `6_implied_volatility.ipynb` (in class 49 minutes; 13:30 to 14:19)

Box rows: 13:30, 16, sections 1 and 2; 13:46, 6, exercise 1; 13:52, 21, sections 3 to 6; 14:13, 3,
hands-on at the end of section 6; 14:16, 3, section 7, lecture.

| Part A | Source at HEAD | Notes |
|---|---|---|
| Before you start | cells 1 to 4 | "`brentq`, which you used to find a bond's yield" is Day 3 (`3_inheritance_bills_and_bonds`). "Notebook 4 estimated it from past prices" in the title cell becomes "(after class)" |
| 1. Turning the formula around | cells 5 to 9 | |
| 2. `brentq` again | cells 10 to 24 | Whole, including "Prices that have no implied volatility" |
| 3. A real option chain | cells 25 to 28 | Cell 28 "(notebook 4)" for 252 days becomes Day 2's idea or "(notebook 4, after class)" |
| 4. Cleaning with the module function | new opening of about 120 words, then cells 42 and 43 | The opening names the three filters and the reason for each in one sentence apiece (rows that cannot be told apart; options within 7 days of expiry; a bid below 0.5 or a spread too wide to trust: take the exact rules from `clean_option_chain`), says the mid price is used and not the last trade, and points to G1 where each filter is applied and counted by hand. Cell 42: remove the line `assert len(clean) == len(step_c)` (it moves to G1); keep `assert len(clean) == 14900`. Cell 43: reword "the same 14,900 rows as our three steps" to "14,900 rows: 24,858, then 18,110, then 15,684, then 14,900 (G1 does this one filter at a time)" |
| 5. The index pays dividends: get the forward from parity | cells 44 to 58 | Whole |
| 6. The smile for one expiry | cells 59 to 69; then "Hands-on: read the smile at 85% of the forward (3 minutes)" | |
| 7. What the smile says | old s8, cells 79 to 81 | "(Optional section 7 shows ...)" becomes "(Part B, G2, shows ...)"; "notebook 4, section 9" becomes "notebook 4 (after class)"; "Exercise 5" keeps its number |
| Your turn (in class): Exercise 1 | old exercise 2, cells 85 to 87 | Done at 13:46, after section 2 |
| Recap | cell 97 | Part A bullets; the four-expiries bullet, if any, goes to Part B |

| Part B | Source at HEAD |
|---|---|
| G1. Cleaning, one filter at a time | cells 29 to 41, then a new two-line cell `assert len(step_c) == len(clean)` with one sentence |
| G2. Four expiries | old s7, cells 70 to 78 |
| Your turn (after class): Exercises 2 to 5 | old 1, 3, 4, 5 become 2, 3, 4, 5. Exercises 4 and 5 read `is_duplicated` and `key` from G1: say so. Old exercise 1's "In notebook 4 you measured" becomes "notebook 4 (after class) measures" |
| Next | "In class: notebook 9, machine learning. Notebooks 7 and 8 are after class" |

Restatements needed: Part A must not read `step_a`, `step_b`, `step_c`, `key` or `is_duplicated`
(check with the truncated run). G1 reads `chain` (Part A, section 3) and makes `step_c`; G2 reads
`clean`, `expiry`, `spot`, `forward`, `discount_factor`, `rate_march`, `smile` from Part A.

### 6.7 Notebook 7, `7_discounting_with_a_curve.ipynb` (in class 0; after class about 45 minutes)

No reordering and no Part A or Part B headings. Box: "> **After class: extension notebook.** It
discounts today's options with the zero curve of Day 3". Every "week 3" becomes "Day 3", in prose
and in the printed messages that come from `discounting.py` if the notebook quotes them (the
module text itself is the assembler's). Day 3 pointers use the new names: old "notebooks 1 and 2"
is `1_rates_discount_factors_and_forwards`; old "notebook 5" (the `ZeroCurve` class) is
`4_the_zero_curve_class`; old "notebook 6" (the bootstrap) is `5_bootstrapping_a_zero_curve`.
Check the install command and package name against `/home/user/FM_yield_curve/pyproject.toml` and
its README section "Using these classes from another repository"; report any mismatch, do not
guess. Outputs that print "Week 3 curve package ..." come from the module: report them to the
assembler.

### 6.8 Notebook 8, `8_extensions_optional.ipynb` (in class 0; after class up to 2 hours)

No reordering. Box: "> **After class: extension notebook.**" Words and pointers only. Section 4
(the barrier option) is the source of capstone card 3: do not change its numbers.

### 6.9 Notebook 9 (new), `9_machine_learning_prices_an_option.ipynb` (in class 71 minutes; 14:21 to 14:56 and 15:15 to 15:51)

Built to plan section F from the prototype in
`/tmp/claude-0/s/423323922360/scratchpad/work/delivery_plan/ml/`. Same structure as 6.0.

| Part A | Minutes | Type | Content (plan F.2 unless noted) |
|---|---|---|---|
| 1. What machine learning is | 5 | L | |
| 2. Make the examples | 8 | W 6, H 2 | Ends with "Hands-on: check one example yourself (2 minutes)" |
| 3. A straight line first | 7 | W | Opens with a "Predict" prompt |
| 4. A small neural network | 9 | W | |
| 5. Train against test | 6 | W 3, H 3 | The standard option by network and formula, then "Hands-on: price your own option (3 minutes)" |
| 6. Overfitting | 8 | W | "Predict" first |
| 7. Outside the training range | 8 | H | "Hands-on: ask it about a share at 200 (8 minutes)" |
| 8. Has it learned finance? | 6 | W | |
| 9. What this means for trusting a model | 4 | L | |
| 10. From this network to a language model | 10 | L | Plan F.4, ending with its two questions |

Part B: G1 `relu` against `tanh`; G2 a network that takes `S / K`; G3 how many examples are
enough; G4 early stopping and the `alpha` penalty. Your turn (after class): exercises 1 to 3 of
plan F.2. Your turn (in class): two lines naming the three hands-on steps. Next: the AI session.

Budget rule: time Part A with the pace of section 1 (0.8 a code cell and so on; lecture sections
at 250 words a minute) and keep sections 1 to 5 within 35 minutes and 6 to 10 within 36. If a
section is over, move cells to Part B; do not trim the hands-on steps. Report the count.

It may depend only on Part A of notebooks 1, 3, 5 and 6 and on earlier days by idea: the
`(price, delta)` tuple, parity and the lower bound `S - K * exp(-r * T)` (notebook 1 section 6,
notebook 6 section 2), "a call is worth less at a higher strike" (notebook 3 section 7),
`np.random.default_rng` (notebook 3 section 3, notebook 5 section 3), fitting a line (Day 4),
in-sample against out-of-sample (Day 5). Every number in the prose is computed in the run and
restated in a "What happened" cell; pin nothing in prose that the run does not print.

### 6.10 AI session 5, `ai_session/AI_5_capstone_and_responsible_use.ipynb` (in class 44 minutes; 15:51 to 16:35)

Built to plan E.8, E.1 to E.3 and E.9, in the shape of
`/home/user/FM_yield_curve/ai_session/AI_2_tests_first_and_context.ipynb`.

| Minutes | Type | Content |
|---|---|---|
| 0 to 2 | O | Choose a card; open the card and this notebook |
| 2 to 27 | H | Capstone in pairs: specification, tests first, delegate, review with the Day 4 and Day 5 checklists (restated here in full, since those repositories are not open), disclosure |
| 27 to 29 | H | Two pairs say what their agent got wrong, or what their tests caught |
| 29 to 39 | L, discussion | Responsible use: confidentiality, disclosure, accountability, when not to use an assistant |
| 39 to 44 | O | Five rules each; read two to a neighbour |

Content moved in from notebook 2 section 9 (cells 81 to 83), kept as written apart from pointers:
the weak and the specified prompt and "what the six lines say" become the briefing for card 1; the
check cell (cell 82) becomes card 1's acceptance test, still runnable against the stand-in, with
the three checks of plan E.8 (6.0896 within 0.001 at 1,000 steps; equal to the European put when
`r = 0`; 6.4996 with 3 steps) and the old check 3 kept as "the check to reach for when check 1
fails"; "When it fails" becomes the review section. Pointers to notebook 2 sections 5, 6 and 8
become G4, G5 and G7.

Other files: `ai_session/cards/card_1_american_put.md`, `card_2_implied_volatility.md`,
`card_3_up_and_out_call.md` (the task, the known values, where each comes from: notebook 2 Part B
G7; notebook 6 Part A section 2; notebook 8 section 4); `ai_session/RESPONSIBLE_USE.md` (one
page); `.github/copilot-instructions.md` (the four rules of plan E.8). Each card's checks must be
executed against the course's own functions before the card states them. Product statements: only
what plan E.1 records; the rest "your instructor will show you" or "instructor to confirm".

## 7. The lab (private, `/home/user/fm_labs`)

`FM_options_lab01.ipynb` and `FM_options_lab01_sol.ipynb`, retitled "Day 6 Lab 1: Monte Carlo
reproduces Black-Scholes", revised to plan D.3:

- import `black_scholes_call` and `black_scholes_put` from `black_scholes.py`; delete the lab's own
  `black_scholes_call` (it has a different return value from the course function) and the comment
  "Don't worry about understanding this formula";
- every random draw from a generator made with `np.random.default_rng(seed)` and passed in; no
  `np.random.randn`, no `np.random.seed`;
- "Expected: Should be close to $6.04" is wrong. The Black-Scholes price for share 100, strike 105,
  six months, 5%, 25% is **5.9885** (delta 0.4816). State 5.99;
- exercise 1 becomes one task: write `my_mc_call(S0, K, T, r, sigma, n_paths, rng)` returning the
  price and its standard error; `assert` the formula is within 3 standard errors;
- exercise 2: each strike's Monte Carlo price, standard error, Black-Scholes price and whether the
  formula lies within two standard errors;
- exercise 3 (50 repetitions): compare the spread of the 50 prices with one run's standard error;
- exercise 4 (parity) stays; exercises 5 to 7 stay as after-class work.

In class (30 minutes): 3 to hand out and save beside the modules, exercise 1 (11), exercise 2 (9),
exercise 4 (7). Exercise 3 is for fast finishers. It follows notebook 5 Part A sections 3 to 5 and
needs nothing from Part B. The solution is executed in a folder holding the FM_options modules and
its stated numbers must match its outputs. The lab is not copied into the public repository.

## 8. File map and section map

**Files.** No notebook is renamed and none is merged, so the numbering is already consecutive:
1 to 8 keep their names and `9_machine_learning_prices_an_option.ipynb` is new. New folders:
`ai_session/` (with `cards/`) and `.github/`. The README's "Renamed in the six-day refit" section
therefore lists no file renames and gives the section map below.

| Notebook | Old label | New label |
|---|---|---|
| 1 | s1, s2, s3, s4 | 1, 2, 3, 4 |
| 1 | s5 | G1 |
| 1 | s6, opening and "Protective put" | 5 |
| 1 | s6, "Covered call", the chart, "Back to the fund" | G2 |
| 1 | s7 | 6 (the interest-rate comparison is G3) |
| 1 | exercises 1, 2, 3, 4, 5 | 2, 3, 4, 5, 6 (exercise 1 is new, in class) |
| 2 | s1, s2 | 1, 2 ("A put, both ways" is G1) |
| 2 | s3, s4, s5, s6, s7, s8 | G2, G3, G4, G5, G6, G7 |
| 2 | s9 "Using AI well" | `ai_session/AI_5_capstone_and_responsible_use.ipynb` |
| 2 | exercises 1 to 5 | unchanged (after class) |
| 3 | s1 to s10 | unchanged; parts of s4, s5, s8, s9 are G1, G2, G3, G4 |
| 3 | exercises 1 to 5 | unchanged (1 in class, 2 to 5 after class) |
| 4 | all | unchanged (after class) |
| 5 | s1 to s5 | 1 to 5 ("Why one step was enough" and "Back to the three step counts, and to 20 paths" are G1) |
| 5 | s6, s7, s8, s9, s10 | G2, G3, G4, G5, G6 |
| 5 | exercises 1 to 5 | unchanged (after class) |
| 6 | s1, s2, s3 | 1, 2, 3 |
| 6 | s4 | 4 (the module function); the filters by hand are G1 |
| 6 | s5, s6 | 5, 6 |
| 6 | s7 | G2 |
| 6 | s8 | 7 |
| 6 | exercises 1, 2, 3, 4, 5 | 2, 1, 3, 4, 5 |
| 7, 8 | all | unchanged (after class) |

## 9. For the assembler (not in any builder group)

README (run sheet of section 3, contents table with the minutes of section 3, the lab named and
"distributed by the instructor", AI session, the section map); `requirements.txt` gains
`scikit-learn` pinned to the version the notebook 9 builder tested; `tools/check_in_class_path.py`
(notebooks 4, 7 and 8 have no Part B heading and are wholly after class) and
`tools/check_pointers.py` from Day 3; a test that runs notebook 9 and checks its headline numbers
with tolerances; "week" wording in module docstrings, printed messages (`discounting.py` prints
"Week 3 curve package ..."), `data/README.md`, `tests/` and `CONTENT_REVIEW.md` (ruling on
recoverable solution files applies there); `.devcontainer`; the private
`/home/user/fm_labs/instructor/Day6_INSTRUCTOR_NOTES.md` (sections 3, 4 and 5 of this file, what to
lecture, common errors, items to confirm) and `Day6_private_notes.md`; the lab of section 7.

## 10. Addendum, 24 December 2026: after the first independent verification

The verifier timed every slot of the built day on its own cells and found that the day fits: about 25
minutes of real slack (5.4, 1.6, 8.6 and 10.0 by block; range 16 to 35). That is above 20, so **no content
moves to Part B**. Three things change. Where this section differs from sections 3 and 5, this section
wins.

**1. Notebook 9 has 61 minutes, not 71.** It was built inside its budget: about 51 minutes by the pace
formula, about 61 taught properly to a room that has never seen a neural network. The other 10 minutes
were slack that the run sheet did not show. They are now shown as time in hand. No cell changes.

| Time | Min | Type | Content |
|---|---|---|---|
| 14:21 | 30 | ML | NB9 s1 (lecture, 6 with opening the notebook), s2 (5, of which 2 hands-on), s3 (5), s4 (9), s5 (5, of which 3 hands-on) |
| 14:51 | 9 | B | NB9 s5 if it has not been reached; otherwise nothing |
| 15:15 | 31 | ML | NB9 s6 (7), s7 (hands-on, 8), s8 (5), s9 (lecture, 3), s10 (lecture, 8) |
| 15:46 | 44 | AI | AI session 5: section 1 at 15:46, 2 at 15:48, 3 at 16:13, 4 at 16:15, 5 at 16:25 |
| 16:30 | 15 | B | An overrun of the capstone comes out of this |

Rows not listed are unchanged. **Totals (minutes):** O 30; L 45; W 107; H 37; LAB 30; ML 61 (L 17, W 31,
H 13); AI 44; B 36 (7, 5, 9 and 15 by block). Total 390. Block 3: 9 + 33 + 9 + 30 + 9 = 90. Block 4:
31 + 44 + 15 = 90. In class by file: notebook 9, 61; the others as in section 3; the ten files 292.

**2. The 7 minutes at 10:23 belong to block 2.** If block 1 is on time, notebook 3, sections 1 and 2,
start then. Block 2 has the least real slack of the day (1.6 minutes) and ends with the lab.

**3. The cut order is by half-day, replacing the table of section 5.** A cut after lunch cannot help the
lab. Morning: (1) NB3 s9, the vega number (2 minutes); (2) NB3 s8, the hands-on delta (3); (3) the lab's
exercise 4 (7). Afternoon: (1) NB6 s5, the trap (2); (2) NB6 s6, the vendor comparison and the hands-on
reading of the smile (4); (3) the pointers at 14:19 (2). "Never cut" is unchanged.

**Headings.** After-class exercises are marked "(harder)" and no longer "(optional, harder)", as on Day 3.
Notebook 3, section 3 is now "The normal distribution, briefly". Notebook 2's short "Using AI on this" is
now the last sentence of G7.

## 11. Addendum, 24 December 2026: after the second independent verification

The verifier timed the day again and found about 25 minutes of real slack (5.4, 1.6, 8.6 and 10.0 by
block). That is above 20, so **no content moves to Part B, and no time, budget or cut order changes**: section
10 stands as written. The fixes of this round do not touch the timetable. They are the path shown in one stored error
message (notebook 6, section 2), the stored form of some printed output, and the wording of the status table in
`CONTENT_REVIEW.md`. The totals table in the delivery plan (B.6) now points to section 10.
