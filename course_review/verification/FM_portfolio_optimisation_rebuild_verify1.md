# FM_portfolio_optimisation (week 5): independent verification of the rebuild, round 1

Verifier's report. Nothing in `/home/user/FM_portfolio_optimisation` was edited. All work was done on a
copy of the working tree (without `.git`) at
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_portfolio_optimisation_r1/`, with a fresh venv at
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/po_r1_venv` built only from the copy's
`requirements.txt` plus `jupyter nbconvert ipykernel pytest`. The copy was confirmed identical to the
working tree at the end of the run (`diff -rq`).

Environment: Python 3.13.18, numpy 2.5.5, pandas 3.1.2, scipy 1.18.1, matplotlib 3.11.2, seaborn 0.13.2,
ipywidgets 8.1.9, yfinance 1.9.0, pytest 9.2.0, nbconvert 7.18.0.

## Verdict

**Not safe to commit as it stands: one Blocker** (a wrong maths statement in the notebook 1 recap, a
one-sentence fix) and one environment problem that should be fixed before the commit (three of the four
notebooks carry outputs produced under this sandbox's machine-wide matplotlib configuration, so their
stored outputs do not match a fresh run in a standard environment).

Everything else is in good shape. The install is complete, 30 tests pass, all four notebooks execute
from a fresh kernel with the network blocked, every reference value in the blueprint that I recomputed
independently reproduces (two blueprint figures are wrong; the notebooks have the right ones), all 20
collapsed solutions run and their prose matches their output, the confirmed external facts check out
against sources, and no secret, assessed solution or broken public name was found.

## 1. Problems

Severity: **Blocker** = install or notebook failure, wrong finance or maths result or statement, secret,
published assessed solution, changed assessment term, broken public name. Cell numbers are 0-based
cell indexes.

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| B1 | **Blocker** | `1_from_prices_to_inputs.ipynb` cell 113 (Recap), bullet "**`mu` is an arithmetic mean** ... Compound growth (the CAGR) is lower, by roughly half the variance." Related: cell 42 third bullet, "The arithmetic mean (20.92%) is higher than both, because of the volatility drag." | Wrong, and contradicted by the notebook's own table (cell 47) and by exercise 3. It is the **mean log return** that sits about half the variance below `mu`, not the CAGR. Recomputed from the snapshot, `mu - CAGR` against `vol^2 / 2`, in points: BHP 2.38 against 3.90; WES 0.90 against 2.10; GOLD **0.04 against 1.15**; VAF 0.07 against 0.09. `mu - mean log` matches half the variance for every asset (BHP 3.91 against 3.90, GOLD 1.15 against 1.15). The CAGR is `exp(mean log) - 1`, which adds back roughly `(mean log)^2 / 2`; for gold the two effects nearly cancel (15.67% against 15.63%). The body text in cells 42 to 44 has it right ("arithmetic mean minus half the variance" compared with the mean log return); only the recap, and the "higher than both, because of the drag" clause, misstate it. | Recap: "The mean log return is lower than `mu` by roughly half the variance (the volatility drag). The CAGR is `exp(mean log return) - 1`; for every asset here it is below `mu`." Cell 42: "higher than the mean log return by about half the variance; the CAGR sits between the two here". |
| S1 | Should fix | `2_two_assets_by_hand.ipynb`, `3_many_assets_and_the_efficient_frontier.ipynb`, `4_what_goes_wrong.ipynb`: stored outputs | These three were executed with the sandbox's `MATPLOTLIBRC=/etc/matplotlib` (Inter font; `figure.dpi: 200`). Notebook 1 was executed with matplotlib's stock settings (as its builder reported). Fresh run with stock settings and the network blocked: notebook 1 reproduces byte for byte (487,925 bytes); notebooks 2, 3, 4 do not: all 16 of their PNGs differ, and 8 stored text outputs differ (`<Figure size 1800x1200 with 2 Axes>` stored against `<Figure size 900x600 ...>` fresh in nb2 cells 18, 26, 55; nb4 cells 9, 22, 31, 49, 68). Re-running under the machine config reproduces the stored files exactly (791,202 / 824,485 / 956,284 bytes), which confirms the cause. Consequences: stored outputs are not what a student's Codespace produces; fonts and image sizes are inconsistent between notebook 1 and the rest; nb4 is 44 KB under the 1 MB limit and nb2 is 791 KB, when with stock settings they are 443,448 and 379,624 bytes. All printed numbers are identical in both environments. | Re-execute notebooks 2, 3 and 4 in place with `MATPLOTLIBRC` pointing at the venv's `matplotlib/mpl-data/matplotlibrc` (as was done for notebook 1), and use the same setting for the final end-to-end run. |
| S2 | Should fix | `3_many_assets_and_the_efficient_frontier.ipynb` cells 4 and 5 (`plt.rcParams["figure.dpi"] = 80`, with a markdown cell saying it "keeps the saved notebook file small") and cell 44 (`antialiased=False   # ... keeps the image file small`) | A file-size workaround is presented to students as content, and it degrades every chart in the longest notebook: images are about 600 px wide and the 20,000-point clouds are visibly blocky (cells 44, 47, 94 viewed). It is not in the blueprint and was not among the reported departures. Measured with stock settings: with the dpi line removed and `antialiased=False` kept the file is 997,372 bytes (2.6 KB under the limit); with both removed it is 1,287,387 bytes. So the constraint is real, but the remedy chosen is the wrong one. Blueprint common rules asked for `s=4, alpha=0.4` on clouds; the twelve-asset clouds use neither alpha nor anti-aliasing. | Plot a thinned cloud (for example every fourth sampled portfolio, 5,000 points, with statistics still computed on all 20,000) or draw the alpha = 1 cloud once only, then remove the dpi cell and the `antialiased` argument and confirm the size under stock settings. |
| S3 | Should fix | `4_what_goes_wrong.ipynb` cells 10 to 12: "To be strict, it uses the smaller of the pair's two standard errors" and "Two standard errors is the usual rough test for a difference that is unlikely to be luck" | The test for a difference between two means uses the standard error of the **difference**, `sqrt(se_a^2 + se_b^2 - 2 rho se_a se_b)`, not one asset's standard error, and the smaller single standard error is not always the strict choice: for BHP and RIO (rho 0.84), the example the next paragraph uses, the standard error of the difference is 4.81 points, below both single values (8.82 and 8.37). The printed counts (23 and 42 of 45) are correct for the test as coded. With the proper standard error the conclusion is stronger: all 45 pairs are within two standard errors (recomputed). | Either compute the standard error of the difference in the cell (three more lines, using `corr`) and quote 45 of 45, or keep the cell and reword: "as a rough yardstick we compare the gap with one asset's standard error; the exact test uses the standard error of the difference, which also depends on the correlation". Drop "to be strict". |
| S4 | Should fix | `CONTENT_REVIEW.md` | No status table mapping findings to fixes (blueprint 2.1 and section 8 step 3 give it to the final builder). The file is byte-identical to `HEAD`. | Final builder adds the table; section 3 of this report can be used. |
| S5 | Should fix (coordinator decision) | `REWRITE_BLUEPRINT.md` in the repository root (untracked, 134,345 bytes) | Not in the blueprint's own file plan (2.1) and not in the README's table of files. It is byte-identical to `blueprints/FM_portfolio_optimisation.md` and contains 8 machine-local scratch paths (`/tmp/claude-0/...`). The same file sits untracked in the other four repositories, so this is a course-wide choice. | Decide once for all weeks: leave it out of the commit, or commit it with the scratch paths removed and a line in each README. |
| S6 | Should fix | Blueprint and `REWRITE_BLUEPRINT.md`, section 4.3 exercise 1 | The 60/40 portfolio's Sharpe ratio is given as 0.722. It is 0.7215 (0.721 to three decimals): return 8.5967%, volatility 9.1434%, recomputed independently. The notebook (cell 130) correctly says 0.721. | Correct the blueprint figure. No notebook change. |
| M1 | Minor | `4_what_goes_wrong.ipynb` cells 53 to 55, "Which input matters more?" | A whole subsection that is not in the blueprint and was not reported as a departure. Its numbers are right (recomputed: 0.553, 0.919, 1.702, 1.788). The sentence "Knowing the future covariance matrix was worth little here" overstates: it lifted the Sharpe ratio from 0.553 to 0.919. | Keep the subsection; reword to "worth something (0.553 to 0.919); knowing the future means was worth far more (1.702)". Record the addition in the blueprint. |
| M2 | Minor | Notation across notebooks | Notebook 2 typesets formulas in LaTeX (`$\sigma_p^2$`, `$\Sigma$`); notebooks 1, 3 and 4 use code-style symbols (`sigma_p^2 = w' Sigma w`). Notebook 2 cell 3 has one bridging sentence. A student meets three renderings of the same formula in three notebooks. | Pick one for the week (the blueprint's notation table is code-style) or add the bridging sentence to notebook 3 section 1 as well. |
| M3 | Minor | `4_what_goes_wrong.ipynb` cell 22 (two-panel scatter) | Labels overlap and cannot be read: RIO over BHP in the left panel; CSL/MQG and WOW/WES/CBA in the right panel (viewed in both the stored and the fresh image). | Offset the clashing labels (a small dictionary of offsets, as notebook 3's `mark_assets` does). |
| M4 | Minor | `3_many_assets_and_the_efficient_frontier.ipynb` cell 79 (convergence chart) | A running maximum is a step function but is drawn with `plt.plot`, which joins points with sloping lines; on the log axis the first segment (draw 1 to draw 2) appears as a ramp. | `drawstyle="steps-post"`. |
| M5 | Minor | `3_...ipynb` cell 96 (stacked weights) | `tab20` gives adjacent assets a dark and a light shade of one hue: VAF and GOLD, the two largest bands, are dark and light brown; RIO and TCL dark and light green. Readable, but easy to confuse in the legend. | Use twelve distinct colours (for example `tab20` at even positions plus two others), or label the two big bands on the chart. |
| M6 | Minor | Template consistency | (a) Notebooks 1 and 2 state a time ("Allow about ...") under the objectives; notebooks 3 and 4 do not (finding P1 asked for time estimates; the README has them). (b) "**What happened:**" in notebook 1, "**What happened**:" in 2 to 4. (c) Predict prompts are numbered in notebook 3 ("Predict the output 1.") and unnumbered elsewhere. (d) Notebook 1 is nbformat 4.4 without cell ids; notebooks 2 to 4 are 4.5 with ids. All four validate. | Align when the notebooks are next touched. |
| M7 | Minor | `README.md`, "What is optional": "each with "(optional)" in its heading" | Only notebook 3 section 13 has it in a heading. The slider has it in a bold line inside a markdown cell (nb2 cell 32) and exercise 2(c) in bold inside the exercise text (nb3 cell 131). | "each marked "(optional)"". |
| M8 | Minor | `4_what_goes_wrong.ipynb` cells 63 and 64 | "Between 20 February and 23 March 2020" is computed with `.loc["2020-02-20":"2020-03-23"]`, which includes the return **of** 20 February (from the close of the 19th). From the close of 20 February the basket's fall is 31.4%, not 31.2%. The blueprint has the same figure, so this is a wording point. | "from the close on 19 February to the close on 23 March 2020", or start the slice on the 21st and requote. |
| M9 | Minor | Unsourced context statements | nb4 cell 63 "as the pandemic spread, share markets fell very fast"; nb4 cell 78 "2022, a year of high commodity prices". Neither is in the blueprint's facts table. Both are mild and the first is shown by the notebook's own data. | Rephrase to what the data show ("the ten shares fell very fast"), or cite. |
| M10 | Minor | `2_two_assets_by_hand.ipynb` cell 7 | "with a correlation of 0.2 they often move in different directions": at a correlation of 0.2 two assets still move the same way more often than not. | "they do not always move together". |
| M11 | Minor | Small tools used without a line of explanation | `np.array_equal` (nb3 cell 32), `np.abs` (nb4 cell 29), `Series.drop(labels)` (nb4 cell 77), the `{value:,}` thousands format (nb3 cell 40), and a dictionary comprehension in the nb4 exercise 5 solution. None is in FM_intro or in the week 2 to 4 blueprints as far as a text search shows. Everything else new is explained where first used. | One clause each. |
| M12 | Minor | `tools/build_data.py` | Module-level code with no `if __name__ == "__main__":` guard: importing the file, or any tool that imports it, downloads and overwrites the snapshot. This is exactly what the blueprint specifies and the docstring warns about; not run by tests (`testpaths = tests`). Not executed here; `py_compile` passes. | Optional: wrap in a `main()` with the guard. |
| M13 | Minor | Code style | Single quotes inside f-strings for dictionary keys (nb1 cells 28, 45, 73, 75; nb2 exercise 2 solution), reported by the builder. Double quotes would nest on Python 3.12 and later, which is what the devcontainer installs (3.13). | Accept, or pull the value into a variable first, as most cells already do. |

No other problem was found. In particular: no failing cell, no warning or stderr output in any stored or
fresh output, no legacy `np.random.*` call, no `lambda`, no type hints, no em or en dash, no US spelling
in prose (only library keywords such as `color=`), no YouTube link, no "VaR", "robust", "surface" or
"Lab 11", "optimal" only in quotation marks or in the title of the cited paper, no local path in notebook
metadata, plain `python3` kernelspec in all four, execution counts 1..n in all four, exactly one tagged
`raises-exception` cell (nb1 cell 58) in the course-wide form, no empty cell, one H1 per notebook.

## 2. Departures that were not in the builders' list

Found by reading; none changes a number.

- Notebook 3: the dpi 80 setting cell and `antialiased=False` (S2); a third predict prompt (section 10);
  the stacked-area chart of frontier weights (allowed by the blueprint as the builder's choice);
  "the five best sampled portfolios" table in section 7; the uniform-shortcut demonstration cell in
  section 4 (largest weight 0.33).
- Notebook 4: the subsection "Which input matters more?" (M1); the error-bar chart in section 1; the
  monthly table for 2022; the vertical line "First RBA rate rise, 4 May 2022" on the rolling chart;
  the count of share pairs within one and two standard errors (S3).
- Reported departures I checked and agree with: 0.278 for the long-only minimum-variance Sharpe ratio
  (0.27849); grid against exact figures in notebook 2 section 8 and exercise 5 (grid: 33%, 7.32%, 10.30%,
  0.516; 59%, 17.69%, 21.32%, 0.736; exact 1/3 and 58.63%); the extra 61.47% row; the `SHOW_SLIDER`
  guard (the stored notebook has no widget output or widget metadata; with the flag set to `True` the
  cell executes and produces a widget view); 30 tests; fuller docstrings with no signature change;
  the security names.

## 3. Coverage of CONTENT_REVIEW.md

| ID | Status | Evidence |
|---|---|---|
| E1 | Resolved | Old text gone; nb3 cell 36 states the feasible set is a region and the frontier its upper-left edge. |
| E2 | Resolved | Titles say "opportunity set" or "feasible set"; nb2 cell 18 separates efficient from dominated; the frontier is computed in nb3 section 8; no `plot_efficient_frontier`. |
| E3 | Resolved | nb2 cell 29: the three statements, the `rho < sigma_low / sigma_high` condition with its derivation; table in cell 28; exercise 3 (66 of 66 pairs). Recomputed. |
| E4 | Resolved | One rate, `pt.RISK_FREE_RATE = 0.02`; `portfolio_sharpe_ratio` has no default rate; nb3 exercise 2 at 3.60% and 4.85%. |
| E5 | Resolved | Pairs-only sampler gone; pairwise curves drawn as curves (nb3 cells 28, 35). |
| E6 | Resolved | `np.random.default_rng(42)` passed explicitly everywhere; "Best of 20,000 random portfolios (an approximation)"; optimiser shown beside. |
| E7 | Resolved | "Lab 11" gone; bond section is nb3 section 11 with VAF from data. |
| E8 | Resolved | nb4 "Recap of the week" describes only what was done; changing correlation shown in nb4 section 7. |
| E9 | Resolved | nb3 section 9: capital allocation line first, capital market line with the CAPM condition, tangency of twelve assets is not the market portfolio. |
| E10 | Resolved | nb4 opening: "foundational and widely used ... notoriously sensitive"; "robust" absent. |
| E11 | Resolved | Inputs estimated in nb1 from a documented snapshot; risk-free rate sourced (RBA F1.1; I recomputed 1.9706% from the saved table). |
| E12 | Resolved | `requirements.txt` complete: a venv built from it alone installed and ran everything. |
| E13 | Resolved | 101-point grid and `int(round(w * 100))`; titles from `rho`; no hard-coded limits except the optional slider, where they are computed from the inputs. |
| G1 | Resolved, with B1 | nb1 sections 3 to 5 and 7. The recap misstates the CAGR relation (B1). |
| G2 | Resolved | nb3 sections 5 and 6 build the `minimize` call step by step. |
| G3 | Resolved | Matrix form nb1 sections 6 to 8, nb2 section 7, nb3 section 1; closed forms nb2 section 4 and nb3 section 13 (optional). |
| G4 | Resolved | nb3 section 9 computes and draws the line with a half-cash and a 150% point. |
| G5 | Resolved | nb3 section 8 and `pt.efficient_frontier`. |
| G6 | Resolved | Constraints stated in nb3 section 1; three sets of bounds in section 10. |
| G7 | Resolved | nb4 sections 1 to 6; shrinkage and Black-Litterman named only. |
| G8 | Resolved | Two-fund separation in nb3 section 9; utility form named in section 13. |
| G9 | Resolved | nb3 section 2; recalled in nb4 section 8. |
| G10 | Resolved | Functions only; new NumPy tools explained at first use (small gaps in M11). |
| G11 | Resolved | One sampler, explained, `alpha` an argument; the uniform shortcut shown as what not to do. |
| G12 | Resolved | nb3 section 7 (chart style: M4). |
| G13 | Resolved | ASX shares and ETFs, AUD, RBA cash rate. |
| S1 | Resolved | nb1 opens with the question; formulas appear where first used. |
| S2 | Resolved | One module of small functions; classes and dead code gone. |
| S3 | Resolved | Four numbered notebooks, self-contained. |
| S4 | Resolved | nb3 section 3. |
| S5 | Resolved | With E7. |
| P1 | Partly | Objectives, "Before you start", "Recap", "Next" in all four; time stated in notebooks 1 and 2 only (README has all four) (M6). |
| P2 | Resolved | 3, 3, 3 and 2 predict prompts; five exercises with collapsed solutions in each notebook; all 20 executed. |
| P3 | Resolved | Interpretation after each result. |
| P4 | Resolved | Loop then vectorised form; no redundant calls. |
| P5 | Resolved | nb3 section 4; nb1 section 7 (average share correlation 0.33). |
| P6 | Partly | Notation table and variable names are consistent; typesetting differs between notebooks (M2). |
| P7 | Resolved | Optional slider after the static chart; executes with the flag on. |
| P8 | Resolved | Wording rules followed; equivalence of the two problems stated in nb3 cell 95. |
| P9 | Resolved | rho = -1 and +1 plotted and computed. |
| P10 | Resolved | nb2 cell 29 and recap. |
| X1, X2, X3 | Not applicable now | Text deleted with the old notebook. |
| X4 | Resolved | README in the course-wide order; AI paragraph matches CROSS_CHECK 3.1 word for word (compared by script). |
| X5 | Resolved | Numbered snake_case names; `Lecture Material.ipynb` deleted from the working tree. |
| X6 | Resolved, with a noted exception | Double quotes; single quotes only inside f-strings (M13). |
| X7 | Resolved | One H1, H2 sections, no empty cells. |
| X8 | Partly | Counts start at 1 and outputs are from clean runs, but three notebooks were run under a non-standard matplotlib configuration (S1). |
| X9 | Resolved for `.gitignore` and devcontainer; CODEOWNERS left for the owner | As the blueprint says. |
| X10, X11 | Not applicable now | Content replaced. |

Decisions 1 to 8 for this repository are all reflected in the build.

**Blueprint file plan**: every file in 2.1 is present with the stated content, except the status table in
`CONTENT_REVIEW.md` (S4). `data/asx_prices.csv` has the stated SHA-256, 2,531 rows, 12 price columns,
exactly two missing values on 2025-10-24. `REWRITE_BLUEPRINT.md` is extra (S5). `output/` does not exist
(gitignored, nothing writes to it). **Module API**: all 19 public signatures and the 7 constants match
section 3 exactly (compared by `inspect.signature`); error behaviour as specified (`ValueError` for
infeasible bounds, bad `alpha`, non-square `corr`, zero denominator, no tangency; `RuntimeError` for an
unreachable target; `FileNotFoundError`). `download_asx_prices` was run live once: 21 rows by 12 columns
for December 2025, columns in the requested order, maximum relative difference from the snapshot 1e-5;
an unknown code raises `RuntimeError`.

## 4. What I verified as correct, and how

1. **Install and tests.** Fresh venv from `requirements.txt` alone: install succeeded. `python3 -m pytest`:
   30 passed from the repository root and 30 passed from another working directory. I read both test
   files: no vacuous test; each asserts a value, a shape or an exception. The "Last tested" line in
   `requirements.txt` matches the versions installed.
2. **Execution.** Each notebook executed alone from a fresh kernel with `nbconvert --execute` and no
   `--allow-errors`, with `HTTPS_PROXY`, `HTTP_PROXY` and `ALL_PROXY` set to a dead address: all four
   exit 0 in 5 to 8 seconds, no stderr, no warnings. Text outputs identical to the stored ones in every
   cell apart from the figure-size lines in S1. No network use by default (`USE_LIVE_DATA = False`,
   yfinance imported only inside the download function).
3. **Independent recomputation** (my own code from the formulas, reading the CSV directly, my own SLSQP
   calls from several starting points with a tighter tolerance, plus KKT checks for the two long-only
   optima and closed forms for the unbounded ones; `portfolio_tools` not imported). Everything below
   agrees with the notebooks to the decimals shown:
   - nb1: the whole inputs table (mu, vol, mean log, growth, CAGR, standard error), the correlation
     matrix, BHP/CBA covariance 0.02158, average share correlation 0.33, the one-day and ten-year 50/50
     figures, equal weight 12.34% and 12.24%, exercises 1 to 5.
   - nb2: every figure in sections 1 to 8 and exercises 1 to 5, including the seven-correlation table,
     the three pair contrasts, 66 of 66 pairs and TCL/VAF (0.188 against 0.208), and the exact tangency
     weight 1/3 by solving the 2 by 2 system.
   - nb3: minimum variance (weights, 3.11%, 4.00%, 0.278), maximum Sharpe (weights, 16.96%, 10.06%,
     1.488), the three-asset optima, both sampled clouds including the best-of-sample weights and the
     running-best checkpoints (same random stream), frontier ends and monotonicity, the frontier weight
     pattern described in cell 97, no sampled portfolio above the frontier, the line points and
     `np.interp` readings, 3.60% and 4.85% results, 25% and 20% caps, unbounded tangency and minimum
     variance, A, B, C (634.73, 18.635, 2.9510), ten-share and eleven-asset universes, exercise 5
     (13.52% at 8.00%). The claim that the default tolerance gives CBA 1.49% in place of 1.25% is true.
   - nb4: the pair counts, both halves' inputs, the three correlations (-0.10, 0.94, 0.77), both
     half-sample optima and 1.44, the out-of-sample table, the two single perturbations, the 200-trial
     tables for both versions and the Sharpe summary (same random stream), the four stale/right
     combinations, minimum-variance halves (0.22), every episode figure (crash window, year table,
     rolling extremes and dates, VAF high and low, joint down months, June quarter, 2022 resource
     shares), exercises 1 to 5.
4. **External facts.** RBA cash rate facts (0.10% from 4 November 2020; 0.35% on 4 May 2022; eight
   increases in 2022 to 3.10% on 7 December 2022; 3.60% at 31 December 2025; 4.85% at 9 December 2026)
   and the 1.97% ten-year average: checked against the saved RBA page and F1.1 table in the blueprint
   work folder. DeMiguel, Garlappi and Uppal (2009): authors, title, journal, volume, issue and pages
   confirmed on the cited RePEc page. Callan post: title, date, S&P 500 -18.1%, Aggregate -13.0% and
   1994 -2.9% confirmed on the cited page. S&P/ASX 200 Accumulation Index -1.1% for 2022: confirmed on
   the cited Australian Ethical page. BHP release "Merger completion and in specie distribution",
   1 June 2022: found on bhp.com by web search. "Global X Physical Gold Structured (GOLD)": the name
   appears in an ASX options contract specification and on Morningstar.
5. **Collapsed solutions.** All 20 extracted and executed twice: together after a full run of each
   notebook, and each one alone after a full run (20 separate runs). All exit 0; every figure quoted in
   the solution prose matches its output.
6. **Charts.** All 18 stored images viewed, plus three fresh ones and the two solution charts: axes
   labelled with units, legends present and off the data, no misleading scale. Issues: S2, M3, M4, M5.
7. **Pedagogy.** Read all four in order against FM_intro (reviewed) and the week 2 to 4 blueprints.
   Every "Before you start" pointer I checked exists where it says (FM_intro notebooks 5, 6, 8, 9; week 2
   `assert`, `raise`, `resample`, the square root of time in notebook 1 section 5, BHP volatility on
   unadjusted prices; week 3 `zip`, `brentq`, `pytest`; week 4 notebook 1 sections 3 and 8, notebook 3
   section 5, notebook 6 sections 4 and 7 and exercise 5). Nothing important is used before it is taught.
   The "Using AI well" section has the four labels in order and the closing line word for word.
8. **Rules.** No key-like string in the working tree (pattern search; the only hits are the words "API
   keys, passwords" in the AI paragraph). No assessment material exists at `HEAD` or now, so no assessed
   solution and no assessment term to change. `LICENSE` and `CONTENT_REVIEW.md` unchanged from `HEAD`.
   Public names: `HEAD` has no `.py` file; `two_asset_portfolio(r1, r2, sigma1, sigma2, rho,
   weights=None)` keeps its name, argument order and return order (old-style positional and keyword
   calls with explicit weights give identical results to the old notebook's function; the default grid
   is 101 points in place of 100, by design). The other old notebook-level names
   (`plot_efficient_frontier_2_assets`, `get_weights`, `ThreeAssetOptimisation`,
   `MultiAssetOptimisation`) are gone, as the blueprint decided; they were never importable. No file
   over 1 MB (largest: nb4, 956,284 bytes as stored). No stray `__pycache__`, `.pytest_cache`,
   `.ipynb_checkpoints` or `output/` in the working tree. Working tree without `.git`: 3.5 MB.

## 5. For the owner (unchanged by this build, recorded so they are not lost)

- Whether `FM_labs` refers to the old notebook's class names (blueprint section 7 item 2).
- Redistribution of the Yahoo snapshot (stated in `data/README.md` caveat 4).
- CODEOWNERS; the C18 wording for week 5.

## 6. What I did not check

- The Codespaces devcontainer was not built; only this sandbox's Python 3.13 was used. The lower bounds
  in `requirements.txt` (numpy 2.0, pandas 2.2, scipy 1.11, matplotlib 3.8) were not tested; only the
  latest versions were.
- The ten company names and industry groups against the ASX listed-companies file, and the VAF display
  name, were not re-opened. The S&P Global and Macquarie pages named in the nb4 facts table were not
  opened (their figures are corroborated by the two pages I did open). The live RBA site was not
  fetched; the saved copy dated 23 December 2026 was used. The publication date "1 December 2026" of
  table F1.1 was not verified.
- Cross-week pointers were checked against the week 2 to 4 **blueprints**, not the built notebooks.
- Prose numbers were checked by reading every markdown cell against the output above it and by the
  recomputation in section 4; there was no automated match of every number.
- How the notebooks render in the Jupyter or VS Code interface (LaTeX in notebook 2, collapsed
  `<details>` blocks, tables) was not viewed; the slider was executed headless and not operated.
- `tools/build_data.py` was read and compiled, not run.
- Git history and other branches were not examined beyond `HEAD`.
