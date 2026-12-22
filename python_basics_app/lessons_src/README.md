# Writing lessons

Each `m<number>_<name>.py` file defines one module as `MODULE = module(...)`. A module holds
concepts, and a concept holds its explanation and one or more problems. Files are loaded in
name order.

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
expect_var("cost", given["shares"] * given["price"], reveal=False)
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
| `hints` | Revealed one at a time after a failed check. |
| `wrong` | Answers that must fail. Only the self-test uses these. |

The markdown supported is small: paragraphs, `### headings`, `- lists`, fenced code blocks,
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
| `expect_var(name, expected, types=None, reveal=True)` | The variable must equal `expected`. With `reveal=False` the message doesn't give the answer away. Floats are compared with a small tolerance. |
| `expect_output(text, reveal=True)` | The printed output must match, ignoring trailing spaces and blank lines at the ends |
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
