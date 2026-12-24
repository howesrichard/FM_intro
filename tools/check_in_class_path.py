"""Check that every notebook runs whole, and that its Part A runs without Part B.

For maintainers only: participants do not need to run this. For each of the five
class notebooks it executes two copies in a temporary folder, each from a fresh
kernel:

1. the whole notebook;
2. the notebook cut off at its "# Part B" heading.

The notebooks in reference/ and git_via_terminal/ have no Part B and are run
whole only. Notebook 5 and one reference notebook call web services, so the
check needs an internet connection.

No error is allowed except in cells tagged "raises-exception", which fail on
purpose. The notebooks in the repository are not changed unless --save is given.
Run it from anywhere:

    python3 tools/check_in_class_path.py            # every notebook
    python3 tools/check_in_class_path.py 4_*.ipynb  # only the ones named
    python3 tools/check_in_class_path.py --save     # run the whole notebook in the
                                                    # repository itself and save its outputs

It needs nbconvert, which is not in requirements.txt: "pip install nbconvert".
It takes a minute or two, so it is not part of the test suite.
"""

import shutil
import sys
import tempfile
from pathlib import Path

import nbformat
from nbconvert.preprocessors import CellExecutionError, ExecutePreprocessor

REPOSITORY = Path(__file__).resolve().parent.parent
PART_B = "# Part B: Going further (after class)"
LEFT_OUT = shutil.ignore_patterns(".git", "output", "__pycache__", ".pytest_cache", "node_modules", "course_review")


def find_notebooks():
    """Return the paths of all course notebooks, relative to the repository."""
    paths = sorted(REPOSITORY.glob("[0-9]_*.ipynb"))
    paths += sorted(REPOSITORY.glob("reference/*.ipynb"))
    paths += sorted(REPOSITORY.glob("git_via_terminal/**/*.ipynb"))
    return [path.relative_to(REPOSITORY) for path in paths]


def part_a_only(notebook):
    """Return a copy of a notebook that stops before its Part B heading."""
    for position, cell in enumerate(notebook.cells):
        if cell.cell_type == "markdown" and cell.source.startswith(PART_B):
            shorter = notebook.copy()
            shorter.cells = notebook.cells[:position]
            return shorter
    raise ValueError(f'no cell starts with "{PART_B}"')


def run(notebook, relative_path, in_place=False):
    """Execute a notebook in a fresh copy of the repository. Raises on an error.

    With in_place, it runs in the repository itself, so that paths printed in
    the saved outputs are the ones a participant sees.
    """
    executor = ExecutePreprocessor(timeout=900, kernel_name="python3")
    if in_place:
        start_folder = str((REPOSITORY / relative_path).parent)
        executor.preprocess(notebook, {"metadata": {"path": start_folder}})
        return
    with tempfile.TemporaryDirectory() as folder:
        copy = Path(folder) / "FM_intro"
        shutil.copytree(REPOSITORY, copy, ignore=LEFT_OUT)
        start_folder = str((copy / relative_path).parent)
        executor.preprocess(notebook, {"metadata": {"path": start_folder}})


def main(paths, save=False):
    """Check each notebook and return the number of failures."""
    failures = 0
    for path in paths:
        in_class = len(path.parts) == 1  # the class notebooks are in the top folder
        for label in ("whole notebook", "Part A alone") if in_class else ("whole notebook",):
            notebook = nbformat.read(REPOSITORY / path, as_version=4)
            try:
                if label == "Part A alone":
                    notebook = part_a_only(notebook)
                saving = save and label == "whole notebook"
                run(notebook, path, in_place=saving)
                if saving:
                    nbformat.write(notebook, REPOSITORY / path)
                print(f"ok      {path}: {label}")
            except (CellExecutionError, ValueError) as error:
                failures += 1
                print(f"FAILED  {path}: {label}\n{error}")
    return failures


if __name__ == "__main__":
    arguments = [name for name in sys.argv[1:] if name != "--save"]
    named = [Path(name).resolve().relative_to(REPOSITORY) for name in arguments]
    sys.exit(1 if main(named or find_notebooks(), save="--save" in sys.argv) else 0)
