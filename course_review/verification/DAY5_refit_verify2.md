# Day 5 refit (FM_portfolio_optimisation and Day 5 Lab 1): independent verification 2

Confirming check after the fix round. Verifier: independent, wrote none of the material.
Date: 24 December 2026. Nothing in `/home/user/FM_portfolio_optimisation` or `/home/user/fm_labs`
was edited, staged or committed; both were compared with my copies again at the end and are
unchanged. Work was done on copies in
`/tmp/claude-0/s/423323922360/scratchpad/work/verify/day5_refit_r2/` with a venv built from the
copy's `requirements.txt` plus jupyter, nbconvert, ipykernel and pytest (Python 3.13.18). `HEAD` of
the public repository is still `9b87e2e`, the verified self-study version. The state of the first
round is kept in `.../verify/day5_refit_r1/`, so the fix round could be read as an exact diff.

## 1. Verdict

- **No Blocker. No Should fix. Safe to commit.** Everything runs, whole and as Part A alone. No
  verified content was lost. Every first-round item assigned to a builder is fixed, with no
  regression found.
- **Real slack is now about 23 minutes (4.5, 9.0, 4.5 and 5.0 by block)**, against the 20 that
  ruling f requires and the 19 of round 1. The run sheet shows 37 (7, 9, 8, 13) and the instructor
  notes say about 25; the difference from mine is the debrief of the AI session (section 4). No
  passive stretch is over about 24 minutes.
- Two new Minor items, both wording, both from the fix round. One first-round Minor is still open
  and was never assigned (the `fm_labs` README).

### Counts of problems open after this round

| Severity | Total | Attributable to builders | Plan, run sheet or unassigned |
|---|---|---|---|
| Blocker | 0 | 0 | 0 |
| Should fix | 0 | 0 | 0 |
| Minor | 3 | 2 (N1, N2) | 1 (M6, carried) |

By builder group (groups as in the run sheet, section 16; the fix round edited these groups' files):

| Builder group | Blocker | Should fix | Minor |
|---|---|---|---|
| morning (notebooks 1 and 2) | 0 | 0 | 1 (N1) |
| optimiser (notebook 3) | 0 | 0 | 0 |
| estimates (notebook 4) | 0 | 0 | 0 |
| ai_session | 0 | 0 | 0 |
| lab | 0 | 0 | 0 |
| files that are not notebooks (README, instructor notes, CONTENT_REVIEW, tools) | 0 | 0 | 1 (N2) |

## 2. First-round items: status and evidence

| ID | Round 1 | Status | Evidence |
|---|---|---|---|
| S1 | Slack about 19 minutes, under 20 | **Fixed** | All four recommended moves were made (section 4). My recount from the finished cells: 23 minutes. README run sheet, the five boxes, the lab's clock times, the instructor notes and the run sheet addendum (section 18) were all carried through and agree |
| S2 | Notebook 3: "Day 1 notebook N" in six places; list comprehensions and dictionaries credited to Day 1 | **Fixed** | Cell 1 "Pre-work app and Day 1: functions, dictionaries and list comprehensions (the app); `try` and `except` (Day 1)"; cell 17 "from the pre-work"; cells 26 and 114 "(Day 1)"; cell 128 "`.items()` (from the pre-work)"; cell 140 "(`try` and `except`, Day 1)". A search of all five notebooks and both lab files for a day followed by a notebook or section number finds none. README "Before the day" now splits pre-work and Day 1 the same way, in line with plan C.1 |
| S3 | Notebook 3 G6 heading and exercise 3 pointed lab participants at the answer | **Fixed** | Heading is "## G6. Adding diversifiers"; exercise 3 no longer mentions the lab; CONTENT_REVIEW rows E7 and S3 say "returns to the question after class". No "written-up" or "the lab used" anywhere in the public tree. The one sentence inside G6 ("Do the lab before you read this section") stays, as recommended |
| M1 | Notebook 4 exercise 5 solution: "list comprehension of Day 1" | **Fixed** | Cell 110: "of the pre-work" |
| M2 | Notebook 4 cell 21, two label offsets changed | **Closed as recorded** | Left as it was; CONTENT_REVIEW "How the rewrite was checked" now notes the adjustment and that the data are unchanged |
| M3 | Notes said "NB4 G5" where the notebook says section 7 | **Fixed** | Notes: "discusses NB4 s7: which numbers come from our file and which from outside (the sources are in G5)" |
| M4 | AI notebook G1 answers: version 3 also fails check 4 | **Fixed** | Cell 27 adds "It fails the second half of check 4 as well, because `portfolio_tools` is not among the libraries the task allowed (numpy, pandas and scipy)" |
| M5 | Notes quoted the design-stage slack (40, or 24) | **Fixed** | Notes: "the real slack is about 25 minutes (4.5, 9, 4.5 and 7 by block) ... Blocks 1 and 3 are the tight ones". Mine is 23 (4.5, 9.0, 4.5, 5.0): the same in three blocks, 2 less in Block 4 (section 4.3) |
| M6 | `fm_labs/README.md` has no Day 5 row and still describes FM_intro only | **Open** | Unchanged. Unassigned in the run sheet (section 15, last bullet; plan D.4). Not a Day 5 builder defect |
| M7 | Hands-on steps run a little over their headings | **Closed as intended** | No notebook change was asked for; the notes now say the short steps run half a minute to a minute over, and the slack above allows for it |

## 3. New problems

| ID | Severity | File and location | Evidence | Suggested fix | Attribution |
|---|---|---|---|---|---|
| N1 | Minor | Notebook 1, cell 4 (section 1, under the notation table) | "`w'mu` is read "w transpose times mu"; section 6 shows what that means and how to compute it." After move a, section 6 no longer contains the word "transpose" or `.T`: the term is first explained in one clause of section 7 (cell 56) and in G4. Section 6 still shows the computation (`@`), so nothing is wrong, but the pointer for the word now misses | "sections 6 to 8 show what that means and how to compute it", or drop "transpose" from the reading | morning (fix round, move a) |
| N2 | Minor | `fm_labs/instructor/Day5_INSTRUCTOR_NOTES.md`, "Before the day" and the 16:25 row | The notes say to keep the saved `my_optimiser.py` "in another folder until exercise A has started" and, in the debrief, to "run the solution on your saved `my_optimiser.py`". Step 5's solution imports `from ai_session.my_optimiser import ...`, so the file has to be back in `ai_session/` before the debrief, and the kernel must not have imported an earlier version. Neither is said | Add: "Copy it into `ai_session/` once exercise A has started, and restart the kernel before the debrief if you imported another version" | files that are not notebooks (fix round, move d) |
| M6 | Minor | `/home/user/fm_labs/README.md` | Carried from round 1, see section 2 | Do in the `fm_labs` pass | Unassigned |

### Recorded, not counted

- **Debrief of the AI session.** Its 7 minutes now hold four comparison questions, the step 5
  demonstration, the branch decision and the line in `AI_USE.md`. I put it at 8.5, and the session at
  59 where the notes say "about 56". The 13 minutes in hand in Block 4 cover it either way, so it is
  not counted as a problem; the notes could say "56 to 59".
- **Public git history**, the Codespace-form paths in the AI notebook's stored `pytest` reports, and
  notebook 3 at 980,775 bytes (2 per cent under 1 MB): as in round 1, unchanged in substance.
- **Day 1 pointers** ("NumPy's random number generator (Day 1)", `plt.axhline`, `ffill`, `ddof=1`,
  `np.dot`, rebasing): they name the day and the idea, as ruling g asks, and agree with plan C.1 to
  C.3. The FM_intro notebooks in the working tree are not the final Day 1 material, so the ideas
  themselves could not be confirmed there.

## 4. Timing

### 4.1 Method

The same pace as round 1 and the second Day 3 verifier: walk-through 0.8 minute a code cell, plus 0.5
for a cell of 20 lines or more, plus 0.5 for a deliberate error, plus 1.5 for each "Predict the
output", plus 1 minute per 350 words; lecture 0.4 minute a cell and 1 minute per 250 words; 1.5
minutes to open each notebook (and to rerun cells after lunch). Counts were taken again from the
finished Part A cells with my own script, which keeps the text of the hands-on steps and all collapsed
solutions out of the walk-through words. Hands-on steps, the lab and the AI session are estimated step
by step for three quarters of the room, as in round 1. Notebook 3 section 7 is priced with
participants running its three cells (0.8 each), and notebook 3 section 4 at 9 minutes because the
notes say not to hurry it.

### 4.2 Slot by slot

| Clock | Slot | Code cells | Words | Sheet | Mine |
|---|---|---|---|---|---|
| 09:15 | NB1 opening, s1 (lecture), s2, s3 | 8 | 2,107 | 14 | 14.4 |
| 09:29 | NB1 s4 (one prediction) | 4 | 534 | 6 | 6.2 |
| 09:35 | NB1 s5 | 2 | 589 | 4 | 3.7 |
| 09:39 | NB1 hands-on: the range around CBA | | | 3 | 4.0 |
| 09:42 | NB1 s6 (one prediction, one deliberate error) | 8 | 861 | 11 | 10.9 |
| 09:53 | NB1 s7 | 6 | 657 | 7 | 6.7 |
| 10:00 | NB1 s8, s9 (s9 shown) | 7 | 739 | 6 | 6.1 |
| 10:06 | NB1 exercises 1 and 2 | | | 17 | 18.5 |
| | **Block 1 (75 available)** | | | **68** | **70.5, slack 4.5** |
| 10:45 | NB2 opening, s1 (lecture), s2 | 6 | 1,355 | 11 | 11.9 |
| 10:56 | NB2 exercise 1 | | | 5 | 5.5 |
| 11:01 | NB2 s3, s4, s5 | 7 | 1,684 | 13 | 12.9 |
| 11:14 | NB2 s6 | 4 | 664 | 6 | 5.6 |
| 11:20 | NB2 exercise 2 | | | 8 | 8.5 |
| 11:28 | NB2 s7 | 3 | 610 | 5 | 4.6 |
| 11:33 | NB3 opening, s1 | 9 | 1,293 | 11 | 12.4 |
| 11:44 | NB3 hands-on: a portfolio of your own | | | 3 | 3.5 |
| 11:47 | NB3 s2 (lecture) | 0 | 248 | 2 | 1.5 |
| 11:49 | NB3 s3 | 7 | 853 | 10 | 9.5 |
| 11:59 | NB3 s4 | 7 | 731 | 10 | 9.0 |
| 12:09 | NB3 hands-on: no asset above 50% | | | 5 | 5.5 |
| 12:14 | NB3 s5 | 5 | 569 | 7 | 5.6 |
| | **Block 2 (105 available)** | | | **96** | **96.0, slack 9.0** |
| 13:30 | NB3 s6, after running every cell above | 5 | 619 | 7 | 7.8 |
| 13:37 | NB3 hands-on: 10% a year | | | 3 | 3.5 |
| 13:40 | NB3 s7 (lecture, cells run) | 3 | 737 | 6 | 5.3 |
| 13:46 | NB3 s8 (one prediction) | 2 | 478 | 5 | 4.5 |
| 13:51 | Day 5 Lab 1, steps 0 to 5 | | | 45 | 48.0 |
| 14:36 | NB4 opening, s1 | 4 | 591 | 6 | 6.4 |
| 14:42 | NB4 s2 | 5 | 478 | 6 | 5.9 |
| 14:48 | NB4 s3 | 4 | 300 | 4 | 4.1 |
| | **Block 3 (90 available)** | | | **82** | **85.5, slack 4.5** |
| 15:15 | NB4 s4 with its hands-on step | 2 | 572 | 9 | 9.7 |
| 15:24 | NB4 s5 (one prediction) | 1 | 230 | 3 | 3.0 |
| 15:27 | NB4 s6 with its hands-on step | 1 | 429 | 6 | 6.5 |
| 15:33 | NB4 s7, s8 (lecture) | 5 | 1,203 | 7 | 6.8 |
| 15:40 | AI session 4 | | | 52 | 59.0 |
| | **Block 4 (90 available)** | | | **77** | **85.0, slack 5.0** |
| | **Four blocks (360 available)** | | | **323** | **337.0, slack 23.0** |

AI session, step by step: section 1, 4.5; section 2, 6; exercise A steps 1 to 4 with the written
prediction, 26 (2.5, 10.5, 6.5, 6.5); exercise B, 14; debrief, 8.5 (the 7 of round 1 plus 1.5 for
showing step 5: hands up, two lines of output, one sentence). Total 59. Round 1 had 60 with step 5
typed by everyone, so move d saves about 1 minute of clock at my pace and 3 on the sheet; its real
gain is that the comparison no longer depends on every pair finishing. The lab: 48, as in round 1 (a
minute for the hand-out, two more on step 2).

### 4.3 Reading

- **The day fits with about 23 minutes in hand. Ruling f is met.** The addendum's own recount (4.5,
  9.0, 4.5, 7.2) and the instructor notes (4.5, 9, 4.5, 7) agree with mine in Blocks 1 to 3; in
  Block 4 I have 5.0, because I price the debrief with its demonstration at 8.5 and not 6. With the
  sheet's own minutes for every hands-on step, the lab and the AI session, the same pace gives about
  39 (7, 11, 8, 13). Treat the truth as between the two, nearer the lower.
- **Blocks 1 and 3 are the thin ones, at 4.5 each.** The notes say so. Block 3 depends on the lab's
  rule at 14:21 (pairs still on step 2 leave out step 3), which is in the lab, the notes and the
  addendum. No further move is needed; if the owner wants more room in Block 3, the cheapest step is
  cut 2 of the notes (NB3 s7 down to its chart, about 3 minutes).
- **No passive stretch is over about 30 minutes.** Longest without typing, at my pace: 24.3 from
  09:15; 23.7 from the CBA step to exercise 1 (it was 25.5); 18.5 (NB2 s3 to s6); 17.0 (NB2 s7 into
  NB3 s1); 20.0 (NB3 s2 to s4); 13.4 across lunch; 9.8 before the lab; 16.4 before the afternoon
  break; about 5 between the two hands-on steps of notebook 4; 13.3 from the 15% cap to section 2 of
  the AI session.
- **Every outcome is still practised in class.** Outcome 2's matrix arithmetic is typed in NB1
  exercise 2 and does not need the covariance by hand. Outcome 4 keeps the RIO test, the split
  sample and both hands-on steps. Outcome 5: participants still write step 5's prediction, and the
  comparison is shown; steps 1 to 4 are unchanged.
- **Typed work**: 52 hands-on, 45 lab and about 39 of the AI session, 35 per cent of contact time.
- **Agreement of the documents.** README run sheet (blocks sum to 75, 105, 90, 90, plus 30 for the
  opening and wrap-up: 390), the five "In class today" boxes (68; 48; 69 as 48 and 21; 41; 52), the
  instructor notes (lecture 33, walk-through 141, hands-on 52, each re-added from the rows), the run
  sheet addendum, and the lab (13:51, rule at 14:21) agree on every clock time and minute count. The
  AI notebook's hard stop, 16:07, is 15:50 plus steps 1 to 3 (2, 9 and 6). README contents table: 68,
  48, 69, 41, 52.
- **Cut order, tested as code.** With the code cells of each cut removed, the rest of that notebook's
  Part A and its in-class solutions run with no error: NB4 s5 (cell 42); NB3 s7 without cells 84 and
  86, and also without the chart; NB4 s6 "Use the stable input" (cell 48); NB2 s6 "Three more pairs"
  (cell 40). The notes' list has four cuts, as the addendum says.
- **Time-in-hand items, from Part A alone**: NB1 exercise 3 runs; NB3 exercise 1 runs; NB4 G4 runs;
  the table and chart of NB3 G3 run (its last cell needs G2, as the Part B heading says).

## 5. Content account

Method as in round 1: every cell of the four notebooks at `HEAD` (429) matched by normalised source,
then paragraph by paragraph (line by line for code), against the cells of the four new notebooks and
the AI session; every paragraph that was not identical read as a word-level diff. The `HEAD` copies I
compared against have the same checksums as `git show HEAD:<file>`.

| Old notebook | Cells | Identical | Split, every paragraph identical | Near | Changed | A paragraph with no close match |
|---|---|---|---|---|---|---|
| 1 | 115 | 68 | 9 | 20 | 17 | 1 |
| 2 | 74 | 57 | 1 | 10 | 3 | 3 |
| 3 | 143 | 90 | 0 | 32 | 14 | 7 |
| 4 | 97 | 66 | 0 | 15 | 10 | 6 |
| Total | 429 | 281 | 10 | 77 | 44 | 17 |

- **Missing finance, maths, exercises or solutions: none.** The 17 cells with an unmatched paragraph
  are the same 17 as in round 1 (titles, "Before you start", "Your turn" introductions, bridging
  sentences, "Using AI well" now in the AI session, the "Next" cell), each read again.
- **The four moves are moves, not rewrites** (diff of round 1 against now):
  - a. NB1 old cells 53 to 57 ("Covariance by hand") are new cells 108 to 112, section G4, code
    identical. New text: two linking sentences in G4, one clause in section 7 ("each return less its
    own asset's mean, as in the broadcasting step of section 6 ... section G4, after class, does the
    same by hand") and `.T` glossed where section 7 uses `cov.T`. `demeaned` is still made in Part A
    (cell 44).
  - b. NB4: the gold cell and its "What happened" are cells 71 and 72 at the top of G3, code
    identical; the old opening of G3 is now "### All twelve at once". Section 5 keeps the RIO test,
    its prediction and the `mu.copy()` sentence. No Part A cell reads `mu_gold_lower`,
    `w_gold_lower` or `gold_comparison`.
  - c. NB3: "What to call the line" is cell 127, the end of G5, word for word except "What we have
    drawn" to "What section 7 drew". Section 7 keeps one sentence with a pointer to G5.
  - d. AI session: step 5 keeps its prediction, its empty cell and its solution; the heading and two
    sentences say it is shown in the debrief; the debrief gains one question.
- **Numbers in the moved and reworded text, recomputed with my own code** (pandas, NumPy, SciPy,
  no `portfolio_tools`): RIO 16.55% to 10.68% and BHP 0 to 4.69% ("about six per cent of the
  portfolio": 5.87); gold 53.11% to 50.58% and the Sharpe ratio 1.488 to 1.385.
- **Module, tests, tools**: `portfolio_tools.py` differs from `HEAD` in two docstrings and one
  comment; the same 30 public names with the same signatures. `tests/test_reference_values.py` gains
  73 lines and loses none. Unchanged since round 1.

## 6. Runs, outputs, solutions

- **Whole notebooks**, fresh kernel, packaged Matplotlib settings, no `--allow-errors`: all five
  exit 0. **Truncated at the Part B heading**: all five exit 0. The repository's own
  `tools/check_in_class_path.py` reports the same ten passes.
- **Fresh outputs against stored outputs**: identical in notebooks 1 to 4, whole and Part A alone
  (188 code cells, text and images). The AI session differs only in the folder path, `pytest`
  timings and a function address.
- **Collapsed solutions**: all 26 code blocks of notebooks 1 to 4 executed in place in the whole
  notebooks, and the 10 in-class ones in the truncated copies; no error, and no original cell's
  output changed. The three blocks of the AI session run once a `my_optimiser.py` exists (I used
  sample version 1); without it, step 5's import fails, as it must.
- **Hands-on and exercise values**, recomputed independently, all as stated: NB1 s5 (13.05%, 21.60%,
  6.82%, -0.6% to 26.7%); NB1 ex 1 (0.844, -0.282) and ex 2 (8.60%, 9.14%, two routes); NB2 ex 1
  (7.20%, 0.01018, 10.09%) and ex 2 (0.498, 0.948, 44.71%, 17.23%, 12.55%); NB3 s1 (14.36%, 11.78%,
  1.049), s4 (5.42%; VAF 50.00, GOLD 22.08, TLS 6.28, WOW 5.46), s6 (10.00%, 6.09%, 1.314); NB4 s4
  (1.648, 0.553, 0.848; 0.912 for the 25% cap) and s6 (1.327, 0.694; CSL, RIO, WES, VAF and GOLD at
  the cap).
- **Moved sections run from Part A alone**: NB1 G4 after Part A; NB4 G3 after Part A.
- **Pointers**: my checker finds 511 references in the notebooks, README, CONTENT_REVIEW status
  table, module, tests, checklist, lab, lab solution and instructor notes; all resolve (two flagged
  lines are "**Notebook 1** ... section 9" in list items of other notebooks, which are correct). The
  repository's `tools/check_pointers.py`: 439 checked, 0 to look at. Pointers changed by the moves
  were read one by one: NB3 cell 121 "`.T` (notebook 1 section 7)"; NB3 cell 88 "(section G5)"; NB1
  cell 54 "section G4"; NB4 cells 70 and 73 "Section 5"; README "Renamed" table; CONTENT_REVIEW rows
  E9 ("s7 and G5") and G3 ("NB1 s6 to s8 and G4").
- **Cross-day pointers**, against the working trees of Days 2, 3 and 4: each idea cited is in a
  Part A there (Day 4: log returns, `fig, ax`, `rolling`, short selling, survivorship, drawdown, the
  Sharpe ratio with `risk_free_rate` and its zero simplification, beta, CAGR, `brentq` for the
  break-even cost; Day 2: `assert`, `np.isclose`, `np.allclose`, `raise`, `resample`, adjusted
  prices, annualised volatility, the DCF; Day 3: `brentq`, `zip`, duration, and `pytest` and the
  instruction file in its AI session). None names a notebook or section in another repository.
- **Structure and wording**: "# Part A: In class" and "# Part B: Going further (after class)"
  exactly, in all five notebooks; sections 1..n and G1..Gn with no gap (NB1 now G1 to G4); "Your turn
  (in class)", "Recap", "Your turn (after class)", "Next" in order. One "weeks" outside
  CONTENT_REVIEW, legitimate ("over those weeks").

## 7. AI session 4

- **Tests-first exercise**, run again. No file: one error during collection. Version 1: 5 passed.
  Version 2: 3 failed, 2 passed (0.2754 and 0.7246; 0.5132; 1.4605; the best sampled portfolio is
  1.428, so check 3 passes, as the answers say). Version 3: 5 passed. Step 5's solution on version 1:
  "Cap 100%: Sharpe 1.488 ... 0.000000" and "Cap 25%: Sharpe 1.315 ... 0.000000". G2's sixth test:
  6 passed on version 1; with the bounds fixed at 0 and 1, 5 passed and the new one fails with a
  largest weight of 0.531. `python3 -m pytest` gives 36 passed with a `my_optimiser.py` present.
- **Known values**: 1/3, 2/3 and 0.5164 (my grid: 0.33333, 0.51640); 1.488; 0.358 (0.35757); VAF in
  2022, -9.7% by both routes (-9.698%).
- **Clock**: 5 + 5 + 22 + 13 + 7 = 52; steps 2 + 9 + 6 + 5 = 22; hard stop 16:07 in the notebook, the
  notes and the addendum.
- **Product statements, checked again today against the live pages.** GitHub Docs, "Asking GitHub
  Copilot questions in your IDE": Ask, Agent and Plan, switched with "the agents dropdown at the
  bottom of the chat view"; the page describes no way of handing a plan from Plan to Agent, and the
  notebook pastes the plan and leaves any shorter way to the instructor. VS Code Docs, "Manage
  approvals and permissions": Manual is the default; Allow all "skips ordinary tool confirmations,
  including for destructive actions"; "Manual doesn't mean that every command prompts", which is why
  "may ask for approval" is the right wording. GitHub Docs, "Adding repository custom instructions":
  `.github/copilot-instructions.md`, and the references of a response show whether it was used.
  Nothing in the fix round added a product claim. The ten unconfirmed points are still listed for the
  instructor in the private notes.
- **Fallback without Copilot**: unchanged and workable; the notes now say that G1 takes about 25
  minutes for all three versions and what to do about it.

## 8. Lab

- **Execution** beside the refitted module: the solution exits 0 and reproduces its stored outputs
  exactly (19 code cells); the participant version exits 0 and prints "Step 0: correct" and six "not
  finished yet" lines.
- **Participant version**: no outputs, no execution counts, placeholders only (`None`, `pass`,
  comments).
- **Change since round 1**: the two clock times only (13:51 and 14:21), in both files.
- **Expected values recomputed**: 13.32% and 0.959 (largest weight 0.5138, WES); 4.02% and 0.959;
  4.00%, 1.488 and 0.5311 (GOLD); VAF 92.19% and 0.00%; at 11%: 13.35, 9.65 and 6.60; 20% cap: 1.221
  with four assets at the cap; correlations 0.022, -0.167 and +0.236; step 6a: 1.33 points, 32.63%,
  0.965.
- **Doable from Part A**: everything it cites is still in Part A after the moves (`axis=1` in NB1
  s6; `corr.loc[shares, shares]` in NB1 s7; `pt.portfolio_stats` NB3 s1; the optimisers s4 and s5;
  `pt.efficient_frontier` s6; `max_weight` s8).
- Both files are only in `fm_labs`.

## 9. Public exposure and hygiene

- **Route to old answers**: none in the working tree. Searches of every public text file (sources,
  outputs and metadata) for branch names, commit hashes, `git show`, "tutorial", answer or solution
  file names, `fm_labs`, instructor notes, private notes and owner decisions find nothing. The
  private notes file is unchanged since round 1.
- **No lab, solution or instructor note** in the public repository. README says the instructor
  distributes the lab and nothing about notes or the private repository.
- **No assessment files** in this repository.
- Secrets: none (pattern search, nothing printed). Machine paths: none. Em and en dashes: none, in
  the public tree, the lab files and the Day 5 notes. US spelling: code identifiers only.
- nbformat: all five notebooks and both lab files validate (4.5), cell ids unique, kernelspec
  `python3`, execution counts 1..n. Files over 1 MB: none. Stray files and caches: none in the live
  trees.
- `python3 -m pytest`: 36 passed. `.devcontainer/devcontainer.json` unchanged.

### CONTENT_REVIEW.md status table

52 rows, no duplicates. 35 rows checked by searching the named section for the thing claimed (56
checks): E1 to E10, E13, G1 to G9, G11, G12, S1, S4, P4 to P10. All correct in status and location,
including the four rows the fix round changed (E7, E9, G3, S3) and the "Moved after class" list,
which now names the covariance by hand, the note on the line's name and the change to gold's
expected return. (G8's "utility form" is the `lambda` objective in NB3 G7, cell 142: the word
"utility" is not used there, the form is.)

## 10. What I verified

The fix round as an exact diff against the round 1 state; runs (whole, Part A alone, with every
solution, with each of the four cuts, four time-in-hand items, the two moved sections); stored against
fresh outputs; the cell-by-cell content account; every hands-on, lab and AI value recomputed
independently; pointers; cross-day pointers against the Day 2, 3 and 4 working trees and plan C; the
AI session's tests on all three samples and the sixth test; three live documentation pages; README,
boxes, instructor notes, lab and run sheet addendum against each other; hygiene; namespace; nbformat;
35 status rows.

## 11. What I did not check

- A real Codespace, and GitHub Copilot itself. Documentation only.
- Timings with a class. The estimates rest on the stated pace.
- Python versions other than 3.13.
- The finance and the outside facts of the 2021 to 2022 episode from their sources: those cells are
  unchanged from the version verified at `HEAD`.
- External links, and the live-download path (`USE_LIVE_DATA = True`).
- The final FM_intro: Day 1 pointers were checked against the plan only.
- Pointers from other repositories into this one.
- The after-class minute estimates (45, 50, 110, 90, 35).
- Every unchanged Part A sentence for wording: I read all text the fix round touched and relied on
  the cell match for the rest.
- Visual rendering of charts and tables in VS Code.
- Memory: the one stored note (model tiering and piloting, from the project's memory) had no bearing
  on this check.
