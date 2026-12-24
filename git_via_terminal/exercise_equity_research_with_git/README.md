# Equity research report: the team exercise

This folder holds the capstone exercise for the git material. In a team of three you build a program that writes an equity research report as a PDF, using branches, pull requests and reviews to combine your work. Do it after the five git practice exercises and after Python notebooks 6 to 9.

## Reading order

1. [finma_python_ER_task_sheet.ipynb](finma_python_ER_task_sheet.ipynb): the brief. Roles, the git commands for each step, the expected repository layout, timing and a definition of done. Read it as a team before anyone types a command.
2. [1_fpdf_quick_guide.ipynb](1_fpdf_quick_guide.ipynb): how to make a PDF with the fpdf2 library: text, formatting, images, tables and page breaks, ending in a complete one-page report. Everyone should run through it; the leader will use it most.
3. [2_fpdf_mechanics.ipynb](2_fpdf_mechanics.ipynb): how fpdf2 positions things on the page (the cursor model). Read it when text lands in the wrong place.
4. [EAR_generator_starter.ipynb](EAR_generator_starter.ipynb): the starting point for the leader's `EAR_generator.ipynb`. Copy it into the team repository and fill in the `TODO` cells in the order the task sheet gives.

## What is in assets/

- `stock_market.jpg`: a sample image used by the fpdf2 guides, and a handy placeholder for the leader's PDF skeleton before the real charts arrive.
- `commentary.txt`: an example of the kind of paragraph the commentary analyst writes for each ticker.

## Generated files

The guides and the starter write their PDFs into an `output/` folder, which they create if it is missing. `output/` is listed in the course `.gitignore`, so nothing generated is ever committed. Do the same in your team repository: write reports to `output/` and add `output/` to its `.gitignore`.

## Packages

Everything the notebooks here import (pandas, matplotlib, yfinance, fpdf2) is in the course `requirements.txt`:

```bash
pip install -r requirements.txt
```

The PDF library is installed as `fpdf2` and imported as `fpdf`. Never `pip install fpdf`: that is an old library with the same import name, and it silently replaces fpdf2.
