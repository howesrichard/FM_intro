# Writing lessons

Each `m<number>_<name>.py` file defines one module as `MODULE = module(...)`. A module holds
concepts, and a concept holds its explanation and one or more problems. Files are loaded in
name order. A module's third argument, `day1`, is one sentence on what Day 1 of the course does
with the module; it is shown on the module's first page after "Day 1 builds on this:". The
app is pre-work and must stand alone, so lesson text never refers to a notebook, the
repository, or anything else a student cannot reach from the app's own page.

```python
concept("variables", "Variables", """
Explanation in markdown...
""", [
    problem("update", "Use and update variables", """
What the student is asked to do, in markdown.
""",
            setup="cash = 10000\nshares = 40\nprice = 150",
            variants=["cash = 5000\nshares = 10\nprice = 20"],
            solution="cost = shares * price\ncash = cash - cost",
            check="""
expect_var("cost", given["shares"] * given["price"])
""",
            hints=["`cost = shares * price`"],
            wrong=["cost = 6000\ncash = 4000"]),
])
```

| Field | Meaning |
|---|---|
| `id` | Short and unique within its parent. A student's progress is stored against it, so changing it resets that problem for everyone. |
| `prompt` | The task. |
| `solution` | A reference answer. The self-test makes sure it passes. |
| `check` | Python that runs after the student's code (see below). |
| `starter` | Code placed in the editor to begin with. It must not pass the check. |
| `setup` | "Given" code, shown read-only and run before the student's code. |
| `variants` | Other versions of `setup`. The answer must pass with each, which defeats typed-in answers. Write the check in terms of `given[...]` rather than fixed numbers. |
| `hints` | Revealed one at a time, whenever the student asks. |
| `wrong` | Answers that must fail. Only the self-test uses these. |

The markdown supported is small: paragraphs, `### headings`, `- lists`, `1. lists`, fenced code blocks,
`` `code` ``, `**bold**` and `*italic*`.

## Writing a check

A check passes if it finishes without a failure. These names are available:

| Name | Use |
|---|---|
| `ns` | The student's variables, as a dictionary |
| `given` | The variables created by `setup`, untouched by the student's code |
| `out` | Everything the code printed |
| `code` | The student's source code |
| `expect(condition, message)` | Fail with `message` unless `condition` is true |
| `var(name, types=None)` | Fetch a variable, failing helpfully if it is missing or the wrong type |
| `expect_var(name, expected, types=None)` | The variable must equal `expected`; the message shows both values. Floats are compared with a small tolerance. |
| `expect_output(text)` | The printed output must match, ignoring trailing spaces and blank lines at the ends; the message shows both |
| `expect_in_output(text)` | The output must contain `text` |
| `expect_printed_number(x)` | Some printed line must be, or end with, a number close to `x` |
| `out_lines()` | The non-blank printed lines |
| `uses("For")`, `expect_uses("While", message)` | Whether the code contains that construct (names are Python `ast` node types: `For`, `While`, `If`, `FunctionDef`, `Subscript`, ...) |
| `calls("sum")`, `expect_calls("range")` | Whether the code calls a function or method of that name |
| `call(name, *args)` | Call the student's function and return its result |
| `call_out(name, *args)` | The same, returning `(result, printed_text)` |
| `expect_call(name, args, expected)` | The call must return `expected` |
| `approx(a, b)` | Equality that tolerates float rounding, including inside lists and dictionaries |

Messages may use backticks for code. The full definitions are in `../py/harness.py`.

## Terminal and git problems

Modules in the "Terminal and Git" track (`track="tools"`) use `task(...)` instead of
`problem(...)`. A task describes a starting state, and checks that must hold afterwards.

```python
task("first", "Your first commit", """
Stage README.md and commit it.
""",
     setup=["mkdir portfolio-tools", "cd portfolio-tools", "git init",
            ["write", "portfolio-tools/README.md", "# Portfolio Tools\n"]],
     cwd="~/portfolio-tools", repo="~/portfolio-tools",
     checks=[["commits", 1], ["committed", "README.md"], ["clean"]],
     solution=["git add README.md", 'git commit -m "Add README"'],
     hints=["`git add README.md` stages the file."])
```

| Field | Meaning |
|---|---|
| `files` | `{path: text}` present at the start, relative to the home folder `~` |
| `folders` | Empty folders present at the start |
| `setup` | Steps performed before the student starts |
| `cwd` | The folder the terminal starts in |
| `repo` | The repository's folder. Turns on the repository picture, and is where git checks look. |
| `remote` | `{"url": ..., "steps": [...]}`: a repository on the pretend GitHub, built by those steps |
| `checks` | A list of `[name, arguments...]`; all must hold, and the first that fails is reported, so put the check whose message matters most first. A final `{"msg": "..."}` replaces the default message; the app already prefixes it with "Not yet.", so don't repeat that. |
| `solution` | Steps that solve the task. The self-test runs them. |

A **step** is one of:

| Step | Meaning |
|---|---|
| `"git add ."` | A command typed in the terminal |
| `["write", path, text]` | An edit in the editor: set the file's contents (path relative to `~`) |
| `["append", path, text]` | Add text to the end of a file |
| `["fail", command]` | A command that is expected to report a problem, such as a merge that conflicts |
| `["interrupt"]` | Press Ctrl+C |
| `["remote", [steps]]` | Steps carried out by a colleague in the pretend GitHub repository |

The checks available, with paths relative to the home folder unless noted:

| Check | Holds when |
|---|---|
| `cwd`, path | The terminal is in that folder |
| `exists` / `missing` / `is_dir` / `is_file`, path | As named |
| `file_is` / `file_contains` / `file_lacks`, path, text | The file's contents match |
| `same_file`, a, b | `b` is an exact copy of `a` |
| `ran`, pattern, description | A successful command matched the regular expression |
| `ran_python`, path | That script was run successfully |
| `interrupted`, mode / `left_python` / `idle` | For the "getting unstuck" problems |
| `is_repo` | `repo` is a git repository |
| `commits` / `min_commits`, n, [branch] | The branch (default: current) has that many commits |
| `on_branch` / `branch_exists` / `branch_missing`, name | As named |
| `clean` | Nothing staged or modified, and no merge in progress |
| `staged` / `not_staged` / `modified` / `unmodified` / `untracked` / `ignored`, path | The file's state (path relative to `repo`) |
| `committed` / `not_committed`, path | The file is in the latest commit (path relative to `repo`) |
| `committed_contains` / `committed_lacks`, path, text | About the committed version of the file |
| `message_matches`, pattern, description | The latest commit message matches |
| `message_meaningful` | The latest commit message isn't a throwaway such as `stuff` |
| `merged` / `not_merged`, branch | Whether the branch's work is in the current branch |
| `merge_commit` | The latest commit has two parents |
| `no_markers`, path | The file has no conflict markers |
| `has_remote` | The repository has a remote called `origin` |
| `pushed`, branch | GitHub has the same latest commit as the local branch |
| `has_remote_commits`, branch | The local branch includes GitHub's latest commit |

The definitions are in `../js/gitshell.js`.
