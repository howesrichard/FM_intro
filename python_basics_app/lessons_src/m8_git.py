from _dsl import module, concept, task

URL = "https://github.com/finma/portfolio-tools.git"
P = "portfolio-tools"
README = "# Portfolio Tools\n\nSmall Python tools for analysing a share portfolio.\n"
RETURNS = "def simple_return(start, end):\n    return (end - start) / start\n"
RISK = "def price_range(prices):\n    return max(prices) - min(prices)\n"
FEES = "def after_fees(gross_return, fee):\n    return gross_return - fee\n"


def W(path, text):
    """An edit made in the editor: replace the file's contents."""
    return ["write", f"{P}/{path}", text]


def repo(*steps):
    """Setup steps that create the practice repository and then perform the given steps in it."""
    return [f"mkdir {P}", f"cd {P}", "git init", *steps]


def commit(message, **files):
    """Steps that write files (name=text, with __ for a dot) and commit them."""
    writes = [W(name.replace("__", "."), text) for name, text in files.items()]
    return [*writes, "git add .", f'git commit -m "{message}"']


FIRST = commit("Add README", README__md=README)
SECOND = commit("Add returns calculator", returns__py=RETURNS)
ORIGIN = {"url": URL, "steps": [["write", "README.md", README], "git add .", 'git commit -m "Add README"',
                                ["write", "returns.py", RETURNS], "git add .", 'git commit -m "Add returns calculator"']}
PRIYA = ["remote", [["write", "fees.py", FEES], "git add .", 'git commit -m "Add fee calculation"']]

MODULE = module(
    "git", "Git", "in class you use git with the real GitHub: you open a pull request, review a teammate's, and finish a piece of work as a team of three.", track="tools", intro="""
**Git** records the history of a project as a series of snapshots, so you can see what changed,
go back to an earlier version, and work alongside other people without overwriting each
other. **GitHub** is a website that stores git repositories so they can be shared.

Each problem here has a practice repository with real git inside it. Below the terminal is a
picture of the repository: its commits and branches, and which files are changed or staged.
Each of those words is explained over the next few lessons; for now, just watch the picture
change as you type.

Everything in this module happens inside this page. You do not need a GitHub account, and
nothing you do here touches a real repository.
""",
    concepts=[
        concept("repo", "What a repository is", """
A **repository** (or *repo*) is a project folder whose history git is tracking. You turn an
ordinary folder into one with:

```
git init
```

That creates a hidden folder called `.git` inside your project. Everything git knows, every
snapshot it has taken, lives in there. Your own files are untouched. (You can see it with
`ls -a`. Never edit or delete it by hand.)

The command you will type most often is:

```
git status
```

It tells you which branch you are on and what has changed since the last snapshot. It never
alters anything, so run it whenever you are unsure what state things are in.

Files that git has not been asked to keep track of are called **untracked**.
""", [
            task("init", "Start tracking a project", """
The folder `portfolio-tools` contains two files but is not yet a git repository.

Turn it into one, then ask git for its status.
""",
                 files={f"{P}/README.md": README, f"{P}/returns.py": RETURNS}, cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["is_repo"], ["ran", r"^git\s+status$", "run `git status`"]],
                 solution=["git init", "git status"],
                 hints=["`git init` creates the repository.", "Then `git status`. Both files are listed as untracked."]),
        ]),
        concept("commit", "Staging and committing", """
A snapshot of your project is called a **commit**. Making one takes two steps:

```
git add README.md                  1. stage: choose what goes into the snapshot
git commit -m "Add README"         2. commit: take the snapshot, with a message
```

Between your folder and the repository sits the **staging area**: the list of changes that
will go into the next commit.

```
working folder  --git add-->  staging area  --git commit-->  repository
```

Staging lets you choose. If you have changed five files, you can commit three of them now
and the others later, each with a message that explains it.

- `git add file1 file2` stages particular files
- `git add .` stages everything that has changed in the current folder
- in `git status`, staged changes are shown in green and unstaged ones in red

The **commit message** after `-m` goes in quotes. Write it for a teammate reading the history
in six months: "Add returns calculator", not "stuff".
""", [
            task("first", "Your first commit", """
This repository has one untracked file, `README.md`. Stage it and commit it with a sensible
message.

Run `git status` before and after each step to see how the file's state changes.
""",
                 setup=repo(W("README.md", README)), cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["commits", 1], ["committed", "README.md"], ["message_meaningful"], ["clean"]],
                 solution=["git add README.md", 'git commit -m "Add README"'],
                 hints=["`git add README.md` stages the file.", 'Then `git commit -m "Add README"`. The quotes are needed.']),
            task("choose", "Choose what goes in", """
There are three untracked files. Commit `returns.py` and `risk.py` together, in **one** commit.

Leave `scratch.txt` out: it is a personal note that doesn't belong in the project's history.
""",
                 setup=repo(*FIRST, W("returns.py", RETURNS), W("risk.py", RISK), W("scratch.txt", "call broker re: fees\n")),
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["committed", "returns.py"], ["committed", "risk.py"],
                         ["not_committed", "scratch.txt", {"msg": "`scratch.txt` should not have been committed. Press Reset and try again, staging only the two Python files."}],
                         ["commits", 2, "HEAD", {"msg": "Commit both Python files together, in a single new commit. Press Reset and try again."}],
                         ["message_meaningful"], ["untracked", "scratch.txt"]],
                 solution=["git add returns.py risk.py", 'git commit -m "Add returns and risk tools"'],
                 hints=["Name the files you want: `git add returns.py risk.py`.", "`git add .` would stage `scratch.txt` as well, so don't use it here."]),
        ]),
        concept("cycle", "The change cycle", """
Day-to-day work with git is one short loop:

1. **edit** your files
2. `git status` to see which files changed
3. `git diff` to see exactly what changed, line by line
4. `git add` the changes you want
5. `git commit -m "..."` with a message

In `git diff`, lines starting with `-` (red) were removed and lines starting with `+` (green)
were added. The first few lines (`diff --git`, `---`, `+++`) just name the file and its old
and new versions. A line like `@@ -1,3 +1,5 @@` marks where in the file a change is: the old
version's lines 1 to 3 (3 lines from line 1) became the new version's lines 1 to 5. The
unchanged lines shown around a change are there for context. A file changed in several
places has several of these sections.

`git diff` shows changes you have **not yet staged**; once staged, see them with
`git diff --staged`.

To edit a file here, click it in the Files panel. Your edits are saved automatically.

Commit small and often. A commit that does one thing, with a message that says what, is easy
to understand and easy to undo.
""", [
            task("edit", "Edit, review, commit", """
Open `README.md` in the editor and add this line at the end:

```
## How to use
```

Use `git diff` to review your change, then stage and commit it.
""",
                 setup=repo(*FIRST, *SECOND), cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["file_contains", f"~/{P}/README.md", "## How to use"], ["ran", r"^git\s+diff\b", "reviewed your change with `git diff`"],
                         ["committed_contains", "README.md", "## How to use"], ["clean"]],
                 solution=[W("README.md", README + "\n## How to use\n"), "git diff", "git add README.md", 'git commit -m "Add How to use heading"'],
                 hints=["Click `README.md` in the Files panel, and type the new line at the end.",
                        "Run `git diff` before staging: once a change is staged, plain `git diff` no longer shows it.",
                        "`git add README.md`, then `git commit -m \"...\"`."]),
            task("bugfix", "Fix a bug", """
`returns.py` has a bug: it divides by the **end** price, when a return should be divided by
the **start** price.

Fix it in the editor, and commit the fix with a message that includes the word `fix`.
""",
                 setup=repo(*FIRST, *commit("Add returns calculator", returns__py=RETURNS.replace("/ start", "/ end"))),
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["committed_contains", "returns.py", "/ start"], ["committed_lacks", "returns.py", "/ end"],
                         ["message_matches", "fix", "include the word `fix`"], ["clean"]],
                 solution=[W("returns.py", RETURNS), "git add returns.py", 'git commit -m "Fix return calculation to divide by start price"'],
                 hints=["Change `/ end` to `/ start` on the last line of `returns.py`.",
                        'Then stage and commit: `git commit -m "Fix return calculation"`.']),
        ]),
        concept("log", "Reading history", """
`git log` lists the commits on the current branch, newest first. Each entry shows:

- the commit's **ID**, a long string of letters and digits that uniquely identifies it
- the author and date
- the commit message

`git log --oneline` gives a compact version: a shortened ID and the first line of each
message. The label `(HEAD -> main)` marks the commit you are currently on: `HEAD` is git's
name for "where you are now", and `main` is the branch you are on (branches come later).

A history of clear messages is a record of how and why a project came to be the way it is.
""", [
            task("read", "A message in the history", """
One of the commit messages in this repository's history contains an instruction that was
never carried out. It is in the body of the message, below the first line, so neither the
picture nor `git log --oneline` shows it.

Read the full history, do what the message asks, and commit the result.
""",
                 setup=repo(*FIRST, *SECOND, *commit("Add risk tools\n\nTODO next: add an empty file called CHANGELOG.md", risk__py=RISK),
                            *commit("Add fee calculation", fees__py=FEES)),
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["committed", "CHANGELOG.md", {"msg": "Read the full commit messages with `git log`, do what one of them asks, and commit it."}],
                         ["clean"]],
                 solution=["git log", "touch CHANGELOG.md", "git add CHANGELOG.md", 'git commit -m "Add CHANGELOG"'],
                 hints=["Plain `git log` shows each commit's whole message; `--oneline` shows only the first line.",
                        "Create the file with `touch`, then stage and commit it."]),
        ]),
        concept("undo", "Undoing changes", """
Git makes it safe to experiment, because you can always return to the last commit.

- `git restore returns.py` throws away your **unstaged** edits to a file, putting it back as
  it was. Those edits are gone for good, so be sure.
- `git restore --staged returns.py` **unstages** a file. Your edits stay in the file; they
  are just no longer queued for the next commit.

You don't need to memorise these: `git status` prints the right command for each situation
in brackets.
""", [
            task("discard", "Discard a bad edit", """
Someone has made a mess of `returns.py` and hasn't committed it. Look at the damage with
`git diff`, then put the file back exactly as it was in the last commit.
""",
                 setup=repo(*FIRST, *SECOND, W("returns.py", "def simple_return(start, end):\n    retrun (end - start) * 100 / strat   # ???\n")),
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["unmodified", "returns.py"], ["file_contains", f"~/{P}/returns.py", "/ start"]],
                 solution=["git diff", "git restore returns.py"],
                 hints=["`git status` suggests the command, in brackets.", "`git restore returns.py`"]),
            task("unstage", "Take a file back out", """
Two files have been staged, ready to commit: `risk.py` and, by mistake, `passwords.txt`.

Unstage `passwords.txt` (keep the file itself), then commit `risk.py`.
""",
                 setup=repo(*FIRST, *SECOND, W("risk.py", RISK), W("passwords.txt", "broker login: hunter2\n"), "git add ."),
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["is_file", f"~/{P}/passwords.txt", {"msg": "Keep the file `passwords.txt` itself; only take it out of the staging area. Press Reset and try again."}],
                         ["not_committed", "passwords.txt", {"msg": "`passwords.txt` has been committed, which is what we were trying to avoid. Press Reset and try again."}],
                         ["not_staged", "passwords.txt"], ["committed", "risk.py"]],
                 solution=["git restore --staged passwords.txt", 'git commit -m "Add risk tools"'],
                 hints=["`git restore --staged passwords.txt` unstages it.", "Check with `git status`, then commit."]),
        ]),
        concept("ignore", "Ignoring files", """
Some files should never be committed: passwords and API keys, large data downloads, and
files your tools generate automatically. A file called `.gitignore` tells git to act as if
they aren't there.

Each line of `.gitignore` is a pattern:

```
.env            a particular file
output/         a whole folder
*.log           every file ending in .log
```

To create the file here, run `touch .gitignore`, then click it in the Files panel and type
the patterns in. (Names starting with a dot are hidden from plain `ls`, but the panel shows
them.)

Ignored files stay in your folder but no longer appear in `git status`, and `git add .` skips
them. The `.gitignore` file itself *is* committed, so everyone working on the project ignores
the same things.

Take this seriously with secrets: once a password has been committed and pushed to GitHub, it
is in the history, and deleting the file later does not remove it.
""", [
            task("gitignore", "Keep secrets and clutter out", """
This project has an `.env` file holding an API key, and an `output` folder of generated
reports. Neither belongs in the repository.

Create a `.gitignore` that makes git ignore both, then commit the `.gitignore`.
""",
                 setup=repo(*FIRST, *SECOND, W(".env", "API_KEY=sk-not-a-real-key\n"), W("output/report.txt", "Generated report\n")),
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["not_committed", ".env", {"msg": "`.env` has been committed, so the API key is now in the history. Press Reset and try again: write the `.gitignore` before you stage anything, and check `git status` before you commit."}],
                         ["not_committed", "output/report.txt", {"msg": "The `output` folder has been committed. Press Reset and try again: write the `.gitignore` before you stage anything."}],
                         ["ignored", ".env"], ["ignored", "output/report.txt"], ["committed", ".gitignore"]],
                 solution=["touch .gitignore", W(".gitignore", ".env\noutput/\n"), "git status", "git add .gitignore", 'git commit -m "Ignore secrets and generated output"'],
                 hints=["Create the file with `touch .gitignore`, then click it in the Files panel to edit it.",
                        "It needs two lines: `.env` and `output/`.",
                        "Run `git status`: the ignored files should have vanished from the list. Then add and commit `.gitignore`."]),
        ]),
        concept("branches", "Branches", """
A **branch** is a separate line of work. The main line is called `main`. When you start
something new, such as a feature, a fix or an experiment, you create a branch for it, so
that `main` stays in a working state until your change is ready.

```
git branch                   list branches; * marks the one you are on
git switch -c risk-tools     create a branch called risk-tools and switch to it
git switch main              switch back to main
```

(`git checkout -b risk-tools` and `git checkout main` are the older spellings of the same
commands, and you will see them often.)

A branch is only a label pointing at a commit. Commits you make are added to whichever branch
you are on, and the label moves forward with them. When you switch branch, git changes the
files in your folder to match that branch. Watch the Files panel when you switch.
""", [
            task("create", "Create a branch", """
Create a new branch called `risk-tools` and switch to it.
""",
                 setup=repo(*FIRST, *SECOND), cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["branch_exists", "risk-tools"], ["on_branch", "risk-tools"]],
                 solution=["git switch -c risk-tools"],
                 hints=["`git switch -c risk-tools` does both in one step."]),
            task("work", "Work on a branch", """
You are on a new branch, `risk-tools`, and there is an untracked file `risk.py`.

Commit `risk.py` on this branch, then switch back to `main`. Watch the Files panel as you
switch: `risk.py` vanishes. It isn't lost: it is committed on `risk-tools`, and would come
back if you switched to that branch again. Finish on `main`.
""",
                 setup=repo(*FIRST, *SECOND, "git switch -c risk-tools", W("risk.py", RISK)), cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["commits", 3, "risk-tools", {"msg": "Commit `risk.py` while you are on the `risk-tools` branch."}],
                         ["on_branch", "main"],
                         ["commits", 2, "main", {"msg": "The new commit should be on `risk-tools`, not on `main`. Press Reset and try again."}],
                         ["missing", f"~/{P}/risk.py"]],
                 solution=["git add risk.py", 'git commit -m "Add risk tools"', "git switch main"],
                 hints=["Stage and commit as usual; the commit goes onto the branch you are on.", "Then `git switch main`."]),
        ]),
        concept("merge", "Merging", """
When the work on a branch is ready, you **merge** it into `main`. Switch to the branch you
want to bring the work *into*, then name the branch to bring in:

```
git switch main
git merge risk-tools
```

Two things can happen.

- **Fast-forward.** If `main` hasn't changed since the branch was created, git simply moves
  the `main` label forward to the branch's latest commit.
- **Merge commit.** If both branches have new commits, git combines them and records a new
  commit with two parents, joining the two lines of history. Git reports this as
  `Merge made by the 'ort' strategy.`: "ort" is just the name of its merging method.

After merging, the branch has done its job and can be deleted with
`git branch -d risk-tools`. Its commits are safe: they are part of `main` now.
""", [
            task("ff", "A fast-forward merge", """
The branch `risk-tools` has one commit that `main` doesn't have. Merge it into `main`, then
delete the branch.

You are currently on `risk-tools`.
""",
                 setup=repo(*FIRST, *SECOND, "git switch -c risk-tools", *commit("Add risk tools", risk__py=RISK)),
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["on_branch", "main"], ["committed", "risk.py", {"msg": "`main` doesn't have the work from `risk-tools` yet. Switch to `main`, then merge."}],
                         ["branch_missing", "risk-tools"]],
                 solution=["git switch main", "git merge risk-tools", "git branch -d risk-tools"],
                 hints=["Switch to the branch you are merging *into*: `git switch main`.", "`git merge risk-tools`", "`git branch -d risk-tools`"]),
            task("commit", "A merge commit", """
Both branches have moved on: `main` has a new commit, and so does the branch `fees`. Merge
`fees` into `main`.

Compare the picture before and after: the two lines of history join.
""",
                 setup=repo(*FIRST, *SECOND, "git switch -c fees", *commit("Add fee calculation", fees__py=FEES),
                            "git switch main", *commit("Add risk tools", risk__py=RISK)),
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["on_branch", "main"], ["merged", "fees"], ["merge_commit"], ["clean"]],
                 solution=["git merge fees"],
                 hints=["You are already on `main`, so it is a single command.", "`git merge fees`"]),
        ]),
        concept("conflict", "Merge conflicts", """
Git merges changes automatically when they are in different files, or different parts of the
same file. If two branches change the **same lines**, git cannot know which version you want.
It stops and reports a **merge conflict**.

This is normal, and it is not an error in your repository. Git marks the conflicting part of
the file like this:

```
<<<<<<< HEAD
## Portfolio Tools
=======
## Risk Analysis Tools
>>>>>>> risk-docs
```

Between `<<<<<<< HEAD` and `=======` is the version on your current branch. Between `=======`
and `>>>>>>>` is the version from the branch you are merging in.

To resolve a conflict:

1. open the file and edit it into the version you want: one side, the other, or a
   combination
2. delete the three marker lines
3. `git add` the file to tell git it is resolved
4. `git commit -m "..."` to complete the merge

If you would rather back out, `git merge --abort` returns everything to how it was before the
merge.
""", [
            task("resolve", "Resolve a conflict", """
On `main`, the README gained the heading `## Portfolio Tools`. On the branch `risk-docs`,
the same line became `## Risk Analysis Tools`.

Merge `risk-docs` into `main`. Resolve the conflict so that the README keeps **both**
headings, each on its own line, and complete the merge.
""",
                 setup=repo(*commit("Add README", README__md=README + "\n## Tools\n"), "git switch -c risk-docs",
                            *commit("Describe risk tools", README__md=README + "\n## Risk Analysis Tools\n"), "git switch main",
                            *commit("Describe portfolio tools", README__md=README + "\n## Portfolio Tools\n")),
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["merged", "risk-docs", {"msg": "Start by merging: `git merge risk-docs`. If you have, the merge isn't complete until you commit."}],
                         ["no_markers", f"~/{P}/README.md"],
                         ["committed_contains", "README.md", "## Portfolio Tools"], ["committed_contains", "README.md", "## Risk Analysis Tools"],
                         ["clean"]],
                 solution=[["fail", "git merge risk-docs"], W("README.md", README + "\n## Portfolio Tools\n## Risk Analysis Tools\n"),
                           "git add README.md", 'git commit -m "Merge risk-docs, keeping both headings"'],
                 hints=["`git merge risk-docs` reports the conflict. Then open `README.md` in the editor.",
                        "Delete the three marker lines (`<<<<<<<`, `=======`, `>>>>>>>`), leaving both headings.",
                        "`git add README.md`, then `git commit -m \"Merge risk-docs\"`."]),
            task("abort", "Back out of a merge", """
Merge the branch `experiment` into `main`. It conflicts, and you decide you don't want this
merge after all.

Abort the merge, leaving `main` exactly as it was.
""",
                 setup=repo(*FIRST, *SECOND, "git switch -c experiment",
                            *commit("Try percentage returns", returns__py=RETURNS.replace("/ start", "/ start * 100")), "git switch main",
                            *commit("Round returns", returns__py=RETURNS.replace("(end - start) / start", "round((end - start) / start, 4)"))),
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["ran", r"^git\s+merge\s+--abort$", "aborted a merge with `git merge --abort`"], ["not_merged", "experiment"],
                         ["no_markers", f"~/{P}/returns.py"], ["clean"]],
                 solution=[["fail", "git merge experiment"], "git merge --abort"],
                 hints=["First `git merge experiment`, and look at `returns.py` and `git status`.", "Then `git merge --abort`."]),
        ]),
        concept("remote", "Working with a remote", """
So far everything has happened in one repository on your own machine. A **remote** is another
copy of the repository, usually on GitHub, that you and your teammates share. By convention
it is called `origin`.

```
git clone <url>     download a repository from GitHub, with its whole history
git push            send your new commits up to GitHub
git pull            bring down commits that others have pushed, and merge them in
```

A clone already knows where it came from. A repository you started yourself with `git init`
has to be connected to GitHub once: `git remote add origin <url>` records the address, and
the first `git push -u origin main` sends the branch up and remembers the link (`-u`), so
that plain `git push` works from then on.

Commits are made locally first. Nothing reaches GitHub until you `git push`. `git status`
tells you when your branch is *ahead of* `origin/main` (you have commits to push) or *behind*
it (there are commits to pull).

If a teammate has pushed since you last pulled, your `git push` is **rejected**. Nothing is
wrong: run `git pull` to bring their work in, then push again.

The picture now has a second panel showing the repository on GitHub. This is a pretend GitHub
that lives in this page; pull requests and forks come on Day 1 of the course, with the real thing.
""", [
            task("clone", "Clone a repository", """
A repository called `portfolio-tools` exists on GitHub at:

```
https://github.com/finma/portfolio-tools.git
```

Clone it, then move into the folder that the clone creates.
""",
                 remote=ORIGIN, cwd="~", repo=f"~/{P}",
                 checks=[["is_repo"], ["has_remote"], ["cwd", f"~/{P}"]],
                 solution=[f"git clone {URL}", f"cd {P}"],
                 hints=["`git clone` followed by the address.", "The clone creates a folder named after the repository: `cd portfolio-tools`."]),
            task("push", "Push your work", """
You have cloned `portfolio-tools`. Add this line to the end of `README.md`:

```
Maintained by the FINMA team.
```

Commit the change, then push it to GitHub. Watch the GitHub panel: it changes only when you push.
""",
                 remote=ORIGIN, setup=[f"git clone {URL}", f"cd {P}"], cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["committed_contains", "README.md", "Maintained by the FINMA team."], ["pushed", "main"]],
                 solution=[W("README.md", README + "\nMaintained by the FINMA team.\n"), "git add README.md", 'git commit -m "Add maintainer note"', "git push"],
                 hints=["Edit, `git add`, `git commit` as before.", "Then `git push`. Run `git status` before and after."]),
            task("rejected", "When a push is rejected", """
You have made a commit, but so has your colleague Priya, and she pushed first.

Try to push and read what git says. Then bring Priya's work into your branch, and push again.
""",
                 remote=ORIGIN, setup=[f"git clone {URL}", f"cd {P}", *commit("Add risk tools", risk__py=RISK), PRIYA],
                 cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["has_remote_commits", "main"], ["pushed", "main"], ["committed", "risk.py"], ["committed", "fees.py"]],
                 solution=[["fail", "git push"], "git pull", "git push"],
                 hints=["The rejection message tells you what to do.", "`git pull` merges Priya's commit with yours. Then `git push`."]),
            task("publish", "Publish a new repository", """
This repository exists only on your machine. An empty repository has been created for it on
GitHub at:

```
https://github.com/finma/portfolio-tools.git
```

Connect your repository to it as the remote `origin`, and push your `main` branch.

```
git remote add origin <url>       connect
git push -u origin main           push; -u remembers the link, so plain "git push" works next time
```
""",
                 remote={"url": URL, "steps": []}, setup=repo(*FIRST, *SECOND), cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["has_remote"], ["pushed", "main"]],
                 solution=[f"git remote add origin {URL}", "git push -u origin main"],
                 hints=["`git remote add origin https://github.com/finma/portfolio-tools.git`", "`git push -u origin main`"]),
        ]),
        concept("challenge", "Module challenge: the feature-branch workflow", """
This is the workflow you will use throughout the course, start to finish:

1. create a branch for your change
2. commit your work on the branch
3. switch back to `main` and bring it up to date with `git pull`
4. merge your branch into `main`
5. push `main` to GitHub
6. delete the branch

On a real team, steps 3 to 5 usually happen on GitHub through a **pull request**, where a
teammate reviews your branch before it is merged. Pull requests need the real GitHub, so they
are left for Day 1 of the course, where you will open one and review a teammate's.
""", [
            task("workflow", "From branch to GitHub", """
You have a clone of `portfolio-tools`. Meanwhile, Priya has pushed a new commit to GitHub.

1. Create a branch called `add-volatility` and switch to it.
2. Create a file called `volatility.py` (it can be empty) and commit it on the branch.
3. Switch back to `main` and pull Priya's commit.
4. Merge `add-volatility` into `main`.
5. Push `main` to GitHub.
6. Delete the `add-volatility` branch.
""",
                 remote=ORIGIN, setup=[f"git clone {URL}", f"cd {P}", PRIYA], cwd=f"~/{P}", repo=f"~/{P}",
                 checks=[["committed", "volatility.py", {"msg": "`main` doesn't contain `volatility.py` yet. Commit it on the branch `add-volatility`, then merge that branch into `main`."}],
                         ["on_branch", "main"], ["has_remote_commits", "main"],
                         ["committed", "fees.py"], ["clean"], ["pushed", "main"], ["branch_missing", "add-volatility"]],
                 solution=["git switch -c add-volatility", "touch volatility.py", "git add volatility.py", 'git commit -m "Add volatility module"',
                           "git switch main", "git pull", "git merge add-volatility", "git push", "git branch -d add-volatility"],
                 hints=["`git switch -c add-volatility`, then `touch volatility.py`, `git add volatility.py` and commit.",
                        "`git switch main`, then `git pull`.",
                        "`git merge add-volatility`, then `git push`.",
                        "`git branch -d add-volatility`"]),
        ]),
    ])
