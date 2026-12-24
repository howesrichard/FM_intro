# FM_intro: Python, Jupyter and Git for Financial Modelling

A short, hands-on introduction to the tools used in the Financial Modelling course: Python,
Jupyter notebooks in VS Code, the terminal, and Git with GitHub. It assumes no programming
background. Every notebook uses finance examples (prices, returns, portfolios, bonds and
options) and ends with exercises for you to attempt.

## Getting started (about 15 minutes)

1. **Create a GitHub account** at <https://github.com> if you do not have one.
2. **Open this repository in a Codespace.** On the repository page click the green **Code**
   button, choose the **Codespaces** tab, then **Create codespace on main**. A Codespace is a
   computer in the cloud with VS Code, Python and Jupyter already installed. It takes a minute
   or two to start. If you want your own copy to push changes to, click **Fork** first and open
   the Codespace from your fork.
3. **Install the course libraries.** In the Codespace, open a terminal
   (menu **Terminal > New Terminal**) and run:

   ```bash
   pip install -r requirements.txt
   ```

4. **Open the first notebook.** Click `0_Prereading_2025.ipynb` in the Explorer. When VS Code
   asks for a kernel, choose **Python 3** (the one that mentions `python3`). Read the setup
   section, then work through the notebooks in order.

Working on your own computer instead of a Codespace is possible but optional; notebook 0 has
the instructions.

## Course map

Work through the notebooks in number order. Each one builds on the previous one and ends with
a **Your turn** section with exercises and collapsed solutions.

| Notebook | What you learn | Time |
|---|---|---|
| `0_Prereading_2025.ipynb` | Why these tools, setting up GitHub and a Codespace, how Jupyter notebooks work, the AI policy for this part of the course | 45 min reading plus setup |
| `1_what_is_python.ipynb` | The three ways to run Python, the terminal, reading an error message | 45 min |
| `2_data_types.ipynb` | Variables, numbers, strings, booleans, arithmetic, type conversion, built-in functions | 1 hour |
| `3_control_structures.ipynb` | Comparisons, `if`/`elif`/`else`, `for` and `while` loops | 1 hour |
| `4_string_operations.ipynb` | Indexing and slicing, string methods, f-string formatting | 1 hour |
| `5_working_with_lists_tuples_dicts_sets.ipynb` | Lists, tuples, dictionaries, sets, list comprehensions, and which to use when | 1.5 hours |
| `6_working_with_functions.ipynb` | Writing functions, return values, defaults, bond and option pricing, your own module | 1.5 hours |
| `7_file_handling.ipynb` | Reading and writing text and CSV files, paths and the working directory | 1 hour |
| `8_using_libraries.ipynb` | pandas, NumPy and Matplotlib: loading prices, computing returns, charting | 2 hours |
| `9_api_brief.ipynb` | Fetching data from web APIs and yfinance, handling errors, keeping keys secret | 1 hour |

### Where Git fits

The Git material lives in [`git_via_terminal/`](git_via_terminal/). Do it **after notebook 1**
(so you are comfortable with the terminal) and **before notebook 6**, in this order:

1. [`git_GitHub_visually.md`](git_via_terminal/git_GitHub_visually.md): what Git and GitHub do, with pictures.
2. [`git_cheat_sheet.md`](git_via_terminal/git_cheat_sheet.md): the commands, by task.
3. [`git_practice_exercises.md`](git_via_terminal/git_practice_exercises.md): five exercises, the last one in pairs.

After notebook 9, do the team exercise in
[`git_via_terminal/exercise_equity_research_with_git/`](git_via_terminal/exercise_equity_research_with_git/):
a three-person equity research report built with Git branches, pull requests, yfinance and PDF
generation. Its README gives the reading order.

## What is in this repository

| Path | Contents |
|---|---|
| `0_*.ipynb` to `9_*.ipynb` | The teaching notebooks, in order |
| `sample_data/` | Small data files the notebooks read (a portfolio CSV, a markdown report, a year of BHP prices) |
| `finance_tools.py` | The example module written in notebook 6 |
| `git_via_terminal/` | Git guides, exercises and the equity research team exercise |
| `requirements.txt` | The Python libraries the course uses |
| `output/` | Created by the notebooks for files they write; it is not committed |
| `python_basics_app/` | Browser-based practice app that follows notebooks 0 to 6 and the git material |

A browser-based practice app that follows these notebooks lives in `python_basics_app/`.
Its own README explains how to open it.

## Using AI assistants in this part of the course

Do **not** use GitHub Copilot or other AI coding assistants while working through FM_intro.
The rest of the course uses AI extensively, but you need to do the hard yards on the basics
yourself to build a strong foundation. Notebook 0 explains how to turn Copilot off in your
Codespace.

## Getting help

- **An error you do not understand**: notebook 1 shows how to read a traceback. Read the last line first.
- **`ModuleNotFoundError`**: run `pip install -r requirements.txt` in the terminal, then restart the kernel.
- **A cell gives a strange result**: run **Restart Kernel and Run All** so cells run in order (notebook 0 explains why).
- **yfinance returns nothing or an error**: Yahoo sometimes rate-limits requests. Notebook 9 shows how to fall back to `sample_data/bhp_prices.csv`.
- **Git says your push was rejected**: run `git pull` first; the cheat sheet explains the message.
- Otherwise ask in the course forum or at the next session.

## Glossary

| Term | Meaning in this course |
|---|---|
| **ticker** | The short code a stock trades under, for example `BHP` or `AAPL`; also called a stock symbol or, on the ASX, a stock code. yfinance needs `.AX` after ASX tickers: `BHP.AX`. |
| **library** | Code you install with pip and `import`, such as pandas. A **module** is a single `.py` file; a **package** is what pip downloads. |
| **notebook** | A `.ipynb` file of markdown and code cells, run by a **kernel** (a Python process that remembers your variables). |
| **terminal** | The text window where you type commands such as `ls`, `cd`, `pip` and `git`. |
| **Codespace** | A cloud computer running VS Code, created from a GitHub repository. GitHub Codespaces is the product name. |
| **repository** | A folder whose history Git tracks. A **remote** is the copy on GitHub. |

## Licence

See [LICENSE](LICENSE).
