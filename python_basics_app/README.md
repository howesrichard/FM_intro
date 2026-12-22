# Python Basics for Financial Modelling

A web app that teaches the Python covered in notebooks 0 to 6, one concept at a time, by
having students write code that solves problems. Each problem has a code box, a **Run**
button and an output panel; **Check answer** tests the code, and a student must solve every
problem in a concept before the next concept unlocks.

| Module | Notebook | Concepts | Problems |
|---|---|---|---|
| 0. Getting started | `0_Prereading_2025` | 4 | 7 |
| 1. Running Python | `1_what_is_python` | 3 | 5 |
| 2. Data types | `2_data_types` | 9 | 12 |
| 3. Control structures | `3_control_structures` | 6 | 11 |
| 4. Working with strings | `4_string_operations` | 8 | 15 |
| 5. Lists, tuples, dictionaries and sets | `5_working_with_lists_tuples_dicts_sets` | 6 | 12 |
| 6. Functions | `6_working_with_functions` | 9 | 13 |

Python runs inside the student's browser (using [Pyodide](https://pyodide.org)), so there is
nothing to install and no server to run. The app is a folder of static files.

## Trying it on your own machine

The app must be served over http; opening `index.html` by double-clicking won't work.

```bash
cd python_basics_app
python -m http.server 8000
```

Then open <http://localhost:8000>. An internet connection is needed, because Pyodide and the
code editor are downloaded from a CDN.

To look through the lessons without solving them, add `?unlock` to the address:
<http://localhost:8000/?unlock>. This opens every concept but does not mark anything as solved.

## Publishing it for students

The simplest host is GitHub Pages. In the repository's **Settings → Pages**, choose
"Deploy from a branch", pick the branch that contains this folder, and the folder `/ (root)`.
The app is then at `https://<user>.github.io/<repo>/python_basics_app/`.

## How answers are checked

Each problem has a `check`: a few lines of Python that run after the student's code. A check
can look at what was printed, at the variables the code created, at how the code is written
(for example, that it contains a `while` loop), and can call the student's functions with
inputs the student hasn't seen.

Many problems start from "given" values shown above the code box. Those problems are checked
several times with different given values, so typing in the answer rather than calculating it
does not pass.

Code that runs for more than 8 seconds (usually an endless loop) is stopped.

## Hints and solutions

After a failed check a student can reveal hints one at a time. After three failed checks they
can reveal a reference solution, but it is not placed in the code box: they still have to
enter working code and pass the check.

## Progress and completion codes

Progress is stored in the student's browser, on their device only. Nothing is sent anywhere,
so you cannot see a class's progress from the app.

Instead, the **My progress** page gives each student a completion code tied to their name and
to the modules they have finished. To check one:

```bash
python tools/verify_code.py "Jane Citizen" FM-7F-412F4210DE
```

This is a deterrent, not real security. Everything runs in the student's browser, so a
determined student could work out how codes are made, and the reference solutions are in
`lessons.json` for anyone who goes looking.

## Changing the lessons

Lessons are written in Python, one file per module, in `lessons_src/`. See
[`lessons_src/README.md`](lessons_src/README.md). After any change:

```bash
python tools/selftest.py    # every solution must pass; every starter must not (needs scipy)
python tools/build.py       # regenerates lessons.json, which is what the app loads
```

Commit `lessons.json` along with your changes.

## What's in the folder

| Path | Purpose |
|---|---|
| `index.html`, `css/`, `js/app.js` | The page: navigation, gating, progress |
| `js/worker.js` | Loads Pyodide and runs code off the main thread |
| `py/harness.py` | Runs and checks student code (used by the app and by the self-test) |
| `lessons_src/` | The lessons, as Python |
| `lessons.json` | Generated from `lessons_src/` by `tools/build.py` |
| `tools/` | `build.py`, `selftest.py`, `verify_code.py` |
