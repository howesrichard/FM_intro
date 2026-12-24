# Python, Terminal and Git Basics for Financial Modelling

A web app that prepares students for the Financial Modelling course by having them **do**
things: write Python that solves problems, type commands in a practice terminal, and work
with a real git repository. A student must solve every problem in a concept before the next
concept unlocks.

There are two tracks. Each is gated internally, but they are independent of each other, so
students can start either at any time. The suggested order is Python first.

| Track | Module | Concepts | Problems |
|---|---|---|---|
| Python basics | 0. Getting started | 4 | 7 |
| | 1. Running Python | 3 | 5 |
| | 2. Data types | 8 | 17 |
| | 3. Control structures | 6 | 11 |
| | 4. Working with strings | 8 | 15 |
| | 5. Lists, tuples, dictionaries and sets | 7 | 20 |
| | 6. Functions | 9 | 13 |
| Terminal and Git | 7. The terminal | 9 | 22 |
| | 8. Git | 11 | 20 |

The app is the **pre-work** for the course and stands alone. A student needs only its address
and a browser: no GitHub account, no repository, no notebook. Day 1 of the course assumes it
is done, checks it in the first half hour and does not teach it again. Each module's first
page says what Day 1 builds on it. A longer written version of the Python modules is kept in
the repository's `reference/` folder for anyone who wants to read around a topic; the app
never sends a student there.

Everything runs inside the student's browser, so there is nothing to install and no server to
run. The app is a folder of static files.

## Trying it on your own machine

The app must be served over http; opening `index.html` by double-clicking won't work.

```bash
cd python_basics_app
python -m http.server 8000
```

Then open <http://localhost:8000>. An internet connection is needed, because Python, the code
editor and the git engine are downloaded from a CDN.

To look through the lessons without solving them, add `?unlock` to the address:
<http://localhost:8000/?unlock>. This opens every concept but does not mark anything as solved.

## Publishing it for students

The simplest host is GitHub Pages. In the repository's **Settings → Pages**, choose
"Deploy from a branch", pick the branch that contains this folder, and the folder `/ (root)`.
The app is then at `https://<user>.github.io/<repo>/python_basics_app/`.

## The Python track

Each problem has a code box, a **Run** button and an output panel. **Check answer** runs a
`check`: a few lines of Python that look at what was printed, at the variables the code
created, at how the code is written (for example, that it contains a `while` loop), and that
call the student's functions with inputs the student hasn't seen.

Many problems start from "given" values shown above the code box. Those problems are checked
several times with different given values, so typing in the answer rather than calculating it
does not pass. Code that runs for more than 8 seconds (usually an endless loop) is stopped.

## The Terminal and Git track

Each problem has a practice workspace laid out like GitHub Codespaces: a file tree, an editor
(click a file to open it), and a terminal. Git problems add a picture of the repository: what
is changed, what is staged, and the commits and branches as a graph. Problems about remotes
add a second graph for a pretend GitHub.

**Check answer** looks at the result (which files exist, what has been committed, which
branch is merged, whether GitHub has the commits), not at the commands typed, so any correct
route passes. **Reset** restores the starting state.

Things to know about the practice terminal:

- **Git is real; the terminal is a simplified one.** Commits, branches, merges and conflicts
  are produced by a real git engine ([isomorphic-git](https://isomorphic-git.org)). The
  wording of git's messages follows real git closely but is not identical.
- **Only the commands taught are available.** These are `pwd`, `ls`, `cd`, `mkdir`, `touch`,
  `cat`, `head`, `tail`, `cp`, `mv`, `rm`, `rmdir`, `echo`, `clear`, `history`, `code`,
  `python`, and the git commands `init`, `status`, `add`, `commit`, `diff`, `log`, `restore`,
  `reset` (to unstage), `branch`, `switch`, `checkout`, `merge`, `clone`, `remote`, `push`,
  `pull`, `fetch` and `config`. Anything else gets a message saying it isn't available here.
  Several commands can go on one line with `&&`, and `*` wildcards work as in bash (`?` and
  `[...]` patterns do not).
- **GitHub is pretend.** Clone, push and pull work against a second repository inside the
  page. Pull requests, forks and reviews are not simulated; those need the real GitHub.
- **Workspaces are not saved.** A problem's files go back to their starting state when the
  page is reloaded. Which problems have been solved is saved.

## Hints and solutions

A student can reveal hints one at a time whenever they like. After three failed checks they
can also reveal a reference solution, but it is not entered for them: they still have to type
working code or commands and pass the check.

## Progress and completion codes

Progress is stored in the student's browser, on their device only. Nothing is sent anywhere,
so you cannot see a class's progress from the app.

Instead, the **My progress** page gives each student a completion code tied to their name and
to the modules they have finished. A student has finished the pre-work when all nine modules
are done; the page then asks them to email their name and code to the address set as
`SEND_TO` at the top of `js/app.js`. A code for all nine modules starts `FM-1FF-`.

To check one code, or a file of them (one `name,code` per line):

```bash
python tools/verify_code.py "Jane Citizen" FM-7F-412F4210DE
python tools/verify_code.py --file codes.csv
```

The codes depend on the number and order of the modules, and a student's progress is stored
against each problem's id. So do not reorder, add or remove modules, or rename a problem's
id, while a class is part-way through. Adding a problem is safe for codes already sent, but a
student who had finished that module will find it open again until they solve the new one.

This is a deterrent, not real security. Everything runs in the student's browser, so a
determined student could work out how codes are made, and the reference solutions are in
`lessons.json` for anyone who goes looking.

## Changing the lessons

Lessons are written in Python, one file per module, in `lessons_src/`. See
[`lessons_src/README.md`](lessons_src/README.md). After any change:

```bash
python tools/selftest.py              # Python problems (needs scipy)
python tools/build.py                 # regenerates lessons.json, which is what the app loads
npm install                           # once: fetches the git engine for the next step
node tools/selftest_workspace.js      # terminal and git problems
```

Both self-tests confirm that every reference solution passes and that every starting point
does not. Commit `lessons.json` along with your changes.

## What's in the folder

| Path | Purpose |
|---|---|
| `index.html`, `css/`, `js/app.js` | The page: navigation, gating, progress |
| `js/worker.js`, `py/harness.py` | Run and check Python code, off the main thread |
| `js/gitshell.js`, `js/memfs.js` | The practice terminal, its git commands and checks, and its in-memory files |
| `js/workspace.js` | The file tree, editor, terminal and repository picture |
| `js/vendor/buffer.min.js` | A small third-party library (MIT) that the git engine needs in a browser |
| `lessons_src/` | The lessons, as Python |
| `lessons.json` | Generated from `lessons_src/` by `tools/build.py` |
| `tools/` | `build.py`, `selftest.py`, `selftest_workspace.js`, `verify_code.py` |
| `package.json` | Only for `tools/selftest_workspace.js` |
