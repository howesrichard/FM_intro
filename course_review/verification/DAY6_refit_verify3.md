# Day 6 refit (FM_options, Day 6 Lab 1, `fm_labs/instructor/Day6_*`): independent verification 3

Verifier: independent, wrote none of the material. Date: 24 December 2026. This is the confirming
check after the second fix round (the one that followed `DAY6_refit_verify2.md`). Nothing in
`/home/user/FM_options` or `/home/user/fm_labs` was edited, staged or committed: a SHA-256 of every
file of the public working tree and of the four Day 6 files in `fm_labs`, taken before and after my
work, is identical (47 files); `git status` of both repositories is unchanged; `HEAD` is still
`cff37b5`; no cache folder or checkpoint was left behind. All work was done on copies in
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/day6_refit_r3/` (`new` = working tree, `head` =
`git archive HEAD`, `labs`, `yc_copy` = `FM_yield_curve` at `HEAD`) with a fresh venv from the copy's
`requirements.txt` plus jupyter, nbconvert, ipykernel and pytest (Python 3.13.18, numpy 2.5.5, scipy
1.18.1, pandas 3.1.2, matplotlib 3.11.2, scikit-learn 1.10.0, pytest 9.2.0).

## 1. Verdict

- **No Blocker. No Should fix.** Everything runs, whole and as Part A alone. Stored outputs equal
  fresh outputs. Every collapsed solution runs. No verified content was lost. No lab, solution or
  instructor note is public, and no public file names a solution file, a branch or a commit. No
  secret. The day fits with about 25 minutes of real slack.
- **All five items of round 2 are fixed** (N1 to N5), with no regression.
- **Three Minor items are new in this report** (P1 to P3 below). None was introduced by the fix
  round: two were there since the build and not reported before, one is a product detail that the plan
  recorded without its qualification. One Minor item is carried over and lies outside this day's files
  (M14).
- **Safe to commit as it stands.**

| Severity | New in this round | Open from earlier rounds |
|---|---|---|
| Blocker | 0 | 0 |
| Should fix | 0 | 0 |
| Minor | 3 (P1 to P3) | 1 (M14, outside this day's files) |

## 2. What the second fix round changed, and round 2's items

Compared with my predecessor's round 2 copy, cell by cell and file by file: six public files differ
(`2_binomial_model`, `4_simulating_share_prices`, `5_monte_carlo_pricing`, `6_implied_volatility`,
`9_machine_learning_prices_an_option`, `CONTENT_REVIEW.md`), plus `Day6_private_notes.md` (26 lines
appended, nothing else), the run sheet (section 11 added) and one line of the delivery plan.
**No cell's source changed in any notebook**, no cell was added or removed, no metadata or execution
count changed. The README, the AI session and its files, the modules, the tests, the tools, the lab,
its solution and `Day6_INSTRUCTOR_NOTES.md` are byte-identical to round 2.

| ID | Round 2 item | Status | Evidence |
|---|---|---|---|
| N1 | Build machine's path in the stored traceback of notebook 6, cell 24 | **Fixed** | The line reads `File /workspaces/FM_options/black_scholes.py:288, in implied_volatility(...)`, the same as at `HEAD`. It is the only difference in that cell from round 2 (one string). Line 288 of `black_scholes.py` is the `raise` shown. A search of every public file and every stored output for `/home/`, `/tmp/`, `/root/`, `/Users/`, `scratchpad` and `/workspaces/` finds this one Codespace path and nothing else. A fresh run reproduces the traceback exactly apart from the folder |
| N2 | Printed text stored as several consecutive `stream` outputs in eight cells | **Fixed** | Notebooks 2 (cell 71), 4 (42), 5 (38, 73) and 9 (34, 63, 66, 68) now hold one `stream` output each. The joined text is identical to round 2 and to a fresh run. No cell in any public notebook has two consecutive `stream` outputs of the same name. The notebooks were edited, not re-executed: every other output is byte-identical to round 2 |
| N3 | Owner item E21 in the public `CONTENT_REVIEW.md` | **Fixed** | E21 is "Not applicable to this version: The spreadsheet is not part of this repository"; the count line reads "67 are done, 2 are done differently, 1 is not applicable to this version and none is not done"; the bullet in "Not done, or done differently" is gone; D5 no longer points to E21. A count of the table gives 70 rows: 67 Done, 2 Done differently, 1 Not applicable. A search of the public tree for "owner to", "for the owner", "Owner" finds nothing. The item is in the private notes (number 4) and under "Owner to confirm" in the instructor notes |
| N4 | Delivery plan B.6 totals not pointing to the amended run sheet | **Fixed** | Line 862 of `DELIVERY_PLAN.md`: "Day 6 was amended by `course_review/run_sheets/Day6_run_sheet.md`, section 10, which wins where it differs from the row above." B.5, D, E.8 and F keep their pointers. The run sheet has a section 11 that records this round and says that no time, budget or cut order changes; that is true (section 4) |
| N5 | "The archive was deleted" ten times in the status table | **Fixed** | The rows E15 to E18, G16, S6, P12, P13, X12 and D5, line 7 and the E17/G16 bullet now say "Not carried into this version" or "not part of this version". All 15 removed or changed lines are in `Day6_private_notes.md` word for word (each tested as a substring). See P3 for the small residue |
| M14 | `fm_labs/README.md` and `test*.txt` not updated | **Open**, outside this day's files | Unchanged: the README still describes "FM Intro Labs" only; `test.txt`, `test2.txt`, `test3.txt` are still there |

## 3. Problems found in this round

| ID | Severity | File and location | Evidence | Suggested fix |
|---|---|---|---|---|
| P1 | Minor | `ai_session/AI_5_capstone_and_responsible_use.ipynb` cell 12 (step 4): "Stay on the default permission level, **Manual** ... Do not choose **Allow all**"; `Day6_INSTRUCTOR_NOTES.md`, "To confirm: GitHub Copilot" | The Visual Studio Code page "Manage approvals and permissions" (fetched 24 December 2026) confirms Manual (default), Assisted and Allow all, and the wording about destructive actions. The same page says these names belong to Copilot sessions, and that the deprecated "Local harness" (to be removed in February 2027) labels its levels "Default permissions", "Allow all" and "Autopilot (Preview)". A participant whose chat runs on that harness will not find a level called Manual. Plan E.1 recorded the three names without this qualification, so the builders followed the plan. The instruction still works ("stay on the default", "do not choose Allow all" hold under both sets of names) | No change needed before commit. Add one row to the private "Instructor to confirm" table: which set of level names the participants see. Optionally, in the notebook: "Stay on the default permission level (**Manual**, or **Default permissions** in some set-ups)" |
| P2 | Minor | `README.md` run sheet, row 14:16; notebook 6 "In class today" box | The README gives 5 minutes at 14:16 to "What the smile says, and what is after class", located at "Notebook 6, section 7". The box of notebook 6 gives section 7 three minutes (14:16), sums to 49, and has no row for 14:19; the README contents table also says 49. Summed from the README run sheet, notebook 6 has 51. The other 2 minutes are the pointers to after-class material, which only the private notes show as their own row (14:19, 2 minutes, in the afternoon cut list). Nothing is wrong with the clock: block 3 sums to 90 either way. Present since the build; not reported in rounds 1 and 2 | Leave, or add a last row to the box of notebook 6: "14:19, 2, What is after class, Lecture" (the contents table then stays at 49 with a note, or becomes 51 and the ten files 294). Not worth a re-execution |
| P3 | Minor | `CONTENT_REVIEW.md` line 52 (status table, G17) and lines 338 and 349 (kept finding text) | G17: "NB2 and NB5 G4 cover what the archive lacked." Lines 338 and 349 are the review's own words from before the rebuild ("if the folder is deleted", "(a) Delete the folder"). They name a folder and two old notebooks of the pre-review version, which were teaching notebooks and not labs, tutorials or solutions, and no branch or commit. Ruling c is met. This is the residue of N5: it still tells a reader that earlier files existed | Leave. If wanted, G17: "NB2 and NB5 G4 cover these topics" |
| M14 | Minor (carried, outside this day's files) | `/home/user/fm_labs/README.md`, `test.txt`, `test2.txt`, `test3.txt` | See section 2 | With the other `fm_labs` edits of plan G.1 |

Nothing wrong was found in the finance, the mathematics, the machine learning notebook, the lab and
its solution, the tests or the tools.

## 4. Timing

### 4.1 The four sources agree

No Part A cell and no time changed in this round, so the content to be taught is that of round 2.
Checked again from the files themselves:

| Check | Result |
|---|---|
| README run sheet, block sums | Block 1: 31 + 4 + 8 + 8 + 13 + 4 + 7 = 75 after the 15-minute opening. Block 2: 16 + 6 + 14 + 8 + 10 + 13 + 3 + 30 + 5 = 105. Block 3: 16 + 6 + 21 + 3 + 5 + 30 + 9 = 90. Block 4: 31 + 44 + 15 = 90. Close 15. Day 390 with the opening |
| "In class today" boxes | 51, 17, 44, 26, 49, 61, 44 = 292, each box's rows on the README's clock times (notebook 6: see P2) |
| README contents table | The same seven numbers |
| Private instructor notes | Run sheet rows equal the README's, with 14:16 split into 3 + 2; day summary 30 + 45 + 107 + 37 + 30 + 61 + 44 + 36 = 390; lab table 3 + 11 + 9 + 7 = 30; machine learning table on the box's times; AI session 2 + 25 + 2 + 10 + 5 = 44 |
| Lab's own table | 11:55, 3 + 11 + 9 + 7 = 30 |
| Amended run sheet, sections 10 and 11 | Same clock and totals; section 11 changes nothing |
| References | `tools/check_pointers.py` on a copy: 1,051 pointers checked, 0 to look at. Its two "other days, not checked" lines (notebook 3 cell 8, notebook 8 cell 14) both point inside this repository. Every link in the README resolves to a file that exists |

### 4.2 Real slack: about 25 minutes, so nothing has to move

Pace as in `DAY3_refit_verify2.md`: walk-through 0.8 minute a code cell, plus 0.5 for a cell of 20
lines or more, 0.5 for a deliberate error, 1.5 for each "Predict the output", 1 minute per 350 words;
lecture 0.4 minute a cell, 1 minute per 250 words, 1 minute a prediction; 1.5 minutes to open each
notebook; hands-on steps one minute over their budget where the budget is 4 minutes or less in the
text of the step. I ran the counting again on the present notebooks and added the sections up myself.

| Block | Clock | Available | Content at this pace (my recount) | Real slack (round 2's figure) | Shown on the run sheet |
|---|---|---|---|---|---|
| 1 | 09:15 to 10:30 | 75 | 70 to 72 (notebook 1: 30.7 + 5 + 7.7 + 9; notebook 2: 13 to 15 + 5; recaps 1) | 3 to 5 (5.4) | 7 |
| 2 | 10:45 to 12:30 | 105 | 102.8 (notebook 3: 16.4 + 7 + 14.8 + 7.6; notebook 5: 9.2 + 12 + 3.5; lab 31; recaps 1.3) | 2.2 (1.6) | 5 |
| 3 | 13:30 to 15:00 | 90 | 50.8 (notebook 6: 16.8 + 6.5 + 21.2 + 3.3 + 3) + 30 (notebook 9, sections 1 to 5, at its budget; 20 by the bare formula) | 9.2 (8.6) | 9 |
| 4 | 15:15 to 16:45 | 90 | 31 (notebook 9, sections 6 to 10, at its budget; 24 by the bare formula) + 49 (AI session, capstone 5 over) | 10 (10.0) | 15 |
| Day | | 360 | 335 to 337 | **23 to 26, say 25** | 36 |

- **Real slack is about 25 minutes**, which meets ruling f (at least 20). The range is the same as in
  round 2: about 35 if notebook 9 goes at the bare formula, about 16 if it takes ten minutes more than
  its budget. **No recommendation to move content.**
- **The morning is the tight half** (5 to 8 minutes of real slack before lunch, about 2 of it in the
  block that ends with the lab). The private notes say so, give the 10:23 minutes to block 2, name
  two clock checks (11:07 and 11:29) and a 12-minute morning cut list (2 + 3 + 7). That is adequate.
- **Passive stretches.** The longest stretch with nothing typed is 09:15 to 09:46 (31 minutes, with
  two predictions taken as a show of hands, and participants running cells for 23 of the 31): at the
  limit of "about 30", not over it. The others: 11:29 to 11:52 (23), 13:52 to 14:13 (21), 15:30 to
  15:46 (16, ending with two questions answered aloud). No lecture segment is longer than 14 minutes.
- **Overloaded slots.** Notebook 3, sections 5 to 7 (14.8 in 14), notebook 6, sections 1 and 2 (16.8
  in 16) and the lab (31 in 30). Each is under a minute or one minute over; the notes name the first
  and the last.
- **Outcomes.** All five are delivered in class and each is practised by a typed step: 1 (notebook 1,
  the protective put and exercise 1), 2 (notebook 2's put with `p`; notebook 3, exercise 1 and the
  delta), 3 (notebook 5's own seed; the lab), 4 (notebook 6, exercise 1 and the reading of the smile),
  5 (notebook 9's three hands-on steps and the two closing questions).

## 5. What was run in this round

1. **Every notebook, whole and as Part A alone**, from a fresh kernel in the fresh venv, with
   matplotlib's packaged settings: 10 whole runs and 10 runs of the copy cut at the Part B heading
   (seven files have one; notebooks 4, 7 and 8 are whole extension notebooks), all exit 0.
   `tools/check_in_class_path.py` on a copy: all "ok".
2. **Stored against fresh outputs**, stream text joined, images hashed, tracebacks compared with
   colour codes removed: no difference in any code cell of notebooks 1 to 5, 8 and 9. Notebook 6
   differs only in the folder of the one traceback. Notebook 7 differs only without the Day 3 modules
   (flat-rate path); with `FM_yield_curve` at `HEAD` on the path it is identical in all 23 code cells.
   The AI session differs only in the printed folder name and pytest's timing. Execution counts run 1
   to n in all ten files.
3. **Collapsed solutions.** Every Python block inside a `<details>` cell inserted after its cell and
   run: 59 blocks whole and 30 in the Part A copies, all executed without error, except notebook 7,
   where the blocks need the Day 3 modules; with them, four run and the fifth stops on the intended
   `ValueError` ("T = 6 is beyond the last curve node"). Inserting the solutions changes the output of
   no original cell.
4. **Independent recomputation** with my own formulas (`math.erf`, no course module): standard call
   10.4506 and put 5.5735; protective put floor -12.31 (put at 90 costs 2.3101); parity values 23.9016
   and -14.1475, the put parity requires 17.3975, dear by 0.6025, 114.1475 lent; one-step tree `p` =
   0.504237, call 9.5929, put 4.7158, both sides 4.8771, the analyst's 15.2197; the Day 1 option
   13.3465 with delta 0.727897; notebook 3 exercise 1 (call delta 0.3926); vega 0.375 a point; the
   implied volatility of 12.00 is 24.11%; notebook 6 exercise 1 prices 14.8807 and 3.5408; the floor
   104.88 for a share at 200, 4.88 and 18.13 for the other two cases, and the formula prices 29.20 and
   25.21. All agree with the stored outputs and the solutions' text.
5. **Notebook 9 (machine learning).**
   - Fixed seed: Part A run cell by cell outside Jupyter reproduces 1,249 parameters, 156 passes, loss
     312.98 to 0.0030, line errors 5.400 and 5.406, 14.0% negative, network errors 0.0577 and 0.0589,
     82.5% under 0.10, largest 1.46, standard call 10.5137; section 6's six rows; 4.3%, -0.26, 2.2%,
     0.0074; 0.0541, 0.0802, 1.76, 3e-14. Stored equals fresh in all 29 code cells of the whole file.
   - Run time on a CPU: Part A's code 8.4 seconds; the whole notebook about 35 seconds through
     nbconvert. Under a minute.
   - Prose against outputs, read sentence by sentence in Part A: every number quoted is in an output.
     Arithmetic checked: 160 + 1,056 + 33 = 1,249; 156 passes of 100 batches of 200 examples = 15,600
     adjustments; the loss fell by a factor of about 100,000; "half the average squared error plus a
     small penalty" is scikit-learn's loss; tanh(-1.378) = -0.880; mean absolute noise 0.797 for a
     standard deviation of 1; 0.963 to 2.203 is "more than doubles"; the misses 1.26 and 3.88; "never
     by as much as 1 cent" (0.0074). The claim that by a share price of 200 "almost every unit in the
     second layer has reached a flat part" was measured: 31 of 32 second-layer units have an output
     beyond 0.95 in size at 200 (25 at 100), and the network's price is 76.79, 81.35, 83.24, 83.60,
     83.46 at 170, 175, 180, 190, 200, so "from about 175 it goes flat" is right.
   - The three hands-on solutions print 19.8756; 16.3821, 16.3655, +0.0166; and the five-row table
     (65.69, 83.24, 83.46, 27.94, 21.33). They use only `X_train`, `black_scholes_call`,
     `network.predict` with a list inside a list (shown in section 5) and the floor from notebook 6.
   - **Bridge to language models (section 10): accurate and modest.** It follows plan F.4 point by
     point: the same ingredients; tokens; a probability for every next token and a loss that is high
     when the actual next token got a low probability; sampling and repeating; what differs (scale,
     construction, data, further training on judged answers); why likely is not the same as true; and
     where the comparison stops (wider coverage; tools that check against something outside the
     model). It gives no size, names no product, and does not say that a language model is "just" this
     network.
6. **AI session** (byte-identical to round 2; checks repeated).
   - The finished tests for each card pass on the course's own version (3 of 3 each) and fail 3 of 3
     with no function. Planted faults give the pattern the notebook's table states: card 1 without the
     exercise test fails checks 1 and 3; with 0.5 for `p` fails all three; without the test at the
     first node passes all three (as Part B, G1, says); card 2 with no bound check fails check 2 only
     because the test asks for the words; card 3 with the final price only gives 5.3082 and fails 1
     and 3; undiscounted gives 4.4520 and fails all three. The two extra tests of Part B pass.
   - Product statements against current documentation, fetched 24 December 2026:

     | Statement | Source | Result |
     |---|---|---|
     | Ask, Plan and Agent, chosen from a dropdown at the bottom of the chat view; an administrator can switch Agent off | GitHub Docs, "Asking GitHub Copilot questions in your IDE" | Confirmed: "use the agents dropdown at the bottom of the chat view" |
     | Manual (default), Assisted, Allow all; Allow all "skips the ordinary confirmations, including for destructive actions" | Visual Studio Code Docs, "Manage approvals and permissions" (`/docs/agents/run/approvals`) | Confirmed for Copilot sessions, including "Manual doesn't mean that every command prompts". The page also gives other names for the deprecated Local harness: see P1 |
     | `.github/copilot-instructions.md`; "a request, not a lock" | GitHub Docs, "Adding repository custom instructions" | Path confirmed. The page does not promise that instructions are obeyed, so the wording is fair |

   - Nothing is invented. What a subscription does with prompts stays "for your instructor to
     confirm". Section 6 gives both fallbacks (chat without an agent; no assistant at all).
7. **Lab** (byte-identical to round 2; checks repeated). Participant file as handed out, beside the
   modules: runs top to bottom, four "not finished yet", no error, no stored output, no `<details>`, no
   solution code. Solution: runs; stored equals fresh in every cell. Recomputed with my own code: 5.9885
   (delta 0.4816); 5.9287 with standard error 0.1072 (0.56 of a standard error from the formula); the
   check cell's million-path values 5.9919 and 0.01068; the five strikes 24.5888, 16.6994, 10.4506,
   6.0401, 3.2475 with Monte Carlo 24.4485, 16.5930, 10.3452, 5.9824, 3.2382 and standard errors 0.192,
   0.174, 0.148, 0.117, 0.088, all within two standard errors; 10.4591, 0.2133, 0.2059; 10.4577,
   5.5802, 4.8775 against 4.8771, with 0.0906 for the standard error of the difference; the after-class
   tables (6.8050 to 21.7926; 4.6150 to 16.1268; 0.7507, 0.5596, 0.3720). All agree. It needs only
   notebook 1, 3 and 5 Part A, as its "Before you start" says.
8. **Tests and names.** `python -m pytest`: 162 passed and 27 skipped without the Day 3 modules; 189
   passed with them. The public names of the five modules equal `HEAD`'s (6, 10, 8, 9 and 12 names,
   none missing, none added). `binomial.py`, `monte_carlo.py`, `option_chain.py`, `pytest.ini`, the data
   files, `tools/build_data.py`, `tests/test_option_chain.py` and the devcontainer are byte-identical
   to `HEAD`; `black_scholes.py` and `discounting.py` differ only in "week" to "Day" wording.
9. **Public exposure and hygiene.** Searched every public file, including notebook outputs, for
   branch, commit, `_sol`, `fm_labs`, instructor or private notes, `git log/show/reflog/checkout`,
   old lab names, "tutorial", "owner to", and hash-like strings: nothing that names a solution, a
   branch, a commit or a way to recover one ("commit" and "branch" occur only in the capstone's own
   Git steps). No lab, solution or instructor file in the public tree; the README says the instructor
   distributes the lab and nothing about instructor notes or owner decisions. No key-like string. No
   em or en dash in any public file, the lab, the solution, the two private files or the run sheet.
   Machine paths: the one Codespace path of N1. nbformat 4.5 valid for the ten notebooks and both lab
   files; unique cell ids; kernelspec `python3`. Files over 1 MB: the option chain CSV only, as at
   `HEAD`. US spelling: none in prose (`center`, `optimize` are code; "practice" is the noun;
   "program" is a computer program). "Week" survives only as a length of time and in the kept finding
   text. `.gitignore` ignores `FM_options_lab01.ipynb` and not the ordinary notebooks. There is no
   assessment file in this repository.
10. **Headings and structure.** Exactly `# Part A: In class` and
    `# Part B: Going further (after class)` in the seven files that have them; sections 1..n and
    G1..Gn without gaps in all nine notebooks; exercise numbers 1..n (6, then 5 each for notebooks 2 to
    7, 3 each for 8 and 9).
11. **Cross-day pointers.** Every sentence that names another day together with a notebook, section,
    exercise or lab was listed and read. None gives a section or exercise number in another day's
    repository. Day 3 notebooks are named by their final names, and each idea is where the sentence
    says: `brentq` in `3_inheritance_bills_and_bonds`; continuous compounding, the 365-day count,
    interpolation of discount factors and the constant forward rate between nodes in
    `1_rates_discount_factors_and_forwards`; the `ZeroCurve` methods in `4_the_zero_curve_class`; the
    two borrowers in `5_bootstrapping_a_zero_curve`; `pytest` in Day 3's AI session.
12. **`CONTENT_REVIEW.md` status table.** Counts in section 2. 39 findings and 2 decisions checked by
    extracting the named section of the named notebook and searching it for a keyword of the thing
    claimed (E1 to E9, E12 to E16, E19, E20, G1 to G11, G14, G15, S2, S4, P3, P4, P5, P7, P8, P9, P12,
    X9, D5, D9): every status and location is right. For E6, E7, G1, S4 and P7 the search confirms only
    that the section exists under the title the row implies. Of the eleven rows reworded in this round,
    E15, E16, P12 and D5 were checked this way; the other seven (E17, E18, E21, G16, S6, P13, X12) now
    state only that something is not in this version, which is true of the working tree (no `archive/`,
    no `.vscode/`, no spreadsheet, no lookback or spread option).
13. **Private files.** `Day6_INSTRUCTOR_NOTES.md` is unchanged and agrees with the README row by row.
    `Day6_private_notes.md` gained one section, which holds the 15 changed lines verbatim and points to
    where the owner item now lives.

## 6. Content account

- **Against round 2:** no cell source differs in any notebook. Cell counts: 107, 106, 104, 80, 94,
  107, 59, 94, 80, and 29 for the AI session. Outputs differ only as in N1 and N2.
- **Against `HEAD`** (all 701 cells of the eight `HEAD` notebooks matched against every cell of the
  ten new files): 465 identical, 184 near (ratio 0.9 or more), 49 changed, 3 at or below 0.6. The
  three are the rewritten "Next" cells of notebooks 6 and 8 and the title cell of notebook 3 (present
  as cell 0, reworded in the first fix round). The numbers equal round 2's. **Nothing was cut.**
- The sentence-level reading of the cells that differ from `HEAD` was done in rounds 1 and 2 and was
  not repeated, because no cell has changed since.

## 7. What I did not check

- A real Codespace, GitHub Copilot itself, how long a delegation takes, which harness and level names
  the participants see (P1), and whether Git in a new Codespace commits without asking for a name.
- Notebook 9's digits on another machine or with other library versions.
- The times with a class. The pace is the Day 3 verifier's; the hands-on estimates are judgements.
- The live download in notebook 4; the `pip install ...@v1.0.0` line (the tag does not exist; the
  Day 3 modules were put on the path from `FM_yield_curve` at `HEAD` instead of being installed).
- Whether each hands-on step uses only what Part A has taught by then was checked in full in round 1;
  here I re-read it for notebook 9 and for the steps whose values I recomputed, not for every step.
- The planted-fault test of `tools/check_pointers.py` and the tests of the cut list were not repeated:
  the tool and the cells concerned are unchanged since round 1.
- The public history of the repository (the private notes record what it holds), other days'
  repositories beyond the facts cited, and `fm_labs` beyond the two lab files and the two Day 6 files.

## 8. Defects attributable to the builders, by group (this round)

| Group | Blocker | Should fix | Minor |
|---|---|---|---|
| Notebooks 1 to 3 | 0 | 0 | 0 |
| Notebooks 5 and 6 | 0 | 0 | 0 |
| Notebooks 4, 7, 8 | 0 | 0 | 0 |
| Notebook 9 | 0 | 0 | 0 |
| AI session | 0 | 0 | 0 |
| Lab | 0 | 0 | 0 |
| Second fix round | 0 | 0 | 1 (P3, residue left in `CONTENT_REVIEW.md`) |
| Assembler (README and boxes), since the build | 0 | 0 | 1 (P2) |
| Design (plan E.1), not a builder | 0 | 0 | 1 (P1) |
| Carried over, outside this day's files | 0 | 0 | 1 (M14) |

Builders' totals for this round: 0 Blocker, 0 Should fix, 2 Minor. The second fix round introduced
no regression.
