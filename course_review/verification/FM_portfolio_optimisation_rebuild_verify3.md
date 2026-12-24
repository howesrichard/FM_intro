# FM_portfolio_optimisation (week 5): independent verification of the rebuild, round 3

Verifier's report. Nothing in `/home/user/FM_portfolio_optimisation` was edited: `git status --short`
shows the same seven modified files before and after, and no `__pycache__`, `.pytest_cache` or
`.ipynb_checkpoints` was left in it. All work was done on a copy of the working tree without `.git` at
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_portfolio_optimisation_r3/`, with a fresh venv at
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/po_r3_venv` built only from the copy's
`requirements.txt` plus `jupyter nbconvert ipykernel pytest`.

Environment: Python 3.13.18, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, seaborn 0.13.2,
ipywidgets 8.1.9, yfinance 1.9.0, pytest 9.2.0, nbconvert 7.18.0, nbformat 5.11.1.

State of the repository when checked: `HEAD` is `c68c070` (the rebuild checkpoint); the pre-rebuild state
is `HEAD~1` (`e8775e3`). The working tree differs from `HEAD` in seven files, 30 insertions and 26
deletions: these are the fixes made after round 2. "Against HEAD" comparisons for public names and
assessment files were made against both `HEAD` and `HEAD~1`.

## Verdict

**No Blocker. Safe to commit.** Every Should-fix and Minor item of round 2 that lies inside the
repository is fixed, and the fixes introduced no failing cell, wrong number or wrong statement that I
could find. All four notebooks re-executed here are byte-identical to the stored files. One Should-fix
item remains, and it is a course-level one that the binding documents do not yet cover: the week still
describes itself as a week done in several sittings, while the owner's latest request says the course
runs over six consecutive eight-hour days. Eight Minor items are listed.

## 1. Round 2 items: are they really fixed?

| Round 2 ID | Status now | Evidence |
|---|---|---|
| S1 (notebook 1 halts with `USE_LIVE_DATA = True`) | **Fixed** | Cells 91 and 95 now guard the snapshot comparisons with `if USE_LIVE_DATA:` and print one line; the asserts have messages. Cell 10 and the README say what is skipped. Executed on a second copy with the flag set to `True` and the network on: the download worked, nbconvert exit 0 with no `--allow-errors`, the only error output is the deliberate `raises-exception` cell 58, and cells 91 and 95 print "Live data: ... skipped". The claim in cell 10 that the standard opening cell "goes back to the snapshot" is true (`pt.load_prices()`). |
| M1 (True/False counting, `.all()`, `list.index` unexplained) | Fixed | nb3 cell 29 (`.all()`), nb3 cell 38 comment (`.sum()` of True/False), nb4 cell 56 (`tickers.index`, `.mean()` of True/False), nb4 cell 71 (`.sum()` on a True/False column). |
| M2 (nb3 close to 1 MB) | Not changed (accepted) | 975,684 bytes; see M2 below. |
| M3 (fragile `round(sharpe, 3) == 0.278` test) | Fixed in the test | `assert abs(sharpe - 0.27848) < 0.0002`. Independent value 0.278487. The prose still quotes 0.278 beside the printed 0.278; see M4 below. |
| M4 (inflation sentence without a source) | Fixed | New row in the nb4 "Outside facts" table: CPI rose 7.8% over the twelve months to the December 2022 quarter, highest since 1990, ABS, released 25 January 2023. Fetched the ABS page at the URL given: title, release date "25/01/2023", "the CPI rose 7.8%" and "is the highest since 1990" all confirmed. |
| M5 (two loose descriptions of rolling charts) | Fixed | "for about two months from April 2022": recomputed, the rolling correlation is below zero on 24 trading days from 8 April to 2 June 2022, lowest -0.010. Gold: "comes close to zero in late 2021 and stays close to it from late 2024 to April 2025": recomputed, maximum 0.010 in late 2021, between -0.050 and +0.026 from 20 November 2024 to 30 April 2025, above zero on 28 days. |
| M6 ("toward") | Fixed | "towards" in the nb2 exercise 5 solution and twice in the `sample_weights` docstring. No "toward" without "s" left in prose. |
| M7 (stdout split in two stream outputs) | Fixed in nb1; still present in nb3 cell 86 | Harmless; a fresh run here reproduced the stored file byte for byte, including the split. See M3 below. |
| M8 (dominated segment hard to find on the first chart) | Fixed | nb2 cell 19 now says the dashed red part is "the short stretch at the bottom of the curve, partly hidden under the dots and the star". Chart viewed: the dashed red segment is visible below the star. |
| S6 of round 1 (blueprint text says 0.722 and 0.279) | Not fixed, outside the repository | `blueprints/FM_portfolio_optimisation.md` line 579 still has 0.722. The notebooks carry 0.721 and 0.278, which are right (0.72147 and 0.27849). |

## 2. Problems found in this round

Severity: **Blocker** = install or notebook failure, wrong finance or maths result or statement, secret,
published assessed solution, changed assessment term, broken public name. Cell numbers are 0-based.

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| S1 | Should fix (course-level; not a defect against the blueprint) | README ("Week 5 of 6", contents table 6.75 h core plus 15 minutes of setup, "best done in two sittings"); nb3 cell 1 ("A good place to stop for the day is the end of section 7") and cell 82 ("End of the first sitting"); nb4 cells 71 and 96 ("the risk module later in the course") | The owner's latest request says the course is six consecutive eight-hour days with some lecture delivery, that FM_intro is done before the course, and that time is to be allocated to using AI well, including agents. `COURSE_DECISIONS.md`, `BLUEPRINT_BRIEF.md` and `CROSS_CHECK.md` say nothing about this format (searched for "day", "consecutive", "8 hour"). As built, this module needs 7 hours of an 8-hour day before any lecture, tells students to stop for the day half way through notebook 3, calls itself a week, and points to a risk module that `COURSE_DECISIONS.md` C17 records as a seventh module with "where it lives is open". The "Using AI well" section (nb3 s12, about 15 minutes, the standard four-part template) does not mention agents. | A course-level decision first: which sections of this module become lecture, which become optional, and where the AI and agents material sits. Then reword "week", "stop for the day", "two sittings" and the risk-module pointer in one pass across all modules. Nothing here stops this commit. |
| M1 | Minor | `README.md` lines 108 to 111 | The round 2 fix left one line of about 170 characters and one short line in a paragraph otherwise wrapped at about 100 characters. Renders correctly. | Re-wrap the paragraph. |
| M2 | Minor | `3_many_assets_and_the_efficient_frontier.ipynb` | 975,684 bytes, 2.4% under the 1 MB limit. One more chart or a larger figure puts it over. Figure sizes vary inside the notebook (6.8 x 4.6 for five charts, 8 x 5 to 9 x 6 for the others). | Accept, or thin the two coloured clouds to buy headroom. |
| M3 | Minor | nb3 cell 86, stored outputs | The stdout of this cell is stored as two consecutive stream outputs. Harmless in Jupyter and VS Code; my fresh run produced the same split. | Nothing needed. |
| M4 | Minor | nb3 cells 58, 59 and the exercise 2 solution ("0.278", "0.28"); nb4 exercise 5 solution ("12.49%") | Two quoted figures sit close to a rounding boundary and depend on the solver: the long-only minimum-variance Sharpe ratio is 0.278487 (0.000013 from 0.2785) and the walk-forward capped return is 12.4946% (0.0004 points from 12.495). They match the code output on this platform. Another SciPy or BLAS build could print 0.279 or 12.50%. The test was made tolerant in this round; the prose was not. | "about 0.28" and "about 12.5%" in the prose, or leave and accept. |
| M5 | Minor | nb3 cell 40 (`rng.uniform(size=(n_portfolios, n_assets))`); nb3 cells 88 and 109 (`.to_string()`) | `rng.uniform` is not used in FM_intro or in the built weeks 2 to 4 (FM_intro notebook 8 has `rng.normal`), and the cell gives it no clause; the surrounding text ("uniform random numbers divided by their sum") makes the intent clear. `.to_string()` was used in weeks 3 and 4. | One clause: "`rng.uniform(size=(m, n))` draws an m by n table of random numbers between 0 and 1". |
| M6 | Minor | nb4 cell 22, right-hand panel | The labels "CSL" and "RIO" are placed to the left of their points, about two volatility points away, so a reader has to look twice to match them (viewed). All twelve labels are readable and none overlaps another. | Smaller left offsets for those two, or leave. |
| M7 | Minor | nb4 cell 78, "Outside facts" table | The new CPI row sits between the United States bond row and the Australian share row, so the table runs RBA, US shares, US bonds, CPI, Australian shares. | Move the CPI row to follow the RBA row. |
| M8 | Minor (outside the repository) | `blueprints/FM_portfolio_optimisation.md` | Still says 0.722 for the 60/40 Sharpe ratio (line 579) where the correct figure is 0.721. For nb2 exercise 5 the blueprint quotes the exact-peak figures (17.66%, 21.28% at 58.63%) and the notebook the grid-point figures (17.69%, 21.32% at 59%); both are right for what they describe. | Correct the blueprint copy if it is kept. |

Nothing else was found. In particular: no failing cell, no warning or stderr in any stored or fresh
output, no legacy `np.random.*` call, no `lambda` in code, no type hints, no single-quoted strings in
code cells, solutions or `.py` files, no em or en dash and no curly quote or non-breaking space in any
file outside `CONTENT_REVIEW.md` (and none there either), no US spelling in prose (only library keywords
such as `color=`, `scipy.optimize.minimize`; "in practice" is the noun), no YouTube link, no "VaR" or
"value at risk" outside `CONTENT_REVIEW.md`, no local path in any notebook metadata, output or file,
plain `python3` kernelspec ("Python 3") in all four with only `kernelspec` and `language_info` in the
metadata, execution counts 1..n, exactly one `raises-exception` cell (nb1 cell 58), no empty cell, all
four validate with `nbformat.validate` (4.5).

### For the coordinator and the owner

- S1 above is the only item that touches the owner's latest request. It needs a decision before any
  rewording.
- Unchanged from earlier rounds: whether `FM_labs` refers to the old notebook's class names;
  redistribution of the Yahoo snapshot (`data/README.md` caveat 4); `CODEOWNERS`.

## 3. What I ran and verified

1. **Install and tests.** Fresh venv from `requirements.txt` alone: install succeeded, so the
   requirements are complete (seaborn for the nb1 heat map, ipywidgets for the optional slider, yfinance
   for the optional download, pytest). `python -m pytest`: 30 passed from the repository root, 30 passed
   from `/tmp` with the repository path as argument, 30 passed from inside `tests/`. Both test files
   read in full: 12 and 18 tests, no vacuous test; each asserts a value, a shape or an exception. The
   one fragile equality of round 2 is now a tolerance.
2. **Execution.** Each notebook executed alone from a fresh kernel, in order, with
   `nbconvert --to notebook --execute` and no `--allow-errors`, with matplotlib's stock settings
   (`MATPLOTLIBRC` emptied, an empty `MPLCONFIGDIR`) and with `HTTPS_PROXY`, `HTTP_PROXY` and
   `ALL_PROXY` pointing at a dead address: all four exit 0. **All four output files are byte-identical
   to the stored notebooks** (`cmp`), so every stored output, including all 18 PNGs, is the real output
   of a fresh run. No network use by default (`USE_LIVE_DATA = False`; yfinance is imported only inside
   `download_asx_prices`). Optional paths: `USE_LIVE_DATA = True` with the network on runs to the end
   (see the round 2 table); `SHOW_SLIDER = True` executes and produces a widget view with no error.
3. **Independent recomputation.** A new script written for this round
   (`work/verify/po_r3_indep.py`, output `po_r3_indep.out`): reads the CSV directly, never imports
   `portfolio_tools`, builds returns, means, covariance and correlation from the definitions with NumPy,
   uses its own SLSQP wrapper with several starting points and `ftol=1e-14`, and closed forms where they
   exist. It agrees with the notebooks to the decimals printed for:
   - nb1: shape and the two gaps on 2025-10-24; the full inputs table (mu, vol, mean log, growth, CAGR,
     standard error); `mu - mean log` against `vol^2 / 2` for all twelve; `mu > CAGR` for all twelve;
     BHP range 3.3% to 38.6%; covariance 0.02158 and correlation 0.3576; highest and lowest pair;
     average share correlation 0.33; ETF ranges; the one-day and ten-year 50/50 figures; equal weight
     12.34% and 12.24% both routes; exercises 1 to 5.
   - nb2: the five-mix table, the seven-correlation table, grid and exact tangency (1/3, 0.5164 from a
     2 x 2 solve), CBA/BHP 30.74% / 15.47% / 19.73% / 61.47% / 21.60%, realised 20.49%, the three pairs,
     66 of 66 pairs and TCL/VAF 0.188 against 0.208, exercises 1 to 5.
   - nb3: minimum variance (weights, 3.11%, 4.00%, 0.278), maximum Sharpe (weights, 16.96%, 10.06%,
     1.488), own Sharpe ratios, three-asset optima and the 5,000-draw sample, both 20,000-draw clouds
     (same random stream: ranges, largest weight, 0 and 118 counts, best-of-sample weights, running-best
     checkpoints, top five), uniform shortcut 0.33, frontier ends, rows 1 to 4, monotonicity, no sampled
     portfolio above the frontier, the weight pattern along the frontier described in cell 95, line
     points and `np.interp` readings, 3.60% and 4.85% results, 25% and 20% caps, unbounded tangency and
     minimum variance, A, B, C, ten-share and eleven-asset universes, closed-form share tangency 1.018,
     exercise 5 (13.52% at 8.00%), gold by calendar year.
   - nb4: 30 and 45 pair counts and the 4.81% (also 0.048143 from the difference series directly), both
     halves' inputs, -0.10 / 0.94 / 0.77, both half-sample optima, 1.44 and 72%, the out-of-sample
     table, the two single perturbations, the 200-trial tables for both versions (same random stream,
     my solver), 1.343 and 0.898, 98% and 7.20% / 6.20%, the four stale/right combinations,
     minimum-variance halves (0.22), the crash window (-31.2%, -0.5%, +10.3%), the year table, rolling
     extremes and dates, the March 2021 step, VAF high, low and -15.6%, joint down months 5/60, 17/60,
     6/12 and the 2022 monthly table, June quarter, 2022 resource shares and -6.0%, exercises 1 to 5
     including the cap sweep and the walk-forward table.
   - A scripted pass listed every decimal number in every markdown cell that does not appear in a code
     cell, a stored output or an executed solution of the same notebook; the 15 left over are hand
     arithmetic in the prose (for example 0.0036 + 0.0049 + 0.00168), a rounding of a printed figure
     (4.015 as 4.02%, 12.165 as 12.17%), or sourced external figures. No mismatch.
   - Blueprint section 4 reference values: a scripted pass found every number with two or more
     decimals in my outputs or the notebooks except the correlation-matrix entries (read off the heat
     map, which matches), 0.722 and the exact-peak figures in M8.
4. **Finance and statistics statements.** Read every markdown cell of all four notebooks in order.
   Checked in particular: simple returns add across assets and log returns across time; volatility
   drag and the ordering mean log < CAGR < arithmetic mean; standard error of an annualised mean and
   its independence of sampling frequency; the two-asset variance identity and the
   `rho < sigma_low / sigma_high` condition with its derivative; the closed-form minimum-variance weight
   and the symmetric parabola; the cases rho = -1 and +1; term counts 3, 6 and 78; Dirichlet with
   alpha = 1 being uniform on the simplex; capital allocation line slope equals the Sharpe ratio;
   capital market line only when the tangency portfolio is the market portfolio; two-fund separation;
   mean-variance exact under elliptical returns or quadratic utility; adding a constraint cannot improve
   the optimum; tangency exists only when `B / A` exceeds the risk-free rate; `C - 2 B rf + A rf^2`;
   standard error of a difference of correlated means. No error found.
5. **External facts.** Fetched live in this round: the RBA cash rate target page (0.10% from 4 November
   2020; 0.35% on 4 May 2022; eight increases in 2022 to 3.10% on 7 December 2022; 3.60% at the end of
   2025; 4.85% from 4 November 2026 and unchanged on 9 December 2026), the ABS CPI release (7.8%,
   highest since 1990, 25 January 2023), the Callan post (title, 10 January 2023, S&P 500 -18.1%,
   Aggregate -13.0%, 1994 -2.9%), the RePEc listing (DeMiguel, Garlappi and Uppal, RFS 22(5),
   1915-1953) and the Australian Ethical page (ASX 200 Accumulation Index -1.1%). The average cash rate
   target January 2016 to December 2025 was recomputed from the saved F1.1 table: 1.9706% over 120
   months, publication date 01-Dec-2026.
6. **Collapsed solutions.** All 20 extracted by script and executed: each one alone after a full run of
   its notebook (20 runs), and then all five of each notebook in sequence in one kernel (4 runs),
   network blocked. All exit without error and without stderr, and every figure quoted in every
   solution's prose matches its output and my independent numbers.
7. **Charts.** All 18 stored images and the two solution charts viewed. Axes labelled with units,
   legends present and clear of the data, no misleading scale, titles describe the content, labels
   readable. One cosmetic point (M6). The solution charts in my run used this machine's matplotlib
   configuration (a different font); that is my harness, not the repository.
8. **Pedagogy.** Template parts present in all four: objectives, time ("Allow about ..."), "Before you
   start", predict prompts (3, 3, 3, 2), "Your turn" with five collapsed solutions, "Recap", "Next".
   Optional marking follows CROSS_CHECK Part 2 (nb3 section 13, the nb2 slider, nb3 exercise 2(c)); the
   README contents table has Core and With optional columns that add up (6.75 h and 7 h). The README AI
   paragraph is the CROSS_CHECK 3.1 text with N = 3; nb3 section 12 has the four bold labels in order
   and the closing line. Tools first used this week are explained where they appear (`@`, `axis=`,
   broadcasting, `np.outer`, `np.diag`, `plt.scatter`, `plt.annotate`, `np.argmin`, `np.argmax`,
   `np.argsort`, `minimize`, `np.interp`, `np.linalg.solve`, `plt.stackplot`, `plt.errorbar`,
   `plt.boxplot`, `np.corrcoef`, `np.maximum.accumulate`, `.get`, `reindex`, `idxmin`, `strftime`).
   Spot-checked against the reviewed FM_intro and the built weeks 2 to 4 by search: `np.linspace`,
   `np.isclose`, `plt.axhline`, `default_rng`, `ffill`, `ddof`, `np.dot`, `.items()`, `try`/`except`,
   `sorted`, `.prod()`, `continue`, `.all()`, `.drop` all exist earlier. One small gap (M5). Names,
   notation, data and numbers are consistent across the four notebooks and the README (the standard
   opening cell is identical in notebooks 1 to 4; 12.34% / 12.24% / 0.845 and 16.96% / 10.06% / 1.488
   are the same wherever quoted).
9. **Rules.** Pattern search of the tree for key-like strings (provider key prefixes, private-key
   headers, `api_key=`, `token=`, `secret=`, `password=` assignments): no file matched. No assessment
   or task sheet exists at `HEAD~1`, at `HEAD` or in the working tree, so there is no assessed solution
   and no assessment term to change. `LICENSE`, `CONTENT_REVIEW.md`, `data/`, `tools/`,
   `requirements.txt` and `.devcontainer/` are unchanged against `HEAD`. Public names: `HEAD~1` has no
   `.py` file; the old notebook-level `two_asset_portfolio` was extracted from
   `HEAD~1:Lecture Material.ipynb` and called beside the new one with positional and keyword arguments,
   including short weights: identical results, same signature; default grid 101 points in place of 100,
   by design. Against `HEAD` the module differs only in two words of a docstring. All 19 public
   signatures and the constants match blueprint section 3 (`inspect.signature`). Snapshot SHA-256
   equals the staged file's. Largest file 975,684 bytes; tree without `.git` 2.7 MB. No stray file: the
   17 tracked files are exactly the blueprint's file plan, `Lecture Material.ipynb` is deleted, and
   nothing untracked is present.

## 4. Coverage of CONTENT_REVIEW.md

Status from my own reading of the notebooks in this round. The status table inside the file agrees.

| ID | Status | Evidence |
|---|---|---|
| E1 | Resolved | nb3 cell 34: the feasible set is a region; the frontier is its upper-left edge, still a curve. |
| E2 | Resolved | Chart titles say "opportunity set" or "feasible set"; nb2 s3 separates efficient from dominated; the frontier is computed in nb3 s8. |
| E3 | Resolved | nb2 cell 29: three exact statements, the threshold and its derivation; exercise 3 gives 66 of 66. |
| E4 | Resolved | One rate, `pt.RISK_FREE_RATE = 0.02`; `portfolio_sharpe_ratio` has no default; nb3 exercise 2 "What breaks if the risk-free rate is 3.60%?" |
| E5 | Resolved | Pairwise curves drawn as curves (nb3 s3); optima from the optimiser. |
| E6 | Resolved | `np.random.default_rng(42)` passed explicitly; "Best of 20,000 random portfolios (an approximation)". |
| E7, S5 | Resolved | nb3 s11 with VAF and GOLD estimated from data; "Lab 11" gone. |
| E8 | Resolved | The recap of the week lists only what was done; the change in correlation is shown with data in nb4 s7. |
| E9 | Resolved | nb3 s9 "What to call the line". |
| E10 | Resolved | nb4 opening: "foundational and widely used ... notoriously sensitive to its inputs". |
| E11 | Resolved | Inputs estimated in nb1 from the documented snapshot; risk-free rate sourced (1.9706% recomputed). |
| E12 | Resolved | A fresh venv from `requirements.txt` alone ran the tests and all four notebooks. |
| E13 | Resolved | 101-point grid, `int(round(w * 100))`, titles from `rho`. |
| G1 | Resolved | nb1 s3 to s5 and s7. |
| G2 to G13 | Resolved | nb3 s5, s6 (G2); matrix form and closed forms (G3); line computed and drawn (G4); frontier (G5); constraints (G6); nb4 s1 to s6 (G7); two-fund separation and the utility form (G8); assumptions (G9); functions only (G10); one explained sampler (G11); convergence table and step chart (G12); ASX data and RBA rate (G13). |
| S1 to S4 | Resolved | Question first; one module; four self-contained notebooks; the three-asset step in nb3 s3. |
| P1 to P5 | Resolved | Template parts, predict prompts, 20 executed solutions, interpretation after each result, loop then vectorised form, cloud explained. |
| P6 | Resolved | One notation table; nb2 s1 and nb3 s1 say how the typeset and code-style symbols map. |
| P7 to P10 | Resolved | Optional slider (executes); wording rules; rho of -1 and +1; the precise diversification statement. |
| X1, X2, X3, X10, X11 | Not applicable now | The text or code was deleted with the old notebook. |
| X4, X5, X7 | Resolved | README order and AI paragraph; numbered snake_case names; heading structure. |
| X6 | Resolved | Double quotes throughout. |
| X8 | Resolved | Stored outputs are byte-identical to a fresh run under stock matplotlib settings. |
| X9 | Resolved for `.gitignore` and the devcontainer; `CODEOWNERS` left for the owner | As the blueprint says. |

**Blueprint file plan (2.1):** every file is present with the stated content; `Lecture Material.ipynb`
is deleted; no extra file. **Module API (section 3):** built as specified (constants, 19 public
functions, three underscore helpers, SLSQP with `ftol=1e-12` and `maxiter=1000` from equal weights, no
`lambda`, no plotting functions). **Built differently from the blueprint, none changing a number:**
0.278 and 0.721 where the blueprint text has 0.279 and 0.722; grid figures (59%, 17.69%, 21.32%) in nb2
exercise 5 where the blueprint quotes the exact-peak figures; the `SHOW_SLIDER` guard; the extra
subsection "Which input matters more?" in nb4; the standard error of the difference in nb4 s1; the
`USE_LIVE_DATA` guards in nb1 section 9; the CPI row in the nb4 facts table.

## 5. What I did not check

- The Codespaces devcontainer was not built; only this sandbox's Python 3.13 was used. The lower bounds
  in `requirements.txt` (numpy 2.0, pandas 2.2, scipy 1.11, matplotlib 3.8) were not tested.
- Not reopened in this round: the S&P Global article, the Macquarie update, the BHP media release, and
  the ASX and issuer pages behind the security names and industry groups in nb1 and `data/README.md`.
  Round 1 confirmed them and that text has not changed.
- The statement in nb1 that the file has one row "for each ASX trading day" was not checked against an
  exchange calendar.
- How the notebooks render in Jupyter or VS Code (LaTeX in notebook 2, collapsed `<details>` blocks,
  tables) was not viewed; the slider was executed headless and not operated.
- `tools/build_data.py` was read, not run.
- Cross-week pointers (for example "week 4 notebook 6 section 4") were spot-checked by searching the
  earlier repositories for the tools named, not re-walked section by section as round 2 did; the
  pointer text has not changed since round 2.
- Git history and other branches were not examined beyond `HEAD` and `HEAD~1`.
