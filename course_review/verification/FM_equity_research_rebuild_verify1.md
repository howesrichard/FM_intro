# FM_equity_research (week 2): independent verification of the rebuild, round 1

Verifier did not write any of the rebuilt files. Nothing in `/home/user/FM_equity_research` was edited.
Date of the run: 23 December 2026 (UTC).

- Copy checked: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/FM_equity_research_r1/` (working tree without `.git`)
- Own venv: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/venv_r1` (built with `python3 -m venv`, then `pip install -r requirements.txt jupyter nbconvert ipykernel pytest`; nothing else)
- Own scratch files: `/tmp/claude-0/s/423323922360/scratchpad/work/verify/ER_r1_aux/`, `exec_r1/`, `sol_r1/`, `txt_r1/`, `recompute.py`

## Verdict

No Blocker. The install works from `requirements.txt` alone, all six notebooks and the task sheet run
from a fresh kernel with the network blocked, every collapsed solution runs, every number I recomputed
independently agrees with the notebooks and the blueprint, there is no secret in the working tree, there is
no solution of the assessed task for a real company, and dates, weights, team size and marking criteria are
unchanged. Six things should be fixed before the commit is treated as final (S1 to S6), and there are 20
minor points.

## 1. Problems

Severity: Blocker / Should fix / Minor. Cell numbers are 0-based indexes into the notebook's cell list.

### Should fix

| ID | File and location | Evidence | Suggested fix |
|---|---|---|---|
| S1 | Stored outputs of `1_prices_and_returns.ipynb` against `3_dcf_valuation.ipynb`, `4_excel_csv_and_web_tables.ipynb`, `6_building_the_report.ipynb` | The notebooks were executed in two different Matplotlib environments. Fresh run with `MATPLOTLIBRC` unset (what a Codespace gives): notebook 1 matches its stored outputs exactly; notebooks 3, 4 and 6 do not (NB3 cell 59 stored `<Figure size 1600x900>` against fresh `800x450`; NB4 cell 89 `1280x960` against `640x480`; NB6 cells 54 and 58 `1800x900` against `900x450`; NB6 cells 60, 90, 92 print file sizes 139870, 117054, 117041 bytes against fresh 125708, 108303, 108290). Fresh run with the build machine's `MATPLOTLIBRC=/etc/matplotlib` (dpi 200, font Inter): notebooks 3, 4 and 6 match exactly and notebook 1 does not (four charts `1280x960` against stored `640x480`). So no stored output is fabricated, but the week has two chart styles (DejaVu at 100 dpi in notebook 1, Inter at 200 dpi elsewhere), and three notebooks show outputs no student machine will reproduce. Notebooks 2, 5 and the task sheet match in both environments. | Choose one environment for the whole course (I suggest `env -u MATPLOTLIBRC`, stock defaults, as a Codespace produces) and re-execute notebooks 3, 4 and 6. Also stop printing byte counts in NB6 cells 60, 90 and 92 (print the path only, keep the `> 20000` assert): a byte count depends on fonts and dpi and can never match on another machine. |
| S2 | `report_tools.py`, `_key_figure_strip` and `build_report`; `6_building_the_report.ipynb` cell 80 (step 2) | In `output/KJL_report.pdf` and `KJL_report_step_by_step.pdf` every body row of every table (key data, forecast, valuation, sensitivity, sector) is filled with the same grey as the heading row, so the "bold shaded heading row" is not distinguishable by its shading. Cause: the strip sets the fill colour to `(225, 230, 236)` for boxes 2 to 4 and never sets it back to white; `pdf.table()` paints body rows with the current fill colour. I rendered the pages (`ER_r1_aux/pdf/crop_kd-1.png`, `crop_p2-2.png`). The optional notebook 5 section 4.3 warns about exactly this ("once you have changed the fill colour, `pdf.table()` paints the body rows of any table drawn afterwards with it") and resets the colour, and its own PDFs (`guide_two_columns.pdf`, `guide_with_module.pdf`) show white body rows. The core notebook and the module do not follow the week's own advice, and blueprint 3.4 specifies a shaded heading row only. | Add `pdf.set_fill_color(255, 255, 255)` after the loop in `_key_figure_strip` and after the loop in NB6 cell 80 (with the sentence from notebook 5), re-execute notebook 6, and look at the PDF again. Consider one test that pins it. |
| S3 | `task_sheet.ipynb` cell 0 (table row "Main notebook") and cell 2 (Owner to confirm row "Suggestions added by the rewrite"; reproduced submission steps) | The 2025 sheet (HEAD `2025_task_sheet.ipynb`) says: "In your blank repo create a new notebook (.ipynb) file named _analyst\_report.ipynb_. You will develop your main program inside this notebook file", and its submission list requires "Your main notebook file named analyst_report.ipynb". The new sheet says "`analyst_report.ipynb` (the 2025 sheet's name; we suggest you keep it)", and the Owner to confirm box lists "the driver notebook name `analyst_report.ipynb`" under "Suggestions added by the rewrite / Not in the 2025 sheet", which is not true. The reproduced submission steps in the same cell still require that file name, so the sheet contradicts itself. This is a 2025 requirement turned into advice; it is not a date, weight, team size or marking criterion, so I have not rated it Blocker. The error comes from blueprint 7.2 item 1 and 7.5. | Keep the name as the 2025 requirement it was (drop "we suggest you keep it"), remove it from the "added by the rewrite" row, or flag the change explicitly as an owner question. |
| S4 | `REWRITE_BLUEPRINT.md` (153 KB, repository root, untracked) | The blueprint itself is in the working tree. It is not in its own file plan (section 2.1), the README does not mention it, it contains five `/tmp/claude-0/...` scratchpad paths and the internal build rules, and `tools/check_expected_values.py` cites it in its docstring. The same file exists in the other four repositories, so this may be the coordinator's choice; if it is, the file plan and README should say so. | Coordinator to decide: leave it out of the commit (and change the docstring to "the blueprint's section 3.6" or to nothing), or keep it deliberately and remove the local paths. |
| S5 | `6_building_the_report.ipynb` cell 101, section 10 table, row "Ratios" | "Your own functions in your own `.py` file, imported by your notebook". Amendment A32 and blueprint 7.2 item 5 say the question of whether teams may import or build on the course's `ratios.py` is answered nowhere except as a question in the Owner to confirm box. This row gives an answer in teaching text. (The "Layout" row of the same table does it correctly: "whether course code may be reused as it is, is for the task sheet and your tutor to say".) | Use the criterion's own words ("functions that have been created, saved into, and imported from a `.py` file") and the same deferral as the Layout row. |
| S6 | `4_excel_csv_and_web_tables.ipynb` cells 5 and 72 | `pd.ExcelFile(...)` is opened and never closed. With `PYTHONWARNINGS=default` the fresh run prints `ResourceWarning: unclosed file <_io.BufferedReader name='output/kjl_valuation.xlsx'>` in cell 73 (the only warning of any kind in the whole week). Cell 77 then saves over the same file with openpyxl, which fails on Windows while a handle is open. Harmless in a Codespace, but it teaches a leak in the notebook that teaches `with`. | `with pd.ExcelFile(path) as workbook: print(workbook.sheet_names)` in both places (one sentence, the same reason as `open()`). |

### Minor

| ID | File and location | Evidence | Suggested fix |
|---|---|---|---|
| M1 | NB4 cells 93 and 97 (sections 7.2, 7.3), cell 103 | Prose states results of cells that are not executed by default: "printed `Refused: HTTP Error 403: Forbidden`", "status 200 and a page of about 280,000 characters", "two tables matched". The rule is that prose numbers come from output in the notebook. I checked all of them live on 23 December 2026 with a generic identifying user agent: pandas default 403; identified request 200 with 282,648 characters; `match="Company"` returns 2 tables (the 200-row table and a navigation box); `robots.txt` reachable. So the statements are true today. | Keep, but say "when checked on 23 December 2026", or show the saved output as a quoted block. |
| M2 | NB2 cell 3 | "the `.info` call was refused by Yahoo on one of the attempts" cannot be reproduced from the repository. From my address today `load_company_info("BHP.AX", live=True)` returned 177 fields. | Reword to the general statement already in FM_intro ("the call Yahoo refuses most readily"). |
| M3 | NB1 cell 24 | The gap in `^AXJO` on 22 December 2026 is explained with "the most recent row of a download can be incomplete like this". A live download on 23 December still has no index value for 22 December while 23 December is complete, so that is not the reason for this row. The sentence is hedged, but a student will read it as the explanation. | Say only that the newest row has no index value in this snapshot, and keep the advice not to trust `iloc[-1]` blindly. |
| M4 | NB5 cell 19 | "lines 26 and 27 are printed on top of the footer text and the page number". In the rendered page line 26 ends just above the footer text and line 27 sits between the footer text and the page number; nothing is printed on top of anything (`ER_r1_aux/pdf/crop_margin-1.png`). The computed `290 > 279` is right. | "lines 26 and 27 run into the footer area". |
| M5 | NB5 cell 43 | `thesis_text = paragraphs[3]` picks the paragraph by position, against the rule of notebook 4 section 2.4 and notebook 6 section 7, and the PDF then prints the heading "Thesis" followed by "Thesis. Customer contracts...". | Select with `startswith("Thesis. ")` and strip the label, as notebook 6 does. |
| M6 | NB5 cells 80, 87, 91, 95 | The commentary on exercises 1, 3, 4 and 5 is in separate markdown cells after the `<details>` block, so it is visible before the student tries the exercise (cell 80 gives the method for exercise 1). | Move each note inside its `<details>` block. |
| M7 | NB2 cell 46 | The first "Predict" prompt is answered in the same markdown cell two lines later ("you divide by the rate"). | Split the cell after the question. |
| M8 | All six notebooks | Template details differ between builders: time is stated in notebooks 2, 4 and 5 only; exercise headings are bold inline text in notebooks 1 and 5 and `###` headings in 2, 3, 4 and 6; "(Harder)" in 1, 4, 6 and "(harder)" in 2, 3, 5; objectives are a separate cell in 1 and 5 and inside the title cell elsewhere. | Pick one form. |
| M9 | NB1, NB2, NB4, NB6 | `prices` is the three-column `Close` table (NB1), a two-column table (NB2), and the Kurrajong Series (NB4, NB6). Blueprint section 5 fixes `prices` as the `Close` table. Each notebook says what it holds, so nothing breaks. | Optional: `kjl_prices` in notebooks 4 and 6. |
| M10 | NB6 cell 119 | "a different rate for each maturity": blueprint section 5 says "maturity" is not used this week. | "for each date". |
| M11 | NB3 cell 59, NB6 cells 54 and 58, `report_tools.save_price_chart` | `figsize` is set (8 x 4.5, 9 x 4.5) although section 4.0 says charts are at the default figure size; the chart written by `save_price_chart` has no x-axis label. | Accept (the module's size is in the as-built notes) or align; add `plt.xlabel("Date")`. |
| M12 | NB1 cell 38 | The dividend 2.70 is typed into the code although the prose says it is in `data/dividends.csv`. | Read it from the file, or say it is typed. |
| M13 | `data/kurrajong_commentary.txt` as laid out by `build_report` | The page shows the heading "Investment view" and then the line "Investment view: Buy, ...". Thesis bullets have no full stops. | Strip the label as the other three paragraphs are stripped. Cosmetic. |
| M14 | NB2 cells 26 and 87 | The notebook concludes that `dividendYield` (4.2) "agrees" with the trailing yield it computed. CONTENT_REVIEW G8 records that field as a forward (indicated) yield; here the two happen to coincide (dividend rate 2.42 against trailing 2.4184). | One sentence: the agreement does not show the field is a trailing yield. |
| M15 | `CONTENT_REVIEW.md` | Unchanged from HEAD. The file plan says implementers add a status table at the top later; not done yet. | Coordinator. |
| M16 | `task_sheet.ipynb` cells 2 to 4 | The 10% criterion reads "A relevant image or table scraped from a website for the company". The sheet's required-content list and its reading keep only "a table ... from a permitted source" (D9). The Owner to confirm row "Permitted sources" does not say that the image option, and "for the company", were dropped by this reading. | Add that to the note in the box. |
| M17 | `market_data.fetch_table` | The fallback line always says "using the snapshot retrieved 2026-12-23", also when `cache_path` is a caller's own file. | "using the saved copy". |
| M18 | Blueprint 2.1 against `data/README.md` | "16 data files" against "Seventeen". The README is right: 16 staged files plus `kurrajong_commentary.txt`. | Fix the blueprint line. |
| M19 | NB1, NB6 | `nbformat_minor` is 4 in notebooks 1 and 6 and 5 in the others. All validate. | None needed. |
| M20 | NB3 (12 places), NB5 (6 places) | Single-quoted dictionary keys inside f-strings (`f"{inputs['share_price']}"`). This is the portable form (nested double quotes need Python 3.12), so I do not count it against the double-quote rule. | None. |

### On the departures the builders reported

| Builder note | My finding |
|---|---|
| F1 tests and `pytest.ini` | 57 tests pass in the fresh venv. They are not vacuous: known values (3.6283, 1,000 perpetuity, 5.05), error messages, fallback behaviour with a fake `yfinance` and patched `requests.get`, and exact page counts. `test_expected_values` runs the 338-check script, whose `main()` raises on any failure. README gives no pytest command. Acceptable. |
| F2 optional keys | Present and tested (`test_build_report_works_without_the_optional_keys`). Fine. |
| F4 rounding of the target | Confirmed: unrounded 3.8529 gives 16.8% and 21.6%; rounded 3.85 gives 16.7% and 21.5%. Notebooks 3, 5 and 6 round first and say so. |
| F5 extra input checks | Read and tested; none changes a specified behaviour. |
| F6 workbook recalculation | Repeated independently: I overwrote all 95 cached formula values with 999, converted with LibreOffice using a throwaway profile with `OOXMLRecalcMode = 0`; no cell stayed at 999 and the largest difference from the committed cached values is 4.8e-12. |
| Task sheet additions | Submission steps are reproduced faithfully. See S3 for the notebook name, M16 for the image option. |
| "Seventeen data files" | Correct (M18). |
| Checksums of 12 files | Match; the data folder is byte-identical to the staged files and `tools/build_data.py` differs from the staged script in line 3 only. |
| `MATPLOTLIBRC` | See S1: the builders did not all make the same choice. |
| `np.allclose` in place of `.eq(100)` | Agree with the builder. |
| "newest row" wording | See M3. |
| Extra cells in notebook 1 | All run; all numbers recomputed. |
| `^AXJO` hedged | Wording is hedged everywhere ("behaves as a price index in this data"). No unhedged claim found. |

## 2. What I ran

1. **Install and tests.** Fresh venv from `requirements.txt` (pandas 3.1.2, numpy 2.5.5, matplotlib 3.11.2, yfinance 1.9.0, fpdf2 2.9.0, openpyxl 3.1.5, lxml 6.2.1, requests 2.34.2, scipy 1.18.1, pytest 9.2.0; Python 3.13). `python -m pytest`: 57 passed. `python tools/check_expected_values.py`: "All 338 checks passed."
2. **Execution.** Each of the seven notebooks alone, `output/` deleted before each, prescribed nbconvert command without `--inplace` and without `--allow-errors`, with `HTTP_PROXY`, `HTTPS_PROXY` and `ALL_PROXY` set to `http://127.0.0.1:9` (no network possible), `MATPLOTLIBRC` unset, `PYTHONWARNINGS=default`: all exit 0. Outputs compared cell by cell with the stored ones (text exactly, images by pixel size): see S1 and S6; nothing else differs. Second run of notebooks 1, 3, 4 and 6 with the machine `MATPLOTLIBRC`: see S1. Execution counts are sequential in all notebooks; exactly three cells carry `raises-exception` (NB1 cell 31, NB3 cell 39, NB5 cell 62) and each stored error is the intended one.
3. **Solutions.** All 30 collapsed solutions were put into their empty cells in a scratch copy and executed with the notebook (all exit 0). Notebook 6 exercise 2 part B was executed separately as its text instructs (new cell above step 7, page count stays 2). Every figure quoted in a solution's text matches its output (for example 55.4% and 111.4%; 63.4% and 58.4%; 77.8%; A$14.13 and 4.07x; 5.17% and 2.57%; 8.3x; 1,128.69, A$4.14, +14.2%; 1,070.82; 0.52 a share; 95.4%; 21.8% and -3.1%; 894.6, 698.6, 260.3, 37.3%; 152.0; 54.9%; A$3.03 and 32.5%).
4. **Independent recomputation** (`work/verify/recompute.py`, written from the definitions with plain pandas and numpy on the CSV, JSON and constants, calling no repository function): every row of blueprint section 3.6, both tables, and every other figure quoted in the six notebooks that I could find. All agree, including: 2,546 and 2,543 rows; the three missing dates; price changes 153.2, 100.4, 61.4 and 396.2, 204.8, 61.4; volatilities 27.2, 22.2, 14.7; correlations 0.63, 0.73, 0.29; adjustment ratio 0.9834; month-end and year-end tables; moving average 2017-09-19 and 166.01; rolling volatility 110% on 2020-04-06 and 26.4%; BHP and CBA statement figures; average and balance-date AUDUSD 0.6787 and 0.68824; P/E 29.79 wrong, 20.2 right, 20.31 at Yahoo's price; market capitalisation 292.5 and enterprise value 298.8; yields 3.18% and 4.20%; ROA and ROE; the whole Kurrajong DCF (FCFF, discount factors, 256.249, 1,183.826, 769.406, 1,025.655, 3.6283), all 25 sensitivity cells, implied growth 1.93% (exact root 1.933%), terminal value at 3.5% 1,412.72, target 3.8529 and 3.85, returns 16.7%, 4.8%, 21.5%; Kurrajong ratios; 52-week range; targets against closes.
5. **Live checks** (network on, outside the notebooks): yfinance default `Close` equals `Adj Close` for CBA (52.2917 against 79.53 unadjusted); all six live loaders returned data; Wikipedia behaviour as in M1; seven external links in README, notebook 5 and the task sheet return HTTP 200.
6. **Charts and PDFs looked at:** the eight stored notebook charts, both pages of `KJL_report.pdf`, `guide_two_columns.pdf`, `guide_with_module.pdf`, `guide_header_footer.pdf` page 2, the foot of `guide_margin_too_small.pdf`, `exercise_5.pdf`. Charts have titles, units on the axes, legends, "price return" where it applies, "fictional"/"illustrative" on every Kurrajong chart, and no misleading scale (the one deliberately bad chart is titled "What not to do"). The only defect seen is S2.
7. **Rules.** No key-like string in any file of the working tree (searched for 32-hex and 40-character tokens and key assignments, counts only); `API_examples.ipynb` and the option file are gone; the scratch copy of the option file has the same SHA-256 as HEAD's. No em or en dash, no US spelling found in prose, no `fig, ax`, `subplots`, `input(`, `lambda`, `except Exception`, type hints, `zip`, `enumerate`, `shift`, `axis=`, scipy or pytest in any notebook or module; the word "stock" appears in prose once, where the argument name is explained, and once in the quoted 2025 criterion. Kernelspec is `Python 3` / `python3` on all seven notebooks, no local paths in notebook metadata, all validate with nbformat. Largest file is notebook 6 at 563 KB; no file over 1 MB; working tree without `.git` is 3.5 MB. No `__pycache__`, `.pytest_cache` or checkpoints in the repository. `LICENSE` is byte-identical to HEAD's `LICENSE.txt`. Old lecture function names `calculate_pe_ratio`, `calculate_eps`, `calculate_roa`, `calculate_dividend_yield` work with positional calls; no `.py` module existed at HEAD. Branch `sami/advanced_2026` exists only as the untouched remote ref. The standard AI paragraph is word for word in README and task sheet; the "Using AI well" section has the four bold labels and the closing line.
8. **Assessment terms** (HEAD `2025_task_sheet.ipynb` against `task_sheet.ipynb`): the six features, their weights and the 10% code-quality sentence are quoted word for word; no date, no team size and no rubric has been added; individual-marks sentence quoted; submission steps reproduced without the date, link and usernames. Differences: S3, M16.

## 3. Coverage of CONTENT_REVIEW.md

R = resolved, P = partly, N/A = content removed, O = left for the owner.

| ID | Status | Evidence |
|---|---|---|
| E1 | R in the tree / O | File deleted; no key string in the tree. Revocation and history are the owner's (C11) |
| E2 | R | `ratios.calculate_dividend_yield`, NB2 section 7 |
| E3 | R | `requirements.txt` installs cleanly; `fpdf2`, `openpyxl`, `lxml` present; no pip cells |
| E4 | R | `fetch_table`, NB4 section 7; 403 and 200 confirmed live |
| E5 | R | No `input(` anywhere |
| E6, E17 | N/A | Examples removed |
| E7 | R | Loaders, `.get()`, NB2 section 9 "pattern to avoid" |
| E8 | R | README rewritten; paths in it exist |
| E9 | R | NB2 section 7; 5.05 and 3.18% recomputed |
| E10 | R | NB2 section 5; recomputed |
| E11 | R | NB1 section 4; default-adjust behaviour confirmed live |
| E12, E13 | R | `kurrajong_dcf.xlsx`: 95 formulas, no volatile function, dated note on each sheet; recalculation reproduced |
| E14 | R | NB4 section 4.6 |
| E15, E16 | N/A | Guides deleted; "revenue per unit" is not in FM_intro's reviewed quick guide |
| E18 | R | `.gitignore`; everything generated goes to `output/` |
| E19 | P / O | README does not say fork; "forked repo" flagged in the box |
| G1 | R | NB6 section 8, `build_report` (see S2) |
| G2 | R | NB1 section 6, NB6 section 6, `save_price_chart` |
| G3 | R | NB3 section 10, NB4 section 6 |
| G4 | R | NB3 |
| G5 | R | NB4 sections 2 to 5; NB6 tables |
| G6 | R | NB4 section 7; task sheet section 12 |
| G7 | R | NB2 sections 1, 2 |
| G8 | R, see M14 | NB2 section 3 table |
| G9 | R | Each notebook ends in its module |
| G10 | R | No key needed; `.env` ignored; README pointer |
| G11 | R | `clean_text`; NB5 section 5; NB6 section 7 |
| G12 | R | NB5 (optional), NB6 section 8 recipe |
| G13 | R as advice | Task sheet sections 6 to 8, all "we suggest" |
| G14 | R | File moved out (checksum verified); price-target CSV is the example |
| G15 | R | NB6 section 1; task sheet section 4 |
| G16 | R / O | `DISCLAIMER`, NB6 section 2, task sheet section 11; wording for the owner |
| G17 | P | EV/EBITDA not taught (EV/EBIT is an exercise); free float, gearing, half-year reporting named at most |
| S1 | R | Guides deleted, linked (links return 200), one new optional guide |
| S2, S6, S7 | R | Six numbered self-study notebooks; README reading order |
| S3, S4 | R | Deleted; pointers to FM_intro notebook 9 |
| S5 | R | Task sheet section 1 table (see S3 above for one row of it) |
| P1 | R | Task sheet in 13 sections |
| P2 | R / O | "internally consistent valuation"; allocation in the box |
| P3 | R | Four modules; layout tree with names only |
| P4 | R | Objectives, before you start, 1 to 3 predicts, five exercises with executed solutions, recap and next in all six (M8 on consistency) |
| P5 | R | Timeout, status check, named exceptions, fallback; tested |
| P6 | R | BHP.AX, CBA.AX, `^AXJO`, fictional AUD company |
| P7 | R | fpdf2 style throughout |
| P8, P9 | R | NB2 sections 4, 6, 8 |
| P10 | R / O | Standard paragraph in README and task sheet; NB3 section 9; form of disclosure for the owner |
| P11 | O | Submission text unchanged, three mechanisms flagged |
| P12 | R | NB6 section 1 and the finished report |
| P13 | R | NB6 section 1 wording; no guide or section number cited |
| P14 | R here / O | New commentary; FM_intro's copy is a cross-repository action |
| P15 | N/A | Removed |
| P16 | R | NB4 section 7.8 |
| P17 | R | NB2 section 1 |
| X1, X2, X3 | R | Fresh runs; one H1 per notebook; no US spelling found |
| X4, X5, X6, X7 | N/A | Files deleted |
| X8 | R | Kernelspec on all seven; double quotes (M20) |
| X9 | R | `task_sheet.ipynb`; year-specific items removed |
| X10 | R | Both large files gone |
| X11 | R | Plain README; history untouched |
| Decisions D1, D3, D4, D5, D7 to D16 | Applied as the blueprint says | D5: template repository is in the box. D9: see M16. D4: see S3 |
| D2, D6 | O | Open in the register |

**File plan and API against what was built.** Every file of blueprint 2.1 exists; every deletion of 2.2 is done; the three old folders are gone. Extra: `REWRITE_BLUEPRINT.md` (S4). Not yet done: the status table in `CONTENT_REVIEW.md` (M15). All functions of sections 3.1 to 3.4 exist with the specified signatures (checked with `inspect.signature`); `calculate_payout_ratio` is absent from the module as specified; `ReportPDF(FPDF)` with `header` and `footer`; docstring first lines of `load_prices` and `present_value` are the specified sentences. Built differently from the blueprint, all already reported by the builders and none harmful: notebook 2's second predict asks about the first version of `calculate_pe_ratio` (answer -20.0) and then introduces `None`; notebook 6 has two predicts; notebook 1 has four charts.

## 4. Pedagogy read-through

Read in order as a student with only the reviewed FM_intro. Section references to FM_intro were checked against its headings (notebook 5 sections 3 and 5, notebook 6 sections 9 and 11, notebook 7 sections 1 and 2, notebook 8 "Grouping", "Selecting columns and rows", "Reading and writing CSV files", notebook 9 sections 3.3, 5.4, 5.5, quick guide section 7) and all exist. Things first used this week are explained where first used: `assert`, `np.isclose`, `np.allclose`, `.prod()`, `equals`, `resample`, `rolling`, `first_valid_index`, `notna`, `pd.to_datetime`, `json.load`, `raise`, `pd.DateOffset`, `pd.Timestamp`, `pd.Timedelta`, `float("nan")`, `argmin`, `[100] * 5`, `diff`, `io.StringIO`, headers, marker-only plotting, `asof`, `tuple`, `%xmode`, `isascii`, `month_name`, `to_frame`, `astype`, `rstrip`, `"rb"`. `idxmax`, `np.isclose` and `plt.axhline` appear in week 1 only in an exercise or one cell, and each is re-explained here. The four sections later weeks point to are where the blueprint fixes them (NB1 section 3 `assert`, NB2 section 6 `raise`, NB2 section 7 `DateOffset`, NB4 section 7 polite request), and the two sentences weeks 4 to 6 quote (NB1 sections 4 and 5) are there word for word. Cross-references between this week's notebooks and from the task sheet to notebook sections all point to the right sections. No step that jumps was found; the pedagogy points are M5 to M9.

Finance and statistics statements: none found wrong. Statements of convention or fact are either computed from the data, hedged as the blueprint requires (`^AXJO`, the 30% tax rate, Wikipedia reuse terms, "one common approach" to a target, rating scales), or general and uncontroversial (ASIC regulates financial advice; S&P Dow Jones Indices compiles the index; June year ends are usual). No regulatory guide number, statistic or historical figure is cited without a source.

## 5. Not checked

- Excel itself (only openpyxl, pandas and LibreOffice were used); Windows and macOS; a real Codespace or the devcontainer image; Python 3.14.
- A full notebook run with `USE_LIVE_DATA = True` (the live calls behind those cells were made directly, see item 5 above).
- A run with `PYTHONWARNINGS=error::DeprecationWarning` (I ran with `default`, which showed one ResourceWarning and no deprecation warning).
- The claim in notebook 5 that installing `fpdf` beside `fpdf2` silently replaces it (taken from FM_intro's guide).
- Whether FM_intro `main` on GitHub already holds the reviewed guides the links point to (the links resolve).
- The ASIC and ABN name search for "Kurrajong Logistics"; redistribution terms of the data; the legal wording of the disclaimer.
- Pointers from the week 3 to 6 notebooks into this week; the time estimates.
