from _dsl import module, concept, problem

_KW_CHECK = """
import ast
kw = set()
for node in ast.walk(ast.parse(code)):
    if isinstance(node, ast.Call) and getattr(node.func, "id", None) == "loan_payment":
        kw |= {k.arg for k in node.keywords}
expect(kw, "Call `loan_payment` using keyword arguments, such as `years=...`.")
expect({"principal", "annual_rate", "years"} <= kw, "Name all three arguments in your call: `principal=`, `annual_rate=` and `years=`.")
"""

MODULE = module(
    "functions", "Functions", "in class you move functions like these into a file of your own, import them, and read the Black-Scholes function line by line.",
    """
A **function** is a reusable block of code that performs one task. Functions let you write a
calculation once, give it a name, and use it wherever you need it. Financial models are built
out of them: in this module you will write functions to value a bond and price an option.
""",
    [
        concept("define", "Defining and calling functions", """
You define a function with `def`, and it does nothing until you **call** it.

```
def square(x):
    return x * x

result = square(5)
print("The square of 5 is:", result)
```

- `square` is the function's name
- `x` is a **parameter**: a variable that receives whatever value is passed in
- the indented block is the body, which runs each time the function is called
- `return` sends a result back to the caller and ends the function

When you call `square(5)`, the **argument** `5` is assigned to the parameter `x`, the body
runs, and the call is replaced by the returned value, `25`.

In this module, **Check** calls your functions with a range of different inputs, so make sure
they use their parameters rather than fixed numbers.
""", [
            problem("return", "A return calculator", """
Define a function `simple_return(start_price, end_price)` that returns the return on an
investment: the change in price divided by the starting price.

For example, `simple_return(100, 110)` should return `0.1`.
""",
                    solution="def simple_return(start_price, end_price):\n    return (end_price - start_price) / start_price",
                    check="""
expect_call("simple_return", (100, 110), 0.1)
expect_call("simple_return", (80, 60), -0.25)
expect_call("simple_return", (50.0, 50.0), 0.0)
""",
                    hints=["Start with `def simple_return(start_price, end_price):`.", "The body is one line: `return (end_price - start_price) / start_price`."],
                    wrong=["def simple_return(start_price, end_price):\n    return 0.1",
                           "def simple_return(start_price, end_price):\n    print((end_price - start_price) / start_price)"]),
            problem("fv", "Future value", """
Define a function `future_value(principal, rate, years)` that returns the value of `principal`
after it has grown at `rate` a year for `years` years, compounded annually.

Then call your function to find the future value of $1,000 at 5% for 10 years, and store the
result in `fv`.
""",
                    solution="def future_value(principal, rate, years):\n    return principal * (1 + rate) ** years\n\nfv = future_value(1000, 0.05, 10)",
                    check="""
expect_call("future_value", (1000, 0.05, 10), 1000 * 1.05 ** 10)
expect_call("future_value", (250.0, 0.1, 2), 302.5)
expect_call("future_value", (99, 0.2, 0), 99.0)
expect_var("fv", 1000 * 1.05 ** 10)
""",
                    hints=["Future value = principal × (1 + rate) to the power of years.", "After the function, on an unindented line: `fv = future_value(1000, 0.05, 10)`."]),
        ]),
        concept("return", "Return versus print", """
`return` and `print` are easily confused, because at the interactive prompt both seem to
"show the answer". They are quite different.

- `print(value)` displays the value on the screen. The program cannot use it afterwards.
- `return value` hands the value back to the code that called the function, where it can be
  stored in a variable or used in a further calculation.

```
def square_printed(x):
    print(x * x)

def square_returned(x):
    return x * x

a = square_printed(5)     # displays 25, but a is None
b = square_returned(5)    # displays nothing, and b is 25
```

A function with no `return` gives back `None`. In a model, functions should almost always
**return** their results, leaving the caller to decide what to print.

(The next problem uses `round(x, 4)`, which rounds a number to 4 decimal places.)
""", [
            problem("fix", "Fix the function", """
This function works out the right number but the rest of the program can't use it, so the
last line fails. Run it to see the error, then fix the function so that the program prints
the after-fee return `0.09`.
""",
                    starter="def net_return(gross_return, fee):\n    print(gross_return - fee)\n\nresult = net_return(0.10, 0.01)\nprint(round(result, 4))",
                    solution="def net_return(gross_return, fee):\n    return gross_return - fee\n\nresult = net_return(0.10, 0.01)\nprint(round(result, 4))",
                    check="""
expect_call("net_return", (0.10, 0.01), 0.09)
expect_call("net_return", (0.5, 0.2), 0.3)
expect_output("0.09")
""",
                    hints=["`result` is `None`, because the function prints its answer instead of returning it.", "Change `print(...)` inside the function to `return ...`."]),
        ]),
        concept("bond", "A function that values a bond", """
The market-standard bond formula gives the **present value** of a bond's coupons plus the
present value of its face value. (A present value is what a future payment is worth today:
each payment is scaled down by the interest it could have earned in the meantime.)

```
PV = C * (1 - (1 + r) ** -n) / r + F / (1 + r) ** n
```

- `C` is the annual coupon payment (the fixed interest the bond pays each year)
- `r` is the discount rate (the yield to maturity: the return investors currently require)
- `n` is the number of years to maturity
- `F` is the face value (the lump sum repaid when the bond matures)

A function is the natural home for a formula like this: write it once, test it, then value
any bond with a single call. Remember that "to the power of" is `**` in Python, and that the
exponent can be negative: `(1 + r) ** -n`.
""", [
            problem("value", "Bond valuation", """
Define a function `bond_valuation(C, r, n, F)` that returns the present value of a bond using
the formula above.

Then use it to value a bond paying a $50 annual coupon for 10 years with a face value of
$1,000 at a yield of 6%, storing the result in `bond_value`.
""",
                    solution="def bond_valuation(C, r, n, F):\n    PV = C * (1 - (1 + r) ** -n) / r + F / (1 + r) ** n\n    return PV\n\nbond_value = bond_valuation(50, 0.06, 10, 1000)",
                    check="""
def pv(C, r, n, F):
    return C * (1 - (1 + r) ** -n) / r + F / (1 + r) ** n
expect_call("bond_valuation", (50, 0.05, 10, 1000), 1000.0)
expect_call("bond_valuation", (50, 0.06, 10, 1000), pv(50, 0.06, 10, 1000))
expect_call("bond_valuation", (0, 0.1, 2, 121), 100.0)
expect_var("bond_value", pv(50, 0.06, 10, 1000))
""",
                    hints=["Translate the formula a piece at a time: the coupons are `C * (1 - (1 + r) ** -n) / r`.",
                           "The face value part is `F / (1 + r) ** n`.",
                           "A bond whose coupon rate equals its yield is worth its face value, which is a handy test: `bond_valuation(50, 0.05, 10, 1000)` should be 1000."]),
        ]),
        concept("defaults", "Default parameter values", """
A parameter can be given a **default value**, used when the caller doesn't supply one:

```
def bond_valuation(C, n, F, r=0.05):
    PV = C * (1 - (1 + r)**-n) / r + F / (1 + r)**n
    return PV

bond_valuation(50, 10, 1000)          # r is 0.05
bond_valuation(50, 10, 1000, 0.06)    # r is 0.06
```

Parameters with defaults must come **after** those without, which is why `r` has moved to the
end of the list.

A function can even have defaults for every parameter, so that it can be called with no
arguments at all:

```
def print_message(message="Hello, World!"):
    print(message)

print_message()                                  # Hello, World!
print_message("Welcome to Financial Markets!")
```
""", [
            problem("fv", "A default compounding frequency", """
Define `future_value(principal, rate, years, periods_per_year=1)`, which returns the future
value when interest is compounded `periods_per_year` times a year:

```
principal * (1 + rate / periods_per_year) ** (periods_per_year * years)
```

Called with three arguments, it should compound annually.
""",
                    solution="def future_value(principal, rate, years, periods_per_year=1):\n    return principal * (1 + rate / periods_per_year) ** (periods_per_year * years)",
                    check="""
expect_call("future_value", (1000, 0.05, 10), 1000 * 1.05 ** 10)
expect_call("future_value", (1000, 0.12, 1, 12), 1000 * 1.01 ** 12)
expect_call("future_value", (200.0, 0.1, 2, 2), 200 * 1.05 ** 4)
""",
                    hints=["The default goes in the `def` line: `periods_per_year=1`.",
                           "Body: `return principal * (1 + rate / periods_per_year) ** (periods_per_year * years)`."]),
            problem("greet", "With or without arguments", """
Define a function `market_message(market="ASX", status="open")` that **returns** a string in
the form `The ASX is open.`

It should work when called with no arguments, with one, or with two.
""",
                    solution='def market_message(market="ASX", status="open"):\n    return f"The {market} is {status}."',
                    check="""
expect_call("market_message", (), "The ASX is open.")
expect_call("market_message", ("NYSE",), "The NYSE is open.")
expect_call("market_message", ("LSE", "closed"), "The LSE is closed.")
""",
                    hints=["Give both parameters defaults in the `def` line.", 'Return an f-string: `f"The {market} is {status}."`']),
        ]),
        concept("args", "Any number of arguments", """
Putting a `*` before a parameter name lets a function accept any number of arguments. Inside
the function they arrive as a tuple, conventionally called `args`.

```
def calculate_sum(*args):
    return sum(args)

calculate_sum(10, 20)             # 30
calculate_sum(5, 15, 25, 35)      # 80
```

You can loop over `args`, take its `len()`, or pass it to `sum()`, `min()` and `max()`, just
like any other tuple. (There is a matching `**kwargs` for arguments passed by name, which you
will see in library code; you don't need it here.)
""", [
            problem("average", "Average of any number of returns", """
Define `average_return(*returns)` that accepts any number of returns and gives back their
arithmetic mean. For example, `average_return(0.1, 0.2)` should return `0.15`.
""",
                    solution="def average_return(*returns):\n    return sum(returns) / len(returns)",
                    check="""
expect_call("average_return", (0.1, 0.2), 0.15)
expect_call("average_return", (0.05, -0.02, 0.03, 0.10), 0.04)
expect_call("average_return", (0.07,), 0.07)
""",
                    hints=["The `def` line is `def average_return(*returns):`.", "Inside, `returns` is a tuple: use `sum(returns) / len(returns)`."]),
        ]),
        concept("multiple", "Returning more than one value", """
A function can return several values by separating them with commas. They come back as a
tuple, which the caller can unpack:

```
def min_and_max(values):
    return min(values), max(values)

low, high = min_and_max([3, 9, 4])
```

The Black-Scholes model does this. It is the standard formula for pricing an
**option**: a contract giving the right to buy a share (a *call*) at a fixed *strike* price on
a future date. The model gives the option's price and its **delta**, how much that price moves
when the share price moves by $1. You don't need to follow the maths to write the function:
treat the formula as a recipe. In Python it is:

```
d1 = (math.log(S / K) + (r + sigma ** 2 / 2) * T) / (sigma * math.sqrt(T))
d2 = d1 - sigma * math.sqrt(T)
price = S * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2)
delta = norm.cdf(d1)
```

`norm.cdf(x)` is the cumulative standard normal distribution, written `N(x)` in textbooks: the
probability that a standard normal variable is below `x`. The pieces come from two libraries:

```
import math
from scipy.stats import norm     # take just norm out of the scipy.stats library

math.log(x)      # natural logarithm
math.sqrt(x)     # square root
math.exp(x)      # e to the power of x
norm.cdf(x)      # N(x)
```

This `from ... import ...` form brings one name out of a library, so you write `norm.cdf`
rather than `scipy.stats.norm.cdf`. `norm.cdf` gives back a numpy number, which prints as
`np.float64(0.7279)`; it behaves like an ordinary float.

The formula rests on assumptions, and it is only as good as they are. As written here it is
for a **European** call (one that can be exercised only on the final date) on a share that
pays **no dividends** before then. The volatility `sigma` and the rate `r` are **constant** and
quoted per year, and the rate is **continuously compounded**, which is why the strike is
discounted with `math.exp(-r * T)`. Day 1 of the course goes through these, and Day 6 shows
what happens when they do not hold.

`scipy` is a large library, so the first time you run code that imports it the app takes a
little while to download it.
""", [
            problem("range", "Low, high and range", """
Define `price_summary(prices)` that takes a list of prices and returns three values, in this
order: the lowest price, the highest price, and the difference between them.
""",
                    solution="def price_summary(prices):\n    low = min(prices)\n    high = max(prices)\n    return low, high, high - low",
                    check="""
expect_call("price_summary", ([150.75, 153.3, 149.5, 155.0],), (149.5, 155.0, 5.5))
expect_call("price_summary", ([10.0, 4.0, 7.0],), (4.0, 10.0, 6.0))
""",
                    hints=["`min(prices)` and `max(prices)` do the searching for you.", "Return all three, separated by commas."]),
            problem("bs", "Black-Scholes call price and delta (a stretch)", """
This one has more finance in it than the rest of the module. The formula is given above, so
copy it in and put your attention on the function: its parameters, returning two values, and
unpacking them.

Define `black_scholes_call(S, K, T, r, sigma)` that returns two values: the price of a call
option and its delta, using the formulas above.

- `S` current share price, `K` strike price
- `T` time to maturity in years, `r` risk-free rate, `sigma` volatility

Then price a call with `S = 100`, `K = 95`, `T = 1`, `r = 0.05` and `sigma = 0.2`, unpacking
the results into `call_price` and `delta`.
""",
                    starter="import math\nfrom scipy.stats import norm\n\n",
                    solution="import math\nfrom scipy.stats import norm\n\ndef black_scholes_call(S, K, T, r, sigma):\n"
                             "    d1 = (math.log(S / K) + (r + sigma**2 / 2) * T) / (sigma * math.sqrt(T))\n    d2 = d1 - sigma * math.sqrt(T)\n"
                             "    call_price = S * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2)\n    delta = norm.cdf(d1)\n    return call_price, delta\n\n"
                             "call_price, delta = black_scholes_call(100, 95, 1, 0.05, 0.2)",
                    check="""
from statistics import NormalDist
N = NormalDist().cdf
def bs(S, K, T, r, sigma):
    d1 = (math.log(S / K) + (r + sigma ** 2 / 2) * T) / (sigma * math.sqrt(T))
    d2 = d1 - sigma * math.sqrt(T)
    return S * N(d1) - K * math.exp(-r * T) * N(d2), N(d1)
for args in [(100, 95, 1, 0.05, 0.2), (50, 60, 0.5, 0.03, 0.35), (120.0, 100.0, 2, 0.0, 0.25)]:
    got = call("black_scholes_call", *args)
    expect(isinstance(got, tuple) and len(got) == 2,
           "`black_scholes_call` should return two values: the call price and the delta.")
    price, delta = bs(*args)
    label = ", ".join(str(a) for a in args)
    expect(approx(float(got[0]), price, 1e-5), f"The call price for `black_scholes_call({label})` should be about {price:.4f}, but yours is {float(got[0]):.4f}.")
    expect(approx(float(got[1]), delta, 1e-5), f"The delta for `black_scholes_call({label})` should be about {delta:.4f}, but yours is {float(got[1]):.4f}.")
price, delta = bs(100, 95, 1, 0.05, 0.2)
cp = var("call_price")
expect(not isinstance(cp, tuple), "`call_price` holds both returned values, as a tuple. Unpack them into two names: "
                                  "`call_price, delta = black_scholes_call(...)`.")
expect(isinstance(cp, (int, float)) or hasattr(cp, "__float__"), f"`call_price` should be a number, but it is {type(cp).__name__}.")
expect(approx(float(cp), price, 1e-5), "`call_price` doesn't hold the price of the option described.")
d = var("delta")
expect(isinstance(d, (int, float)) or hasattr(d, "__float__"), f"`delta` should be a number, but it is {type(d).__name__}.")
expect(approx(float(d), delta, 1e-5), "`delta` doesn't hold the delta of the option described.")
""",
                    hints=["Work out `d1` first, then `d2 = d1 - sigma * math.sqrt(T)`.",
                           "`d1 = (math.log(S / K) + (r + sigma**2 / 2) * T) / (sigma * math.sqrt(T))`",
                           "Price: `S * norm.cdf(d1) - K * math.exp(-r * T) * norm.cdf(d2)`. Delta: `norm.cdf(d1)`.",
                           "With the values given, the price is about 13.35 and the delta about 0.73."]),
        ]),
        concept("keywords", "Keyword arguments", """
So far you have passed arguments by **position**: the first argument goes to the first
parameter, and so on. You can instead name each argument as you pass it:

```
bond_value = bond_valuation(C=50, n=10, F=1000, r=0.06)
```

Keyword arguments make a call much easier to read, as you no longer have to remember what the
third number means, and they can be given in any order. You will see them constantly when
using libraries such as pandas.
""", [
            problem("call", "Call by name", """
The function `loan_payment` is defined for you below. Call it using **keyword arguments** to
find the monthly payment on a $500,000 loan at an annual rate of 6% over 30 years. Store the
result in `payment`.
""",
                    setup="def loan_payment(principal, annual_rate, years):\n    monthly_rate = annual_rate / 12\n    n = years * 12\n"
                          "    return principal * monthly_rate / (1 - (1 + monthly_rate) ** -n)",
                    solution="payment = loan_payment(principal=500000, annual_rate=0.06, years=30)",
                    check=_KW_CHECK + """
expect_var("payment", given["loan_payment"](500000, 0.06, 30))
""",
                    hints=["Name each argument: `loan_payment(principal=..., annual_rate=..., years=...)`.", "6% is written `0.06`."],
                    wrong=["payment = loan_payment(500000, 0.06, 30)", "payment = loan_payment(principal=500000, annual_rate=6, years=30)"]),
        ]),
        concept("builtins", "Useful built-in functions", """
Python comes with a set of **built-in functions** that are always available, with no import:

```
values = [25, 65, 890, 15]

max(values)            # 890
min(values)            # 15
sum(values)            # 995
len(values)            # 4
abs(-100)              # 100     absolute value
round(55.5)            # 56
round(35.56789, 3)     # 35.568  rounded to 3 decimal places
pow(10, 3)             # 1000    same as 10 ** 3
```

Before writing a loop, it is worth asking whether a built-in already does the job.
""", [
            problem("stats", "Summarise a year of returns", """
Define `summarise(returns)` that takes a list of monthly returns and returns a **dictionary**
with these keys:

- `"best"`: the highest return
- `"worst"`: the lowest return
- `"mean"`: the average return, rounded to 4 decimal places
- `"largest_move"`: the biggest return in absolute terms, ignoring its sign (so a list
  containing `-0.08` and `0.05` gives `0.08`)
""",
                    solution='def summarise(returns):\n    largest = 0\n    for r in returns:\n        if abs(r) > largest:\n            largest = abs(r)\n'
                             '    return {\n        "best": max(returns),\n        "worst": min(returns),\n        "mean": round(sum(returns) / len(returns), 4),\n'
                             '        "largest_move": largest,\n    }',
                    check="""
for rets in ([0.02, -0.08, 0.05, 0.01], [0.031, 0.012, 0.0456], [-0.01, -0.02]):
    want = {"best": max(rets), "worst": min(rets), "mean": round(sum(rets) / len(rets), 4),
            "largest_move": max(abs(r) for r in rets)}
    got = call("summarise", list(rets))
    expect(isinstance(got, dict), "`summarise` should return a dictionary.")
    for key in want:
        expect(key in got, f'The dictionary returned by `summarise` is missing the key `"{key}"`.')
        expect(approx(got[key], want[key]), f'For the returns {rets}, `"{key}"` should be {want[key]}, but yours is {got[key]!r}.')
""",
                    hints=["Build the dictionary in the `return` statement, one key per line.",
                           "The mean is `round(sum(returns) / len(returns), 4)`.",
                           "For the largest move, loop over the returns keeping the biggest `abs(r)` seen so far."]),
        ]),
        concept("isinstance", "Checking types with isinstance", """
Functions sometimes receive values they can't handle. `isinstance(value, type)` tests whether
a value is of a given type, so a function can protect itself:

```
def distance_from_zero(arg):
    if isinstance(arg, (int, float)):
        return abs(arg)
    print("Not Possible")

distance_from_zero(-10)       # 10
distance_from_zero("cat")     # prints Not Possible, and returns None
```

Giving a tuple of types, as in `(int, float)`, tests for any of them.

One function can call another, which is how larger models are assembled from small, tested parts.
""", [
            problem("safe", "A defensive return function", """
Define `safe_return(start_price, end_price)` that returns the simple return
`(end − start) / start`, but returns `None` instead of crashing when:

- either argument is not a number (an `int` or a `float`), or
- the starting price is zero
""",
                    solution="def safe_return(start_price, end_price):\n    if not isinstance(start_price, (int, float)) or not isinstance(end_price, (int, float)):\n"
                             "        return None\n    if start_price == 0:\n        return None\n    return (end_price - start_price) / start_price",
                    check="""
expect_call("safe_return", (100, 110), 0.1)
expect_call("safe_return", (80.0, 60), -0.25)
expect_call("safe_return", ("100", 110), None)
expect_call("safe_return", (100, None), None)
expect_call("safe_return", (0, 110), None)
""",
                    hints=["Test both arguments with `isinstance(x, (int, float))`.",
                           "Return `None` early if either test fails, or if `start_price == 0`.",
                           "Only then do the division."],
                    wrong=["def safe_return(start_price, end_price):\n    return (end_price - start_price) / start_price"]),
            problem("challenge", "Module challenge: a portfolio report", """
Bring it all together. Write two functions.

`position_value(shares, price)` returns the value of one position.

`portfolio_report(holdings, prices, currency="AUD")` takes a dictionary of holdings
(symbol → shares) and a dictionary of prices (symbol → price). It returns **two values**:

1. the total value of the portfolio, as a number
2. a list of strings, one per holding in the order given, each in the form
   `BHP: 100 shares worth AUD 4,550.00`

`portfolio_report` should call `position_value` to do its arithmetic.
""",
                    solution='def position_value(shares, price):\n    return shares * price\n\n'
                             'def portfolio_report(holdings, prices, currency="AUD"):\n    total = 0\n    lines = []\n'
                             '    for symbol, shares in holdings.items():\n        value = position_value(shares, prices[symbol])\n        total += value\n'
                             '        lines.append(f"{symbol}: {shares} shares worth {currency} {value:,.2f}")\n    return total, lines',
                    check="""
expect_call("position_value", (100, 45.5), 4550.0)
expect_call("position_value", (3, 2.5), 7.5)
cases = [({"BHP": 100, "CBA": 20}, {"BHP": 45.5, "CBA": 110.25, "WES": 62.0}, ()),
         ({"AAPL": 1500}, {"AAPL": 150.754}, ("USD",))]
for holdings, prices, extra in cases:
    cur = extra[0] if extra else "AUD"
    total = sum(n * prices[s] for s, n in holdings.items())
    lines = [f"{s}: {n} shares worth {cur} {n * prices[s]:,.2f}" for s, n in holdings.items()]
    got = call("portfolio_report", dict(holdings), dict(prices), *extra)
    expect(isinstance(got, tuple) and len(got) == 2, "`portfolio_report` should return two values: the total and the list of lines.")
    expect(isinstance(got[0], (int, float)) and approx(got[0], total), f"The total for the holdings {holdings} should be {total}, but yours is {got[0]!r}.")
    expect(isinstance(got[1], list), "The second value returned should be a list of strings.")
    expect(got[1] == lines, "The report lines aren't quite right.\\nExpected:\\n" + "\\n".join(lines) + "\\nYours:\\n" + "\\n".join(str(x) for x in got[1]))
calls_helper = False
import ast
for node in ast.walk(ast.parse(code)):
    if isinstance(node, ast.FunctionDef) and node.name == "portfolio_report":
        calls_helper = any(isinstance(n, ast.Call) and getattr(n.func, "id", None) == "position_value" for n in ast.walk(node))
expect(calls_helper, "Have `portfolio_report` call `position_value` to work out each position's value.")
""",
                    hints=["Write and test `position_value` first.",
                           "In `portfolio_report`, start with `total = 0` and `lines = []`, then loop over `holdings.items()`.",
                           'Each line is an f-string: `f"{symbol}: {shares} shares worth {currency} {value:,.2f}"`.',
                           "Finish with `return total, lines`."]),
        ]),
    ])
