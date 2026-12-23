# Blueprint: FM_options (week 6) rewrite

Design document only. Nothing in any repository was changed. Builders write each file from this
document without talking to each other, so every shared name, file, dataset and number is fixed here.

Sources read: `COURSE_DECISIONS.md` (C1 to C18, FM_options D1 to D9), `FM_options/CONTENT_REVIEW.md`
(70 findings), `CROSS_COURSE_REVIEW.md`, the review brief, reviewed week 1 (notebook 6 in full,
notebook 8 by outline, `finance_tools.py`, README, `.gitignore`, `requirements.txt`), every file on
`FM_options` `main`, and on the `jason` and `2025` branches: `black_scholes.py`,
`asian_option_pricing.py`, `1_binomial_pricing_model.ipynb`, `3_barrier_options.ipynb`,
`finma_python_lab10a.ipynb`, `coding_project_2_task_sheet.ipynb`, the "Delta Hedging" section of
`0_introduction_to_options.ipynb`. Also `FM_equity_research/example_files/spx_options_combined.csv`
(profiled in full) and `FM_yield_curve` (`main` and the uncommitted fixed working tree).

**Everything numeric in this document was computed by me**, in the venv
`/tmp/claude-0/s/423323922360/scratchpad/work/opt_blueprint/venv` (Python 3.13.18, numpy 2.5.5,
scipy 1.18.1, pandas 3.1.2), with the scripts in
`/tmp/claude-0/s/423323922360/scratchpad/work/opt_blueprint/scripts/` (`ref1.py` to `ref7.py`,
`getdata.py`). Not run: nothing was executed on a Codespace (Python 3.14), and no notebook exists
yet, so no notebook was executed.

Ready-made inputs for builders (copy, do not regenerate):

| What | Absolute path |
|---|---|
| Prototype modules that reproduce every reference value below | `/tmp/claude-0/s/423323922360/scratchpad/work/opt_blueprint/proto/` (`black_scholes.py`, `binomial.py`, `monte_carlo.py`, `option_chain.py`, `discounting.py`) |
| BHP prices CSV | `/tmp/claude-0/s/423323922360/scratchpad/work/opt_blueprint/data/bhp_prices.csv` |
| Illustrative zero curve CSV | `/tmp/claude-0/s/423323922360/scratchpad/work/opt_blueprint/data/zero_curve_illustrative.csv` |
| Option chain CSV (byte-identical copy of the FM_equity_research file, renamed) | `/tmp/claude-0/s/423323922360/scratchpad/work/opt_blueprint/data/spx_option_chain_2025-01-29.csv` |

The prototypes are a tested starting point, not finished teaching code: they have terse docstrings
and no plotting helper. Section 3 is the binding specification. If the scratchpad has been cleared,
section 2 says how to recreate each data file.

---

## 1. Week summary

Week 6 teaches how an option is valued, three ways, and shows that the three agree. Students start
with payoffs, profit and put-call parity (no model needed), price an option by hand on a one-step
tree by replication, grow the tree into a Cox-Ross-Rubinstein (CRR) pricer that converges to the
Black-Scholes formula they met in week 1 and that can also price an American put, then simulate
share prices under geometric Brownian motion and price by Monte Carlo with a standard error. They
finish by turning the formula around: backing implied volatility out of a real S&P 500 option chain
with `scipy.optimize.brentq`, seeing that the market does not believe constant volatility, and
discounting with the zero curve class they wrote in week 3, installed as a package and not copied.

- **Core student time: about 9 hours 45 minutes** (seven notebooks: 75 + 105 + 90 + 80 + 100 + 90 + 45 minutes).
  One optional extension notebook adds about 2 hours. Week 1 is about 11 hours, so this is in range, but it is the
  conceptually hardest week (see open question Q7).
- **At the end the student can**: draw payoff and profit diagrams and combine them; state and test
  put-call parity; price a European or American option on a binomial tree and explain the
  risk-neutral probability; use and explain the Black-Scholes call and put formulas, delta and vega,
  and say correctly what N(d1) and N(d2) are; simulate GBM paths reproducibly; price a European and an
  Asian option by Monte Carlo and quote the standard error; compute implied volatility with a root
  finder and plot a volatility smile from market quotes; discount with a zero curve.

The week's **standard example**, used in every notebook so numbers can be compared across methods:
`S0 = 100, K = 100, T = 1, r = 0.05, sigma = 0.20`. Black-Scholes call **10.4506**, put **5.5735**.

---

## 2. File plan

Layout after the rewrite (repository root `FM_options/`):

| Path | Status | One line |
|---|---|---|
| `README.md` | rewritten | Week 6 landing page to the FM_intro pattern (contents in section 4.9). Fixes E10. |
| `LICENSE` | kept | Unchanged. |
| `requirements.txt` | rewritten | See below. Fixes E11. |
| `.gitignore` | rewritten | Copy of FM_intro's (output/, *.html, *.pdf, __pycache__/, *.pyc, .ipynb_checkpoints/, .venv/, .env) plus `.pytest_cache/`. Drop FM_intro's `example.txt` and `practice/` lines. Fixes X11. |
| `.devcontainer/devcontainer.json` | new | Installs requirements (below). Fixes X12. |
| `.vscode/settings.json` | deleted | Personal editor setting (X12). |
| `1_payoffs_and_parity.ipynb` | rewritten from `0_introduction_to_options.ipynb` (use `git mv`, then rewrite) | Vocabulary, payoff and profit, moneyness, strategies, put-call parity. |
| `2_binomial_model.ipynb` | new (restores and completes `1_binomial_pricing_model.ipynb` from `jason`) | One step by hand, replication, risk-neutral probability, CRR tree, convergence, American put, the week's "Using AI well" section. |
| `3_black_scholes.ipynb` | new (takes the Black-Scholes half of the old notebook 0) | Assumptions, normal distribution, formula, module functions, N(d2) and N(d1), delta, vega. |
| `4_simulating_share_prices.ipynb` | rewritten from `1_geometric_brownian_motion.ipynb` (use `git mv`, then rewrite) | Log returns, the exact GBM step, minus half sigma squared, many paths, lognormal prices, a look at real BHP returns. |
| `5_monte_carlo_pricing.ipynb` | new (takes cells 18 to 21 of the old notebook 1 and the `jason` lab's build) | Real-world against risk-neutral drift, pricing by simulation, standard error, convergence, an Asian option, optional Euler cell. |
| `6_implied_volatility.ipynb` | new | `brentq` on the Black-Scholes price; cleaning the S&P 500 chain; forward from parity; the smile. |
| `7_discounting_with_a_curve.ipynb` | new | Reuses the week 3 `ZeroCurve` as an installed package, with a flat-rate fallback. |
| `8_extensions_optional.ipynb` | new, optional | Other Greeks, implied volatility surface, delta hedging simulation, barrier option, variance reduction. |
| `black_scholes.py` | rewritten (same file name; the name `black_scholes` is preserved) | Closed-form prices, Greeks, implied volatility. Taught in notebooks 3 and 6. |
| `binomial.py` | new | CRR parameters, tree, vectorised pricer, tree plot. Taught in notebook 2. |
| `monte_carlo.py` | new | GBM simulation and Monte Carlo estimators. Taught in notebooks 4 and 5. |
| `option_chain.py` | new | Load and clean the option chain; parity-implied forward. Taught in notebook 6. |
| `discounting.py` | new | Guarded import of the week 3 curve; discount factor and zero rate with flat fallback. Taught in notebook 7. |
| `tests/test_black_scholes.py`, `tests/test_binomial.py`, `tests/test_monte_carlo.py`, `tests/test_option_chain.py`, `tests/test_discounting.py` | new | `pytest` tests holding the reference values of section 3.7 (thread: checking a model; `pytest` was introduced in week 3). Run with `python3 -m pytest` from the repository root. |
| `data/README.md` | new | Source, date, columns and caveats for each data file (text in section 2.3). |
| `data/spx_option_chain_2025-01-29.csv` | moved from `FM_equity_research/example_files/spx_options_combined.csv` (C16, ER D10) | Unchanged bytes: 1,963,785 bytes, md5 `432855855233586851d4d57e25dbd93d`, 24,858 data rows. |
| `data/bhp_prices.csv` | new | BHP.AX adjusted daily close, 4 January 2021 to 31 December 2025, 1,264 rows, columns `Date,Close`. md5 of my copy `573cddf1f7cdaaaa6f43bd8dcd8edcd2`. |
| `data/zero_curve_illustrative.csv` | new | Six illustrative zero-curve nodes. md5 `5c087f1948df289f5a5f82d850e018b4`. |
| `output/` | gitignored | Not used by the core notebooks (no file is written); listed for consistency with the standard. |
| `archive/binomial_path_visualisation.ipynb` | deleted (D5) | Salvage: the "tree turns into a distribution" picture, redrawn from node probabilities in notebook 2 section 7. |
| `archive/old_exotic_options.ipynb` | deleted (D5) | Salvage: in-out parity and "a digital option is worth exp(-rT) N(d2)" as checks in notebook 8; the idea of seeding with `default_rng`. Nothing else. |
| `archive/Monte & Black Scholes.xlsx` | deleted (D5) | Salvage: one sentence in notebook 5 ("a spreadsheet version of this needs about half a million random-number cells that recalculate on every edit"). If the lecturer uses the file live it belongs on the LMS (Owner to confirm, section 7). |
| `CONTENT_REVIEW.md` | kept | Review record; the builder adds a status table at the end. |

Nothing on the `jason` or `2025` branches is changed (C10, D8).

### 2.1 `requirements.txt` (exact content)

```text
# Install everything the FM_options notebooks need with:
#     pip install -r requirements.txt
ipykernel
numpy
scipy
pandas
matplotlib
pytest
yfinance
# The zero curve classes written in week 3 (FM_yield_curve), installed straight from GitHub.
# Notebook 7 uses them. If this line fails, delete it and rerun: notebook 7 then uses a flat rate.
fm-yield-curve @ git+https://github.com/howesrichard/FM_yield_curve@c503301e0f068611270c785c9dd6609044a22263
```

`networkx` and `seaborn` are dropped (the tree is drawn with Matplotlib only). `yfinance` is used by
one optional live-download cell in notebook 4. The last line is discussed in section 3.6; the commit
is today's public `main` and is replaced by a tag once the fixed week 3 modules are merged (Q1).
**Ran**: this exact `pip install` line works today from a clean venv.

### 2.2 `.devcontainer/devcontainer.json`

```json
{
  "name": "FM_options",
  "image": "mcr.microsoft.com/devcontainers/python:3.12",
  "postCreateCommand": "pip install -r requirements.txt",
  "customizations": {
    "vscode": { "extensions": ["ms-python.python", "ms-toolsai.jupyter"] }
  }
}
```

This must be the same file in every repository; if the coordinator fixes a different image or
extension list for the course, use that one. Not verified on a Codespace by me.

### 2.3 Data files: how each is produced, and the `data/README.md` text

**`data/spx_option_chain_2025-01-29.csv`**: `git mv` is not possible across repositories; copy
`/home/user/FM_equity_research/example_files/spx_options_combined.csv` byte for byte and check the md5 above.
The FM_equity_research builder deletes the original (its D10).
README entry: "S&P 500 index (SPX) option quotes at the close of one day. The file has no quote-date
column; the index level in it, 6039.3101, is the S&P 500 close of 29 January 2025 [to be confirmed against a
source], so that date is used as the quote date. 24,858 rows, one per option: 12,429 calls and 12,429 puts,
56 expiries from 2025-01-29 to 2030-12-20, strikes 200 to 12,000. Columns: `Expiration Date, Last Sale, Net,
Bid, Ask, Volume, IV, Delta, Gamma, Open Interest, Strike, Type, Index Spot`. `IV` is a decimal (0.1357 means
13.57%) computed by the data vendor. The layout matches a delayed-quotes download from Cboe; the original
source and download date were not recorded [owner to confirm, Q3]. Known traps, all handled in notebook 6:
(1) 6,748 rows share their (expiry, strike, type) key with one other row, in the five monthly expiries
2025-02-21, 03-21, 04-17, 05-16 and 06-20, because two different option series that expire on the same day
were merged and the series name was dropped; (2) 408 rows expire on the quote date; (3) many `Last Sale`
prices are stale and lie outside the closing bid and ask, so use the mid price; (4) `Index Spot` is the index
close, which is not taken at the same moment as the option quotes."

**`data/bhp_prices.csv`**: produced by me on 23 December 2026 with

```python
import yfinance as yf
px = yf.download("BHP.AX", start="2021-01-01", end="2026-01-01", auto_adjust=True,
                 progress=False, multi_level_index=False)
out = px[["Close"]].round(4)
out.index.name = "Date"
out.to_csv("data/bhp_prices.csv")
```

First row `2021-01-04,25.5214`; last row `2025-12-31,43.6888`; 1,264 rows. Copy my file; do not
download again, because adjusted prices change whenever a dividend is paid and the reference numbers
in notebook 4 depend on this exact file. README entry: "BHP Group (ASX: BHP, yfinance ticker `BHP.AX`)
daily closing prices adjusted for dividends and splits, 4 January 2021 to 31 December 2025, downloaded
from Yahoo Finance with yfinance on 23 December 2026. Adjusted prices are not the prices quoted on the
day."

**`data/zero_curve_illustrative.csv`**: typed in, not market data. Exact content:

```text
maturity_years,zero_rate
0.25,0.0400
0.5,0.0410
1,0.0425
2,0.0450
3,0.0470
5,0.0500
```

README entry: "Six illustrative continuously compounded zero rates, chosen to slope upwards so the
effect of the curve is visible. Not market data. In week 3 you bootstrapped a curve like this from
bills and bonds."

---

## 3. Shared module API

Conventions for all five modules: double quotes; NumPy-style docstrings in the FM_intro
`finance_tools.py` layout ("Parameters", "Returns", and "Raises" where relevant); every rate is a
continuously compounded annual decimal; every time is in years; volatility is an annualised decimal;
no printing and no plotting inside pricing functions; no module-level code other than imports and
constants; no global random state anywhere. A module's top docstring names the notebook that teaches it.

**The S and S0 rule (D4), stated once in notebook 3 and in the glossary**: in formulas and prose
today's price is `S0` and the price at expiry is `S_T`. The functions in `black_scholes.py` keep week
1's parameter name `S` so that week 1 calls such as `black_scholes_call(S=200, K=50, T=1, r=0.05,
sigma=0.20)` keep working. Every function new this week uses `S0`.

**`option_type` rule (all modules)**: a string, compared after `.lower()`; `"call"` or `"put"`;
anything else raises `ValueError('option_type must be "call" or "put", got ...')`. This fixes E8:
`"Call"` now prices a call, and `"c"` raises.

### 3.1 `black_scholes.py` (taught in notebook 3; `implied_volatility` in notebook 6)

Imports: `numpy as np`, `scipy.optimize.brentq`, `scipy.stats.norm`.

Input validation shared by every function below: each of `S`, `K`, `T`, `sigma` is converted with
`np.asarray(value, dtype=float)` and must be strictly positive in every element, otherwise
`ValueError("<name> must be positive, got <value>")`. `r` may be any real number. All functions accept
scalars or NumPy arrays (broadcast together) for `S, K, T, r, sigma` and return NumPy scalars
(`np.float64`, which behaves as a `float`) for scalar input and arrays for array input.

| Function | Signature | Returns | Notes |
|---|---|---|---|
| `black_scholes_d1_d2` | `(S, K, T, r, sigma)` | tuple `(d1, d2)` | `d1 = (ln(S/K) + (r + sigma**2/2) T) / (sigma sqrt(T))`, `d2 = d1 - sigma sqrt(T)`. |
| `black_scholes_call` | `(S, K, T, r, sigma)` | tuple `(price, delta)` | **Week 1's interface, unchanged (C9).** `price = S N(d1) - K exp(-rT) N(d2)`, `delta = N(d1)`. The docstring repeats week 1's assumptions sentence word for word: "European exercise (only at expiry), no dividends, constant annualised volatility and risk-free rate, and continuous compounding." |
| `black_scholes_put` | `(S, K, T, r, sigma)` | tuple `(price, delta)` | `price = K exp(-rT) N(-d2) - S N(-d1)`, `delta = N(d1) - 1`. Note for notebook 3: the put students wrote in week 1 Exercise 5 returned a price only; this one returns `(price, delta)` to match the call. |
| `black_scholes` | `(S, K, T, r, sigma, option_type="call")` | price only | **Existing public name on `main`, kept for the labs repository (C2).** Calls the two functions above and returns element `[0]`. Same results as before for `"call"` and `"put"`; fixes E8 and E9. |
| `black_scholes_vega` | `(S, K, T, r, sigma)` | vega | `S n(d1) sqrt(T)`: change in price per 1.00 change in `sigma` (divide by 100 for "per volatility point"). Same for calls and puts. |
| `black_scholes_greeks` | `(S, K, T, r, sigma, option_type="call")` | dict with keys `"delta"`, `"gamma"`, `"vega"`, `"theta"`, `"rho"` | Raw units: delta per 1 of S; gamma per 1 of S, squared; vega per 1.00 of sigma; theta per year of calendar time passing (negative for a long option in the standard example); rho per 1.00 of r. No hidden division by 100 or 365 (the `2025` branch version scaled them silently). Used only in notebook 8. |
| `implied_volatility` | `(price, S, K, T, r, option_type="call", low=1e-4, high=5.0)` | float | Scalars only. Finds `sigma` with `black_scholes(S, K, T, r, sigma, option_type) == price` by `brentq` on `[low, high]`. Raises `ValueError` if `price` is not strictly inside the no-arbitrage range (call: `max(S - K exp(-rT), 0)` to `S`; put: `max(K exp(-rT) - S, 0)` to `K exp(-rT)`), with the range in the message, and `ValueError` if the root is outside `[low, high]`. The first six parameters are in the same order as the `2025` branch function of the same name. |

Names that existed on the `2025` and `jason` branches but not on `main` (`black_scholes_call`
returning a float, `black_scholes_put` returning a float) cannot have been imported from `main` by the
labs repository; the tuple-returning versions follow C9. Risk recorded as Q2.

### 3.2 `binomial.py` (taught in notebook 2)

Imports: `numpy as np`, `matplotlib.pyplot as plt` (for the plot helper only).

| Function | Signature | Returns | Behaviour |
|---|---|---|---|
| `crr_parameters` | `(T, r, sigma, n_steps)` | tuple `(u, d, p, dt)` | `dt = T / n_steps`, `u = exp(sigma sqrt(dt))`, `d = 1/u`, `p = (exp(r dt) - d) / (u - d)`. `ValueError` if `n_steps` is not a whole number of at least 1, if `T <= 0` or `sigma <= 0`, or if `d < exp(r dt) < u` fails (message: "no-arbitrage condition d < exp(r * dt) < u fails: use more steps"). |
| `binomial_tree` | `(S0, K, T, r, sigma, n_steps, option_type="call", american=False)` | tuple `(share_tree, option_tree)` | Two float arrays of shape `(n_steps + 1, n_steps + 1)` indexed `[ups, step]`: row = number of up moves so far, column = time step; entries with `ups > step` are `np.nan`. Written with explicit `for` loops so it can be read against the hand calculation. `share_tree[ups, step] = S0 * u**ups * d**(step - ups)`. Backward induction: `value = exp(-r dt) * (p * option_tree[ups + 1, step + 1] + (1 - p) * option_tree[ups, step + 1])`; if `american`, the larger of that and the immediate exercise payoff at the node. For display. |
| `binomial_price` | `(S0, K, T, r, sigma, n_steps, option_type="call", american=False)` | float | Same number as `binomial_tree(...)[1][0, 0]`, computed with one 1-D array per step (fast: 5,000 steps took 0.05 s here). |
| `plot_binomial_tree` | `(share_tree, option_tree=None, ax=None)` | the Matplotlib axes | Draws nodes at `(step, 2 * ups - step)` joined by grey lines, each labelled with the share price to 2 decimals and, if `option_tree` is given, the option value on a second line. Matplotlib only (no networkx, no seaborn). Creates a figure if `ax` is `None`. Intended for `n_steps <= 6`; raises `ValueError` above 10. Students are told they do not need to read this function. |

### 3.3 `monte_carlo.py` (taught in notebooks 4 and 5)

Imports: `numpy as np`, `scipy.stats.norm` (for the geometric Asian closed form).

**`rng` is a required argument with no default in every simulating function** (C7, D6): a
`numpy.random.Generator` made by the caller with `np.random.default_rng(seed)`. Passing anything else
(for example an integer) raises `TypeError("rng must be a numpy Generator, for example np.random.default_rng(42)")`.

| Function | Signature | Returns | Behaviour |
|---|---|---|---|
| `simulate_terminal_prices` | `(S0, mu, sigma, T, n_paths, rng)` | 1-D array, length `n_paths` | One exact step: `z = rng.standard_normal(n_paths)`; `S0 * exp((mu - sigma**2/2) T + sigma sqrt(T) z)`. |
| `simulate_gbm_paths` | `(S0, mu, sigma, T, n_steps, n_paths, rng)` | tuple `(times, paths)` | `times = np.linspace(0, T, n_steps + 1)`; `paths` has shape `(n_steps + 1, n_paths)`: **row 0 is `S0` for every path**, each column is one path. Draws `z = rng.standard_normal((n_steps, n_paths))`; `log_returns = (mu - sigma**2/2) dt + sigma sqrt(dt) z`; `paths[1:] = S0 * exp(cumsum(log_returns, axis=0))`. The draw order (one call, shape `(n_steps, n_paths)`) is part of the specification because the reference numbers depend on it. |
| `monte_carlo_estimate` | `(payoffs, discount_factor)` | tuple `(price, standard_error)` of floats | `discounted = discount_factor * payoffs`; `price = discounted.mean()`; `standard_error = discounted.std(ddof=1) / sqrt(len(discounted))`. `ValueError` if fewer than 2 payoffs. |
| `monte_carlo_european` | `(S0, K, T, r, sigma, n_paths, rng, option_type="call")` | `(price, standard_error)` | `simulate_terminal_prices` with `mu = r`, payoff, then `monte_carlo_estimate(payoffs, exp(-r T))`. |
| `monte_carlo_asian_call` | `(S0, K, T, r, sigma, n_steps, n_paths, rng, average="arithmetic")` | `(price, standard_error)` | `simulate_gbm_paths` with `mu = r`; the average is taken over the `n_steps` monitoring dates `T/n_steps, 2T/n_steps, ..., T` (**rows 1 onward: the starting price is not in the average**); `average` is `"arithmetic"` or `"geometric"` (else `ValueError`); payoff `max(average - K, 0)`. The docstring states "discretely monitored at n_steps equally spaced dates". |
| `geometric_asian_call` | `(S0, K, T, r, sigma, n_steps)` | float | Closed form for the discretely monitored geometric-average call, used as a known value: with `n = n_steps`, `m = ln(S0) + (r - sigma**2/2) T (n + 1) / (2n)`, `v = sigma**2 T (n + 1)(2n + 1) / (6 n**2)`, `d2 = (m - ln K)/sqrt(v)`, `d1 = d2 + sqrt(v)`, price `= exp(-rT) (exp(m + v/2) N(d1) - K N(d2))`. With `n_steps = 1` it equals the Black-Scholes call (checked: 10.450584). |

Input checks for all: `S0, sigma, T > 0`, `n_steps` and `n_paths` whole numbers of at least 1, else `ValueError`.

The old notebook functions `gbm_direct`, `gbm_iterative`, `gbm_multiple_paths` and `monte_carlo_call`
lived only in notebook cells, so no other repository can import them; they are not kept. `gbm_direct`
(with its bug) reappears as a labelled "find the bug" exercise in notebook 4.

### 3.4 `option_chain.py` (taught in notebook 6)

Imports: `numpy as np`, `pandas as pd`. Module constant `QUOTE_DATE = pd.Timestamp("2025-01-29")`.

| Function | Signature | Returns | Behaviour |
|---|---|---|---|
| `load_option_chain` | `(path="data/spx_option_chain_2025-01-29.csv", quote_date=QUOTE_DATE)` | DataFrame, 24,858 rows, 16 columns | Reads the CSV and renames columns to: `expiry` (datetime), `last`, `net_change`, `bid`, `ask`, `volume`, `vendor_iv`, `vendor_delta`, `vendor_gamma`, `open_interest`, `strike`, `option_type` (lower case `"call"`/`"put"`), `spot`; adds `days_to_expiry` (calendar days from `quote_date`), `T = days_to_expiry / 365`, `mid = (bid + ask) / 2`. Drops nothing. |
| `clean_option_chain` | `(chain, min_days=7, min_bid=0.5)` | DataFrame | Three filters in this order: (1) drop every row whose `(expiry, strike, option_type)` key occurs more than once (`duplicated(key, keep=False)`); (2) keep `days_to_expiry >= min_days`; (3) keep `bid >= min_bid` and `ask > bid`. Sorted by the key, index reset. Row counts on the committed file: 24,858, then 18,110, then 15,684, then **14,900** (51 expiries). |
| `implied_forward` | `(strikes, call_prices, put_prices)` | tuple `(forward, discount_factor)` of floats | Fits the straight line `call - put = intercept + slope * strike` with `np.polyfit(strikes, call - put, 1)`; by put-call parity `slope = -DF` and `intercept = DF * F`, so `discount_factor = -slope`, `forward = intercept / discount_factor`. `ValueError` if fewer than 2 strikes or if `slope >= 0`. |

### 3.5 `discounting.py` (taught in notebook 7)

```python
try:
    from curve_classes_and_functions import ZeroCurve   # installed from FM_yield_curve (week 3)
    CURVE_AVAILABLE = True
except ImportError:
    ZeroCurve = None
    CURVE_AVAILABLE = False
```

| Name | Signature | Returns | Behaviour |
|---|---|---|---|
| `CURVE_AVAILABLE` | constant | bool | `True` if the week 3 package imported. |
| `load_zero_curve` | `(path="data/zero_curve_illustrative.csv")` | a week 3 `ZeroCurve` | Reads the CSV, sorts by `maturity_years`, calls `curve.add_zero_rate(maturity, rate)` for each row **in increasing maturity order**. Raises `ImportError("fm-yield-curve is not installed ...")` with the one-line install command if `CURVE_AVAILABLE` is `False`. |
| `flat_zero_curve` | `(rate, max_maturity=30.0)` | a week 3 `ZeroCurve` | One node at `max_maturity` with zero rate `rate`. Same `ImportError` rule. |
| `discount_factor` | `(T, curve=None, flat_rate=None)` | float | If `curve is None`: `exp(-flat_rate * T)` (`ValueError` if `flat_rate` is also `None`). If a curve is given: let the positive nodes be those with maturity greater than 0. `T` beyond the last node: `ValueError`. `0 <= T <=` first positive node: `exp(-first_node_zero_rate * T)` (flat zero rate to the first node). Otherwise `curve.get_discount_factor(T)`. `T < 0`: `ValueError`. |
| `zero_rate` | `(T, curve=None, flat_rate=None)` | float | `-ln(discount_factor(T, curve, flat_rate)) / T`; `ValueError` if `T <= 0`. |

`discount_factor` reads only `curve.maturities`, `curve.zero_rates` and `curve.get_discount_factor`,
which exist with the same meaning in both the current public `main` of FM_yield_curve and the fixed
working tree. The two edge rules it applies itself (flat to the first node, error beyond the last)
are exactly FM_yield_curve decision 12, so results are identical on both versions. **Ran**: same eight
numbers from `main` installed by pip and from the fixed working tree; `main` on its own returns a
wrong discount factor before the first node (0.99652 at T = 0.1 where exp(-0.04 x 0.1) = 0.99601) and an
`IndexError` beyond the last node, which is why the guard is in this module and not left to the class.

### 3.6 Reusing the week 3 curve: options compared, and the recommendation

| Option | How it works | For | Against |
|---|---|---|---|
| A. Git URL line in `requirements.txt`, pinned | `fm-yield-curve @ git+https://github.com/howesrichard/FM_yield_curve@<ref>`; the devcontainer installs it; notebooks `import` it like any library. | Real reuse with no copied code; works from a fresh kernel; teaches "your own code can be a package" (cross-course C30). Verified today. | If the line fails, plain `pip install -r requirements.txt` installs nothing at all; needs network access to GitHub; an unpinned ref would let a week 3 change break week 6. |
| B. Optional section, guarded import only | Notebook 7 tries the import; if missing, a note tells the student to run `%pip install git+...`; otherwise flat rate. | Core install can never fail because of it. | For most students the curve would be absent, so C16 would be met only on paper; a `%pip` cell is against the notebook standard. |
| C. Copy the two `.py` files into this repository | | Offline. | Ruled out by the task: hand-copied code drifts (the week 3 fix would never arrive). |
| D. Git submodule | | Pins a commit. | Codespaces and beginners handle submodules badly; not taught. |

**Recommendation: A and B together.** Deliver the package through the pinned `requirements.txt` line
(A), and make every use go through `discounting.py`, whose guarded import (B) falls back to a flat
rate with a visible message. Pin now to the commit that is public `main` today,
`c503301e0f068611270c785c9dd6609044a22263` (**Ran**: installs, and through `discounting.py` gives the
reference numbers). When the fixed week 3 modules are merged, the owner tags FM_yield_curve (suggested
tag `v2026.1`) and this line changes to `@v2026.1`; nothing else changes, because `discounting.py`
gives identical results on both versions. The fixed week 3 code is at present neither committed nor
pushed (it is an uncommitted working tree on `claude/sharp-planck-t3qsvl`), so it cannot be pinned yet.
The installed distribution is named `fm-yield-curve` and provides the top-level modules
`curve_classes_and_functions` and `instrument_classes`; neither clashes with a module here.

### 3.7 Reference values the module builder must reproduce (all **Ran**)

Standard example `S0 = 100, K = 100, T = 1, r = 0.05, sigma = 0.20` unless stated. Tests use
`pytest.approx(value, abs=1e-6)` for closed forms and trees, and standard-error bounds for Monte Carlo.

**Black-Scholes**

| Quantity | Value |
|---|---|
| d1, d2 | 0.35, 0.15 |
| N(d1), N(d2), N(-d2) | 0.636831, 0.559618, 0.440382 |
| Call price, call delta | 10.450584, 0.636831 |
| Put price, put delta | 5.573526, -0.363169 |
| Parity: call - put = S - K exp(-rT) | 4.877058 (residual below 1e-12) |
| S N(d1); K exp(-rT) N(d2) | 63.683065; 53.232482 |
| Vega (per 1.00 of sigma) | 37.524035 (0.375240 per volatility point; repricing at sigma = 0.21 adds 0.375704) |
| Gamma | 0.018762 |
| Theta, call; put (per year) | -6.414028; -1.657880 (per day, divided by 365: -0.017573; -0.004542) |
| Rho, call; put (per 1.00 of r) | 53.232482; -41.890461 |
| Week 1 example `(100, 95, 1, 0.05, 0.20)` | call 13.346465, delta 0.727897; put 3.713260, delta -0.272103 |
| Week 1 extremes | `(200, 50, ...)`: call 152.438529, delta 1.000000; `(50, 200, ...)`: call 3.3e-11 |
| Other sets (from the review) | `(45, 50, 1, 0.05, 0.25)`: call 3.434907, put 5.996378; `(100, 110, 0.25, 0.03, 0.40)`: call 4.529128, put 13.707214 |
| Array input, S = 80, 90, 100, 110, 120 | call 1.8594, 5.0912, 10.4506, 17.6630, 26.1690; delta 0.2219, 0.4298, 0.6368, 0.7958, 0.8965 |
| Calls and puts at K = 80, 90, 100, 110, 120 | calls 24.5888, 16.6994, 10.4506, 6.0401, 3.2475; puts 0.6872, 2.3101, 5.5735, 10.6753, 17.3950 |
| Call by sigma = 0.1, 0.2, 0.3, 0.4 | 6.8050, 10.4506, 14.2313, 18.0230 |
| Call by T = 1, 0.5, 0.25, 1/12, 0.01 | 10.4506, 6.8887, 4.6150, 2.5121, 0.8229 |
| `black_scholes(..., "Call")`, `"put"`, `"c"` | 10.450584; 5.573526; `ValueError` |
| `T = 0`, `sigma = 0`, `S = -1` | `ValueError` each |
| `implied_volatility` of 10.450584 (call), 5.573526 (put) | 0.200000, 0.200000 |
| `implied_volatility` of call prices 12.00, 8.00 | 0.241117, 0.133776 |
| `implied_volatility` of call prices 4.00, 101.00 | `ValueError` (range 4.8771 to 100) |
| Illustrative BHP: `(45, 46, 0.25, 0.04, 0.25)` | call 1.995295, delta 0.486705; put 2.537587. Put with K = 44: 1.561803, delta -0.373619. Implied volatility of a call price of 2.20: 0.272813 |

**One-step and two-step trees by hand**

| Case | Values |
|---|---|
| One step, S0 = 100 to 120 or 90, K = 100, r = 0 | p = 1/3; call: delta 2/3, borrow 60.0000, price 6.666667 |
| Same, r = 0.05, T = 1 | p = 0.504237; call: delta 2/3, borrow 57.073765, price 9.592901; put: delta -1/3, price 4.715844; parity 9.592901 - 4.715844 = 4.877058 |
| Two steps of one year, u = 1.2, d = 0.9, r = 0.05, K = 100 | p = 0.504237; call: 44, 8, 0 at expiry; 24.877058 (up), 3.837160 (down); **13.741703** today. Call delta: 0.701330 today, 1.000000 at the up node, 0.296296 at the down node. European put: 0, 0, 19 at expiry; 0 (up), 8.960103 (down); **4.225444** today. American put: at the down node (share 90) exercising pays 10 > 8.960103, so the node is worth 10; **4.715844** today. Parity (European): 13.741703 - 4.225444 = 100 - 100 exp(-0.10) = 9.516258 |
| Exercise: S0 = 50 to 60 or 45, K = 50, r = 0.04, T = 0.5, put | p = 0.400671; delta -1/3; lend 19.603973; price 2.937307 |

**CRR**

`crr_parameters(1, 0.05, 0.2, n)`: n = 1: u 1.221403, d 0.818731, p 0.577493; n = 2: 1.151910, 0.868123, 0.553908;
n = 3: 1.122401, 0.890947, 0.543777, dt 0.333333. `crr_parameters(1, 0.05, 0.3, 4)`: 1.161834, 0.860708, 0.504342, 0.25.

Three-step tree (rows are `ups` 0 to 3, columns are steps 0 to 3; blank = NaN):

```text
share:   100.0000   89.0947   79.3787   70.7222      call:  11.0439   3.5007   0.0000   0.0000
                   112.2401  100.0000   89.0947                      17.7139   6.5459   0.0000
                             125.9784  112.2401                               27.6312  12.2401
                                       141.3982                                        41.3982
European put:  6.1668  11.1275  18.9684  29.2778     American put:  6.4996  11.8691  20.6213  29.2778
                        2.1954   4.8930  10.9053                             2.1954   4.8930  10.9053
                                 0.0000   0.0000                                      0.0000   0.0000
                                          0.0000                                               0.0000
```

(The only node that differs is `[0, 2]`: share 79.3787, continuation 18.9684, exercise 20.6213.)

| n_steps | European call | European put | American put | Call error against 10.450584 |
|---|---|---|---|---|
| 1 | 12.162285 | 7.285227 | 7.285227 | +1.711701 |
| 2 | 9.540501 | 4.663444 | 5.737654 | -0.910082 |
| 3 | 11.043871 | 6.166814 | 6.499560 | +0.593288 |
| 4 | 9.970523 | 5.093465 | 5.882800 | -0.480061 |
| 5 | 10.805934 | 5.928876 | 6.367830 | +0.355350 |
| 10 | 10.253409 | 5.376351 | 6.004259 | -0.197175 |
| 11 | 10.611200 | 5.734143 | 6.213768 | +0.160617 |
| 50 | 10.410692 | 5.533634 | 6.073728 | -0.039892 |
| 51 | 10.485018 | 5.607961 | 6.117955 | +0.034435 |
| 100 | 10.430612 | 5.553554 | 6.082354 | -0.019972 |
| 101 | 10.467955 | 5.590897 | 6.104567 | +0.017371 |
| 500 | 10.446585 | 5.569528 | 6.088810 | -0.003998 |
| 1000 | 10.448584 | 5.571527 | **6.089595** | -0.001999 |
| 5000 | 10.450184 | 5.573126 | 6.090219 | -0.000400 |

The American call equals the European call at every step count (no dividends). Other American puts at
1,000 steps: K = 110: 11.973757 (European Black-Scholes 10.675325); r = 0: 7.963576, equal to the
European tree value; S0 = 80: 20.000000 (exercise now; European 16.982362). Illustrative BHP
`(45, 46, 0.25, 0.04, 0.25)` at 500 steps: American put 2.585798, European put 2.536732.

**Simulation and Monte Carlo** (each line starts from a fresh `rng = np.random.default_rng(seed)`)

| Quantity | Value |
|---|---|
| `simulate_terminal_prices(100, 0.10, 0.2, 1, 100_000, rng)`, seed 42 | mean 110.4411 (theory 110.5171), median 108.1338 (theory 108.3287), mean log return 0.079153 (theory 0.08), sd of log return 0.200742, share above 100: 0.65392 (theory 0.655422) |
| `simulate_gbm_paths(100, 0.08, 0.2, 1, 252, n, rng)`, seed 42 | n = 1: final price 91.0674, path minimum 86.9873, maximum 108.4842. n = 20: mean final price 100.3569. n = 2,000: 108.2989. Theory 108.3287 |
| `monte_carlo_european(...)` call, seed 42, n_paths = 100; 1,000; 10,000; 100,000; 1,000,000 | 7.8258 (SE 1.0120); 9.9120 (0.4483); 10.3452 (0.1477); **10.4205 (0.0468)**; 10.4532 (0.0147) |
| Three calls in a row on one seed-42 generator, 10,000 paths | 10.3452, 10.7439, 10.6588 |
| 200 calls in a row on one seed-1 generator, 10,000 paths | mean 10.4475, sd 0.1538, range 10.0417 to 10.9100, 94% within 1.96 x 0.1473 of 10.4506 |
| `monte_carlo_european(..., option_type="put")`, seed 42, 100,000 | 5.6122 (0.0275) |
| Wrong drift: `simulate_terminal_prices` with mu = 0, 0.05, 0.10, 0.15, seed 42, 100,000, discounted at r | 7.5632 (0.0398); 10.4205 (0.0468); 13.9117 (0.0538); 18.0291 (0.0606). Share of paths above K: 0.45607, 0.55750, 0.65392, 0.74084 (N(d2) = 0.559618) |
| European call from `simulate_gbm_paths` with n_steps = 1, 12, 252, seed 42, 100,000 | 10.4205 (0.0468); 10.5070 (0.0468); 10.4846 (0.0469) |
| Sample sd of the discounted call payoff, seed 42, 100,000 | 14.7899 |
| `monte_carlo_asian_call(100, 100, 1, 0.05, 0.2, 12, 100_000, rng)`, seed 42 | arithmetic **6.1650 (0.0270)**; geometric 5.9478 (0.0262); `geometric_asian_call` with 12 dates: **5.9402** |
| Same with n_steps = 252 | arithmetic 5.7865 (0.0253); geometric 5.5702 (0.0245); closed form 5.5655 |
| Euler against exact, same normals `rng.standard_normal((n_steps, 200_000))`, seed 42 | n_steps 1: Euler 10.2057, exact 10.4634; 4: 10.4133, 10.4513; 12: 10.4852, 10.4971; 52: 10.4488, 10.4504; 252: 10.5015, 10.5021 (SE about 0.033 each) |

Monte Carlo numbers depend on the NumPy bit generator stream. They are stable for `default_rng` across
current NumPy versions, but a test must never assert them to more than the standard error: tests
assert `abs(price - 10.450584) < 3 * standard_error` and `0.04 < standard_error < 0.055` for 100,000 paths.
If a builder's numbers differ from the table in the fourth decimal, check the draw order in section 3.3.

**Option chain** (committed file; `T = days / 365`)

| Expiry | Days | Call-put pairs within 10% of spot | Forward F | Discount factor | Implied r | DF x F | Largest parity residual (index points) | Smile points (0.8F to 1.1F) |
|---|---|---|---|---|---|---|---|---|
| 2025-02-28 | 30 | 219 | 6078.68 | 0.99619 | 4.65% | 6055.50 | 0.362 | 292 |
| 2025-03-31 | 61 | 233 | 6096.76 | 0.99257 | 4.46% | 6051.45 | 0.367 | 321 |
| 2025-06-30 | 152 | 186 | 6154.49 | 0.98179 | 4.41% | 6042.43 | 0.401 | 244 |
| 2025-12-31 | 336 | 48 | 6266.90 | 0.96041 | 4.39% | 6018.82 | 0.439 | 71 |

Implied volatilities (out-of-the-money option nearest each level; decimals):

| Expiry | 0.80 F | 0.90 F | 0.95 F | Nearest to F | 1.05 F | 1.10 F | Lowest (strike) | Largest gap to `vendor_iv` |
|---|---|---|---|---|---|---|---|---|
| 2025-02-28 | 0.3534 | 0.2223 | 0.1695 | 0.1249 | 0.1036 | 0.1154 | 0.1036 (6385) | 0.0044 |
| 2025-03-31 | 0.2926 | 0.2012 | 0.1614 | 0.1249 | 0.1044 | 0.1067 | 0.1026 (6530) | 0.0020 |
| 2025-06-30 | 0.2472 | 0.1885 | 0.1602 | 0.1335 | 0.1155 | 0.1085 | 0.1085 (6750) | 0.0007 |
| 2025-12-31 | 0.2207 | 0.1832 | 0.1647 | 0.1444 | 0.1281 | 0.1184 | 0.1184 (6850) | 0.0003 |

The trap shown in notebook 6, for the 6040 strike: using the file's spot with no dividends, the call
implies 0.1436 and the put 0.1202 (28 February), 0.1380 and 0.1257 (31 March); using `DF x F` in place of
the spot, call and put agree: 0.1303 and 0.1305; 0.1309 and 0.1310.

**Discounting** (illustrative curve; identical with the `main` package and the fixed working tree)

| T | Discount factor | Zero rate |
|---|---|---|
| 0.1 | 0.99600799 | 0.040000 |
| 0.25 | 0.99004983 | 0.040000 |
| 0.75 | 0.96899096 | 0.042000 |
| 1 | 0.95839047 | 0.042500 |
| 1.5 | 0.93589686 | 0.044167 |
| 2.5 | 0.89092057 | 0.046200 |
| 3 | 0.86848931 | 0.047000 |
| 5 | 0.77880078 | 0.050000 |
| 6 | `ValueError` | |

Without a curve, `discount_factor(1, flat_rate=0.05)` = 0.95122942; `discount_factor(1, flat_zero_curve(0.05))` is the same.
Black-Scholes at-the-money prices (S = K = 100, sigma = 0.20) with `r = zero_rate(T, curve)`: T = 0.25: call 4.4852, put 3.4902;
T = 0.75: call 8.4565; T = 1: call 10.0552, put 5.8942; T = 2: put 6.9951; T = 3: call 20.4595, put 7.3084. With one flat rate of
4.25% for every expiry: T = 0.25: 4.5175, 3.4606; T = 1: 10.0552, 5.8942; T = 2: put 7.1936; T = 3: 19.7691, 7.7984.
Monthly forward rates implied by the curve over the first year: 0.040 (months 1 to 3), 0.042 (4 to 6), 0.044 (7 to 12).

---

## 4. Per-notebook specification

### 4.0 Rules common to every notebook

- Template (C6): `# N. Title`; one motivating paragraph; "**By the end of this notebook you will be able to:**" (3 to 5 bullets); `## Before you start` (prerequisites with pointers, and the time estimate); numbered `##` sections in small steps, each code cell followed by a "**What happened**" or "**Does this make sense?**" note where there is something to see; "**Predict the output**" prompts as specified; `## Your turn` with the exercises, each followed by an empty code cell `# Exercise N: write your code here` and a collapsed `<details><summary>Solution</summary>` block whose code the builder has executed; `## Recap` (bullets); `## Next` (one line).
- First code cell holds all imports. Standard first lines: `import numpy as np`, `import matplotlib.pyplot as plt`, then the module imports for that notebook. No `pip` cells.
- Every notebook starts its code with the standard example as named variables: `S0 = 100`, `K = 100`, `T = 1`, `r = 0.05`, `sigma = 0.20` (notebook 1 introduces them; later notebooks say "the week's standard example").
- Randomness: every cell that simulates begins with `rng = np.random.default_rng(42)` and passes `rng` on, so each cell gives the same output however often it is rerun. The only exceptions are the two cells that deliberately reuse a generator (notebook 4 section 3 and notebook 5 section 4), which say so.
- Plots: `plt.figure(figsize=(8, 4))` style from week 1 for single charts; `fig, axes = plt.subplots(...)` only where two or more panels are needed, introduced in notebook 1 section 3. Axis labels and a title on every chart; mathtext (`r"$S_T$"`), never Unicode subscripts (X10). Plot code sits in the notebook cell, not inside a function (P6), except `plot_binomial_tree`.
- Words: "share" (not "stock"), "expiry" (not "expiration" or "maturity" for options), "volatility", Australian spelling ("discretise", "annualised", "visualise"), no em dashes. Prices in the standard example are unitless; BHP numbers are labelled "illustrative" unless they come from `data/bhp_prices.csv`.
- Deliberate errors are announced in the markdown cell above ("**This cell raises an error on purpose**") and in a comment on the line.
- Runs top to bottom from a fresh kernel in the repository root; outputs committed; kernel metadata `python3`.
- Each notebook has at least one `assert` against a known value (C15), listed below.
- New Python is introduced where first used, with a one-line pointer if an earlier week taught it. The full list for the week (G12): `np.maximum` (nb 1), `fig, axes = plt.subplots(1, 2)` and `axes[0].plot` (nb 1), `np.exp` on arrays (nb 1), `np.full`, `range(n - 1, -1, -1)` (nb 2), `scipy.stats.norm.pdf/cdf/ppf` (nb 3; `norm.cdf` was used in week 1), `raise ValueError` (nb 3, recap), `np.cumsum` and `axis=0` (nb 4; `axis` was taught in week 5), `rng.standard_normal` with a shape tuple (nb 4), `plt.loglog` (nb 5), `np.polyfit` (nb 6; week 4 fitted a regression line), `brentq` (nb 6; taught in week 3), `DataFrame.duplicated`, `pivot` (nb 6), `try`/`except ImportError` (nb 7; `try`/`except` was taught in week 1 notebook 9).

### 4.1 `1_payoffs_and_parity.ipynb` (75 minutes)

**Objectives**: say what a call and a put are and who has the right and who the obligation; draw payoff and profit diagrams for long and short positions and find the break-even price; classify an option as in, at or out of the money and split its price into intrinsic and time value; build a strategy by adding payoff arrays; state put-call parity, explain it by comparing two portfolios, and check it in code.

**Before you start**: week 1 notebook 6 section 10 (`black_scholes_call`) and notebook 8 (NumPy arrays, Matplotlib); week 3 (continuous compounding: 1 paid at time T is worth `exp(-r T)` today).

| § | Content | Worked example and numbers |
|---|---|---|
| 1 | **A fund that wants insurance.** A story before any definition (P3). | A fund holds 1,000 BHP shares at an illustrative 45.00 and fears a fall over the next three months. It buys 10 put contracts (100 shares each [contract size to be confirmed against ASX contract specifications]) with strike 44.00 for an illustrative premium of 1.56 a share (this is the Black-Scholes value with r = 4%, sigma = 25%; say "you will compute this number yourself in notebook 3"). Cost 10 x 100 x 1.56 = 1,560. Two outcomes in a plain-arithmetic cell: BHP at 38.00 (shares lose 7,000, puts pay 6,000, net of premium the fund is down 2,560) and at 50.00 (shares gain 5,000, puts expire worthless, up 3,440). |
| 2 | **Vocabulary** (G3, E13). One table: option, underlying, call, put, strike `K`, expiry `T`, premium, holder (long), writer (short), European (exercise only at expiry), American (exercise at any time up to expiry), contract size, cash or physical settlement. Then two sentences: "The Black-Scholes formula you coded in week 1 prices European options. Notebook 2 shows how to price an American one." Do not state which ASX options are which style as fact unless confirmed (Q5); say "exchange-traded options on individual shares are usually American; index options are usually European". | None. |
| 3 | **Payoff at expiry.** `S_T = np.linspace(50, 150, 201)`; `call_payoff = np.maximum(S_T - K, 0)`; `put_payoff = np.maximum(K - S_T, 0)`. Introduce `np.maximum` against built-in `max`. Introduce `fig, axes = plt.subplots(1, 2, figsize=(11, 4))` in a short box "Two charts side by side" (X9). | K = 100. **Predict the output 1**: what does `max(S_T - K, 0)` do when `S_T` is an array? (Deliberate error: `ValueError: The truth value of an array with more than one element is ambiguous`.) |
| 4 | **Profit is payoff less premium** (G4). State the simplification: the premium is paid today and the payoff arrives at expiry; these diagrams ignore interest on the premium, as is conventional. Long call, long put, short call, short put in a 2 x 2 grid; break-even marked. Premiums come from week 1's function, imported from this week's module with one line of explanation ("the same function, now in `black_scholes.py`"). | Premiums 10.45 (call) and 5.57 (put). Break-evens 110.45 and 94.43. **Predict the output 2**: the share finishes at 105; what is the long call holder's profit? (-5.45: exercised, and still a loss.) Writer's profit is the mirror image; the short call's loss is unlimited. |
| 5 | **Moneyness, intrinsic value and time value.** Definitions; a small DataFrame. | S0 = 100. Calls at K = 90, 100, 110: prices 16.70, 10.45, 6.04; intrinsic 10, 0, 0; time value 6.70, 10.45, 6.04. Puts: 2.31, 5.57, 10.68; intrinsic 0, 0, 10; time value 2.31, 5.57, 0.68. |
| 6 | **Combining positions.** Adding arrays adds payoffs. Two worked: protective put (share plus long 90 put) and covered call (share plus short 110 call), each plotted against the share alone. Close the loop to section 1: the fund's position is a protective put. | Protective put costs 2.31; covered call earns 6.04. |
| 7 | **Put-call parity** (G5). Portfolio A: one call plus cash of `K * exp(-r T)`. Portfolio B: one put plus one share. Both pay `max(S_T, K)`: plot the two payoff arrays on one chart and `assert np.allclose(...)`. Same payoff, so same price today: `C + K exp(-rT) = P + S0`. Needs no model of the share price; it needs European exercise and no dividends. Then use it: put from the week 1 call. Then an arbitrage table: if the put were quoted at 6.00, sell the put, buy the call, short the share, lend `K exp(-rT)`: cash in today 0.43, nothing to pay at expiry in either state. | `call - 100 + 100 * exp(-0.05)` = 5.5735. **Predict the output 3**: if `r` rises and nothing else changes, does `C - P` rise or fall? (Rises: `S0 - K exp(-rT)`.) |

**Your turn** (five): (1) payoff and profit of a short put, K = 100, premium 5.57; break-even; largest loss. Tests section 4. (2) Given S0 = 100 and quoted prices for five options (calls K = 80, 120; puts K = 80, 120; from the reference table: 24.59, 3.25, 0.69, 17.40), classify each and split into intrinsic and time value in a DataFrame. Tests section 5. (3) Long straddle (call and put at 100): profit diagram, cost 16.02, break-evens 83.98 and 116.02. Tests section 6. (4) Bull call spread 100/110: cost 4.41, maximum profit 5.59, break-even 104.41. Tests section 6. (5, harder) Write `put_from_parity(call_price, S0, K, T, r)`; `assert` it gives 5.5735 for the standard example; then a market quotes the put at 5.20: say what to buy and sell and compute the riskless profit today (0.37). Tests section 7.

**Asserts**: `np.allclose(portfolio_a, portfolio_b)`; `abs(put_from_call - 5.573526) < 1e-6`; profit at the break-even price is 0 to within 1e-9.
**Threads**: checking (parity as the first no-arbitrage check). No solver, no AI section.
**Recap and next**: next is the binomial model, "where the premium comes from".
**Resolves**: E13, G3, G4, G5 (first half), P3, P4 (formula no longer shown in this notebook), X8, X9, part of X7.

### 4.2 `2_binomial_model.ipynb` (105 minutes)

**Objectives**: price an option on a one-step tree by building a portfolio of shares and borrowing that copies its payoff; compute the risk-neutral probability and explain why it is not a forecast; build a multi-step CRR tree in code and price European calls and puts; show that the tree price converges to Black-Scholes; price an American put and say when early exercise happens.

**Before you start**: notebook 1 (payoffs, parity); week 3 (`exp(-r T)` discounting); week 1 notebook 3 (`for` loops), notebook 8 (2-D arrays).

| § | Content | Worked example and numbers |
|---|---|---|
| 1 | **One step, no interest.** The share is 100 today and in one year is 120 or 90. A call with K = 100 pays 20 or 0. Build the copy: hold `delta` shares and borrow `B` so the portfolio pays 20 and 0. Two equations, solved in words then in a cell. The price of the call is the cost of the copy. | delta = (20 - 0) / (120 - 90) = 2/3; borrow 60; price 66.667 - 60 = 6.6667. Point out: nobody asked how likely the up move is. |
| 2 | **One step with interest.** Borrowing costs `r` = 5% continuously compounded. Then the shortcut: the number `p = (exp(rT) - d) / (u - d)` with u = 1.2, d = 0.9 makes `price = exp(-rT) * (p * payoff_up + (1 - p) * payoff_down)` give the same answer. Name `p` the **risk-neutral probability**: the up-probability under which the share would earn the risk-free rate. It is a pricing device that falls out of the replication argument, not anyone's forecast (G2). Then the put by both routes, and parity as a check. | Borrow 60 exp(-0.05) = 57.0738; call 9.5929; p = 0.504237; `assert abs(replication_price - risk_neutral_price) < 1e-12`. Put 4.7158; `assert` parity: 9.5929 - 4.7158 = 100 - 100 exp(-0.05). **Predict the output 1**: an analyst is sure the share has an 80% chance of going up. Does the call price change? (No: the copy costs the same.) |
| 3 | **Two steps by hand.** Same u and d, two one-year steps. Work backwards: values at the two middle nodes first, then today. The copy's delta changes from node to node, so the hedge must be adjusted as the share moves. | Call: 44, 8, 0; 24.8771 and 3.8372; 13.7417. Deltas 0.7013 today, 1.0 up, 0.2963 down. |
| 4 | **Choosing u and d from volatility.** CRR: `u = exp(sigma * sqrt(dt))`, `d = 1 / u`. Why the square root: variance adds across time steps, so standard deviation grows with the square root of time (pointer: week 1 annualised with `sqrt(252)`). No-arbitrage condition `d < exp(r dt) < u`. Write `crr_parameters` in a cell. | n = 3: u 1.122401, d 0.890947, p 0.543777. |
| 5 | **The tree in code.** Build the share tree with two loops, show it as a DataFrame (`pd.DataFrame(share_tree).round(2)`, with a sentence on the `[ups, step]` layout), then the option tree backwards (`range(n_steps - 1, -1, -1)` explained). Draw with `plot_binomial_tree`. Then: "the finished functions are in `binomial.py`; from here on we import them", and `assert` the notebook's own number equals `binomial_tree(...)[1][0, 0]`. | Three steps, standard example: call 11.0439 (full trees in section 3.7). |
| 6 | **A faster version.** `binomial_price` keeps only one column at a time. `assert` it matches the loop version for n = 1 to 25, call and put. | 1,000 steps: call 10.4486, put 5.5715. |
| 7 | **Convergence to Black-Scholes.** Table for n = 1, 2, 3, 4, 5, 10, 50, 100, 500, 1,000, 5,000 against week 1's `black_scholes_call`; chart of price against n for n = 1 to 200 showing the sawtooth (odd and even n approach from opposite sides); the error roughly halves when n doubles. Then the salvaged picture: bar chart of the risk-neutral probability of each final node for n = 50 (`scipy.stats.binom.pmf(ups, n, p)` against final share price), with one sentence: "many small up and down moves produce a bell-shaped distribution of log prices; notebook 4 starts from that distribution directly". Right-skewed in price because moves multiply. | Values in section 3.7. `assert abs(binomial_price(..., 1000) - 10.450584) < 0.01`. **Predict the output 2**: will 2 steps give a price above or below 1 step? (Below: 9.54 against 12.16; the sawtooth.) |
| 8 | **American options: the payoff of having a tree.** At each node compare "hold" (the discounted risk-neutral average) with "exercise now" and take the larger. Redo the two-step put by hand: at the down node holding is worth 8.9601 and exercising pays 10. Then `american=True`. The American call on a share that pays no dividends is never exercised early (one sentence: alive it is worth at least `S - K exp(-rT)`, more than the `S - K` from exercising) and equals the European call. | Two steps: European put 4.2254, American 4.7158. 1,000 steps: American put 6.0896, European 5.5715, premium for early exercise 0.518; American call 10.4486 = European. With r = 0 the American and European puts are equal (7.9636). **Predict the output 3**: can an American put ever be worth less than the same European put? (No: it has every right the European has, and more.) |
| 9 | **Using AI well** (the week's single section; fixed format, C15). *Task*: "write a function that prices an American put on a CRR tree". *How to specify it*: give the signature `(S0, K, T, r, sigma, n_steps)`, the units (years, continuously compounded annual rate, annualised volatility), the CRR formulas for u, d and p, "check early exercise at every node including today", "return a float, no printing". *Known values to check against*: the European version must converge to the Black-Scholes put 5.5735; the American put at 1,000 steps is 6.0896; with `r = 0` American equals European; an American call must equal the European call. *When it fails*: do not ask the assistant to "fix it"; run the three-step case and compare node by node with the tree printed in section 5 (the first node that differs locates the bug); typical faults are discounting once instead of at every step, using the real-world probability, and testing exercise against the wrong node's share price; then tell the assistant which node is wrong. Closing line with the AI policy sentence (section 4.9). | None new. |

**Your turn** (five): (1) One-step put by replication and by `p`: S0 = 50 to 60 or 45, K = 50, r = 4%, T = 0.5 (answer 2.9373, delta -1/3, p = 0.4007). Tests sections 1 and 2. (2) `crr_parameters(1, 0.05, 0.3, 4)` by hand in a cell, and `assert d < np.exp(r * dt) < u` (1.161834, 0.860708, 0.504342). Tests section 4. (3) Price a put with K = 110 for n = 10, 100, 1,000 and compare with parity applied to the week 1 call (10.6753). Tests section 7. (4) American against European put for r = 0, 0.02, 0.05, 0.10 at 500 steps; plot the early-exercise premium against r and explain why it is zero at r = 0. Tests section 8. (5, harder) Copy the loop version and make it also return a tree of `True`/`False` for "exercise now"; for 50 steps print, for each step, the highest share price at which exercise is optimal. Tests section 8.

**Asserts**: replication equals risk-neutral price; parity on the one-step tree; loop equals vectorised; tree within 0.01 of Black-Scholes at 1,000 steps; `american_put >= european_put`; American call equals European call to 1e-9.
**Threads**: checking (five asserts); using AI well (section 9).
**Resolves**: G1, G2 (first half), E13 (second half), E20 (picture redrawn from node probabilities; `dt` named correctly; `round`, not `int`), G17, D2, and the `jason` notebook's faults (r = 0 only, printing inside the function, the `sigma = np.log(1.1)` comment, networkx).

### 4.3 `3_black_scholes.ipynb` (90 minutes)

**Objectives**: state the assumptions behind the formula; use `norm.cdf` and `norm.pdf` and say what they return; price European calls and puts with one module that also accepts arrays and rejects bad input; say correctly what N(d2) and N(d1) mean; compute delta and vega and check each by bumping an input.

**Before you start**: week 1 notebook 6 sections 10 and 11 (the function and "your own module"); notebooks 1 and 2 of this week.

| § | Content | Worked example and numbers |
|---|---|---|
| 1 | **The formula you already have** (S2, S3). Recall week 1; notebook 2 showed the tree converging to it. Import from this week's module and show week 1's call still works unchanged. State the S and S0 rule. | `price, delta = black_scholes_call(100, 95, 1, 0.05, 0.20)` prints 13.35 and 0.728, as in week 1. `assert`. |
| 2 | **Assumptions** (G11). Box with week 1's four in week 1's words (European; no dividends before expiry; `sigma` and `r` constant and annualised; continuous compounding), then the two that week 1 left unsaid: the share price follows geometric Brownian motion, so log returns are normal (notebook 4), and trading is frictionless (no costs, shares can be bought, sold short and borrowed against at `r`), which is what made the copy in notebook 2 possible. One line on dividends: for a share or index paying a known dividend yield `q`, replace `S` by `S * exp(-q T)`; notebook 6 does the equivalent with a forward price. | None. |
| 3 | **The normal distribution in ten minutes** (cross-course gap). `z = rng.standard_normal(100_000)`; histogram with `density=True` and `norm.pdf` over it; `norm.cdf(x)` as the share of draws below x, checked by `(z < 0.15).mean()`; `norm.ppf` as the inverse. | `norm.cdf(0.15)` = 0.5596; `norm.cdf(1.96)` = 0.975; `norm.ppf(0.975)` = 1.96. |
| 4 | **The formula, once, readably** (P4). d1, d2, call, put, with all six symbols defined together. Then the meaning, in exactly these words (E3, E4, E5): "**N(d2) is the risk-neutral probability that the call finishes in the money**, the continuous-time counterpart of the tree's `p`. **N(d1) is the call's delta**, the number of shares in the copying portfolio. Neither is a real-world probability." "`S0 N(d1)` is the present value of receiving the share if the option is exercised; `K exp(-rT) N(d2)` is the present value of paying the strike if it is exercised. The call is worth the difference." "d2 is the number of standard deviations by which the risk-neutral expected log price, `ln S0 + (r - sigma**2/2) T`, lies above `ln K`. d1 is d2 plus `sigma sqrt(T)`." A cell computes each piece. | d1 0.35, d2 0.15; N(d1) 0.6368, N(d2) 0.5596; 63.68 - 53.23 = 10.45. |
| 5 | **Reading `black_scholes.py`** (E8, E9, P11). Open the file; three things to notice: NumPy functions in place of `math` so arrays work; a docstring with units and no line-by-line commentary; input checks that `raise ValueError`. Recap `raise` in two sentences. Deliberate error cell: `black_scholes(100, 100, 1, 0.05, 0.20, "c")`. Tell the story: the earlier version of this file priced anything that was not exactly `"call"` as a put, so `"Call"` returned 5.57 with no warning; "a function that guesses is worse than one that stops". | **Predict the output 1**: what does `black_scholes_call(np.array([80, 100, 120]), 100, 1, 0.05, 0.20)` return? (A tuple of two arrays: prices 1.86, 10.45, 26.17 and deltas 0.22, 0.64, 0.90.) |
| 6 | **Price against the share price** (P5). Call price for `S = np.linspace(50, 150, 201)` at T = 1, 0.25 and 0.01 over the payoff from notebook 1: the curve sits above the hockey stick and collapses onto it as expiry approaches. Then price against `sigma` (rising, which notebook 6 will exploit). | At S = 100: 10.45, 4.62, 0.82. By sigma 0.1 to 0.4: 6.81, 10.45, 14.23, 18.02. |
| 7 | **Three checks** (C15). Parity on an array of strikes (`np.allclose`); week 1's deep in and out of the money checks; agreement with the 1,000-step tree to within 0.01. | Section 3.7 values. |
| 8 | **Delta.** `N(d1)` for a call, `N(d1) - 1` for a put. Bump and reprice: `(price(S + h) - price(S - h)) / (2 h)` with h = 0.01. Plot delta against S for call and put. Meaning: the writer of one call holds 0.637 shares to be hedged against a small move; this is the tree's delta from notebook 2 in the limit. | 0.636831 both ways (bump 0.6368306); put -0.363169. |
| 9 | **Vega.** `black_scholes_vega`: per 1.00 of sigma, so divide by 100 for one volatility point. Bump check. Plot against S: largest near the money. Same for a call and a put (parity: the difference between them does not depend on sigma). | 37.524; one point of volatility is worth about 0.375 (reprice at 0.21: +0.3757). **Predict the output 2**: which has the larger vega, the at-the-money call or the K = 150 call? |
| 10 | **Where does sigma come from?** Two sentences: it is the one input that cannot be looked up. Notebook 4 estimates it from past prices; notebook 6 backs it out of option prices. | None. |

**Your turn** (five): (1) Price a put and its delta for `(100, 110, 0.5, 0.03, 0.30)` and `assert` parity against the call. Tests sections 5 and 7. (2) Build a DataFrame of call and put prices, intrinsic and time value for K = 80 to 120 in steps of 10 with one array call (section 3.7 row). Tests section 5. (3) Plot the European put price against S for T = 1 with the payoff; find where the price is below intrinsic value and explain (deep in the money the strike is received only at expiry, so the put is worth about `K exp(-rT) - S`); link to the American put of notebook 2. Tests section 6. (4) Bump-and-reprice vega with h = 0.0001 and compare with `black_scholes_vega`; then the delta and vega of a straddle. Tests sections 8 and 9. (5, harder) You wrote one call and hold 0.6368 shares. Compute the profit or loss of the combined position if the share jumps at once to 99, 101, 90 and 110; explain why the hedge works for small moves and loses for large ones in either direction. Tests section 8 and prepares the optional delta-hedging section.

**Asserts**: week 1 numbers; parity residual below 1e-10 on an array; analytic delta and vega within 1e-5 of bumped values; tree agreement.
**Threads**: checking. No solver. No AI section.
**Resolves**: E3, E4, E5, E8, E9, G8 (delta and vega), G11, S2, S3, P4, P5, P11, X1 (outputs), D4.

### 4.4 `4_simulating_share_prices.ipynb` (80 minutes)

**Objectives**: explain why log returns are the natural thing to simulate; simulate one path and many paths of geometric Brownian motion reproducibly with an explicit generator; explain in words where the minus half sigma squared comes from and the difference between the mean and the median price; list the properties of the model correctly; estimate volatility from data and say where the model does not fit.

**Before you start**: week 1 notebook 8 (log returns, `default_rng`, histograms, `sqrt(252)`); week 2 (returns from real prices); week 5 (2-D arrays and `axis`); notebook 3 section 3 (the normal distribution).

| § | Content | Worked example and numbers |
|---|---|---|
| 1 | **From two outcomes to many.** The tree gave the share two moves per step. Shrink the step and the log of the price change over any period becomes normal. This notebook starts from that. | Refer to notebook 2 section 7's bar chart. |
| 2 | **Log returns add.** `S_T = S0 * exp(sum of log returns)`; a price built this way can never be negative. | Three illustrative daily log returns added and exponentiated. |
| 3 | **The model in one line** (G9). Over a step of length `dt` the log return is normal with mean `(mu - sigma**2/2) * dt` and standard deviation `sigma * sqrt(dt)`, independent of every other step. `sqrt(dt)` because variance adds. Simulate one path with a loop (`n_steps = 252`, `mu = 0.08`), plot it. Then the same path without a loop: `np.cumsum` of the same draws, with the starting price put in front; `assert np.allclose(loop_path, cumsum_path)` (the teaching moment E1 asked for; S4: define one, run it, then the next). Show the SDE `dS = mu S dt + sigma S dW` once, as "the shorthand you will see in textbooks", with a one-sentence reading; say this exact-step recipe is not an approximation (E12). | Seed 42: final price 91.07, low 86.99, high 108.48. **Predict the output 1**: run the cell again; then run a second cell that draws another path from the *same* `rng` without recreating it. Same path or different? (Same; different. The generator moves on each time it is used.) |
| 4 | **Where the minus half sigma squared comes from** (G9, E14, D9). In words: up 10% then down 10% leaves 99, not 100. The average simple return is 0 but the average log return is -0.5%, and half the variance of a plus or minus 10% move is 0.1**2 / 2 = 0.5%. Volatility drags the typical (median) outcome below the average outcome. So: "`mu` is the growth rate of the *expected* price: `E[S_T] = S0 exp(mu T)`. The average log return is `mu - sigma**2/2`, and the median price is `S0 exp((mu - sigma**2/2) T)`." Check by simulating 100,000 terminal prices. Name Ito's lemma as the formal derivation, out of scope. | mu = 0.10: mean 110.44 against 110.52; median 108.13 against 108.33; mean log return 0.0792 against 0.08. `assert` the mean is within 3 standard errors. |
| 5 | **Many paths at once.** `simulate_gbm_paths` from `monte_carlo.py`: read it; the array is `(n_steps + 1, n_paths)`, one column per path, row 0 the starting price. Plot 20 paths with their average and the theoretical mean `S0 exp(mu t)`; they disagree visibly; rerun with 2,000 paths (plot only the average) (P7). | mu = 0.08. 20 paths: average final price 100.36 against 108.33. 2,000 paths: 108.30. "An average of 20 is noisy. Notebook 5 measures how noisy." |
| 6 | **What mu and sigma do** (P8). One row of three panels, sigma = 0.1, 0.2, 0.4, five paths each, `sharey=True`, every panel made from a generator with the same seed, and the sentence "every panel uses the same random draws, so the differences are due only to sigma". Invite: "set `mu = 0.20` and rerun". | Replaces the 3 x 3 grid. |
| 7 | **The distribution of the price** (P9). Histograms of the price at t = 0.25, 0.5 and 1 from 100,000 paths in three panels with `sharex=True`; mark the mean and the median; overlay the lognormal density computed in the cell. Two sentences of interpretation: wider with time, skewed to the right, never below zero. | mu = 0.10, sigma = 0.20; at t = 1 mean 110.52, median 108.33. **Predict the output 2**: is the median above or below the mean? |
| 8 | **Properties of the model, stated correctly** (E6, E7). Exactly this list: (1) Log returns over any period are normally distributed, so the price is lognormally distributed and stays strictly positive. (2) Log returns over periods that do not overlap are independent. (3) The volatility of returns is constant, so the typical dollar move is proportional to the price. (4) Paths are continuous: no jumps. (5) The future depends only on today's price, not on how the price got here. | None. |
| 9 | **Does it fit real prices?** (G10, G11). Load `data/bhp_prices.csv` (default); an optional cell behind `USE_LIVE_DATA = False` shows the yfinance call with a `try`/`except` fallback to the CSV, as in week 1 notebook 9. Daily log returns; annualised volatility; histogram against a normal density with the same mean and standard deviation; count the days more than three standard deviations from the mean against what a normal distribution predicts. What the model gets wrong: fat tails, and volatility that changes over time. Also: five years of data pin down volatility far better than the average return (standard error of the annual mean is about sigma / sqrt(5), 11 percentage points), which is one reason it matters that option prices will turn out not to depend on `mu`. Caveat: BHP pays dividends, so the no-dividend formula is only illustrative for it. | 1,263 returns; annualised volatility 25.5% (2025 alone: 23.6%); mean log return 10.7% a year; 14 days beyond three standard deviations against 3.4 expected; largest fall -7.3% in a day. |

**Your turn** (five): (1) Simulate one path with weekly steps for two years with your own seed and plot it; `assert` the first value is `S0`. Tests section 3. (2) From 100,000 terminal prices with mu = 0.10, sigma = 0.20, T = 1, compute the mean and standard deviation of the log return and compare with 0.08 and 0.20. Tests section 4. (3) Estimate by simulation the real-world probability that the share finishes below 80 and compare with `norm.cdf((np.log(0.8) - 0.08) / 0.2)` = 0.0648. Tests sections 4 and 7. (4) Annualised volatility of BHP in 2025 only against the five-year figure. Tests section 9. (5, harder) **Find the bug.** Given this function, which the notebook presents as "a colleague's shortcut" (it is the old `gbm_direct`, rewritten to take `rng`): `W = rng.standard_normal(n_steps + 1)`; `W = np.cumsum(W) * np.sqrt(dt)`; `W[0] = 0`; `S = S0 * np.exp((mu - 0.5 * sigma**2) * t + sigma * W)`. Paths look fine. Check the variance of the log return over the *first* step and over the whole year for `n_steps = 1, 4, 252` against `sigma**2 * dt` and `sigma**2 * T`; explain and fix. (Answer: with `n_steps = 1` the variance of the one-year log return is 0.080, not 0.040; the first shock is thrown away after it has been added to every later value; fix by cumulating `n_steps` draws and putting a zero in front.) Tests "checking a model".

**Asserts**: loop path equals cumsum path; first row of `paths` equals `S0`; simulated mean within 3 standard errors of `S0 exp(mu T)`; all simulated prices positive.
**Threads**: checking (the bug hunt is the week's best example). No solver. No AI section.
**Resolves**: E1, E6, E7, E12 (wording), E14, G9, G10, G11 (limitations), G12, S4, P6, P7, P8, P9, P10 (S0 = 100, seeded, no fixed `ylim`), X2, X3, X4, X5, X10, X13.

### 4.5 `5_monte_carlo_pricing.ipynb` (100 minutes)

**Objectives**: explain why an option is priced with the risk-free rate as the share's drift and show what goes wrong with any other drift; price a European option by simulation in four steps; compute and interpret the standard error and a 95% interval; show the error shrinking with the square root of the number of paths; price an option whose payoff depends on the whole path.

**Before you start**: notebook 2 (risk-neutral probability), notebook 3 (the formula as the known answer), notebook 4 (`simulate_gbm_paths`, generators).

| § | Content | Worked example and numbers |
|---|---|---|
| 1 | **The recipe and the catch.** Price = discounted average payoff over simulated outcomes. The catch: which drift? | None. |
| 2 | **Real-world drift against risk-neutral drift** (G2). Experiment first: price the standard call with `mu` = 0, 0.05, 0.10, 0.15, discounting at r each time; only `mu = r` reproduces Black-Scholes. Then the reason, in words: the option can be copied by trading the share and cash (notebook 2), so its price is the cost of the copy, which does not depend on what anyone expects the share to earn; pricing "as if" the share earned r and discounting at r gives that cost. It is a pricing device: it does not say shares really earn r. Tie to notebook 3: the share of risk-neutral paths finishing above K is N(d2); the share under mu = 0.10 is a real-world probability and plays no part in the price. | 7.56, 10.42, 13.91, 18.03 against 10.45. Shares above K: 0.4561, 0.5575 (N(d2) = 0.5596), 0.6539, 0.7408. **Predict the output 1**: before running, with `mu = 0.15` will the estimate be above or below the Black-Scholes price? |
| 3 | **Four steps** (from the `jason` lab's build, rewritten). (i) draw `z`; (ii) terminal prices in one exact step; (iii) payoffs; (iv) average and discount. Each a cell with a printed peek. Why one step is enough for a European option: the step is exact over any length of time (G14); demonstrate with `n_steps` = 1, 12, 252. One sentence from the archive spreadsheet: a spreadsheet version of the 252-step case needs about half a million random-number cells that recalculate on every edit. | 10,000 paths, seed 42: 10.3452. With 100,000 paths and 1, 12, 252 steps: 10.42, 10.51, 10.48. |
| 4 | **Run it again** (E2). The same pricing lines called three times on one generator give three answers. "A Monte Carlo price is an estimate. The seed makes it repeatable; it does not make it right." This is one of the two cells that deliberately reuses a generator. | 10.3452, 10.7439, 10.6588. **Predict the output 2**: will the three numbers be equal? |
| 5 | **Standard error** (G6). `standard_error = discounted_payoffs.std(ddof=1) / np.sqrt(n_paths)` (pointer: `ddof=1` from week 1). 95% interval `price ± 1.96 * standard_error`. Check the claim: 200 repeated estimates have a standard deviation close to the standard error; histogram of the 200 with the Black-Scholes price marked. | 10,000 paths: SE 0.1477, interval 10.06 to 10.63, contains 10.45. 200 runs (seed 1): standard deviation 0.154. |
| 6 | **Convergence.** Table for 100; 1,000; 10,000; 100,000; 1,000,000 paths: estimate, standard error, error against Black-Scholes. Chart with `plt.loglog` of standard error against paths with the line `14.79 / sqrt(n)`. "A hundred times the paths buys one more decimal place." | Section 3.7 row. `assert abs(price - 10.450584) < 3 * standard_error` for 100,000 paths. |
| 7 | **The module versions.** `monte_carlo_estimate`, `monte_carlo_european` imported from `monte_carlo.py`; `assert` they reproduce the cell-by-cell numbers; price the put and check parity to within the standard errors. | Put, 100,000 paths: 5.6122 (0.0275) against 5.5735. |
| 8 | **An option the formula cannot price: an Asian call** (G7). Payoff `max(average price - K, 0)`, where the average is over the **12 month-end prices** (state: "discretely monitored: the contract says which dates go into the average; here 12 equally spaced dates, not including today"). Why this one: averaging is how many commodity and currency contracts are settled [general statement; keep it this general], it needs the whole path, and there is no closed form for the arithmetic average. Price with `monte_carlo_asian_call`. Three checks: it is cheaper than the European call (an average is less volatile than the final price); the geometric-average version has a closed form, and the simulation must match it; arithmetic average is never below geometric average path by path. Then monitoring frequency matters: daily averaging gives a different price, so the monitoring rule is part of the contract. | Arithmetic 6.165 (0.027); European 10.45. Geometric by simulation 5.948 (0.026) against closed form 5.940. Daily (252 dates): 5.787 (0.025). `assert abs(geometric_mc - 5.9402) < 3 * se`. **Predict the output 3**: Asian call above or below the European call? |
| 9 | **Optional: an Euler step against the exact step** (D9, E12). One cell, marked optional. The Euler step `S * (1 + r * dt + sigma * sqrt(dt) * z)` is an approximation that improves as the step shrinks; the exact step has no such error; same random numbers for both. "We use the exact step because we have one. Models without an exact solution need Euler, and enough steps." | 200,000 paths: 1 step 10.21 against 10.46; 4 steps 10.41 against 10.45; 12 steps 10.49 against 10.50; 252 steps 10.50 against 10.50 (SE 0.033). |
| 10 | **What Monte Carlo is bad at.** Slow for one European option (the formula is instant); early exercise is awkward (use a tree); accuracy costs paths. Variance reduction is named and left to notebook 8. | None. |

**Your turn** (five): (1) Price the standard put by the four steps with 50,000 paths; report the 95% interval and whether it contains 5.5735. Tests sections 3 and 5. (2) Calls at K = 80, 90, 100, 110, 120 by simulation with 100,000 paths against Black-Scholes (section 3.7 row), with the error measured in standard errors; which strike has the largest standard error and why. Tests sections 5 and 7. (3) Without running anything: about how many paths give a standard error of 0.01 for the standard call? (About 2.2 million: 0.1477 at 10,000 must shrink 14.8 times, so 218 times the paths.) Then check with a run of 2,000,000. Tests section 6. (4) Bull call spread 100/110 from one set of terminal prices against 4.4105. Tests section 3 and notebook 1. (5, harder) Asian call with 4, 12, 52 and 252 monitoring dates, with standard errors; explain the direction; then write the Asian put and check that `asian call - asian put` equals `exp(-rT) * (mean of average price - K)` on the same paths. Tests section 8.

**Asserts**: listed in sections 6, 7, 8; `(arithmetic_average >= geometric_average - 1e-9).all()`.
**Threads**: checking (estimate against a known value, with a tolerance that comes from the standard error). No solver. No AI section.
**Resolves**: E2, E12, G2, G6, G7, G14, S5, P1 (the lab's skills: build in steps, strikes table, repeated-run study, parity, spread; new numbers, see section 7), P7, D6, D9.

### 4.6 `6_implied_volatility.ipynb` (90 minutes)

**Objectives**: explain what implied volatility is and why a root finder is needed; compute it with `scipy.optimize.brentq`; clean a real option chain and say why each row is dropped; use put-call parity on market prices to find the forward price and discount factor; plot a volatility smile and say what it shows about the Black-Scholes assumptions.

**Before you start**: week 3 (`brentq`: yield from price); notebook 1 (parity); notebook 3 (the formula, vega); week 2 (pandas on real data).

| § | Content | Worked example and numbers |
|---|---|---|
| 1 | **Turning the formula around.** Five inputs; four can be looked up; the market quotes the price. Implied volatility is the sigma that makes the formula return the market price. The price rises with sigma (notebook 3 section 6), so there is at most one answer; there is no formula for it. | Standard example prices by sigma. |
| 2 | **`brentq` again** (C15 thread 1). Recap from week 3 in three sentences: give it a function of one variable and two points where the function has opposite signs. Define `pricing_error(sigma)` in a cell, bracket `[0.0001, 5]`, solve. Then build up to and import `implied_volatility`. Prices with no answer: below `S - K exp(-rT)` no volatility works, and the function says so (deliberate error cell). | 10.4506 gives 0.2000; 12.00 gives 0.2411; 8.00 gives 0.1338; 4.00 raises `ValueError` (the lowest possible price is 4.8771). **Predict the output 1**: a call trades at 12 when Black-Scholes at 20% says 10.45. Implied volatility above or below 20%? |
| 3 | **A real option chain.** `load_option_chain()`; `head()`, `shape`, number of expiries, the single `spot` value. What these are: options on the S&P 500 index, European and settled in cash [to be confirmed against the Cboe SPX specification], which is why the European formula and parity apply; a snapshot at the close of 29 January 2025 (see `data/README.md`). Why a US index and not an ASX share: European exercise and a deep market; a chain for an ASX share is not available from the free sources used in this course. | 24,858 rows, 56 expiries, spot 6039.3101. |
| 4 | **Cleaning, one filter at a time**, printing the row count after each. (a) Duplicated keys: show the two 21 February 2025 calls at strike 6000 (bid/ask 121.5/123.6 and 123.2/123.8); two series that expire on the same day were merged; we cannot tell them apart reliably, so drop those five expiries' duplicated rows. (b) Fewer than 7 days to expiry (including 408 rows that expire on the quote date). (c) `bid < 0.5` or `ask <= bid`. Use `mid`, not `last`: many last-sale prices are from earlier in the day and lie outside the closing bid and ask. Then `clean_option_chain`. | 24,858; 18,110; 15,684; 14,900 rows; 51 expiries. `assert len(clean) == 14900`. |
| 5 | **The index pays dividends: get the forward from parity.** With dividends parity reads `C - P = DF * (F - K)`, where `F` is the forward price of the index for that expiry and `DF` the discount factor. For one expiry (31 March 2025) pivot calls and puts side by side, keep strikes within 10% of spot, plot `C - P` against `K`: a straight line. Fit it with `np.polyfit` (one sentence; week 4 fitted a line too). Slope gives `DF`, intercept gives `F`. Parity holds on real quotes to within a fraction of an index point: the no-arbitrage check of notebook 1, now on market data, and it has told us the interest rate and the dividend-adjusted price without assuming either. Then feed the week 1 formula `S = DF * F` (the present value of receiving the index at expiry) and `r = -ln(DF) / T`. Show the trap: with the file's spot and no dividends, the call and put at the same strike imply different volatilities, which cannot be right. Note that `DF * F` is not the file's spot: the spot is the 4 pm index close and the option quotes are not from the same instant, so we never use it. | 61 days, T = 0.1671; 233 strike pairs; F = 6096.76; DF = 0.99257 (r = 4.46%); largest residual 0.37 points; DF x F = 6051.45 against spot 6039.31. Strike 6040: naive call 0.1380 and put 0.1257; with the forward 0.1309 and 0.1310. `assert` the largest residual is below 1.0. |
| 6 | **The smile for one expiry.** Use out-of-the-money options only (puts with `K <= F`, calls with `K > F`; they are the liquid ones, and by parity the in-the-money option at the same strike carries the same information), strikes from 0.8 F to 1.1 F. A list comprehension (or loop) calling `implied_volatility` for each row. Plot implied volatility against `K / F`. Check against the vendor's `IV` column. | 321 options. 0.2926 at 0.8 F, 0.2012 at 0.9 F, 0.1249 near F, 0.1044 at 1.05 F, lowest 0.1026 at strike 6530. `assert` the largest gap to `vendor_iv` is below 0.005 (it is 0.0020). **Predict the output 2**: if Black-Scholes were exactly right, what would this chart look like? (A horizontal line.) |
| 7 | **Four expiries.** 28 February, 31 March, 30 June and 31 December 2025 (30, 61, 152 and 336 days: the month-end expiries, which have no duplicated keys and many strikes). A loop that repeats sections 5 and 6; one chart, four lines; a table of F, DF, implied r and at-the-money implied volatility. | Tables in section 3.7. |
| 8 | **What the smile says.** One input, sigma, was assumed constant; the market uses a different sigma for every strike and expiry, so the assumption is false, and the formula survives as a way of quoting prices. Low strikes carry much higher implied volatility: protection against a large fall is expensive, consistent with the fat left tail seen in notebook 4 section 9. The slope is steepest for the shortest expiry and flattens with time; at-the-money volatility rises with expiry on this date. Vega (notebook 3) converts a volatility difference into a price difference. Do not add history or named episodes here (none is confirmed). | 0.80 F: 0.353, 0.293, 0.247, 0.221; at the money: 0.125, 0.125, 0.134, 0.144. |

**Your turn** (five): (1) A three-month call on an illustrative BHP at 45 with strike 46 trades at 2.20 (r = 4%): implied volatility (0.2728), and compare with the historical 25.5% from notebook 4. Tests section 2. (2) Make your own prices: price a call and a put at sigma = 0.30 for `(100, 90, 0.5, 0.03)`, then recover 0.30 from each; `assert` both. Tests section 2. (3) Repeat sections 5 and 6 for 30 September 2025 (244 days; F = 6210.96, DF = 0.97092, r = 4.41%). Tests sections 5 and 6. (4) For every cleaned expiry with at least 20 strike pairs within 10% of spot, compute `implied_forward` and plot the implied rate `-ln(DF) / T` against T: the option market's own discount curve (notebook 7 returns to it). Tests section 5. (5, harder) Price the 31 March put nearest 0.9 F with the at-the-money volatility and compare with its market mid (22.15 at strike 5485): by how many dollars, and by what percentage, would a constant-volatility trader misprice it? Then repeat section 5 for 21 February 2025 keeping, in turn, the first and the second row of each duplicated pair, and compare the two forwards. Tests sections 4 to 8.

**Asserts**: round trip (`implied_volatility` of a Black-Scholes price returns the input sigma to 1e-8); row count 14,900; parity residual; agreement with `vendor_iv`; call and put implied volatilities at one strike within 0.002 of each other.
**Threads**: numerical solving (`brentq`, the week's use); checking (four asserts on real data). No AI section.
**Resolves**: G8 (implied volatility), G11 (dividend adjustment, the smile as the failed assumption), cross-course C28 and C16/D10 (the file is now used).

### 4.7 `7_discounting_with_a_curve.ipynb` (45 minutes)

**Objectives**: explain why one flat rate for every expiry is a simplification; import a class written in another repository as an installed package and say why that is better than copying the file; discount option payoffs with a zero curve; write code that degrades gracefully when an optional package is missing.

**Before you start**: week 3 (`ZeroCurve`, zero rates, discount factors); notebook 3; notebook 5 for section 5.

| § | Content | Worked example and numbers |
|---|---|---|
| 1 | **One rate does not fit all.** All week `r` has been 5% whatever the expiry. Week 3 showed rates differ by maturity. A European option has one cash flow date, so the only thing it needs from the curve is `DF(T)`, equivalently the zero rate to T. | None. |
| 2 | **Using your week 3 code without copying it.** The `requirements.txt` line; what `pip install git+https://...` does (one paragraph: FM_yield_curve has a `pyproject.toml` naming its two modules, so pip can install them like any library); why not copy the file (two copies drift; a fix in week 3 would never arrive here); why the line names an exact commit (so a later change in week 3 cannot silently change week 6's numbers). Then read `discounting.py`: the `try` / `except ImportError` and the flag. A cell prints either "week 3 curve package found" or a note with the install command and "using a flat rate of 4.25% instead"; **every later cell runs in both cases** because it calls `discount_factor(T, curve=curve, flat_rate=FLAT_RATE)` with `curve = None` when the package is missing. `FLAT_RATE = 0.0425`. | Builder: execute and commit with the package installed, and also run once with the requirement line removed to confirm the fallback runs clean. |
| 3 | **A curve.** `curve = load_zero_curve()` from the committed illustrative CSV ("in week 3 you bootstrapped one from bills and bonds; here is one made earlier"). Plot zero rates at the nodes and the interpolated discount factors. | T = 0.25, 0.75, 1, 3: DF 0.990050, 0.968991, 0.958390, 0.868489; zero rates 4.00%, 4.20%, 4.25%, 4.70%. `assert abs(discount_factor(1, curve) - np.exp(-0.0425)) < 1e-12`. |
| 4 | **Black-Scholes with the curve.** `r_T = zero_rate(T, curve)`; `black_scholes_call(S0, K, T, r_T, sigma)`. Table for T = 0.25, 1, 3 against one flat rate of 4.25% for all three. | Curve: calls 4.4852, 10.0552, 20.4595; puts 3.4902, 5.8942, 7.3084. Flat: 4.5175, 10.0552, 19.7691; 3.4606, 5.8942, 7.7984. The three-year call is 0.69 too cheap with the one-year rate. **Predict the output**: the curve slopes up. Is the three-year call worth more with the three-year zero rate or with the one-year rate? |
| 5 | **Monte Carlo and parity with the curve.** Simulate with drift `r_T`, discount with `discount_factor(T, curve)` through `monte_carlo_estimate`; parity becomes `C - P = S0 - K * DF(T)`. | One-year call, 100,000 paths, seed 42: 10.026 (0.046) against 10.0552. `assert` within 3 standard errors; `assert` parity to 1e-10. |
| 6 | **The option market has a curve too.** The four discount factors found from parity in notebook 6 go into a `ZeroCurve` with `add_discount_factor` (guarded: skipped with a message if the package is missing); its zero rates are US dollar rates implied by option prices. | DF 0.99619, 0.99257, 0.98179, 0.96041 at T = 30/365, 61/365, 152/365, 336/365: zero rates 4.65%, 4.46%, 4.41%, 4.39%. |

**Your turn** (five, short): (1) Discount factor and zero rate at 1.5 and 2.5 years (0.935897, 4.4167%; 0.890921, 4.62%). (2) Two-year at-the-money put with the curve and with a flat 4.25% (6.9951 against 7.1936). (3) `flat_zero_curve(0.05)`: `assert` the standard call prices at 10.4506 through the curve route. (4) Ask for a discount factor at 6 years, read the error, and say why refusing is better than extrapolating. (5, harder) An Asian call needs a drift for every month. Compute the 12 monthly forward rates from the curve (`-ln(DF(t2) / DF(t1)) / (t2 - t1)`: 4.0%, 4.2%, 4.4% in blocks), simulate with a per-step drift in your own six lines (not the module function), discount with `DF(1)`, and compare with using the flat one-year zero rate (5.941 (0.027) against 5.966 (0.027), seed 42, 100,000 paths: the difference is inside the noise; say so).

**Asserts**: listed above. If the package is missing, the asserts that need the curve sit inside `if CURVE_AVAILABLE:`.
**Threads**: checking; reuse across weeks (C16, cross-course C30). No solver, no AI section.
**Resolves**: D7 (discounting recapped, not re-taught), C16.

### 4.8 `8_extensions_optional.ipynb` (optional, about 2 hours; sections independent)

Opens with: "Nothing here is needed for the rest of the course. Each section stands alone; do the ones that interest you." Same template, three exercises in total, solutions collapsed.

| § | Content | Numbers |
|---|---|---|
| A | **Gamma, theta and rho.** `black_scholes_greeks`; units spelled out (theta per year, divide by 365 for a day; vega and rho per 1.00, divide by 100 for a point); bump-and-reprice check of each; gamma and theta against S on one chart (the price of gamma is time decay). | Gamma 0.018762; theta -6.4140 a year (-0.0176 a day); rho 53.2325 (0.5323 a point); put theta -1.6579, rho -41.8905. |
| B | **Implied volatility surface.** For every cleaned expiry with at least 20 strike pairs: forward from parity, implied volatility on a grid of `K / F` from 0.8 to 1.1; table and `plt.pcolormesh` (or one line per expiry); at-the-money term structure. Caveat on the five dropped monthly expiries. | From the cleaned chain (14,900 rows). |
| C | **Delta hedging simulation** (restores the idea deleted in `f06e1a3`). Write one call, hold delta shares, rebalance 12, 52 and 252 times a year along real-world paths with `mu = 0.10`; cash earns r; profit and loss at expiry. The copy works, whatever `mu` is; the error shrinks as rebalancing gets more frequent; if realised volatility is 30% but the option was sold at 20% the writer loses on average. | 10,000 paths, seed 42: mean -0.054, -0.009, 0.003; standard deviation 1.93, 0.94, 0.44; unhedged standard deviation 17.84. Realised 30%: mean -3.91. |
| D | **A barrier option, and why monitoring matters more here.** Up-and-out call, barrier 130, monitored at 12, 52, 252 dates; chart of whole paths coloured by knocked out or not (from the `jason` barrier notebook; **no** "theoretical payoff curve" against the final price, E15); in-out parity as an exact check on the same paths (knock-out plus knock-in equals the vanilla call, path by path); the gap to the continuous-monitoring closed form, with the closed-form value quoted, not derived. A digital call is worth `exp(-rT) N(d2)`. Barrier always on the far side of today's price (P12); labels "estimated price" and "risk-neutral probability" (E19). | 100,000 paths, seed 42: up-and-out 4.235, 3.819, 3.568 (SE about 0.02); continuous closed form 3.3329 [my implementation of the standard Reiner-Rubinstein formula, corroborated only by convergence of the discrete values towards it; to be confirmed against a second source before printing]. Knock-in at 252 dates 6.917; sum 10.485 = vanilla on the same paths. Digital: 0.5303 (0.0015) against 0.5323. |
| E | **Variance reduction.** Antithetic draws (`z` and `-z`); control variate for the Asian call using the geometric closed form. | Antithetic, 50,000 pairs: 10.467 (0.033) against 0.047 for 100,000 plain paths. Control variate, 100,000 paths: 6.1571 (0.00075) against plain SE 0.0270. |

Not included anywhere: value at risk (later risk module), lookback, spread and basket options (the archive's spread option assumed zero correlation, G16).
**Resolves**: G8 (remainder), G15, E15 to E19 and P12, P13 (by replacement), D3.

### 4.9 `README.md`

Sections, in order: (1) title "FM_options: pricing options three ways" and one paragraph; (2) **Where this fits**: "Week 6 of 6. Before this: FM_intro (week 1), FM_equity_research, FM_yield_curve, FM_momentum, FM_portfolio_optimisation." with the specific prerequisites (week 1 notebooks 6 and 8; week 3 discounting, `ZeroCurve`, `brentq`; week 5 NumPy arrays and `axis`); (3) **Getting started**: open in a Codespace; the devcontainer installs the requirements; choose the Python 3 kernel; open notebook 1; fallback command `pip install -r requirements.txt`; (4) **Contents** table: the eight notebooks with one line and the times from this blueprint, total stated; the five modules with the notebook that teaches each; `data/`; `tests/` and how to run `python3 -m pytest`; (5) **Using AI assistants this week** (C5), standard paragraph, proposed wording until the coordinator fixes one for all repositories: "AI assistants are allowed in this week. You must understand and be able to explain every line of code you submit, and anything you submit must say how AI was used: which tool, and for what. Notebook 2 has a short section on using an assistant well for this week's material."; (6) **Getting help** (ModuleNotFoundError; the Git requirement line failing: delete the line and rerun, notebook 7 will use a flat rate; a simulation number that differs: check the seed and restart the kernel); (7) **Glossary additions** (section 5); (8) **Notes for the course owner**, two lines: branches `jason` and `2025` hold the 2025 material and are unchanged; `archive/` was removed from the working tree and is in history; (9) Licence.

---

## 5. Notation and glossary

### 5.1 Symbols and variable names (consistent with week 1)

| Maths | In code | Meaning | Units |
|---|---|---|---|
| S0 | `S0` (and `S` as the parameter name in `black_scholes.py` only) | Share price today (spot) | currency |
| S_T, S_t | `S_T`, `paths[i]` | Share price at expiry; at time t | currency |
| K | `K` | Strike price | currency |
| T | `T` | Time to expiry | years |
| r | `r` | Risk-free rate, continuously compounded | decimal per year |
| sigma | `sigma` | Volatility of returns, annualised | decimal |
| mu | `mu` | Growth rate of the expected share price (real world) | decimal per year |
| N(x), n(x) | `norm.cdf(x)`, `norm.pdf(x)` | Standard normal distribution function and density | |
| d1, d2 | `d1`, `d2` | Black-Scholes intermediate terms | |
| C, P | `call_price`, `put_price` | European call and put prices | currency |
| u, d | `u`, `d` | Up and down factors of one tree step | |
| p | `p` | Risk-neutral probability of an up move | |
| dt | `dt` | Length of one time step | years |
| | `n_steps` | Number of time steps (never `N`, which is the normal distribution function) | |
| | `n_paths` | Number of simulated paths (never `M`) | |
| | `rng` | A NumPy random generator from `np.random.default_rng(seed)` | |
| DF(T) | `discount_factor(T, ...)` | Value today of 1 paid at T | |
| z(T) | `zero_rate(T, ...)` | Continuously compounded zero rate to T, `DF = exp(-z T)` (week 3) | decimal per year |
| F | `forward` | Forward price for delivery at T | currency |
| | `option_type` | `"call"` or `"put"` | |
| | `payoffs`, `standard_error` | Simulated payoffs; standard error of a Monte Carlo price | currency |

Argument order for every pricing function: `(S0 or S, K, T, r, sigma, ...)`, as in week 1.

### 5.2 Glossary additions (for the README; one meaning each)

| Term | Meaning in this course |
|---|---|
| **option, call, put** | A right, not an obligation, to buy (call) or sell (put) the underlying at the strike price. |
| **expiry** | The last date the option can be exercised. One word: not "expiration", not "maturity" (maturity is for bonds, week 3). |
| **share** | Used throughout; "stock" only in quoted names. |
| **premium** | The price paid for an option. |
| **holder, writer** | The buyer (long) and the seller (short) of the option. |
| **European, American** | Exercisable only at expiry; exercisable at any time up to expiry. |
| **payoff, profit** | What the option pays at expiry; payoff less the premium. |
| **in, at, out of the money** | Exercising now would pay something; strike equals the share price; exercising now would pay nothing. |
| **intrinsic value, time value** | What exercising now would pay; the rest of the option's price. |
| **put-call parity** | `C + K exp(-rT) = P + S0` for European options on a share paying no dividends. |
| **replication** | Building a portfolio of shares and cash with the same payoff as the option. |
| **risk-neutral probability** | The probability under which the share's expected return equals the risk-free rate; a pricing device, not a forecast. |
| **delta, vega** | Change in option price per 1 change in the share price; per 1.00 change in volatility. |
| **geometric Brownian motion (GBM)** | The model in which log returns are normal, independent between periods, with constant volatility. |
| **Monte Carlo** | Estimating a price by averaging over simulated outcomes. |
| **standard error** | The standard deviation of an estimate: sample standard deviation divided by the square root of the number of paths. |
| **path-dependent option** | One whose payoff depends on prices before expiry, for example an Asian (average-price) option. |
| **monitoring dates** | The dates on which a path-dependent option looks at the price. |
| **implied volatility** | The volatility that makes the Black-Scholes formula return the market price. |
| **volatility smile (or skew)** | Implied volatility plotted against strike for one expiry. |
| **forward price** | The price agreed today for delivery at a future date. |
| **mid price** | The average of the bid and the ask. |

---

## 6. Finding coverage table

Every ID in `FM_options/CONTENT_REVIEW.md` (70). "nb" = notebook in this blueprint.

| ID | Resolved where |
|---|---|
| E1 | `monte_carlo.simulate_gbm_paths` (zero prepended to the cumulative sum); nb 4 §3 shows loop and cumsum paths identical; the bug survives only as nb 4 exercise 5. |
| E2 | `rng` required in every simulator (§3.3); nb 5 §4 shows the price moving on rerun; common rule in §4.0. |
| E3 | nb 3 §4, exact wording given; nb 5 §2 checks N(d2) against a simulated frequency. |
| E4 | nb 3 §4, exact wording given; no N(-d1) "probability" anywhere. |
| E5 | The comment block is deleted; nb 3 §4 gives the correct d2 and d1 sentences; module docstrings only (§3). |
| E6 | nb 4 §8, property 3, exact wording given. |
| E7 | nb 4 §8, properties 1 and 2, with strict positivity. |
| E8 | `option_type` rule (§3): `ValueError` for anything but call or put, case ignored; taught in nb 3 §5 with a deliberate error. |
| E9 | §3.1: NumPy functions, arrays accepted, units in docstrings, `ValueError` for non-positive `S, K, T, sigma`. Returning intrinsic value at `T = 0` was considered and not done (an error is clearer than a special case in vectorised code). |
| E10 | README (§4.9). |
| E11 | `requirements.txt` (§2.1). |
| E12 | nb 4 §3 calls the method the exact step and says it is not an approximation; nb 5 §9 adds a true Euler cell (D9). |
| E13 | nb 1 §2 defines both styles and says which the formula prices; nb 2 §8 prices the American put. |
| E14 | nb 4 §4 (wording given) and §7 (median marked). |
| E15 | `archive/` deleted; nb 8 §D plots whole paths and has no payoff curve against the final price. |
| E16 | Deleted with the archive; nb 8 §D has one barrier type, described once. |
| E17 | Deleted with the archive; lookbacks are not restored. |
| E18 | Deleted with the archive; `simulate_gbm_paths` returns row 0 = `S0` (§3.3). |
| E19 | Deleted with the archive; nb 8 §D uses "estimated price" and "risk-neutral probability". |
| E20 | Deleted with the archive; the picture is redrawn from node probabilities in nb 2 §7; `crr_parameters` names `dt` correctly and validates `n_steps`. |
| E21 | Spreadsheet deleted (D5); see Owner to confirm. |
| G1 | nb 2 (whole notebook). |
| G2 | nb 2 §2 (replication gives p), nb 5 §2 (drift experiment and the argument in words). The "different Brownian motion under the risk-neutral measure" point is not taught (D9: intuition only); the SDE appears once, in real-world form. |
| G3 | nb 1 §2. |
| G4 | nb 1 §4 and §6; exercises 1, 3, 4. |
| G5 | nb 1 §7; put formula in nb 3 §4; parity asserted in nb 1, 2, 3, 5, 7. |
| G6 | nb 5 §5 and §6; `monte_carlo_estimate` returns `(price, standard_error)`. Antithetic variates named in nb 5 §10 and shown in nb 8 §E. |
| G7 | nb 5 §8 (Asian call). |
| G8 | Delta and vega: nb 3 §8 and §9. Implied volatility: nb 6 (core, by C15 and C16). Other Greeks and hedging: nb 8. |
| G9 | nb 4 §2 to §4. |
| G10 | nb 4 §9 (BHP data); nb 1 §1 and nb 6 exercise 1 (illustrative BHP options). |
| G11 | nb 3 §2 (assumptions aligned with week 1 plus the two unstated ones; dividend line); nb 4 §9 and nb 6 §8 (what fails). |
| G12 | §4.0 list: each item introduced at first use. |
| G13 | Exercises return to every notebook (C3). The lab and project themselves: Owner to confirm (§7). |
| G14 | nb 5 §3. |
| G15 | Monitoring stated for the Asian option (nb 5 §8, docstring §3.3) and shown for the barrier (nb 8 §D). |
| G16 | Not addressed by repair: the spread option is deleted with the archive and not restored. |
| G17 | Resolved by nb 2 and nb 5 §8; archive deleted. |
| S1 | Seven core notebooks and one optional (§2). |
| S2 | nb 3 §1 frames the formula as "the one from week 1; now you know where it comes from"; GBM follows in nb 4. |
| S3 | One module, `black_scholes.py`, imported by every notebook; no pricing function is defined in a notebook and left there. |
| S4 | nb 4 §3 and §5: one function at a time, each run before the next. |
| S5 | Pricing moves to its own notebook (nb 5). |
| S6 | `archive/` deleted from the working tree (D5). |
| P1 | "Your turn" in every notebook; three "Predict the output" prompts in each of notebooks 1, 2 and 5, two in 3, 4 and 6, one in 7. |
| P2 | Template (§4.0). |
| P3 | nb 1 §1. |
| P4 | nb 3 §4. |
| P5 | nb 3 §6 and §7. |
| P6 | §4.0 (plot code in cells) and nb 4. |
| P7 | nb 4 §5. |
| P8 | nb 4 §6. |
| P9 | nb 4 §7. |
| P10 | nb 4 §3 (S0 = 100, seeded, no fixed axis limits). |
| P11 | Comment block deleted; docstring convention (§3). |
| P12 | Deleted with the archive; nb 8 §D rule on barrier placement. |
| P13 | Not restored; nb 8 §D uses one barrier, with in-out parity and the digital check. |
| X1 | All notebooks executed top to bottom and committed (§4.0, §8). |
| X2 | Old cell replaced; `$...$` and `$$...$$` only. |
| X3 | Imports limited to what each notebook uses. |
| X4 | Old cell replaced; no mutable default arguments in any module. |
| X5 | Text rewritten. |
| X6 | Double quotes (§3, §4.0). |
| X7 | Glossary (§5); S and S0 rule (§3). |
| X8 | Text rewritten. |
| X9 | nb 1 §3. |
| X10 | Mathtext rule (§4.0). |
| X11 | `.gitignore` (§2). |
| X12 | `.vscode/` deleted; devcontainer added (§2.2). |
| X13 | `n_steps`, `n_paths` (§5.1); one docstring style (§3). |

Decisions: D1, D2 (structure); D3 (nb 8, with implied volatility promoted to core by C15 and C16, see §9); D4 and C9 (§3.1); D5 (§2); D6 and C7 (§3.3); D7 (README, nb 7); D8 (no branch action); D9 (nb 4 §4, nb 5 §9).

---

## 7. Assessment material

There is **no assessment or lab file on `main`**, and this blueprint adds none. Every exercise in the eight notebooks is practice with a published collapsed solution.

What exists elsewhere, and what was deliberately left alone:

- `finma_python_lab10a.ipynb` (on `jason`; "to be moved to fm_labs"). Not restored. The exercises in notebook 5 practise the same skills with different parameters, framing and checks, so that if the lab is still set and checked in FM_labs, the published solutions here do not answer it. One thing for whoever owns the lab: its Exercise 1 says the price for `S0=100, K=105, T=0.5, r=0.05, sigma=0.25` "should be close to $6.04"; the Black-Scholes value is 5.9885 (**Ran**). 6.04 is within one standard error of a 10,000-path run, so it is not wrong as a rough target, but it is not the exact answer.
- `coding_project_2_task_sheet.ipynb` (on `2025` and `jason`). Not restored, not edited. Dates, weights, team size, marking criteria and staff names are untouched.

> **Owner to confirm**
>
> 1. **Is there a week 6 assessment in 2026, and is it the 2025 "trading desk" project?** If so, note four mismatches between that sheet and what this week will teach: (a) it requires a **basket option**, which is taught nowhere, including the optional notebook; (b) it requires an **up-and-in barrier call**; barriers are only in the optional notebook (an up-and-out call), so either notebook 8 section D becomes required reading for the project or the project changes; (c) it requires **hedging information for the portfolio**; delta and vega are core, the other Greeks optional; (d) it requires an **object-oriented design**; this week's code is functions (classes were taught in week 3, so the requirement is reasonable, but nothing here models it).
> 2. The sheet's title on `jason` is "FINMA - Monte Carlo Project {NEED TO EDIT}", its dates are May 2025, and it carries a Blackboard link and four staff GitHub usernames. These belong in the LMS, not the repository (cross-course C3). Not changed.
> 3. The sheet says "do not fork any of the howesrichard repos"; the week 2 review flagged the same wording question (ER D5). Not changed.
> 4. The sheet tells students AI is "welcome" for research; the course policy is now "allowed with disclosure" (C5). If the sheet is reused it needs the standard paragraph.
> 5. **Where does lab 10A live now, and is it checked or assessed?** If FM_labs imports anything from this repository other than `black_scholes.black_scholes`, tell the builder before the module is rewritten (Q2).
> 6. **Is `archive/Monte & Black Scholes.xlsx` used in a lecture?** If yes, host it on the LMS; note its Monte Carlo sheet discounts with `1/(1+r)` while its Black-Scholes sheet uses `exp(-rT)` (E21).

---

## 8. Build order and parallelism

**Stage 0 (one builder, short): environment and data.** Create `data/` and copy the three CSV files (check md5); write `data/README.md`, `requirements.txt`, `.gitignore`, `.devcontainer/devcontainer.json`; delete `archive/` and `.vscode/`; `git mv 0_introduction_to_options.ipynb 1_payoffs_and_parity.ipynb` and `git mv 1_geometric_brownian_motion.ipynb 4_simulating_share_prices.ipynb` (so history follows). Make a venv and confirm `pip install -r requirements.txt` succeeds, including the Git line.

**Stage 1 (one builder): the five modules and `tests/`.** Start from the prototypes; bring them to section 3 (full docstrings, the `rng` type check, `plot_binomial_tree`, input checks listed in 3.3). Write the tests from section 3.7. Done when `python3 -m pytest` passes with the package installed and again with `fm-yield-curve` uninstalled (the curve tests must skip, not fail: `pytest.importorskip("curve_classes_and_functions")`). Stage 1 is the gate: no notebook builder starts before it is merged, because every notebook imports these modules and quotes their numbers.

**Stage 2 (eight builders in parallel): the notebooks.** Each notebook depends only on the modules, the data and this document. They do not import from each other. Cross-references between notebooks are by section title as given in section 4, so a builder can write "notebook 3 section 4" without seeing it. Each builder executes the notebook from a fresh kernel in the repository root, executes every solution, and checks every number against section 3.7; a number that differs is a defect in the notebook or the module, to be reported, not edited to match.

| Notebook | Needs from stage 1 | Size |
|---|---|---|
| 1 | `black_scholes` (for premiums) | medium |
| 2 | `binomial`, `black_scholes` | large |
| 3 | `black_scholes`, `binomial` (one check) | large |
| 4 | `monte_carlo`, `data/bhp_prices.csv` | large |
| 5 | `monte_carlo`, `black_scholes` | large |
| 6 | `black_scholes`, `option_chain`, the option chain CSV | large |
| 7 | `discounting`, `black_scholes`, `monte_carlo`, curve CSV | small |
| 8 | all modules, option chain CSV | large, optional; can be built last or dropped without affecting 1 to 7 |

**Stage 3 (one builder): README, a full run of all eight notebooks in order from a clean clone in a Codespace-like environment (Python 3.12 image, and once on 3.14 if available), a pass for terminology (§5.2), and the status table appended to `CONTENT_REVIEW.md`.** Also run notebook 7 once without the curve package.

---

## 9. Open questions and risks

| # | Question or risk | Recommended default |
|---|---|---|
| Q1 | **Pin for the week 3 package.** The fixed FM_yield_curve modules are uncommitted, so no tag exists. | Pin to today's public `main` commit now (works, verified). Owner action after the week 3 rewrite is merged: tag FM_yield_curve `v2026.1` and change one line here. `discounting.py` makes the two versions give identical numbers, so there is no rush. If the week 3 blueprint renames `ZeroCurve`, `add_zero_rate`, `add_discount_factor`, `get_discount_factor`, `maturities` or `zero_rates`, this week breaks: those six names must stay (C2 already requires it). |
| Q2 | **What FM_labs imports from here is unknown** (C2; FM_labs not attached). `main` exposes only `black_scholes.black_scholes(S, K, T, r, sigma, option_type)`; it is kept with the same results for `"call"` and `"put"`. Two behaviour changes: `"Call"` now returns the call price (it returned the put price), and unrecognised strings and non-positive `T`, `sigma`, `S`, `K` raise `ValueError` (they returned a put price or raised `ZeroDivisionError`). Return type is `np.float64`, not `float`. | Accept: both changes turn silent wrong answers into errors. If a lab was written against the `jason` branch file (float-returning `black_scholes_call`), it would get a tuple; that follows C9 and should be fixed in the lab. |
| Q3 | **Provenance and redistribution of the S&P 500 option chain.** No source or download date is recorded; the layout looks like a Cboe delayed-quotes download; the repository is public and MIT-licensed. | Keep the file with the caveat in `data/README.md`; owner to confirm the source and that redistributing it is acceptable. If not: replace it with a chain the owner is entitled to share, in the same 13-column layout, and re-run notebook 6 (every number in §3.7 "Option chain" then changes). A synthetic chain would defeat the purpose (the smile would be whatever we typed in). |
| Q4 | **Facts to be confirmed against a source before they are printed** (none was checked on the web by me): (a) the S&P 500 closed at 6,039.31 on 29 January 2025 (taken from the file and the equity research review); (b) SPX options are European-style and cash-settled, and the duplicated monthly expiries are the morning-settled and afternoon-settled series (my inference from the Cboe product design and from the data: within each pair the first row has the larger open interest in 71% to 85% of pairs and the lower call price in 91% to 100%); (c) ASX exchange-traded options are normally over 100 shares and are mostly American-style, with European index options; (d) the closed-form up-and-out value 3.3329 in notebook 8. | Until confirmed: (a) say "the index level in the file matches the close of 29 January 2025"; (b) say "two series expiring on the same day"; (c) use the hedged sentence in nb 1 §2 and label the 100-share contract illustrative; (d) omit the closed-form number and show only convergence in the monitoring frequency. |
| Q5 | **`black_scholes_put` returns `(price, delta)`**, while the put students wrote in week 1 Exercise 5 returned a price only. | Keep the tuple (symmetry with the call; one rule to remember). Nb 3 §1 says so explicitly. Alternative: return a float to match week 1's exercise; then call and put differ, which is worse. |
| Q6 | **`requirements.txt` with a Git line can fail as a whole** (offline, GitHub unreachable, no `git`). In a Codespace this does not arise. | Keep the single file (one command, as in week 1) with the comment telling students to delete the line. Alternative if the owner prefers zero risk: move the line to `requirements-curve.txt` and make the devcontainer run `pip install -r requirements.txt && (pip install -r requirements-curve.txt || true)`. |
| Q7 | **Load.** About 9.75 hours of core material in the hardest week. | Keep all seven. If time must be cut: notebook 7 (45 minutes) can become a section of notebook 3, and notebook 4 §6 and §7 can be shortened; do not cut notebook 2 or the standard-error sections. |
| Q8 | **Week 1's assumption list** omits GBM and frictionless trading (G11). Notebook 3 adds them here. | Suggest one sentence be added to FM_intro notebook 6 section 10 ("two further assumptions are explained in FM_options"). Cross-repository; not this builder's change. |
| Q9 | **Other blueprints.** This design assumes week 3 teaches `brentq` and `assert`/`pytest`, week 4 a fitted regression line, week 5 `axis=` and 2-D arrays (per the brief). `fig, axes = plt.subplots()` is taught here at first use because no earlier week is committed to it. | If an earlier week's blueprint drops one of these, the pointer in §4.0 becomes a two-line introduction here; no structure changes. |
| Q10 | **The devcontainer image and the AI paragraph** must be identical across repositories; this blueprint proposes both. | Coordinator to fix one wording and one file for all five repositories. |
| Q11 | **Monte Carlo reference numbers across NumPy versions.** Computed with numpy 2.5.5 on Python 3.13. | Tests use standard-error tolerances; notebooks commit whatever the build environment prints. If the Codespace build prints different fourth decimals from §3.7, check the draw order first, then accept. |
| Q12 | **Notebook file names change** (`0_introduction_to_options.ipynb`, `1_geometric_brownian_motion.ipynb`). A lab that links to them by name would break; names cannot be imported, so no code breaks. | Accept; the README maps old to new in one line. |

### Things in the decisions register I would change or clarify

1. **D3 against C15 and C16.** D3 lists implied volatility as optional; C15 and C16 make it a core thread. This blueprint follows C15/C16 (implied volatility is notebook 6, core). The register should be amended so D3 reads "other Greeks, implied volatility *surfaces*, delta hedging, barrier options".
2. **C16, "the week 3 curve discounts option payoffs", needs one qualification.** The week 3 curve is an Australian-dollar teaching curve; the option chain is in US dollars. So the curve is applied to the illustrative examples (notebook 7), and the S&P 500 exercise takes its discount factors from the option prices themselves through put-call parity (then, in notebook 7 §6, loads those into the same `ZeroCurve` class). This is sounder than discounting US index options on an unrelated curve.
3. **The option chain cannot support a "spot, rate and dividend yield" calculation, and should not be used that way.** The file's `Index Spot` is the 4 pm close and is not synchronous with the option quotes: for the 30-day expiry parity gives a dividend-adjusted index level of 6055.50, above the quoted spot of 6039.31, which would mean a *negative* dividend yield (about -3% a year at 30 days, -1% at 61 days). Any assumed dividend yield would therefore produce call and put implied volatilities that disagree. Working from the parity-implied forward needs no assumed rate or yield and reproduces the vendor's own implied volatilities to within half a volatility point. The data supports a sound exercise only in that form.
4. **D5 salvage is small.** The archive contributes two ideas and one sentence. That is the right outcome; the register's wording "salvaging what is useful" should not be read as an instruction to port notebooks.
