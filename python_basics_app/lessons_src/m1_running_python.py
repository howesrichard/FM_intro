from _dsl import module, concept, problem

MODULE = module(
    "running", "Running Python", "in class you run Python three ways (in a notebook, as a script and at the interactive prompt) and see what a notebook remembers between runs.",
    """
Python is an *interpreted* language: there is nothing to build first; a program called the
Python interpreter reads your instructions one at a time and carries them out. There are
two basic ways of running it, at the interactive prompt and from a `.py` file.
This module is about what happens when your code runs, and what to do when it doesn't.
""",
    [
        concept("order", "Top to bottom", """
Python runs a program one line at a time, from the top to the bottom. A line can only use
things that earlier lines have already created.

```
price = 100          # runs first: store 100 under the name "price"
print(price * 2)     # runs second: uses it
```

Swap those two lines and the program fails, because when Python reaches `print(price * 2)`
it has not yet been told what `price` is.
""", [
            problem("reorder", "Put the lines in order", """
These lines are in the wrong order. Rearrange them so the program prints `1050.0`.
""",
                    starter="print(value)\nvalue = principal * (1 + rate)\nrate = 0.05\nprincipal = 1000",
                    solution="rate = 0.05\nprincipal = 1000\nvalue = principal * (1 + rate)\nprint(value)",
                    check="""
expect_var("value", 1050.0)
expect_printed_number(1050.0)
""",
                    hints=["`value` needs `principal` and `rate`, so those two lines must come first.",
                           "`print(value)` must be the last line."]),
        ]),
        concept("errors", "Reading error messages", """
Everyone's code produces errors, all the time. An error message is Python telling you what went
wrong and where, and learning to read one is a core skill.

```
Line 2:
    print(pricee)
NameError: name 'pricee' is not defined
```

Read it from the bottom up:

- the **last line** names the type of error and gives the details
- the **line number** tells you where Python was when it gave up

A `NameError` means Python met a name it doesn't know, usually a typo. A `SyntaxError` means
the line isn't valid Python, usually a missing bracket, quote or colon. With a `SyntaxError`
the real mistake is sometimes on the line *before* the one reported.

Press **Run** on each problem below to see the error before you fix it.
""", [
            problem("name", "Fix the NameError", """
Run this code, read the error, and fix it so that it prints `302.5`.
""",
                    starter="share_price = 121\nshares = 2.5\nprint(share_prise * shares)",
                    solution="share_price = 121\nshares = 2.5\nprint(share_price * shares)",
                    check="expect_printed_number(302.5)",
                    hints=["Compare the spelling of the name on line 3 with the name on line 1."]),
            problem("syntax", "Fix the SyntaxErrors", """
This code has two mistakes. Fix them so it prints:

```
Portfolio value
2500
```

Fix one, run it again, then read the next error.
""",
                    starter='print("Portfolio value)\nprint(100 * (20 + 5)',
                    solution='print("Portfolio value")\nprint(100 * (20 + 5))',
                    check='expect_output("Portfolio value\\n2500")',
                    hints=["Text needs a quote at both ends.", "Every opening bracket needs a closing bracket."]),
        ]),
        concept("script", "Interactive prompt versus script", """
There are two basic ways to run Python.

At the **interactive prompt** (`>>>`) you type one line and Python immediately shows its value:

```
>>> 2 + 3
5
```

In a **script**, a `.py` file run by typing `python example.py` in the terminal (which has
its own module later), Python runs all the lines but only shows what you explicitly
`print()`. A line such as `2 + 3` is calculated and then thrown away.

The code box in this app behaves like a script. So does most of the code you will write in
this course.
""", [
            problem("silent", "Make the script speak", """
Run this script: it prints nothing, because the results are never printed. Change it so it
prints both results, each on its own line.
""",
                    starter="2 + 3\n10 * 1.5",
                    solution="print(2 + 3)\nprint(10 * 1.5)",
                    check='expect_output("5\\n15.0")',
                    hints=["Wrap each calculation in `print(...)`."]),
            problem("example", "The example.py script", """
`print()` can show several things at once if you separate them with commas; it puts a space
between them.

Complete this script so that it prints:

```
Hello, World!
The sum of 2 and 3 is: 5
```

Use the variable `result` in the second `print`, not the number 5.
""",
                    starter='# example.py\nprint("Hello, World!")\n\nresult = 2 + 3\n',
                    solution='print("Hello, World!")\n\nresult = 2 + 3\nprint("The sum of 2 and 3 is:", result)',
                    check="""
expect_output("Hello, World!\\nThe sum of 2 and 3 is: 5")
import ast
used = any(isinstance(n, ast.Name) and n.id == "result" and isinstance(n.ctx, ast.Load) for n in ast.walk(ast.parse(code)))
expect(used, "Use the variable `result` in your `print`, rather than typing 5.")
""",
                    hints=["Add a second `print` that shows two things, the text and then `result`, separated by a comma.",
                           '`print("The sum of 2 and 3 is:", result)` prints the text, a space, then the value.']),
        ]),
    ])
