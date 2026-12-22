# Content review: findings (Step 1)

Branch `content-review`, off `main`. No teaching content has been edited yet. Each finding has an ID so you can say which to act on.

## How this was checked

- Read every in-scope notebook and markdown file in full.
- **Ran** all code cells in notebooks 2, 3, 4, 5, 7, and the parts of 6 and 8 that need only pandas and numpy (Python 3.13, pandas 3.0, numpy 2.5).
- **Not run**: cells needing scipy, matplotlib, seaborn, scikit-learn, yfinance or fpdf2 (I could not install packages in this session), and cells that call live APIs. Those were reviewed by reading, plus the outputs stored in the notebooks. Findings that rest on reading only are marked *(read, not run)*.
- Every relative image link in the three git markdown files was checked against the files on disk.

## Overall assessment

**Is the progression 0 to 9 coherent?** The topic order is sensible (setup, running Python, types, control flow, strings, collections, functions, files, libraries, APIs), but the difficulty curve is not. Notebooks 2 to 5 are very gentle and short. Notebook 6 jumps to Black-Scholes with `scipy`, notebook 7 uses `lambda`, generator expressions, docstrings and `next()`, and notebook 9 uses `try/except`, none of which are taught. Notebook 0 demonstrates pandas, numpy, seaborn and scikit-learn before the student has seen a variable.

**Are the finance examples accurate and motivating?** Mostly accurate, and the stock-price framing is consistent. The bond and Black-Scholes formulas are correct. The weaker points are small: filling missing prices with zero, calendar-day "trading dates" that fall on weekends and holidays, pre-split GOOGL and AMZN prices dated 2023, and an "annual-pay" bond formula described as "market standard". The examples in notebooks 2 to 5 are finance-flavoured (lists of prices) more than finance-motivated; few answer a question a finance student would actually ask.

**Could a student work through it alone?** Not at present. Four things stop them:

1. Nothing tells them how to get this repository into a Codespace (README is empty, and `git clone` is not in the cheat sheet).
2. Notebook 7 fails from the third cell because its data files are not in the repository.
3. There is nothing to attempt in notebooks 1 to 9: no exercises, no predictions, no checks.
4. The git practice exercises have blank steps and one step that cannot work as written.

The course description says it teaches the terminal, but there is no terminal lesson. The only instruction is one line about `cd` in notebook 1.

---

## 1. Errors

Ordered by how badly they block a student.

| ID | File | Issue | Why it matters | Suggested fix |
|---|---|---|---|---|
| E1 | `7_file_handling.ipynb` | **Ran: 10 of 11 code cells fail** with `FileNotFoundError`. `sample_data/portfolio.csv`, `sample_data/portfolio_report.md` and the `output/` folder do not exist in the repository. | The whole notebook is unusable after the first cell. A beginner cannot tell a missing file from their own mistake. | Add `sample_data/portfolio.csv` (columns `symbol, company, sector, price, shares, value`, which is what the code expects) and `sample_data/portfolio_report.md`. Create `output/` in the notebook with `os.makedirs("output", exist_ok=True)`. |
| E2 | `requirements.txt` | **Confirmed.** Lists only `pandas`. The notebooks import numpy, scipy, matplotlib, seaborn, requests, scikit-learn, yfinance, fpdf2, lxml, and ipywidgets. | `pip install -r requirements.txt` leaves most notebooks broken. | List all of them. Also add `ipykernel` so notebooks run in a fresh environment. |
| E3 | `0_Prereading_2025.ipynb` cells 31 and 39 | **Confirmed.** Both the terminal command and the install cell use `scipystats`. The course imports `from scipy.stats import norm`, which needs `scipy`. I did not check whether a package called `scipystats` exists on PyPI; either way it is not the one the course uses. `scikit-learn` is used in cell 16 but is in neither install list. | Notebook 6 fails at the Black-Scholes cell. Installing an unknown look-alike package name is also a habit worth not teaching. | Replace with `scipy`, add `scikit-learn`, and point both places at `pip install -r requirements.txt`. |
| E4 | `0_Prereading_2025.ipynb` cell 36 | `python3 -m pip install –-upgrade pip` contains an en dash, not two hyphens. | Copy and paste fails with a confusing error. | Use `--upgrade`. |
| E5 | `git_practice_exercises.md` Exercise 2 | The branch is created in the browser, then step 2 says "verify you're on the new branch" with `git branch`. The Codespace does not know about a branch made in the browser and is still on `main`. | The first branching exercise does not work as written. | Create the branch in the terminal with `git checkout -b`, or add `git fetch` and `git checkout <name>`. Then use `git push -u origin <name>`. |
| E6 | `git_practice_exercises.md` Exercise 3 | Tells the student to review their own pull request and click "Approve". GitHub does not let an author approve their own pull request. | The student is stuck on a button that is disabled. | Change to "Comment", or make it a pair activity. |
| E7 | `git_cheat_sheet.md`, "Forgot to Pull Before Making Changes" | Runs `git stash pop` without a `git stash` first. | The command fails with "No stash entries found", or `git pull` refuses to run before it. | Add `git stash` before `git pull`. |
| E8 | `git_cheat_sheet.md`, "Problem: Merge Conflicts" | The conflict markers have been lost; the block shows only "Your changes". | The student cannot recognise what a conflict looks like. | Restore the `<<<<<<<`, `=======`, `>>>>>>>` example. |
| E9 | `exercise_equity_research_with_git/analyst_report.ipynb` cell 0 | Installs `fpdf`. The guides install `fpdf2`. Both provide the same `fpdf` module, and having both installed is a known source of breakage. *(read, not run)* | The PDF guides may stop working after this cell is run. | Install `fpdf2` only. |
| E10 | `exercise_equity_research_with_git/0_fpdf_example.ipynb` | Image path is hard-coded to `/workspaces/FM_intro/...`. | Fails for anyone whose repository has a different name or who works locally. A student's own repository will have a different name. | Use the relative path `assets/stock_market.jpg`. |
| E11 | `exercise_equity_research_with_git/1_fpdf_quick_guide.ipynb` cell 13 | Looks for `stock_market.jpg` in the notebook folder; the file is in `assets/`. | The image demo silently takes the "image file not found" branch. | Use `assets/stock_market.jpg`. |
| E12 | `exercise_equity_research_with_git/archive_api.ipynb` | The first API call uses the CoinDesk endpoint, which has been retired. The stored output is a `ConnectionError`, and the next two cells depend on it. | An in-folder notebook whose first example fails. | See S6: move it out of the exercise folder or remove it. |
| E13 | `5_working_with_lists_tuples_dicts_sets.ipynb` cell 5 | States "Dictionaries are unordered". Since Python 3.7 they keep insertion order. | A factual error that students will repeat. | "Dictionaries map keys to values and keep the order in which items were added." |
| E14 | `9_api_brief.ipynb` cell 9 | Comment says "Download historical data for Microsoft"; the code downloads `BHP.AX`. | Small, but a beginner trusts comments. | Fix the comment. |
| E15 | `1_what_is_python.ipynb` cell 2 | Text says the `Mod_3` sub folder; the command is `cd FINMA/Mod_1`. | The one terminal example in the course contradicts itself. | Make them match. |
| E16 | `8_using_libraries.ipynb` cell 15 | **Ran.** The new row's date is a string, so after `concat` the `Date` column silently changes from datetime to `object`. | Teaches a pattern that breaks date handling later. | Use `pd.Timestamp('2023-01-06')`. |
| E17 | `0_Prereading_2025.ipynb` cells 34 and 36 | Says Macs come with Python pre-installed and to run `python --version`. macOS has not shipped Python since version 12.3, and the command is `python3`. | Mac students get "command not found" at the first step. | Update, and use `python3` throughout. |
| E18 | `0_Prereading_2025.ipynb` cell 44 | The "GitHub Learning Lab" link (`lab.github.com`) is retired; the replacement is GitHub Skills. The three `docs.microsoft.com/learn` links use an old address. *(not checked live)* | Dead links in pre-reading undermine confidence. | Replace and re-check every link in that cell, including the YouTube links. |

Known issue you raised that is **not** an error: the misspelled asset names (`paralell changes.png`, `paralell readme change.png`). Both links in `git_GitHub_visually.md` resolve today. If the files are renamed, lines 49 and 59 of that file must change in the same commit. Nothing else in the repository refers to them. See X6.

---

## 2. Gaps

### Used before taught, or never taught

| ID | Concept | Where it is used | Suggested home |
|---|---|---|---|
| G1 | Arithmetic operators (`+ - * / ** // %`) and augmented assignment (`+=`, `*=`) | `*=` and `+=` in notebook 3; `**` in notebook 6 | Notebook 2, new section |
| G2 | Comparison and logical operators (`== != > <`, `and`, `or`, `not`, `in`) | Notebooks 3 and 4 | Notebook 3, before `if` |
| G3 | `elif` (**confirmed**) | Notebook 4 cell 12, no explanation. Notebook 3 teaches only `if`/`else`. | Notebook 3 |
| G4 | `range()` (**confirmed**) | Notebook 4 cell 18 | Notebook 3, with `for` |
| G5 | Indexing and slicing of strings and lists (**confirmed**) | `prices[1:]` in notebook 0, `[0]` and `[-1]` in notebooks 4 and 5, `portfolio[:3]` in notebook 7. Only numpy slicing is ever shown, in notebook 8. | Notebook 4 (strings), notebook 5 (lists) |
| G6 | `return` versus `print` (**confirmed**) | Never explained. Notebook 6 cell 18 makes it worse: `distance_from_zero('cat')` prints "Not Possible" and then the caller prints `None`. | Notebook 6, section 1 |
| G7 | f-strings and format specifications (`:.2f`, `:,.2f`, `:6`) | Notebook 3, before notebook 4 introduces them in one line. Notebook 7 uses width and alignment specifications with no explanation. | Notebook 2 (basic), notebook 4 (full) |
| G8 | Indentation and code blocks | Every notebook from 3 on | Notebook 3, first section |
| G9 | Comments (`#`) | Everywhere, never named | Notebook 2 |
| G10 | Type conversion and `type()` (`int()`, `float()`, `str()`) | `float(row[3])` in notebook 7 | Notebook 2 |
| G11 | `import`, `from ... import`, `as` aliases, what `pip install` does | `import math` and `from scipy.stats import norm` in notebook 6. Notebook 8 is titled "Using libraries" but never explains importing. | Notebook 6 (short note), notebook 8 (new opening section) |
| G12 | Dictionary `.items()` and tuple unpacking | Notebook 3 cell 6, before dictionaries are taught in notebook 5 | Move the example to notebook 5, or add a forward reference |
| G13 | `with` statements and file modes | Notebook 7, used with no explanation of `with`, `"r"`, `"w"`, `"a"` | Notebook 7, part 1 |
| G14 | Relative paths and the working directory | Notebook 7 | Notebook 7, part 1 |
| G15 | `lambda`, `sorted(key=...)`, generator expressions, docstrings, `next()` | Notebook 7 cells 7, 11 and 21 | Explain briefly where used, or simplify the code |
| G16 | `try`/`except` and `None` | Notebook 9 cell 5; `None` also in notebooks 6 and 8 | Short section in notebook 6 or 9 |
| G17 | `**kwargs` | Named in notebook 6 section 6, never shown | Show it, or drop the mention |
| G18 | `break` and `continue`; infinite `while` loops | Never taught | Notebook 3 |
| G19 | List comprehensions | Never taught; students will meet them in any pandas or finance code | Notebook 5 |
| G20 | Reading errors and tracebacks | Never taught | Notebook 1 or 3. This is the single most useful skill for self-study. |
| G21 | Notebook kernel state (run order, restart, "Run All") | Never taught. Notebook 6 depends on it (see S3). | Notebook 0 or 1 |

### Needed later but never taught

| ID | Gap | Why it matters | Suggested fix |
|---|---|---|---|
| G22 | **The terminal.** No lesson on `pwd`, `ls`, `cd`, `mkdir`, paths, or what the `$` prompt means. | The course says it teaches the terminal, and the git material assumes it. | New section in notebook 1, or a short `terminal_basics.md` beside the git guides. |
| G23 | **Getting this repository.** Nothing explains fork, clone, or "open in Codespaces" for `FM_intro`. `git clone` is absent from the cheat sheet. | A student cannot start. | README (see P1) and a "Remote repositories" section in the cheat sheet with `git clone`, `git remote -v`, `git fetch`, `git push -u`. |
| G24 | **Writing and importing your own `.py` module.** | The equity research task requires `commentary.py` to be imported into a notebook. | Short section at the end of notebook 6 or 8. |
| G25 | **Saving a chart** with `plt.savefig()`. | The task sheet says to "manually save" the chart; notebook 8 only shows `plt.show()`. | Add to notebook 8 part 3. |
| G26 | **Reading a CSV with pandas** (`pd.read_csv`, `to_csv`). | Notebook 7 teaches the `csv` module at length; notebook 8 never connects it to pandas. This is the method students will actually use. | Add to notebook 8 part 1, reusing notebook 7's `portfolio.csv`. |
| G27 | **Collaboration in git**: adding collaborators, cloning a teammate's repository, pulling others' changes, reviewing someone else's pull request. | Every practice exercise is solo; the equity research task is a three-person workflow. | Add a pair exercise (which also fixes E6). |
| G28 | **Secrets.** Never commit API keys. | `archive_api.ipynb` puts an API key in a notebook cell; the exercises list "committing sensitive data" as a mistake without saying how to avoid it. | Short note in notebook 9 and the cheat sheet. |
| G29 | **yfinance output shape.** `yf.download` returns two-level column headers (visible in the stored output of notebook 9). | Students following notebook 8's `df['Close']` pattern get a DataFrame, not a Series, and are confused. | One explanatory cell in notebook 9. |

---

## 3. Sequencing

| ID | File | Issue | Why it matters | Suggested fix |
|---|---|---|---|---|
| S1 | `0_Prereading_2025.ipynb` | Order is: why Python (with pandas, numpy, seaborn and scikit-learn code), why GitHub, why VSCode, then setup. The code cells cannot run until the setup further down is done. | A student who presses "Run" on the first code cell gets an import error before installing anything. | Move setup first, or label the early cells "read only for now; you will run these after setup". |
| S2 | `0_Prereading_2025.ipynb` | Setup is described twice: once for Codespaces, once for local, with Jupyter extension installation and package installation repeated in each. "Installing Python Itself" with `sudo apt` is rarely needed in Codespaces. | A beginner cannot tell which path is theirs. | One clearly marked recommended path (Codespaces), with local install collapsed under an "Optional" heading. |
| S3 | `6_working_with_functions.ipynb` | **Confirmed.** `bond_valuation(C, r, n, F)` in section 2 is redefined as `bond_valuation(C, n, F, r=0.05)` in section 4 and again in section 8. The change of parameter order is not mentioned. Nothing explains *why* `r` had to move (parameters with defaults must come last). | A student who re-runs the section 2 cell after section 4 gets a wrong number with no error: `bond_valuation(50, 0.05, 10, 1000)` under the new definition treats 0.05 as years. This is a silent, plausible-looking mistake. | Give the default-value version a new name (for example `bond_valuation_default_rate`), or keep the name and add a clear callout explaining the rule and the reorder. |
| S4 | `6_working_with_functions.ipynb` | Black-Scholes is the second example, straight after `square(x)`. It needs imports, `math`, `scipy` and tuple return, all before default arguments are taught. Section 7 ("multiple return values") then says "we have already modified" the function. | Largest difficulty jump in the course. | Order as: simple function, `return` versus `print`, bond valuation, defaults, keyword arguments, multiple return values, then Black-Scholes as the capstone. |
| S5 | Notebooks 2, 3, 5 | Lists, tuples, dictionaries and sets are introduced in notebook 2, used in loops in notebook 3, then introduced again in notebook 5. | Repetition without progression, and notebook 3 uses dictionary iteration before notebook 5 explains it. | Keep notebook 2 to scalars (int, float, string, bool) plus a one-paragraph preview of collections, and make notebook 5 the full treatment. Alternatively keep the structure and add explicit forward and backward references. |
| S6 | `exercise_equity_research_with_git/` | The folder holds a task sheet, a scaffold (`analyst_report.ipynb`), three fpdf guides, an archived API notebook, two loose images and a generated PDF, with no stated order. The task sheet and the scaffold describe **different exercises**: the task sheet asks for `EAR_generator.ipynb`, `commentary.py` and per-ticker text files; the scaffold has TODOs for web scraping, forward P/E, and "price targets CSV/XLSX and ASX200 history CSV" that do not exist in `assets/`. | A team cannot tell which is the brief. | Decide which is authoritative (I suggest the task sheet), align or remove the scaffold, and add a short README giving the reading order. Move `archive_api.ipynb` out, or delete it. |
| S7 | `9_api_brief.ipynb` | The overview lists POST requests, Alpha Vantage, web scraping and sentiment analysis. None are in the notebook. The only numbered heading is "Part 3". | The student looks for content that is not there. | Rewrite the overview to match, and renumber. |
| S8 | `git_via_terminal/` | No stated order for the three guides. | The natural order is visual guide, cheat sheet, exercises. | State it in the README. |
| S9 | Course-wide | Git lives in a side folder with no link from the numbered notebooks, yet notebook 0 says GitHub is central. | Students do not know when to do the git material. | Say when in the README, for example after notebook 1. |

---

## 4. Pedagogy

| ID | Scope | Issue | Why it matters | Suggested fix |
|---|---|---|---|---|
| P1 | `README.md` | **Confirmed**: title only. | It is the landing page. | Add: who the course is for, how to open it in Codespaces, how to install requirements, a table of notebooks in order with one line each, where the git material fits, and how to get help. |
| P2 | Notebooks 1 to 9 | **Confirmed, and wider than reported**: no exercises in notebooks 1 to 9, not only 1 to 6. | Beginners learn by writing code. Reading and re-running is not practice. | End each notebook with three to five graded "Your turn" exercises with empty cells, plus collapsed solutions (`<details>`) or a separate solutions file. Add one or two "predict the output before you run it" prompts mid-notebook. |
| P3 | Notebooks 1 to 9 | No learning objectives at the top and no summary at the end. | Students cannot check what they should now be able to do. | Three or four "By the end you will be able to" bullets, and a recap. |
| P4 | Notebooks 3 to 8 | Stored outputs are inconsistent: notebooks 0 and 9 have them, notebook 2 has two, the rest have none. | On GitHub, and in the companion app, a reader sees code with no result. | Pick one policy. I suggest committing outputs for all notebooks. |
| P5 | `0_Prereading_2025.ipynb` | Around 1,500 words on "Why GitHub" and "Why VSCode" before any setup. It reads as promotional copy and repeats itself ("Showcase Your Work" appears twice; Copilot and Codespaces are each described in two places). Claims such as "the best IDE" are opinion stated as fact. | High reading load for low value at the point where students most need clear instructions. | Cut each to a short paragraph and a few bullets. |
| P6 | `0_Prereading_2025.ipynb` | Copilot is recommended with no guidance on using it while learning. | Beginners who autocomplete everything do not build the skills the assessment needs. | A short paragraph on how you want it used. This is a course policy decision, so I would want your wording. |
| P7 | `1_what_is_python.ipynb` | Three markdown cells and no code cells. It shows `def` and `import` in its first examples. It never explains the three ways to run Python (REPL, script, notebook) or when to use each. It asks why 4 and 4.0 differ and never answers. | The first "real" lesson gives the student nothing to run. | Add runnable cells, the three-ways comparison, and the answer (which leads into notebook 2). |
| P8 | `2_data_types.ipynb` | Every cell is assign-then-print. No operations on the values, no `type()`, no naming rules for variables, no explanation of `=` as assignment. | The student sees types but does not do anything with them. | Add G1, G9 and G10 here with small finance calculations (position value, simple return). |
| P9 | `4_string_operations.ipynb` cell 8 | "Check if a stock symbol is in a list of symbols" actually tests a substring of a string. `"GOOG" in symbols` is also `True`. | Teaches a pattern with a real bug in it. | Test against `symbol_list`, and show the substring pitfall as a teaching point. |
| P10 | `5_working_with_lists_tuples_dicts_sets.ipynb` | Reuses the name `stock_prices` for a list and then a dictionary. No guidance on choosing between the four types. No `len`, `in`, `sorted`, `.get()`, `.keys()`, `.values()`, or nested structures (a list of dictionaries, which notebook 7 relies on). Immutability of tuples is asserted but not shown. | The "which one do I use" question is the main thing a beginner needs from this notebook. | Add a comparison table, the missing methods, a cell that shows the `TypeError` from changing a tuple, and a list-of-dictionaries example. |
| P11 | `6_working_with_functions.ipynb` | Single-letter parameters (`C`, `r`, `n`, `F`, `S`, `X`, `T`) match the formulas but are reassigned as global variables several times, alongside the function parameters of the same name. No docstrings. No mention of scope. | Combined with S3, it is hard to know which `r` is in play. | Use descriptive names in calls (`coupon`, `rate`), add a short scope note, and add docstrings. |
| P12 | `6_working_with_functions.ipynb` cell 18 | The "built-in functions" section sits in the functions notebook, and `round(55.5)` is shown without noting that Python rounds halves to the nearest even number (**ran**: `round(2.5)` gives 2). | Finance students will assume Excel-style rounding. | Move built-ins earlier (notebook 2 or 3) and add the rounding note. |
| P13 | `7_file_handling.ipynb` | Part 1 is titled "Reading from files" and begins by writing. The first cell does four things at once. Hard-coded figures ("Date: January 4, 2026", "$111,089.65") are written to a report instead of computed. | Mixed message on the first cell; hard-coded totals are the opposite of what modelling teaches. | Split the first cell, fix the title, compute the totals. |
| P14 | `8_using_libraries.ipynb` | 52 cells covering pandas, numpy and matplotlib with one-line explanations. `print(df.info())` prints a stray `None`. No `read_csv`, no `set_index`, no `loc` versus `iloc` explanation, no `pct_change` (which notebook 0 uses as its headline example). Tables are shown with `print(df)` instead of the notebook's rich display. | This is the notebook most relevant to the rest of the course and the most compressed. | Add an opening section on importing (G11), add G25 and G26, fix `info()`, and add a short worked example: load prices, compute returns, plot them. Consider splitting into three notebooks later; that would need new file names, so I have not proposed it here. |
| P15 | `8_using_libraries.ipynb`, finance accuracy | (a) `fillna(0)` on a price series. (b) `np.std` and `np.var` default to the population formula while pandas `.std()` uses the sample formula; not mentioned. (c) Dates use calendar days, so "prices" fall on a Sunday and a public holiday. (d) GOOGL at 2,800 and AMZN at 3,400 with 2023 dates are pre-split prices. (e) The covariance example uses three observations. | (a) and (b) are habits that produce wrong risk numbers. | Forward-fill instead of zero; add a note on `ddof=1`; use business-day frequency; refresh the prices or label them illustrative. |
| P16 | `6_working_with_functions.ipynb`, finance accuracy | "Market standard bond formula" is the annual-coupon textbook formula. The example prices at exactly 1,000 because coupon rate equals yield, which is a useful check that is not pointed out. The formula divides by zero when `r = 0`. Black-Scholes assumptions (European, no dividends, annualised volatility) are not stated. | Small, but these are the details a finance lecturer will be asked about. | Rename to "annual-coupon bond pricing formula", add the par check as a "does this make sense?" prompt, state the assumptions. |
| P17 | `9_api_brief.ipynb` | The first example is weather, justified only as "no API key needed". The exchange-rate API in notebook 0 is a finance example that also needs no key. No explanation of status codes, query parameters, or how to explore a JSON response. No fallback when Yahoo rate-limits. The install advice uses `--break-system-packages`. | Lost chance for a finance example; yfinance failures are common in class; that flag is poor advice for beginners. | Lead with the exchange-rate API, add a "reading a JSON response" walk-through, drop the flag, and ship a small CSV of BHP prices as a fallback. |
| P18 | `git_practice_exercises.md` | Exercises 2 and 3 have blank steps (no file contents, no pull request title, "Make sure you're on the branch:" with no command). "Questions to answer" ask about things not covered ("untracked file" when the file is modified, not untracked; "fast-forward merge"; "what happens to your files when you switch branches" before any switch). Branch names change mid-exercise (`{branch}` and `update-readme`). No expected output is shown anywhere. After merging on GitHub, there is no step to `git checkout main` and `git pull`, which Exercise 4 depends on. The prerequisite says "Git installed" although the exercises use Codespaces. | A student alone cannot tell if they have succeeded. | Fill in every step, show expected `git status` output at key points, add an answers section, fix the names, add the pull step. |
| P19 | `git_practice_exercises.md` Exercise 5 | Asks every student to open a pull request on a public third-party repository (`firstcontributions/first-contributions`) and "wait for it to be merged". | Depends on outside maintainers and gives no skill the pair exercise in G27 would not. | Replace with fork-and-pull-request against a course repository or a classmate's repository. |
| P20 | `git_cheat_sheet.md` | "(important)" appears inside code blocks, including on `git reset --hard HEAD~1`, which is the most destructive command on the page. `git push --force` is offered to beginners. The "Start new project" scenario does not start a project. `git checkout` is used throughout with no mention of `git switch`. The staging-area diagram is one line of commands. | Marking a destructive command "important" invites its use. | Mark destructive commands with a warning instead, remove or caveat `--force`, rename the scenario, mention `git switch`, and add a small diagram of working directory, staging area, local repository and remote. |
| P21 | `finma_python_ER_task_sheet.ipynb` | One markdown cell. No learning goals, no definition of done, no expected repository layout, no timing. The leader has nothing to do while waiting. The second member is told to create a branch in the browser, with no step for getting it into their Codespace (the same problem as E5). Requires skills from G24, G25 and G27. | The capstone of the git material is the least scaffolded item in the repository. | Restructure as numbered steps per role with the exact git commands, an expected file tree, a checklist, and parallel work for the leader (the fpdf skeleton). |
| P22 | fpdf guides (`0_`, `1_`, `2_`) | All use the old calling style (`'Arial'`, positional `ln`). The stored output of `0_fpdf_example` is a wall of deprecation warnings. `0_fpdf_example` and section 3 of `1_fpdf_quick_guide` are near-duplicates. *(read, not run)* | Students copy the pattern and get warnings they cannot interpret. | Update to current fpdf2 style (`'Helvetica'`, `new_x`/`new_y`, `text=`), and merge the duplicate. I would need to run these to confirm the exact replacements. |
| P23 | Course-wide | Terminology varies: "stock symbol", "ticker" and "symbol"; "library", "package" and "module"; "VSCode" and "VS Code"; "Codespaces" used as singular and plural; "Co-pilot" and "Copilot"; "strike" as `X` here and commonly `K` elsewhere. Heading styles differ (centred HTML title in notebook 0, "Part N" in 7 to 9, "N." in 2 to 6). Quote style varies between notebooks. | Beginners read different words as different things. | Agree a short glossary and apply it. |

---

## 5. Polish

| ID | File | Items |
|---|---|---|
| X1 | `0_Prereading_2025.ipynb` | Typos, **confirmed**: "languate", "There a certain", "eventhough", "this is not software of even code", "can be source of", "do you work", "the python the packages", "Rick click", "comprensive", "Co-pilot". Refers to "pre-reading.ipynb" and "a separate Introduction to Python Jupyter notebook", which are now notebooks 1 to 9. The file name says 2025 (kept, as required). |
| X2 | `2_data_types.ipynb` | Stray code fence at the end of the last cell. "the computers memory". `trading_dates` includes New Year's Day and a weekend. |
| X3 | `3_control_structures.ipynb` | "below the threshold" is printed when the price equals the threshold. |
| X4 | `7_file_handling.ipynb` | No kernel metadata, so VS Code asks the student to choose a kernel with no default. Same for the task sheet notebook. |
| X5 | `git_cheat_sheet.md` | A link whose text is the placeholder "text". The line "If you master the above..." is followed directly by `---`, so it renders as a heading. "(personal favourite JY)" is an internal note. The file ends with "Print this and keep it at your desk!" followed by "Extra:" and more content. Trailing whitespace line under "Why Use Git?". |
| X6 | `git_via_terminal/assets/` | `paralell changes.png` and `paralell readme change.png` are misspelled and contain spaces; `published branch.png` contains a space and is not referenced anywhere; `m2_change_to-readme.png` mixes separators. `Intro_to_git_screen_recording.mp4` (24 MB) is not linked from any file. If renamed, update `git_GitHub_visually.md` lines 49 and 59. If the companion app links to these, tell me before I rename. |
| X7 | `git_practice_exercises.md` | **Confirmed**: "Exercise 2: Working with Branches (o do)" and "Exercise 5: Forking and Contributing (to". Step numbers skip (Exercise 2 runs 1, 2, 3, 5, 6, 8; Exercise 3 has no step 6). Exercise 1 step 9 is headed "Commit the file" but is `git push`. Stray quotation mark in `## Risk Analysis Tools"`. "Switch back to main's codespace". A markdown snippet is fenced as `bash`. |
| X8 | `git_GitHub_visually.md` | "version controls system", "redme", "a illustrative", "an new", "the the", "Lets", "to the GitHub". Trailing blank lines. |
| X9 | `2_fpdf_mechanics.ipynb` | Four markdown cells (4, 10, 13, 16) have an unclosed code fence. |
| X10 | `finma_python_ER_task_sheet.ipynb` | "Commentary_funciton", "will the the", "happy with you commentary.py", "three letter stock symbol" (ASX codes are three letters, but the fpdf and API examples use `BHP.AX` and US tickers). |
| X11 | `exercise_equity_research_with_git/` | `my_magnificent_pdf.pdf` is a generated file committed to the repository; `API Diagram.jpg` and `Requests.jpg` are loose and referenced by nothing (the archive notebook embeds its own copies). Running the guides creates about fifteen PDFs in the folder. Ignoring them needs a `.gitignore` change, which is on the other branch; flagging it for that work. |
| X12 | `1_what_is_python.ipynb` | The sample REPL banner shows Python 3.9.1 from 2020. The `$` prompt is shown without saying it is not typed. |
| X13 | `9_api_brief.ipynb` | Variable named `bhp` after a comment about Microsoft (see E14); the diagram is embedded as an attachment, which is fine, but has no caption or alt text. |

---

## Suggested priority if you want a short list

1. **Unblock students**: E1, E2, E3, E4, P1, G23.
2. **Fix the git exercises**: E5, E6, E7, E8, P18, X7.
3. **Close the confirmed gaps**: G3, G4, G5, G6, S3, plus G1, G2, G8.
4. **Add practice**: P2 and P3 across notebooks 1 to 9.
5. **Equity research exercise**: S6, P21, E9, E10, E11.
6. Everything else.

## Decisions I need from you

1. **Which findings to act on.** IDs, groups, or "all".
2. **S5**: trim notebook 2 to scalars, or keep its structure and add cross-references? Trimming changes what the companion app shows for notebook 2.
3. **S6**: is the task sheet or `analyst_report.ipynb` the real brief? And should `archive_api.ipynb` be deleted, moved, or left?
4. **P2**: solutions inline (collapsed) or in a separate file?
5. **P4**: commit outputs for all notebooks, or none?
6. **X6**: rename the misspelled assets, or leave the names alone because of the app?
7. **P6**: your wording on Copilot use, if you want that paragraph added.
