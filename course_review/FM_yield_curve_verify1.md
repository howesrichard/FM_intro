# FM_yield_curve: independent verification of the E and X fixes (verifier 1)

Verified 23 December 2026 against the uncommitted working tree of `/home/user/FM_yield_curve` on branch `claude/sharp-planck-t3qsvl` (HEAD `38579e8`). Nothing in the repository was changed. All work was done on copies under `/tmp/claude-0/s/423323922360/scratchpad/work/` (`yc_verify/` pristine copy, `yc_exec/` executed copy, `head/` the HEAD versions, `labrun/` historical lab notebooks). At the end the repository's modified and untracked files were compared byte for byte with the copy: no file changed during the verification, and `git status --ignored` shows no stray or ignored files.

**Verdict: not safe to commit as it stands.** One Blocker (V1): the new `Bond` setters break the corporate bond lab that this repository's own history shows students are given. It is a one-line fix, which I tested on a scratch copy. Everything else checked out: the install, the tests, the eight notebooks, every recomputed number and every plot.

Counts: 1 Blocker, 3 Should fix, 11 Minor.

## 1. Problems found

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| V1 | **Blocker** | `instrument_classes.py` `Bond._reprice` (line 191: `self.set_ytm(self.ytm)`), reached from `set_face_value`, `set_maturity`, `set_coupon`, `set_frequency`. Same pattern in `Bank_bill.set_face_value` and `set_maturity` (lines 89, 94). | The setters now reprice by calling the overridable public method `set_ytm`. The corporate bond lab (recovered from this repository's history, `git show 9665407^:0l_lab_corp_bond.ipynb`, now in `FM_labs`) tells students to write `class CorporateBond(Bond)` with `def set_ytm(self):` (no argument) and then build the bond with setters. Executed against the new modules, the lab solution fails at its first setter: `corp_bond_2y.set_face_value(100)` raises `TypeError: CorporateBond.set_ytm() takes 1 positional argument but 2 were given` (cells 8, 9 and 11 of the solution all fail; they run on HEAD). A second, silent form: a subclass whose `set_ytm(ytm)` adds a spread gets the spread applied again on every later setter call (my case B15: yield 5% becomes 6%, price 100.00 becomes 98.14 after `set_coupon`). | In `_reprice` use `self.price = self._price_from_ytm(self.ytm)`; in the two `Bank_bill` setters compute the price directly instead of calling `self.set_ytm`. Tested on a scratch copy: the lab solution then runs with no errors, the 42 tests still pass. Add a test with a subclass that overrides `set_ytm()` with no argument. |
| V2 | Should fix | `Bank_bill.set_maturity` / `set_face_value` (new repricing); `Bond` setters | A previously valid order of calls now gives a different price with no error. `b = Bank_bill(); b.set_price(98.75); b.set_maturity(0.5)`: HEAD price 98.75, new price 97.5309 (repriced at the yield implied for 0.25 years). `b = Bond(); b.price = 95; b.set_maturity(2); b.set_coupon(0.06); b.set_frequency(2)`: HEAD first cash flow -95, new -112 (repriced at the default yield of 0). The bootstrap takes `price / face_value`, so a lab that quotes instruments by price and then sets the maturity gets a different curve. No lab notebook in this repository's history does this (I searched them), so the risk is to student code and to the current `FM_labs`, which I could not see. | Keep the behaviour (it is the E17 fix) but state it in the README "Conventions" list and in the note sent to whoever updates `FM_labs`: "set the yield or price last". |
| V3 | Should fix | `Bond.__init__` default `ytm=None` giving yield 0 | `Bond(coupon=0.05, maturity=2, frequency=2)` with no yield: HEAD price 100, new price 110 (zero-yield sum). Code that built a bond and called `set_cash_flows()` before `set_ytm()` now has -110 at time 0 where it had -100. Also `Bond(price=95).get_ytm()` is now `None` (HEAD: 0), so `f"{bond.ytm:.2%}"` in consumer code raises `TypeError`. Both are documented in the class docstring; neither is mentioned in the README or in a migration note. | List under behaviour changes for `FM_labs` (table in section 3). |
| V4 | Should fix | Claim list in the hand-over | E19 is not in the list of fixed findings ("E1 to E9, E11 to E18, E20 to E23") but it has been fixed (TVM3 cell 8, `fv1, fv2 = 1 / df1, 1 / df2`, with an `assert`). X16 is claimed fixed but `pyproject.toml` still lists `pandas` as a dependency although neither module imports it, and the author is still `{name = "Richard"}`. X14 is claimed fixed but is partial (see table 2). | Correct the status record before it is written into `CONTENT_REVIEW.md`. |
| V5 | Minor | `exp_interp` | Two previously working calls now raise. An array `x` (`exp_interp([1,2,3],[.97,.93,.88], np.array([1.5,2.5]))`) returned an array on HEAD and now raises `ValueError: The truth value of an array ... is ambiguous`. A two-point call below the first point (`exp_interp([1,3],[.96,.85],0.5)`) returned the correct log-linear extrapolation 0.989656 on HEAD and now raises `ValueError`. No lab in history imports `exp_interp`. | Accept; mention in the migration note. |
| V6 | Minor | `ZeroCurve.__init__` (node at 0) | For a plain `ZeroCurve`, `maturities`, `zero_rates`, `discount_factors` and `get_zero_curve()` now have one more leading element. User code that turns the returned discount factors into rates (`-log(d)/m`) now raises `ZeroDivisionError` at the first element; a DataFrame built from the lists has one more row (shape (6, 2) where it was (5, 2)). `YieldCurve` already had this node after `bootstrap()`, so the labs that use bootstrapped curves are unaffected (confirmed by running them). | Accept; mention in the migration note. |
| V7 | Minor | `ZeroCurve.npv` | Now needs `get_cash_flows()`; HEAD needed `get_maturities()` and `get_cash_flow()`. A duck-typed object with only the old two methods now raises `AttributeError`. NB1 cell 19 was updated to say so. Every class that inherits from `CashFlows` is fine. | Accept. |
| V8 | Minor | NB0 cell 14 against `instrument_classes.py` | The E17 fix was made differently in the two copies of `Bond`. NB0: public `number_of_periods()`, default `ytm=0.05`, and `Bond(price=95)` stores yield 5% with price 95 under the comment "store yield and price as given" although no yield was given (an inconsistent object, which is what E17 was about). Module: private `_number_of_periods()`, default `ytm=None`, and `Bond(price=95)` leaves the yield `None`. NB0 `Bank_bill` and `Bond` still have no `set_maturity` etc. (S5, out of scope). | When S5 is done make them one class. For now, in NB0 set `self.ytm = None` when only a price is given. |
| V9 | Minor | All eight notebooks, every code cell | In-place execution added `metadata.execution` timestamps (`iopub.execute_input`, ...) to all 41 code cells; HEAD had none. They change on every run and add noise to every future diff. | Re-execute with `--ExecutePreprocessor.record_timing=False`, or strip the key. |
| V10 | Minor | NB1 cell 8 | "Those yields are higher than the zero rates on our curve (1.25% to 4.5%)". `my_bond_2` yields 4%, which is not above 4.5%. The statement is true for the part of the curve the instruments use (1.25% to 2.5% out to 2 years). | "...higher than the zero rates on our curve at the same maturities (1.25% to 2.5% out to 2 years)". |
| V11 | Minor | X11 leftovers | NB0 cell 29: "As you practice OOP more" (verb; Australian spelling is "practise"). NB1 cells 14 to 18: variable names `bank_bill_cashflows`, `bond_cashflows`, `portfolio_cashflows`, `portfolio_cashflows_df` beside "cash flows" in all prose. NB1 cell 13 heading "Set up and value a bank_bill". | Rename when the notebook is next touched. |
| V12 | Minor | X14, NB0 cells 12, 16, 27 | Amounts lost the `$` altogether in the cash-flow lines (`Time 0.00: -101.91`), which removes the `$-100` problem, but `Face Value: $100` still prints with no decimals beside `Price: $99.50`. | `${bill.face_value:.2f}`. |
| V13 | Minor | `Bond._reprice` | When `maturity * frequency` is not whole the setter silently keeps the old price (documented in the docstring). Example: a 2-year semi-annual bond, then `set_frequency(4)`, `set_maturity(0.75)`, `set_frequency(1)` ends as a 0.75-year annual bond with `get_price()` = 100.7352, the price of the previous state. An error appears only at `set_cash_flows()`. | Acceptable for teaching code; a one-line note in OV cell 4 would help. |
| V14 | Minor | `.gitignore` | `output/` and `class_diagram.png` are ignored although no notebook writes them any more (the diagram now goes straight into the notebook). Harmless; `class_diagram.png` still helps a student who ran the old cell. | None needed. |
| V15 | Minor | TVM3 cells 5 and 6 against `ZeroCurve` | TVM3 extrapolates beyond the last known point and says so; the class the students use next refuses to (`ValueError`). Neither text mentions the other. Not wrong. | One sentence in TVM3 cell 5 when P14 is done. |

Pre-existing and out of scope, noted only so nobody thinks they are new: NB1 cell 18 stored output contains object memory addresses (G4), so that one stream output differs on every run; TVM1 cell 4 still uses ANSI escape codes (P16); NB2 cell 0 still says zero rates "aren't directly observable" (P21); NB0 cell 17 still says `Bond_Corporate` (X2).

## 2. Status of every E and X finding

Cell numbers are 0-based indexes in the working-tree notebooks.

| ID | Status | Evidence |
|---|---|---|
| E1 | Fixed | `requirements.txt`: `ipykernel numpy pandas matplotlib graphviz pytest`. Fresh venv install succeeded (numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2, graphviz 0.21, pytest 9.2.0). |
| E2 | Fixed | `ZeroCurve.__init__` seeds `[0]`, DF 1. NB1 cell 6 prints `Discount factor today (time 0): 1.0`, `Discount factor for 0.25 years: 0.996880`. Outputs: bill NPV 1.1658, bond 3.4584. Recomputed independently. |
| E3 | Fixed | `npv` iterates `get_cash_flows()` pairs. NB1 cell 18: `The NPV of the portfolio is : 38.5067`, `Do the two agree? True`. Repeated-date case 150 x e^-0.05 confirmed. |
| E4 | Fixed | NB1 cell 18: `zc.npv(my_bond_2)` prints 31.1239. |
| E5 | Fixed | NB1 cell 19 keeps the sentence and adds "The check at the end of the portfolio cell confirms this". |
| E6 | Fixed | README rewritten; all 14 relative links resolve (tested). |
| E7 | Fixed | OV cell 10: "This flow is demonstrated in `2_curve_enhancement_bootstrap.ipynb`." |
| E8 | Fixed | Cell kept, with a text fallback. Ran the cell three ways: with `dot` (image), with `dot` off the PATH (`ExecutableNotFound`, prints the eight relationships), with the Python library blocked (`ModuleNotFoundError`, same text). README has an install section. |
| E9 | Fixed | `dot.pipe(format="png")`; nothing written to disk (no new file after execution). |
| E10 | Fixed | matplotlib in requirements; imports are in their own cell in all four TVM notebooks (TVM1 and TVM2 gained one cell each for this). |
| E11 | Fixed | `df = df.set_index("Maturity")` in NB1 cells 6, 12, 14, 16. No stderr output in any stored or fresh output on pandas 3.1.2. |
| E12 | Fixed | `_number_of_periods` with `round` and a whole-number check; 1.5-year semi-annual bond gives flows at 0.5, 1.0, 1.5. Part periods raise `ValueError`. |
| E13 | Fixed | (a) clear `ValueError` naming the date in all four review scenarios; (b) reversed order gives identical curve, `DF(0.4)` = 0.977552; (c) duplicate maturity rejected, second `bootstrap()` rebuilds; (d) `ValueError` "no portfolio set"; (e) `ValueError` "call set_cash_flows() on it first". A semi-annual curve to 2 years (bills, 1, 1.5, 2-year bonds) builds and reprices all five inputs to 0. |
| E14 | Fixed | Beyond last node `ValueError`; nodes 2, 1, 3 give `DF(1.5)` = 0.946485; single node handled; `get_zero_rate(0)` and `add_discount_factor(0, 1)` work; getters return `float`. |
| E15 | Fixed | NB1 cell 5 now says the class is defined above and also saved in the module. The inline class text is character-for-character identical to the module's (checked). |
| E16 | Fixed | NB0 cell 17: "Only `Bank_bill` also has a `set_price()` method". OV cell 4: "There is no `set_price()`". `Bond.get_frequency()` added. |
| E17 | Partly (as claimed), **with a new problem** | Constructors price; setters reprice; `set_cash_flows` clears first; NB0 cell 21 comment added. Still open, and documented: `set_ytm` after `set_cash_flows` leaves the old price in the flow list. New problem: V1. See also V8. |
| E18 | Fixed | Zero-yield branch; `set_ytm(0)` on a 2-year 5% semi-annual bond gives 110. |
| E19 | Fixed (not in the claimed list) | TVM3 cell 8 prints `1.041667 and 1.176471`, both rates `0.060848 (6.08%)`, with `assert math.isclose`. Cell 7 explains the 1.04 slip. |
| E20 | Fixed | NB1 cell 8 explains NPV against PV; cells 14, 16, 18 print "Price paid", "Value of its future cash flows on the curve", "NPV of buying ... at that price". |
| E21 | Fixed | OV cells 10 and 11: child-to-parent inheritance arrows with hollow heads, `Portfolio` inherits from `CashFlows`, "contains", "is built from", "values". Rendered and inspected. |
| E22 | Fixed | TVM3 cell 9 ("does not give a smooth forward rate curve ... step function ... 4.08% ... 6.08%", "common and sensible default"); NB1 cell 2; OV cell 8; TVM2 cell 12. No "smooth", "no-arbitrage" or "industry standard" claim remains anywhere (searched). |
| E23 | Fixed | NB2 cell 0 step 1 rewritten; `get_zero_rate(0)` returns the first node's rate (4.969% on the NB2 curve, HEAD 0). |
| X1, X2, X3 | Not fixed (left on purpose) | X3 wording is addressed in NB1 cell 0 and TVM4 cell 1 ("also called an accumulation factor"). |
| X4 | Fixed | `inst` in NB1 and NB2, `curves` in NB2; `zcT` and `tb` gone. |
| X5, X6 | Fixed | Module comments replaced with docstrings. |
| X7 | Fixed | `pycodestyle --max-line-length=100` and `pyflakes` report nothing on the modules and tests. |
| X8 | Fixed | NB2 imports only what it uses. |
| X9 | Fixed | Comments name the right frames; columns are "Maturity"/"Amount" throughout. |
| X10 | Fixed | None of the ten listed typos remains (searched). |
| X11 | Mostly | See V11. |
| X12 | Fixed (claimed partly) | NB1 has one level-1 heading, then levels 2 and 3 in order; TVM1's duplicate heading is now "## Compounding Frequencies". |
| X13 | Fixed | NB1 cell 0 separates standard-library modules from installed libraries. |
| X14 | Partly | See V12. |
| X15 | Fixed | `tabulate` gone from requirements and notebooks (searched the tree). |
| X16 | Partly | `requires-python >=3.10`, placeholder comment gone, purpose stated in the README. `pandas` is still a dependency; author unchanged. `pip install .` works. |
| X17 | Fixed | `.venv/`, `*.egg-info/`, `.env`, `output/`, `class_diagram.png` added; duplicates removed. |
| X18 | Fixed | No single-quoted string literal in any code cell (tokenised and checked). |
| X19, X20 | Fixed | README boilerplate gone; OV retitled; "forecasting" gone. |
| X21 | Fixed | `bank_bill_1/2`, `bond_1/2`, `yc_1/2`; no number without a leading zero. |
| X22 | Fixed | TVM2 cells 5 and 6 build strings the same way; "Duration" and "personal preference" removed. |

No Australian market convention marked "not confirmed" in the review (7-day ex-interest period, 3-decimal rounding, bills with swaps) has been written into any file; none of those terms occurs in the tree outside `CONTENT_REVIEW.md`.

## 3. Backward compatibility

Method: (1) a 59-case script run against the HEAD modules and the new modules; (2) the HEAD versions of NB1 and NB2 code; (3) the eight lab, solution and tutorial notebooks recovered from this repository's git history (`0l_lab_corp_bond`, `2l_lab_yield_curve_hedge`, `FM_yield_curve_lab02` and their solutions, `FM_yield_curve_lab03_sol`, `tutorial/yield_curve_tutorial_answers`), each executed against both sets of modules and compared output by output. The current `FM_labs` repository was not available, so these historical copies stand in for it.

Nothing was removed or renamed. Every public class, method and attribute at HEAD still exists, and positional argument order is unchanged (`Bank_bill(100, .25, .05, 100)` and `Bond(100, 3, .05, 2, .05, 100)` store exactly what they stored at HEAD).

| Change | HEAD | New | Class |
|---|---|---|---|
| New: `CashFlows.clear_cash_flows()`, `Bond.get_frequency()`, private `Bond._number_of_periods/_price_from_ytm/_reprice`, `ZeroCurve._add_node/_lookup`, `YieldCurve._bond_discount_factor` | absent | present | Safe |
| `Bank_bill(ytm=0.05).get_price()` without `set_ytm` | 100 | 98.7654 | Intended (E17) |
| `Bank_bill(price=98).get_ytm()` | 0.0 | 0.081633 | Intended (E17) |
| `Bank_bill()` and `Bond()` default price and yield | `100`, `0` (ints) | `100.0`, `0.0` | Safe |
| `Bond(ytm=0.04, ...)` price without `set_ytm` | 100 | 101.9129 | Intended (E17) |
| `Bond(coupon=0.05, maturity=2, frequency=2)` with no yield: price | 100 | 110.0 | **Risky** (V3) |
| `Bond(price=95).get_ytm()` | 0 | `None` | **Risky** (V3) |
| Bill or bond setters (`set_maturity`, `set_face_value`, `set_coupon`, `set_frequency`) reprice at the current yield | price untouched | repriced | Intended (E17); **risky** for price-first code (V2) |
| Setters call the overridable `set_ytm` | not called | called | **Breaks the corporate bond lab** (V1) |
| `set_cash_flows()` called twice (bill, bond, portfolio) | flows doubled (4, 6, 4) | replaced (2, 3, 2) | Intended (E13, E17). Also clears flows added by hand before the call. |
| `Bond` with `maturity * frequency` not whole | constructor and `set_ytm` accepted it (fractional exponent); `set_cash_flows` raised `TypeError` | `ValueError` in the constructor | Intended (E12); the failure moves earlier |
| `Bond` with float maturity 1.0, 1.5, 2.0 | `TypeError` in `set_cash_flows` | works | Intended (E12). The lab 2 solution failed on HEAD at exactly this point (cells 10, 11, 14, 15, 18, 22) and runs clean now. |
| `Bond.set_ytm(0)` | `ZeroDivisionError` | 110.0 | Intended (E18) |
| `ZeroCurve().maturities` | `[]` | `[0]` | Intended (E2); see V6 |
| `get_zero_curve()` on a plain `ZeroCurve` | 5 nodes | 6 nodes (leading 0, DF 1) | Intended; **risky** for code that divides by the maturity (V6) |
| `zero_rates[0]` after bootstrap, `get_zero_rate(0)` | 0.0 | first node's rate | Intended (E23). The hedge lab's printed table changes only in that one cell: "0.00 years, Zero Rate 0.00%" becomes "2.99%". |
| `get_discount_factor(0)`, `(0.25)` on the NB1 curve | 1.018745, 1.006180 | 1.0, 0.996880 | Intended (E2) |
| Maturity beyond the last node | `IndexError` | `ValueError` | Safe (was already an error) |
| Nodes added out of order; same maturity added twice | wrong value or `IndexError`; duplicate node | sorted; replaced | Intended (E14) |
| Old-style `add_zero_rate(0, 0)` or `add_discount_factor(0, 1)` first | extra node; second form `ZeroDivisionError` | accepted, no effect | Safe. Lab 2 tells students to start their own `bootstrap` with `self.add_zero_rate(0, 0)`; that still works. |
| Getter return type | `numpy.float64` when interpolated | `float` | Safe |
| `npv` with repeated dates | first amount used for every repeat | every pair counted | Intended (E3). Tutorial answer "Portfolio NPV" changes from -5.9725 to 0.0; corporate lab cell 13 government bond NPV from -2.80 to -1.96 (recomputed by hand: -1.961). |
| `npv` on an object with only `get_maturities` and `get_cash_flow` | works | `AttributeError` | Risky, low (V7) |
| `exp_interp` with an array `x`; two-point extrapolation below the range | worked | `ValueError` | Risky, low (V5) |
| `YieldCurve().portfolio` | `[]` | `None` | Safe |
| `bootstrap()` resets the curve; rejects duplicate maturities; sorts | appended; duplicates; order-dependent | as described | Intended (E13). A node added by hand before `bootstrap()` is now discarded. |

Lab notebooks, old modules against new modules:

| Notebook | Result |
|---|---|
| Corporate bond lab solution | **Fails on the new modules** (V1). With the one-line fix, runs clean; only cell 13 differs, as intended. |
| Yield curve hedge solution, lab 3 solution | Run clean on both; one printed value differs (zero rate at time 0), as intended. |
| Lab 2 (forward bill) solution | Failed on HEAD (float maturity); runs clean on the new modules. |
| Tutorial answers | Run clean on both; portfolio NPV changes from -5.97 to 0.0, as intended. |
| The three student skeletons | No code that executes differently. |

## 4. Verified correct

**Install and tests.** Python 3.13.18, fresh `python3 -m venv`, `pip install -r requirements.txt` from the copy: succeeded. Every import in every notebook and module is covered (`bisect`, `importlib`, `math` are standard library; `numpy`, `pandas`, `matplotlib`, `graphviz`, `IPython` installed; the two local modules). `pytest`: 42 passed. I read both test files: every test asserts on computed values or on a specific exception, none is vacuous. Mutation check: I broke the modules in 11 ways one at a time (old `npv` loop, no time-0 node, no sort or reset in `bootstrap`, `numpy` return type, append instead of sorted insert, no zero-yield guard, no clear in `set_cash_flows`, no pricing in the bill constructor, no repricing in two setters) and the suite failed every time. The tests do not cover V1, V5 or a price-only `Bond`.

**Notebooks.** All eight executed from a fresh kernel with `jupyter nbconvert --to notebook --execute --inplace` and no `--allow-errors` (nbconvert had to be added to the venv; it is not in `requirements.txt`, which is fine for Codespaces). No errors and no stderr output. Fresh outputs equal the stored outputs in every cell, including identical image bytes for all five figures; the one difference is the two memory addresses in NB1 cell 18. Stored execution counts run 1..n in every notebook. All eight pass `nbformat.validate`. Kernel metadata is the generic `Python 3` / `python3`; no local path, `/tmp`, `/home` or `/workspaces` string in any notebook.

**Numbers recomputed with my own code (no repository imports).**

| Quantity | Mine | Notebook |
|---|---|---|
| NB1 bill: price, value on curve, NPV | 98.522167, 99.687988, 1.165820 | 98.5222, 99.6880, 1.1658 |
| NB1 bond: value on curve, NPV | 103.458398, 3.458398 | 103.4584, 3.4584 |
| NB1 `my_bond_2`: price, NPV | 1076.516778, 31.123916 | 1076.5168, 31.1239 |
| NB1 portfolio NPV (`bank_bill_2` 2.758592) | 38.506725 | 38.5067 |
| NB1 cell 12 and cell 6 values | 2373.252476; z(2.5) 3.1000%, z(1.5) 2.1667%, AtMat 1.033034, DF 0.968022, DF(0.25) 0.996880 | same |
| NB0 prices | 99.5025, 98.5222, 98.7654, 101.9129, 100.9779, total 401.1588 | 99.50, 98.52, 98.77, 101.91, 100.98, 401.16 |
| NB2 discount factors | 0.9876543210, 0.9708737864, 0.9333740923, 0.8404990377 | same to the last printed digit but one |
| NB2 repricing of the four inputs | 0.0, 0.0, 0.0, 0.0 | (not printed; the module gives 0.0 for each and for the portfolio) |
| NB2 zero rates and segment forwards | 4.969%, 5.912%, 6.895%, 8.688%; 6.85%, 7.88%, 10.48% | (not printed) |
| TVM3 | 1/0.96 = 1.041667, 1/0.85 = 1.176471, rate 6.0848% both ways, forwards 4.0822% and 6.0848%, midpoint 0.903327 | 1.041667, 1.176471, 0.060848, 4.08%, 6.08%, 0.903327 |
| TVM1, TVM2, TVM4 printed values | all reproduced | same |

**Prose against outputs.** Every number in markdown was checked: NB1 cell 8 (yields 4% to 7%, curve 1.25% to 4.5%; see V10 for the one imprecision), TVM2 cell 12 ((6.8% x 5 - 5% x 2) / 3 = 8%), TVM3 cells 7 and 9 (1.041667; 4.08% and 6.08%), NB2 cell 0 (98.75 gives 0.9875). Statements about forward rates are now right everywhere they appear (NB1 cell 2, OV cell 8, TVM1 cell 10, TVM2 cells 2 and 12, TVM3 cells 1, 3 and 9).

**Plots.** Rendered to PNG and looked at each one.

- OV class diagram: six boxes, hollow-headed solid arrows from child to parent, dashed labelled arrows for contains, is built from, values. Legible and correct.
- TVM1 cell 6: log x-axis labelled, y "Future Value ($)", five labelled points, dashed limit line with legend "$1051.27". Fine.
- TVM2 cell 9: both lines in the legend, axes labelled, title carries the three rates. The green point and dotted line at year 2 have no legend entry (as at HEAD).
- TVM3 cell 6: three known points, both lines, legend, axes labelled. The two lines are almost on top of each other at this scale (as at HEAD), so the picture shows little; the extrapolated stretch beyond 3 years is not marked.
- TVM4 cell 10: two panels, legend title now "Continuous rate", axes labelled, nothing clipped.

**Collateral.** No cell lost: cell counts are unchanged except TVM1 (10 to 11) and TVM2 (12 to 13), where the import cell was split. No em or en dash in any changed file. No US spelling introduced. No debugging left in. No stray files. `README.md` links all resolve. Some P-level wording was changed beyond the stated scope (TVM1 cell 10, TVM2 cells 1, 2 and 12, TVM4 cells 5 and 11: the P15, P20, P22 corrections); I read each and they are correct.

## 5. What I did not do

- The current `FM_labs` repository was not available. The backward-compatibility result rests on the lab notebooks in this repository's history (January 2026) and on my own snippets.
- Not run in a real Codespace or on Python 3.14; not run in VS Code's notebook front end.
- `pip install .` was tested; `pip install -e .` was not.
- Images were compared by hash and inspected by eye, not checked point by point against the mathematics beyond the values listed above.
- G, S and P findings were not assessed.
