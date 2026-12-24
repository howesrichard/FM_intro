from _dsl import module, concept, problem

MODULE = module(
    "control", "Control structures", "conditions and loops are used from the first exercise and are not taught again.",
    """
So far your programs have run every line once, in order. **Control structures** let a program
make decisions (`if`) and repeat work (`for` and `while`). Almost every financial model is
built from these three.
""",
    [
        concept("if", "If statements", """
An `if` statement runs a block of code only when a condition is true. `else` gives the
alternative.

```
stock_price = 150.75
threshold = 100.00

if stock_price > threshold:
    print("The stock price is above the threshold.")
else:
    print("The stock price is below the threshold.")
```

Two details matter a great deal:

- the `if` and `else` lines end with a **colon**
- the lines that belong to them are **indented** by four spaces. Indentation is how Python
  knows which lines are inside the block.

The editor indents for you after a colon. To leave the block, press Backspace once at the
start of a new line to get back to the margin, and carry on typing there.

The `else` part is optional. When there are more than two cases, `elif` ("else if") adds
further conditions in between:

```
if change > 0:
    print("up")
elif change < 0:
    print("down")
else:
    print("unchanged")
```
""", [
            problem("threshold", "Above or below?", """
Using the given `stock_price` and `threshold`, print `Above` if the price is greater than the
threshold, and `Below` otherwise.
""",
                    setup="stock_price = 150.75\nthreshold = 100.00",
                    variants=["stock_price = 80.0\nthreshold = 100.0"],
                    solution='if stock_price > threshold:\n    print("Above")\nelse:\n    print("Below")',
                    check="""
expect_uses("If", "Use an `if` statement.")
expect_output("Above" if given["stock_price"] > given["threshold"] else "Below")
""",
                    hints=["Start with `if stock_price > threshold:` and don't forget the colon.",
                           "Indent the `print` lines by four spaces."],
                    wrong=['print("Above")']),
            problem("signal", "A trading signal", """
An analyst has a `target_price` for a share. Create a variable `signal` that holds the text
`BUY` if the `current_price` is below the target, and `HOLD` otherwise.
""",
                    setup="current_price = 42.5\ntarget_price = 50.0",
                    variants=["current_price = 55.0\ntarget_price = 50.0", "current_price = 50.0\ntarget_price = 50.0"],
                    solution='if current_price < target_price:\n    signal = "BUY"\nelse:\n    signal = "HOLD"',
                    check="""
expect_var("signal", "BUY" if given["current_price"] < given["target_price"] else "HOLD", str)
""",
                    hints=["You can assign to a variable inside each branch of the `if`."],
                    wrong=['signal = "BUY"']),
        ]),
        concept("for-list", "For loops", """
A `for` loop runs a block of code once for each item in a sequence.

```
historical_prices = [150.75, 153.30, 149.50, 155.00, 157.25]

for price in historical_prices:
    print("Stock price:", price)
```

Each time round, the variable `price` holds the next item from the list. You choose that
name. As with `if`, the line ends in a colon and the block is indented.

The square brackets make a **list**: several values kept together, in order. You can also
pick out a single item by its **position**, counting from zero: `historical_prices[0]` is
`150.75`, the first price, and `historical_prices[1]` is the second. Lists get a module of
their own later; for now you only need to loop over one and read an item out.

A very common pattern is to build up a result as you go, starting from zero:

```
total = 0
for price in historical_prices:
    total = total + price       # can also be written: total += price
print(total)
```
""", [
            problem("each", "Print each price", """
Loop over the given `prices` and print each one on its own line.
""",
                    setup="prices = [150.75, 153.3, 149.5, 155.0, 157.25]",
                    variants=["prices = [10.0, 20.5]"],
                    solution="for price in prices:\n    print(price)",
                    check="""
expect_uses("For", "Use a `for` loop.")
expect_output("\\n".join(str(p) for p in given["prices"]))
""",
                    hints=["`for price in prices:` then an indented `print(price)`."]),
            problem("sum", "Total dividends", """
`dividends` lists the dividends received this year. Use a `for` loop to add them up into a
variable called `total`.

(Python has a built-in `sum()` that does this, but here the point is to practise the loop.)
""",
                    setup="dividends = [0.22, 0.23, 0.23, 0.24]",
                    variants=["dividends = [1.5, 2.5, 3.0]"],
                    solution="total = 0\nfor d in dividends:\n    total += d",
                    check="""
expect_uses("For", "Use a `for` loop to add up the dividends.")
expect(not calls("sum"), "Practise the loop here rather than using `sum()`.")
expect_var("total", sum(given["dividends"]))
""",
                    hints=["Create `total = 0` before the loop.", "Inside the loop, add the current item: `total += d`."]),
        ]),
        concept("for-dict", "Looping over a dictionary", """
A **dictionary** pairs each **key** with a **value**, here each symbol with its price. Curly
brackets make one, and square brackets look a value up by its key: `stock_prices["AAPL"]`
is `150.75`.

To loop over a dictionary, use `.items()`, which hands you each key and its value together:

```
stock_prices = {"AAPL": 150.75, "GOOGL": 2800.50, "MSFT": 299.00}

for symbol, price in stock_prices.items():
    print(symbol, price)
```

Notice the two loop variables, separated by a comma: the first receives the key, the second
the value.

The key from one dictionary can be used to look something up in another. If `holdings` maps
symbols to share counts and `prices` maps symbols to prices, then inside
`for symbol, shares in holdings.items():` the matching price is `prices[symbol]`.
""", [
            problem("each", "Print a price list", """
Loop over the given `stock_prices` dictionary and print each symbol followed by its price,
one stock per line, like this:

```
AAPL 150.75
```
""",
                    setup='stock_prices = {"AAPL": 150.75, "GOOGL": 2800.5, "MSFT": 299.0}',
                    variants=['stock_prices = {"BHP": 45.5, "CBA": 110.25}'],
                    solution="for symbol, price in stock_prices.items():\n    print(symbol, price)",
                    check="""
expect_uses("For", "Use a `for` loop.")
expect_output("\\n".join(f"{s} {p}" for s, p in given["stock_prices"].items()))
""",
                    hints=["`for symbol, price in stock_prices.items():`", "`print(symbol, price)` prints both with a space between."]),
            problem("value", "Value a portfolio", """
`holdings` maps each symbol to the number of shares held, and `prices` maps each symbol to
its price. Create `portfolio_value`, the total value of the portfolio.
""",
                    setup='holdings = {"AAPL": 10, "GOOGL": 2, "MSFT": 5}\nprices = {"AAPL": 150.0, "GOOGL": 2800.0, "MSFT": 300.0}',
                    variants=['holdings = {"BHP": 100, "CBA": 20}\nprices = {"CBA": 110.0, "BHP": 45.0, "WES": 60.0}'],
                    solution="portfolio_value = 0\nfor symbol, shares in holdings.items():\n    portfolio_value += shares * prices[symbol]",
                    check="""
expect_var("portfolio_value", sum(n * given["prices"][s] for s, n in given["holdings"].items()))
""",
                    hints=["Loop over `holdings.items()` to get each symbol and its number of shares.",
                           "Inside the loop, look the price up with `prices[symbol]`."]),
        ]),
        concept("range", "Counting with range", """
To repeat something a set number of times, loop over `range()`:

```
for i in range(3):
    print(i)          # prints 0, then 1, then 2
```

`range(3)` counts from 0 up to, but **not including**, 3. `range(1, 4)` counts 1, 2, 3.

Because list positions also start at zero, `range(len(my_list))` gives every valid position
in a list, which is useful when you need to compare an item with its neighbour:

```
prices = [100.0, 101.5, 99.0]

for i in range(1, len(prices)):
    print(prices[i] - prices[i - 1])     # today's price minus yesterday's
```

Starting the range at 1 skips the first day, which has no day before it.
""", [
            problem("compound", "Year by year", """
An account starts with `balance` and earns `rate` interest each year. Use a `for` loop with
`range()` to print the balance at the end of each year, one per line, for the number of years
given as `years`.

With the values shown, the first two lines of output are `1050.0` and `1102.5`.
""",
                    setup="balance = 1000.0\nrate = 0.05\nyears = 4",
                    variants=["balance = 200.0\nrate = 0.5\nyears = 2"],
                    solution="for year in range(years):\n    balance = balance * (1 + rate)\n    print(balance)",
                    check="""
expect_uses("For", "Use a `for` loop.")
expect_calls("range")
b = given["balance"]
want = []
for _ in range(given["years"]):
    b = b * (1 + given["rate"])
    want.append(b)
got = out_lines()
expect(len(got) == len(want), f"I expected {len(want)} lines of output, one per year, but got {len(got)}.")
for i, (g, w) in enumerate(zip(got, want), start=1):
    try:
        ok = approx(float(g), w)
    except ValueError:
        ok = False
    expect(ok, f"Line {i} of your output is `{g}`, but the balance at the end of year {i} should be `{w}`. "
               + ("Is the balance being updated inside the loop, so that each year builds on the last?" if i > 1
                  else "Print just the number each year."))
""",
                    hints=["`for year in range(years):` runs the block `years` times.",
                           "Inside the loop, update the balance and then print it."]),
        ]),
        concept("while", "While loops", """
A `while` loop repeats its block for as long as a condition stays true. Use it when you don't
know in advance how many repetitions you need.

```
principal = 1000.00
rate = 0.05
years = 10

current_year = 0
future_value = principal

while current_year < years:
    future_value *= (1 + rate)
    current_year += 1

print(future_value)
```

`x *= y` is shorthand for `x = x * y`, just as `x += 1` is shorthand for `x = x + 1`.

Something inside the loop must eventually make the condition false, or the loop never ends.
If that happens here, the app stops your code after a few seconds; fix the loop and run it again.
""", [
            problem("double", "How long to double?", """
An investment of `principal` grows at `rate` a year. Use a `while` loop to find how many
whole years it takes for the balance to reach at least **double** the principal. Store the
answer in `years`.
""",
                    setup="principal = 1000.0\nrate = 0.05",
                    variants=["principal = 500.0\nrate = 0.2", "principal = 80.0\nrate = 1.0"],
                    solution="balance = principal\nyears = 0\nwhile balance < 2 * principal:\n    balance *= 1 + rate\n    years += 1",
                    check="""
expect_uses("While", "Use a `while` loop.")
b, n = given["principal"], 0
while b < 2 * given["principal"]:
    b *= 1 + given["rate"]
    n += 1
expect_var("years", n, int)
""",
                    hints=["Start with `balance = principal` and `years = 0`.",
                           "Keep looping `while balance < 2 * principal:`.",
                           "Each time round, grow the balance and add 1 to `years`."]),
            problem("drawdown", "How long will the money last?", """
A retiree has `savings` and withdraws `withdrawal` at the end of each year, after the savings
have earned `rate` interest for that year.

Use a `while` loop to count how many full withdrawals can be made before the savings can no
longer cover one. Store the count in `n_withdrawals`.

The order matters: each year the interest is added first, and only then is the withdrawal
tested and made. With the values shown, the savings grow to `104000.0` in the first year, the
`15000.0` is withdrawn, and `89000.0` is left to earn the second year's interest.
""",
                    setup="savings = 100000.0\nrate = 0.04\nwithdrawal = 15000.0",
                    variants=["savings = 1000.0\nrate = 0.0\nwithdrawal = 300.0", "savings = 50.0\nrate = 0.1\nwithdrawal = 100.0",
                              "savings = 95.0\nrate = 0.1\nwithdrawal = 100.0"],
                    solution="n_withdrawals = 0\nsavings = savings * (1 + rate)\nwhile savings >= withdrawal:\n"
                             "    savings -= withdrawal\n    n_withdrawals += 1\n    savings = savings * (1 + rate)",
                    check="""
expect_uses("While", "Use a `while` loop.")
s, n = given["savings"] * (1 + given["rate"]), 0
while s >= given["withdrawal"]:
    s = (s - given["withdrawal"]) * (1 + given["rate"])
    n += 1
expect_var("n_withdrawals", n, int)
""",
                    hints=["Each year: add interest first, then withdraw if there is enough.",
                           "One approach: add the first year's interest before the loop, then loop `while savings >= withdrawal:`, "
                           "withdrawing, counting, and adding the next year's interest."]),
        ]),
        concept("nested", "Combining loops and conditions", """
Control structures can be placed inside one another. Putting an `if` inside a `for` loop lets
you treat each item differently, for example to filter a list:

```
historical_prices = [150.75, 153.30, 149.50, 155.00, 157.25]
threshold = 150.00
filtered_sum = 0

for price in historical_prices:
    if price > threshold:
        filtered_sum += price

print(filtered_sum)
```

Each level of nesting is indented a further four spaces.

Conditions can be combined with `and` and `or`: `if price > 100 and price < 200:`.
""", [
            problem("count", "Count the big trades", """
`trade_sizes` lists the number of shares in each trade today. Create `n_large`, the number of
trades of more than `limit` shares.
""",
                    setup="trade_sizes = [500, 12000, 300, 15000, 9000, 10000]\nlimit = 10000",
                    variants=["trade_sizes = [5, 6, 7]\nlimit = 1", "trade_sizes = [5, 6, 7]\nlimit = 7"],
                    solution="n_large = 0\nfor size in trade_sizes:\n    if size > limit:\n        n_large += 1",
                    check="""
expect_var("n_large", sum(1 for s in given["trade_sizes"] if s > given["limit"]), int)
""",
                    hints=["Start a counter at zero.", "Loop over the trades; inside the loop, `if size > limit:` add 1 to the counter."]),
            problem("challenge", "Module challenge: up days and down days", """
`prices` is a series of daily closing prices. Count how many days closed **higher** than the
day before (`up_days`) and how many closed **lower** (`down_days`). A day with no change
counts as neither.

The first day has no previous day, so it isn't counted.
""",
                    setup="prices = [100.0, 101.5, 101.5, 99.0, 102.0, 103.5, 103.0]",
                    variants=["prices = [10.0, 9.0, 8.0, 8.0]", "prices = [5.0, 6.0]"],
                    solution="up_days = 0\ndown_days = 0\nfor i in range(1, len(prices)):\n    if prices[i] > prices[i - 1]:\n        up_days += 1\n"
                             "    if prices[i] < prices[i - 1]:\n        down_days += 1",
                    check="""
p = given["prices"]
expect_var("up_days", sum(1 for i in range(1, len(p)) if p[i] > p[i - 1]), int)
expect_var("down_days", sum(1 for i in range(1, len(p)) if p[i] < p[i - 1]), int)
""",
                    hints=["Loop over positions rather than items: `for i in range(1, len(prices)):`.",
                           "Today's price is `prices[i]` and yesterday's is `prices[i - 1]`.",
                           "Use one `if` for an up day and a second test for a down day."]),
        ]),
    ])
