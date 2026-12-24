# Content review: findings and resolution

Branch `content-review`, off `main`. Step 1 read everything; step 2 (23 December 2026) ran every notebook and the git exercises; step 3 (also 23 December 2026) acted on every finding. The findings are kept as written so the record of what was wrong survives; the status table directly below says what was done about each. See "How this was checked" for the step 2 method and "How the rewrite was checked" for step 3. A later section, "Companion app: second student walkthrough", records the findings from a reviewer who worked through the web app after the rewrite, and what was done about each.

## Status after the rewrite (23 December 2026)

Every finding below was acted on in the commits that follow `1fa7570` on `content-review`. The user's decisions were: S5 trim notebook 2 to scalars; S6 the task sheet is authoritative and `archive_api.ipynb` is deleted; P2 solutions inline in collapsed blocks; P4 commit outputs for all notebooks; X6 rename the assets and update the app; P6 no Copilot or other AI assistants in FM_intro. Each notebook was rebuilt, run end to end on a copy, and then executed in place from a fresh kernel so the stored outputs are real. The table says what was done; the original finding text above is kept as the record of what was wrong.

| ID | Status | What was done |
|---|---|---|
| E1 | Done | `sample_data/portfolio.csv` and `sample_data/portfolio_report.md` added (10 ASX holdings, column `ticker`). Notebook 7 writes only into `output/`, which is gitignored. Runs clean. |
| E2 | Done | `requirements.txt` lists ipykernel, pandas, numpy, scipy, matplotlib, seaborn, requests, scikit-learn, yfinance, fpdf2, lxml, ipywidgets. textblob dropped with `archive_api.ipynb`. |
| E3 | Done | `scipystats` removed; notebook 0 and README both say `pip install -r requirements.txt`. |
| E4 | Done | En dash replaced by `--upgrade`. |
| E5 | Done | Exercise 2 creates the branch with `git switch -c`, shows the no-upstream error and `git push -u`; browser-created branches covered in an aside. |
| E6 | Done | Author comments rather than approves; real approval moved to the pair exercise (Exercise 5). |
| E7 | Done | `git stash`, `git pull`, `git stash pop`, with when to use it. |
| E8 | Done | Real conflict block with `<<<<<<<`, `=======`, `>>>>>>>` and how to resolve or abort. |
| E9 | Done | `analyst_report.ipynb` renamed `EAR_generator_starter.ipynb`; no pip line, imports fpdf2 with `XPos`/`YPos`. |
| E10 | Done | `0_fpdf_example.ipynb` deleted; its content lives in `1_fpdf_quick_guide.ipynb` with relative `assets/` paths. |
| E11 | Done | Image path is `assets/stock_market.jpg`; the `os.path.exists` fallback is gone. |
| E12 | Done | `archive_api.ipynb` deleted (user decision). |
| E13 | Done | Notebook 5 states dictionaries keep insertion order. |
| E14 | Done | Comment, variable and heading all say BHP (`BHP.AX`). |
| E15 | Done | One folder example, `/workspaces/FM_intro/practice`, used consistently; `practice/` added to `.gitignore`. |
| E16 | Done | Rows added with `pd.Timestamp` labels and `pd.bdate_range`; a deliberate wrong-way cell shows the dtype change. |
| E17 | Done | macOS 12.3 note, `python3` throughout, `get-pip.py` instructions dropped. |
| E18 | Done | Dead links removed or replaced (GitHub Skills, current Codespaces and VS Code pages); Real Python and the two dead Microsoft Learn modules dropped; "Resources checked December 2026" stated. |
| E19 | Done | All five YouTube links removed. |
| E20 | Done | Exercise 3 ends with `git switch main`, `git pull`, `git branch -d`, `git fetch --prune`; Exercise 4 starts with `git switch main` and `git pull` and explains the non-fast-forward rejection. |
| G1 | Done | Notebook 2 sections 2.1 to 2.3: operator table, precedence, augmented assignment. |
| G2 | Done | Notebook 3 section 2: comparisons, `and`/`or`/`not`, `in`, float-equality caution. |
| G3 | Done | Notebook 3 section 3: `if`/`elif`/`else`. |
| G4 | Done | Notebook 3 section 4.3: `range()` with one, two and three arguments. |
| G5 | Done | Notebook 4 section 2 teaches indexing and slicing with a diagram; notebook 5 reuses it for lists. |
| G6 | Done | Notebook 6 section 2: return versus print, `None` from a printing function. |
| G7 | Done | Basic f-strings in notebook 2; format specs, widths and alignment in notebook 4 section 4. |
| G8 | Done | Notebook 3 opens with indentation and a deliberate `IndentationError`. |
| G9 | Done | Comments named in notebook 1 (hello.py) and notebook 2 section 1.3. |
| G10 | Done | Notebook 2 section 5: `type()`, `int()`, `float()`, `str()`, `ValueError`. |
| G11 | Done | Notebook 6 section 3 (short) and notebook 8 section 1 (full): `import`, `from ... import`, aliases, pip, `ModuleNotFoundError`. |
| G12 | Done | Dictionary iteration removed from notebook 3; `.items()` with tuple unpacking taught in notebook 5 after tuples. |
| G13 | Done | Notebook 7 section 2: mode table, `with`, why `"w"` starts from scratch. |
| G14 | Done | Notebook 7 section 1: working directory, relative and absolute paths, `os.listdir` diagnostic. |
| G15 | Done | `lambda` and generator expressions replaced with named functions and list comprehensions; `next()` and docstrings explained where used. |
| G16 | Done | `None` in notebook 6 section 9; `try`/`except`, `KeyError`, `RequestException`, `raise_for_status()` in notebook 9 section 3. |
| G17 | Done | `*args` and `**kwargs` shown with `total_cash_flows` and `print_trade`. |
| G18 | Done | Notebook 3 section 5: `while`, infinite loops and how to interrupt, `break`, `continue`. |
| G19 | Done | Notebook 5 section 5: list comprehensions with three finance examples. |
| G20 | Done | Notebook 1 section 5: deliberate errors, reading a traceback, table of common error types. |
| G21 | Done | Notebook 0 section 3.2: kernel state, run order, Restart and Run All. |
| G22 | Done | Notebook 1 section 3: terminal lesson (`pwd`, `ls`, `cd`, `mkdir`, paths, prompt, Tab, history, Ctrl+C). |
| G23 | Done | Notebook 0 section 2.2 (Code, Codespaces, Create codespace; fork optional), README Getting started, and a "Remote repositories" section in the cheat sheet with `git clone`. |
| G24 | Done | Notebook 6 section 11 writes and imports `finance_tools.py` (now in the repository); the task sheet points to it for `commentary.py`. |
| G25 | Done | Notebook 8: `plt.savefig("output/...")` before `plt.show()`. |
| G26 | Done | Notebook 8: `pd.read_csv("sample_data/portfolio.csv")` and `to_csv`, linked back to notebook 7. |
| G27 | Done | Exercise 5 is a pair exercise: collaborator, clone, branch, pull request, review and approve, roles swapped. |
| G28 | Done | Cheat sheet "Never commit secrets" section; notebook 9 section 4 reads a key from a gitignored `.env` with the standard library. |
| G29 | Done | Notebook 9 section 5.3 explains the two-level header and shows three fixes, including `multi_level_index=False`. |
| S1 | Done | Notebook 0 is now: what the course is, setup, working in a notebook, why these tools, AI policy, resources. |
| S2 | Done | One Codespaces path; local install is an optional collapsed section. |
| S3 | Done | Default-rate version has its own name and the "defaults come last" rule is explained; `bond_valuation` keeps one signature. |
| S4 | Done | Notebook 6 builds from a simple function to bond valuation, then Black-Scholes as a capstone. |
| S5 | Done (trim) | Notebook 2 is scalars only; notebook 5 is the full collections treatment; the companion app's modules 2 and 5 were realigned on branch `Claude-python-basics-app`. |
| S6 | Done | Task sheet is the brief; scaffold rewritten as `EAR_generator_starter.ipynb` to match it; `archive_api.ipynb`, the two loose images and the committed PDF removed; folder README added. |
| S7 | Done | Notebook 9 overview matches the content; sections numbered 1 to 5. |
| S8 | Done | `git_via_terminal/README.md` gives the order: visual guide, cheat sheet, practice exercises, team exercise. |
| S9 | Done | README, notebook 0, notebook 1 and the git README all say: do the git material after notebook 1 and before notebook 6; notebook 9 ends by pointing to the team exercise. |
| P1 | Done | README: who it is for, getting started, course map with times, where git fits, repository contents, AI policy, getting help, glossary. |
| P2 | Done (inline) | Notebooks 1 to 9 each have one to three "Predict the output" prompts and a "Your turn" section with five graded exercises and collapsed solutions; every solution was executed. |
| P3 | Done | Objectives at the top and a Recap and Next at the end of notebooks 1 to 9. |
| P4 | Done (all) | Every notebook was executed in place from a fresh kernel and its outputs committed. The `%pip` cell output in notebook 0 was cleared because it is environment noise. |
| P5 | Done | Why Python, GitHub and VS Code each cut to a paragraph and bullets; promotional copy removed. |
| P6 | Done | Notebook 0 section 5 and the README state the policy: no Copilot or other AI assistants in FM_intro; AI is used extensively later; participants do the hard yards now. Steps to disable Copilot included. |
| P7 | Done | Notebook 1 has runnable cells, the three ways to run Python, a terminal walk-through creating `hello.py`, and `4` versus `4.0`. |
| P8 | Done | Notebook 2 computes with values (position value, returns, lots, compounding), explains `=`, naming rules and `type()`. |
| P9 | Done | Membership tested against the split list; the GOOG/GOOGL substring pitfall shown explicitly. |
| P10 | Done | Distinct variable names per type; "Which one do I use?" comparison table. |
| P11 | Done | Descriptive names in calls; Black-Scholes letters only inside the function; scope section with deliberate `NameError`. |
| P12 | Done | Built-ins moved to notebook 2 section 6 with the round-half-to-even warning; notebook 6 points there. |
| P13 | Done | Notebook 7 reads before it writes, one action per cell, report figures computed from the CSV and dated with `date.today()`. |
| P14 | Done | Notebook 8 restructured into five sections; tables displayed without `print`; `set_index`, `loc`/`iloc`, `pct_change`, worked example. |
| P15 | Done | `ffill()` instead of zero; ddof note; `pd.bdate_range` dates; illustrative post-split prices; seeded covariance example. |
| P16 | Done | Formula named correctly, par check, zero-rate guard, Black-Scholes assumptions stated. |
| P17 | Done | Exchange-rate API first, status codes and a live 404, query parameters with Open-Meteo second, yfinance with a CSV fallback. |
| P18 | Done | Every step has exact commands, file contents and expected `git status` output; answers section at the end. |
| P19 | Done | Third-party repository exercise replaced by the pair exercise. |
| P20 | Done | Destructive commands grouped under a warning; `--force` removed from the commands; `git switch` shown with `git checkout` equivalents; staging-area diagram. |
| P21 | Done | Task sheet is a brief: goals, roles and branch names, repository tree, timing, four steps, definition of done, common problems. |
| P22 | Done | Guides use `text=`, `new_x`/`new_y`, Helvetica, `output/`; zero deprecation warnings under `-W error`. |
| P23 | Done | Glossary applied across every file (ticker; library/module/package; VS Code; Codespace; double quotes; `python3`; business-day dates; illustrative prices). |
| X1 | Done | All listed typos fixed; stale notebook references updated. |
| X2 | Done | Stray fence, "the computer's memory" and the weekend dates fixed (no dates remain in notebooks 1 to 3). |
| X3 | Done | Three branches, with the equal case demonstrated. |
| X4 | Done | Every notebook carries the Python 3 kernel metadata. |
| X5 | Done | Link text fixed, heading rendering fixed, personal note removed, Troubleshooting moved before the closing line. |
| X6 | Done | Four assets renamed with `git mv`; `published_branch.png` now used in the visual guide. The app did not reference the old names, so it needed no change for this item. |
| X7 | Done | Stray fragments removed, numbering continuous, step 9 reworded, fences corrected. |
| X8 | Done | Typos and trailing blank lines fixed; captions use real commit numbers; short explanations of origin/main, branch, pull request and Publish Branch added. |
| X9 | Done | No unclosed fences in any exercise notebook (checked programmatically). |
| X10 | Done | Typos fixed; ASX codes described correctly with the `.AX` suffix for Yahoo; GYG replaced by CSL. |
| X11 | Done | PDF and loose images removed; `output/` and `*.pdf` gitignored. |
| X12 | Done | Real Python 3.14.2 banner; `$` prompt explained. |
| X13 | Done | Variable naming fixed under E14; diagram has alt text and a caption. |

### Not done, or done differently

- **E18, Real Python links**: removed rather than replaced, because the site returns 403 to automated checks and the course no longer needs them.
- **X6, companion app**: no change was needed for the renames. The app was changed for S5 instead (modules 2 and 5), on its own branch `Claude-python-basics-app`, not on `content-review`.
- **Notebook 0 file name** keeps `2025` so existing links do not break.

### How the rewrite was checked

- Each agent ran its notebooks on copies with `jupyter nbconvert --execute --allow-errors` and executed every collapsed solution separately.
- The coordinator then executed every notebook in place from a fresh kernel with the same command to store outputs; the only error outputs are the deliberate, labelled ones (notebook 1 cells for `NameError` and `TypeError`, notebook 2 `ValueError`, notebook 3 `IndentationError`, notebook 5 tuple `TypeError`, notebook 6 `TypeError` and `NameError`).
- Every relative link in the git markdown files and every image path in the exercise notebooks was checked against the files on disk.
- The companion app's self-test passed (87 problems, 0 failures) and `lessons.json` was regenerated; the seven untouched modules are byte-identical.

---

## How this was checked

Step 1 (reading, and running what pandas and numpy alone allowed) was done first. Step 2, on 23 December 2026, installed every package the notebooks import and ran everything. Every finding below now rests on a run unless it says otherwise.

- Read every in-scope notebook and markdown file in full.
- **Ran every code cell** in notebooks 0 to 9 and in every notebook in `exercise_equity_research_with_git/` (the task sheet is markdown only), on copies in a temporary folder outside the repository, with `jupyter nbconvert --execute --allow-errors`. Result: notebooks 0, 2, 3, 4, 5, 6, 8, 9, the three fpdf guides and the scaffold run with no errors; notebook 7 fails in 10 of 11 cells (E1); `archive_api.ipynb` fails in 7 of 14 cells (E12). Live calls to exchangerate-api, Open-Meteo, Yahoo Finance (yfinance), Wikipedia and CoinDesk were made for real. Charts were checked with the notebook inline backend.
- **Environment**: the default Codespace image (Python 3.14.2) already provides pip, ipykernel, JupyterLab, nbconvert, numpy 2.5, pandas 3.1, requests and matplotlib-inline. It does **not** provide matplotlib, scipy, seaborn, scikit-learn, yfinance, fpdf2, lxml, ipywidgets or textblob; all of these were installed with pip for this check (matplotlib 3.11, scipy 1.18, seaborn 0.13, scikit-learn 1.10, yfinance 1.9, fpdf2 2.9, lxml 6.2, ipywidgets 8.1, textblob 0.20). So on a fresh Codespace, notebook 0 cell 12 (seaborn), cell 16 (scikit-learn), notebook 6 (scipy), notebook 8 part 3 (matplotlib) and all of the exercise folder fail at `import` until the student installs packages.
- **Two install lines were changed in the copies only**: `pip install scipystats` was removed from notebook 0 cell 39, and `fpdf` was removed from the install line in `analyst_report.ipynb` cell 0, so that neither a look-alike package nor the legacy `fpdf` was installed into the course environment. The `fpdf`-beside-`fpdf2` behaviour (E9) was tested separately in a throwaway virtual environment.
- Every external link in the last cell of notebook 0 was fetched with curl on 23 December 2026; YouTube links were resolved through YouTube's oEmbed endpoint to get the real title and channel.
- Git practice exercises 1 to 4 were worked through in a scratch repository (git 2.56) with a bare repository standing in for GitHub. Browser-only steps (making a branch in the browser, opening and merging a pull request, deleting the branch on GitHub) were simulated on that remote; GitHub's rule that an author cannot approve their own pull request was not tested live.
- Every relative image link in the three git markdown files was checked against the files on disk.

## Overall assessment

**Is the progression 0 to 9 coherent?** The topic order is sensible (setup, running Python, types, control flow, strings, collections, functions, files, libraries, APIs), but the difficulty curve is not. Notebooks 2 to 5 are very gentle and short. Notebook 6 jumps to Black-Scholes with `scipy`, notebook 7 uses `lambda`, generator expressions, docstrings and `next()`, and notebook 9 uses `try/except`, none of which are taught. Notebook 0 demonstrates pandas, numpy, seaborn and scikit-learn before the student has seen a variable.

**Are the finance examples accurate and motivating?** Mostly accurate, and the stock-price framing is consistent. The bond and Black-Scholes formulas are correct. The weaker points are small: filling missing prices with zero, calendar-day "trading dates" that fall on weekends and holidays, pre-split GOOGL and AMZN prices dated 2023, and an "annual-pay" bond formula described as "market standard". The examples in notebooks 2 to 5 are finance-flavoured (lists of prices) more than finance-motivated; few answer a question a finance student would actually ask.

**Could a student work through it alone?** Not at present. Four things stop them:

1. Nothing tells them how to get this repository into a Codespace (README is empty, and `git clone` is not in the cheat sheet).
2. Notebook 7 fails from the third cell because its data files are not in the repository, and on a fresh Codespace notebooks 0, 6 and 8 and the whole exercise folder fail at `import` until packages are installed (see E2, E3).
3. There is nothing to attempt in notebooks 1 to 9: no exercises, no predictions, no checks.
4. The git practice exercises have blank steps and one step that cannot work as written.

The course description says it teaches the terminal, but there is no terminal lesson. The only instruction is one line about `cd` in notebook 1.

---

## 1. Errors

Ordered by how badly they block a student.

| ID | File | Issue | Why it matters | Suggested fix |
|---|---|---|---|---|
| E1 | `7_file_handling.ipynb` | **Ran (confirmed again in step 2): 10 of 11 code cells fail** with `FileNotFoundError`. `sample_data/portfolio.csv`, `sample_data/portfolio_report.md` and the `output/` folder do not exist in the repository. The one cell that runs writes `example.txt` into the repository root, an untracked file the student will see in `git status`. | The whole notebook is unusable after the first cell. A beginner cannot tell a missing file from their own mistake. | Add `sample_data/portfolio.csv` (columns `symbol, company, sector, price, shares, value`, which is what the code expects) and `sample_data/portfolio_report.md`. Create `output/` in the notebook with `os.makedirs("output", exist_ok=True)`. |
| E2 | `requirements.txt` | **Confirmed.** Lists only `pandas`. The notebooks import numpy, scipy, matplotlib, seaborn, requests, scikit-learn, yfinance, fpdf2, lxml, and ipywidgets. | `pip install -r requirements.txt` leaves most notebooks broken. | List all of them. Also add `ipykernel` so notebooks run in a fresh environment. |
| E3 | `0_Prereading_2025.ipynb` cells 31 and 39 | **Confirmed.** Both the terminal command and the install cell use `scipystats`. The course imports `from scipy.stats import norm`, which needs `scipy`. **Checked on PyPI**: `scipystats` does exist, as a single release 0.0.1 from June 2024 with no dependencies and the summary "This library is not that useful. Perhaps someday it will become great." So the install line succeeds silently and provides nothing; `from scipy.stats import norm` still fails unless `scipy` is installed. (Not installed here; the line was removed from the copy that was run.) `scikit-learn` is used in cell 16 but is in neither install list. | Notebook 6 fails at the Black-Scholes cell on a fresh Codespace. Installing a look-alike package name that happens to exist is exactly the habit worth not teaching. | Replace with `scipy`, add `scikit-learn`, and point both places at `pip install -r requirements.txt`. |
| E4 | `0_Prereading_2025.ipynb` cell 36 | **Confirmed** (the file contains U+2013): `python3 -m pip install –-upgrade pip` has an en dash, not two hyphens. | Copy and paste fails with a confusing error. | Use `--upgrade`. |
| E5 | `git_practice_exercises.md` Exercise 2 | **Ran (simulated remote).** The branch is created in the browser, then step 2 says "verify you're on the new branch" with `git branch`. After creating the branch on the remote, `git branch` in the clone shows only `* main`; the new branch appears only after `git fetch`. Worse, nothing stops the student: steps 3 to 6 (`git add test.py`, `git commit`, `git push`) all **succeed on `main`**, so step 8 ("verify the file isn't there in main") fails because the file is there. If the student instead creates the branch locally with `git checkout -b`, step 6 `git push` fails with "The current branch has no upstream branch". | The first branching exercise either silently does the wrong thing or stops at the push. | Either `git fetch` then `git checkout <name>` (tracking is set up automatically), or `git checkout -b <name>` then `git push -u origin <name>`. Show the expected `git branch` output. |
| E6 | `git_practice_exercises.md` Exercise 3 | Tells the student to review their own pull request and click "Approve". GitHub does not let an author approve their own pull request (documented GitHub behaviour; *not tested live*, since the exercise was run against a local stand-in for GitHub). | The student is stuck on a button that is disabled. | Change to "Comment", or make it a pair activity. |
| E7 | `git_cheat_sheet.md`, "Forgot to Pull Before Making Changes" | Runs `git stash pop` without a `git stash` first. | The command fails with "No stash entries found", or `git pull` refuses to run before it. | Add `git stash` before `git pull`. |
| E8 | `git_cheat_sheet.md`, "Problem: Merge Conflicts" | The conflict markers have been lost; the block shows only "Your changes". | The student cannot recognise what a conflict looks like. | Restore the `<<<<<<<`, `=======`, `>>>>>>>` example. |
| E9 | `exercise_equity_research_with_git/analyst_report.ipynb` cell 0 | Installs `fpdf`. The guides install `fpdf2`. **Ran in a throwaway virtual environment**: after `pip install fpdf2` then `pip install fpdf`, `pip list` shows both (`fpdf 1.7.2`, `fpdf2 2.9.0`) but `import fpdf` now gives 1.7.2. The old calling style the guides use still works, but any fpdf2 feature fails, for example `cell(text=..., new_x=...)` raises `TypeError: unexpected keyword argument 'text'`. With that line removed, cell 1 of the scaffold imports everything (including `from fpdf import FPDF`) without error. | The scaffold quietly downgrades the PDF library. Anything written in current fpdf2 style, including the fix proposed in P22, breaks after this cell is run, and `pip` cannot tell you which one is live. | Install `fpdf2` only. |
| E10 | `exercise_equity_research_with_git/0_fpdf_example.ipynb` | Image path is hard-coded to `/workspaces/FM_intro/...`. **Ran**: it worked in this Codespace only because this repository happens to live at that path. | Fails for anyone whose repository has a different name or who works locally. A student's own repository will have a different name. | Use the relative path `assets/stock_market.jpg`. |
| E11 | `exercise_equity_research_with_git/1_fpdf_quick_guide.ipynb` cell 13 | **Ran**: looks for `stock_market.jpg` in the notebook folder; the file is in `assets/`, so `os.path.exists` is `False`. | The image demo silently takes the "image file not found" branch and writes that text into `images.pdf`; no error is shown. | Use `assets/stock_market.jpg`. |
| E12 | `exercise_equity_research_with_git/archive_api.ipynb` | **Ran.** Of the 14 non-exercise code cells, 7 fail. (a) The CoinDesk call: `api.coindesk.com` no longer has a DNS record, so cell 3 raises `ConnectionError` and cells 5 and 6 fail with `NameError`. (b) Cell 16: `msft['Close']` is a DataFrame because of yfinance's two-level columns (G29), so `f"{start_price:.2f}"` raises `TypeError: unsupported format string passed to Series.__format__`, after a `Pandas4Warning` about setting a column on a MultiIndex frame. (c) Cells 23 and 27: `pd.read_html` on Wikipedia returns `HTTP Error 403: Forbidden` (Wikipedia rejects the default Python user agent), and cell 25 then fails with `NameError`. The Open-Meteo, yfinance download, `Ticker.info`, NewsAPI (prints the expected "API key is invalid" message with the placeholder key) and TextBlob cells all work. The first attempt to run this notebook also hung for the full 600-second cell timeout before being retried, which is itself a sign of how dependent it is on outside services. | An in-folder notebook whose first example fails, and whose later examples fail in ways that look like student mistakes. | See S6: move it out of the exercise folder or remove it. If kept: drop the CoinDesk section, fetch Wikipedia with `requests` and a `User-Agent` header before `read_html`, and flatten the yfinance columns. |
| E13 | `5_working_with_lists_tuples_dicts_sets.ipynb` cell 5 | States "Dictionaries are unordered". Since Python 3.7 they keep insertion order. | A factual error that students will repeat. | "Dictionaries map keys to values and keep the order in which items were added." |
| E14 | `9_api_brief.ipynb` cell 9 | **Ran.** Comment says "Download historical data for Microsoft"; the code downloads `BHP.AX` and the printed heading says "BHP Stock Data". | Small, but a beginner trusts comments. | Fix the comment. |
| E15 | `1_what_is_python.ipynb` cell 2 | Text says the `Mod_3` sub folder; the command is `cd FINMA/Mod_1`. | The one terminal example in the course contradicts itself. | Make them match. |
| E16 | `8_using_libraries.ipynb` cell 15 | **Ran.** The new row's date is a string, so after `concat` the `Date` column silently changes from datetime to `object` (visible in the output: five rows print as `2023-01-01 00:00:00`, the new one as `2023-01-06`). | Teaches a pattern that breaks date handling later. | Use `pd.Timestamp('2023-01-06')`. |
| E17 | `0_Prereading_2025.ipynb` cells 34 and 36 | Says Macs come with Python pre-installed and to run `python --version`. macOS has not shipped Python since version 12.3, and the command is `python3`. | Mac students get "command not found" at the first step. | Update, and use `python3` throughout. |
| E18 | `0_Prereading_2025.ipynb` cell 44 | **All 18 links fetched on 23 December 2026.** Dead or broken: `lab.github.com/githubtraining/introduction-to-github` (the domain no longer resolves; GitHub Learning Lab was replaced by GitHub Skills); `docs.github.com/en/get-started/getting-started-with-git/visual-studio-code` (404); `docs.microsoft.com/en-us/learn/modules/use-jupyter-notebooks-in-vscode/` (redirects to learn.microsoft.com, then 404); `docs.microsoft.com/en-us/learn/modules/python-install-vscode/` (the module is gone; it redirects to the generic "Browse all training" catalogue). Working but at old addresses: `code.visualstudio.com/docs/editor/versioncontrol` (now `/docs/sourcecontrol/overview`) and `docs.microsoft.com/.../introduction-to-github/` (now `learn.microsoft.com/en-us/training/modules/introduction-to-github/`). Not verifiable from a Codespace: the two Real Python pages return 403 to non-browser clients. Working: vscodeedu.com, the two `code.visualstudio.com` Python and Jupyter guides, both Marketplace pages. For the YouTube links see E19. | Four dead links and two stale ones in the pre-reading undermine confidence. | Remove the Learning Lab entry or point it at GitHub Skills (`skills.github.com`). Replace the dead Microsoft Learn and GitHub Docs links with current equivalents. Update the two redirected addresses. |
| E19 | `0_Prereading_2025.ipynb` cell 44, YouTube links | **Checked through YouTube oEmbed.** All five video IDs exist, but three of the five are not the videos described: the "Tech With Tim: Jupyter Notebooks in VS Code" link (`9Q6sLbz37gk`) is Jeremy Howard's talk "I Like Notebooks"; the "Microsoft Visual Studio Code: Getting Started with Jupyter Notebooks in VS Code" link (`1-dUkyn_fZA`) is an Enthought recording "Emacs + org-mode + python in reproducible research; SciPy 2013 Presentation"; the "Microsoft Visual Studio Code: Getting Started with Git in VS Code" link (`BCQHnlnPusY`) is The Coding Train's "1.1: Introduction - Git and GitHub for Poets". The first link (`06I63_p-2A4`), labelled Tech With Tim, is Corey Schafer's "Visual Studio Code (Mac) - Setting up a Python Development Environment". Only the Traversy Media link matches its label. | A beginner who clicks "Getting Started with Jupyter Notebooks in VS Code" lands on a 2013 Emacs talk. | Replace all four with the videos intended, or drop the YouTube section and keep the official written guides. |
| E20 | `git_practice_exercises.md` Exercises 3 and 4 | **Ran.** After the pull request is merged and the branch deleted on GitHub, the exercises never say to run `git checkout main` and `git pull`. Observed: Exercise 3 step 7 `git branch -d <branch>` fails while the branch is checked out ("cannot delete branch ... used by worktree"); after `git checkout main` it deletes but prints "merged to refs/remotes/origin/<branch>, but not yet merged to HEAD" because local `main` is behind; `git branch -a` keeps showing `remotes/origin/<branch>` until `git fetch --prune`. If the student then does Exercise 4 on the stale `main`, every step works until the last `git push origin main`, which is **rejected** ("non-fast-forward ... use 'git pull' before pushing again"). | The student's first merge conflict exercise ends in a rejected push they have not been taught to read. | Add "`git checkout main` and `git pull`" as the last step of Exercise 3 and the first step of Exercise 4, and show the expected output. |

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
| G29 | **yfinance output shape.** `yf.download` returns two-level column headers (`Price` over `Ticker`); **confirmed by running** notebook 9 with yfinance 1.9. | Students following notebook 8's `df['Close']` pattern get a DataFrame, not a Series, and are confused. | One explanatory cell in notebook 9. |

---

## 3. Sequencing

| ID | File | Issue | Why it matters | Suggested fix |
|---|---|---|---|---|
| S1 | `0_Prereading_2025.ipynb` | Order is: why Python (with pandas, numpy, seaborn and scikit-learn code), why GitHub, why VSCode, then setup. The code cells cannot run until the setup further down is done. | A student who presses "Run" on the first code cell gets an import error before installing anything. | Move setup first, or label the early cells "read only for now; you will run these after setup". |
| S2 | `0_Prereading_2025.ipynb` | Setup is described twice: once for Codespaces, once for local, with Jupyter extension installation and package installation repeated in each. "Installing Python Itself" with `sudo apt` is rarely needed in Codespaces. | A beginner cannot tell which path is theirs. | One clearly marked recommended path (Codespaces), with local install collapsed under an "Optional" heading. |
| S3 | `6_working_with_functions.ipynb` | **Confirmed.** `bond_valuation(C, r, n, F)` in section 2 is redefined as `bond_valuation(C, n, F, r=0.05)` in section 4 and again in section 8. The change of parameter order is not mentioned. Nothing explains *why* `r` had to move (parameters with defaults must come last). | A student who re-runs the section 2 cell after section 4 gets a wrong number with no error: **ran**: `bond_valuation(50, 0.05, 10, 1000)` under the new definition treats 0.05 as years and 1000 as the rate, and returns 7.09 instead of 1000.0, with no error. This is a silent, plausible-looking mistake. | Give the default-value version a new name (for example `bond_valuation_default_rate`), or keep the name and add a clear callout explaining the rule and the reorder. |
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
| P14 | `8_using_libraries.ipynb` | 52 cells covering pandas, numpy and matplotlib with one-line explanations. `print(df.info())` prints a stray `None` (**ran**, confirmed). No `read_csv`, no `set_index`, no `loc` versus `iloc` explanation, no `pct_change` (which notebook 0 uses as its headline example). Tables are shown with `print(df)` instead of the notebook's rich display. | This is the notebook most relevant to the rest of the course and the most compressed. | Add an opening section on importing (G11), add G25 and G26, fix `info()`, and add a short worked example: load prices, compute returns, plot them. Consider splitting into three notebooks later; that would need new file names, so I have not proposed it here. |
| P15 | `8_using_libraries.ipynb`, finance accuracy | (a) `fillna(0)` on a price series. (b) `np.std` and `np.var` default to the population formula while pandas `.std()` uses the sample formula; not mentioned. (c) Dates use calendar days, so "prices" fall on a Sunday and a public holiday. (d) GOOGL at 2,800 and AMZN at 3,400 with 2023 dates are pre-split prices. (e) The covariance example uses three observations. | (a) and (b) are habits that produce wrong risk numbers. | Forward-fill instead of zero; add a note on `ddof=1`; use business-day frequency; refresh the prices or label them illustrative. |
| P16 | `6_working_with_functions.ipynb`, finance accuracy | "Market standard bond formula" is the annual-coupon textbook formula. The example prices at exactly 1,000 because coupon rate equals yield, which is a useful check that is not pointed out. The formula divides by zero when `r = 0`. Black-Scholes assumptions (European, no dividends, annualised volatility) are not stated. | Small, but these are the details a finance lecturer will be asked about. | Rename to "annual-coupon bond pricing formula", add the par check as a "does this make sense?" prompt, state the assumptions. |
| P17 | `9_api_brief.ipynb` | The first example is weather, justified only as "no API key needed". The exchange-rate API in notebook 0 is a finance example that also needs no key. No explanation of status codes, query parameters, or how to explore a JSON response. No fallback when Yahoo rate-limits. The install advice uses `--break-system-packages`. | Lost chance for a finance example; yfinance failures are common in class; that flag is poor advice for beginners. | Lead with the exchange-rate API, add a "reading a JSON response" walk-through, drop the flag, and ship a small CSV of BHP prices as a fallback. |
| P18 | `git_practice_exercises.md` | Exercises 2 and 3 have blank steps (no file contents, no pull request title, "Make sure you're on the branch:" with no command). "Questions to answer" ask about things not covered ("untracked file" when the file is modified, not untracked; "fast-forward merge"; "what happens to your files when you switch branches" before any switch). Branch names change mid-exercise (`{branch}` and `update-readme`). No expected output is shown anywhere. After merging on GitHub, there is no step to `git checkout main` and `git pull`, which Exercise 4 depends on (now confirmed by running, see E20). **Ran**: Exercise 1 works as written; its `git status` output says `modified: README.md`, so the "untracked file" question has no answer in what the student saw. Exercise 4 works as written once the student supplies the two missing commands (`git checkout -b update-readme` for step 1 and `git checkout main` for step 4), and the conflict markers match step 9, provided the branch was named `update-readme` in step 1. The prerequisite says "Git installed" although the exercises use Codespaces. | A student alone cannot tell if they have succeeded. | Fill in every step, show expected `git status` output at key points, add an answers section, fix the names, add the pull step. |
| P19 | `git_practice_exercises.md` Exercise 5 | Asks every student to open a pull request on a public third-party repository (`firstcontributions/first-contributions`) and "wait for it to be merged". | Depends on outside maintainers and gives no skill the pair exercise in G27 would not. | Replace with fork-and-pull-request against a course repository or a classmate's repository. |
| P20 | `git_cheat_sheet.md` | "(important)" appears inside code blocks, including on `git reset --hard HEAD~1`, which is the most destructive command on the page. `git push --force` is offered to beginners. The "Start new project" scenario does not start a project. `git checkout` is used throughout with no mention of `git switch`. The staging-area diagram is one line of commands. | Marking a destructive command "important" invites its use. | Mark destructive commands with a warning instead, remove or caveat `--force`, rename the scenario, mention `git switch`, and add a small diagram of working directory, staging area, local repository and remote. |
| P21 | `finma_python_ER_task_sheet.ipynb` | One markdown cell. No learning goals, no definition of done, no expected repository layout, no timing. The leader has nothing to do while waiting. The second member is told to create a branch in the browser, with no step for getting it into their Codespace (the same problem as E5). Requires skills from G24, G25 and G27. | The capstone of the git material is the least scaffolded item in the repository. | Restructure as numbered steps per role with the exact git commands, an expected file tree, a checklist, and parallel work for the leader (the fpdf skeleton). |
| P22 | fpdf guides (`0_`, `1_`, `2_`) | **Ran with fpdf2 2.9.0.** All three run to completion with no errors but emit 112 `DeprecationWarning`s between them (18, 71 and 23). Only two messages occur: "The parameter `ln` is deprecated since v2.5.2. Instead of ln=1 use new_x=XPos.LMARGIN, new_y=YPos.NEXT" (and the `ln=0` variant, `new_x=XPos.RIGHT, new_y=YPos.TOP`), and "Substituting font arial by core font helvetica - This is deprecated since v2.7.8, and will soon be removed". `0_fpdf_example` and section 3 of `1_fpdf_quick_guide` are near-duplicates. | Students copy the pattern and get warnings they cannot interpret. When fpdf2 removes the Arial substitution, every guide will raise an error instead. | Replace `'Arial'` with `'Helvetica'`; replace `ln=1` with `new_x=XPos.LMARGIN, new_y=YPos.NEXT` and `ln=0` with `new_x=XPos.RIGHT, new_y=YPos.TOP`, adding `from fpdf.enums import XPos, YPos`; merge the duplicate. Those two substitutions remove every warning observed. |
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
| X11 | `exercise_equity_research_with_git/` | `my_magnificent_pdf.pdf` is a generated file committed to the repository; `API Diagram.jpg` and `Requests.jpg` are loose and referenced by nothing (the archive notebook embeds its own copies). **Ran**: running the three guides creates exactly fifteen PDFs in the folder (`cell_cursor_movement`, `cursor_movement`, `formatted_text`, `formatting_example`, `hello_world`, `images`, `line_spacing_example`, `multi_cell_example`, `page_breaks`, `sales_report`, `tables`, `text_method_example`, `text_methods`, `write_method_example` and a regenerated `my_magnificent_pdf`), and running notebook 7 creates `example.txt` in the repository root. Ignoring them needs a `.gitignore` change, which is on the other branch; flagging it for that work. |
| X12 | `1_what_is_python.ipynb` | The sample REPL banner shows Python 3.9.1 from 2020. The `$` prompt is shown without saying it is not typed. |
| X13 | `9_api_brief.ipynb` | Variable named `bhp` after a comment about Microsoft (see E14); the diagram is embedded as an attachment, which is fine, but has no caption or alt text. |

---

## Suggested priority if you want a short list

1. **Unblock students**: E1, E2, E3, E4, E18, E19, P1, G23.
2. **Fix the git exercises**: E5, E6, E7, E8, E20, P18, X7.
3. **Close the confirmed gaps**: G3, G4, G5, G6, S3, plus G1, G2, G8.
4. **Add practice**: P2 and P3 across notebooks 1 to 9.
5. **Equity research exercise**: S6, P21, E9, E10, E11.
6. Everything else.

## Decisions received

1. Act on all findings.
2. S5: trim notebook 2 to scalars (notebook 5 is the full treatment; the companion app's modules 2 and 5 were realigned to match).
3. S6: the task sheet is authoritative; `archive_api.ipynb` deleted.
4. P2: solutions inline, in collapsed blocks.
5. P4: commit outputs for all notebooks.
6. X6: rename the assets and update the app as required (no app change was required).
7. P6: no Copilot or other AI assistants in FM_intro. AI is used extensively later in the course, but participants need to do the hard yards on the basics first so they have a strong foundation.

---

## Companion app: second student walkthrough (23 December 2026)

After the rewrite, a Claude Code reviewer worked through the published app (`https://howesrichard.github.io/FM_intro/python_basics_app/?unlock`) as a student would, in a headless Chromium driven by Playwright, solving all 129 problems in about two hours and reporting 21 findings. It was the second such walkthrough; the first was acted on in `e082d9a`. Every finding below was acted on in `30293d2`, merged to `main` as `ed7ac7e` and published the same day. The findings are abridged from the reviewer's report; the status column says what was done.

The reviewer's overall impression: pleasant to learn from, with the terminal and git tracks flowing best. The Python track dragged where a problem needed a technique the lessons had not yet shown (F3), and where the yellow "What this means" box gave advice that did not match the mistake (F5, F9). The reviewer also listed what worked well: the Expected/Yours comparisons, "X should be ..., but it is ..." with real values, the second set of given values, the targeted messages added after the first walkthrough, checks on method as well as result, the code editor's indentation handling, the terminal's coaching, the Files panel and repository picture, and the progress page.

| ID | Where | Finding (abridged) | Status | What was done |
|---|---|---|---|---|
| F1 | Module 2, Whole shares only | `round(budget / price)` was accepted where only `int()` is right; all three given sets happened to agree. | Done | A fourth set of given values (budget 1000, price 150.0) where the two differ, and a `wrong=` entry with `round()` so the self-test guards it. |
| F2 | Module 3, Year by year | Printing `balance * (1 + rate)` without updating `balance` gave "The line 1050.0 isn't the balance I expected", which named a correct line. | Done | The message names the first wrong line and the value it should hold ("Line 2 of your output is `1050.0`, but the balance at the end of year 2 should be `1102.5`") and asks whether the balance is updated inside the loop. |
| F3 | Modules 3 and 4 | Three problems needed `prices[symbol]`, `prices[i - 1]` or `parts[0]` before indexing had been taught; lists and dictionaries were used in module 3 with no explanation. | Done | Short passages added: what the square brackets make and how to read one item out (For loops); what a dictionary is and how to look up a value by key, including in a second dictionary (Looping over a dictionary); a worked `prices[i] - prices[i - 1]` example (Counting with range); `parts[0]` after `split` (Splitting strings). Module 5 remains the full treatment. |
| F4 | Module 2, What type is it? | Comparing with the type itself, `kind == str`, was never shown; `== "str"` and `== "<class 'str'>"` both failed with no pointer. | Done | `type(value) == str` added to the lesson, with the note that `str` has no quotes. |
| F5 | Modules 0 and 1 | The "needs quotes" hint fired for `print(1000 x 1.05^10)`, for `print(log(...))` after `import math`, and for `print(value)` used before `value` was assigned. | Done | The quotes hint now fires only for word-like content. New hints: `x` is not multiplication; a name that lives inside an imported library is reached with a dot; a name assigned on a later line, quoting the line number; and a typo of an existing name ("there is no `share_prise`, but there is a `share_price`"). |
| F6 | Module 8, Clone and Publish | Typing `git remote add origin <url>` literally was accepted silently and left a broken remote; `git clone <url>` failed with `'<url'`. | Done | Root cause: the shell's parser took the `>` as output redirection. A literal `<placeholder>` is now kept whole and answered with "`<url>` is a placeholder: it stands for the real url, which goes in its place without the angle brackets." Redirection still works. |
| F7 | Module 2, Use and update variables | Retyping the given lines failed on the second set of values with a message about typed-in numbers. | Done | When a check fails and the code sets a given name to a literal, the feedback names it: "Your code sets `cash`, `shares`, `price` to a value of its own ... delete that line and use the name as it is." `cash = cash - cost` is not flagged. |
| F8 | Module 6, Black-Scholes | Assigning the two returned values to `call_price` alone leaked "TypeError: float() argument must be ... not 'tuple'" through the check. | Done | The check now says `call_price` holds both values as a tuple and shows the unpacking line. The lesson explains `from ... import` and that `norm.cdf` gives a numpy number printed as `np.float64(...)`. |
| F9 | Python track | Many "What this means" boxes were too general: `math.ln`, `.remove` on a dict, `.union` on a list, `None` after `x = x.append()`, `int("123.45")`, bad format codes, `:.2f` on text, an unknown keyword argument, text mixed with numbers, and an `OverflowError` with no box at all. | Done | Targeted hints added for every case listed, plus wrong argument counts, `not callable` and `not subscriptable`. The `x = x.append()` trap, previously explained only on a failed check, is now explained on the resulting error too. `OverflowError` has a generic entry pointing at argument order. |
| F10 | Any Python problem | After the hints ran out nothing said that a solution would appear after three failed checks. | Done | A note under the hints: "A worked solution appears after 3 checked attempts (N so far)." |
| F11 | Module 2, Whole dollars | "Try it with the different given values" with no way to change them; adding `amount = 1251.5` failed. | Done | The prompt now says which values Check tests and suggests `print(round(1251.5))` with Run. The F7 change also explains the student's own `amount = ...` line. |
| F12 | Module 3, While loops | An endless loop ended with only "Stopped after 8 seconds." | Done differently | The app already showed a "What this means" box about loops that never end; the headless driver evidently read only the output pane. The output line now carries the explanation itself. |
| F13 | Module 1, example.py | One extra space was invisible in Expected/Yours. | Done | When the lines differ only in spacing, the message says so, names the line, and reminds that `print` already puts one space between comma-separated items. |
| F14 | Module 5, A safe lookup | `price = "None"` got a vaguer message than other problems. | Done | The check names the quoted text and says `None` is written without quotes; otherwise it shows "should be X, but it is Y". |
| F15 | Module 0, Two lines | `print("150.75")` passed although the lesson says numbers go without quotes. | Done | The check requires the number as a numeric literal, with a `wrong=` entry. |
| F16 | Module 8, Ignoring files | Committing `.env` by mistake was reported only as "Git isn't ignoring .env yet"; the Reset warning existed but came later in the list. | Done | The `not_committed` checks run first, and their message says the key is now in the history and to Reset. The lesson-authoring README notes that the first failing check is the one reported. |
| F17 | Module 3, How long will the money last? | The text did not say whether to test the balance before or after interest; both orders passed. | Done | A worked first year in the prompt, and a fourth set of given values (savings 95, rate 0.1, withdrawal 100) that only the stated order passes. The existing sets were kept. |
| F18 | Every module's first page | "This module follows the notebook X" was not a link and "notebook" was unexplained; module 7 named notebook 1, which read as a slip; the terminal intro used four tool names in two sentences. | Done | The notebook name links to its page in the course repository, with "you don't need it to work through the module"; module 0 explains what a notebook is; module 7 says "the terminal section of notebook 1" via a new `source_note` field; the Codespaces sentence is softened. |
| F19 | Module 7 todo; module 8 history | "Not yet. Not yet." from custom messages that repeated the app's prefix; a `watchlist.txt` in the wrong folder got no specific message. | Done | Prefix removed from both messages (and the README warns about it); a `missing` check catches `watchlist.txt` in the `finma` folder and says to move it with `mv`. |
| F20 | Various lesson text | Prompt shown as `~/finma $` (real one `student ~/finma $`); "beside the terminal"; "Check" for a button labelled "Check answer"; "ticker" and "present value" unexplained; `'ort' strategy` unexplained; `from scipy.stats import norm` a new form with no comment; the real `git log` pager and `q` not mentioned. | Done | Each item fixed in the lesson text: prompt, "below", "Check answer" (including the solution preamble in the app), glosses for ticker and present value, one sentence on `ort` in the merging lesson, a comment on the import form, and a pager bullet in "Getting unstuck". The shell's `ort` line is kept because real git prints it. |
| F21 | My progress, Copy | Copy did nothing visible when the clipboard was refused; one console error. | Done | A refused or absent clipboard changes the button to "Couldn't copy: select the code and copy it yourself"; no uncaught error. |

### Not done, or done differently

- **F12**: no missing feature was found; the explanation was moved into the output line as well so it cannot be missed.
- **F17**: the discriminating given values were added rather than replacing the existing ones.
- **F20, `ort`**: explained in the lesson rather than removed from the shell's output, which matches real git.
- **F9**: the hints added are for the specific mistakes the reviewer made plus a handful of near neighbours; the generic fallbacks remain for everything else.

### How this was checked

- `python tools/build.py`, then `python tools/selftest.py` (87 Python problems, 0 failures) and `node tools/selftest_workspace.js` (42 terminal and git problems, 0 failures). The new `wrong=` entries and given-value sets are exercised by these tests, so F1, F15 and F17 cannot regress silently.
- Each of the reviewer's exact inputs for F1, F2, F5, F7 to F9, F11, F13 to F15 and F17 was fed through `harness.check` or `harness.run` and the resulting message checked for the intended text (a scratch script, not committed).
- The shell paths for F6, F16 and F19 were exercised with `GitShell.buildWorkspace` under Node: the literal `<url>` in Publish and Clone, `echo hi > a.txt` still redirecting, `echo <3 you` left alone, `watchlist.txt` in the wrong folder and then moved, and `.env` committed with a wrong `.gitignore`.
- `node --check` on `app.js` and `gitshell.js`. The browser-only changes (F10, F12, F18, F21) were reviewed in the diff, not driven in a browser.
- The GitHub Pages build for `ed7ac7e` completed about 70 seconds after the push, and the served `lessons.json` and `harness.py` were confirmed to contain the new text.

---

## Day 1 rebuilt as a taught day (24 December 2026)

FM_intro became Day 1 of the six-day taught course. The pre-work app now stands alone and is
assumed; the notebooks were regrouped into five class notebooks with the Part A and Part B shape
of Days 2 to 6. The run sheet was agreed with the owner before any file was changed and is
recorded in `course_review/run_sheets/Day1_run_sheet.md`. The work was done on the branch
`day1-taught-day`.

### What changed

**The pre-work app (`python_basics_app/`)**

| Change | Detail |
|---|---|
| Stands alone | The line "This module goes with [notebook] in the course repository" on each module's first page is replaced by "Day 1 builds on this: ..." with one sentence per module. The links to the repository are gone, and so are the mentions of "Notebook 1", "Notebook 6", "the pre-reading" and VS Code in modules 0, 1, 6 and 7. The terminal and Git modules say that they need no account and touch no real repository. This reverses F18 above, which had made the notebook name a link. |
| How to finish | Module 0's first page says what finishing means. When all nine modules are done, the My progress page asks the student to email their name and code to the address set as `SEND_TO` in `js/app.js`, with a ready-made email link, and to create a GitHub account before Day 1. |
| Strike is `K` | The Black-Scholes problem and its text used `X`; they now use `K`, as every later day does. The check calls the function by position, so an answer written with `X` still passes. |
| Assumptions | The Black-Scholes text now states the assumptions (European, no dividends, constant annualised volatility and rate, continuous compounding). |
| `.get(key, default)` | Later days attribute `.get(key, 0)` to the pre-work, and the app taught missing keys only with `in`. The dictionaries concept now explains `.get()` and has one new problem, `collections.dicts.get`. |
| Tools | `tools/build.py` writes a `day1` field in place of `source`, `source_note` and `source_url`. `tools/verify_code.py` has a `--file` mode for a class list. Both READMEs are updated. |

No module was added, removed or reordered and no existing problem id changed, so saved progress
and completion codes already issued remain valid. One consequence: a student who had finished
module 5 before this change will find it open again until they solve the new problem.

**The notebooks**

| Before | After |
|---|---|
| `0_Prereading_2025.ipynb` | `reference/0_why_these_tools.ipynb`, cut down to why the tools are used and the resources. Setup is in the README; the kernel section is in class notebook 1; the AI policy is in the README and class notebook 1. |
| `1_what_is_python.ipynb` to `5_working_with_lists_tuples_dicts_sets.ipynb` | `reference/`, same names, with a banner saying they are the written version of the app and are not taught. Their cross-references now say "reference notebook N". Cells that fail on purpose are tagged `raises-exception`. |
| (new) | `1_notebooks_and_prework_check.ipynb`: five pre-work problems, the kernel, three ways to run Python, reading a traceback. |
| `6_working_with_functions.ipynb` | `2_functions_and_modules.ipynb`. Part A: scope, docstrings, the bond check, Black-Scholes, the module. Part B: old sections 1 to 8. |
| `7_file_handling.ipynb` | `3_files.ipynb`. Part A: paths, `with open`, modes, `strftime`. Part B: the `csv` library and the report. |
| `8_using_libraries.ipynb` | `4_pandas_numpy_matplotlib.ipynb`. Part B takes `info()` and `describe()`, the wrong row label, `merge`, two-dimensional arrays, `.plot()` and the section on libraries and pip. |
| `9_api_brief.ipynb` | `5_apis.ipynb`. Part B takes company information and four exercises. |

Moving a cell to Part B was a move and not a rewrite. The cells that are new or rewritten are
listed in section 6 of the run sheet record. In short: the sentence on the two Black-Scholes
assumptions left unstated (cross-check O16); `read_csv` with `index_col` and `parse_dates`,
`corr()` and `strftime` brought into Part A because later days attribute them to Day 1; the axis
label "Rebased price (first day = 100)" (A17); and the query-parameters request in notebook 5
put inside a `try` after it timed out in a test run.

**The team exercise (`git_via_terminal/exercise_equity_research_with_git/`)**

- The task sheet is rewritten for 70 minutes: set up 12, parallel work 30, review and merge 12,
  assemble 16. The target in class is one report, for BHP.
- The starter's `build_report(ticker, commentary_text, chart_path)` now works as supplied, with
  the same name and parameters. The layout work that the `TODO` cells asked for is an after-class
  list at the end of the starter.
- `assets/commentary.txt` is replaced by original text, dated 24 December 2026 and marked as
  illustrative with invented figures. The earlier text read like an extract from a broker's note
  and its source was not recorded.
- `assets/stock_market.jpg` is removed and replaced by `assets/sample_chart.png`, a chart of
  BHP's closing price drawn from `sample_data/bhp_prices.csv` by `tools/make_sample_chart.py`.
  The JPEG looked like stock photography, had no metadata, and its source and licence were not
  recorded. It remains in the repository's history (commit `747b310`).
- The two fpdf2 guides keep their names and paths, which Day 2 links to.

**Repository**

- `README.md` rewritten for a participant, in the section order of the other five days, with the
  pre-work and its address first.
- `.devcontainer/devcontainer.json` added (Python 3.13, the two extensions, `pip install -r
  requirements.txt`), as in the other five repositories.
- `requirements.txt`: the core block of the other five, then `requests` and `fpdf2`, then
  `seaborn` and `scikit-learn`, which only `reference/0_why_these_tools.ipynb` uses. `lxml` and
  `ipywidgets` are dropped: nothing imports them.
- `.gitignore`: the other days' entries added (`*_lab[0-9]*.ipynb`, `.pytest_cache/`,
  `.DS_Store`), keeping `!python_basics_app/index.html`, which the published app needs.
- `tools/check_in_class_path.py` (adapted from Day 3) and `tools/make_sample_chart.py` added.
- `finance_tools.py`: the first line of the module docstring only. Both functions are unchanged.

### What later days rely on

Checked against `course_review/verification/FINAL_course_verify.md` section 4.3; the table is in
section 7 of the run sheet record. The four other day repositories and FM_yield_curve were
cloned and searched for pointers to FM_intro: they link to the app's address, to
`git_via_terminal/git_cheat_sheet.md` and to the team exercise folder, all of which are
unchanged, and none of them names a Day 1 notebook by number or file.

Two differences for the owner to weigh, neither changed here: Day 2 notebook 6 says the team
"wrote" `build_report`, and it is now supplied; the put from put-call parity is an after-class
exercise.

### How this was checked

Run on 24 December 2026 in a Codespace (Python 3.14.2, pandas 3.1.2, numpy 2.5.5, scipy 1.18.1,
matplotlib 3.11.2, yfinance 1.9.0, fpdf2 2.9.0), and again where stated under Python 3.13.18 in
a separate environment with the same library versions.

- **Every notebook from a fresh kernel.** `python3 tools/check_in_class_path.py` runs each of the
  five class notebooks whole and again cut off at its Part B heading, and the six reference
  notebooks and the four team exercise notebooks whole, each in a temporary copy of the
  repository: 21 runs, all passed, on Python 3.14 and on Python 3.13. The saved outputs in the
  notebooks come from a run in the repository itself (`--save`).
- **The numbers.** The saved output of notebook 2 shows 926.40, 13.35 and 0.728.
- **The pre-work check.** Each of the five solutions in notebook 1 was run and its output
  compared with the output the problem states: five matches.
- **The module exercises.** The solution to notebook 2 exercises 1 and 2 was carried out in a
  scratch folder: 16,288.95, then the `AttributeError`, then 2.49 and 2.4943 after
  `importlib.reload`.
- **The fall-back.** `load_bhp_prices` from notebook 5 was run with the download replaced by one
  that raises and by one that returns an empty table; both loaded the saved file (253 rows).
  In the full runs the download from Yahoo Finance succeeded, so the fall-back did not fire there.
- **The app's self-tests.** `python tools/selftest.py`: 88 Python problems, 0 failures.
  `python tools/build.py`: 9 modules, 65 concepts, 130 problems. `node
  tools/selftest_workspace.js`: 42 terminal and git problems, 0 failures.
- **The app in a browser.** The app was served locally and worked through in headless Chromium
  (Playwright) from an empty browser profile, in order, with gating on: every one of the 130
  problems was answered with its reference solution and checked with the page's own Check answer
  button, and all 130 passed, with no console errors. Python ran in the page (Pyodide and scipy
  loaded from the CDN). The first twelve terminal commands were typed as keystrokes; the rest
  went through the page's own submit function. Every concept page was searched for stale text
  ("course repository", "goes with", "Notebook 1", "Notebook 6", "pre-reading", ".ipynb"): none
  found. A later concept was confirmed locked at the start. The My progress page then showed all
  nine modules done, the code `FM-1FF-30820C864B` for the name "Ada Example", the email line and
  the GitHub account line; `tools/verify_code.py` confirmed the code.
- **Pace.** Each Part A section was timed with the Day 2 run sheet's formula; the table is in
  section 4 of the run sheet record. Every block fits its allowance.

### What was not checked

- **The published app.** The changes are on a branch. GitHub Pages serves `main`, so the public
  address still shows the earlier version until the branch is merged.
- **A real Codespace built from the new devcontainer.** The file is the same as the other five
  days' apart from its name; it was not built.
- **A person doing the app by hand**, and a browser other than Chromium.
- **The team exercise with three people and real GitHub.** The starter notebook runs and writes
  its PDF; the `curl` lines in the task sheet point at `main` and will return 404 until the
  branch is merged. The 70-minute timing is an estimate.
- **The timing of the day with a class.** The pace check is a formula.
- **The lab.** `howesrichard/FM_labs` could not be opened from this Codespace, so
  `FM_intro_lab08` was not read. A specification for Day 1 Lab 1 and the instructor notes were
  written to a git-ignored folder, `_for_fm_labs/`, for the owner to copy across.
- **Assessed work.** None was designed or changed.
