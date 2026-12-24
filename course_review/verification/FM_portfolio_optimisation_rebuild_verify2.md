# FM_portfolio_optimisation (week 5): independent verification of the rebuild, round 2

Verifier's report. Nothing in `/home/user/FM_portfolio_optimisation` was edited (`git status` is clean
before and after). Work was done on a copy of the tree without `.git` at
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_portfolio_optimisation_r2/`, with a fresh venv at
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/po_r2c_venv` built only from the copy's
`requirements.txt` plus `jupyter nbconvert ipykernel pytest`.

Environment: Python 3.13.18, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, seaborn 0.13.2,
ipywidgets 8.1.9, yfinance 1.9.0, pytest 9.2.0, nbconvert 7.18.0, nbformat 5.11.1.

State of the repository when checked: the rebuild is no longer an uncommitted working tree. It is commit
`c68c070` ("Rebuild the week from the content review blueprint (checkpoint)") on
`claude/sharp-planck-t3qsvl`; the pre-rebuild state is `HEAD~1` (`e8775e3`). Comparisons "against HEAD"
in the task were therefore made against `HEAD~1`.

## Verdict

**No Blocker. Safe to commit.** The one Blocker and all six Should-fix items of round 1 are fixed in the
repository, and the fixes introduced no wrong number or statement that I could find. One new Should-fix
item was found by a check round 1 did not make: notebook 1 stops with a bare `AssertionError` if a
student or lecturer switches on the optional live download. Eight Minor items are listed.

## 1. Round 1 items: are they really fixed?

| Round 1 ID | Status now | Evidence |
|---|---|---|
| B1 (CAGR "lower by half the variance") | **Fixed** | nb1 cell 42: the arithmetic mean "is above the mean log return by about half the variance ... The CAGR sits between the two here". Recap (cell 113): "The mean log return is lower than `mu` by roughly half the variance ... The CAGR is `exp(mean log return) - 1`; for every asset here it is below `mu`." Recomputed: `mu - mean log` against `vol^2 / 2` in points is 3.91/3.90 (BHP), 1.15/1.15 (GOLD), 0.09/0.09 (VAF); `mu - CAGR` is positive for all twelve (smallest 0.04, GOLD). |
| S1 (three notebooks run under the machine matplotlib config) | **Fixed** | All four notebooks re-executed here with matplotlib's stock `matplotlibrc`, network blocked: every PNG and every text output is identical to the stored one (see section 3, check 2). All figure-size lines now read at 100 dpi. |
| S2 (dpi 80 cell and `antialiased=False` in nb3) | **Fixed** | Both are gone. The four cloud charts use `figsize=(6.8, 4.6)` at the default dpi; the images are sharp (viewed). File size 975,419 bytes (see M2). |
| S3 (pair test used one asset's standard error) | **Fixed** | nb4 cells 10 to 12 now compute `sqrt(se_a^2 + se_b^2 - 2 rho se_a se_b)`; output 30 of 45 within one, 45 of 45 within two; BHP/RIO gap 0.97%, standard error of the gap 4.81%. Recomputed independently, and the 4.81% also from the difference series directly (0.048143 both ways). Recap updated to "all 45 pairs". |
| S4 (no status table in `CONTENT_REVIEW.md`) | **Fixed** | Table of 50 rows added above the findings; the findings text below it is unchanged apart from one sentence in the opening paragraph (`git diff HEAD~1 HEAD -- CONTENT_REVIEW.md`: 62 insertions, 1 deletion). |
| S5 (`REWRITE_BLUEPRINT.md` in the repository root) | **Fixed** | Not in the tree and not in `git ls-files`. No `/tmp`, `/home` or `/root` path anywhere in the tree. |
| S6 (blueprint says 60/40 Sharpe 0.722) | **Not fixed, outside the repository** | `blueprints/FM_portfolio_optimisation.md` line 579 still says 0.722. The notebook (nb3 exercise 1) correctly says 0.721 (0.72147). No effect on the commit. |
| M1 | Fixed | nb4 cell 55: "worth something here: it lifted the Sharpe ratio from 0.553 to 0.919. Knowing the future means was worth far more: 1.702." |
| M2 | Fixed | Bridging sentence on notation in nb2 section 1 and nb3 section 1. |
| M3 | Fixed | nb4 two-panel scatter has per-panel offset dictionaries; all 24 labels readable (viewed). |
| M4 | Fixed | `drawstyle="steps-post"`, explained in the markdown above; chart is a staircase (viewed). |
| M5 | Fixed | `tab10` for the ten shares, black for VAF, gold for GOLD (viewed). |
| M6 | Fixed | "Allow about ..." in all four; "**What happened:**" throughout; predict prompts unnumbered throughout; all four notebooks are nbformat 4.5 with cell ids. |
| M7 | Fixed | README: 'each marked "(optional)"'. |
| M8 | Fixed | "From the close on 19 February to the close on 23 March 2020", with a code comment saying the same. |
| M9 | Fixed | "the ten shares in our data fell very fast"; the commodity-prices clause is gone. |
| M10 | Fixed | "they do not always move together". |
| M11 | Fixed | One clause each for `np.array_equal`, `np.abs`, `.drop`, `{:,}` and the dictionary comprehension. |
| M12 | Fixed | `tools/build_data.py` has `main()` and the `__name__` guard; compiles. |
| M13 | Fixed | No single-quoted string in any code cell, solution or `.py` file (the only apostrophes are inside double-quoted text). |

## 2. Problems found in this round

Severity: **Blocker** = install or notebook failure, wrong finance or maths result or statement, secret,
published assessed solution, changed assessment term, broken public name. Cell numbers are 0-based.

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| S1 | Should fix | `1_from_prices_to_inputs.ipynb` cells 91 and 95 (section 9), with `USE_LIVE_DATA = True` in cell 11 | Executed with the flag on (the download itself worked: 2,531 by 12, the same two gaps). The notebook then stops at cell 91, `assert pt.load_prices().equals(prices_raw)`, with a bare `AssertionError` and no message, because live prices are not rounded to 4 decimals and are revised. With errors allowed, cell 95 (`assert np.allclose(mu, mu_by_hand)`) fails as well, since the standard opening cell reloads the snapshot. The prose says "leave the switch at `False`" and the README says live prices "give different numbers", but nothing says the notebook will halt. The blueprint (Q11) keeps the switch so that "a lecturer can show current data". Round 1 ran the download function but not the notebook with the flag on. | Guard the two comparison cells with `if not USE_LIVE_DATA:` and print one line otherwise ("live data: the comparison with the snapshot is skipped"), or give the asserts messages that say why; add a clause to cell 10 ("the checks in section 9 compare with the snapshot"). |
| M1 | Minor | nb3 cells 30, 38, 59; nb4 cells 57, 72 and the exercise 2 solution | Small tools used with no line of explanation and not taught earlier as far as a search of FM_intro and the built weeks 2 to 4 shows: counting or averaging True/False values (`(... > 0.9).sum()`, `(... > 0.2499).mean()`, `both_fell.sum()`), `(...).all()` on an array (week 2 used it only inside asserts), and the list method `tickers.index("GOLD")`. | One clause each ("`True` counts as 1, so `.sum()` counts them and `.mean()` gives the share"; "`.index(x)` gives the position of `x` in a list"). |
| M2 | Minor | `3_many_assets_and_the_efficient_frontier.ipynb` | 975,419 bytes: 2.5% under the 1 MB limit, so one more chart or a larger figure puts it over. A side effect of the size fix is that figure sizes vary inside the notebook (6.8 x 4.6 for five charts, 8 x 5 to 9 x 6 for the others). | Accept; or thin the two coloured clouds (plot every second point) to buy headroom. |
| M3 | Minor | `tests/test_reference_values.py::test_min_variance_long_only` (`round(sharpe, 3) == 0.278`), and the same figure in nb3 prose | The value is 0.27848, 0.000016 from the rounding boundary 0.2785. The module's solve (ftol 1e-12) gives 0.2784839 and a tighter multi-start solve gives 0.2784870, a solver variation of 0.000003. Unlike a Sharpe ratio at a maximum-Sharpe optimum, this one moves in first order with the weights. Another SciPy or BLAS build could plausibly round it to 0.279 and fail the test. All other pinned values have at least ten times that margin. | `assert abs(sharpe - 0.2785) < 0.001` in the test; prose "about 0.28" where it is not printed from code. |
| M4 | Minor | nb4 cell 78; nb3 cell 98 | Context stated without a source and not in the blueprint's facts table: "Inflation rose sharply in 2021 and 2022" (introduced with "The usual account of the cause is this") and "A common reading is that in those years the main worry in markets was economic growth". Both are hedged and uncontroversial; the RBA rate rises beside them are sourced. nb3: "In practice investors borrow at more than the rate at which they lend, and many cannot borrow at all" is a general statement, fine as it stands. | Add a source for the inflation sentence (ABS CPI or an RBA Statement on Monetary Policy), or leave as hedged. |
| M5 | Minor | nb4 cell 69; nb4 exercise 4 solution | Two loose descriptions of the rolling charts. (a) "apart from coming back to about zero for a few weeks in mid-2022": the rolling share/bond correlation is below zero on 24 trading days between 8 April and 2 June 2022 (lowest -0.010), so "April to early June 2022" is more exact. (b) "the rolling line touches zero briefly in late 2021 and early 2025": the gold line is within 0.03 of zero from late November 2024 to late April 2025, about five months, and above zero on 28 days. | "for about two months from April 2022"; "comes close to zero in late 2021 and stays close to it from late 2024 to April 2025". |
| M6 | Minor | nb2 exercise 5 solution ("leans toward BHP"); `portfolio_tools.py` `sample_weights` docstring ("toward" twice) | The rest of the week writes "towards" (nb3 cell 46, nb4 exercise 4, nb4 section 6). | "towards" in the three places. |
| M7 | Minor | nb1 cell 60 and nb3 cell 86, stored outputs | The stored stdout of each is split into two consecutive stream outputs (a timing artefact of the run that produced them). A fresh run sometimes gives one merged output and sometimes the same split, so the stored file is not always byte-identical to a fresh run although the text is the same. Harmless in Jupyter and VS Code. | Nothing needed; a final re-execution may or may not merge them. |
| M8 | Minor | nb2 cell 18 (first opportunity-set chart) | The "dominated" part of the curve (0% to 14% in A) is very short and mostly hidden under the dots and the star, so the red dashed legend entry is hard to find on the chart (viewed). | Draw the dominated segment with a higher `zorder`, or note in the text that it is the short stretch below the star. |

Nothing else was found. In particular: no failing cell, no warning or stderr in any stored or fresh
output, no legacy `np.random.*` call, no `lambda`, no type hints, no em or en dash, no US spelling in
prose (only library keywords such as `color=`, `center`, `scipy.optimize.minimize`), no YouTube link, no
"VaR" or "value at risk", "robust" and "Lab 11" only inside `CONTENT_REVIEW.md`, no local path in any
notebook metadata or output, plain `python3` kernelspec ("Python 3") in all four, execution counts 1..n,
exactly one `raises-exception` cell (nb1 cell 58), no empty cell, one H1 per notebook, all four validate
against nbformat 4.5.

### For the coordinator and the owner (not defects against the blueprint)

- **The six-day format.** The user's latest request says the course runs over six consecutive
  eight-hour days with lectures as well as hands-on work. `COURSE_DECISIONS.md`, `BLUEPRINT_BRIEF.md`
  and `CROSS_CHECK.md` (all last written before that message) do not mention it. Week 5 as built says
  "Week 5 of 6", totals 6.75 hours of core notebook time (7 hours with the optional section, plus 15
  minutes of setup), and tells students that "a good place to stop for the day is the end of section 7"
  of notebook 3 and that it is "best done in two sittings". If one module is one day, about an hour is
  left for lecture delivery and the "week", "stop for the day" and "two sittings" wording no longer
  fits. This needs a course-level decision (which sections become lecture, which become optional)
  before the wording is changed; nothing in the repository is wrong against its blueprint.
- S6 above: the blueprint copy in the scratch folder still says 0.722.
- Unchanged from round 1: whether `FM_labs` refers to the old notebook's class names; redistribution of
  the Yahoo snapshot (`data/README.md` caveat 4); `CODEOWNERS`; the C18 wording for week 5.

## 3. What I ran and verified

1. **Install and tests.** Fresh venv from `requirements.txt` alone: install succeeded, so the
   requirements are complete. `python -m pytest`: 30 passed from the repository root and 30 passed from
   another working directory. Both test files read in full: no vacuous test; each asserts a value, a
   shape or an exception. One fragile equality (M3).
2. **Execution.** Each notebook executed alone from a fresh kernel, in order, with
   `nbconvert --execute` and no `--allow-errors`, with matplotlib's stock `matplotlibrc` and with
   `HTTPS_PROXY`, `HTTP_PROXY` and `ALL_PROXY` pointing at a dead address: all four exit 0 in 3 to 6
   seconds, nothing on stderr. Run twice (two venvs). After joining consecutive stdout chunks, every
   output of every cell, including all 18 PNGs byte for byte, equals the stored output. Raw files:
   notebooks 2 and 4 byte-identical on both runs; notebook 3 byte-identical on one run; notebooks 1 and
   3 otherwise differ only by the stream split in M7. No network use by default
   (`USE_LIVE_DATA = False`; yfinance is imported only inside `download_asx_prices`).
   Optional paths: `SHOW_SLIDER = True` executes and produces a widget view; `USE_LIVE_DATA = True`
   downloads and then fails in section 9 (S1).
3. **Independent recomputation.** My own code from the formulas, reading the CSV directly, own SLSQP
   calls with multiple starts and a tighter tolerance, closed forms for the unbounded cases;
   `portfolio_tools` not imported (`po_r2_indep.py`, output `po_r2c_indep.out` in the verify folder).
   Agrees with the notebooks to the decimals printed for:
   - nb1: the inputs table (mu, vol, mean log, growth, CAGR, standard error), BHP/CBA covariance
     0.02158 and correlation 0.3576, highest and lowest pair, average share correlation 0.33, ETF
     ranges, the one-day and ten-year 50/50 figures, equal weight 12.34% and 12.24%, exercises 1 to 5.
   - nb2: sections 1 to 8, the seven-correlation table, exact tangency 1/3 (2 x 2 solve), CBA/BHP
     30.74% / 15.47% / 19.73% / 61.47%, the three pairs, 66 of 66 pairs, TCL/VAF 0.188 against 0.208,
     exercises 1 to 5 (0.736 at 59%, fine grid 58.63%).
   - nb3: minimum variance (weights, 3.11%, 4.00%, 0.278), maximum Sharpe (weights, 16.96%, 10.06%,
     1.488), three-asset optima, both sampled clouds, best-of-sample weights, running-best checkpoints
     and top five (same random stream), uniform shortcut 0.33, frontier ends, monotonicity and weight
     pattern, no sampled portfolio above the frontier, line points and `np.interp` readings, 3.60% and
     4.85% results, 25% and 20% caps, unbounded tangency and minimum variance, A, B, C, ten-share and
     eleven-asset universes, exercise 5 (13.52% at 8.00%).
   - nb4: pair counts 30 and 45, both halves' inputs, -0.10 / 0.94 / 0.77, both half-sample optima,
     1.44 and 72%, the out-of-sample table, the two single perturbations, the 200-trial tables for both
     versions (same random stream), 1.343 and 0.898, the four stale/right combinations, minimum-variance
     halves (0.22), the crash window (-31.2%, -0.5%, +10.3%), the year table, rolling extremes and dates,
     VAF high, low and -15.6%, joint down months 5/60, 17/60, 6/12, June quarter, 2022 resource shares,
     exercises 1 to 5 including the walk-forward table.
   - Blueprint reference values: all reproduce except the two already known to be slips in the
     blueprint text (0.722, and the earlier 0.279); the notebooks carry the right figures.
   - A scripted pass listed every decimal number in every markdown cell that does not appear in a code
     output or code cell of the same notebook; each remaining one was checked by hand (arithmetic in
     the prose, or a figure from an executed solution). No mismatch.
4. **Finance and statistics statements.** Read every markdown cell of all four notebooks. Checked in
   particular the statements changed since round 1 (drag and CAGR, standard error of a difference,
   "which input matters more") and the standard results (diversification below the weighted average for
   rho below 1; the `rho < sigma_low / sigma_high` condition and its derivation; the minimum-variance
   closed form; capital allocation line slope equals the Sharpe ratio; capital market line only when the
   tangency portfolio is the market portfolio; two-fund separation; mean-variance exact under
   elliptical returns or quadratic utility; adding a constraint cannot improve the optimum; tangency
   exists only when `B / A` exceeds the risk-free rate; `C - 2 B rf + A rf^2`). No error found.
5. **External facts.** RBA: 0.10% from 4 November 2020, 0.35% on 4 May 2022, eight increases in 2022 to
   3.10% on 7 December 2022, 3.60% at the end of 2025, 4.85% on 9 December 2026: all read again from the
   saved RBA cash-rate page in the blueprint work folder. Average cash rate target January 2016 to
   December 2025 recomputed from the saved F1.1 table: 1.9706% over 120 months; publication date
   01-Dec-2026 is in the file. The S&P 500, Bloomberg Aggregate, S&P/ASX 200 and DeMiguel, Garlappi and
   Uppal items are unchanged since round 1, which confirmed them against the cited pages; I did not
   reopen the pages (they match what I know: -18.1%, -13.0%, -2.9% in 1994, about -1.1%, RFS 22(5)
   1915 to 1953).
6. **Collapsed solutions.** All 20 extracted and each executed alone after a full run of its notebook
   (20 separate runs, network blocked): all exit 0, and every figure quoted in every solution's prose
   matches its output and my independent numbers.
7. **Charts.** All 18 stored images and the two solution charts viewed: axes labelled with units,
   legends present and clear of the data, no misleading scale, labels readable. One small point (M8).
8. **Pedagogy.** Template parts present in all four (objectives, time, "Before you start", predict
   prompts 3/3/3/2, "Your turn" with five collapsed solutions, "Recap", "Next"). Cross-week pointers
   checked this time against the **built** notebooks of weeks 2 to 4 and 6 and the reviewed week 1, not
   only the blueprints: week 2 nb1 s5 (square root of time; BHP 27.2% on unadjusted prices), nb2 s6
   (`raise`), `assert`, `resample`; week 3 `zip`, `brentq` (nb4 s4), `pytest` (nb7 s6); week 4 nb1 s3,
   s7 (`axis=1`), s8 (`fig, ax`), nb3 s5 (short selling), nb6 s2, s4, s5, s7 and exercise 5,
   `sharpe_ratio(returns, risk_free_rate=0.0, ...)`, `download_prices`, `simple_returns` keeping the
   first row, `.AX` column names; week 6 nb4 points back to week 5 nb1 s5 and uses a continuously
   compounded `r`; FM_intro nb5, nb6 s9 and s11, nb8, nb9 s3 and s5. All exist where the week says.
   Nothing important is used before it is taught (small gaps in M1). The "Using AI well" section has
   the four bold labels in order and the closing line word for word; the README AI paragraph equals
   CROSS_CHECK 3.1 word for word (string comparison). Optional marking follows CROSS_CHECK Part 2
   (section 13, the slider, exercise 2(c)); README contents table has Core and With optional columns
   that add up (6.75 h and 7 h).
9. **Rules.** Pattern search of the tree for key-like strings: none (the only hits for "API keys,
   passwords" are the AI paragraph; one base64 false positive inside a PNG). No assessment or task
   sheet exists at `HEAD~1` or now, so there is no assessed solution and no assessment term to change.
   `LICENSE` unchanged. Public names: `HEAD~1` has no `.py` file; the old notebook-level
   `two_asset_portfolio` was extracted from `HEAD~1:Lecture Material.ipynb` and called beside the new
   one with positional and keyword arguments and explicit weights (including short weights): identical
   results; default grid 101 points in place of 100, by design. All 19 public signatures and the
   constants match blueprint section 3 (`inspect.signature`). Snapshot SHA-256 `210459e9...2786`,
   identical to the staged file. Largest file 975,419 bytes; tree without `.git` 2.7 MB. No
   `__pycache__`, `.pytest_cache`, `.ipynb_checkpoints` or `output/` in the repository.

## 4. Coverage of CONTENT_REVIEW.md

Status after this round, from my own reading of the notebooks (the status table now in the file agrees).

| ID | Status | Evidence |
|---|---|---|
| E1 | Resolved | nb3 cell 34: the feasible set is a region; the frontier is its upper-left edge, still a curve. |
| E2 | Resolved | "opportunity set" and "feasible set" in titles; efficient and dominated parts separated in nb2 s3; frontier computed in nb3 s8. |
| E3 | Resolved | nb2 cell 29, three statements with the threshold and its derivation; exercise 3 (66 of 66). |
| E4 | Resolved | One rate, `pt.RISK_FREE_RATE = 0.02`; no default in `portfolio_sharpe_ratio`; nb3 exercise 2 "What breaks if the risk-free rate is 3.60%?" |
| E5 | Resolved | Pairwise curves drawn as curves; optima from the optimiser. |
| E6 | Resolved | `np.random.default_rng(42)` passed explicitly; "Best of 20,000 random portfolios (an approximation)". |
| E7, S5 | Resolved | nb3 s11 with VAF and GOLD from data; "Lab 11" gone. |
| E8 | Resolved | nb4 recap lists only what was done; changing correlation shown in nb4 s7. |
| E9 | Resolved | nb3 s9 "What to call the line". |
| E10 | Resolved | nb4 opening sentence. |
| E11 | Resolved | Inputs estimated in nb1; snapshot documented; risk-free rate sourced (1.9706% recomputed). |
| E12 | Resolved | Fresh venv from `requirements.txt` ran everything. |
| E13 | Resolved | 101-point grid, `int(round(w * 100))`, titles from `rho`. |
| G1 | Resolved | nb1 s3 to s5 and s7; the round 1 misstatement is corrected. |
| G2 to G13 | Resolved | nb3 s5, s6 (G2); matrix form and closed forms (G3); line computed and drawn (G4); frontier (G5); constraints (G6); nb4 s1 to s6 (G7); two-fund separation and utility form (G8); assumptions (G9); functions only (G10); one explained sampler (G11); convergence table and step chart (G12); ASX data and RBA rate (G13). |
| S1 to S4 | Resolved | Question first; one module; four self-contained notebooks; three-asset step in nb3 s3. |
| P1 | Resolved | Time now stated in all four notebooks. |
| P2 to P5 | Resolved | Predict prompts, 20 executed solutions, interpretation after results, loop then vectorised form, cloud explained. |
| P6 | Resolved | One notation table; nb2 s1 and nb3 s1 say how the typeset and code-style symbols map. |
| P7 to P10 | Resolved | Optional slider (executes); wording rules; rho of -1 and +1; precise diversification statement. |
| X1, X2, X3, X10, X11 | Not applicable now | Text or code deleted with the old notebook. |
| X4, X5, X7 | Resolved | README order and AI paragraph; numbered snake_case names; heading structure. |
| X6 | Resolved | Double quotes throughout, including inside f-strings. |
| X8 | Resolved | Stored outputs reproduce under stock matplotlib settings. |
| X9 | Resolved for `.gitignore` and devcontainer; `CODEOWNERS` left for the owner | As the blueprint says. |

**Blueprint file plan (2.1):** every file present with the stated content, including the status table in
`CONTENT_REVIEW.md`; `Lecture Material.ipynb` deleted; no extra file. **Module API (section 3):** built
as specified. **Built differently from the blueprint, all previously reported and none changing a
number:** 0.278 and 0.721 where the blueprint text has 0.279 and 0.722; grid and exact figures both
shown in nb2 s8; the `SHOW_SLIDER` guard; the extra subsection "Which input matters more?" in nb4; the
standard error of the difference in nb4 s1 in place of the blueprint's simpler count.

## 5. What I did not check

- The Codespaces devcontainer was not built; only this sandbox's Python 3.13 was used. The lower bounds
  in `requirements.txt` (numpy 2.0, pandas 2.2, scipy 1.11, matplotlib 3.8) were not tested.
- The S&P Global, Callan, Macquarie, Australian Ethical and RePEc pages, the BHP media release and the
  ASX and issuer pages for security names were not reopened in this round; round 1 confirmed them and
  the text has not changed. The live RBA site was not fetched; the saved copy was used.
- How the notebooks render in Jupyter or VS Code (LaTeX in notebook 2, collapsed `<details>` blocks,
  tables) was not viewed; the slider was executed headless and not operated.
- `tools/build_data.py` was read and compiled, not run.
- The independent recomputation script was started by an earlier, interrupted attempt at this same
  verification step; I read it, reran it in my own fresh venv and extended the comparison, but did not
  rewrite it from nothing.
- Git history and other branches were not examined beyond `HEAD` and `HEAD~1`.
