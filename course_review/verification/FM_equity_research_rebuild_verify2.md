# FM_equity_research (week 2): independent verification of the rebuild, round 2

Verifier did not write any of the rebuilt files. Nothing in `/home/user/FM_equity_research` was edited,
committed or staged. Date of the run: 24 December 2026 (UTC).

- State checked: the working tree of `/home/user/FM_equity_research`, which is clean and equal to commit
  `521d2e6` ("Rebuild the week from the content review blueprint (checkpoint)") on branch
  `claude/sharp-planck-t3qsvl`. So "HEAD" in the task's sense (the pre-rebuild state) is `ddf6ebb`, and
  every "against HEAD" comparison below is against `ddf6ebb`.
- Copy checked: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_equity_research_r2/` (working tree
  without `.git`, recreated for this run)
- Own venv: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/er_r2b_venv` (`python3 -m venv`, then
  `pip install -r requirements.txt jupyter nbconvert ipykernel pytest`, nothing else; Python 3.13.18,
  pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2, yfinance 1.9.0, fpdf2 2.9.0, openpyxl 3.1.5, lxml 6.2.1,
  requests 2.34.2, scipy 1.18.1, pytest 9.2.0, nbconvert 7.18.0)
- Own scratch files: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/er_r2b_aux/` (`run.sh`,
  `mksol.py`, `recompute.py`, `exec/`, `sol/`, `live/`, `txt/`, `img/`, `pdf/`)

## Verdict

No Blocker. All six Should-fix items of round 1 are fixed in substance, and the fixes hold up when run.
One of those fixes left a dead reference behind (S1 below: the README and one docstring name a file,
`REWRITE_BLUEPRINT.md`, that is not in the repository). That is the only Should-fix item. Thirteen minor
points follow, six of them carried over unchanged from round 1.

`safe to commit`: yes, with S1 as a one-line follow-up.

## 1. Round 1 items: are they really fixed?

| Round 1 | Status now | Evidence |
|---|---|---|
| S1 two Matplotlib environments; byte counts printed | **Fixed** | Fresh run of all seven notebooks with `MATPLOTLIBRC` unset: every stored output equals the fresh output, images compared by MD5 of the PNG bytes (NB1 four charts 640x480, NB3 800x450, NB4 640x480, NB6 two at 900x450). NB6 cells 60, 90, 92 now print the path only; the `> 20000` assert is kept |
| S2 grey body rows in every table | **Fixed** | `report_tools._key_figure_strip` and NB6 cell 80 reset the fill colour to white, with the reason given in prose. I rendered both pages of `KJL_report.pdf` and `KJL_report_step_by_step.pdf` and looked: heading rows shaded, body rows white. New test `test_tables_after_the_key_figure_strip_have_white_body_rows` is not vacuous: I deleted the reset in a scratch copy and the test failed (1 failed, 57 passed) |
| S3 `analyst_report.ipynb` turned into advice | **Fixed** | Task sheet cell 0 now says "the name the 2025 sheet requires"; the name is gone from the "Suggestions added by the rewrite" row; a new Owner to confirm row "Main notebook name" quotes both 2025 sentences. Checked against `git show ddf6ebb:2025_task_sheet.ipynb` |
| S4 `REWRITE_BLUEPRINT.md` in the tree | **Fixed, with a regression** | The file is no longer in the working tree and is not tracked (46 tracked files, none is it). But see S1 below |
| S5 NB6 section 10 "Ratios" row answered an owner question | **Fixed** | Row now quotes the criterion ("functions that have been created, saved into, and imported from a .py file", word for word from the 2025 sheet) and defers to the task sheet and tutor |
| S6 `pd.ExcelFile` never closed | **Fixed in the teaching cells** | NB4 cells 5 and 72 use `with`. Fresh run with `PYTHONWARNINGS=default`: no stderr output in any notebook. Leftovers in M2 |
| M1 results of non-executed cells stated as fact | Fixed | NB4 cells 93, 97, 103 now say "when it was run / checked on 23 December 2026". I ran those cells live today (see section 3, item 6): 403, then 200 with 282,648 characters |
| M2 ".info was refused on one of the attempts" | Fixed | NB2 cell 3 reworded |
| M3 "most recent row can be incomplete" | Fixed | NB1 cell 24: "the data does not say why" |
| M4 "printed on top of the footer" | Fixed in cell 19 | Recap still has the old wording (M6) |
| M5 `paragraphs[3]` by position | Fixed | NB5 cell 43 selects by `startswith("Thesis. ")` with an assert; PDF no longer prints the label twice |
| M6 solution notes outside `<details>` | Fixed | NB5: all five notes are inside their blocks |
| M7 predict prompt answered in the same cell | Fixed in form | NB2 cells 46 and 47 are split (see M13) |
| M8 template details differ between notebooks | Partly | "(harder)" unified; time added to NB1, 3, 6. Still differs (M3) |
| M9 `prices` means three things | Not changed | M4 |
| M10 "maturity" | Fixed | NB6 cell 119 "for each date" |
| M11 `figsize`; no x label on the report chart | Partly | `plt.xlabel("Date")` added to `save_price_chart` (seen in the PDF). `figsize` unchanged (M5) |
| M12 dividend typed | Fixed | NB1 cell 38 names the typed value `cba_dividend` and says so |
| M13 "Investment view" printed twice | Fixed | NB6 cell 66, `tests/kurrajong_content.py`, exercise 1 text and exercise 4 solution all updated consistently; the section 9 check still finds "Buy, with a 12-month price target of A$3.85" in the raw commentary |
| M14 `dividendYield` "agrees" | Fixed | NB2 cells 87, 88 add `dividendRate` 2.42 and the caution; output recomputed |
| M15 no status table in `CONTENT_REVIEW.md` | Not changed | Coordinator (M10) |
| M16 image option dropped silently | Fixed | Owner to confirm row "Permitted sources" now records both narrowings |
| M17 fallback line names the snapshot for any cache | Fixed | `fetch_table` prints "...; using the saved copy."; two tests pin the exact text |
| M18, M19, M20 | No action needed | As round 1 |

## 2. Problems found in this round

Cell numbers are 0-based indexes into the notebook's cell list.

### Should fix

| ID | File and location | Evidence | Suggested fix |
|---|---|---|---|
| S1 | `README.md` line 77 (table "Also in this repository"); `tools/check_expected_values.py` lines 8 and 9 | The README row reads "`CONTENT_REVIEW.md`, `REWRITE_BLUEPRINT.md` : For maintainers: the review of the earlier version of this week, and the design document this version was built from." The file `REWRITE_BLUEPRINT.md` does not exist: `git ls-files` has 46 entries and none is it, the working tree has no such file, and none of the other four week repositories has one either. The row was added between round 1 and round 2 (it is not in the round 1 copy), so it is a regression of the fix to round 1 S4. A student-facing README points at a file that is not there, and the script docstring cites "the design document `REWRITE_BLUEPRINT.md`, section 3.6" | Either delete the file name from the README row (keep `CONTENT_REVIEW.md`) and reword the docstring to "the reference values agreed in the design"; or commit the blueprint deliberately, after removing its `/tmp/claude-0/...` paths and build rules. One choice for all five repositories |

### Minor

| ID | File and location | Evidence | Suggested fix |
|---|---|---|---|
| M1 | `task_sheet.ipynb` cell 2 (Owner to confirm) against cells 3 and 8 | Section 4 "What the report must contain" is a new list of required content (rating with its scale, 12-month target and implied return, thesis, key-data box, sensitivity table, key risks, sources, disclaimer footer), and the checklist in section 9 files "Everything in section 4 is in the report" under "Required by this sheet". This follows decision D16 and blueprint 7.2 and 7.5, and weights and criteria wording are untouched. But the Owner to confirm box has a row for the suggestions the rewrite added and none for the requirements it added; D16 is cited only in the Weights row, and there as a reading "in section 5" | Add one row "Requirements added by the rewrite" (section 4 list, D16; disclaimer footer and do-not-publish, D14; illustrative label, D15; permitted sources, D9), or change "section 5" to "sections 4 and 5" in the Weights row |
| M2 | `4_excel_csv_and_web_tables.ipynb` cell 133 (Recap, first bullet); cell 7; `tools/check_expected_values.py` line 412 | Leftovers of round 1 S6. (a) The recap still teaches the one-liner `pd.ExcelFile(path).sheet_names`, the unclosed form that cells 5 and 72 no longer use. (b) Cell 7 asserts on `workbook.sheet_names` after the `with` block of cell 5 has closed the file; it works, but the sentence just above says the file is closed when the block ends. (c) The maintainers' script still has `pd.ExcelFile(path).sheet_names`; with `python -W error -m pytest` the suite gives 1 failed, 57 passed (`ResourceWarning: unclosed file ... kurrajong_dcf.xlsx`, surfacing in whichever test runs when the object is collected). Plain `pytest` passes 58 | Recap: "`with pd.ExcelFile(path) as workbook:` then `workbook.sheet_names`". Cell 7: keep the names in a variable inside the block (`sheet_names = workbook.sheet_names`) and assert on that. Script: use `with` |
| M3 | All six notebooks (round 1 M8, partly fixed) | Time is written three ways: "**Time:** about N minutes." (NB1, 2, 3, 6), "This notebook takes about 90 minutes." (NB4), "About 45 minutes." (NB5). Exercise headings are bold inline text in NB1 and NB5 and `###` headings in NB2, 3, 4, 6. Objectives are a separate cell in NB1 and NB5 | Pick one form |
| M4 | NB1, NB2, NB4, NB6 (round 1 M9, unchanged) | `prices` is the three-column `Close` table (NB1), a two-column table (NB2 cell 37) and the Kurrajong Series (NB4 cell 87, NB6 cell 13). Blueprint section 5 fixes `prices` as the `Close` table. Each notebook says what it holds; nothing breaks | Optional: `kjl_prices` in NB4 and NB6 |
| M5 | NB3 cell 59; NB6 cells 54, 58 and exercise 2 solution; `save_price_chart` (round 1 M11, unchanged) | `figsize=(8, 4.5)` and `(9, 4.5)` against blueprint 4.0 "charts at the default figure size" | Accept or align |
| M6 | NB5 cell 92 (Recap) | "The page-break margin must be larger than the footer, or body text is printed over it." Cell 19 was corrected in this round to "run into the footer area, around the footer text and the page number", which is what the rendered page shows | "or body text runs into it" |
| M7 | NB3 cell 66 and NB6 cell 41; NB2 cell 57; NB2 cell 70 | Three statements of convention with no source: "a target is published to the cent"; "the balance sheet is only published twice a year"; "The convention in equity research is to report such a ratio as **n/m**". All three are reasonable, none is confirmed in the blueprint | Hedge: "this course publishes its target to the cent"; "most ASX companies publish a balance sheet twice a year"; "a common way to report such a ratio is n/m" |
| M8 | NB5 cell 75, NB6 cells 21 and 24 (`os.path.join`); NB1 cell 12 (`.tail(3)`); NB6 cell 34 (`pd.DateOffset(years=1)`, where NB2 taught `months=12`); NB2 cell 35 and NB3 cells 41, 44 (`:+.1%`); NB4 cell 60 (`np.max`) | Small things used with no word of explanation and not in the reviewed FM_intro (`os.path.join`, `tail`, the `+` format flag and `np.max` have no hit in any FM_intro notebook). None stops a student; every other first use I looked for is explained where it appears (`prod`, `equals`, `first_valid_index`, `argmin`, `np.abs`, `diff`, `all`, `isascii`, `rstrip`, `to_frame`, `astype`, `"rb"`, `asof`, `io.StringIO`, `headers=`, `month_name`, `linestyle=""`, `float("nan")`) | Half a sentence each, or use the plain form (`"data/kurrajong_dcf.xlsx"` is already used in NB4 and NB5) |
| M9 | NB2 cell 101 (stored); NB5 cells 40, 44 and NB6 cell 92 (fresh) | stdout is stored as two stream outputs in NB2 cell 101 (the second is a lone newline); in my fresh run three other cells split their stdout at a different place. The joined text is identical in every case. An artefact of how the kernel flushes, not a mismatch | None needed |
| M10 | `CONTENT_REVIEW.md` (round 1 M15, unchanged) | Byte-identical to `ddf6ebb`. The file plan says implementers add a status table at the top later | Coordinator |
| M11 | `market_data.fetch_table` against blueprint 3.1 | Built differently on purpose after round 1 M17: the blueprint says `fetch_table` "prints the same fallback line as the loaders"; it now prints "Live download failed (...); using the saved copy.", which is also what the NB4 draft function prints | Update the blueprint line if the blueprint is kept |
| M12 | NB1, NB6 | `nbformat_minor` 4; the other notebooks 5. All validate | None needed |
| M13 | NB2 cells 46 and 47 | The predict prompt (cell 46) is answered by the first sentence of the next markdown cell, with no code cell between, so the answer is on screen with the question | Move "To go from an amount in US dollars ... you divide" below the code cell 48, or leave |

## 3. What I ran, and what came out correct

1. **Install and tests.** Fresh venv from `requirements.txt` alone plus the four tools named in the task:
   install exit 0. `python -m pytest`: 58 passed. `python tools/check_expected_values.py`: "All 338 checks
   passed." Tests read: 58 tests with 259 asserts or `pytest.raises` blocks; an AST pass found no test
   function without an assert. They pin known values (3.6283, the 1,000 perpetuity, 5.05), exact error
   messages, the fallback behaviour with patched network calls, SHA-256 of the twelve real-market files
   and the exact contents of `data/`. One mutation tried (S2 above): caught.
2. **Execution.** Each of the seven notebooks alone, from a fresh kernel, `output/` deleted before each,
   the prescribed nbconvert command (without `--inplace`, without `--allow-errors`), with
   `HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY` and the lower-case forms set to `http://127.0.0.1:9` and
   `NO_PROXY` empty, `MATPLOTLIBRC` unset, `PYTHONWARNINGS=default`: all exit 0. Stored against fresh,
   cell by cell (stream text, results, error name and value, PNG bytes by MD5): no difference except the
   stream splitting of M9. No stderr output anywhere. Execution counts sequential, no unexecuted code
   cell. Exactly three cells carry `raises-exception` (NB1 cell 31, NB3 cell 39, NB5 cell 62) and each
   stored error is the intended one. No notebook wrote anything outside `output/`; `data/` is
   byte-identical after all runs. No code cell makes a network call outside an `if USE_LIVE_DATA:` block,
   and every notebook sets `USE_LIVE_DATA = False`.
3. **Collapsed solutions.** All 30 solutions were put into their empty cells in a scratch copy and each
   notebook executed whole, with the network blocked: all exit 0, no stderr. NB6 exercise 2 part B was run
   as its text instructs (a new cell above "Step 7"): the page-count assert passes and I looked at the
   resulting page 2. Every figure quoted in a solution's text matches its output (254 days and 59.40;
   2,344 days, 63.4% and 58.4%; 77.8%; 22.0x and 21.2x; A$14.13, 4.07x, 14.26; 5.17% and 2.57% with
   1.9009, 36.75, 4.75, 184.75; 298.8, 36.13, 8.3x; 1,128.69, A$4.14, +14.2%; A$3.33; 1,070.82, 45.16,
   1.044; 2.60 to 4.66 and 0.52; 1,183.82, 0.0005%, 95.4%; 21.8% and -3.1%; 894.6, 698.6, 260.3, 37.3%,
   about 12%; 152.0 and 63 points; 54.9%; A$3.03, 32.5%, five targets).
4. **Independent recomputation** (`er_r2b_aux/recompute.py`: plain pandas, numpy and openpyxl on the CSV,
   JSON and XLSX files, written from the definitions, importing no repository module). Every row of
   blueprint section 3.6, both tables, agrees, and so does every other number I found in notebook prose:
   2,546 and 2,543 rows and the three missing dates; 254 days in 2024, 21 in June 2026; 191.40 on
   2025-06-25; 79.53 and 52.2917; adjustment ratio 0.9834 from 162.63 and 2.70; price changes 153.2,
   100.4, 61.4 and 396.2, 204.8, 61.4; `^AXJO` equal in both files; volatilities 27.2, 22.2, 14.7 (sample
   standard deviation, 2,542 returns); correlations 0.63, 0.73, 0.29; rebased 253.2, 200.4, 161.4; ratio
   124.2; unfair 304.8; 121 month ends, February 2026 +16.9%, March 2020 -24.4%; the whole calendar-year
   table; moving average 2017-09-19, 82.1338, 166.01; rolling volatility 110% on 2020-04-06 and 26.4%;
   statement shapes and missing counts; 9.833bn, 1.932, 29.79, 0.6787, 0.68824, 2.847, 20.22, 20.31, 47%;
   6.4995 against 6.49 (+0.15%), 24.5, 23.6; 16.15 twice; 292.5, 6.23, 298.8, 293.8, 308.9, 3.4%; 5.05,
   2.4184, 3.18%, 4.20%, 1.70%, 2.40%; 5.714%; ROA 8.5% and 0.77%, ROE 19.9% and 13.8%, 1,403.1 and 78.7;
   the whole Kurrajong forecast, discount factors, 256.249, 1,183.826, 769.406, 1,025.655, 725.655,
   3.6283, 75.0%, +9.9%; all 25 sensitivity cells; corners 3.8060 and 3.4583; 379.08 + 620.92 = 1,000;
   implied growth 1.93% on the grid (exact root 1.933% by bisection) at 3.2985; 1,412.72, +19.3%, -15.4%,
   +18.2%; 68.8%; target 3.8529 and 3.85; 16.7%, 4.8%, 21.5% (16.8% and 21.6% unrounded); 3.49 and 10.6%;
   14.6% and -2.2%; Kurrajong ratios 660, 960, 0.273, 12.1x, 0.2999, 11.0x, 4.5%, 8.8%, 10.0x; prices
   1.792, 3.300, +84.2%, minimum 1.442; index +21.2%, 2.171; 52-week range 2.559 to 3.413 over 254 closes;
   sector counts and totals. Workbook: 95 formula cells, each with a cached value, no volatile function;
   cached `Valuation` and `Sensitivity` values equal my own numbers (largest grid difference 1.3e-15).
5. **Module API against blueprint section 3.** All 39 signatures compared as text with the blueprint's:
   no difference. Constants, `DISCLAIMER` (word for word), `REPORT_KEYS` (19), error behaviour and edge
   cases exercised with my own calls (unknown ticker, bad statement name, time-zone index, missing first
   row, growth at or above the discount rate, `n/a` and `n/m`, NaN handling, missing content keys): as
   specified. Public names: no `.py` module existed at `ddf6ebb`; the lecture's function names
   (`calculate_pe_ratio`, `calculate_eps`, `calculate_roa`, and `calculate_dividend_yield` from before
   `d58cb43`) exist in `ratios.py` and old-style positional calls return 20.0, 10.0, 0.1, 0.05.
6. **Live checks** (network on, in a scratch copy with `USE_LIVE_DATA = True` in NB1, NB2 and NB4, 24
   December 2026): all three notebooks ran with no error. Default `yf.download` returned `Close` 52.2917
   for CBA on 2016-12-01, equal to `Adj Close` with `auto_adjust=False` (79.53 unadjusted); the live
   statement and `.info` calls worked (177 fields); `pd.read_html(ASX200_URL)` printed "Refused: HTTP
   Error 403: Forbidden"; the identified request returned 200 and 282,648 characters; the live
   constituents table had 200 rows. All eleven external links in the README, notebooks and task sheet
   return HTTP 200.
7. **Charts and PDFs looked at:** the eight stored notebook charts, the two solution charts (NB1 exercise
   3, NB6 exercise 2), both pages of `KJL_report.pdf`, page 1 of the step-by-step report and page 2 of the
   part B variant, `guide_two_columns.pdf`, `guide_with_module.pdf`, page 1 of
   `guide_margin_too_small.pdf`, NB5 exercises 3 and 5, and NB6 exercises 4 (both pages) and 5 (page 2).
   Titles, axis labels with units, legends, "price return" where it applies, "fictional" or
   "illustrative" on every Kurrajong chart, no misleading scale (the one bad chart is titled "What not to
   do"). No defect seen.
8. **Pedagogy.** Read all six notebooks and the task sheet in order, source and outputs, as a student with
   only the reviewed FM_intro. Every notebook has objectives, "Before you start" with section pointers,
   predict prompts (3, 2, 2, 1, 1, 2), five exercises with collapsed solutions, "Recap" and "Next". I
   checked the FM_intro pointers against the reviewed week 1 headings (notebook 4 section 3, 5 sections 3
   and 5, 6 sections 4, 9 and 11, 7 sections 1 and 2, 8 sections 2 to 5, 9 sections 2, 3.3, 4, 5.4, 5.5 and
   exercise 5, `EAR_generator.ipynb` and its `build_report` signature): all exist. The four first uses
   this week owns sit where the blueprint fixes them (`assert` NB1 section 3, `raise` NB2 section 6,
   `DateOffset` NB2 section 7, the polite request NB4 section 7), and the two sentences other weeks quote
   (the `auto_adjust=False` sentence, the square-root-of-252 pair) are there word for word. "Using AI
   well" is `## 9. Using AI well` in NB3 with the four bold labels and the closing line; it appears in no
   other notebook. Numbers, names and data agree between notebooks except M4.
9. **Rules.** Secrets: searched every tracked file for 32-hex and 40-character tokens, key assignments and
   provider names, printing counts and file names only. Hits are the SHA-256 strings in
   `tests/test_data_files.py`, long test names, and the description of finding E1 in `CONTENT_REVIEW.md`
   (which does not contain the key). `example_files/` is gone; the scratch copy of the option file has
   the same SHA-256 as `ddf6ebb`'s. Assessed work: the task sheet has no code cell and no worked example
   for a real company. No em or en dash in any markdown, module, test or data file (the one en dash in a
   notebook is the output of the labelled curly-quote demonstration in NB5). No US spelling found in
   prose. No `fig, ax`, `subplots`, `input(`, `lambda`, `zip`, `enumerate`, `shift`, `axis=`, type hints,
   SciPy, pytest, `pip` cells or YouTube links in any notebook or module; `except Exception` appears only
   in the yfinance branches of `market_data.py` (as the blueprint allows) and in the quoted "pattern to
   avoid". "Stock" in prose only inside the quoted 2025 criterion. Kernelspec `Python 3` / `python3` on
   all seven notebooks, metadata keys `kernelspec` and `language_info` only, no local path; all validate
   with nbformat. Largest file 398 KB (NB1); none over 1 MB; tree without `.git` 2.9 MB including the
   ignored `output/`. No `__pycache__`, `.pytest_cache` or checkpoints in the repository. Standard AI
   paragraph word for word in README and task sheet. `sami/advanced_2026` exists only as the remote ref.
10. **Assessment terms** (`ddf6ebb:2025_task_sheet.ipynb` against `task_sheet.ipynb`): the six features,
    their weights, the marks sentence and the code-quality sentence are quoted word for word; the
    individual-marks sentence is quoted; no date, team size or rubric has been added; the submission list
    is reproduced item for item without the date, the Blackboard link and the three usernames; the
    "never public" sentence is kept as a requirement. Remaining remark: M1.

## 4. Coverage of CONTENT_REVIEW.md

R = resolved, P = partly, N/A = not applicable now (content removed), O = left for the owner.

| ID | Status | Evidence |
|---|---|---|
| E1 | R in the tree / O | File deleted; no key string in any tracked file. Revocation and history are the owner's (C11) |
| E2 | R | `ratios.calculate_dividend_yield`; NB2 section 7; old positional call works |
| E3 | R | Fresh install from `requirements.txt` only; `fpdf2`, `openpyxl`, `lxml` listed; no pip cell |
| E4 | R | `fetch_table`, NB4 section 7; 403 and 200 reproduced live today |
| E5 | R | No `input(` anywhere |
| E6, E17 | N/A | Examples removed |
| E7 | R | Loaders, `.get()`, NB2 section 9 "The pattern to avoid" |
| E8 | P | README rewritten; every path in it exists except `REWRITE_BLUEPRINT.md` (S1) |
| E9 | R | NB2 section 7; 5.05, 3.18%, 1.70% recomputed |
| E10 | R | NB2 section 5; 29.79 against 20.2 recomputed |
| E11 | R | NB1 section 4; default-adjust behaviour reproduced live |
| E12, E13 | R | `kurrajong_dcf.xlsx`: 95 formulas, none volatile, dated note on every sheet, "PV" labels |
| E14 | R | NB4 section 4.6, including the circular check shown as such |
| E15, E16 | N/A | Guides deleted; "revenue per unit" has no hit in FM_intro's reviewed quick guide |
| E18 | R | `.gitignore`; all generated files go to `output/` (checked after every run) |
| E19 | R here / O | README has no "fork"; "forked repo" flagged in the box |
| G1 | R | NB6 section 8, `build_report`; PDF viewed |
| G2 | R | NB1 section 6, NB6 section 6, `save_price_chart` |
| G3 | R | NB3 section 10, NB4 section 6 |
| G4 | R | NB3 |
| G5 | R | NB4 sections 2 to 5; tables in the PDF |
| G6 | R | NB4 section 7; task sheet section 12 |
| G7 | R | NB2 sections 1, 2 |
| G8 | R | NB2 section 3 table and the caution added in cell 88 |
| G9 | R | Each notebook ends in its module; NB2 section 9 |
| G10 | R | No key needed; `.env` ignored; README pointer to FM_intro notebook 9 section 4 |
| G11 | R | `clean_text`; NB5 section 5; NB6 section 7 |
| G12 | R | NB5 (optional), NB6 section 8 recipe |
| G13 | R as advice | Task sheet sections 6 to 8, each "we suggest" |
| G14 | R | Option file moved out (checksum equal); price-target CSV is the example |
| G15 | R | NB6 section 1; task sheet section 4 (see M1) |
| G16 | R / O | `DISCLAIMER`, NB6 section 2, task sheet section 11; wording for the owner |
| G17 | P | EV/EBITDA not taught (EV/EBIT is NB2 exercise 5); free float, gearing, half-year reporting named at most |
| S1 | R | Guides deleted; FM_intro links return 200; one new optional guide |
| S2, S6, S7 | R | Six numbered self-study notebooks; README reading order |
| S3, S4 | R | Deleted; pointers to FM_intro notebook 9 |
| S5 | R | Task sheet section 1 table; notebook name restored as a requirement |
| P1 | R | Task sheet in 13 sections |
| P2 | R / O | "internally consistent valuation"; allocation in the box |
| P3 | R | Four modules; layout tree with names only |
| P4 | R | Template complete in all six (M3 on consistency) |
| P5 | R | Timeout, status check, named exceptions, fallback; tested |
| P6 | R | BHP.AX, CBA.AX, `^AXJO`, fictional AUD company |
| P7 | R | fpdf2 style throughout |
| P8, P9 | R | NB2 sections 4, 6, 8 |
| P10 | R / O | Standard paragraph in README and task sheet; NB3 section 9; form of disclosure for the owner |
| P11 | O | Submission text unchanged; three mechanisms flagged |
| P12 | R | NB6 section 1 and the finished report |
| P13 | R | NB6 section 1 wording; no regulatory guide or section number cited |
| P14 | R here / O | New commentary; FM_intro's copy is a cross-repository action |
| P15 | N/A | Removed |
| P16 | R | NB4 section 7.8 |
| P17 | R | NB2 section 1 |
| X1, X2, X3 | R | Fresh runs; one H1 per notebook; no US spelling found |
| X4, X5, X6, X7 | N/A | Files deleted |
| X8 | R | Kernelspec on all seven; double quotes |
| X9 | R | `task_sheet.ipynb`; year-specific items removed |
| X10 | R | Both large files gone; largest file 398 KB |
| X11 | R / O | README in plain prose; history untouched (C10) |
| D1, D3, D4, D8 to D11, D13 to D16 | R as decided | As the rows above |
| D2, D5, D6, D7, D12 | O | In the Owner to confirm box or the decisions register |

Blueprint file plan and module API: every file of section 2.1 exists and every file of section 2.2 is
gone. Built differently: (1) the README has a row for a file that is not there (S1); (2)
`CONTENT_REVIEW.md` has no status table yet (M10); (3) `fetch_table`'s fallback line (M11); (4) chart
sizes (M5); (5) NB1 section 6 uses `np.allclose` where the blueprint wrote `.eq(100).all()` (correct given
the week's own rule against `==` on computed numbers); (6) NB2's second predict prompt asks about the
section 4 function (answer -20.0) and then redefines it to return `None`, where the blueprint asked for
`None` directly (the notebook's order teaches more). Nothing else.

## 5. What I did not check

- The LibreOffice recalculation of the workbook was not repeated. `data/` is byte-identical to the round 1
  copy and to the staged files, so round 1's result stands; I compared the cached values with my own
  Python numbers instead.
- `tools/build_data.py` was not run (it needs `xlsxwriter` and, for the real files, the network).
- Git history was not searched for secrets (C10 and C11 leave history to the owner).
- The content of FM_intro's `main` branch behind the links (only HTTP 200), and the content of
  Wikipedia's `robots.txt` and terms (only that the file is reachable).
- Behaviour on Windows, on Python 3.14 and in a real Codespace built from the devcontainer.
- NB5 exercises 1, 2 and 4 and NB6 exercises 1 and 3 were executed (page-count and size asserts pass) but
  their PDFs were not opened.
- Redistribution terms of the Yahoo and Wikipedia data, the disclaimer wording and the AI paragraph: owner
  matters, flagged in the repository, not judged here.
