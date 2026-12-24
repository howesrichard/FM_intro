# Cross-course review: FM_intro plus the five later repositories

Scope: the view across all six repositories that the per-repo reviews cannot see. Baseline is the *reviewed* FM_intro (`content-review` branch). Cell numbers are 0-based.

## How this was checked

- **Read**: every cell source of every notebook, every `.py` module, README, requirements file, `.gitignore`, licence and CODEOWNERS in `FM_yield_curve`, `FM_momentum`, `FM_equity_research`, `FM_options` (including `archive/`) and `FM_portfolio_optimisation`. For the reviewed FM_intro: `CONTENT_REVIEW.md`, `README.md`, `requirements.txt`, `finance_tools.py`, the git READMEs in full; notebooks 0 to 9 and the exercise notebooks by heading outline plus targeted searches for each concept in the map (not every cell read line by line).
- **Ran**: `git log` and `git ls-remote` in each repo; a blobless bare clone of each origin into the scratchpad (nothing fetched into `/home/user`) to read the `2025` and other branches; `cmp` on suspected duplicate files; `pip download math` to test one requirement; a script counting cells, stored outputs and kernel metadata.
- **Not run**: no notebook in the later repos was executed by me. Every statement about runtime behaviour below is **Read only** unless marked **Ran**. The per-repo reviews are the place for execution results.
- One thing I could not see: **`FM_labs`**. Commit messages say labs were moved there ("Move labs to FM_labs repo", FM_yield_curve 2026-01-26; "removed the lab (to be moved to fm_labs", FM_options 2026-01-25), and FM_portfolio_optimisation cell 20 sends students to "Lab 11". That repository is not attached, so the hands-on practice for most weeks is outside this review (see C1).

## Summary

1. **There is a seventh repository.** Labs live in `FM_labs`, which nobody is reviewing. Three of the five later repos now contain lecture material only and no exercises at all.
2. **Recommended order**: FM_intro, FM_equity_research, FM_yield_curve, FM_momentum, FM_portfolio_optimisation, FM_options. Reasoning and evidence in section 2.
3. **The step from week 1 to anything later is large.** FM_intro ends at "load prices, compute returns, plot". The later repos assume classes and inheritance, pandas time-series methods (`shift`, `rolling`, `ewm`, date offsets), Matplotlib's `fig, ax` interface, NumPy matrix algebra and random sampling, and type hints. Only the yield-curve repo teaches the Python it introduces. Section 1 lists roughly 40 concepts used but not taught.
4. **FM_equity_research is largely a stale copy of the FM_intro capstone.** Its two fpdf guides and `commentary.txt` are byte-identical to the *pre-review* FM_intro files (**Ran**: `cmp`), so every FM_intro fix (fpdf2, deprecations, paths) is absent there. It also has a live-looking API key committed.
5. **Black-Scholes is implemented four times with three signatures**; bond pricing twice with different conventions; Nasdaq-100 scraping three times; the momentum repo's README, requirements and terminology are unrelated to FM_intro's standards.
6. **No repository other than FM_intro has a usable `requirements.txt` plus README plus exercises.** FM_yield_curve's requirements file cannot be installed (**Ran**), and its README describes a file layout that no longer exists.
7. **AI policy**: FM_intro bans AI and promises extensive use later. Only one sentence in one later repo mentions AI (FM_momentum assessment, cell 2). Nothing teaches how to use it.

---

## 1. Concept map

"Taught" means explained with an example in a teaching cell. "Used" means it appears in code a student must read or write. Repos abbreviated: INT (reviewed FM_intro), ER, YC, MOM, PO, OPT. `nb` = notebook.

### 1.1 Python concepts

| Concept | First taught | Used later (examples) | Gap? |
|---|---|---|---|
| Variables, arithmetic, f-strings basic | INT nb2 | everywhere | no |
| `if`/`for`/`while`, `range`, `break` | INT nb3 | everywhere | no |
| f-string format specs (`.2f`, `,.2f`, `.2%`) | INT nb4 s4 | YC 0_OOP c12; PO c3, c15 | no |
| Lists, tuples, dicts, sets, comprehensions, unpacking | INT nb5 | everywhere | no |
| `zip()` | **not taught** | YC `instrument_classes.py` `get_cash_flows`; YC 0_OOP c3; TVM1 c5; TVM2 c10; PO c11 | **yes** |
| `enumerate()` (incl. `start=1`) | **not taught** | YC 0_OOP c21, c25; TVM1 c3; OPT 1_gbm c15, c17; PO c11, c15 | **yes** |
| Dict comprehension | **not taught** | MOM Lab c5 | **yes** |
| Functions, defaults, keyword args, tuple return, `*args/**kwargs`, scope, docstrings | INT nb6 | everywhere | no |
| Mutable default argument (`time_points=[...]`) | not taught | OPT 1_gbm c17 (anti-pattern, unremarked) | minor |
| `_` as throwaway name | not taught | OPT 1_gbm c21; PO c7, c10 | minor |
| `x or default` idiom | not taught | PO c3 (`title or f"..."`) | minor |
| Type hints (`df: pd.DataFrame`, `-> float`) | **not taught** | MOM Lab c9, c13, c15, c16; OPT `archive/old_exotic_options` throughout | **yes** |
| `import`, aliases, own module, `importlib.reload` | INT nb6 s3, s11; nb8 s1 | YC 1_adding c10, 2_curve c2 | no |
| Installing your own repo as a package (`pyproject.toml`, `pip install git+...`) | **not taught** | YC `pyproject.toml` ("enable pip install from other repos") | **yes**, if labs rely on it |
| `try`/`except` | INT nb9 s3 | ER lecture c28 (bare `except Exception`) | no |
| `raise` statement | **not taught** (only `raise_for_status()`) | PO c10, c11, c15 | **yes** |
| `input()` | **not taught** | ER lecture c26, c28; ER API_examples c2 | **yes** (and it blocks Run All) |
| Files, `with open`, csv module | INT nb7 | ER lecture c34 | no |
| **Classes**: `class`, `__init__`, `self`, attributes, methods | YC 0_OOP c2 to c7 | YC all; PO c11, c15; MOM assessment c2 (expected); OPT 2025 project (required) | taught in YC only: order-dependent |
| Inheritance, `super().__init__()`, overriding, polymorphism, composition | YC 0_OOP c8 to c25 | YC `curve_classes_and_functions.py`; 2_curve c0 | as above |
| Private-method convention (`_name`), class constants (`self.ALPHA`) | **not taught** | PO c11, c15 | **yes** |
| `type(x).__name__` | not taught | YC 0_OOP c21 | minor |
| Getters/setters as a style (and that Python usually prefers attributes/properties) | used, not discussed | YC classes mix `bill.face_value` and `bill.get_price()` (0_OOP c12) | pedagogy gap |
| `__repr__`/`__str__` | **not taught** | YC 1_adding c18 prints a list of `Bond` objects (shows memory addresses) | **yes** |
| Decorators, `@property`, `@dataclass` | not taught | not used in current files | no (do not add unless used) |
| ANSI escape codes in `print` | not taught | YC TVM1 c3 (`\033[4m`) | remove |
| Jupyter: bare `pip install` in a code cell vs `%pip` vs terminal | INT nb0 s2.3 (`%pip`) | MOM single_window c2, rolling_window c2, Lab c2 (bare `pip install ...`); ER quick_guide (`!pip`) | inconsistent |
| Git: branch, PR, review, conflicts | INT git_via_terminal | MOM assessment checkpoints; ER task sheet | no |
| Git: branch protection rules, CODEOWNERS, private repos, collaborator invites | partly (collaborators in INT ex 5) | ER task sheet; OPT 2025 project ("branch rule... as demonstrated in our seminar") | **yes** for branch rules |

### 1.2 pandas

| Concept | First taught | Used later | Gap? |
|---|---|---|---|
| DataFrame from dict, `head/info/describe`, `read_csv`/`to_csv`, `set_index`, `loc`/`iloc`, filter, `sort_values`, `groupby`, `merge`, `ffill`, `pct_change`, `.plot()` | INT nb8 s2 | MOM, ER | no |
| `loc` date-string slice | INT nb8 | MOM | no |
| Row slicing with `df[start:end]` on a DatetimeIndex (no `.loc`) | **not taught** | MOM single_window c18, c25; rolling_window c6 | **yes** |
| `pd.Timestamp` | INT nb8 | MOM single_window c18 | no |
| `pd.DateOffset`, date arithmetic | **not taught** | MOM single_window c18, c25; rolling_window c6 | **yes** |
| `pd.to_datetime(..., utc=True)`, time zones in a date column | **not taught** (`parse_dates` only, nb9) | MOM Lab c5 (`AMD.csv` dates carry `-05:00`) | **yes** |
| `pd.to_numeric(errors="coerce")`, `rename(columns=)`, `reset_index(drop=True)`, `dropna` | `dropna` only (nb8) | MOM Lab c5 | **yes** |
| `inplace=True` | **not taught** (INT says methods return a new table) | YC 1_adding c6, c12, c14, c16; MOM single_window c15, c23, c24 | **yes**, and conflicts with INT style |
| `axis=0/1` on `drop`, `sum` | not taught for DataFrames | MOM single_window c15, c25; rolling c6 | **yes** |
| `nlargest`/`nsmallest`, `.index.tolist()`, `.squeeze()` | not taught | MOM single_window c19, c25 | **yes** |
| `isnull().values.any()` | `isna` only | MOM single_window c15 | minor |
| Building a DataFrame row by row with `.loc[label] = [...]` in a loop | partly (one row, nb8) | MOM rolling_window c10 | minor |
| `Series.hist(bins=)` | `plt.hist` (nb8) | MOM rolling_window c10 | minor |
| **`shift()`** | **not taught anywhere** | MOM assessment c9 (`position = signal.shift(1)`), marking criteria c2 | **yes, critical** |
| **`rolling().mean()`** | **not taught anywhere** | MOM assessment c1 (SMA), c14 | **yes, critical** |
| **`ewm().mean()`** | **not taught anywhere** | MOM assessment c1 (EMA, MACD), c16 | **yes, critical** |
| `cumprod()`/cumulative return ("equity curve") | **not taught anywhere** | MOM assessment c5, c18 | **yes, critical** |
| `resample` | not taught | not used in current files | no |
| yfinance `download`, two-level columns, CSV fallback | INT nb9 s5 | MOM single_window c12 (multi-ticker `["Close"]`), ER | no (INT option 1 covers it) |
| `yf.Ticker().history/.info/.financials/.balance_sheet` | `.info` briefly (nb9 s5.5) | ER lecture c28 | **yes** for statements |
| `pd.read_html` (and why Wikipedia needs a User-Agent) | **not taught** | MOM single_window c5, rolling c4 (with header); ER lecture c32, API_examples c10 (without: 403 per INT finding E12) | **yes** |
| `pd.read_excel` (`sheet_name`, `usecols`, `skiprows`, `nrows`) | taught in ER lecture c36 to c37 | ER task | taught in place; `openpyxl` missing from requirements |
| `DataFrame.from_dict(orient="index")` | not taught | ER lecture c26 | minor |

### 1.3 NumPy and SciPy

| Concept | First taught | Used later | Gap? |
|---|---|---|---|
| Arrays, element-wise arithmetic, slicing, 2-D arrays, `shape`, `linspace`, `mean/std` and `ddof`, `np.log`, `np.sqrt`, `np.dot`, `np.cov`, `np.corrcoef`, `default_rng(seed=42)` | INT nb8 s3 | OPT, PO, YC | no |
| `np.exp`, `np.maximum` (element-wise vs `max`) | **not taught** | OPT 0_intro c3; 1_gbm c6 to c21 | **yes** |
| `np.cumsum` | **not taught** | OPT 1_gbm c6 | **yes** |
| `np.zeros((N+1, M))`, filling a 2-D array row by row, `S[0] = S0` broadcast | `np.zeros` 1-D only | OPT 1_gbm c8, c10 | **yes** |
| **Broadcasting** (`[:, np.newaxis]`, `[:, None]`, array divided by row sums) | **not taught** | PO c11, c15 | **yes** |
| Axis arguments (`np.mean(S, axis=1)`, `weights.sum(axis=1)`) | **not taught** | OPT 1_gbm c13; PO c11, c15 | **yes** |
| `argmax`/`argmin`, `np.abs(...).argmin()` | **not taught** | PO c11, c15; OPT 1_gbm c17 | **yes** |
| **Matrix algebra**: `@`, `.T`, `w.T @ cov @ w`, `np.outer`, `np.transpose` | `np.dot` of two vectors only | PO c11, c15; YC 1_adding c6 | **yes, critical for PO** |
| `np.searchsorted` | not taught | YC `exp_interp` | **yes** (one line of explanation) |
| `np.logspace` | not taught | YC TVM1 c5 | minor |
| **Legacy random API**: `np.random.seed`, `np.random.normal`, `standard_normal`, `random`, `dirichlet`, `choice(replace=False)` | INT teaches the *Generator* API (`default_rng`) only | OPT 1_gbm c6, c8, c10; PO c10, c11, c15 | **yes**, and inconsistent (C17) |
| Reproducibility: seeding | INT nb8 | OPT seeds some calls (c15, c17) and not others (c12, c13, c21); PO never seeds | inconsistent |
| `scipy.stats.norm.cdf` | INT nb6 s10 | OPT | no |
| `scipy.optimize` (`minimize`, `brentq`) | **not taught anywhere** | not used in current files; `scipy` is in PO requirements, and PO finds the max-Sharpe portfolio by random search | course-level gap (C28) |

### 1.4 Matplotlib

| Concept | First taught | Used later | Gap? |
|---|---|---|---|
| `plt.figure(figsize)`, `plot`, `hist`, labels, `legend`, `grid`, `savefig`, `show` | INT nb8 s4 | everywhere | no |
| **`fig, ax = plt.subplots()`, `ax.set_*`, `df.plot(ax=ax)`** | **not taught** | MOM single_window c25, rolling c6; OPT 1_gbm c15, c17 | **yes** |
| Subplot grids (`plt.subplot(1,2,1)`, `axs[i, j]`, `sharex`, `fig.text`, `suptitle`, `tight_layout`) | not taught | YC TVM4 c10; OPT 1_gbm c15, c17 | **yes** |
| `plt.scatter` (with `c=`, `cmap`, `colorbar`), `annotate`, `plt.text`, `axhline/axvline` | not taught | PO c3, c11, c15; YC TVM1 c5; OPT 0_intro c3; MOM single_window c21 | **yes** |
| Log axes (`plt.yscale("log")`, `semilogx`) | not taught | MOM single_window c21; YC TVM1 c5 | **yes** (also a finance point: why log scale for prices) |
| Format strings (`"b-"`, `"r--"`, `"k--"`) | not taught | YC TVM; OPT | minor |
| `matplotlib.ticker`, `FuncAnimation`, `IPython.display.HTML`, seaborn | imported, never used | MOM single_window c3; OPT 1_gbm c4; PO c2 | remove imports |

### 1.5 Finance concepts

| Concept | First taught | Used later | Gap or conflict |
|---|---|---|---|
| Simple return, percentage change | INT nb2, nb8 | MOM, PO | no |
| Log return | INT nb0, nb8 s3 (one paragraph) | OPT (GBM "continuously compounded returns"), YC | thin: never linked to continuous compounding |
| Volatility, annualisation with sqrt(252) | INT nb8 s5 | OPT (`N=252`, "annualised"), PO (annual sigmas given) | PO never estimates from data |
| Covariance, correlation | INT nb8 s3 | PO | no |
| Rebasing prices to 100 / price index | INT nb8 s4 | MOM (`signalIndexDT`, rebased to 1) | naming differs (C19) |
| Compounding, future value (annual) | INT nb2, nb6 ex 1 | YC | no |
| Compounding frequency, EAR, continuous compounding | YC TVM1 | YC, OPT (`exp(-r*T)`) | order-dependent; INT nb6 uses `exp(-r*T)` with one line of explanation |
| Present value, discount factor, NPV | INT nb6 (bond PV); YC 1_adding (`npv`) | ER (DCF NPV, lecture c37), OPT | ER uses NPV/DCF with no teaching |
| Bond price from yield (annuity formula) | INT nb6 s4 (annual coupon, dollar coupon) | YC `Bond.set_ytm` (coupon *rate*, `frequency` per year) | **conflicting conventions** (C10) |
| Bank bill, simple-interest yield | YC 0_OOP c9 to c10 | YC | 365-day convention not mentioned (Australian bills are quoted on actual/365) |
| Zero rates, discount factors, "AtMat" factor, exponential interpolation, bootstrapping | YC TVM2 to TVM4, 1_adding, 2_curve | YC; OPT 2025 project ("how discount rates... at different maturities are being calculated") | "AtMat" is non-standard (C19) |
| Forward rates | **not taught** (named in TVM2 c11 and TVM4 c11; the forward-starting bill is a lab in FM_labs) | labs | **gap in lecture material** |
| Duration, DV01, hedging a curve | **not taught** (named TVM2 c11; "yield curve hedge lab" in FM_labs) | labs | **gap** |
| P/E, EPS, ROA, dividend yield | ER lecture c13 to c18 (one-line functions, no definitions) | ER c28 | `calculate_dividend_yield` is called but never defined (**Read only**) |
| DCF valuation | **not taught** | ER task sheet (10% of marks, "accurate DCF evaluation") | **gap** |
| Buy-side vs sell-side, recommendation, price target | ER lecture c1 to c4 | ER | no |
| Long/short, short selling mechanics | named only (MOM lecture c9; single_window c16) | MOM | **gap**: the short book is valued like a long book and its P/L sign is never explained |
| Benchmark, index (`^NDX`) | used | MOM single_window c25 | not explained |
| Momentum, ROC, SMA/EMA crossover, MACD, RSI, stochastic | MOM lecture c13 (table), assessment c1 (formulas) | MOM assessment | formulas only, no worked code (C5) |
| Backtest, look-ahead bias, signal vs position | MOM single_window c22; assessment c3, c9 | MOM | survivorship bias never mentioned although today's Nasdaq-100 list is applied to 2010 to 2021 |
| Transaction costs, slippage | named as ignored (MOM assessment c3) | - | acceptable |
| P/L, ROI, stop-loss, profit-taking | MOM Lab c12, c14 | MOM lab | fine |
| Performance metrics: CAGR, drawdown, Sharpe on a strategy | **not taught** | MOM assessment asks only for total return and trade count | course-level gap |
| Expected return, portfolio variance, efficient frontier, CAL/CML, tangency portfolio, Sharpe ratio | PO c0 | PO | Sharpe computed without risk-free rate in c11 and with it in c15 (C12) |
| Estimating means/covariances from price data | INT nb8 (returns, corr) | **never used in PO**: all inputs are typed-in numbers | **gap** (C13) |
| Options: call/put, payoff, strike, expiry | OPT 0_intro c0 to c3 | OPT | INT nb6 prices a call before "option" is defined; acceptable as a capstone |
| Normal distribution, N(d1), N(d2) | INT nb6 s10 (as a function to call) | OPT | never taught as a distribution; lognormal appears cold in OPT 1_gbm c16 |
| Black-Scholes call | INT nb6 s10 | OPT 0_intro c5, `black_scholes.py`, 1_gbm c19 | **four implementations** (C8) |
| Put price, put-call parity | put: OPT 0_intro c5; parity: **not taught** | - | gap: parity is the natural check for the put branch |
| Risk-neutral pricing, GBM, SDE, Wiener process | OPT 1_gbm c1, c18 (stated) | OPT | steep (see section 5) |
| Monte Carlo pricing | OPT 1_gbm c20 to c21 | OPT | no standard error or convergence |
| Greeks, implied volatility, binomial trees, American exercise, barrier/Asian/basket options | **removed** from OPT in Jan 2026 (commit log); survive only in `archive/` and the `2025` branch | OPT 2025 project required all of them | **gap** unless FM_labs covers them |

### 1.6 Used but taught nowhere (in any attached repo)

Ordered by how badly they block a student:

1. `shift`, `rolling`, `ewm`, cumulative returns (MOM assessment).
2. Classes, if FM_momentum or FM_portfolio_optimisation is sequenced before FM_yield_curve.
3. Matrix algebra with `@`, `.T`, `np.outer`; broadcasting; `axis=` (PO).
4. `fig, ax = plt.subplots()` and subplot grids (MOM, OPT).
5. NumPy legacy random functions, `np.exp`, `np.maximum`, `np.cumsum`, 2-D simulation arrays (OPT, PO).
6. `pd.DateOffset`, `df[a:b]` date slicing, `to_datetime(utc=True)`, `to_numeric`, `nlargest`, `squeeze`, `inplace=True`, `read_html` (MOM).
7. Type hints (MOM lab), `zip`, `enumerate`, `raise`, `input`, dict comprehensions, `_private` methods, `__repr__`.
8. Finance: DCF, short selling, forward rates, duration, put-call parity, survivorship bias, estimating portfolio inputs from data, the normal and lognormal distributions as distributions.

---

## 2. Week order

### 2.1 Evidence

| Evidence | Source | What it suggests |
|---|---|---|
| FM_intro notebook 0 s1 lists the deep dives as "portfolio theory, yield curves and option pricing" | INT nb0 | Not an order; momentum and equity research are not named |
| ER task sheet: "FINM3422 Equity Research Assignment", due "Wednesday, 30th April" (2025); file named `2025_task_sheet.ipynb`; no commits since 2025-04-12 except one draft branch (`sami/advanced_2026`, 2026-01-05) | ER `2025_task_sheet.ipynb` c0; `git log` (**Ran**) | In 2025 equity research was coding project 1, mid-semester. Not yet updated for 2026 |
| ER fpdf guides and `commentary.txt` are byte-identical to pre-review FM_intro files | `cmp` (**Ran**) | The FM_intro team exercise was carved out of ER; ER is the natural direct successor to FM_intro |
| MOM 2025 `task_sheet.ipynb`: "My code in API_examples (FM_equity_research/...) can be used as a starting point" and "code in single_window.ipynb can be used as a starting point" | `2025` branch (**Ran**) | 2025: momentum came after equity research |
| MOM 2026 assessment c2 marks "Thoughtful implementation of object oriented methodology" and says functions and classes may live in `.py` files; presentation "15 Feb 2026" | MOM `Assessment/assignment.ipynb` c0, c2 | 2026: OOP is assumed before the momentum assessment, so yield curve (the only place OOP is taught) precedes it |
| YC 2026 commits: labs added 15 Jan 2026, `pyproject.toml` added 26 Jan "to enable pip install from other repos"; MOM lab and assessment written 21 to 30 Jan 2026 | `git log` (**Ran**) | 2026: yield-curve material was prepared before momentum; other repos import the curve classes |
| OPT 2025 `coding_project_2_task_sheet.ipynb`: "Coding Project Part 2", valuation date 16 May 2025, requires OOP class hierarchy and "how discount rates for future cashflows at different maturities are being calculated", and reuse of code from the other repos | `2025` branch (**Ran**) | 2025: options was last and depended on yield curve (OOP and discounting) |
| PO cell 20: "This section is in **Lab 11**" | PO `Lecture Material.ipynb` | Portfolio optimisation is late; and there are at least 11 labs, so "week" numbering is not one repo per week |
| PO 2025 tutorial written 23 to 27 April 2025; OPT assignment 16 May 2025; YC tutorial 26 April 2025; MOM tutorial 15 April 2025 | `git log` (**Ran**) | 2025 rough order: ER (Feb to Apr), MOM (mid Apr), YC and PO (late Apr), OPT (May) |
| Remote repo name for options is described in its README as "FM_binomial_monte" | OPT `README.md` | Options repo was renamed; README stale |

The evidence does not give one confirmed order. 2025 looks like ER, MOM, YC, PO, OPT. The 2026 edits move OOP (yield curve) ahead of momentum.

### 2.2 Dependencies

- **ER** needs: functions, own module, files, requests/APIs, yfinance, pandas basics, Matplotlib basics, fpdf2, team git. All taught in FM_intro. New Python: `read_excel`, `read_html`, `Ticker` statements. Lowest new-concept load.
- **YC** needs: lists, functions, modules, `importlib.reload`, `math.exp/log`. All taught in FM_intro. New Python: classes (taught in place). New finance: time value of money (taught in place). Almost no pandas or NumPy.
- **MOM** needs: pandas time series well beyond FM_intro, `fig, ax` plotting, and (assessment) classes, modules and team git. Classes come only from YC.
- **PO** needs: classes (from YC), returns/volatility/correlation (INT nb8, reinforced by MOM), NumPy matrix algebra and random sampling (taught nowhere).
- **OPT** needs: continuous compounding and discount factors (YC TVM), random sampling and 2-D arrays (first met in PO), normal distribution, `fig, axs` grids; its 2025 project needed classes and a discount curve (YC).

### 2.3 Recommended order

**1 FM_intro, 2 FM_equity_research, 3 FM_yield_curve, 4 FM_momentum, 5 FM_portfolio_optimisation, 6 FM_options.**

Reasoning:

1. **ER second** because it is the same workflow as the FM_intro capstone at assessment scale; it consolidates week 1 while adding little new Python. It is also where AI use can first be introduced on familiar ground.
2. **YC third** because classes follow naturally from functions and modules, the Python in it is otherwise simple, and time value of money is the finance foundation that ER's DCF, OPT's discounting and PO's risk-free rate all lean on. Placing it here makes OOP available to every later assessment, which is what the 2026 momentum marking criteria already assume.
3. **MOM fourth** because it has the heaviest pandas and is the first open-ended team build; by then students have classes and two weeks more practice.
4. **PO fifth**: uses classes, the return statistics practised in MOM, and introduces random sampling and matrix algebra on a problem where the maths is familiar to finance students.
5. **OPT last**: conceptually the hardest (SDEs, risk-neutral measure, Monte Carlo), reuses random sampling from PO and discounting from YC, and matches 2025 practice.

Alternative considered: ER, MOM, YC, PO, OPT (the apparent 2025 order). It keeps the pandas weeks adjacent to FM_intro notebook 8, but then the momentum assessment cannot ask for OOP and PO's classes arrive one week after they are taught rather than two. If the owner prefers this order, remove the OOP criterion from MOM assessment c2.

### 2.4 Prerequisite gaps left by the recommended order, and where to fill each

| Gap | Needed by | Where to fill |
|---|---|---|
| `zip`, `enumerate` | YC (week 3) onward | **Add to FM_intro** nb5 (two short cells after tuple unpacking). They are core Python |
| `raise`, type hints (reading them) | MOM lab, PO | **Add to FM_intro** nb6 (type hints as a read-only aside in the docstrings section) and nb9 s3 (`raise ValueError`) |
| `fig, ax = plt.subplots()`, scatter, annotate, subplot grids, log axis | YC TVM (week 3), MOM, PO, OPT | **Add to FM_intro** nb8 s4 a section "The two Matplotlib interfaces" (`plt.` vs `ax.`), plus scatter. Grids and log axes: a short cell at first use in YC TVM1 |
| `read_html` with a User-Agent, `read_excel` + `openpyxl`, `Ticker` financial statements, DCF | ER (week 2) | **Section at the start of ER** `lecture.ipynb` (it already half-teaches these); a one-notebook DCF primer in ER |
| `__repr__`, attribute access vs getters/setters, `_private` convention | YC, PO | **In YC** 0_OOP (new short section) |
| Forward rates, duration/DV01 | YC labs | **In YC**: a fifth TVM notebook or a section in 1_adding (the curve already has everything needed) |
| pandas time series: `df.loc[a:b]`, `DateOffset`, `shift`, `rolling`, `ewm`, `cumprod`, `nlargest`, `to_datetime`, `inplace` (prefer not to use it) | MOM (week 4) | **New bridging notebook at the start of MOM**: `0_pandas_time_series.ipynb`, built on the committed `Lab/AMD.csv`, ending with a worked SMA-crossover backtest. This is the largest single gap in the course |
| Short selling, benchmark, survivorship bias | MOM | **In MOM** lecture/single_window, three markdown cells |
| NumPy for simulation and linear algebra: `axis=`, broadcasting, `@`/`.T`/`np.outer`, `argmax`, `np.exp`/`maximum`/`cumsum`, `default_rng` methods (`normal`, `random`, `dirichlet`, `choice`) | PO (week 5), OPT (week 6) | **New bridging notebook at the start of PO**: `0_numpy_for_portfolios.ipynb`; OPT then refers back to it. Alternatively a shared `FM_intro/10_numpy_for_modelling.ipynb`, but week 1 is already about 11 hours |
| Estimating expected returns and covariance from prices | PO | **In PO**: one section using yfinance or a committed CSV of ASX prices |
| Normal and lognormal distributions, put-call parity | OPT | **In OPT** 0_intro: a short "the normal distribution in ten minutes" section with `norm.pdf/cdf/ppf` and a histogram |
| `scipy.optimize` | PO (efficient frontier), OPT (implied vol), YC (yield from price) | **In PO** as the second method after random search; reuse in OPT if implied vol returns |
| Using AI assistants well | weeks 2 to 6 | **Start of ER** (first week AI is allowed): a short guide. See C26 |

---

## 3. Findings

Each finding is **Read only** unless marked **Ran**.

### Structure and scope

| ID | Repos / files | Issue | Why it matters | Suggested fix |
|---|---|---|---|---|
| C1 | All; `FM_labs` (not attached) | Labs were moved to a separate `FM_labs` repository in January 2026 (YC commit 2026-01-26, OPT commit 2026-01-25; PO cell 20 "Lab 11"). YC, OPT and PO now hold lecture notebooks with **no exercises at all**; MOM keeps one lab and one assessment locally. | The review brief's standard ("Your turn" exercises in every notebook) cannot be met or judged without the labs. Lab numbering (at least 11) is the only hard evidence of week structure. Lab solutions for YC were committed and then deleted (commits 2026-01-27), so they remain in public history. | Attach and review `FM_labs`. Decide one home for practice: either labs stay in `FM_labs` and every lecture notebook links to its lab by name, or short "Your turn" sections return to each repo and `FM_labs` holds the longer assessed labs. See decision D2. |
| C2 | INT nb0 s1; all READMEs | No document states the course outline: which repo is which week, how many weeks, what is assessed when. INT nb0 names three deep dives and omits momentum and equity research. | Students and reviewers cannot place a repo in sequence; cross-references between repos are impossible to write. | Add a "Course map" table to FM_intro README (repo, week, topic, new Python, new finance, assessment) and a one-line "This is week N; before this you did X; next is Y" at the top of every other README. |
| C3 | ER `2025_task_sheet.ipynb`; MOM `Assessment/assignment.ipynb` c0; OPT `2025` branch | Course-instance details are baked into teaching repos: course code FINM3422, a Blackboard submission URL, due date "30th April", tutors' GitHub usernames (ER c0); "afternoon of 15 Feb 2026" and assessors' usernames (MOM c0). ER's task sheet is the 2025 one; the 2026 draft sits unmerged on `sami/advanced_2026` and still contains chat-assistant residue ("Here are the updated versions of Sections 4.2 and 4.3, rewritten in clear, formal Markdown...") (**Ran**: read from the branch). | Dates and names go stale each offering; the ER brief is a year out of date; unedited AI text in an assessment brief undercuts the course's own AI stance. | Keep dates, submission links and staff names out of the repos (put them in the LMS) or in one clearly dated `ASSESSMENT_<year>.md`. Finish or drop the 2026 ER brief. |

### Duplication and conflict

| ID | Repos / files | Issue | Why it matters | Suggested fix (canonical treatment) |
|---|---|---|---|---|
| C4 | ER `fpdf_instructions/1_mechanics.ipynb`, `2_quick_guide.ipynb`, `example_files/commentary.txt`, `fpdf_instructions/stock_market.jpg`, `images/Requests.jpg` vs INT `git_via_terminal/exercise_equity_research_with_git/` | **Ran (`cmp`)**: the two fpdf notebooks and `commentary.txt` are byte-identical to the *pre-review* FM_intro files. So ER still has everything FM_intro findings E11, P22 and X9 fixed: `Arial` font substitution, deprecated `ln=`, 94 deprecation warnings, the image-path bug, unclosed code fences. ER `lecture.ipynb` c11 also uses `FPDF` with `'Arial'` and positional text, and `requirements.txt` lists legacy **`fpdf`**, which silently replaces fpdf2 (FM_intro E9). ER README lists `fpdf` too. | Students who did week 1 are told "never `pip install fpdf`" and then week 2's requirements file does exactly that, breaking the week 1 code style (`text=`, `new_x=`). Two diverging copies of the same guide. | **Canonical: FM_intro** (reviewed guides). ER deletes `fpdf_instructions/` and links to the FM_intro guides; changes `fpdf` to `fpdf2` in requirements and README; rewrites lecture c11 in fpdf2 style with Helvetica. |
| C5 | ER `2025_task_sheet.ipynb` vs INT `finma_python_ER_task_sheet.ipynb` and `EAR_generator_starter.ipynb` | The same assignment twice at different sizes. INT (reviewed): 3 roles, `EAR_generator.ipynb`, `commentary.py`, per-ticker chart, `output/`. ER: `analyst_report.ipynb`, ratios in a `.py` file, commentary from `.txt`, DCF extract from Excel, price chart with price targets from CSV and ASX 200 history, scraped image or table. ER's README still describes itself as "a Python-based tool for generating professional equity research reports" with "Sample PDF output" that is not in the repo, and names `task_sheet.ipynb`, which does not exist. | Students will ask whether week 2 is a repeat. File names differ (`EAR_generator` vs `analyst_report`), so week 1 work cannot be carried forward as written. | **Make the relationship explicit**: FM_intro's is the guided rehearsal; ER's is the assessed extension. ER task sheet should start "Start from your FM_intro `EAR_generator`" and list only what is new (ratios from statements, DCF extract, price targets and benchmark overlay, scraped table). Use one notebook name in both. Rewrite ER README to match the reviewed FM_intro README pattern. |
| C6 | ER `lecture.ipynb` c19 to c28, `example_files/API_examples.ipynb`; INT nb9; MOM single_window c5, rolling_window c4 | APIs are taught three times. ER repeats "what is an API", the Requests diagram, a joke API, Open-Meteo with `input()`, and yfinance, all below the level of reviewed INT nb9 (no status codes, no error handling, no key hygiene). ER API_examples is the deleted FM_intro `archive_api.ipynb` in shorter form (FM_intro decision S6 deleted it). Nasdaq-100 scraping appears in ER API_examples c10 (no User-Agent), MOM single_window c5 and MOM rolling_window c4 (with User-Agent; rolling also makes a `requests.get` whose result is never used). | Repetition without progression; the ER versions contradict INT practice (hard-coded key, no fallback, `input()`). | **Canonical: FM_intro nb9** for requests, JSON, errors, keys, yfinance download. **ER** keeps only what is new: `Ticker` statements, `read_html`, `read_excel`; delete `API_examples.ipynb` and lecture c19 to c26. **MOM** keeps one scraping cell (single_window) and loads a committed ticker list and price CSV elsewhere. |
| C7 | ER `example_files/API_examples.ipynb` c8 | A NewsAPI key is hard-coded in a committed notebook (`API_KEY = '...' # FD's key`). | FM_intro nb9 s4 and the git cheat sheet teach "never commit secrets"; this is a counter-example in the next repo, and the key is in public history. | Revoke the key at NewsAPI. Delete the notebook (C6) or read the key from `.env` as in INT nb9 s4. Note the history still holds it. |
| C8 | INT nb6 s10 and `finance_tools.py` (`black_scholes_call(S, K, T, r, sigma)` returns `(price, delta)`); OPT `0_introduction_to_options.ipynb` c5 and `black_scholes.py` (`black_scholes(S, K, T, r, sigma, option_type="call")` returns price); OPT `1_geometric_brownian_motion.ipynb` c19 (`black_scholes_call(S0, K, T, r, sigma)` returns price, NumPy version) | Four implementations, three signatures. The OPT 1_gbm version has the **same name** as the FM_intro one but a different return type (float vs tuple). OPT 0_intro c5 duplicates `black_scholes.py` line for line instead of importing it. The last OPT commit is titled "remove option pricing from GBM", yet cells 18 to 21 of the GBM notebook still price options. | A student who writes `price, delta = black_scholes_call(...)` from week 1 gets a `TypeError` in the options week. Duplicated definitions drift. | **Canonical: OPT `black_scholes.py`** (call and put). INT nb6 keeps its capstone but says "you will meet the full version, with puts, in FM_options". OPT 0_intro shows the code once, then `from black_scholes import black_scholes`; 1_gbm imports it rather than redefining. Decide whether delta is returned (D6). |
| C9 | INT nb6 (strike was `X`, now `K` after review); OPT uses `K`, `S` vs `S0`, `T` "time to maturity/expiration" | Notation now agrees on `K`, but OPT mixes `S` and `S0` for spot between notebooks 0 and 1, and "expiration", "expiry" and "maturity" interchangeably. | Minor, but the formula cell and the code cell in OPT 0_intro use different symbols (`S_0` vs `S`). | Glossary: spot `S0` in formulas and `S0` in code; "expiry" (Australian usage). |
| C10 | INT nb6 s4 `bond_valuation(coupon, rate, years, face_value)` vs YC `Bond(face_value, maturity, coupon, frequency, ytm, price)` | Same formula, different conventions: in INT `coupon` is a **dollar amount per year**, annual pay; in YC `coupon` is a **rate** and `frequency` defaults to 4. INT guards `rate == 0`; YC `set_ytm(0)` divides by zero and the constructor default is `ytm=0`. YC's own two definitions differ: the notebook class (0_OOP c14) defaults `coupon=0.05, ytm=0.05`; the module class defaults `coupon=0, ytm=0`. YC 0_OOP c14 calls it the "standard bond pricing formula", the phrase FM_intro P16 removed. YC requires `Bond(..., ytm=0.04)` **and then** `bond.set_ytm(0.04)` because the constructor does not price (0_OOP c16), and calling `set_cash_flows()` twice silently doubles the flows. | A student carrying `coupon=50` from week 1 into `Bond(coupon=50)` gets a 5,000% coupon with no error. The constructor/`set_ytm` double step is a trap repeated in every example. | **Canonical: YC** for bond pricing (frequency-aware). INT nb6 adds one sentence: "FM_yield_curve generalises this to semi-annual coupons and takes the coupon as a rate". YC states the convention in the class docstring, guards `ytm == 0`, and either prices in `__init__` or drops `ytm`/`price` from the constructor. Keep one class definition (the module) and have 0_OOP build up to it. |
| C11 | YC 0_OOP c3, c10, c14, c25 and 1_adding c3 vs `instrument_classes.py`, `curve_classes_and_functions.py`; YC `OVERVIEW_OF_CLASSES.ipynb` | Every class is defined twice: once in a notebook cell and once in the module, with differences (the notebook `Portfolio` has `total_value` and `list_instruments` and returns strings from `add_bond`; the module one does not). 1_adding c5 says "We start by importing the ZeroCurve Class from the curve_classes_and_funcitons python file" but the notebook defines it inline in c3 and never imports it. `OVERVIEW_OF_CLASSES` c10 points to `3_yield_curve_working.ipynb`, which no longer exists. | After 0_OOP the student has a `Portfolio` with methods that vanish when 1_adding imports the module version under the same name. | State the hand-over explicitly ("from here on the classes live in `instrument_classes.py`; open it and compare"), make the module the superset, and number OVERVIEW into the sequence. |
| C12 | INT nb8 (volatility: sample std, annualise by sqrt(252)); MOM rolling_window c11 (`std` of dollar profit); PO c0 vs c11 vs c15 | Return and risk are computed three different ways and never tied together. PO defines the Sharpe ratio with a risk-free rate (c0), computes it **without** one in `ThreeAssetOptimisation` (c11) and **with** one in `MultiAssetOptimisation` (c15). MOM reports the mean and standard deviation of end-of-period dollar outcomes of overlapping daily windows as "summary statistics" with no return or annualisation. | "Max Sharpe" means two things inside one notebook; MOM's statistics cannot be compared with anything in PO. | **Canonical: FM_intro nb8** for simple/log return, sample volatility and sqrt(252). MOM adds strategy return, annualised volatility and Sharpe to its evaluation; PO uses one Sharpe definition (with `risk_free_rate`, defaulting to 0 if wanted) in both classes. Put the definitions in the shared glossary. |
| C13 | PO `Lecture Material.ipynb` c12, c16; PO `requirements.txt` | Portfolio optimisation never touches price data: all expected returns, volatilities and correlations are typed in ("published research on sector correlations", no citation; US GICS sectors with "Telecom", a sector renamed in 2018). `yfinance` and `scipy` are in requirements but never imported; `seaborn` and `pandas` are imported and never used. | The course's thread is "get data, compute returns, model". The one week where estimated covariance matters most skips it; and it is the only week with no Australian content at all. | Add a section that downloads (or loads a committed CSV of) 5 to 10 ASX stocks, computes annualised mean returns and the covariance matrix as in INT nb8, and feeds the same class. Cite or replace the sector table. |
| C14 | PO c10 `get_weights()` vs c11 `_get_weights()` vs c15 `_get_weights()`; `ThreeAssetOptimisation` vs `MultiAssetOptimisation` | The weight sampler is written three times; the style keyword is `'constrain-assets'` in c10 and c15 and `'constrain-asset'` in c11; the standalone function in c10 is never called. The two classes differ only in asset count, yet no inheritance is used, one week after the course taught inheritance. Covariance is built with a double loop in c11 and `np.outer` in c15. c12 calls `three_asset_optimisation._create_covariance_matrix()` and `.generate_portfolios()` and discards both results. | Wasted chance to reinforce week 3 OOP; the keyword mismatch is a `ValueError` waiting for a student who copies from one class to the other. | One `PortfolioOptimiser` class for n assets (or a base class and a subclass); call the standalone `get_weights`; show the loop version of the covariance once, then `np.outer` as the vectorised equivalent. |
| C15 | YC TVM notebooks vs INT nb2/nb6 | Compounding is introduced in INT (annual, `(1 + rate) ** years`; `exp(-r*T)` in Black-Scholes) and properly in YC TVM1. No conflict, but neither refers to the other, and YC's four TVM notebooks sit in a sub-folder with their own numbering while the README says to read them *after* the OOP intro and the file numbering (`0_`, `1_`, `2_` at root) suggests otherwise. | A student cannot tell whether TVM is prerequisite reading or an appendix. | **Canonical: YC TVM** for compounding conventions. Renumber YC so the reading order is the file order (see section 6), and open TVM1 with "In FM_intro you compounded once a year...". |

### Consistency

| ID | Repos / files | Issue | Why it matters | Suggested fix |
|---|---|---|---|---|
| C16 | All `requirements.txt` | See the side-by-side table in section 4.1. Headlines: YC lists **`math`**, a standard-library module with no PyPI distribution, so `pip install -r requirements.txt` fails (**Ran**: `pip download math` returns "No matching distribution found"). YC omits `matplotlib` (used in all four TVM notebooks) and `graphviz` (OVERVIEW c11, which also needs the Graphviz system binary). ER lists legacy `fpdf`, omits `openpyxl` (needed by `read_excel`, lecture c37) and `textblob` (API_examples c8). MOM lists `textblob`, used by nothing in the repo. OPT lists `networkx`, `seaborn`, used by nothing outside `archive/`. PO lists `yfinance`, `scipy`, unused. None lists `ipykernel`. No versions pinned anywhere; no `.devcontainer` in any repo. | Each week starts with a broken or partial environment, in a different way. | One shared requirements file and one devcontainer (section 6). |
| C17 | INT nb8 (`np.random.default_rng(seed=42)`), OPT 1_gbm (`np.random.seed`, `np.random.normal`), PO (`np.random.random`, `dirichlet`, `choice`, unseeded) | Two random-number APIs across the course; seeding is inconsistent (OPT c12, c13, c21 and all of PO are unseeded, so committed outputs and the "optimal" portfolios change on every run; `monte_carlo_call` cannot be reproduced). | Students see `rng.normal` in week 1 and `np.random.normal` afterwards with no explanation; unreproducible outputs make "does my answer match?" impossible. | Adopt the Generator API everywhere: functions take `rng=None` or `seed=None` and create `np.random.default_rng(seed)`. Seed every teaching cell. |
| C18 | Quote style, naming | INT standard is double quotes and `snake_case`. MOM uses single quotes and Hungarian-style mixed case: `hPricesDT`, `tickersLIST`, `WikipediaDTs`, `longPORT`, `signalIndexDT`, `numPositions`, and both `longPORT_values` and `longPort_values` (single_window c25 vs rolling_window c8). YC uses `Bank_bill` (class), `AtMats`, `zcT`, `yCurve`, `inst`/`instruments` as two aliases for the same module (1_adding c10 vs 2_curve c2). OPT/PO use single quotes and single letters (`S0`, `K`, `M`, `N`) at module level. PO class attribute `self.ALPHA`. | Beginners copy what they see; the MOM assessment marks "clear variable names". | Shared style section in the standard: `snake_case` variables and functions, `CapWords` classes (`BankBill`), double quotes, no type suffixes, one alias per module. Apply when each repo is rewritten. |
| C19 | Terminology vs INT glossary | "ticker" is used correctly in MOM and ER, but ER task sheet says report on "a ticker" in the ASX200 while lecture c28 examples and API_examples use `MSFT`, and yfinance needs `.AX` (only hinted at in the input prompt). "Price index" in MOM means a price series rebased to 1; INT rebases to 100 and calls it "rebased". "AtMat" / "amount at maturity" / "at-maturity factor" / "accumulation factor" / "future value factor" are used for one thing in YC (1_adding c0, OVERVIEW c6, TVM3 c7, TVM4). "library", "module", "package" are used loosely in YC ("which now serves as this library", 1_adding c9) and ER ("matplotlib package"). "Stock" vs "share" vs "equity"; "volatility" vs "sigma" vs "risk" vs "standard deviation"; "expiration" vs "expiry" vs "maturity". US spelling in YC/OPT ("Visualization", "organize", "modeling") and Australian in PO/MOM ("optimisation", "visualisations"). | The FM_intro glossary exists so that one word means one thing. | Extend the glossary (section 6.4) and apply. Pick Australian spelling (the PO repo name already commits to it). |
| C20 | Markets and tickers | INT: ASX (`BHP.AX`, CSL) with some US illustrative prices. ER: ASX200 assignment, US examples (`MSFT`, Apple news, SPX options CSV, Nasdaq-100 table) and an ASX 200 scrape. MOM: entirely US (Nasdaq-100, `^NDX`, AMD, suggestions `AAPL`, `AMD`, `MSFT`) under a lecture section titled "Market-Making and Trading Firms in Australia". YC: generic. OPT: generic (2025 project used BHP, CBA, WES, CSL, WDS, MQG). PO: US sectors. | Brief asks for ASX flavour; the mix is unexplained. | Keep the Nasdaq-100 for MOM if wanted (liquid, long history) but say why, and offer an ASX alternative (`^AXJO`, an ASX 50 list as a committed CSV). PO and OPT examples on ASX names. |
| C21 | Data sourcing | INT: live with committed CSV fallback. MOM single/rolling window: live Wikipedia scrape (table position hard-coded as `WikipediaDTs[4]`) plus ~100-ticker Yahoo download, **no fallback**, although the repo's own history records the problem ("Old Tutorial - YFinance Rate limited", "got rate limited", 2025-04/05). MOM lab: committed `AMD.csv` (1.1 MB, from 1980). ER: live yfinance fundamentals with `input()`, no fallback; a 2 MB SPX options CSV committed and used only for `.head()` (lecture c35). YC, OPT, PO: no data. | The week most exposed to rate limits has no fallback; a Wikipedia layout change breaks two notebooks at cell 5. | Apply the INT pattern: try live, fall back to `data/` CSVs committed in the repo. Commit `data/nasdaq100_tickers.csv` and `data/nasdaq100_close_2010_2021.csv`. Select the Wikipedia table by column name, as ER lecture c32 already does. Replace the SPX CSV with a small file that is actually used (for example the price-targets CSV the task sheet requires). |
| C22 | READMEs | INT (reviewed): full. YC: long, but describes the 2025 layout: 7 of the 11 notebooks it lists no longer exist (`object_oriented_programming/...`, `1_zero_curve_working.ipynb` to `3_...`, `tutorial/...`), and the four current root notebooks are not listed, says "Python 3.7+", local `git clone` and `jupyter notebook`, no Codespaces. ER: describes a product, placeholder clone URL `your-username`, "python 3.7+", lists files that do not exist (`task_sheet.ipynb`, "Sample PDF output"). MOM: title only (`# FM_momentum`). OPT: title is the old repo name "FM_binomial_monte" and one line about binomial methods, which were removed. PO: two lines. | The landing page of five of six repos is wrong or empty. | README template in section 6.2. |
| C23 | Notebook structure vs INT standards | None of the 22 later notebooks has objectives at the top, "Predict the output", "Your turn", or "Recap and Next". Stored outputs are partial (**Ran**, script): e.g. MOM rolling_window 4 of 7 code cells, OPT 0_intro 0 of 3, ER fpdf mechanics 0 of 8, PO 6 of 12. Kernel metadata missing in MOM `lecture.ipynb`, MOM `Assessment/assignment.ipynb`, ER `2025_task_sheet.ipynb`; versions recorded range over 3.10.12, 3.12.1, 3.12.3. MOM `lecture.ipynb` is a slide deck (inline `<style>` blocks repeated in cells 6, 11, 13; two rows of the indicator table have their descriptions swapped: "Stochastic Oscillator" carries the moving-average text and vice versa, c13). | Inconsistent experience week to week; standards adopted in week 1 vanish in week 2. | Notebook template in section 6.3; run and commit outputs as in INT decision P4. |
| C24 | File and folder naming | INT: `N_snake_case.ipynb`, `sample_data/`, `output/`. YC: numbered root notebooks, an unnumbered `OVERVIEW_OF_CLASSES.ipynb` in capitals, a `time_value_of_money/` sub-folder numbered from 1. MOM: unnumbered `lecture.ipynb`, `single_window.ipynb`, `rolling_window.ipynb`; `Lab/` and `Assessment/` capitalised; images at root. ER: unnumbered `lecture.ipynb`, year-prefixed `2025_task_sheet.ipynb`, `example_files/`, `fpdf_instructions/`, `images/API Diagram.jpg` (space). OPT: numbered, plus `archive/Monte & Black Scholes.xlsx` (spaces and ampersand). PO: `Lecture Material.ipynb` (space, capitals). Data folders: `sample_data/` (INT), `Lab/` (MOM), `example_files/` (ER). | Spaces in notebook names break shell commands taught in week 1; no predictable place for data, images or labs. | Layout in section 6.1. |
| C25 | Licence, CODEOWNERS, `.gitignore` | Licence: identical MIT text in all six (**Ran**: md5), but named `LICENSE.txt` in ER and `LICENSE` elsewhere; only INT and YC READMEs mention it. CODEOWNERS: root in INT and YC, `.github/` in ER, absent in MOM, OPT, PO. `.gitignore`: INT full; YC reasonable but lacks `output/`, `.env`, `.venv/`; MOM is the single line `lecture.slides.html`; ER has `simple_demo.pdf`, `.venv/` and a single specific `.pyc` path; OPT and PO are **empty** (1 byte) and OPT commits `.vscode/settings.json`. None ignores `.env`. YC OVERVIEW c11 writes `class_diagram.png` into the repo root on every run. ER fpdf guides write PDFs into the repo. | Students fork these repos for assessments and inherit the gaps: `__pycache__`, generated PDFs and, worst, `.env` files get committed. | One shared `.gitignore` (the INT one plus `*.png` exceptions as needed), `LICENSE`, `.github/CODEOWNERS` in every repo. |
| C26 | AI-use policy: INT nb0 s5 and README; MOM `Assessment/assignment.ipynb` c2; OPT `2025` branch project sheet | INT bans AI assistants and says "Later in the course you will use them extensively, and using them well is part of what we want you to learn." **What each later repo says** (searched for AI, Copilot, ChatGPT, generative, LLM): YC nothing; ER nothing; MOM one line in the marking criteria ("AI coding assistance is permitted but the team needs to deeply understand and own its code"; understanding "will be interrogated"); OPT nothing in current files (the 2025 project sheet said generative AI was "welcome" for research); PO nothing. No repo says when the ban lifts, which tools, how to prompt, how to verify output, or how to acknowledge use. | The week 1 promise is not kept anywhere; students cannot tell whether AI is allowed in ER, YC, PO or OPT work; "using them well" is asserted as a learning outcome and never taught. | Decide the policy per week (D4). Add the same "AI use in this week" section to every README, and a short guide (in ER or a shared `docs/`): ask for explanations before code, run and test everything, read diffs before committing, never paste secrets, state what the assistant wrote in the PR description. |

### Course-level gaps and difficulty

| ID | Scope | Issue | Why it matters | Suggested fix |
|---|---|---|---|---|
| C27 | MOM assessment vs MOM teaching | The assessment requires ROC, SMA crossover, MACD (EMAs), a 0/1 signal shifted one day, an equity curve, trade counting, buy/sell markers on a price chart, and optionally a standardised composite score. The teaching notebooks (single_window, rolling_window) demonstrate a *different* strategy (cross-sectional top-5/bottom-5 on a stock universe) with none of those techniques; cell B1 refers to "the provided functions... `signal_ma_crossover(...)`... `signal_macd(...)`", which do not exist in the repo. The lab is a third, unrelated strategy with an empty function body. | The largest teach/assess mismatch in the course. With AI permitted, students can produce it without understanding `shift`, which is exactly the look-ahead bug the marking criteria test. | The bridging notebook in 2.4 (time-series pandas ending in an SMA-crossover backtest) plus aligning the lecture example with the assessed strategy type. Remove the reference to provided functions or provide them. |
| C28 | Whole course | Topics a course of this shape would normally cover and that appear nowhere in the attached repos: **numerical solving/optimisation** (`scipy.optimize`: yield from price, implied volatility, constrained minimum-variance and max-Sharpe portfolios); **the normal distribution and basic statistics** as a topic (histogram vs pdf, quantiles, standard error); **regression/CAPM beta** beyond the teaser in INT nb0; **performance and risk measures** (CAGR, max drawdown, VaR); **testing** (`pytest` is in YC requirements and no test exists; asserts and sanity checks are taught once in INT nb6); **dates in finance** (business days, day-count conventions, the 365-day bill convention; YC measures everything in decimal years); **a consolidated project** that reuses the curve classes for discounting in options (the 2025 project did this; nothing in the 2026 files does); **Greeks and hedging**, binomial trees and exotics (removed from OPT in 2026). | These are the pieces that turn five topic weeks into one modelling toolkit. | Priority additions: `scipy.optimize` in PO (and reuse in OPT/YC); a statistics-and-distributions section at the start of OPT; a "testing your model" thread (par-bond check in YC, put-call parity in OPT, weights sum to one in PO) using plain `assert` then `pytest`. Others are owner decisions (D7). |
| C29 | Difficulty curve | Week 1 (reviewed) is gentle, scaffolded and about 11 hours. Under the recommended order: ER is easy on Python but its brief is far less scaffolded than week 1's; YC is well explained for OOP but 2_curve (bootstrap) is one dense markdown cell and one code cell with no step-by-step numbers; MOM jumps to ~100-ticker pandas with opaque names and an assessment on untaught methods; PO presents 80-line classes whole; OPT opens notebook 1 with an SDE and the risk-neutral measure. Explanation density falls as difficulty rises: YC has the most prose per concept, OPT/PO the least. The amount of material is also uneven: OPT is 2 short notebooks after the 2026 cuts, PO is 1 notebook, YC is 8. | Students who coped with week 1 through exercises get none afterwards and meet the hardest ideas with the least support. | Apply the INT pattern (objectives, small steps, predict, exercises, recap) to every notebook; split PO and OPT into 3 to 4 notebooks each that build the classes/functions step by step; restore a binomial notebook to OPT as the bridge between payoff diagrams and GBM (it is the intuitive route to risk-neutral pricing). |
| C30 | Cross-repo code reuse | YC ships a `pyproject.toml` so other repos (labs) can `pip install` it, with placeholder metadata (`# Add other dependencies`, author "Richard") and no instructions anywhere on how to install it. No other repo imports it. Modules are otherwise copied between repos by hand (2025 OPT project: "copy code from any of these repos"). | The course's best example of "write once, import everywhere" is invisible to students. | Either document it (one cell: `%pip install git+https://github.com/howesrichard/FM_yield_curve`) and use it in OPT for discounting, or remove it. If kept, pin a tag so a mid-semester change to YC does not break labs. |

---

## 4. Consistency detail

### 4.1 Requirements side by side

`✓` listed; `used` = imported by current (non-archive) files but **not** listed; `unused` = listed but not imported by current files.

| Package | INT (reviewed) | YC | MOM | ER | OPT | PO |
|---|---|---|---|---|---|---|
| ipykernel | ✓ | - | - | - | - | - |
| pandas | ✓ | ✓ | ✓ | ✓ | ✓ (imported, unused in code) | ✓ (imported, unused) |
| numpy | ✓ | ✓ | ✓ | ✓ (unused) | ✓ | ✓ |
| scipy | ✓ | - | - | - | ✓ | ✓ unused |
| matplotlib | ✓ | **used, missing** | ✓ | ✓ | ✓ | ✓ |
| matplotlib-inline | - | - | - | ✓ | - | - |
| seaborn | ✓ | - | - | - | ✓ unused | ✓ (imported, unused) |
| requests | ✓ | - | ✓ | ✓ | - | - |
| scikit-learn | ✓ | - | - | - | - | - |
| yfinance | ✓ | - | ✓ | ✓ | - | ✓ unused |
| fpdf2 | ✓ | - | - | **`fpdf` (legacy, wrong)** | - | - |
| lxml | ✓ | - | ✓ | ✓ | - | - |
| ipywidgets | ✓ | - | - | ✓ (unused) | - | - |
| openpyxl | - | - | - | **used, missing** | - | - |
| textblob | - (dropped) | - | ✓ unused | **used, missing** | - | - |
| tabulate | - | ✓ | - | - | - | - |
| graphviz (+ system binary) | - | **used, missing** | - | - | - | - |
| pytest | - | ✓ (no tests exist) | - | - | - | - |
| networkx | - | - | - | - | ✓ unused | - |
| **math** | - | **invalid: stdlib, not on PyPI; install fails (Ran)** | - | - | - | - |

Also: YC `pyproject.toml` declares only numpy and pandas and `requires-python >=3.8` while the README says 3.7+; ER README says 3.7+; Codespaces currently gives 3.14. `fpdf2` and pandas 3 no longer support 3.7/3.8.

### 4.2 Environment setup instructions

| Repo | What it tells the student |
|---|---|
| INT | Codespaces, `pip install -r requirements.txt`, kernel choice, troubleshooting |
| YC | Local `git clone`, `pip install -r requirements.txt` (fails, C16), `jupyter notebook` |
| MOM | Nothing in README; bare `pip install ...` as a **code cell** in three notebooks (works only through IPython automagic; fails in a `.py` file and reinstalls on every Run All) |
| ER | Local clone with placeholder URL; `!pip install fpdf2` inside a guide while requirements say `fpdf` |
| OPT, PO | Nothing |

### 4.3 Housekeeping

| Item | INT | YC | MOM | ER | OPT | PO |
|---|---|---|---|---|---|---|
| Licence file | `LICENSE` | `LICENSE` | `LICENSE` | `LICENSE.txt` | `LICENSE` | `LICENSE` |
| CODEOWNERS | root | root | none | `.github/` | none | none |
| `.gitignore` | full | partial | 1 line | 3 lines | empty | empty |
| Committed generated/editor files | none | none | none | none | `.vscode/settings.json` | none |
| Archive material in main | none | none | none | none | `archive/` (2 notebooks, 1 xlsx) | none |
| Default branch plus stale branches | `content-review` pending | `2025` | `2025`, `db_additions`, `old_tutorial_content` | `2025`, `jason2026`, `sami/advanced_2026` | `2025`, `jason` | `2025`, `db_changes` |
| Exercises in repo | every notebook | none (moved) | 1 lab, 1 assessment | 1 task sheet (2025) | none (moved) | none ("Lab 11") |

---

## 5. Difficulty curve at a glance (recommended order)

| Week | Repo | New Python | New finance | Support given | Verdict |
|---|---|---|---|---|---|
| 1 | FM_intro | everything to pandas basics and APIs | returns, bond PV, BS call | high | good after review |
| 2 | FM_equity_research | `read_excel`, `read_html`, statements | ratios, DCF (untaught) | low; brief is 2025 | easy Python, thin teaching, heavy overlap |
| 3 | FM_yield_curve | classes, inheritance, polymorphism | TVM, bills, bonds, zero curve, bootstrap | high for OOP, low for bootstrap | reasonable; fix sequencing and add forwards |
| 4 | FM_momentum | time-series pandas, `fig, ax` | momentum, backtesting, long/short | low; assessment untaught | **too steep**: needs the bridging notebook |
| 5 | FM_portfolio_optimisation | matrix NumPy, random sampling, classes in use | MPT, frontier, Sharpe | low; classes shown whole | steep on NumPy; needs bridging notebook and real data |
| 6 | FM_options | 2-D simulation arrays, subplot grids | payoffs, BS, GBM, Monte Carlo | low; SDE stated cold | steepest concepts, least material |

---

## 6. Recommendations for a shared standard

### 6.1 Repository layout (all six)

```
FM_<topic>/
  README.md
  LICENSE
  requirements.txt            # identical file in every repo (see 6.5)
  .gitignore                  # identical file in every repo
  .devcontainer/devcontainer.json
  .github/CODEOWNERS
  0_<prerequisites_or_bridge>.ipynb
  1_<topic>.ipynb ... N_<topic>.ipynb     # reading order = file order, snake_case, no spaces
  <module>.py                 # importable code the notebooks build up to
  data/                       # small committed inputs and network fallbacks
  assets/                     # images used by notebooks
  labs/  (or a link to FM_labs/<week>/)   # see D2
  assessment/                 # brief only; dates and staff names in the LMS
  output/                     # gitignored
```

Renames this implies: PO `Lecture Material.ipynb` to `1_two_asset_portfolios.ipynb` etc.; MOM `lecture.ipynb`, `single_window.ipynb`, `rolling_window.ipynb` to `1_`, `2_`, `3_`; MOM `Lab/`, `Assessment/` to lower case; ER `example_files/` to `data/`, `images/API Diagram.jpg` without the space; YC TVM notebooks to root-level `0a` to `0d` or a numbered sequence that matches the README; INT `sample_data/` to `data/` (or adopt `sample_data/` everywhere; pick one). Delete `archive/` folders and stale branches once the `2025` branches are tagged.

### 6.2 README template

1. Title and one paragraph: what this week covers and why a finance student cares.
2. **Where this fits**: "Week N of 6. Before this: ... After this: ...". Link to the course map in FM_intro.
3. **Before you start**: the specific prior notebooks assumed (for example "FM_intro notebooks 6 and 8; FM_yield_curve 0_OOP").
4. Getting started (Codespaces; the devcontainer installs requirements).
5. Map of contents with times.
6. Labs and assessment (links).
7. **AI use in this week** (same heading in every repo).
8. Getting help; glossary additions for this week; licence.

### 6.3 Notebook template

- Title `# N. Topic`; one-paragraph motivation; "By the end of this notebook you will be able to" (3 to 5 bullets); "You will need" (links to earlier notebooks).
- Imports in one cell at the top; no `pip install` cells (the devcontainer handles it; if unavoidable use `%pip`).
- Small steps: markdown, one idea per code cell, **What happened** note; one to three "Predict the output" prompts.
- Classes and long functions are built incrementally in the notebook, then "the finished version lives in `<module>.py`; from here on we import it".
- Every random cell seeded via `np.random.default_rng(seed)`; every network cell has a `data/` fallback; no `input()`.
- "Does this make sense?" checks (par bond prices at 100; put-call parity; weights sum to 1; Monte Carlo within two standard errors of Black-Scholes).
- "Your turn": five graded exercises, collapsed executed solutions (or a link to the lab if D2 keeps labs separate).
- "Recap" and "Next" (naming the next notebook or next repo).
- Runs top to bottom from a fresh kernel; outputs committed; Python 3 kernel metadata; double quotes; `snake_case`; Australian spelling; no dates, staff names or course codes.

### 6.4 Glossary additions (finance and course terms)

To add to the FM_intro glossary and reuse verbatim:

| Term | Meaning to standardise |
|---|---|
| **return** (simple) | `P1 / P0 - 1`, a decimal. "Percentage change" is the same times 100 |
| **log return** | `ln(P1 / P0)`; adds across time; equals the continuously compounded return |
| **volatility** | sample standard deviation of returns (`ddof=1`); say "daily" or "annualised" (daily times sqrt(252)). Symbol `sigma` |
| **rebased price** | a price series divided by its first value, times 100 (not "index", which means a market index such as the S&P/ASX 200) |
| **rate conventions** | every rate is a decimal per year with a stated compounding: annual, `m` times a year, simple (bills) or continuous. Symbol `r`; yield to maturity `ytm` |
| **discount factor** `DF(t)` | present value of 1 paid at `t`. Its reciprocal is the **accumulation factor** (retire "AtMat" or define it once as a local name) |
| **zero rate** | continuously compounded rate `z(t)` with `DF(t) = exp(-z t)` |
| **coupon** | say "coupon rate" (decimal per year) or "coupon payment" (currency per period); never bare "coupon" as a parameter name |
| **face value**, **maturity** (bonds, in years), **expiry** (options) | one word each |
| **spot** `S0`, **strike** `K`, **time to expiry** `T` (years), **risk-free rate** `r` (continuous), **volatility** `sigma` | the option argument order `(S0, K, T, r, sigma)` everywhere |
| **long / short** | long: own the asset; short: sold borrowed stock, profit when price falls |
| **signal / position** | signal: what the rule says today; position: what you hold, the signal shifted by one period |
| **backtest**, **look-ahead bias**, **survivorship bias** | one sentence each |
| **weights** | fractions of portfolio value summing to 1; vector `w` |
| **expected return** `mu`, **covariance matrix** `Sigma`/`cov`, **correlation** `rho` | annualised unless stated |
| **Sharpe ratio** | `(portfolio return - risk-free rate) / portfolio volatility`, all annualised |
| **class / object (instance) / attribute / method** | to sit beside library/module/package |
| **lab / assessment / lecture notebook** | what each word means in this course and where each lives |

Symbols table (one place): `S0, K, T, r, sigma, mu, w, DF, z, ytm, N()`.

### 6.5 Requirements and devcontainer

- **One course-wide `requirements.txt`**, identical in all six repos (a student who has done week 1 has everything): `ipykernel, pandas, numpy, scipy, matplotlib, requests, yfinance, fpdf2, lxml, openpyxl, tabulate, pytest` plus `seaborn, scikit-learn, ipywidgets` only if still used after the rewrites. Drop `math`, `fpdf`, `textblob`, `networkx`, `matplotlib-inline`, `graphviz` (replace the YC class diagram with a committed image or a Mermaid block, which GitHub renders, so no system binary is needed).
- **Lower bounds, not exact pins**, for the libraries whose behaviour the notebooks depend on (for example `pandas>=2.2`, `numpy>=2`, `yfinance>=0.2.50`, `fpdf2>=2.8`), and a comment with the versions last tested. Exact pins would fight the Codespaces image; no bounds lets pandas 3 or yfinance changes break notebooks silently.
- **`.devcontainer/devcontainer.json`** in every repo: a fixed Python image (`mcr.microsoft.com/devcontainers/python:3.12` or the version tested), `"postCreateCommand": "pip install -r requirements.txt"`, the Python and Jupyter extensions, and Copilot disabled in FM_intro only. This removes the per-notebook install cells and the "works on the default image today" risk noted in the FM_intro review (default image moved to 3.14).
- **A CI check** (GitHub Actions) per repo: install requirements, run every notebook with `nbconvert --execute` using the `data/` fallbacks. It would have caught C16 and most stale-README problems. Optional, but cheap.
- Keep the copy of `requirements.txt`, `.gitignore`, `LICENSE`, `CODEOWNERS` and the devcontainer in step with a tiny sync script or a template repository (D5).

---

## Decisions needed

| ID | Decision | Options | Recommendation |
|---|---|---|---|
| D1 | **Week order** | (a) INT, ER, YC, MOM, PO, OPT. (b) INT, ER, MOM, YC, PO, OPT (apparent 2025 order). (c) INT, YC, ER, MOM, PO, OPT | **(a)**. It satisfies every dependency (classes before MOM assessment and PO; TVM before OPT; return statistics before PO) and matches the 2026 edits. If (b), drop the OOP criterion from the MOM assessment |
| D2 | **Where practice lives** (`FM_labs`) | (a) Review `FM_labs` and keep labs there, each lecture notebook linking to its lab. (b) Move labs back into each topic repo under `labs/`. (c) Both: short "Your turn" in each notebook, long labs in `FM_labs` | **(c)**, and attach `FM_labs` to this review now. Also confirm how lab numbers map to weeks ("Lab 11") |
| D3 | **FM_equity_research vs the FM_intro capstone** | (a) Keep both, ER explicitly extends INT's. (b) Merge ER into FM_intro and drop the repo. (c) Remove the capstone from FM_intro | **(a)**: delete ER's duplicate fpdf guides and API notebook, rewrite its brief as "extend your week 1 generator", add the DCF/statements/scraping teaching it lacks |
| D4 | **AI policy after week 1** | (a) Allowed from week 2 with a taught method and an acknowledgement rule. (b) Staged: explain-only in weeks 2 to 3, code generation from week 4. (c) Per-assessment rules only | **(a) or (b)**; either way one identical "AI use in this week" section per README and a short guide in ER. Needs the owner's wording, as P6 did |
| D5 | **How to keep shared files in step** | (a) Template repo plus a sync script. (b) A seventh `FM_course` repo holding course map, glossary, requirements, style guide, with the six linking to it. (c) Manual copies | **(b)** for the course map, glossary and AI guide (one source of truth); **(a)** for files that must physically exist in each repo |
| D6 | **Canonical Black-Scholes signature** | (a) `black_scholes(S0, K, T, r, sigma, option_type="call")` returning price; separate `delta()` if Greeks return. (b) Keep INT's tuple-returning `black_scholes_call` | **(a)** in OPT's module; INT keeps its capstone under its current name with a forward reference, and OPT 1_gbm stops redefining a same-named function |
| D7 | **Scope of the options and portfolio weeks** | Restore binomial trees, Greeks/implied vol (`scipy.optimize`), and optimiser-based frontiers; or keep the reduced 2026 scope and rely on labs | Restore a binomial notebook in OPT and add `scipy.optimize` to PO at minimum; decide the rest after seeing `FM_labs` |
| D8 | **Markets** | (a) ASX throughout. (b) ASX by default, US where data depth needs it, stated explicitly | **(b)**; add ASX alternatives to MOM and move PO and OPT examples to ASX names |
| D9 | **Bridging material location** | (a) Bridges at the start of MOM (pandas time series) and PO (NumPy for simulation and matrices). (b) Extend FM_intro with notebooks 10 and 11 | **(a)**, plus the small FM_intro additions listed in 2.4 (`zip`, `enumerate`, `raise`, reading type hints, `fig, ax`). Week 1 is already full |
| D10 | **Old branches and archives** | Tag `2025` branches as `v2025` and delete stale branches and `archive/` folders; or keep | Tag and delete; several hold solutions or superseded briefs that students can find |
| D11 | **Committed secret** (C7) | Revoke the NewsAPI key; optionally rewrite history | Revoke now regardless of other decisions; history rewrite is optional once the key is dead |

## Suggested priority

1. **Unblock**: C16 (requirements), C7 (key), C4 (fpdf), C22 (READMEs), C1 (attach FM_labs).
2. **Decide**: D1, D2, D3, D4.
3. **Bridge the gaps**: MOM time-series notebook (C27), PO NumPy notebook, FM_intro small additions, YC `__repr__`/forwards, OPT distributions.
4. **De-duplicate**: C5, C6, C8, C10, C11, C14.
5. **Standardise**: section 6 across all repos (C17 to C25), then C28 to C30.
