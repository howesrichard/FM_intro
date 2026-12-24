# Equity research report: the team exercise

This folder holds the team exercise that ends Day 1. In a team of three you build a program that writes an equity research report as a PDF, using branches, pull requests and reviews to combine your work. It takes 70 minutes in class, straight after the pull request demonstration.

## Reading order

1. [finma_python_ER_task_sheet.ipynb](finma_python_ER_task_sheet.ipynb): the brief. Roles, the git commands for each step, the expected repository layout, timing and a definition of done. Read the first page as a team before anyone types a command.
2. [EAR_generator_starter.ipynb](EAR_generator_starter.ipynb): the starting point for the leader's `EAR_generator.ipynb`. Its `build_report(ticker, commentary_text, chart_path)` already works, so that the time in class goes on git. Step 1 of the task sheet copies it into the team repository.

For after class:

3. [1_fpdf_quick_guide.ipynb](1_fpdf_quick_guide.ipynb): how to make a PDF with the fpdf2 library: text, formatting, images, tables and page breaks, ending in a complete one-page report.
4. [2_fpdf_mechanics.ipynb](2_fpdf_mechanics.ipynb): how fpdf2 positions things on the page (the cursor model). Read it when text lands in the wrong place.

Day 2 refers back to both guides.

## What is in assets/

- `sample_chart.png`: a chart of BHP's closing price in 2024, used by the fpdf2 guides and as the leader's placeholder before the real chart arrives. It is drawn from `sample_data/bhp_prices.csv` by `tools/make_sample_chart.py` in this repository.
- `commentary.txt`: an example of the kind of paragraph the commentary analyst writes for each ticker. It is illustrative text written for this course and dated; its figures and views are invented.

## Generated files

The guides and the starter write their PDFs into an `output/` folder, which they create if it is missing. `output/` is listed in the course `.gitignore`, so nothing generated is ever committed. Do the same in your team repository: write reports to `output/` and add `output/` to its `.gitignore`.

## Packages

Everything the notebooks here import (pandas, matplotlib, yfinance, fpdf2) is in the course `requirements.txt`:

```bash
pip install -r requirements.txt
```

The PDF library is installed as `fpdf2` and imported as `fpdf`. Never `pip install fpdf`: that is an old library with the same import name, and it silently replaces fpdf2.
