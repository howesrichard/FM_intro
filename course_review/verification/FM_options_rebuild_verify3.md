# FM_options (week 6) rebuild: independent verification, round 3

Date: 24 December 2026 (UTC). I wrote none of the rebuilt material and edited nothing in
`/home/user/FM_options`. All work was done on a copy of the working tree (without `.git`) at
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_options_r3/`, with my own scripts and
outputs in `/tmp/claude-0/s/423323922360/scratchpad/work/verify/opt_r3/`.

State of the repository: `HEAD` is `ac851bf` (the round 2 checkpoint). The working tree has
uncommitted changes to 12 files (seven notebooks, `monte_carlo.py`, `tests/test_monte_carlo.py`,
`README.md`, `data/README.md`, `CONTENT_REVIEW.md`). `diff -rq` at the end of my work shows the
working tree still equal to my copy. "Before the rebuild" means commit `b1d160f`.

## Verdict

No Blocker. No new Should-fix item. Both Should-fix items of round 2 that the builder could act
on (S1, S2) are fixed and the numbers in the fixes are reproduced by my own code from the raw CSV.
The one remaining Should-fix item is the owner's action carried over from rounds 1 and 2 (the
week 3 tag does not exist). Eleven of the twelve round 2 Minor items are fixed; the twelfth is the
1.96 MB data file, which is by design. I found no regression from the fixes. Four new Minor items
are listed, none of which affects a number or a run.

## What was run

| # | What | Result |
|---|---|---|
| 1 | Fresh venv `work/verify/opt_r3_venv` (Python 3.13.18) from the copy's `requirements.txt` plus `jupyter nbconvert ipykernel pytest` | Installed cleanly: numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, yfinance 1.9.0, pytest 9.2.0, nbconvert 7.18.0, ipykernel 7.4.0. No week 3 package. |
| 2 | `python -m pytest` in that venv | 156 passed, 27 skipped (the curve tests, skipped by design without the week 3 package). |
| 3 | Second venv `opt_r3_venvb`: the same plus `pip install` of a scratch copy of `/home/user/FM_yield_curve` (nothing written into that repository) | fm-yield-curve 1.0.0. `pytest`: 183 passed, 0 skipped. |
| 4 | Run A: all eight notebooks, each alone, fresh kernel, in order, venv without the week 3 package, `MATPLOTLIBRC` unset, all proxy variables pointed at a dead local port, no `--allow-errors` | All exit 0 (6 to 21 seconds each). No stderr output and no warning in any cell. |
| 5 | Run B: the same with the week 3 package installed | All exit 0. |
| 6 | Run N: all eight notebooks inside `unshare -n` (a network namespace with no interface: a socket connection to a public address fails with "Network is unreachable"), kernel over IPC, no proxy variables | All exit 0. This is a socket-level block, stronger than the proxy block of rounds 1 and 2. |
| 7 | Cell-by-cell comparison of stored outputs with runs A, B and N (stdout, results, error name and message, image bytes, execution counts) | Run B: identical in all eight notebooks, images byte for byte. Runs A and N: identical in notebooks 1 to 6 and 8; notebook 7 shows the documented flat-rate outputs (0.952181, 4.9000%, 10.3676 against 10.3974, three "skipped" cells), as its text says. |
| 8 | All 38 collapsed solutions (5 in each of notebooks 1 to 7, 3 in notebook 8) appended and executed on both venvs | All run. Only errors: with the package, the intended `ValueError` of notebook 7 exercise 4; without it, the documented `ImportError` of notebook 7 exercise 3 (exercise 4 then returns `exp(-0.049 * 6)` with no error, as its solution text says). Every number in the solution prose of all eight notebooks compared with the output: all match. |
| 9 | Independent recomputation with my own code, no repository import (`opt_r3/ind1.py`, `ind2.py`, and three inline scripts) | Everything reproduced; list under "Verified as correct". |
| 10 | All 33 stored charts and the 9 charts drawn by solutions rendered to 11 contact sheets and looked at; notebook 7's two-panel chart also at full size | Titles, axis labels with units, legends present. The two clipped axes (notebook 2 convergence, notebook 8 hedging histogram) are stated in the text. The heat map's uneven vertical axis is labelled "not to scale". No misleading scale. |
| 11 | Rules: nbformat validation, metadata, tags, cell ids, key-like strings, em and en dashes, spelling, quotes, YouTube, `%pip`, legacy random calls, stray files, sizes, public names, assessment files, `tools/build_data.py` md5 check | See "Rules". |
| 12 | Reading: notebooks 1, 6 and 7 in full with code and outputs; notebooks 2, 3, 4, 5 and 8 in full for all prose, all outputs and all solution text (code cells of those five were not re-read line by line, apart from every changed cell and the solutions of notebook 4) | Findings below. |

## Round 2 items: are they fixed?

| Round 2 ID | Status now | Evidence |
|---|---|---|
| S1 (Recap of notebook 6: "On the S&P 500 chain the line fits to within half an index point") | Fixed | Now "For the 31 March 2025 expiry of the S&P 500 chain the line fits to within half an index point." My own fit for that expiry: 233 pairs, largest residual 0.367. With the notebook's method 7 of the 42 usable expiries have a residual above 0.5, so the narrower wording is the correct one. |
| S2 (one stale quote passes the cleaning; exercise 4 of notebook 6) | Fixed | The exercise text now announces the outlier; the solution finds it in code and explains it. Reproduced from the raw CSV with my own least-squares fit: the 20 February 2026 expiry, 48 pairs, rate 4.81%, largest residual 25.70; the call at strike 5450 is quoted 897.5 bid, 977.5 ask, volume 0; median spread of that expiry's quotes within 10% of the index 4.0; without that strike 47 pairs, rate 4.53%, largest residual 0.47; highest of the other rates beyond 0.25 years 4.56% (4.5604%); lowest 4.39%; short end 3.52% to 5.58%. All as printed and as written. `data/README.md` caveat (5) and a new owner item in `CONTENT_REVIEW.md` record it. The cleaning itself is unchanged (14,900 rows), so nothing downstream moved. |
| S3 (week 3 tag `v1.0.0` does not exist) | Still open, owner | `git tag` in `/home/user/FM_yield_curve` is empty. See S1 below. New since round 2: notebook 7's install box and the README's "Getting help" now say what a student sees if the tag is missing. |
| M1 (builder's checkout path in two stored tracebacks) | Fixed | The stored tracebacks of notebook 3 cell 38 and notebook 6 cell 23 now read `/workspaces/FM_options/black_scholes.py`, the path a Codespace gives. No `/home/user`, `/tmp` or scratch path anywhere in the tree (searched). See M4 for a side effect outside the repository. |
| M2 (stdout stored as several stream outputs) | Fixed | No code cell in any notebook has more than one stream output. |
| M3 (`.unique()`, `np.isnan`, `~np.isnan`, `histtype="step"` unexplained) | Fixed | One clause each: notebook 6 section 3; notebook 8 sections 2 and 3. |
| M4 ("steps (ii) to (iv)") | Fixed | "steps 2 to 4 of notebook 5, section 3". |
| M5 (unsourced market-practice statements) | Fixed in the four places named | "can still be used as a way of quoting prices" (notebook 6 section 8 and Recap, notebook 8 section 2); "In this course a volatility point means 0.01 of sigma" (notebook 3 section 9). One sentence of the same family remains: M3 below. |
| M6 (`is_duplicated` and `key` missing from the "Your turn" list of notebook 6) | Fixed | Both named, with the section they come from. |
| M7 (`K` unchecked in the two Monte Carlo pricers; weak two-path test) | Fixed | `K = 0`, `-5` and `nan` raise `ValueError("K must be positive, ...")` in both pricers before any draw (I confirmed the generator state is unchanged afterwards). The two-path test now compares price and standard error with values worked out from the two draws by formula, to 1e-12. |
| M8 (`data/README.md`: index close "is not taken at the same moment") | Fixed | "need not have been taken at the same moment". |
| M9 (smile crossings) | Fixed | "and again on the far right, where the line for the shortest expiry turns up". Visible on the chart. |
| M10 (mixed nbformat 4.4 and 4.5) | Fixed | All eight are 4.5, validate, and have unique cell ids. |
| M11 (data file over 1 MB) | Unchanged, by design | 1,963,785 bytes; the only file over 1 MB. |
| M12 ("at the close there is nothing left to price") | Fixed | "if these are closing quotes there is nothing left to price". |

Regressions from the fixes: none found. Specifically checked: the new solution code of notebook 6
exercise 4 runs on both venvs and uses only names that exist after a run from the top
(`is_duplicated`, `usable`, `spot`, `implied_forward`); the methods it uses are taught earlier
(`idxmax` in weeks 1, 2, 4 and 5; `.median()` in week 4; `.drop(label)` in week 5 and explained
again in a comment); the `K` check does not break any notebook call (all eight run) or any test;
the id normalisation changed no source and no output (source diff against `HEAD` is 12 changed
passages, all listed in the table above).

## Problems

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| S1 | Should fix (owner action; carried over from round 1 S5 and round 2 S3) | `7_discounting_with_a_curve.ipynb`, README, `discounting.INSTALL_COMMAND` | Tag `v1.0.0` does not exist on FM_yield_curve, so the install command shown fails today and the devcontainer does not install the package. Every student gets the flat-rate path until the tag exists: section 4's comparison prints zero differences and a re-run replaces the stored curve outputs with flat-rate ones. The notebook and README say so, and the notebook runs clean on both paths (runs A, B, N and all five solutions on both). FM_yield_curve's working tree is still being edited (at least ten files modified when I looked); its `data/zero_curve_2026-12-16.csv` is byte-identical to the copy here now and must stay so. | Owner creates the tag after week 3 is merged, then decides whether `requirements.txt` gets the Git line. Say in the pull request that notebook 7 shows the flat path until then. |
| M1 | Minor | `6_implied_volatility.ipynb` section 4, heading "Filter (c): quotes too small or too wide to trust" | The filter is `bid >= 0.5` and `ask > bid`. It does not test width, and the new exercise 4 solution says in terms that a quote 80 points wide passes it. The Recap already says only "quotes too small to trust". | "Filter (c): quotes too small to trust, or broken". |
| M2 | Minor (template consistency; not new) | `4_simulating_share_prices.ipynb`, the five solutions | The explanation of each answer is written as code comments inside the solution block and there is no prose after it. In the other seven notebooks the explanation is prose after the code. The comments are correct (0.0792 and 0.2007; 253 returns, 23.6% and 25.5%; the variance figures 0.0809, 0.0505, 0.0401 and 0.0404, 0.0404, 0.0405 all match the executed output). | Move the comments below the code block as prose, if the coordinator wants one style. |
| M3 | Minor (unsourced practice statement; same family as round 2 M5) | `8_extensions_optional.ipynb` section 1, "Units": raw units "are not how the numbers are spoken" | Stated as practice with no source. The arithmetic around it is right. Optional notebook. | "are not convenient to read", or leave. |
| M4 | Minor (housekeeping, outside the repository) | `/workspaces/` on the build machine | An empty directory `/workspaces` (created 24 December 00:24) is left over from executing the notebooks at the Codespace path. Nothing in the repository refers to it. Side note: because the path is baked into two stored tracebacks, a re-execution anywhere other than `/workspaces/FM_options` stores a different path in those two cells; error name and message are unaffected. | Remove the directory. Accept the traceback path. |
| M5 | Minor (size rule; carried over) | `data/spx_option_chain_2025-01-29.csv` | 1,963,785 bytes. Planned by the blueprint. | None. |

Things I looked at and decided were not findings: `data/README.md` caveat (5) says "A few quotes
... are still too wide" and names one. From the raw file, 40 quotes in the cleaned, non-merged chain
within 10% of the index have a spread above 40 points. Of the first twelve I printed, eleven are
deep in-the-money calls of the December 2029 expiry, which is not among the 42 expiries that get a
parity fit (the longest of those is 688 days); I did not go through the other 28 one by one. So
"a few" is supported. Whether any quote other than the named one disturbs a fit the notebooks use
was not checked beyond round 2's list of the seven expiries with a residual above 0.5. Array-valued `K` in `monte_carlo_european` now fails in the `K` check with NumPy's
"truth value of an array" message; the function is documented for one strike and did not work
with an array of strikes before either.

## Coverage of CONTENT_REVIEW.md (70 findings)

The round 1 table with the round 2 changes stands. Nothing changed status in this round. Status
table at the end of `CONTENT_REVIEW.md` counted by program: 70 rows, 61 Done, 7 Removed, 2 Owner.

| Group | Resolved | Not applicable now (content removed) | Left for the owner |
|---|---|---|---|
| E1 to E21 (errors) | E1 to E14, E19, E20 | E15, E16, E17, E18 | E21 (the archived spreadsheet) |
| G1 to G17 (gaps) | G1 to G12, G14, G15, G17 | G16 | G13 (lab or assessment for the week) |
| S1 to S6 (sequencing) | all six | | |
| P1 to P13 (polish) | P1 to P11 | P12, P13 | |
| X1 to X13 (cross-cutting) | all thirteen | | |

Evidence I gathered myself this round for the findings a fresh run can test: E8 and E9 (`"Call"`
prices a call, `"c"` raises, `T = 0`, `sigma = 0`, `S = -1` raise: notebook 3 cells 34 to 38 and
my own calls); X1 (all eight notebooks execute from a fresh kernel with stored outputs equal to
fresh outputs, plain `python3` kernelspec, no path in metadata); G12 (the three leftovers of round
2 now explained); the seeded-generator findings (no legacy `np.random.*` call anywhere; every
simulating function requires `rng`); the data findings (three snapshot files, md5 equal to the
blueprint's values, `tools/build_data.py` reports all three OK, `data/README.md` complete, option
chain source "Not recorded ... for the course owner to confirm").

Blueprint file plan and module API: every file in the plan is present and nothing extra;
`archive/` and `.vscode/` are gone; signatures of all 24 public functions match section 3 of the
blueprint (`inspect.signature`). Built beyond the blueprint, all harmless: the `K` check and
`_check_at_least_two_paths` in `monte_carlo.py`, the outlier diagnosis in notebook 6 exercise 4,
caveat (5) in `data/README.md`. Built differently from the blueprint text by instruction of the
coordinator: no Git line in `requirements.txt` (blueprint section 3.6 records this). CROSS_CHECK
items: the README's AI paragraph equals Part 3.1 with N = 2; "Using AI well" is section 9 of
notebook 2 with the four bold labels in order and the closing line; optional marking matches Part
2 and the README table has the two time columns (480 and 705 minutes, equal to the sums of the
rows and to each notebook's "Time:" line).

## Verified as correct

Recomputed with my own code (normal distribution from `erfc`, bisection for implied volatility, a
list-based CRR tree, simulators that follow the stated draw order, a hand-coded least-squares
parity fit on the raw CSV, log-linear interpolation of the curve file, a reflection-principle
formula for the continuous barrier that I derived separately from the one quoted in the notebook)
and compared with stored outputs, prose and the blueprint's section 3.7:

- **Black-Scholes and Greeks**: 10.450584 and 5.573526; d1 0.35, d2 0.15; N(d1) 0.636831, N(d2)
  0.559618; week 1 example 13.346465; fund put 1.561803; the r = 8% row (12.1058, 4.4175); calls
  and puts at strikes 80 to 120; T = 0.25 and 0.01 (4.6150, 0.8229); vega 37.524035 and 9.77 at
  K = 150; reprice at 0.21 (+0.3757); gamma 0.018762; theta -6.414028 and -1.657880; rho
  53.232482 and -41.890461; implied volatilities 0.241117, 0.133776, 0.272813; exercise values
  13.6018 / -0.6074 / 5.2395, "up to 89", 35.18 against 35.12, straddle 0.2737 and 0.7505, the
  hedge losses -0.0094, -0.0093, -1.0086, -0.8444; deep in and out of the money 152.4385 and
  3.3e-11; where vega peaks (97.0) and where gamma peaks (89.6), by calculus.
- **Trees**: p 0.504237; 9.5929 and 4.7158; analyst 15.2197; two-step 24.8771, 3.8372, 13.7417;
  two-step European put 4.2254 and American 4.7158; CRR call, European put and American put for
  1, 2, 3, 4, 5, 10, 50, 100, 500 and 1,000 steps, all equal to the blueprint table; tree deltas
  0.6141, 0.6362, 0.6368; odd step counts above and even below Black-Scholes for every n from 1
  to 200.
- **Simulation and Monte Carlo, seed for seed**: 10.3452 (0.1477); 10.4205 (0.0468); put 5.6122
  (0.0275); the exact probabilities of the drift table (0.4602, 0.5596, 0.6554, 0.7422); Asian
  6.1650 (0.0270), geometric 5.9478 (0.0262), closed form 5.9402, and the closed form's mean and
  variance rederived from the covariance of the monitoring dates; digital 0.5575 and 0.5303
  against 0.5323; barrier rows for 12, 52 and 252 dates (0.1793 / 4.2349 / 6.2721 / 10.5070;
  0.2029 / 3.8187 / 6.7380 / 10.5567; 0.2150 / 3.5680 / 6.9167 / 10.4846); continuous up-and-out
  3.3329; antithetic 10.4673 (0.0331), correlation -0.499. Derived figures in prose checked by
  hand: unhedged writer about -3.7 expected against -3.56 simulated; 3.78 with a year's interest
  is 3.97 against the simulated -3.91; "about 128 million"; "about 40%"; -6.3% and -15.7%.
- **BHP**: 1,264 prices, 25.54%, mean log return 10.7%, standard error 11.4%, 14 days beyond
  three standard deviations, -7.3% and +5.9%. The figures quoted from week 5 (20.92%, 17.01%,
  27.9%) are in week 5's notebook 1 as it stands now.
- **Option chain, from the raw CSV**: 24,858 rows, 12,429 calls and puts, strikes 200 to 12,000,
  56 expiries, one spot value; 6,748 duplicated rows in the five named expiries; 18,110, 15,684,
  14,900; 408 and 2,426; 51, 46 and 42 expiries. For 28 Feb, 31 Mar, 30 Jun, 30 Sep and 31 Dec
  2025: pairs, forward, discount factor, rate, DF x F and largest residual, all equal to the
  notebook and to the blueprint table. The 6040 trap (0.1380 / 0.1257 and 0.1309 / 0.1310).
  Implied volatilities for 31 March at 0.90, 0.95, 1.00 and 1.05 of the forward (0.2012, 0.1614,
  0.1249, 0.1044) and the vendor column beside them. Everything in the new exercise 4 solution
  (see S2 in the table above).
- **Curve**: discount factors and zero rates at eleven maturities equal to the blueprint table to
  the last digit shown; the six-row price table with curve and flat rates (4.6032 / 3.3833,
  8.7672 / 5.0959, 10.3997 / 5.6137, 15.5001 / 7.0724, 19.7915 / 7.7821, 27.3934 / 8.1064 and
  the flat column). Notebook 7's fallback outputs equal the blueprint's fallback values.

Other checks that passed:

- **Prose against outputs**: every number in "What happened", "Does this make sense?" and
  solution text of all eight notebooks compared with the output it refers to. No mismatch.
- **Finance and statistics statements**: N(d2) and N(d1) wording, including the corrected put
  sentence; replication and the risk-neutral probability; the no-arbitrage condition; early
  exercise of calls without dividends and of puts at a zero rate; the half-variance correction;
  the five GBM properties; why pricing uses `r` and why the `mu = 0.10` row is wrong; standard
  error, 95% interval and the 3 standard error test (0.0027); why the standard error of `C - P`
  must come from the path-by-path difference; parity with a forward and a discount factor;
  feeding `S = DF * F`; the Black-Scholes identity between theta, gamma and delta; gamma and vega
  equal for calls and puts; the theta and rho gaps from parity; in-out parity; the antithetic
  factor `sqrt(1 + c)`; the control variate; the flat-forward interpolation statement in
  notebook 7. All correct as written.
- **Pedagogy**: every notebook has objectives, "Before you start" with pointers and a time,
  at least one "Predict the output", "Your turn" with collapsed solutions, Recap and Next.
  Nothing used before it is taught that I could find (checked by search across the built
  notebooks of weeks 1 to 5 for the methods new in the changed cells). Names, notation, the
  standard example and the shared numbers (10.4506, 5.5735, 14,900, 6096.76, 0.99257, 0.1249,
  6.1650, 5.9402) agree across the notebooks, README, tests and data README.
- **Tests**: 108 test functions in five files; by program, every one has an `assert` or
  `pytest.raises`, none asserts a constant. I read the changed tests in full; they are not
  vacuous. The other test files are unchanged since round 2, which read them all.
- **Rules**: no key-like string in any file (pattern search, matches not printed; the only hit
  for the words is "API keys" in the README's AI paragraph); no assessment or task sheet exists
  at `b1d160f`, at `HEAD` or in the working tree, so there are no terms to diff and every
  solution is to practice work; `black_scholes(S, K, T, r, sigma, option_type='call')`, the only
  public name before the rebuild, gives results identical to the `b1d160f` implementation on 324
  parameter sets (maximum difference 0), positionally and by keyword; all eight notebooks validate
  with nbformat, kernelspec `Python 3` / `python3`, no extra metadata, `raises-exception` on
  exactly notebook 1 cell 16, notebook 3 cell 38 and notebook 6 cell 23; no em or en dash in any
  file; no American spelling in prose (pattern search over markdown cells, code comments, modules
  and the Markdown files; the hits are `scipy.optimize`, Matplotlib's `"center"`, `math` and the
  LICENSE file name); no single-quoted string in notebook code; no YouTube link, `%pip` or legacy
  random call; no `__pycache__`, `.pytest_cache`, `.ipynb_checkpoints`, `output/` or `archive/`;
  tree without `.git` is 5.3 MB; largest notebook 905 KB (notebook 4).
- **No network by default**: the only network call in a notebook is `yf.download` inside
  `if USE_LIVE_DATA:` in notebook 4 (flag `False`); `tools/build_data.py --download` is the only
  other. Confirmed by run N with no network interface.
- **Data**: md5 of the three files equals the blueprint's values; the curve file equals week 3's
  current file byte for byte.

## Not checked

- Nothing was run on a GitHub Codespace or on a Python other than 3.13.18.
- `USE_LIVE_DATA = True` and `tools/build_data.py --download` were not run.
- The install command for the week 3 package from GitHub was not run (the tag does not exist).
- The four web sources (ASX contract specifications, Cboe SPX page, the AP market report archive,
  Privault chapter 11) were not fetched again. Round 1 fetched them and the citing text is
  unchanged. The Privault formula's output (3.3329) does agree with my separate derivation.
- The core-only run (optional cells removed) was not repeated. Round 2 did it; since then the only
  change to a core dependency is that exercise 4 of notebook 6 names `is_duplicated` and `key`,
  which are defined in the core section 4.
- Notebook 8's surface table was not rebuilt cell for cell, and the delta-hedging tables were not
  re-simulated independently. Their stored outputs are unchanged since round 1 rebuilt them,
  reproduce byte for byte in a fresh run, and the figures I derived by hand from them agree.
- The code cells of notebooks 2, 3, 4, 5 and 8 were not re-read line by line this round (their
  prose, outputs and solutions were). They are unchanged since round 2 except for the four
  passages listed in the round 2 table.
- Cross-week section pointers were not re-opened one by one; the earlier weeks are still being
  edited by other agents, so section numbers there could move after this check.
- Redistribution terms of the data files and the true source and quote time of the option chain
  cannot be checked from here.
- Reading times are estimates and were not measured.
