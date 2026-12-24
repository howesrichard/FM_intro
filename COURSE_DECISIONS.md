# Course review: decisions register

Decisions governing the rewrite of the five later-week repositories. "Owner" means decided by the
course owner in the review session on 23 December 2026. "Default" means the review's
recommendation was adopted because no instruction was given; the owner can overturn any default.
"Open" means it needs the owner and nothing will be changed until answered.

## Course-wide

| # | Decision | Outcome | Source |
|---|---|---|---|
| C1 | Week order | FM_intro, FM_equity_research, FM_yield_curve, FM_momentum, FM_portfolio_optimisation, FM_options | Owner |
| C2 | `FM_labs` | Out of scope: not reviewed, not edited. Consequence: no public class, method, function or module name that labs may import is removed or renamed; new names are added beside old ones. | Owner |
| C3 | FM_options and FM_portfolio_optimisation | Rebuild each as a self-contained numbered week, restoring and repairing content from the `jason` and `2025` branches, with exercises and collapsed solutions. | Owner |
| C4 | Equity research and the FM_intro capstone | FM_intro teaches (keeps the fpdf guides and practice exercise). FM_equity_research holds the lecture and the assessed team task and links to FM_intro. | Owner |
| C5 | AI policy from week 2 | AI assistants are allowed with disclosure: students must understand and be able to explain their code and must state in submissions how AI was used. One standard paragraph in every README and task sheet. | Owner |
| C6 | Notebook standard | The FM_intro standard applies: objectives, "Predict the output", "Your turn" with executed collapsed solutions, recap and next, outputs committed, runs from a fresh kernel. Assessed work gets no published solutions. | Default (FM_intro precedent) |
| C7 | Random numbers | `np.random.default_rng(seed)` passed explicitly, everywhere. | Default |
| C8 | Data | Live downloads keep a committed CSV fallback; ASX examples preferred where practical. | Default |
| C9 | Black-Scholes interface | FM_intro's `black_scholes_call(S, K, T, r, sigma)` returning `(price, delta)` is unchanged; later weeks add functions beside it. | Default |
| C10 | Branches and history | No branch is deleted and no history is rewritten by this review. | Default (owner action if wanted) |
| C11 | Committed NewsAPI keys (FM_equity_research, FM_momentum) | Keys removed from working trees. Revocation is for the key owners. | Open (owner action) |
| C12 | Environment | Each repo gets a complete `requirements.txt` and a `devcontainer.json` that installs it. | Default |
| C13 | Equity research week | Re-centred as "data and valuation": pandas on real price and financial-statement data (adjusted prices, currency), ratios, a small DCF built in Python with a sensitivity table, Excel interchange; the PDF report is the output, not the subject. | Owner |
| C14 | Momentum week | Reframed as "backtesting done properly" with momentum as the case study: a time-series pandas bridging notebook, signals, look-ahead bias, survivorship, costs, performance measures, and a regression of strategy returns on the market. | Owner |
| C15 | Three threads through every week | (1) Numerical solving with `scipy.optimize`: yield from price (week 3), maximum-Sharpe portfolio (week 5), implied volatility (week 6). (2) Checking a model: sanity checks with `assert` in every week, `pytest` from week 3. (3) Using AI well: a short recurring section on specifying a task, checking output against a known value, and writing the test first. | Owner |
| C16 | Reuse across weeks | The week 3 curve discounts option payoffs in week 6; week 6 backs out implied volatility from the S&P 500 option chain (moved from FM_equity_research) and plots the smile. | Owner |
| C17 | Risk module | Dropped: six days leave no room for a seventh module (24 December 2026). | Owner |
| C18 | Finance episodes | Silicon Valley Bank for duration (week 3), the 2009 momentum crash (week 4), 2022 bond and equity falls for the limits of diversification (week 5). Facts and figures only from confirmed sources. | Owner |
| C19 | Delivery format | Six consecutive full days of 8 hours, one repository per day, with lecture segments and plenty of hands-on work. Participants complete the FM_intro app as pre-work. The rebuilt material is refitted to a taught day: an in-class path that fits the day, with the rest kept as "Going further". This supersedes the self-study hours assumed earlier. | Owner (24 December 2026) |
| C20 | AI strand | Substantial time each day from Day 2 on using AI effectively, hands-on with GitHub Copilot in Codespaces, including agents. Supersedes the one short section per week in C15(3). | Owner (24 December 2026) |
| C21 | Machine learning | An introduction to how machine learning works on Day 6, carried by a neural network that learns Black-Scholes prices, leading into how language models work. | Owner (24 December 2026) |
| C22 | `FM_labs` | In scope from 24 December 2026: reviewed, kept consistent with the rebuilt days, and run against the rebuilt modules. Supersedes C2's "out of scope"; the rule that public names are not removed stays. | Owner (24 December 2026) |
| C23 | Assessments | The assessed tasks (equity research report, momentum assignment) will be completely redone by the owner in a later session. This review leaves the assessment files as they are, updating pointers and wording only. Old solutions in public git history are accepted; no history is rewritten. | Owner (24 December 2026) |
| C24 | Private material | Labs, solutions, instructor notes and any detail about where old solutions can be found live only in the private `fm_labs` repository (`instructor/` folder for notes). Public day repositories carry the participant-facing run sheet only. | Default (Day 3 pilot) |
| C25 | Model use | Builders run on Opus; design, finance checking and independent verification run on the strongest model. One day is piloted before the rest. | Owner (24 December 2026) |

## FM_yield_curve (decision numbers as in its CONTENT_REVIEW.md)

| # | Outcome | Source |
|---|---|---|
| 1 | Both: OOP is the method, a bootstrapped curve is the product. | Default |
| 2 | Option (b): merge the four TVM notebooks into two, split notebook 0 into two, one numbered sequence; overview becomes a reference page. | Default |
| 3 | Exercises inside each notebook with collapsed solutions. | Default, C6 |
| 4 | Replace the graphviz cell with a committed, corrected image. | Default |
| 5 | Keep every existing name (C2). Add PEP 8 aliases (`BankBill`) and say which is preferred. | Owner via C2 |
| 6 | Portfolio keeps a plain list of cash flows; netting is an exercise. | Default |
| 7 | Lab solutions in history: no action. | Default, C10 |
| 8 | `2025` branch: no action. | Default, C10 |
| 9 | Small committed CSV of labelled yields for notebook 2 and one exercise. | Default |
| 10 | Add `tests/` and a short section on testing a class. | Default |
| 11 | Week 3 (C1): follows equity research; classes are taught from zero here. | Owner |
| 12 | DF(0) = 1 with a flat zero rate to the first node; `ValueError` beyond the last node. | Default |
| 13 | Minimum bootstrap fix; the general root-finding bootstrap is an extension exercise. | Default |
| 14 | Option (b): a "simplifications" box, and bills priced on actual/365 by days. Unconfirmed conventions are not written into teaching text. | Default |

## FM_momentum

| # | Outcome | Source |
|---|---|---|
| 1 | Key: see C11. Branches: no action (C10). | Open / Default |
| 2 | Committed CSV snapshot as the default, live scrape as an optional demonstration. | Default |
| 3 | Keep today's constituents and teach survivorship bias explicitly with the notebook's own numbers. | Default |
| 4 | Add a teaching notebook on single-stock signal backtesting using a non-assessed rule. | Default |
| 5 | Keep the dip-buying lab, fix it, frame it as a contrarian contrast. Collapsed solutions only if not assessed. | Default; assessed status Open |
| 6 | Keep the repeat-from-every-start-date design, corrected; true rebalancing as a stretch exercise. | Default |
| 7 | Assessment execution convention and Part B scoring. Contradictions are flagged in the report, not resolved. | Open |
| 8 | Assessment date, team size, weights, OOP criterion, common ticker. Not changed. | Open |
| 9 | Nasdaq-100 teaching notebooks; ASX tickers offered for the lab. | Default |
| 10 | Lecture: fix errors, add evidence, pitfalls and a reference list so it stands alone. Only confirmed citations. | Default |
| 11 | Week 4 (C1). Add a "pandas you need this week" section. | Owner |

## FM_equity_research

| # | Outcome | Source |
|---|---|---|
| D1 | Delete the duplicate fpdf guides; link to FM_intro; add one new guide for what FM_intro does not cover (header/footer, tables from a DataFrame, two-column layout). | Owner via C4 |
| D2 | See C11. | Open |
| D3 | The assessed task is the equity research report. The `sami/advanced_2026` draft is untouched. | Owner via C4 |
| D4 | Rename to `task_sheet.ipynb`; dates, links and tutor usernames marked as to be supplied through the LMS. | Default |
| D5 | README stops saying "fork". Template repository or Classroom setting is an owner action. | Default / Open |
| D6 | Submission method unchanged pending the owner; `output/` gitignored. | Open |
| D7 | C5. | Owner |
| D8 | Replace `DCF_test.xlsx` with a small real-structure DCF on a fictional company with illustrative numbers. | Default |
| D9 | Narrow scraping to a table obtained programmatically from a permitted source. | Default |
| D10 | Delete `API_examples.ipynb`; move the SPX options CSV to FM_options (C16); drop ipywidgets. | Owner via C16 |
| D11 | Lecture becomes a self-study notebook to the FM_intro standard. | Default |
| D12 | Replace commentary with original, dated, illustrative text; note the image source as unknown pending the owner. | Default / Open |
| D13 | Reword "accurate DCF" to "internally consistent valuation with clearly stated assumptions". Ticker allocation rule unchanged. | Default / Open |
| D14 | Add a required educational-purposes footer and do-not-publish rule; wording flagged for the owner to check. | Default |
| D15 | Teams create an illustrative price-target history, labelled as such; an example file is supplied. | Default |
| D16 | Add a short required-content list. Mark weights unchanged. | Default; weights Open |

## FM_options

| # | Outcome | Source |
|---|---|---|
| D1 | Self-contained week (C3). | Owner |
| D2 | Binomial model restored and completed. | Owner via C3 |
| D3 | Core: delta and vega, one path-dependent option. Other Greeks, implied volatility, delta hedging, barrier and Asian options in an optional extension notebook. | Default |
| D4 | C9. | Default |
| D5 | Delete `archive/` from the working tree (history keeps it), salvaging what is useful. | Default |
| D6 | C7. | Default |
| D7 | Name stays `FM_options`; week 6 (C1); discounting from the yield curve week is assumed and recapped briefly. | Owner |
| D8 | No branch action (C10). | Default |
| D9 | Intuition only, with one optional Euler-versus-exact cell. | Default |

## FM_portfolio_optimisation

| # | Outcome | Source |
|---|---|---|
| 1 | Rebuild as a self-contained numbered week (C3). | Owner |
| 2 | Exercises in this repository with collapsed solutions. | Default, C6 |
| 3 | ASX tickers via yfinance with a committed CSV fallback, plus a bond ETF and a gold ETF. | Default |
| 4 | Functions, not classes; week 5 (C1). | Default / Owner |
| 5 | One sampling scheme (Dirichlet) for the picture, scipy for the answer, with a convergence plot. | Default |
| 6 | Demonstration plus weight caps and an equal-weight benchmark; shrinkage and Black-Litterman named only. | Default |
| 7 | One stated risk-free rate with source and date, used in every section. | Default |
| 8 | Matrix form, two-asset minimum-variance weight, assumptions, two-fund separation in the main text; closed forms optional. | Default |
