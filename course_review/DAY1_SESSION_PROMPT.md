# Prompt for the Day 1 session (FM_intro: the app as pre-work, and Day 1 as a taught day)

Paste everything below the line into a new Claude Code session opened in a Codespace on
`howesrichard/FM_intro`.

---

This repository, FM_intro, is Day 1 of a six-day taught financial modelling course for finance
participants. I want you to rework the pre-work app and the Day 1 notebooks for the way the course
now runs. Please start by reading, then give me a plan and your questions before you change
anything.

## What has changed since this repository was last reviewed

1. **The course is six consecutive 8-hour taught days, one repository per day**: Day 1 FM_intro,
   Day 2 FM_equity_research, Day 3 FM_yield_curve, Day 4 FM_momentum, Day 5
   FM_portfolio_optimisation, Day 6 FM_options. Each day has lecture segments and plenty of
   hands-on work. Days 2 to 6 have just been rebuilt and fitted to this format in another session;
   Day 1 has not.
2. **The app is pre-work.** Participants must complete `python_basics_app/` before Day 1. It is
   published at https://howesrichard.github.io/FM_intro/python_basics_app/ (served from this
   repository, so changes go live to participants when they reach the published branch: check how
   it is deployed before you merge anything).
3. **The notebooks were written as self-study** and re-teach much of what the app now covers.

## Read first

The other session's records are on the branch `claude/sharp-planck-t3qsvl` of this repository
(`git fetch origin claude/sharp-planck-t3qsvl`). Read, from that branch:

- `COURSE_DECISIONS.md`: the decisions register. C19 to C25 are the newest. C5 and C20 cover AI use.
- `course_review/DELIVERY_PLAN.md`: section A (the day template: 09:00 to 17:00, 390 contact
  minutes, four blocks, opening quiz, lab after lunch, wrap-up), section C (a recommended Day 1 run
  sheet, an app-against-notebook overlap table, what Day 2 needs from Day 1, and the FM_intro
  labs), and section G.
- `course_review/verification/FINAL_course_verify.md`, section 4.3: exactly what Days 2 to 6 now
  assume from the pre-work app and from Day 1 in class.
- `CROSS_COURSE_REVIEW.md` for background.

Then read this repository as it stands on `main`: `README.md`, `CONTENT_REVIEW.md`, notebooks 0 to
9, `git_via_terminal/`, `finance_tools.py`, and all of `python_basics_app/` (lesson sources in
`lessons_src/`, the build and self-test tools, and the app's own README).

For the pattern the other five days follow, look at the public repository
`howesrichard/FM_yield_curve` on branch `claude/sharp-planck-t3qsvl`: its `README.md`, a notebook
such as `2_classes_and_objects.ipynb`, and `ai_session/`.

## What I want

### 1. The app stands alone as pre-work
- A participant who has never opened GitHub or this repository can complete it from the public
  address. Remove or rewrite anything that needs the repository or a notebook open. Where a module
  says it "goes with" a notebook, turn that into a pointer forward ("Day 1 builds on this").
- Check the git and terminal modules most carefully: they must not assume a Codespace.
- Tell me how a participant shows they have finished, and propose something simple if nothing
  exists.
- Keep the app's self-tests passing and rebuild `lessons.json` with the app's own tools.
- One known inconsistency: the app names the Black-Scholes strike `X`; the notebooks and Day 6 use
  `K`. Make it `K` everywhere.

### 2. Day 1 becomes a taught day that assumes the app is done
- Design the Day 1 run sheet first (use the plan's section C as a starting point, not as binding)
  and show it to me before restructuring notebooks.
- What the app covers becomes a short recap with a few checks, not re-teaching. The time goes to
  what the app cannot teach and later days rely on: notebooks and kernel state, writing and
  importing your own module, files, pandas, NumPy, Matplotlib, APIs with `try`/`except` and the
  yfinance fallback, and git as a team (pull requests, the team exercise).
- Use the same notebook shape as Days 2 to 6: an "In class today" box, "Part A: In class" that
  runs on its own from a fresh kernel, in-class exercises, a recap, then "Part B: Going further
  (after class)". Moving a section to Part B is a move, not a rewrite. Keep at least 20 minutes of
  real slack in the day, and no stretch of more than about 30 minutes without participants doing
  something themselves.
- Day 1 keeps its policy of no AI assistants ("do the hard yards"); AI is allowed with disclosure
  from Day 2. Say this plainly and point forward to the AI strand on Days 2 to 6.

### 3. Do not break what later days rely on
Days 2 to 6 point to "the pre-work app" and "Day 1" by idea, not by notebook number, so you are
free to restructure. But these specifics are used later and must stay true (or tell me, so the
later days can be changed):
- `black_scholes_call(S, K, T, r, sigma)` returns `(price, delta)`; the example with share price
  100, strike 95 and one year gives 13.35 and a delta of 0.728; its four stated assumptions.
- `bond_valuation(50, 0.06, 10, 1000)` gives 926.40, with the coupon as a dollar amount.
- The team exercise's `build_report(ticker, commentary_text, chart_path)` and the two fpdf2 guides
  under `git_via_terminal/exercise_equity_research_with_git`.
- Day 1 mentions log returns and the `sqrt(252)` annualising rule.
- The full list is section 4.3 of `FINAL_course_verify.md`.

### 4. A README a participant can use
Rewrite `README.md` for someone arriving at a six-day course: the pre-work and its address first;
then Day 1's outcomes and run sheet; then the six days with links to the six repositories. Use the
same section order as the other five READMEs, and the same AI policy paragraph (copy it from
`FM_yield_curve`).

### 5. Smaller items raised by the course review
- Add the same `.devcontainer/devcontainer.json`, `.gitignore` entries and core requirements block
  the other five repositories use.
- `commentary.txt` and the stock image in the team exercise have unknown provenance: replace the
  commentary with original, dated, clearly illustrative text, and tell me about the image.
- Notebook 6: one sentence on the two Black-Scholes assumptions it leaves unstated.
- The private labs repository `howesrichard/FM_labs` (branch `claude/sharp-planck-t3qsvl`) now holds
  one Day 1 lab candidate, `FM_intro_lab08` (NumPy, pandas and Matplotlib), and has retired labs 02
  to 07 because the app replaces them. Tell me whether Day 1 should use lab 08, change it or
  replace it. Labs and solutions stay in that private repository; instructor notes go in its
  `instructor/` folder as `Day1_INSTRUCTOR_NOTES.md`, matching the other days.

## How to work
- Plan first, and ask me what you need to know. Do not start editing until I agree the run sheet.
- Work on a branch, not on `main`. Do not open a pull request unless I ask.
- You are in a Codespace, so run everything: every notebook from a fresh kernel, Part A alone, the
  app's self-tests, and the app itself in the browser. Tell me exactly what you ran and what you
  could not.
- Assessments are being redone in a later session: do not design or change assessed work.
- Keep the review record: add a dated section to `CONTENT_REVIEW.md` saying what changed and how it
  was checked.
- Australian spelling, plain prose, no promotional copy.
