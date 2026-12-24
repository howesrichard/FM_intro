# FM_yield_curve rebuild: independent verification, round 1

Verified 23 December 2026 against the uncommitted working tree of `/home/user/FM_yield_curve` (HEAD `1c65943`, 32 changed or untracked paths). Nothing in the repository was edited. All work was done on a copy, `/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_yield_curve_r1/` (working tree without `.git`), with my own venv `work/verify/yc_venv` (Python 3.13.18) built from the copy's `requirements.txt` plus `jupyter nbconvert ipykernel pytest`. At the end the repository was compared file by file with the copy: identical, no ignored or stray files, no commits, tags or stashes.

**Verdict: not safe to commit as it stands.** One Blocker (a false market statement in notebook 6, one sentence to fix). Six Should fix items, none of them a wrong number. Every number I recomputed independently matches the notebooks, all 35 collapsed solutions run and give the stated answers, the install works, and 114 tests pass.

Counts: 1 Blocker, 6 Should fix, 19 Minor.

## 1. Problems

| ID | Severity | Where | Evidence | Suggested fix |
|---|---|---|---|---|
| R1 | **Blocker** (wrong market statement, no source) | NB6 cell 0, opening paragraph: "where do the zero rates come from? Nobody publishes them." | False. The Reserve Bank of Australia, whose tables this notebook uses, publishes estimated zero-coupon yields, discount factors and forward rates as statistical table F17, "Zero-coupon Interest Rates - Analytical Series" (listed on the RBA release schedule, `rba.gov.au/schedules-events/frequency-statistical-releases.html`; found by web search 23 December 2026, the F17 page itself was not opened). The sentence is the builder's addition; the blueprint's wording (P21) is only "Beyond the short end, zero rates are not directly observable". | Replace with something that is true without a source, for example: "They are not prices you can read off a screen. What trades, and what is quoted, is yields on instruments such as bank bills and government bonds." Do not add a claim about F17 unless someone opens the table. |
| R2 | Should fix | NB7 cells 59, 64, 69, the two `!python3 -m pytest` lines in the exercise 4 and 5 solutions, and the exercise 4 text | `!python3` runs whichever `python3` is first on `PATH`, not the kernel's interpreter. Reproduced: executing NB7 with the venv's `jupyter` called by absolute path and the venv not on `PATH` gave exit code 0 and three cells full of `ModuleNotFoundError: No module named 'scipy'` collection errors (the system Python ran pytest 9.1.1). With the venv first on `PATH` (as blueprint 4.0 prescribes for the build) all is well. A student who picks a `.venv` kernel in VS Code without activating it in the terminal that started Jupyter can hit this, and the notebook then "shows" that all tests error. | Use the kernel's interpreter: `import sys` in the import cell and `!{sys.executable} -m pytest -q --color=no`, with one sentence ("`{sys.executable}` is the Python this notebook is running on"). Keep `python3 -m pytest` as the terminal command in the prose. |
| R3 | Should fix | Stored tracebacks: NB4 cell 10 (`File /home/user/FM_yield_curve/instrument_classes.py:76`), NB4 cell 53 (`File /tmp/claude-0/s/423323922360/scratchpad/work/build/FM_yield_curve/venv/lib/python3.13/site-packages/scipy/optimize/_zeros_py.py:858`); also `~/FM_yield_curve/...` in NB2 cell 53, NB5 cells 12 and 33, NB6 cell 41 | Local build paths, one with the scratch session path, are committed in outputs. They are also the only outputs (apart from R17) that differ from my fresh run. Kernel and notebook metadata are clean. | Re-execute from a neutral location (for example a checkout at `/workspaces/FM_yield_curve`, which is what students see) or rewrite the path prefixes in the stored tracebacks after execution. |
| R4 | Should fix | `REWRITE_BLUEPRINT.md` (repository root, 181 KB, untracked) | Not in the blueprint's own file plan (section 2.1). Byte-identical to the scratch blueprint: 5 occurrences of `/tmp/claude-0/...`, 7 of `/home/user/...`, builder instructions, owner questions and the stage 0 build record. A28 says notes for the owner do not belong in a student repository. | Do not commit it. If the owner wants the design kept, put it in the pull request, or commit a version with the build paths and section 11 removed. |
| R5 | Should fix | NB5 exercise 4 solution (cell 98), last paragraph: "The first line printed starts with `BankBill(`, because `BankBill`'s `__repr__` writes that name; overriding `__repr__` in the child would change it." | Wrong. Executed: the first line is `ForwardBankBill(face_value=100, maturity=0.5000, ytm=4.8581%, price=97.6286)`. The module's `__repr__` prints `type(self).__name__` for a child class and `BankBill` only for the class itself (stage 0 departure 2). | "The first line printed starts with `ForwardBankBill(`: the parent's `__repr__` prints the name of the object's own class, so the child did not need one." |
| R6 | Should fix (a Blocker if the public-name rule is read strictly) | `curve_classes_and_functions.py` | At HEAD the module had `import numpy as np`, so `np` was a module-level name: `from curve_classes_and_functions import np` and `from curve_classes_and_functions import *` followed by `np....` both worked. Both now fail (`ImportError` / `NameError`). My API comparison of HEAD against the working tree found this to be the only removed name; the only changed signature is `Bank_bill.__init__` gaining `days=None` at the end. None of the nine lab, solution and tutorial notebooks recovered from git history relies on it (all nine run with no error on the new modules). The removal is deliberate (blueprint 3.3, 3.4 item 6). | Coordinator to decide. Either accept and list it in the behaviour notes for `FM_labs`, or keep the name with `import numpy as np  # kept: older code that star-imports this module may use np` (which contradicts 3.4 item 6). |
| R7 | Should fix | `CONTENT_REVIEW.md` | Unchanged (`git diff HEAD` empty). Blueprint 2.1 and section 8 stage 2 require a status table of every finding. Not built yet. | Add it; section 2 below can be used as the starting point. |
| R8 | Minor | NB1 cell 11, cell 13; NB4 cell 18; NB7 cell 58 | I extracted the text of the ASX guide (PDF fetched 23 December 2026). (a) The guide writes `P = Face value x 365 / (365 + yield x days / 100)`, yield in per cent; NB1 says "ASX writes it as `F * 365 / (365 + y * d)` with `y` as a decimal". Same value, but not how ASX writes it. (b) $987,821.38 is the guide's "Futures contract value at 95.00 (5.00%)" for a $1,000,000 contract with exactly 90 days; the guide's worked example of a physical bill is $25,000,000 at 5.50% for 90 days = $24,665,495.33. "The ASX guide works one example to the cent" and "the ASX worked example of a 90-day bill" are loose. | (a) "ASX writes it as `Face value x 365 / (365 + yield x days / 100)` with the yield in per cent, which is the same thing". (b) Say "the guide's worked value for a $1,000,000 bill futures contract at a yield of 5.00%"; optionally add the $24,665,495.33 example as a second assert. |
| R9 | Minor | Exercise headings and labels across notebooks | NB1, 2, 5, 6 use `### Exercise n`; NB3, 4, 7 use bold `**Exercise n.**`. NB1, 3, 4, 7 write `**What happened**:`; NB2, 5, 6 write `**What happened:**`. | Pick one of each (week 1 uses level-3 headings). |
| R10 | Minor | NB4 cell 72 | "(These yields are illustrative.)" for 4.94%, 5.22%, 4.465%, 4.326%. NB1 "Before you start" says the first three are RBA yields for 16 December 2026; all four are in `data/rba_yields_2026-12-16.csv`. | "The yields are the Reserve Bank of Australia figures you will load in notebook 6; the 4.5% coupon bonds are illustrative." |
| R11 | Minor | NB6 import cell | `CashFlows` and `exp_interp` are imported and never used in NB6 (code cells or solutions). `brentq` is used only in the exercise 5 solution (the notebook says so). X8 asked for no unused imports. | Drop the two names. |
| R12 | Minor | NB4 cells 34 and 80 | `for period, (maturity, amount) in enumerate(...)` and `for (maturity_a, amount_a), (maturity_b, amount_b) in zip(...)`: nested tuple unpacking is new and not explained (NB3 deliberately unpacked in two steps). | One sentence at cell 34, or unpack in two steps as NB3 does. |
| R13 | Minor | NB6 cell 46 (optional live download) | Uses `.rename(columns=...)`, `.dropna().tail(1)`, `.to_string(index=False)` with no comment; `rename`, `tail` and `to_string` appear nowhere in week 1. The cell is optional and off, so low impact. I ran its logic outside the notebook: it works on the saved F2 table and, live through the proxy on 23 December 2026, returned the 16-Dec-2026 row with the committed values. | One comment line per call. |
| R14 | Minor | NB7 cell 5 | `node_table` is a DataFrame here and a function in NB6. | Rename the NB7 variable (`nodes_table`, as NB5 calls it). |
| R15 | Minor | `YieldCurve._bond_discount_factor` | A bond's earlier cash flows are checked against the last node even when their amount is zero. `Bond(100, 2, 0, 1, ytm=0.05)` after a 0.5-year bill raises "its cash flow at 1.0 years is beyond the last curve node", although a zero-coupon bond needs no earlier discount factor. NB4 exercise 1 teaches `ZeroCouponBond`, so a student may try it. Also the message prints raw floats: "(0.4931506849315068 years)", "maturing at 1 years". | Skip zero amounts in the loop; format the numbers with `:g`. |
| R16 | Minor | `tests/test_instruments.py` (Portfolio subclass-safety test) | Mutation check: making `Portfolio.add_bond` call `self.set_cash_flows()` leaves all 114 tests passing (the test exercises only `add_instrument`). 11 of my 12 mutants were killed. | Add `portfolio.add_bond(...)` and `add_bank_bill(...)` on a subclass whose `set_cash_flows` raises. |
| R17 | Minor | NB7 cells 59, 64, 69; NB3 cells 39, 43 | Stored outputs that can never equal a fresh run: pytest run times ("114 passed in 0.44s") and the object address in NB3 (the text explains the address). | Accept, or add `-p no:cacheprovider` and filter the time line; no action needed for NB3. |
| R18 | Minor | `Bond.set_frequency` | The constructor rejects a frequency that is not a positive whole number; the setter accepts 0, -2 or 2.5 and silently sets the price to `None`. | Apply the constructor's check in the setter. |
| R19 | Minor | NB1 cell 9 | "Short-term money market instruments use it [simple interest] because they last less than a year and make one payment": an unsourced generalisation, and cell 26 then says US bills use simple discount. | "Australian bank bills use it ..." |
| R20 | Minor | NB7 cell 49 | "held-to-maturity", "available-for-sale" (implied), "hedges" are used without a gloss. | Half a sentence each, or drop "removing hedges". |
| R21 | Minor | `class_reference.md`, `YieldCurve` section | "all its earlier coupon dates must already be nodes". The code (and NB6) require only that they lie within the curve; a date between nodes is interpolated. | "must already be covered by the curve". |
| R22 | Minor | NB7 cell 55 | `show_test` uses `lines.index(...)`, `splitlines` and a `while` with `startswith`; the text says "you do not need to study it". Blueprint G2 says `list.index` is used in no notebook cell. | Accept, or shorten the helper. |
| R23 | Minor | NB7 cell 33 output, NB1 cell 6 output | "Portfolio(1 bank bills, 3 bonds)"; "Annual 1 times a year". | Cosmetic. |
| R24 | Minor | README "Using AI assistants" | The heading is followed by the standard paragraph, which opens with the same words in bold. The paragraph is word for word the CROSS_CHECK text (checked by string comparison). | Leave, unless the owner prefers the heading dropped. |
| R25 | Minor | Git index | The old notebooks are removed with staged `git rm` (index changed, not committed), so history will not follow the new files. Builders reported it. | Coordinator to accept. |
| R26 | Minor | NB6 cell 59 chart | Input yields (simple or semi-annual) and zero rates (continuous) share one axis labelled "Rate (% a year)". The legend and the next cell say so. | None needed. |

## 2. Coverage of `CONTENT_REVIEW.md`

R = resolved, P = partly, N = not applicable now (content removed), O = left for the owner or kept by design.

| ID | Status | Evidence |
|---|---|---|
| E1 | R | Fresh venv from `requirements.txt` installed; all imports satisfied; 114 tests pass |
| E2 | R | `ZeroCurve` always holds DF(0) = 1; NB5 rules (a), (d); `ValueError` beyond the last node; recomputed DF(0.25) = 0.990050 |
| E3 | R | `npv` sums every pair; NB5 cell 77 asserts portfolio NPV 0.1544 = sum of four; `test_portfolio_npv_equals_sum_of_instrument_npvs` |
| E4 | R | NB5 cell 71 values each instrument under its own name |
| E5 | R | NB5 cell 78 statement now backed by the asserts |
| E6 | R | README rewritten; every relative link resolves (checked) |
| E7 | N | `OVERVIEW_OF_CLASSES.ipynb` deleted; `class_reference.md` has no file pointers that fail |
| E8 | R | No Graphviz; `tools/make_class_diagram.py` reproduces `images/class_diagram.png` byte for byte |
| E9 | R | A full run of all seven notebooks wrote only `output/` and Python caches, all gitignored |
| E10 | R | `matplotlib` in requirements; imports in one cell |
| E11 | R | No `inplace=True`; no stderr output in any stored or fresh output |
| E12 | R | Whole-period check; 1.5-year bond in NB6 |
| E13 | R | Sort, reset, duplicate and gap errors (NB6 cell 41, tests); general bootstrap in NB6 exercise 5 |
| E14 | R | Sorted insert, replace, `ValueError` outside the curve, floats returned |
| E15 | R | `MiniCurve` draft, then the module class |
| E16 | R | `Bond.set_price` with `brentq`; 5.0451% recomputed |
| E17 | R | Constructors price, cash flows rebuilt by every setter, quote memory (probed: V2, V3 cases) |
| E18 | R | 113.50 at zero yield, no special case |
| E19 | R | NB1 cells 66 to 67 (1/0.96 = 1.041667); NB2 cell 51 asserts the reciprocal |
| E20 | R | `pv` and `npv`; NB5 section 5 |
| E21 | R | Diagram inspected: child-to-parent solid arrows, labelled dashed arrows |
| E22 | R | NB2 cell 65: staircase forwards, strengths and weakness, splines named only |
| E23 | R | NB2 section 6; `get_zero_rate(0)` returns the first node's rate |
| G1 | R | NB3 sections 1 to 4 |
| G2 | R | `zip` NB2, `enumerate` NB3, `isinstance` and `type().__name__` NB4 (one stray `list.index` in NB7, R22) |
| G3 | R | NB4 cell 10 deliberate `AttributeError`; `ReportPDF(FPDF)` named |
| G4 | R | NB3 section 5; every module class has `__repr__` |
| G5 | R | `CashFlows.set_cash_flows` overridden; NB4 section 2 |
| G6 | R | NB1 section 2 |
| G7 | R | NB4 section 3: sum, annuity formula, par check, week 1's 926.40 |
| G8 | R | NB2 section 3; `get_forward_rate`; staircase plots in NB2, NB5, NB6 |
| G9 | R | Each term defined at first use; README glossary |
| G10 | R | Curves plotted in NB2, NB5, NB6, NB7 (14 figures viewed) |
| G11 | R | RBA snapshot of 16 December 2026 checked against the raw F1 and F2 tables: all seven values, titles and sources match |
| G12 | R / O | Bills by days; simplification boxes (NB4 s8, NB6 s11, README); duration and DV01 in NB7. Accrued interest and the Treasury bond formula are named as out of scope |
| G13 | R | NB4 sections 1 and 7 |
| G14 | R | NB3 section 9; NB5 section 7 |
| G15 | R | NB3 section 7 |
| G16 | R | 114 tests; NB7 section 6 |
| G17 | R | NB6 section 6 and cell 54 (every input reprices) |
| G18 | R | NB1 conventions table; NB6 cells 10 and 71 |
| G19 | R | NB6 section 9 (`par_yield`, three curves on one chart) |
| G20 | R | NB1 section 5; `rate_tools.py` |
| S1 to S4 | R | One sequence 1 to 7; rate notebooks first; four TVM notebooks merged into two |
| S5 | R | NB4 section 7 asserts notebook-built and module objects agree |
| S6 | R | No inline copy of `ZeroCurve` or `exp_interp` |
| S7 | R | `Portfolio` is NB4 section 6, before the one Recap |
| S8 | R | NB6 sections 2 to 6, one step per cell |
| S9 | R | `class_reference.md`, linked from the README and shown in NB6 and NB7 |
| P1, P2 | R | README to the common order; template parts present in all seven notebooks |
| P3 | R | Five exercises and two or three predictions per notebook; all 35 solutions executed by me |
| P4 to P9, P11, P12 | R | As the blueprint section 6 says; confirmed by reading |
| P10 | P / O | Taught in NB3 section 7; getters stay in the module (C2) |
| P13 | P / O | Default `frequency=4` kept and demonstrated (NB4 cell 88); every example passes it |
| P14 to P16 | R | NB1 and NB2 |
| P17 | R | Docstrings throughout; `pycodestyle --max-line-length=100` and `pyflakes` clean (I ran both) |
| P18 | P / O | `YieldCurve` name kept and explained in NB6 section 5 |
| P19 | P | Fresh outputs equal stored outputs except R3 and R17 |
| P20 | R | NB2 section 4; NB5 rule (c) |
| P21 | P | The blockquote wording is right; the new sentence "Nobody publishes them" is wrong (R1) |
| P22 | R | Unsupported application lists gone |
| X1, X2, X3 | P / O | Notebooks renamed; module names, `Bank_bill`, `get_AtMat` and `AtMats` kept with preferred names added |
| X4 | R | Fixed import lines |
| X5 to X7 | R | Clean under `pycodestyle` and `pyflakes` |
| X8 | P | NB6 imports two unused names (R11) |
| X9, X10 | R | I read every cell and saw no typo; no spell-checker was run |
| X11 | R | Scan for US spellings found none (only `optimize`, `CashFlows`, `LICENSE`, "program", "practice" as a noun) |
| X12, X13 | R | One level-1 heading per notebook; "standard library" used correctly |
| X14 | R | `-$100.00` via `format_money`; instrument cash flows printed without a dollar sign |
| X15 | R | No `tabulate` |
| X16 | R | `pip install <copy of the repository>` into a clean venv installed `fm-yield-curve 1.0.0` with scipy and numpy only; three modules imported from `/tmp` |
| X17 | R | `.gitignore` is the A27 list plus `*.egg-info/` and `build/`; `images/class_diagram.png` is not ignored |
| X18 | R | No single-quoted string literal in code cells (one apostrophe pair inside a double-quoted string) |
| X19 to X22 | R | Boilerplate gone; names fixed; f-strings only |

**File plan and API.** Everything in blueprint 2.1 exists except the `CONTENT_REVIEW.md` status table (R7); `REWRITE_BLUEPRINT.md` exists and is not in the plan (R4). Every test name in section 3.6 exists. `.devcontainer/devcontainer.json` and `pyproject.toml` equal the blueprint text. The builders' reported departures (extra input checks, `__repr__` details, helper names, 114 tests, diagram label, "Terms of use" section, five published and six interpolated inputs, `tools/build_data.py --output`) are as described; I saw nothing they did not report except R5, R6, R15 and R18.

## 3. Verified correct

**Install and tests.** Fresh venv from `requirements.txt` (numpy 2.5.5, pandas 3.1.2, matplotlib 3.11.2, scipy 1.18.1, pytest 9.2.0, ipykernel 7.4.0): `python -m pytest` gives 114 passed. I read the four test files: no test without an assertion or a `pytest.raises`, none trivially true. Mutation check, 12 single edits to the modules (day count 360, bond discounting exponent, par default, `pv` including time 0, shift sign, forward formula, no sort in bootstrap, `to_continuous`, quote memory, linear interpolation, bill setter calling the public `set_ytm`, portfolio `add_bond` calling public `set_cash_flows`): 11 fail the suite, 1 survives (R16).

**Notebooks.** All seven executed from a fresh kernel, each alone, with the blueprint's command, no `--allow-errors`, with `HTTP(S)_PROXY` pointed at a dead port: exit code 0. The only errors are in the 13 cells tagged `raises-exception`, each announced and commented as deliberate. No stderr output. Fresh outputs equal stored outputs in every cell except R3 and R17; all 14 figures are byte-identical. `nbformat.validate` passes; kernelspec is `Python 3` / `python3`; no path in metadata; execution counts run 1..n; cell ids unique; largest notebook 544 KB; no cell prints more than 11 table rows.

**Numbers.** `work/verify/indep.py` recomputes, with no repository import, every printed result I could find: all of NB1 (five balances, EARs, the ASX value 987,821.38, conversions, discount factors, exercises 1 to 5); the teaching curve (discount factors, forwards 4.00, 4.40, 4.80, 5.10, 5.45%, interpolated points, 4.9992%, exercises); NB3 (1,109.59, 231.78, 1,203.42, 99.9507, loan 619.37 and 22,297.41); NB4 (bill and bond prices, 5.0451%, 4.0533%, portfolio 396.84, 80.8623, 104.5698 / 95.6622, 4.6396%, 9 dates, 31 halvings); NB5 (2,295.25, the four PV and NPV lines, 0.1544, 4.0201%, 2,741.29, 99.2528, 5.35%); NB6 (hand bootstrap, exercise 1 and 2, the full RBA table of 11 nodes from the CSV with my own bootstrap, par yields, 95.1638 and 4.3298%, the 10 bp bump, the general bootstrap by my own `brentq` loop: 4.8005, 4.9102, 5.1539, 4.4078, 4.2686, 4.2877, 4.6530% and the 4.1635% forward); NB7 (PVs, +1% values, DV01s, durations, the shift table, 91.33, Macaulay 4.5482 and modified 4.4516, exercises 1 to 3). Every one agrees with the notebook to the digits printed. The committed zero curve file agrees with my bootstrap to 5e-9.

**Data.** `tools/build_data.py --offline` on the staged RBA tables reproduces the three CSV files byte for byte; SHA-256 of the zero curve file is the value pinned in the test. The seven yields, series titles ("EOD 3-month BABs/NCDs" and so on), the "interpolated" description of the bond yields and the ASX / RBA source rows were read from the raw F1 and F2 files.

**Sources.** ASX guide (PDF text extracted): simple interest, actual/365, the 365 not 360 note, the US simple discount sentence, half-yearly Treasury bond coupons, $987,821.38 (see R8 for wording). Federal Reserve SVB review page and Open Market Operations page (fetched through a summarising tool, with quotations requested): about $212 billion, 94 per cent uninsured, 78 per cent held-to-maturity, majority agency MBS of 10 years or more, duration 6.2 years, $21 billion sale, $1.8 billion after-tax loss, $2.25 billion raising, over $40 billion and over $100 billion outflows, closed on the morning of 10 March by the California regulator with the FDIC as receiver, "did not effectively manage the interest-rate risk, including actively removing hedges as rates were rising", and the target range rows (0 to 0.25% before, 0.25 to 0.50% on 17 March 2022, seven more increases, 4.50 to 4.75% on 2 February 2023). All as the notebook states.

**Solutions.** Each `python` block of each collapsed solution was appended as a cell after its exercise and the notebooks re-executed (`work/verify/sol/SOL_*.ipynb`): 39 blocks, no error, every stated answer reproduced, including NB7 exercise 4 (3 passed) and exercise 5 (3 passed; 4.5482 and 4.4516). One solution's explanatory text is wrong (R5).

**Charts.** All 14 notebook figures and the class diagram were rendered and looked at: titles, axis labels with units, legends, log axis labelled, no clipped text, no misleading scale beyond R26.

**Compatibility.** Public API of HEAD against the working tree by introspection: nothing removed except `np` (R6). Old-style calls and the earlier report's cases on the new modules: V1 (no-argument `set_ytm` subclass built with setters) works; spread subclass applied once; `Bank_bill(); set_price(98.75); set_maturity(0.5)` keeps 98.75; `Bond(); price = 95; ...` first cash flow -95; unquoted 5% bond at 100 with yield 5%; `Bond(price=95).get_ytm()` is a float; `exp_interp` with an array works and below range raises; old duck-typed `npv` object works; positional `Bank_bill(100, .25, .05, 100)` and `Bond(100, 3, .05, 2, .05, 100)` stored as given; `add_zero_rate(0, 0)` accepted. Subclasses that override `add_discount_factor`, `add_zero_rate`, `set_cash_flows`, `add_cash_flow`, `clear_cash_flows`, `set_price`, `add_bond` with other signatures do not break base-class code; the only `self.` calls to public methods in the modules are the curve's reading methods, as the blueprint allows. The nine notebooks recovered from git history (three labs, four solutions, tutorial answers, one skeleton) ran against the modules of `38579e8` and the new modules: no error on the new modules; the differences are the intended ones (repeated-date NPV, time-0 zero rate, the lab 2 solution that failed before now runs).

**Rules.** No key-like string anywhere (pattern search; the only hits for "API keys" and "passwords" are the AI policy paragraph). No assessed work in the repository at HEAD or now; `LICENSE` and `CODEOWNERS` unchanged. No em or en dash outside `CONTENT_REVIEW.md`. No YouTube link, no `inplace=True`, no `lambda`, no `importlib`, no random numbers, "share" not "stock". No file over 1 MB; repository 2.9 MB without `.git`. No `__pycache__`, `.pytest_cache`, `output/`, `build/` or `*.egg-info` in the working tree.

## 4. Not checked

- Not run in a real Codespace, in VS Code's notebook front end, or on any Python other than 3.13.18; lower version bounds in `requirements.txt` not tested.
- The current `FM_labs` repository was not available; compatibility rests on the notebooks in this repository's history and my own probes.
- `pip install` was run on a copy of the tree (so that pip would not write `build/` into the repository), not on `/home/user/FM_yield_curve` itself; `pip install -e` not tried.
- The live-download cell was not executed inside the notebook with the flag on; its code was run standalone, offline against the saved table and once live.
- RBA table F17 was found through a search result and the RBA release schedule, not opened; the RBA copyright notice and the AOFM pages were not read.
- The Federal Reserve pages were read through a tool that returns extracted quotations, not the raw page.
- Week 2 references (notebook and section numbers for `assert`, `raise`, `np.isclose`, `ReportPDF`, the grid search) were checked against the week 2 blueprint, not against a built week 2. Week 1 references were checked against the reviewed week 1 notebooks.
- No spell-checker was run; time estimates were not assessed; the 41 CROSS_CHECK amendments were checked through the blueprint's section 10 mapping, not one by one.
- `class_reference.md` was read in full and spot-checked against the modules, not checked row by row.
