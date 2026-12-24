# FM_intro: Python, pandas and Git for financial modelling (Day 1)

Day 1 of the Financial Modelling course, a six-day taught course for people who work or want to
work in finance and are new to Python. The day assumes you have finished the **pre-work app**,
which teaches the Python language, the terminal and Git's commands. Day 1 then covers what the
rest of the course is built on: notebooks, writing and importing your own module, files, pandas
with NumPy and Matplotlib, getting data from the internet, and working as a team on GitHub. It
ends with a team exercise in which three people build one report through pull requests.

## Pre-work: do this before Day 1

**<https://howesrichard.github.io/FM_intro/python_basics_app/>**

The pre-work is a web app. It runs in your browser: there is nothing to install, and you do not
need a GitHub account or this repository to do it. You write Python that solves problems, type
commands in a practice terminal, and use Git on a practice repository, and each concept unlocks
when you have solved the one before.

| Track | Modules |
|---|---|
| Python basics | Getting started; running Python; data types; control structures; strings; lists, tuples, dictionaries and sets; functions |
| Terminal and Git | The terminal; Git |

There are 130 problems, so allow several evenings if you have not programmed before. Your progress is kept
in the browser you use, on that device only, so do the whole app in the same browser.

**How to show you have finished.** When all nine modules are done, open **My progress** in the
app, enter your name, and email your name and the completion code shown there to
<richard@finma.au> before Day 1. A code for the whole app starts `FM-1FF-`.

**One more thing to do before Day 1.** Create a free GitHub account at
[github.com/signup](https://github.com/signup), with a username you would be happy to show an
employer, and bring the username and password with you. You need it from 09:00.

Day 1 does not teach the app's content again. It opens with a 15-minute check of it.

## The six days

| Day | Repository | Subject |
|---|---|---|
| **1 (today)** | **[FM_intro](https://github.com/howesrichard/FM_intro)** | **Python, pandas and Git: the tools for the rest of the course** |
| 2 | [FM_equity_research](https://github.com/howesrichard/FM_equity_research) | Data and valuation: prices, financial statements, a discounted cash flow model, Excel and a PDF report |
| 3 | [FM_yield_curve](https://github.com/howesrichard/FM_yield_curve) | Classes, bank bills and bonds, and a zero curve bootstrapped from market yields |
| 4 | [FM_momentum](https://github.com/howesrichard/FM_momentum) | Backtesting done properly, with momentum as the case study |
| 5 | [FM_portfolio_optimisation](https://github.com/howesrichard/FM_portfolio_optimisation) | Building portfolios from data, and what goes wrong |
| 6 | [FM_options](https://github.com/howesrichard/FM_options) | Pricing options three ways, and an introduction to machine learning |

## Before the day

- **Pre-work**: the [FM_intro app](https://howesrichard.github.io/FM_intro/python_basics_app/),
  completed, and your completion code sent. See above.
- **A GitHub account**, created and working.
- No other preparation is needed, and nothing has to be installed on your computer. You need a
  laptop with a current browser.

## What you will be able to do by the end of the day

1. Work in a notebook without being caught out by what the kernel remembers, and prove a
   notebook works with Restart and Run All.
2. Document a function, check it against cases where you know the answer, and put it in a
   module of your own that any notebook can import.
3. Read and write files from Python using relative paths, without losing what was there.
4. Go from a file of prices to returns, a volatility, a correlation and a saved chart with
   pandas, NumPy and Matplotlib.
5. Fetch data from a web service and from Yahoo Finance in a way that survives the service
   failing.
6. Contribute to a shared GitHub repository through a branch, a pull request and a review.

## Run sheet

Times are a guide, and the instructor may move them.

| Time | Min | Activity | Notebook and section |
|---|---|---|---|
| 09:00 | 20 | Opening: the six days, completion codes, starting a Codespace, today's rule on AI assistants | This README |
| 09:20 | 15 | **Hands-on**: the pre-work check, five problems | Notebook 1, section 1 |
| 09:35 | 15 | Cells and the kernel, three ways to run Python, reading an error | Notebook 1, sections 2 to 4 |
| 09:50 | 5 | **Hands-on**: a kernel puzzle, and a script in the terminal | Notebook 1, exercises 1 and 2 |
| 09:55 | 13 | Scope, docstrings and `help()` | Notebook 2, sections 1 and 2 |
| 10:08 | 9 | Reading the Black-Scholes function | Notebook 2, section 3 |
| 10:17 | 8 | A module, and why an edit to it seems to do nothing | Notebook 2, section 4 |
| 10:25 | 5 | Time in hand | |
| 10:30 | 15 | *Break* | |
| 10:45 | 15 | **Hands-on**: write, import, edit and reload a module of your own | Notebook 2, exercises 1 and 2 |
| 11:00 | 14 | The working directory, relative paths, an `output/` folder, `with open` | Notebook 3, sections 1 to 3 |
| 11:14 | 4 | **Hands-on**: a trade log that grows | Notebook 3, exercise 1 |
| 11:18 | 25 | pandas: a DataFrame, reading a file, `loc` and `iloc`, new columns, filtering, sorting | Notebook 4, sections 1 to 4 |
| 11:43 | 12 | **Hands-on**: the portfolio table | Notebook 4, exercises 1 and 2 |
| 11:55 | 15 | pandas: adding rows, missing data, returns, grouping | Notebook 4, sections 5 and 6 |
| 12:10 | 10 | NumPy | Notebook 4, section 7 |
| 12:20 | 10 | Time in hand | |
| 12:30 | 60 | *Lunch* | |
| 13:30 | 15 | Matplotlib, and the whole workflow from prices to a saved chart | Notebook 4, sections 8 and 9 |
| 13:45 | 30 | **Lab**, in pairs | Day 1 Lab 1 |
| 14:15 | 10 | A request, status codes, JSON | Notebook 5, sections 1 and 2 |
| 14:25 | 12 | `try` and `except`, `raise_for_status`, query parameters | Notebook 5, section 3 |
| 14:37 | 5 | **Hands-on**: a conversion that cannot crash | Notebook 5, exercise 1 |
| 14:42 | 3 | Keys and `.env` | Notebook 5, section 4 |
| 14:45 | 10 | yfinance, the two-level column headers, falling back to a saved file | Notebook 5, section 5 |
| 14:55 | 5 | Time in hand | |
| 15:00 | 15 | *Break* | |
| 15:15 | 10 | A pull request on GitHub, demonstrated from start to finish | [git_via_terminal/](git_via_terminal/) |
| 15:25 | 70 | **Team exercise**: an equity research report in threes, through branches and pull requests | [Task sheet](git_via_terminal/exercise_equity_research_with_git/finma_python_ER_task_sheet.ipynb) |
| 16:35 | 10 | Time in hand | |
| 16:45 | 15 | Wrap-up, exit ticket, and what changes on Day 2 | |

Of the 390 minutes, 156 are spent with your hands on the keyboard: 56 in short exercises, 30 in
the lab and 70 in the team exercise. Thirty minutes are held in hand.

## Contents

Every class notebook has a **Part A, in class**, and a **Part B, going further**, for after
class. Part A runs on its own, and nothing later in the day depends on a Part B. Exercises have
collapsed solutions. The after-class times are estimates.

| Notebook | In class (Part A) | Min | Going further (Part B) | Min |
|---|---|---|---|---|
| [1_notebooks_and_prework_check.ipynb](1_notebooks_and_prework_check.ipynb) | A check of the pre-work, cells and the kernel, Restart and Run All, three ways to run Python, reading a traceback | 35 | Why 4 and 4.0 differ, turning Copilot off, where the written version of the pre-work is | 10 |
| [2_functions_and_modules.ipynb](2_functions_and_modules.ipynb) | Scope, docstrings and `help()`, a bond function checked at par, the Black-Scholes function and its assumptions, your own module, `importlib.reload` | 45 | The written version of the pre-work on functions: `return` and `None`, `import`, defaults, keyword arguments, `*args` and `**kwargs`; a put from the call | 40 |
| [3_files.ipynb](3_files.ipynb) | The working directory and relative paths, an `output/` folder, `with open`, modes `"r"`, `"w"` and `"a"`, `strftime` | 18 | Pulling facts out of a text file, the `csv` library, a portfolio report computed from a file | 45 |
| [4_pandas_numpy_matplotlib.ipynb](4_pandas_numpy_matplotlib.ipynb) | DataFrames, `read_csv` with dates as the index, `loc` and `iloc`, filtering, sorting, grouping, `concat`, missing data, `pct_change`, `std`, `corr`; NumPy arrays, log returns, `np.dot`, random numbers with a seed; line charts, rebasing to 100, histograms, `savefig`; the `sqrt(252)` rule | 77 | More on libraries and `pip`, `info()` and `describe()`, row labels that go wrong, `merge`, two-dimensional arrays, `.plot()` | 40 |
| [5_apis.ipynb](5_apis.ipynb) | `requests.get`, status codes, JSON, `try` and `except` with a named error, `raise_for_status`, query parameters, keys in `.env`, yfinance and `.AX` tickers, the fall-back to a saved file | 40 | Company information from yfinance, four more exercises | 25 |
| [git_via_terminal/](git_via_terminal/) | The pull request demonstration and the team exercise | 80 | The Git cheat sheet, the picture guide, five practice exercises on real GitHub, the two fpdf2 guides, a better-looking report | 180 |

The [reference/](reference/) folder holds six notebooks that are **not taught in class**: the
written version of the pre-work app's Python modules, and some background on why the course uses
these tools. Use them to look something up.

## The lab

**Day 1 Lab 1** (13:45, 30 minutes, in pairs). It uses the pandas, NumPy and Matplotlib of
notebook 4. The lab is not in this repository; the instructor distributes it on the day. Save it
in this repository's top folder, beside `finance_tools.py` and `sample_data/`, so that its
imports and file paths work. Git ignores it there, so your answers are not committed by
accident.

## The AI session

There is no AI session on Day 1, and no AI assistant is used today. The course's AI strand
starts on Day 2 and has one taught session on each of Days 2 to 6:

| Day | AI session |
|---|---|
| 2 | Specify and verify |
| 3 | Tests first, and context |
| 4 | Delegating to an agent |
| 5 | Plan first, then review like a colleague |
| 6 | Capstone, and responsible use |

## Using AI assistants

**Using AI assistants.** Today, on Day 1, you are asked not to use AI coding assistants: no
GitHub Copilot, no chat assistant, no AI autocomplete, and no pasting an exercise into a chatbot.
From Day 2 onward you may use them, for example GitHub Copilot or a chat assistant, on two
conditions. You must understand your code and be able to explain any line of it when asked. And
anything you submit must say how you used AI: which tool, for what, and how you checked the
result. Never paste API keys, passwords or other people's personal information into an assistant.

The reason for today's rule is that an assistant can only be directed, checked and corrected by
someone who understands the basics, and those are learnt by doing the hard yards yourself: type
the code, make the mistakes, read the errors and fix them. Notebook 1, section G2, shows how to
turn Copilot off in your Codespace.

## Getting started in a Codespace

A Codespace is a computer in the cloud that runs VS Code in your browser, with Python and
Jupyter already installed.

1. **Sign in to GitHub** and go to <https://github.com/howesrichard/FM_intro>.
2. **Open this repository in a Codespace.** On the repository page click the green **Code**
   button, choose the **Codespaces** tab, then **Create codespace on main**. It takes a minute
   or two to start, and it installs the libraries in `requirements.txt` for you.
3. **Open the first notebook**, `1_notebooks_and_prework_check.ipynb`. When VS Code asks for a
   kernel, choose **Python 3**.
4. **If an import fails** with `ModuleNotFoundError`, open a terminal
   (menu **Terminal > New Terminal**), run the line below, then restart the kernel.

   ```bash
   pip install -r requirements.txt
   ```

Things to know about a Codespace:

- **Explorer** (the top icon in the left bar) lists the files. **Terminal** is the panel at the
  bottom; if it is not showing, choose **Terminal > New Terminal** from the menu.
- Your files are saved automatically, and you can come back to the same Codespace from any
  device with a browser.
- **Stop your Codespace when you finish** to save your free hours: on the repository page,
  **Code > Codespaces** lists your Codespaces, with a menu to stop each one. An idle Codespace
  stops itself after 30 minutes.
- To keep your own copy of your work on GitHub, click **Fork** on the repository page first and
  open the Codespace from your fork.

Working on your own computer instead is possible and not needed. Install Python 3.13 from
[python.org](https://www.python.org/downloads/) and VS Code from
[code.visualstudio.com](https://code.visualstudio.com/download), add the **Python** and
**Jupyter** extensions, download this repository (**Code > Download ZIP**), open the folder in
VS Code and run `pip install -r requirements.txt` in its terminal.

## Data

The notebooks read three small files in [sample_data/](sample_data/):

- `portfolio.csv`: ten ASX holdings with ticker, company, sector, price, number of shares and
  value. The prices are illustrative.
- `portfolio_report.md`: a short text report on that portfolio, read line by line in notebook 3.
- `bhp_prices.csv`: daily prices for BHP.AX for 2024 from Yahoo Finance, adjusted for dividends
  and splits and rounded to two decimals. Notebook 4 reads it, and notebook 5 falls back to it
  when Yahoo Finance is not answering.

Notebooks 1 to 4 run without a network connection. Notebook 5 calls two free web services and
Yahoo Finance, so it needs one. Anything a notebook writes goes into an `output/` folder, which
is created when needed and is not committed.

## The modules, tests and tools

| Path | Contents |
|---|---|
| [finance_tools.py](finance_tools.py) | The example module of notebook 2: `bond_valuation(coupon, rate, years, face_value)` and `black_scholes_call(S, K, T, r, sigma)`, which returns `(price, delta)` |
| [git_via_terminal/](git_via_terminal/) | The Git guides and the team exercise, with its starter notebook and two fpdf2 guides |
| [python_basics_app/](python_basics_app/) | The source of the pre-work app. You do not need it: use the app at its web address |
| [reference/](reference/) | The written version of the pre-work, not taught in class |
| [tools/](tools/) | For the people who maintain the course: a check that every notebook runs and that each Part A runs without its Part B, and the script that draws the sample chart |

There are no tests in this repository. Tests are introduced on Day 3.

### Conventions used in the code

- Rates, yields and volatilities are decimals per year: `0.05` is 5%.
- `coupon` in `bond_valuation` is an amount in dollars paid once a year, not a rate. (From Day 3
  a coupon is a rate.)
- `black_scholes_call` assumes European exercise, no dividends, constant annualised volatility
  and rate, and continuous compounding. Time is in years.
- A daily volatility is annualised by multiplying by `sqrt(252)`.
- Paths are relative to the repository folder, never absolute.
- Prices described as illustrative are made up for the example.

## Getting help

- **An error you do not understand**: read the last line of the traceback first (notebook 1,
  section 4).
- **A cell gives a strange result, or works for you and not for your neighbour**: use
  **Restart** and then **Run All**, so the cells run once, in order (notebook 1, section 2).
- **`ModuleNotFoundError`**: run `pip install -r requirements.txt` in the terminal, then restart
  the kernel. If the missing module is one of your own, check that the file is in the same
  folder as the notebook.
- **You edited a module and the notebook still runs the old code**: restart the kernel, or use
  `importlib.reload` (notebook 2, section 4).
- **`FileNotFoundError`**: check where Python is looking with `os.getcwd()` (notebook 3,
  section 1).
- **yfinance returns nothing or an error**: Yahoo sometimes refuses requests when a whole class
  asks at once. Notebook 5, section 5.4, falls back to `sample_data/bhp_prices.csv`.
- **Git says your push was rejected**: run `git pull` first; the
  [cheat sheet](git_via_terminal/git_cheat_sheet.md) explains the message.
- **The pre-work app has lost your progress**: it is kept in one browser on one device. Open
  the app in the browser you used before.
- Otherwise ask the instructor, or the person next to you.

## Glossary additions

Day 1 is where the course's glossary starts. Later days add to it.

| Term | Meaning in this course |
|---|---|
| **ticker** | The short code a stock trades under, for example `BHP` or `AAPL`; also called a stock symbol or, on the ASX, a stock code. yfinance needs `.AX` after ASX tickers: `BHP.AX`. |
| **notebook** | A `.ipynb` file of markdown and code cells. |
| **kernel** | The Python process that runs a notebook's cells and remembers its variables until it is restarted. |
| **script** | Python code saved in a `.py` file and run from the terminal with `python3 name.py`. |
| **terminal** | The text window where you type commands such as `ls`, `cd`, `pip` and `git`. |
| **Codespace** | A cloud computer running VS Code, created from a GitHub repository. |
| **library** | Code you `import`, such as pandas. |
| **package** | What `pip` installs. For pandas, NumPy and Matplotlib, the library and the package are the same thing seen from two sides. |
| **module** | A single `.py` file that can be imported, such as `finance_tools.py`. |
| **docstring** | The description in triple quotes on the first line of a function or module, shown by `help()`. |
| **scope** | Where a name can be seen. A variable made inside a function is local to it. |
| **working directory** | The folder Python (or the terminal) is standing in. A **relative path** starts from it. |
| **DataFrame** | A pandas table with labelled rows and columns. One column is a **Series**; the row labels are the **index**. |
| **array** | A NumPy sequence of numbers of one type, on which arithmetic applies to every element at once. |
| **simple return** | `price today / price yesterday - 1`. `pct_change()` computes it. |
| **log return** | `log(price today / price yesterday)`. Log returns add up over time. |
| **volatility** | The standard deviation of returns, using the sample formula. Annualised by multiplying the daily figure by `sqrt(252)`. |
| **rebasing** | Dividing a price series by its first value and multiplying by 100, so that several series can be compared on one axis. |
| **API** | A way for one program to ask another for data. A **request** goes to a URL and a **response** comes back with a **status code** and, usually, **JSON**. |
| **API key** | A password-like string that identifies you to an API. Kept in a `.env` file, never in code. |
| **repository** | A folder whose history Git tracks. A **remote** is the copy on GitHub. |
| **branch** | A separate line of work in a repository. |
| **pull request** | A proposal on GitHub to merge one branch into another, which a teammate reviews before it is merged. |
| **European call option** | The right to buy a share at a fixed strike price `K` on one future date. Its **delta** is how much its price moves when the share price moves by 1. |

## Renamed in the six-day refit

In December 2026 the repository was refitted from ten self-study notebooks to one taught day
that follows the pre-work app. The notebooks the app now covers moved to `reference/`, the rest
were renumbered in the order they are taught, and each was split into Part A and Part B. Use this
table to follow an older reference.

| Old file | New file | Old section: new section |
|---|---|---|
| `0_Prereading_2025.ipynb` | `reference/0_why_these_tools.ipynb` | 1 and 4: kept there; 2 (setup): this README; 3 (notebooks and the kernel): notebook 1, section 2; 5 (AI policy): this README and notebook 1; 6: kept there |
| `1_what_is_python.ipynb` | `reference/1_what_is_python.ipynb` | Unchanged. Sections 2 and 5 are also taught in notebook 1, sections 2 to 4 |
| `2_data_types.ipynb` | `reference/2_data_types.ipynb` | Unchanged |
| `3_control_structures.ipynb` | `reference/3_control_structures.ipynb` | Unchanged |
| `4_string_operations.ipynb` | `reference/4_string_operations.ipynb` | Unchanged |
| `5_working_with_lists_tuples_dicts_sets.ipynb` | `reference/5_working_with_lists_tuples_dicts_sets.ipynb` | Unchanged |
| `6_working_with_functions.ipynb` | `2_functions_and_modules.ipynb` | 1 to 8: G1 to G8; 9: 1 and 2; 10: 3; 11: 4 |
| `7_file_handling.ipynb` | `3_files.ipynb` | 1: 1; 2: 2, with "Extracting specific information" now G1; 3: 3; 4: G2; 5: G3; 6: G4 |
| `8_using_libraries.ipynb` | `4_pandas_numpy_matplotlib.ipynb` | 1: G1; 2: 1 to 6, with `info()` and `describe()` now G2, the wrong row label and dropping a row G3, and merging G4; 3: 7, with two-dimensional arrays now G5; 4: 8, with `.plot()` now G6; 5: 9 |
| `9_api_brief.ipynb` | `5_apis.ipynb` | 1: 1; 2.1 to 2.3: unchanged; 2.4: 3.5; 3: 3; 4: 4; 5.1 to 5.4: unchanged; 5.5: G1 |

Exercise numbers changed where an exercise moved into class or out of it.

| Old exercises | New exercises |
|---|---|
| `6_working_with_functions.ipynb`: 1, 2, 3, 4, 5 | notebook 2: 1 and 2 (the two functions now go into a module of your own), 4, 3, 5 |
| `7_file_handling.ipynb`: 1, 2, 3, 4, 5 | notebook 3: 2, 3, 1, 4, 5 |
| `8_using_libraries.ipynb`: 1 to 5 | notebook 4: unchanged |
| `9_api_brief.ipynb`: 1, 2, 3, 4, 5 | notebook 5: 2, 3, 4, 1, 5 |

`finance_tools.py`, its two functions, the files in `sample_data/` and the files in
`git_via_terminal/` kept their names. In the team exercise, `assets/stock_market.jpg` was
replaced by `assets/sample_chart.png`.

## Licence

See [LICENSE](LICENSE).
