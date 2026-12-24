from _dsl import module, concept, problem

MODULE = module(
    "start", "Getting started", "you write and run Python from the first hour, in documents called notebooks.",
    """
This app is the preparation for the Financial Modelling course. Finish it before Day 1: the
course starts where the app stops. Everything runs in this page, so there is nothing to
install and no account to create.

We use Python for financial modelling because it automates repetitive work, handles large sets
of data, has strong numerical libraries, and leaves a record of every step that someone else
can run again. This module gets you writing your first lines of it.

When you have finished all nine modules, open **My progress** (top right), enter your name,
and send your name and the completion code shown there to your instructor before Day 1; the
page tells you where. Your progress is kept in this browser on this device, so do the whole app
in the same browser.
""",
    [
        concept("print", "Your first program", """
Each problem in this app has a code box, a **Run** button and an output panel.

- **Run** executes your code and shows whatever it prints. Use it as often as you like to experiment.
- **Check answer** runs your code and tests whether it solves the problem. You need to pass every
  problem in a concept to unlock the next one.

The first tool you need is `print()`, which displays a value. Text (called a *string*) goes
inside quotes; numbers do not.

```
print("Hello, World!")
print(42)
```

Each `print()` starts a new line of output.
""", [
            problem("hello", "Say hello", """
Print exactly this text:

```
Hello, Financial Modelling!
```
""",
                    solution='print("Hello, Financial Modelling!")',
                    check='expect_output("Hello, Financial Modelling!")',
                    hints=["Put the text inside quotes, inside the brackets of `print()`.",
                           "Capital letters, the comma and the exclamation mark all matter."],
                    wrong=['print("hello, financial modelling!")']),
            problem("two-lines", "Two lines", """
Print the ticker `AAPL` on the first line and the number `150.75` on the second line. (A
*ticker* is the short code a share trades under.)
""",
                    solution='print("AAPL")\nprint(150.75)',
                    check="""
expect_output("AAPL\\n150.75")
import ast
numbers = [n.value for n in ast.walk(ast.parse(code)) if isinstance(n, ast.Constant) and isinstance(n.value, (int, float))]
expect(150.75 in numbers, "Print `150.75` as a number, without quotes. Quotes would make it text.")
""",
                    hints=["Use two `print()` statements, one per line of code.", "The text goes in quotes; the number doesn't."],
                    wrong=['print("AAPL")\nprint("150.75")']),
        ]),
        concept("arithmetic", "Python as a calculator", """
Python does arithmetic with the usual symbols:

- `+` add, `-` subtract, `*` multiply, `/` divide
- `**` raise to a power, so `1.05 ** 10` is 1.05 to the power of 10
- brackets `( )` control the order, exactly as in maths

```
print(100 * 1.05)
print((110 - 100) / 100)
```

Note that there is no `^` for powers as in Excel: in Python it is `**`.
""", [
            problem("fv", "Future value", """
$1,000 is invested at 5% a year for 10 years, compounded annually. Print its future value,
which is `1000 × 1.05¹⁰`.

Let Python do the calculation; don't work it out yourself.
""",
                    solution="print(1000 * 1.05 ** 10)",
                    check="""
expect(uses("BinOp"), "Let Python do the arithmetic: write the calculation inside `print()`.")
expect_printed_number(1000 * 1.05 ** 10)
""",
                    hints=["The power operator is `**`.", "Try `print(1000 * 1.05 ** 10)`."],
                    wrong=["print(1628.894626777442)"]),
            problem("ret", "A simple return", """
A share was bought at $80 and sold at $92. Print the return as a decimal: the gain divided by
the purchase price.
""",
                    solution="print((92 - 80) / 80)",
                    check="""
expect(uses("BinOp"), "Let Python do the arithmetic: write the calculation inside `print()`.")
expect_printed_number(0.15, msg="That isn't the return. Without brackets, division happens before subtraction.")
""",
                    hints=["Return = (sale price − purchase price) / purchase price.",
                           "You need brackets around the subtraction."],
                    wrong=["print(92 - 80 / 80)"]),
        ]),
        concept("comments", "Comments", """
Anything after a `#` on a line is a **comment**. Python ignores it; it is there for the people
reading the code, including you in three months' time.

```
# Price of one share
print(150.75)   # a comment can also follow code
```

Good comments explain *why* the code does something. You will see them throughout the course.
""", [
            problem("fix", "Turn the notes into comments", """
The code below has two explanatory notes that were not marked as comments, so Python tries to
run them and fails. Fix the code **without deleting the notes** so that it prints `1500`.
""",
                    starter="Number of shares traded\nprint(1500)   show the volume",
                    solution="# Number of shares traded\nprint(1500)   # show the volume",
                    check="""
expect(code.count("#") >= 2, "Keep both notes, and mark each one as a comment with `#`.")
expect("shares traded" in code and "show the volume" in code, "Keep both notes rather than deleting them.")
expect_output("1500")
""",
                    hints=["Put a `#` in front of each note.", "The second note is on the same line as the code: put the `#` just before `show`."]),
        ]),
        concept("libraries", "Borrowing tools with import", """
Much of Python's power comes from **libraries**: collections of ready-made tools. You will
meet several (`pandas`, `numpy`, `matplotlib`) on Day 1 of the course. You bring
a library into your program with `import`.

The `math` library comes with Python:

```
import math

print(math.sqrt(16))    # square root: 4.0
print(math.log(2))      # natural logarithm
print(math.exp(1))      # e to the power of 1
```

After `import math`, you reach a tool inside the library with a dot: `math.sqrt`.
""", [
            problem("logret", "A log return", """
A share price moves from $100 to $105. Print the **log return**, the natural logarithm of
`105 / 100`.
""",
                    solution="import math\nprint(math.log(105 / 100))",
                    check="""
expect(uses("Import", "ImportFrom"), "Start with `import math`.")
expect_printed_number(math.log(1.05))
""",
                    hints=["Start with `import math` on its own line.", "The natural logarithm is `math.log(...)`."],
                    wrong=["print(0.04879016416943205)"]),
            problem("vol", "Annualising volatility", """
A share has a daily volatility of 1.2% (`0.012`). Print its annualised volatility: the daily
figure multiplied by the square root of 252, the number of trading days in a year. Use
`math.sqrt` for the square root.
""",
                    solution="import math\nprint(0.012 * math.sqrt(252))",
                    check="""
expect(uses("Import", "ImportFrom"), "Start with `import math`.")
expect_printed_number(0.012 * math.sqrt(252))
""",
                    hints=["The square root is `math.sqrt(...)`."]),
        ]),
    ])
