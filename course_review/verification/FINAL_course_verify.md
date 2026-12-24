# Final independent verification: Days 2 to 6 and fm_labs

Date: 24 December 2026. Verifier wrote none of the material and changed nothing in any repository.
All work was done on copies under `/tmp/claude-0/s/423323922360/scratchpad/work/verify/final/`
(`src/` full copies, `clean/` the files Git would hold, `venv/` fresh environments, `out/` logs,
`scripts/` the checking scripts). `git status` of the six originals was identical before and after.

FM_intro's teaching content (notebooks and the app) was not opened, as instructed. Pointers to Day 1
and to the pre-work were checked only against `DELIVERY_PLAN.md` section C. See S1.

## Verdict

- **Blockers: none.** Every repository installs from its own `requirements.txt`, passes its tests,
  and every notebook runs whole and as Part A alone. The cross-day pass changed wording only in the
  five public repositories. No public route to solutions and no secret in any working tree.
- **Should fix: 4** (none stops a commit; two are owner actions that already exist).
- **Minor: 11.**
- **Safe to commit: all six**, with the untracked files added (see "Commit notes").

## Problems

| ID | Severity | Repository | File and location | Evidence | Suggested fix |
|---|---|---|---|---|---|
| S1 | Should fix | All five, against FM_intro | About 275 pointers to "Day 1" and "the pre-work app" (list: `out/day1_ptrs.txt`) | The cross-day pass moved the basics from "Day 1 notebook N" to "the pre-work app" and kept "Day 1" for modules, files, pandas, NumPy, Matplotlib, `try`/`except`, yfinance. That matches plan C.1 and C.3 at topic level. It was not, and could not be, checked against the app or the Day 1 notebooks, which are about to be reworked. Several pointers name specifics (section 4 below) | Give the list in section 4.3 to the session that reworks the app and Day 1 as a contract. After that rework, re-read the pointers that name specifics |
| S2 | Should fix | FM_yield_curve, FM_options | `FM_yield_curve/README.md` line 225; `pyproject.toml` line 2; `FM_options/7_discounting_with_a_curve.ipynb` cell 16; `discounting.py` line 26 | The install command pins `@v1.0.0`. `git tag` in FM_yield_curve is empty. Until the tag exists the optional install fails. Notebook 7 and the README say so and the flat-rate path works (tested), so nothing breaks in class | Owner: after the Day 3 commit is pushed, create and push tag `v1.0.0` on it, then run the install line once |
| S3 | Should fix | FM_equity_research, FM_momentum (public history) | Not in any working tree | Decision C11 and item 1 of `fm_labs/instructor/README.md`: NewsAPI keys are still readable in the public history. Working trees are clean (scan in section 6) | Owner: have the key owners revoke the keys. Not affected by this commit |
| S4 | Should fix | FM_yield_curve | Run sheet; `CONTENT_REVIEW.md` line 168 | The last change to Day 3 (nine passages moved to Part B, time in hand 7 to 28 minutes) "was checked by its editor and not by a third independent round". The last independent timing (DAY3_refit_verify2) found nil slack before that move. The "about 20 minutes" in the instructor notes is the builder's figure. I confirmed the notebooks run and the sheet adds up, not the timing | Accept, or have Day 3 re-timed slot by slot like Days 2, 4, 5 and 6 |
| M1 | Minor | FM_yield_curve | `3_inheritance_bills_and_bonds.ipynb` cells 29, 31, 38, 69 (Part A) and 71, 73, 75, 79 (Part B); `README.md` lines 192, 308 | The pass reworded cell 1 to "`bond_valuation` (the pre-work app, and Day 1's module)" but these cells still say "Day 1's function", "the Day 1 habit of typing `coupon=50`", "the annuity formula from Day 1", "the check Day 1 recommended", "as on Day 1". Plan C.1 puts the bond function in the app; FM_intro notebook 6 section 4 is not taught on Day 1. Cell 38 (in class) rests the check on "Day 1's `bond_valuation(50, 0.06, 10, 1000)` ... gives 926.40" | Once the Day 1 team has settled where `bond_valuation` lives, make these cells say the same as cell 1. Part of S1 |
| M2 | Minor | FM_momentum | `ai_session/AI_3_delegating_to_an_agent.ipynb` cells 26 and 35 | Stored outputs come from a run with two instructor files (`profit_taking_sells_everything.py`, `profit_taking_good.py`) that are in fm_labs, not in the repository. A fresh run from the public repository gives "FFFFF" and "Nothing to compare yet". The prose above each cell says so. With the two fm_labs files copied in, the stored outputs are reproduced exactly (tested) | None needed. Keep the fm_labs sample files in step with these outputs |
| M3 | Minor | fm_labs | `FM_intro_lab08_sol.ipynb` cells 13, 15, 19, 21 | The repaired solution now stores outputs, four of them a `Pandas4Warning` (inplace `set_index`) with a machine path `/tmp/ipykernel_24411/...`. Private repository; the README mentions the warnings | Day 1 team: replace `set_index(..., inplace=True)` and re-execute, or clear the stderr outputs |
| M4 | Minor | FM_momentum | Working tree only: `output/build_report.json` | An ignored, untracked leftover in the original working tree. Git will not commit it | Delete it |
| M5 | Minor | FM_momentum | `1_time_series_pandas.ipynb` "Your turn" cells | Exercises are bold paragraphs ("**Exercise 1.**") where every other notebook of the five days uses "### Exercise n" headings. Not from the cross-day pass | Make them headings when the notebook is next edited |
| M6 | Minor | FM_momentum, FM_equity_research | `Assessment/assignment.ipynb`; `task_sheet.ipynb` cell 2 | Assignment: 4 em dashes, headings "Part A: Core Task", "Part B: Extensions" (clash with the course's Part A / Part B), presentation date 15 February 2026. Task sheet: a box "for the owner to accept or replace" in a public file. Both left alone under C23 | Fix when the assessments are redone |
| M7 | Minor | FM_yield_curve, FM_momentum | `FM_yield_curve/3_inheritance_bills_and_bonds.ipynb` cell 48 (Part A); `FM_momentum/4_cross_sectional_momentum.ipynb` cell 64 (Part B) | "Day 2 has an example that ... tries a grid of values": true, but it is Day 2 notebook 3, G1 (after class). "what Day 2 taught: wrap the request in `try`, fall back to a copy": Day 2 notebook 4, Part B. Neither is relied on | Say "Day 2's Going further" in both, as cell 60 of the momentum notebook now does |
| M8 | Minor | All five | `CONTENT_REVIEW.md`, "How the rewrite was checked" | Accurate as written (test counts, tools and "Not checked" lists all confirmed), but none mentions the cross-day consistency pass or this verification | Add one line to each: cross-day pass, wording and pointers only, verified |
| M9 | Minor | FM_yield_curve, FM_momentum, FM_portfolio_optimisation, FM_options | AI sessions 3, 4 and 5; repository roots | `AI_USE.md` exists only in FM_equity_research. Sessions 3, 4 and 5 say "create it if it is not there". Session 2 has no disclosure step in a file | Optional: ship the same three-line `AI_USE.md` in all five |
| M10 | Minor | FM_momentum, FM_portfolio_optimisation, FM_options | Repository roots | No `CODEOWNERS` (FM_equity_research has `.github/CODEOWNERS`, FM_yield_curve has it at the root). Item 20 of the owner list | Owner decision |
| M11 | Minor | fm_labs | `test.txt`, `test2.txt`, `test3.txt`; `FM_intro_lab08.ipynb` | Leftover files, already on the owner list (item 21). Lab 08 keeps its old style (empty cells, an emoji) and is the Day 1 team's | Owner and Day 1 team |

## Commit notes (not problems)

- FM_yield_curve: `pytest.ini` is untracked and replaces the `[tool.pytest.ini_options]` block
  removed from `pyproject.toml`. Add it in the same commit.
- fm_labs: `instructor/README.md` and `retired_fm_intro_labs/README.md` are untracked; the twelve
  retired labs are staged renames (R100).
- After pushing Day 3, create tag `v1.0.0` (S2).

---

## 1. The cross-day pass changed only what it should

Script: `scripts/celldiff.py` (cell by cell against HEAD, source, outputs, metadata) and
`scripts/worddiff.py` (changed words and changed numbers). Listings: `out/celldiff_<repo>.txt`,
`out/worddiff.txt`.

### Notebooks, five public repositories

60 cells changed in 20 notebooks. **Every one is a markdown cell. No code cell, no stored output,
no cell metadata, no notebook metadata and no cell count changed.** No exercise or solution text
changed.

| Repository | Notebook | Cells | What changed |
|---|---|---|---|
| FM_equity_research | 1 | 48 | Quotation marks removed from a quoted Day 1 sentence |
| | 2 | 1 | Prerequisites split: dictionaries, functions, `None` to the pre-work app; docstrings and modules to Day 1 |
| | 5 | 0, 1, 11, 20, 29 | FM_intro guide file names replaced by "the fpdf2 guides ... team exercise folder"; "as on Day 1" dropped for list repetition |
| | 6 | 1, 92, 129 | Same for the guides, with a link; "On Day 1 your team wrote `EAR_generator.ipynb`" becomes "In the team exercise of Day 1"; the Day 3 pointer reworded (Day 3 "starts from the line `class ReportPDF(FPDF):`") |
| | AI_1 | 12 | "the dropdown" becomes "the agents dropdown" (the wording of plan E.1) |
| FM_yield_curve | 1 | 0, 1, 4, 6, 25, 30, 33, 48, 52, 91, 93, 136, 154, 162 | "Day 1 notebook N, section M" becomes "the pre-work app", "the pre-work" or plain "Day 1"; `0.1 + 0.2` named as the pre-work example |
| | 2 | 1, 10, 30, 52, 68, 70, 97 | Same |
| | 3 | 1, 29, 38, 87, 118 | Same; `finance_tools.py` no longer named |
| | 4 | 1, 80, 91, 108 | Same |
| | 5 | 1, 30, 69 | Same |
| | AI_2 | 1, 4, 48 | Same; the terminal attributed to the pre-work app |
| FM_momentum | 1 | 31 | "Days 5 and 6" becomes "the material of Days 5 and 6" (log returns are after class there) |
| | 2 | 1 | The example `prices[prices["AAPL"] > 193]` removed from a Day 1 pointer |
| | 4 | 1, 12, 60 | The polite web request now "Day 2's Going further (its notebook 4)"; sets attributed to the pre-work |
| | AI_3 | 11 | One sentence added linking the template to Day 2's five parts |
| FM_portfolio_optimisation | 4 | 111 | "Day 6 also uses" becomes "Day 6's after-class material also uses" |
| | AI_4 | 12 | "the default permission level" gains its name, **Manual** (plan E.1) |
| FM_options | 1 | 71 | List comprehension attributed to the pre-work |
| | 2 | 1, 46 | `for` and `range` to the pre-work app; two-dimensional arrays "Days 1 and 5"; `0.1 + 0.2` |
| | 3 | 42, 79 | `_` attributed to Day 5; "you met `*` at a call on Day 1" removed |

Numbers that changed inside these cells are all pointer numbers or the literal `0.1 + 0.2`; one
example value (`193`) was removed with its example. No finance number changed.

### Other files, five public repositories

| File | Repositories | Change | Class |
|---|---|---|---|
| `README.md` | All five | New "The six days" table; shared pre-work line with the app's public address; Day 1 line reworded; AI policy paragraph split from the "Today's AI session" paragraph; "Git ignores it there"; Codespace start-up sentence; glossary introduction; glossary rows aligned (basis point, standard error, in-sample and out-of-sample, specification); "The modules, tests and tools"; "MIT." | Wording |
| `.gitignore` | All five | Comments, and `*_lab[0-9]*.ipynb` ignored in all five (was only in FM_options) | Configuration, intended |
| `pytest.ini` | All five (new in FM_yield_curve) | Same comment and layout. Day 2 keeps `pythonpath = . tests`, which its tests need | Configuration |
| `pyproject.toml` | FM_yield_curve | The pytest block removed (moved to `pytest.ini`) | Configuration. Tests pass; `pip install` of the package tested |
| `requirements.txt` | All five | Header and "Core" comments aligned; FM_yield_curve gains `yfinance>=1.0` so the core block is the same everywhere | Configuration. Clean installs pass |
| `data/README.md` | FM_equity_research, FM_momentum | "for the course owner to confirm" replaced by advice to readers to check the provider's terms | Wording. The open question is kept privately (owner list item 17) |
| `CONTENT_REVIEW.md` | FM_yield_curve, FM_momentum | The name of the private repository removed (17 places); E1 row updated for yfinance; one line on data terms | Wording |
| `tools/check_pointers.py` | FM_yield_curve, FM_momentum, FM_portfolio_optimisation | Docstring example only | Wording |

No module (`.py` used by notebooks), test or data file changed in any public repository.

### fm_labs

| File | Change | Class |
|---|---|---|
| Seven participant labs and seven solutions (Days 2 to 6) | One markdown cell each: "Where this file goes" reworded; Day 2 timing line reworded; Day 4 "`for` loops ...: the pre-work app" | Wording. No code, no output |
| `FM_intro_lab08.ipynb` | Title and closing line: "Day 1 Lab 1" | Wording |
| `FM_intro_lab08_sol.ipynb` | Title; code cell 1 gains `import os` and `os.makedirs("output", exist_ok=True)`; ten code cells now have stored outputs (they had none); `language_info.version` 3.8.0 to 3.13.18 | **Code and outputs, as described in the task (the repair).** No other code changed |
| Labs 02 to 07 and solutions | Moved to `retired_fm_intro_labs/` | Blob hashes of all 12 files equal HEAD, in the index and on disk |
| `README.md`, `instructor/README.md`, `retired_fm_intro_labs/README.md`, three instructor notes | New or reworded | Documentation |

## 2. Clean install and full run

Per repository: fresh Python 3.13 venv from the copy's `requirements.txt` plus `jupyter nbconvert
ipykernel pytest`; matplotlib's packaged `matplotlibrc`; the copy holds only tracked and
unignored files. A second venv per repository with `requirements.txt` alone was used to repeat the
tests.

| Repository | Install | `pytest` | `pytest -W error` | Tests, requirements only | `check_pointers.py` | `check_in_class_path.py` | Fresh run against stored outputs |
|---|---|---|---|---|---|---|---|
| FM_equity_research | ok | 58 passed | 58 passed | 58 passed | 486 checked, 0 to look at | 13 ok (6 whole, 5 Part A; notebook 5 has no Part A; AI_1 both) | 331 code cells (318 in the six notebooks, 13 in AI_1), 0 differ. `check_expected_values.py`: 338 passed |
| FM_yield_curve | ok | 119 passed | 119 passed | 119 passed | 592, 0 | 14 ok | 319 code cells; differences only in memory addresses (2 cells), pytest timings and the temp path in AI_2 |
| FM_momentum | ok | 55 passed | 55 passed | 55 passed | 649, 0 | 16 ok | 256 code cells in the seven notebooks, 0 differ. AI_3: see M2. `Assessment/assignment.ipynb` runs |
| FM_portfolio_optimisation | ok | 36 passed | 36 passed | 36 passed | 439, 0 | 10 ok | 188 code cells in the four notebooks, 0 differ. AI_4: timings, a function address and the temp path only |
| FM_options | ok | 162 passed, 27 skipped | same | same | 1051, 0 | 17 ok (9 whole, 6 Part A, AI_5 both) | 304 code cells in notebooks 1 to 6, 8 and 9: 0 differ, including the machine learning notebook to the last digit. Notebook 7: below |

Installed versions equal the "Last tested" lines: numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2,
scipy 1.18.1, yfinance 1.9.0, pytest 9.2.0, fpdf2 2.9.0, openpyxl 3.1.5, scikit-learn 1.10.0,
seaborn 0.13.2.

No error outside cells tagged `raises-exception`. No warning in any fresh or stored output of the
public notebooks. Stored outputs show `/workspaces/<repo>/...` in three AI-session and one
notebook cell: that is the Codespace path, put there on purpose, not a machine path.

The tools cover every numbered notebook and every AI session. They do not cover
`task_sheet.ipynb` (no code) and `Assessment/assignment.ipynb`; I ran both.

Static import check: every third-party import in the notebooks and modules is in that
repository's `requirements.txt`. `nbconvert`/`nbformat` (maintainer tools) and `xlsxwriter`
(`tools/build_data.py` in Day 2) are maintainer-only and documented as such.

**Day 6 notebook 7, both ways.**

- Without the Day 3 package (the default install): runs whole; `CURVE_AVAILABLE: False`; the
  flat rate of 4.90% is used; curve-only cells print "skipped: needs the Day 3 package". 11 of 23
  code cells differ from the stored outputs, as the notebook says they will.
- With the Day 3 package installed from a copy of `/home/user/FM_yield_curve` (`pip install <path>`):
  `fm-yield-curve` installs, `curve_classes_and_functions` imports from site-packages,
  **all 23 code cells reproduce the stored outputs exactly**, and `pytest` gives 189 passed with
  warnings as errors.
- The install from GitHub at tag `v1.0.0` could not be tested: the tag does not exist (S2).
- The curve file is byte-identical in the two repositories.

## 3. Labs

Each lab was copied into the top folder of a fresh copy of its day repository and executed from a
fresh kernel with that day's venv. Lab 08 was run in an empty folder with `sample_data_lab8/`
beside it. Log: `out/labs.log`.

| Lab | Title | Solution run | Participant version |
|---|---|---|---|
| `FM_intro_lab08` | Day 1 Lab 1: NumPy, pandas and Matplotlib | No error; 10 cells with output; differs only in the temp path of four warnings (M3); writes six CSV files to `output/` | 12 empty code cells, no outputs, no solution lines |
| `FM_equity_research_lab01` | Day 2 Lab 1: a bear case for Kurrajong, from inputs to report | 16 of 16 outputs reproduced exactly; writes the report PDF, workbook and chart to `output/` | No outputs stored; runs with no error; prints "Step n: not finished yet" |
| `FM_yield_curve_lab01` | Day 3 Lab 1: a corporate bond class | Reproduced exactly | Runs, no error |
| `FM_yield_curve_lab02` | Day 3 Lab 2 (extension): forward bank bills in the bootstrap | Reproduced exactly | Runs, no error |
| `FM_yield_curve_lab03` | Day 3 Lab 3 (extension): hedging with the instruments on the curve | Reproduced exactly | Runs, no error |
| `FM_momentum_lab01` | Day 4 Lab 1: buying the dip | Reproduced exactly | Runs, no error |
| `FM_portfolio_optimisation_lab01` | Day 5 Lab 1: does a diversifier earn its place? | Reproduced exactly | Runs, no error |
| `FM_options_lab01` | Day 6 Lab 1: Monte Carlo reproduces Black-Scholes | Reproduced exactly | Runs, no error |

- Titles follow "Day N Lab k"; solutions add "(solution)".
- Participant versions: no stored outputs and no execution counts in any. Solution-only code lines
  number 72 to 269 per lab; the few that also appear in participant markdown are given hints
  (for example the terminal-price formula in Day 6, `super().__init__(` in Day 3). The Day 5 lab
  has four collapsed "Expected result" boxes with numbers to check against, no code.
- The clock times and minutes in each lab's first cell agree with the public run sheets and the
  fm_labs README table (Day 2 14:19 and 15:15, 38; Day 3 13:30, 35; Day 4 13:30, 40; Day 5 13:51,
  45; Day 6 11:55, 30).
- Retired labs 02 to 07: moved, not altered (12 blob hashes equal HEAD). None is left at the top level.

## 4. Cross-day truth

Script `scripts/xptr.py` extracted 892 mentions of another day, another repository, the pre-work
or a relative day word (`out/xptr_all.txt`). Each pointer to Days 2 to 6 was read and its target
searched for in the target repository with `scripts/nbg.py`, which reports whether a hit is in
Part A or Part B.

### 4.1 Pointers between Days 2 and 6: no false or stale pointer found

Every notebook file name used across repositories exists (Day 6 names four Day 3 notebooks; all
exist under those names). Claims checked, with where the target is:

| Claim (made in) | Target | Result |
|---|---|---|
| `assert`, `raise`, `np.isclose`, `np.allclose` from Day 2 (Days 3, 4, 5, 6) | Day 2 notebooks 1 to 3, Part A | True |
| Adjusted against unadjusted closes; date index and `loc` by date; square-root annualising; sample standard deviation; `resample` (Days 4, 5, 6) | Day 2 notebook 1, Part A, sections 1 to 7 (section 7 is 3 minutes at 10:21) | True |
| Rolling windows: "Day 4 teaches rolling windows in class" (Day 2); "the Day 2 material gives a first look at `rolling`" (Day 6) | Day 4 notebook 1 Part A; Day 2 notebook 1 Part B | True, and worded for Part B |
| The polite web request is in "Day 2's Going further (its notebook 4)" (Day 4) | Day 2 notebook 4, Part B | True |
| `ReportPDF(FPDF)` is where Day 3 starts (Day 2); Day 2 "used that class without explaining" (Day 3) | Day 3 notebook 2 cell 0; Day 2 notebook 6 sections 1 and 3 are in class at 14:11 | True |
| `dcf.present_value(cash_flows, rate)`; the DCF (Days 3, 5) | Day 2 notebook 3, Part A | True |
| Five-part specification; checks before asking (Days 3, 4, 6) | AI_1, Part A | True |
| `brentq` found a bond's yield; `zip`; continuous compounding; discount factors; days over 365; interpolation of discount factors; flat before the first node and an error beyond the last (Days 4, 5, 6) | Day 3 notebook 1 sections 3 to 8, notebook 3 section 4, notebook 4 section 1: all Part A | True |
| "The yield curve you built on Day 3"; curve from Reserve Bank data (Day 6) | Day 3 notebook 5, sections 1 to 6, Part A | True |
| `ZeroCurve` with `add_zero_rate`, `add_discount_factor`, `get_discount_factor` (Day 6) | `curve_classes_and_functions.py` | All three exist |
| Duration; a bond's price falls when yields rise; Silicon Valley Bank (Day 5) | Day 3 notebook 6, sections 1 to 4, Part A | True |
| `pytest`; "a test you have never seen fail"; error during collection; instruction file; three parts of an agent; the instructor drove an agent (Days 4, 5, 6) | AI_2 Part A, sections 1 to 5 | True |
| `shift`, `rolling`, `axis=1`, `fig, ax`, log returns add, 252 days, kept first empty row (Days 5, 6) | Day 4 notebook 1, Part A | True |
| Look-ahead bias, survivorship bias, short selling (Day 5) | Day 4 notebooks 2, 3, 4, Part A | True |
| CAGR and its `252 / n` convention; Sharpe ratio with `risk_free_rate`; drawdown (Day 5) | Day 4 notebook 6, Part A | True |
| "On Day 4 you fitted a straight line to pairs of returns, and its slope was beta"; each day's market return with the share's return (Day 6 notebooks 6 and 9, in class) | Day 4 notebook 7, sections 1 to 3, Part A, 14:32 (`stats.linregress(pair["market"], pair["share"])`) | True |
| Break-even cost with `brentq` is "the Day 4 material" (Days 3, 5) | Day 4 notebook 6, G3, Part B | True, and worded for Part B |
| Two panels with `plt.subplots(1, 2)` "Day 4" (Days 5, 6) | Day 4 teaches `fig, ax` in Part A; two panels are Part B. Day 6 notebook 1 section 3 re-teaches panels | True; each use carries its own reminder |
| Branch before delegating; `git status`, `git diff`, `git restore`; "You are the loop"; review checklists of Days 4 and 5 (Days 5, 6) | AI_3 Part A; `REVIEW_CHECKLIST.md` in both | True |
| `axis=` treated properly; broadcasting; two-dimensional arrays; `_` for an unused value (Days 4, 6) | Day 5 notebook 1 section 6, notebook 2 section 4, Part A | True |
| BHP 20.92% mean, 27.94% volatility, 17.01% mean log return, 2016 to 2025 (Day 6 notebook 4) | Day 5 notebook 1 (20.92 and 27.94 in Part A, 17.01 in G3) | Numbers agree; Day 6 says "the Day 5 material" |
| In-sample against out-of-sample; "portfolios that looked best on the data they were chosen on" (Day 6 notebook 9, in class) | Day 5 notebook 4, sections 2 to 4, Part A | True |
| Day 6 uses implied volatility with `scipy.optimize`, Monte Carlo with `default_rng`; "Day 6's after-class material" uses the mean and growth gap (Days 3, 5) | Day 6 notebooks 5 and 6 Part A; notebook 4 after class | True |
| Day 6 holds a byte-for-byte copy of the curve file (Day 3) | Compared | Identical |

Two pointers are true but vaguer than they could be: M7.

### 4.2 Prerequisites and opening quizzes

"Before the day" in each README was checked line by line against the earlier days' Part A: every
item is taught in class on the day named (table above). The quiz topics are in the instructor
notes; each is Part A content of the day before:

- Day 3 quiz (adjusted close, the currency trap, terminal value, `assert`, a specification): Day 2
  notebooks 1 to 3 and AI_1, all in class.
- Day 4 quiz (`self`, what a child class inherits, what `brentq` needs, what a bootstrapped curve
  must reprice): Day 3 notebooks 2, 3 and 5, in class.
- Day 5 quiz (the one-day lag, survivorship bias, drawdown, beta, checking an agent's work): Day 4
  notebooks 2, 4, 6, 7 and AI_3, in class.
- Day 6 quiz (`minimize`, in-sample against out-of-sample, why the best past portfolio
  disappointed): Day 5 notebooks 3 and 4, in class.
- Day 2 quiz (`read_csv`, `loc`, `pct_change`, importing a module, a Git branch): matches plan C.2
  for Day 1; not checked against Day 1 itself.

### 4.3 What Days 2 to 6 now assume of the pre-work app and of Day 1 (for the rework session)

Checked against plan C.1 and C.3 only. At topic level the split is consistent with the plan.

**From the pre-work app** (named as "the pre-work app" or "the pre-work"): functions with
defaults, `return`, `None`; `for` loops and `range`; lists, slicing, tuples and tuple unpacking in
a `for` loop; dictionaries, missing keys, `.get(key, 0)`, `.items()`, `in`; sets and set
difference; list comprehensions; f-string formats such as `:,.1f` and `:.1%`; `str.replace`,
`startswith`; `math.exp` and `math.log`; compounding with `(1 + rate) ** years`; **the example
`0.1 + 0.2`** for inexact floats (named in six cells of Days 3 and 6); pricing a bond by
discounting; the terminal; Git basics (commit, branch, `git status`).

**From Day 1 in class**: notebooks and the kernel-state rule; scope of a name; docstrings and
`help()`; writing and importing your own module, the first import form, `importlib.reload`;
`with open(...)`, paths, an output folder; `pd.read_csv` with `index_col` and `parse_dates`,
`head()`, `loc` and `iloc` (a `loc` slice includes both ends), boolean filters, `isna().sum()`,
`ffill()`, `pct_change`, `.mean()`, `.std()` (sample, `ddof=1`), `corr()`, `groupby`,
`sort_values`, `to_csv`, `pd.concat`, building a DataFrame from a dictionary; NumPy arrays and
slices, `np.linspace`, `np.dot`, `np.random.default_rng(seed)`, `np.log`; `plt.plot`,
`plt.axhline`, `plt.hist`, labels, `savefig`, rebasing to 100; annualising with `sqrt(252)` (the
one-line version) and 252 trading days; `requests.get`, `response.json()`, query parameters,
`raise_for_status`, `try` and `except` with a named error; keys in `.env`; yfinance, the `.AX`
suffix, the fall-back to a saved file; `strftime`; reading the last line of a traceback; pull
requests and the team exercise.

**Specifics that will break if Day 1 changes them:**

| Assumed | Where | In class there? |
|---|---|---|
| `black_scholes_call(S, K, T, r, sigma)` returns `(price, delta)`; the Day 1 example (share 100, strike 95, one year) gives 13.35 and delta 0.728; "the four assumptions you met on Day 1"; the deep in and out of the money checks; "Day 1 called `norm.cdf`"; the Day 1 function uses `math.log`, `math.sqrt`; "the put in the Day 1 exercises returned the price only"; "an exercise in the Day 1 material handed you parity as a formula" | Day 6 notebooks 1, 2, 3 (cells 6 to 12, 25 to 30, 50 to 59) and `tests/test_black_scholes.py` | Yes: notebook 3 sections 1 to 8, 10:45 to 11:29. Day 6's own code asserts 13.35 and 0.728, so the notebooks run whatever Day 1 does; the sentences are what would become false |
| `bond_valuation(50, 0.06, 10, 1000)` gives 926.40; the coupon is a dollar amount there; an `if rate == 0` branch; the annuity formula; "a bond priced at its coupon rate is at par" | Day 3 notebook 3 (M1) and README | Cell 38 is in class |
| The team exercise's `build_report(ticker, commentary_text, chart_path)`; the fpdf2 guides at `git_via_terminal/exercise_equity_research_with_git` | Day 2 notebook 6 cell 1, notebook 5, README (two links) | Read at 14:11; the guides are after class |
| "Day 1 mentions log returns and the `sqrt(252)` rule"; "the log returns that Day 1 mentioned" | Day 6 notebook 4 (after class); Day 3 notebook 1 cell 33 (in class) | One in class |
| The app's public address `https://howesrichard.github.io/FM_intro/python_basics_app/` | All five READMEs | Not fetched |

### 4.4 The AI strand as one progression

Read: the opening, "Before you start", recap and "Next" of the five sessions.

| Session | Says of earlier sessions | Says of the next | Agrees with the neighbour? |
|---|---|---|---|
| 1 (Day 2) specify and verify | None | Day 3: "the checks become tests in a file that one command runs, and you give the assistant the context it needs" | Yes: AI_2 sections 1 to 4 |
| 2 (Day 3) tests first, and context | Day 2: a specification, `assert` lines decided beforehand | Day 4: "you drive an agent yourself"; section 5 "Tomorrow you do" | Yes: AI_3 exercise A |
| 3 (Day 4) delegating to an agent | Day 2 specification; Day 3 test before code and the instructor's agent demonstration; three parts of an agent; the instruction file | Day 5: "you ask for a plan before any code, and edit it" | Yes: AI_4 exercise A |
| 4 (Day 5) plan, then review | Day 3 tests first; Day 4 delegation with a written specification; `git status`, `git diff`, `git restore` | Day 6: the last session, a delegation "from start to finish without a script" | Yes: AI_5 section 2 |
| 5 (Day 6) capstone | Days 2, 3, 4 and 5 in one sentence each; follows the machine learning notebook, "which ended on why a language model can be fluent and wrong" | Course close at 16:45 | Yes: notebook 9 section 10; README run sheet |

Session numbers, file names (`AI_1` to `AI_5`), README names and clock times agree. Product names
used (Ask, Plan, Agent, the agents dropdown, Manual, Assisted, Allow all,
`.github/copilot-instructions.md`) are the ones plan E.1 records as checked in documentation.
Permission wording is the same in sessions 3 and 4 ("Manual"). Each session has a path without
Copilot.

## 5. Consistency

| Item | Result |
|---|---|
| README section order | Identical in all five: The six days, Before the day, What you will be able to do, Run sheet, Contents, (assessed task, Days 2 and 4), The lab, The AI session, Using AI assistants, Getting started in a Codespace, Data, The modules, tests and tools, Getting help, Glossary additions, Renamed in the six-day refit, Licence. Day 3 adds "Using these classes from another repository" |
| AI policy paragraph | Byte-identical in all five (MD5 `d1d4f824...`). Each is followed by its own "Today's AI session" paragraph |
| Six-day table and links | Identical once the bold on "today" is removed |
| Pre-work line | Identical in all five |
| "Getting started in a Codespace" | Identical steps; Day 6 says "a few minutes" where the others say "a minute or two" (scikit-learn), and adds two paragraphs |
| Glossary | Same introduction in all five. Terms defined on more than one day: basis point (Days 3, 4) identical; in-sample and out-of-sample (Days 4, 5) identical; standard error (Days 4, 6) same first sentence, Day 6 adds the Monte Carlo case; specification (Days 2, 4) same first sentence, Day 4 adds the agent's four parts; Sharpe ratio (Days 4, 5) consistent, Day 5 states the difference (expected returns, 2.0% risk-free rate) |
| "week" wording | No course-week wording survives outside the assessment files and the quoted findings. Remaining hits are calendar weeks ("52-week range", "about four weeks", "one week") |
| Heading style | "# Part A: In class" and "# Part B: Going further (after class)" exactly, in every numbered notebook and AI session. Exceptions by design: Day 2 notebook 5 (Part B only), Day 6 notebooks 4, 7, 8 (after class as a whole). "In class today: N minutes" in each notebook equals the README contents table |
| `devcontainer.json` | Identical apart from the name. No Copilot extension listed (on the "instructor to confirm" list) |
| `.gitignore` | Identical in four; Day 3 adds `*.egg-info/` and `build/` for its package |
| `pytest.ini` | Identical in four; Day 2 adds `tests` to `pythonpath` |
| `requirements.txt` core block | Identical in all five |
| `LICENSE` and licence line | Identical |

## 6. Public exposure and hygiene, five public repositories

Scanned: every tracked or unignored file.

| Check | Result |
|---|---|
| Names of solution files, the private repository, instructor or private notes | None. `fm_labs`, `_sol`, `INSTRUCTOR_NOTES`, `private_notes`: no hit in any file, CONTENT_REVIEW included |
| Branches or commits holding answers, or how to recover them | None. No commit hash, no old-branch name |
| Lab or solution files | None. Each README says the instructor distributes the lab. Day 4 AI_3 names two instructor-supplied sample files (M2) |
| Secrets | No key-like string. The only 32-character hex strings are three MD5 checksums of data files in `FM_options/tools/build_data.py`. No `.env` file |
| Machine paths in outputs or metadata | None. `/workspaces/<repo>/` appears in four cells on purpose |
| nbformat | All 37 notebooks valid; kernelspec `python3`; no stray notebook metadata. `3_momentum_evidence.ipynb` carries slideshow cell metadata by design |
| Untagged error outputs | None |
| Unexecuted code cells | Only `Assessment/assignment.ipynb` (11 of 11), a brief |
| Files over 1 MB | `FM_momentum/data/ndx_prices.csv` 1.97 MB; `FM_options/data/spx_option_chain_2025-01-29.csv` 1.96 MB |
| Em dashes | Only `FM_momentum/Assessment/assignment.ipynb` (4) (M6) |
| Stray files | Nothing tracked or unignored under `output/`. One ignored leftover in the FM_momentum working tree (M4) |

fm_labs: the run sheets in `instructor/DayN_INSTRUCTOR_NOTES.md` were compared with the public
READMEs by script (`scripts/runsheet.py`). Both run 09:00 to 17:00 with no clock gap other than
the breaks. Days 3 and 4: every time and minute identical. Days 2, 5 and 6: the instructor sheet
splits some public rows into two or three (for example 10:45, 15 public is 10:45, 12 and 10:57, 3)
and the boundaries agree. Totals by activity in `instructor/README.md` equal my count from the
public sheets (hands-on, lab, AI session, time in hand, 390 in all).

## 7. Status tables

| Repository | Finding IDs in the findings sections | IDs in "Status after the rewrite" | Missing | Summary line |
|---|---|---|---|---|
| FM_equity_research | 71 (E19, G17, S7, P17, X11) and decisions D1 to D16 | 87 | None | 74 done, 3 done differently, 10 owner to confirm |
| FM_yield_curve | 96 (E23, G20, S9, P22, X22) | 96, and a separate table of 14 decisions | None | 88 done, 8 done differently |
| FM_momentum | 75 (E30, G15, S6, P12, X12) | 75 | None | 62 done, 1 differently, 11 owner, 1 not applicable |
| FM_portfolio_optimisation | 52 (E13, G13, S5, P10, X11) | 52 | None | 46 done, 1 differently, 5 not applicable |
| FM_options | 70 (E21, G17, S6, P13, X13) and D1 to D9 | 79 | None | 67 done, 2 differently, 1 not applicable |

The F-numbered rows further down each file are the source-ID maps of the finance reviews, not
merged findings; each maps to an E, G, S, P or X row.

"How the rewrite was checked": the test counts (58, 119, 55, 36, 189 or 162 with 27 skipped), the
338 expected-value checks, the pointer and in-class tools and the "Not checked" lists are all as
I found them. Day 3 states plainly that its last step had no independent round (S4). None records
the cross-day pass (M8).

## 8. Summary facts for the owner

### Per day

In-class minutes are from the public run sheets (390 a day, 09:00 to 17:00 less lunch and two
breaks). The lecture and walk-through split is the instructor notes'; the other columns I counted.

| Day | Opening, briefing, close | Lecture | Walk-through | Hands-on | Lab | AI session | Machine learning | In hand | Real slack (verifier) | Tests | Notebooks | Hands-on slots on the run sheet | Exercises in class / after |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 43 | 19 | 154 | 46 | 38 | 55 | | 35 | about 30 | 58 (and 338 value checks) | 6, AI session, task sheet | 10 | 7 / 28 |
| 3 | 30 | 26 | 164 | 47 | 35 | 60 | | 28 | about 20, builder's figure (S4) | 119 | 6, AI session | 8 | 7 / 30 |
| 4 | 37 | 30 | 154 | 39 | 40 | 55 | | 35 | about 25 | 55 | 7, AI session, assignment | 8 | 7 / 31 |
| 5 | 30 | 33 | 141 | 52 | 45 | 52 | | 37 | about 23 to 25 | 36 | 4, AI session | 9 | 6 / 18 |
| 6 | 30 | 45 | 107 | 37 | 30 | 44 | 61 (13 hands-on) | 36 | about 25 | 189 (162 without the Day 3 package) | 9, AI session | 10 | 3 / 41 |

Total tests: 457. Notebooks: 32 numbered, 5 AI sessions, 2 assessment briefs. Labs: 8 with
solutions (Day 1: 1, Day 2: 1, Day 3: 3 of which 2 are optional, Days 4 to 6: 1 each), 6 retired.

### Still open, de-duplicated

The consolidated list is `fm_labs/instructor/README.md`. In short:

**Instructor to confirm, in one Copilot dry run on a fresh Codespace with a participant-level
account:** Ask, Plan and Agent appear; the extension names for `devcontainer.json`; request
allowance and models; the plan's terms on prompts and files; how a file is attached and whether
the open file is attached unasked; whether Ask with nothing attached reads the repository or the
web; where a response lists what it used; whether `.github/copilot-instructions.md` is picked up;
where the permission level shows and what runs without asking under Manual; how agent edits are
shown and undone; whether an agent finds files in the ignored `output/`; how a plan passes from
Plan to Agent; how long one delegation takes (4, 6 and 5 minutes allowed); whether Git commits in
a new Codespace without asking for a name and email.

**Owner:**

1. Revoke the NewsAPI keys in the public history of FM_equity_research and FM_momentum (S3).
2. The two assessed tasks, to be redone: dates, team size, weights, allocation, the open points in
   `task_sheet.ipynb` section 3 and A to K at the end of FM_momentum's `CONTENT_REVIEW.md`; the
   assignment still shows 15 February 2026.
3. Whether teams may reuse course modules in assessed work, and how that is marked.
4. One form of AI disclosure (`AI_USE.md` or the task sheet's table).
5. Wording of the report disclaimer in FM_equity_research.
6. How participants receive labs, when solutions are released, whether the two Day 3 extension
   labs are offered, whether Git keeps ignoring lab files.
7. Whether any lab is assessed (Day 4 Lab 1 was in doubt; retired lab 02 gives marks).
8. Copilot plan, administration and who does the dry run.
9. The clock and staffing assumption (one instructor and one assistant for 20 to 25).
10. How pre-work completion is checked, and what happens without it.
11. Day 1: whether `FM_intro_lab08` stays as Day 1 Lab 1; and S1.
12. The Day 3 curve on Day 6 is after class (C16): accept, or restore an 8-minute demonstration.
13. Create tag `v1.0.0` of FM_yield_curve (S2).
14. scikit-learn pinned at 1.10.0 as a new library on Day 6.
15. A fourth cleaning filter in `option_chain.py`: not added.
16. The deleted spreadsheet `Monte & Black Scholes.xlsx`.
17. Terms of use of the redistributed data (Yahoo Finance, Wikipedia, Kenneth R. French, Reserve
    Bank of Australia, the S&P 500 option chain whose source is not recorded).
18. Old branches in the public repositories.
19. Review reports in public FM_intro that name files, branches and commits with old keys and
    solutions.
20. `CODEOWNERS` missing in three repositories.
21. fm_labs: the branch `sami/momentum/lab-solutions`; `test.txt`, `test2.txt`, `test3.txt`.
22. From `COURSE_DECISIONS.md`, not on the instructor list: the source of the image used with the
    Day 2 commentary (D12), and the dates, links and tutor names "to be supplied through the LMS"
    in the task sheet (D4).

### What nobody has tested

- A real Codespace: the devcontainer build and `postCreateCommand`, the kernel picker, upload of a lab.
- GitHub Copilot itself. Every product fact comes from documentation read on 24 December 2026.
- Timings with a class. No day has been taught in this form. Day 3's final slack has no independent
  estimate (S4).
- Live downloads: yfinance, the Wikipedia table, the Reserve Bank files. Every notebook was run on
  its committed snapshot, with the live switch off. `tools/build_data.py` was not rerun in any repository.
- `pip install` of FM_yield_curve from GitHub at the tag (the tag does not exist). Tested from a
  local copy only.
- Python versions other than 3.13; Windows or macOS outside a Codespace.
- The pre-work app and Day 1 against the pointers of Days 2 to 6 (S1). The public links (the app's
  address, the FM_intro folder links) were not fetched.
- The slide export of `3_momentum_evidence.ipynb`; the ipywidgets slider of Day 5 notebook 2 as a
  live control (it runs under nbconvert).
