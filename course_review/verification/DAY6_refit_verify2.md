# Day 6 refit (FM_options, Day 6 Lab 1, `fm_labs/instructor/Day6_*`): independent verification 2

Verifier: independent, wrote none of the material. Date: 24 December 2026. This is the confirming
check after the fix round that followed `DAY6_refit_verify1.md`. Nothing in `/home/user/FM_options`
or `/home/user/fm_labs` was edited, staged or committed: `git status` of the public repository is
the same 25 lines before and after, `HEAD` is still `cff37b5`, and every modified or untracked file
and the four Day 6 files in `fm_labs` are byte-identical to my copies at the end. All work was done on
copies in `/tmp/claude-0/s/423323922360/scratchpad/work/verify/day6_refit_r2/` (`new` = working tree,
`head` = `git archive HEAD`, `labs`) with a fresh venv from the copy's `requirements.txt` plus jupyter,
nbconvert, ipykernel and pytest (Python 3.13.18, numpy 2.5.5, scipy 1.18.1, scikit-learn 1.10.0), and
a second fresh venv that also has the Day 3 package installed from `FM_yield_curve` at `HEAD`.

## 1. Verdict

- **No Blocker.** Everything runs, whole and as Part A alone. Stored outputs equal fresh outputs.
  Every collapsed solution runs. No verified content was lost in the fix round. No lab, solution or
  instructor note is public. No secret. The day fits, with about 25 minutes of real slack.
- **All three Should-fix items of round 1 are fixed** (S1, S2, S3), and 13 of the 15 Minor items.
  Two Minor items needed no change (M12, M13) and one is outside this day's files (M14).
- **One regression, Should fix (N1):** the fix round re-executed notebook 6 in place, and the stored
  traceback of its deliberate error now shows the build machine's path
  `/home/user/FM_options/black_scholes.py` where `HEAD` and round 1 had
  `/workspaces/FM_options/black_scholes.py`. One string in one output.
- **Four new Minor items** (N2 to N5), none in the teaching content.
- **Safe to commit**, preferably after N1, which is a one-string edit to a stored output.

| Severity | New in this round | Open from round 1 |
|---|---|---|
| Blocker | 0 | 0 |
| Should fix | 1 (N1) | 0 |
| Minor | 4 (N2 to N5) | 1 (M14, outside this day's files) |

## 2. Round 1 items: status and evidence

| ID | Round 1 item | Status | Evidence |
|---|---|---|---|
| S1 | Branch name in `CONTENT_REVIEW.md`, finding E15 | **Fixed** | Line 289 now ends "Better: rebuild it with a chart of whole paths." A search of every public file (notebook text and outputs, markdown, modules, tests, tools, cards) for that branch name, the other branch, commit-like hashes, `_sol`, `fm_labs`, instructor or private notes finds nothing. The removed sentence is verbatim in `Day6_private_notes.md` under "Finding E15" |
| S2 | Slack real in total but hidden and after lunch | **Fixed** | Notebook 9 is restated as 61 minutes (30 + 31) with no cell changed; the 10 minutes show as time in hand (9 at 14:51, 15 at 16:30). The private notes now give the real slack by block (5, 2, 9, 10), say the 10:23 time belongs to block 2, name 11:07 and 11:29 as the clock checks, and split the cut list into morning (12 minutes) and afternoon (8). The run sheet has an addendum (section 10) that says the same. Sums checked in section 4 |
| S3 | Notebook 3 said participants "typed" and "wrote" the function on Day 1 | **Fixed** | Cells 0, 6 and 12: "you met the Black-Scholes formula as a function", "you used `black_scholes_call(...)`", "Code written for the Day 1 function therefore runs unchanged", "Day 1 called `norm.cdf` and moved on". A search of all public text for "you wrote / typed / built / coded ... on Day n" leaves two sentences, both about the Day 3 curve ("the yield curve you built on Day 3", "the curve you bootstrapped on Day 3"); Day 3's Part A has participants bootstrap a curve (its notebook 5, hands-on and section 6), so both are true |
| M1 | Notebook 9 cell 32, restart advice | **Fixed** | "run the notebook again from the top as far as section 4, which takes about ten seconds". Measured: all the code of Part A runs in 8.3 seconds, so sections 1 to 4 take less |
| M2 | Notebook 8 cell 7 reworded beyond the brief | **Fixed** | `HEAD` wording restored ("they are not how the numbers are spoken"); the cell now matches `HEAD` |
| M3 | Notebook 6 cell 13, "as you saw in notebook 3, section 5" | **Fixed** | "as notebook 3, section 5, says" |
| M4 | Notebook 6 cell 32 quotes counts that only G1 prints | **Fixed** | "The five expiries with merged series (G1 finds them)" |
| M5 | Notebook 3 section 3 heading "in ten minutes" | **Fixed** | "3. The normal distribution, briefly". No pointer in the repository used the old heading (`tools/check_pointers.py`: 1,051 pointers, none to look at) |
| M6 | "(optional, harder)" and "Exercise n (optional)" | **Fixed** | Six headings, one each in notebooks 1, 2, 3, 4, 5 and 7, now "(harder)"; notebook 8's three are "Exercise n". Each still carries the line "Optional: nothing later in the course depends on this", so the boxes of notebooks 4 and 7 that speak of parts "marked optional" stay true |
| M7 | Three "deleted" phrases in `CONTENT_REVIEW.md` | **Fixed** as suggested | The three phrases are gone and are verbatim in the private notes. See N5 for what is left |
| M8 | Tag `v1.0.0` stated publicly as an owner item | **Fixed** | `CONTENT_REVIEW.md`, README and notebook 7 cell 16 now say only what happens without the package. The removed sentences are in the private notes, and the item is under "Owner to confirm" there |
| M9 | Plan not pointing to the amended run sheet | **Fixed in B.5, D (lab), E.8 and F**; see N4 for B.6 | One line each: "Amended by `course_review/run_sheets/Day6_run_sheet.md` and its addendum, which win where they differ" |
| M10 | No "last tested" line | **Fixed** | README: "Last tested on 24 December 2026 with Python 3.13, numpy 2.5, scipy 1.18 and scikit-learn 1.10.0", which is what my fresh venv resolved to |
| M11 | `git add -A` in the capstone would commit the lab | **Fixed** | `.gitignore` has `*_lab[0-9]*.ipynb`. Tested in an empty repository with this `.gitignore`: `FM_options_lab01.ipynb` is ignored, ordinary notebooks are not. The README says "Git ignores it there, so your answers are not committed by accident"; the private notes list it as an owner choice with the way to undo it. The pattern names nothing private |
| M12 | Three hands-on budgets a minute short | No change needed | As round 1: counted in the timing |
| M13 | Capstone step budgets tight | No change needed | The 15 minutes at 16:30 cover it; the notes say so |
| M14 | `fm_labs/README.md` and `test*.txt` not updated | **Open**, outside this day's files | Unchanged |
| M15 | Stray "Using AI on this" heading in notebook 2, Part B | **Fixed** | The heading cell is gone (107 cells became 106); its content is the last sentence of G7 and names the session file, which exists |

## 3. New problems

| ID | Severity | File and location | Evidence | Suggested fix |
|---|---|---|---|---|
| N1 | Should fix | `6_implied_volatility.ipynb` cell 24 (Part A, section 2, the deliberate `ValueError`), stored traceback | The stored output reads `File /home/user/FM_options/black_scholes.py:288, in implied_volatility(...)`. At `HEAD` and in the round 1 copy the same line reads `File /workspaces/FM_options/black_scholes.py:288`. It is the only machine path in any public file (search for `/home/`, `/tmp/`, `/root/`, `/Users/`, `scratchpad`, `/workspaces/` over all text and outputs). The fix round re-executed the notebook in place; nothing else in the cell changed (same error text, same line numbers). The refit brief says deliberate error cells must not show machine paths. Not a secret: the path holds no name | Put the one string back to `/workspaces/FM_options/black_scholes.py` in the stored traceback (what a Codespace shows), or re-execute the notebook from a folder with that path. Do not re-run in `/home/user` afterwards |
| N2 | Minor | Notebooks 2 (cell 71), 4 (cell 42), 5 (cells 38, 73), 9 (cells 34, 63, 66, 68) | In these eight code cells the printed text is now stored as two to four consecutive `stream` outputs where round 1 had one (a timing effect of the re-execution). The joined text is identical to round 1 and to a fresh run, and it renders the same. The only cost is noise in `git diff` | Leave, or merge consecutive `stdout` outputs when N1 is fixed |
| N3 | Minor | `CONTENT_REVIEW.md` lines 11, 35 and 103 | "1 is for the owner to confirm"; "E21, Owner to confirm: The spreadsheet was deleted with the archive. Whether it is still wanted for a lecture is not known"; and the same again in the list of open items. An owner item in a public file, of the same kind as M8, which was fixed. It predates this round (`HEAD` has it as status "Owner") and round 1 did not list it. The private instructor notes already hold it | Status "Not applicable to this version" with "The spreadsheet is not part of this repository", count "68 done or not applicable", and drop the bullet at line 103 |
| N4 | Minor | `FM_intro/course_review/DELIVERY_PLAN.md` line 859, B.6 totals, row "6 Options, ML, AI" | Still the plan's first numbers (lab 25, AI 40, machine learning 65, buffer 29, total 361) against the run sheet's 30, 44, 61, 36 and 390. B.5, D, E.8 and F now point to the run sheet; B.6 does not | One line under the B.6 table: "Day 6: see `run_sheets/Day6_run_sheet.md`, section 10" |
| N5 | Minor | `CONTENT_REVIEW.md` status table, rows E15 to E18, E21, G16, S6, P12, P13, X12, D5 | "The archive was deleted" ten times, and line 7 "replacing the two old notebooks, the `archive/` folder and `.vscode/`". They name a folder, not a lab, tutorial or solution file, and no commit or branch, so ruling c is met. It is the same residue as Day 3's N6: it tells a reader that earlier files existed | Leave, or write "Not carried into this version" |

Nothing wrong was found in the finance, the mathematics, the product statements, the lab and its
solution, the tests or the two tools.

## 4. Timing

### 4.1 What changed, and whether the four sources agree

No Part A cell was added, removed or moved in the fix round (cell-by-cell comparison with the round 1
copy: section 6 below), so the content to be taught is the same as in round 1. What changed is the
budget for notebook 9 and the clock after 14:21.

| Check | Result |
|---|---|
| README run sheet, block sums | Block 1: 15 + 31 + 4 + 8 + 8 + 13 + 4 + 7 = 90. Block 2: 16 + 6 + 14 + 8 + 10 + 13 + 3 + 30 + 5 = 105. Block 3: 16 + 6 + 21 + 3 + 5 + 30 + 9 = 90. Block 4: 31 + 44 + 15 = 90. Close 15. Day 390 |
| "In class today" boxes | 51, 17, 44, 26, 49, 61, 44 = 292. Notebook 9: 6 + 24 = 30 to 14:51, then 7 + 8 + 5 + 11 = 31 to 15:46. AI session: 15:46, 15:48, 16:13, 16:15, 16:25, ends 16:30 |
| README contents table | Same seven numbers; notebook 9 is 61 |
| Private notes | Run sheet rows equal the README's; machine learning table 6, 5, 5, 9, 5 then 7, 8, 5, 3, 8; "L 6, W 19, H 5" = 30 and "W 12, H 8, L 11" = 31; day summary 30 + 45 + 107 + 37 + 30 + 61 + 44 + 36 = 390 |
| Amended run sheet, section 10 | Same clock; totals O 30, L 45, W 107, H 37, LAB 30, ML 61, AI 44, B 36 = 390 |
| Lab's own table | 11:55, 3 + 11 + 9 + 7 = 30, unchanged |
| Old times left anywhere | None: no 15:51, 14:26, 14:56, 16:35, 15:53, 16:18, 15:23, 15:31, 15:37, 15:41 or "71 minutes" in any public file, in the notes or in the lab |
| References | `tools/check_pointers.py`: 1,051 pointers, 0 to look at. Its two "other days, not checked" lines are false alarms: both point inside this repository |

### 4.2 Real slack

Pace as in `DAY3_refit_verify2.md` and round 1: walk-through 0.8 minute a code cell, plus 0.5 for a
cell of 20 lines or more, 0.5 for a deliberate error, 1.5 for each "Predict the output", 1 minute per
350 words; lecture 0.4 minute a cell, 1 minute per 250 words, 1 minute a prediction; 1.5 minutes to
open each notebook; hands-on steps estimated one by one for three quarters of the room. I ran the
counting script again on the fixed notebooks: every section's cell and prediction counts are the same
as in round 1, and the word counts moved by a few words only.

| Block | Clock | Available | Content at my pace | Real slack | Shown on the run sheet |
|---|---|---|---|---|---|
| 1 | 09:15 to 10:30 | 75 | 69.6 | 5.4 | 7 |
| 2 | 10:45 to 12:30 | 105 | 103.4 | 1.6 | 5 |
| 3 | 13:30 to 15:00 | 90 | 51.4 (notebook 6) + 30 (notebook 9, sections 1 to 5) | 8.6 | 9 |
| 4 | 15:15 to 16:45 | 90 | 31 (notebook 9, sections 6 to 10) + 49 (AI session) | 10.0 | 15 |
| Day | | 360 | 334.4 | **25.6** | 36 |

- **Real slack is about 25 minutes** (range 16 to 35: 35 if notebook 9 goes at the bare pace
  formula, 51 minutes; 16 if it takes ten minutes more than its new budget). That meets ruling f.
  **No content has to move.** The run sheet's 36 is higher than the real figure because the capstone
  is likely to take about 5 of the last 15 minutes and the morning slots are a minute or two tight;
  the private notes now say exactly this.
- **The morning is still the tight half** (7 minutes of real slack before lunch, 1.6 of it in the
  block that ends with the lab). This is now managed and not hidden: the notes give the 10:23 time to
  block 2, two clock checks and a 12-minute morning cut list. I have no further recommendation.
- **Passive stretches.** Unchanged from round 1. The longest stretch with nothing typed is 09:15 to
  09:46 (31 minutes, with two predictions, participants running cells for 23 of them): at the limit
  of "about 30", not over. Others: 11:29 to 11:52 (23), 13:52 to 14:13 (21), 15:30 to 15:46 (16,
  ending with two questions answered aloud). No lecture segment is longer than 14 minutes.
- **Overloaded slots.** Notebook 3 sections 5 to 7 (15.3 in 14) and the lab (31 in 30), as before; the
  notes name both.
- **Outcomes.** All five are delivered in class and each is practised by a typed step, as in round 1.
- **Cut list.** The cuts are the ones tested in round 1 (same cells), reordered by half-day. Their
  minutes add up as the notes say: morning 2 + 3 + 7 = 12, afternoon 2 + 4 + 2 = 8. The numbers
  quoted with them (0.375, 13.80% against 12.57%) are in the notebooks' outputs.

## 5. What was run in this round

1. **Every notebook, whole and as Part A alone,** from a fresh kernel with the fresh venv: 10 whole
   runs and 10 runs of the copy cut at the Part B heading (the seven files that have one; the three
   extension notebooks whole), all exit 0. Notebook 9: about 35 seconds whole and 11 seconds for Part
   A through nbconvert on a CPU. `tools/check_in_class_path.py` on a copy: all "ok".
2. **Stored against fresh outputs,** stream text joined and image bytes hashed: no difference in any
   code cell of notebooks 1 to 6, 8 and 9. Notebook 7 differs only without the Day 3 package (flat-rate
   path); with the package installed it is identical in all 23 code cells. The AI session differs only
   in the folder name my copy sits in and in pytest's timing. The tracebacks of the deliberate errors
   are identical apart from the path (N1).
3. **Collapsed solutions.** Every Python block inside a `<details>` cell inserted after its cell and
   run: 59 blocks whole and 30 in the Part A copies (same counts as round 1). All exit 0, except
   notebook 7, where without the package the package-only solutions stop, and with the package the
   one error is the intended `ValueError` ("T = 6 is beyond the last curve node"); every other
   injected cell there runs. Inserting the solutions changes the output of no original cell.
4. **Fix-round changes, cell by cell.** The working tree against the round 1 copy
   (`scripts/celldiff.py`): 20 changed markdown cells and one removed, all listed in section 2; no
   code cell's source changed; outputs changed only as in N1 and N2. `README.md`, `CONTENT_REVIEW.md`,
   `.gitignore`, the two private files and the run sheet were diffed line by line.
5. **Independent recomputation** with formulas of my own, no course module: standard call 10.4506 and
   put 5.5735; the Day 1 option 13.3465 with delta 0.727897 (and by a bump); vega per point 0.3757;
   `p` = 0.504237, put 4.7158, both sides of parity 4.8771; implied volatility of 12.00 is 24.11%;
   the floor 104.88 for a share at 200; and for the lab 5.9885 with delta 0.4816, the five strikes
   24.5888, 16.6994, 10.4506, 6.0401, 3.2475, the Monte Carlo values 5.9287 (0.1072), the strike table
   and its standard errors, 10.4591, 0.2133, 0.2059, 10.4577, 5.5802, 4.8775, 0.0903, and the
   after-class tables. All agree with the stored outputs and the check cells' constants.
6. **Notebook 9.** Part A run cell by cell outside Jupyter with the fixed seed: 1,249 parameters, 156
   passes, loss 312.98 to 0.0030, 82.5% of test errors under 0.10, largest 1.46; 65.69, 81.35, 83.24,
   83.46 for shares at 160, 175, 180 and 200. Stored outputs equal fresh outputs, and no prose changed
   except the box and cell 32, so round 1's sentence-by-sentence check of the prose stands.
   **Bridge to language models (section 10), read again:** accurate and modest. It names what is
   shared (parameters, a loss, training on examples; tokens; a probability for every next token;
   sampling and repeating), what differs (scale, construction, data, further training on judged
   answers), why output can be fluent and wrong (likely is rewarded, true is not checked), and where
   the comparison stops (wider coverage; tools that check against something outside the model). It
   gives no size, names no product and does not say a language model is "just" this network.
7. **AI session.** The capstone files are byte-identical to round 1. The card tests on the course's
   own versions pass (3 of 3 for each card); with no function all three fail; the planted faults give
   the same pattern as round 1 (card 1 without the exercise test fails checks 1 and 3; without the
   test at the first node it passes all three, as Part B says; card 2 as a call fails 1, with no bound
   check fails 2; card 3 final price only gives 5.3082 and fails 1 and 3). The script for this wrote
   its scratch files into the round 1 scratch folder, not into either repository.
8. **Lab.** Participant file as handed out: runs top to bottom, four "not finished yet", no error, no
   stored output, no `<details>`, no solution code (146 of the solution's 207 code lines are absent,
   the rest are the scaffolds and check cells). Solution: runs; stored equals fresh. Both are
   byte-identical to round 1. It needs only notebook 5 Part A and notebooks 1 and 3 Part A.
9. **Tests and names.** `python -m pytest`: 162 passed and 27 skipped without the Day 3 package; 189
   passed with it. Public names of the five modules equal `HEAD`; `binomial.py`, `monte_carlo.py` and
   `option_chain.py` are byte-identical to `HEAD`; the other two and the tests differ only in "week"
   to "Day" wording (diff read in full).
10. **Hygiene.** nbformat 4.5 valid for the ten notebooks and both lab files; unique cell ids;
    execution counts in order; kernelspec `python3`. No em or en dash in any public file, the lab or
    the private notes. No key-like string. Machine paths: N1 only. Files over 1 MB: the option chain
    CSV only, as at `HEAD`. US spelling: none in prose (`color`, `center`, `optimize` are code;
    `CONTENT_REVIEW.md` quotes old text). "Week" survives only as a length of time and in the quoted
    findings. No cache folder, checkpoint or stray file in the repository. No lab, solution or
    instructor file in the public repository; the README says nothing about instructor notes or owner
    decisions. There is no assessment file in this repository.
11. **Headings and structure.** Exactly `# Part A: In class` and
    `# Part B: Going further (after class)` in the seven files that have them; sections 1..n and
    G1..Gn without gaps; "Your turn (in class)", "Recap", "Your turn (after class)", "Next" in order.
12. **Cross-day pointers.** The changed sentences were read. No public sentence gives a section or
    notebook number in another day's repository; Day 3 notebooks are named by their final names
    (`1_rates_discount_factors_and_forwards`, `4_the_zero_curve_class`,
    `5_bootstrapping_a_zero_curve`). `data/README.md` points to "Terms of use" in Day 3's data README,
    which exists there.
13. **`CONTENT_REVIEW.md` status table.** 30 rows checked by opening the named section and searching
    it for the thing claimed (E1, E2, E3, E6, E9, E12, E13, E14, E19, E20, G2, G3, G5, G6, G7, G9,
    G10, G11, G14, G15, S2, S4, P1, P5, P7, P8, P9, X9, D5, D9): every status and location is right.
    Counts: 70 findings, 67 done, 2 done differently (E17, G16), 1 for the owner (E21, see N3);
    exercise counts in P1 are right (6, then five each for notebooks 2 to 7, three each for 8 and 9).
    The new paragraph about the independent verification is accurate.
14. **Private files.** `Day6_INSTRUCTOR_NOTES.md` is marked private, agrees with the README run sheet
    row by row, and the numbers I spot-checked in it agree with the outputs (162 and 27; 0.727897; 4.7158;
    24.11%; 14.0%; 0.0589; 83.46 against 104.88; 0.375). `Day6_private_notes.md` holds the three new
    groups of removed text.

### Product statements against current documentation (fetched 24 December 2026)

| Statement in the session or notes | Source | Result |
|---|---|---|
| Ask, Plan and Agent, chosen from the agents dropdown at the bottom of the chat view | GitHub Docs, "Asking GitHub Copilot questions in your IDE" | Confirmed: "use the agents dropdown at the bottom of the chat view" |
| Manual (default), Assisted, Allow all; Allow all "skips the ordinary confirmations, including for destructive actions" | Visual Studio Code Docs, "Approvals and permissions" | Confirmed, including "Manual doesn't mean that every command prompts", with which the notebook's "read each request before you approve it" is consistent |
| `.github/copilot-instructions.md`; "a request, not a lock" | GitHub Docs, "Adding repository custom instructions" | Path confirmed. The page does not promise that instructions are obeyed, so "a request, not a lock" is a fair reading |

Nothing is invented; what a subscription does with prompts stays "for your instructor to confirm";
section 6 gives both fallbacks without Copilot.

## 6. Content account

- **Against round 1:** 20 markdown cells differ, all in section 2 above; one cell was removed (the
  two-line "Using AI on this" in notebook 2, whose content is now in the cell before it). No code
  cell's source differs. Notebook cell counts: 107, 106, 104, 80, 94, 107, 59, 94, 80, and 29.
- **Against `HEAD`** (`scripts/match.py`, all 701 cells of the eight `HEAD` notebooks matched against
  every cell of the ten new files): 465 identical, 184 near (ratio 0.9 or more), 49 changed, 3 below
  0.6. The three are the rewritten "Next" cells of notebooks 6 and 8, as in round 1, and the title
  cell of notebook 3, which fell from just above to exactly 0.60 because of the S3 rewording; it is
  present as cell 0. **Nothing was cut.**
- Round 1's sentence-level reading of the differences from `HEAD` was not repeated for unchanged
  cells; for the 20 changed cells it was.

## 7. What I did not check

- A real Codespace, GitHub Copilot itself, how long a delegation takes, and whether Git in a new
  Codespace commits without asking for a name.
- Notebook 9's digits on another machine or with other library versions.
- The times with a class. The pace is the Day 3 verifier's; the hands-on estimates are judgements.
- The live download in notebook 4; the `pip install ...@v1.0.0` line (the tag does not exist).
- The planted-fault test of `tools/check_pointers.py` and the tests of the cut list were not
  repeated: the tool and the cells concerned are unchanged since round 1.
- The sentence-by-sentence reading of notebook 9's prose against its outputs was not repeated in
  full (unchanged cells, identical outputs); the bridge section and the recap were read again.
- The public history of the repository, other days' repositories beyond the facts cited, and
  `fm_labs` beyond the two lab files and the two Day 6 instructor files.

## 8. Defects attributable to the builders, by group (this round)

| Group | Blocker | Should fix | Minor |
|---|---|---|---|
| Notebooks 1 to 3 | 0 | 0 | 0 |
| Notebooks 5 and 6 | 0 | 0 | 0 |
| Notebooks 4, 7, 8 | 0 | 0 | 0 |
| Notebook 9 | 0 | 0 | 0 |
| AI session | 0 | 0 | 0 |
| Fix round and assembler (re-execution in place, `CONTENT_REVIEW.md`) | 0 | 1 (N1) | 3 (N2, N3, N5) |
| Design (plan), not a builder | 0 | 0 | 1 (N4) |
| Carried over, outside this day's files | 0 | 0 | 1 (M14) |

Builders' totals for this round: 0 Blocker, 1 Should fix, 3 Minor. The lab and its solution, the
tests, the two tools and every teaching cell have no defect.
