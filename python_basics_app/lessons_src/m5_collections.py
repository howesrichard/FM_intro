from _dsl import module, concept, problem

MODULE = module(
    "collections", "Lists, tuples, dictionaries and sets", "the tables of prices you work with in class are built from lists and dictionaries.",
    """
So far each variable has held one value. Python's four **collection** types hold many values in
one variable:

- a **list** is an ordered series that can change, such as prices over time
- a **tuple** is an ordered record that cannot change, such as a day's open, high, low and close
- a **dictionary** holds key: value pairs looked up by name, such as a price by symbol
- a **set** holds unique items with no order

Here you learn to create them, to read, change, add and remove items, and to choose the right
one for the job. The module ends with list comprehensions, a compact way to build one list
from another.
""",
    [
        concept("list-access", "Lists: creating, reading and changing items", """
A **list** is an ordered collection of items, written in square brackets with commas between
the items. Use one for a series of values such as historical prices.

```
stock_prices = [150.75, 153.30, 149.50, 155.00, 157.25]
stock_symbols = ["AAPL", "GOOGL", "MSFT"]
```

You get at one item by its position, counting **from zero**. Negative positions count from the
end, and `len()` gives the number of items.

```
print(stock_prices[0])      # 150.75  first
print(stock_prices[1])      # 153.3   second
print(stock_prices[-1])     # 157.25  last
print(len(stock_prices))    # 5
```

Lists are **mutable**: you can change an item after the list is created.

```
stock_prices[1] = 154.00    # replace the second item
```

Slicing works on lists just as on strings: `stock_prices[:3]` is the first three items and
`stock_prices[-2:]` is the last two.
""", [
            problem("create", "A price history", """
Create a list called `closing_prices` containing these four prices in this order:
`101.5`, `102.0`, `99.75`, `103.25`.

Then create `first_price` holding the first item of the list, taken from the list by its position.
""",
                    solution="closing_prices = [101.5, 102.0, 99.75, 103.25]\nfirst_price = closing_prices[0]",
                    check="""
expect_var("closing_prices", [101.5, 102.0, 99.75, 103.25])
expect(uses("Subscript"), "Take `first_price` from the list using its position in square brackets.")
expect_var("first_price", 101.5)
""",
                    hints=["Lists use square brackets: `[101.5, 102.0, ...]`.", "The first item is at position 0: `closing_prices[0]`."]),
            problem("correct", "Correct a price", """
The given list of `prices` contains an error: the third price should be `149.5`.

Correct it in the list, then create `first_price` and `last_price` from the corrected list.
""",
                    setup="prices = [150.75, 153.3, 1495.0, 155.0, 157.25]",
                    variants=["prices = [10.0, 11.0, 0.0, 12.0]"],
                    solution="prices[2] = 149.5\nfirst_price = prices[0]\nlast_price = prices[-1]",
                    check="""
want = list(given["prices"])
want[2] = 149.5
expect_var("prices", want, list)
expect_var("first_price", want[0])
expect_var("last_price", want[-1])
""",
                    hints=["The third item is at position 2.", "`prices[2] = 149.5` replaces it. The last item is `prices[-1]`."]),
            problem("recent", "The most recent prices", """
Create `last_three`, a list of the final three prices in `prices`, and `period_return`, the
return from the first of those three prices to the last (the change divided by the starting price).
""",
                    setup="prices = [150.75, 153.3, 149.5, 155.0, 157.25]",
                    variants=["prices = [1.0, 2.0, 4.0, 5.0, 8.0, 10.0]"],
                    solution="last_three = prices[-3:]\nperiod_return = (last_three[-1] - last_three[0]) / last_three[0]",
                    check="""
w = given["prices"][-3:]
expect_var("last_three", w, list)
expect_var("period_return", (w[-1] - w[0]) / w[0])
""",
                    hints=["`prices[-3:]` is a slice holding the last three items.", "Return = (end − start) / start."]),
        ]),
        concept("list-change", "Adding and removing list items", """
Lists have methods for adding and removing items:

```
stock_prices = [150.75, 154.00, 149.50]

stock_prices.append(160.00)     # add to the end
stock_prices.remove(149.50)     # remove the first item with that value
```

Unlike string methods, these change the list itself and return nothing. Write
`stock_prices.append(160.00)` on its own line; do **not** write
`stock_prices = stock_prices.append(160.00)`, which replaces your list with `None`.

Some built-in functions that work on any list of numbers:

- `len(x)` number of items
- `sum(x)` total
- `min(x)` and `max(x)` smallest and largest
- `sorted(x)` a new list in ascending order

A common pattern is to start with an empty list `[]` and `append` to it inside a loop.
""", [
            problem("update", "Update a watchlist", """
Update the given `watchlist`: add `"NVDA"` to the end and remove `"MSFT"`.
""",
                    setup='watchlist = ["AAPL", "MSFT", "GOOGL"]',
                    variants=['watchlist = ["MSFT", "TSLA"]'],
                    solution='watchlist.append("NVDA")\nwatchlist.remove("MSFT")',
                    check="""
want = [s for s in given["watchlist"] if s != "MSFT"] + ["NVDA"]
expect_var("watchlist", want, list)
""",
                    hints=['`watchlist.append("NVDA")` on a line of its own.', '`watchlist.remove("MSFT")`'],
                    wrong=['watchlist = watchlist.append("NVDA")']),
            problem("returns", "Build a list of returns", """
From the given daily `prices`, build a list called `returns` holding each day's return on the
previous day: `(today − yesterday) / yesterday`. It will have one fewer item than `prices`.

Then create `average_return`, the mean of those returns.
""",
                    setup="prices = [100.0, 102.0, 101.0, 104.03]",
                    variants=["prices = [50.0, 55.0, 44.0]"],
                    solution="returns = []\nfor i in range(1, len(prices)):\n    returns.append((prices[i] - prices[i - 1]) / prices[i - 1])\n"
                             "average_return = sum(returns) / len(returns)",
                    check="""
p = given["prices"]
want = [(p[i] - p[i - 1]) / p[i - 1] for i in range(1, len(p))]
expect_var("returns", want, list)
expect_var("average_return", sum(want) / len(want))
""",
                    hints=["Start with `returns = []`.", "Loop `for i in range(1, len(prices)):` and append each return.",
                           "The mean is `sum(returns) / len(returns)`."]),
        ]),
        concept("tuples", "Tuples", """
A **tuple** is like a list but **immutable**: once created it cannot be changed. It is written
with round brackets. Use one for a fixed group of related values, such as a day's open, high,
low and close.

```
ohlc_prices = (120.34, 122.00, 119.50, 121.45)
print(ohlc_prices[1])      # 122.0, the high
```

You read items by position exactly as with a list, but you cannot change them:

```
stock_info = ("AAPL", "Apple Inc.", 150.75)
stock_info[2] = 151.00      # TypeError: tuples cannot be changed
```

That is the point of a tuple: a record that should stay as it is. To "change" one you build a
new tuple.

A tuple can be **unpacked** into separate variables in one line:

```
symbol, name, price = stock_info
```

The number of names on the left must match the number of items in the tuple.

A list of tuples is a common way to hold records, and a `for` loop can unpack each one as it
goes:

```
holdings = [("AAPL", 10), ("MSFT", 5)]

for symbol, shares in holdings:
    print(symbol, shares)
```
""", [
            problem("ohlc", "A day's prices", """
Create a tuple called `ohlc` holding a day's open, high, low and close in that order:
`50.0`, `52.5`, `49.25`, `51.0`.

Then create `day_range`, the high minus the low, reading both values from the tuple.
""",
                    solution="ohlc = (50.0, 52.5, 49.25, 51.0)\nday_range = ohlc[1] - ohlc[2]",
                    check="""
expect_var("ohlc", (50.0, 52.5, 49.25, 51.0))
expect(uses("Subscript"), "Read the high and low from the tuple by position, e.g. `ohlc[1]`.")
expect_var("day_range", 3.25)
""",
                    hints=["Tuples use round brackets.", "The high is at position 1 and the low at position 2."],
                    wrong=["ohlc = [50.0, 52.5, 49.25, 51.0]\nday_range = ohlc[1] - ohlc[2]"]),
            problem("unpack", "Unpack a quote", """
`quote` holds a symbol, a bid price (what buyers are offering) and an ask price (what sellers
are asking). Unpack it into `symbol`, `bid` and
`ask`, then create `spread` (ask minus bid) and `mid`, the midpoint of the two prices.
""",
                    setup='quote = ("AAPL", 150.70, 150.80)',
                    variants=['quote = ("CBA", 110.0, 110.5)'],
                    solution="symbol, bid, ask = quote\nspread = ask - bid\nmid = (bid + ask) / 2",
                    check="""
s, b, a = given["quote"]
expect_var("symbol", s, str)
expect_var("bid", b)
expect_var("ask", a)
expect_var("spread", a - b)
expect_var("mid", (a + b) / 2)
""",
                    hints=["`symbol, bid, ask = quote` unpacks all three at once.", "The midpoint is the average: `(bid + ask) / 2`."]),
            problem("immutable", "You can't change a tuple", """
Run this code and read the error: it tries to change the price inside a tuple.

Fix it by leaving `stock_info` alone and instead creating a **new tuple** called `updated_info`
with the same symbol and company name, taken from `stock_info`, and the price `151.0`.
""",
                    setup='stock_info = ("AAPL", "Apple Inc.", 150.75)',
                    variants=['stock_info = ("WES", "Wesfarmers", 62.0)'],
                    starter="stock_info[2] = 151.0",
                    solution="updated_info = (stock_info[0], stock_info[1], 151.0)",
                    check="""
g = given["stock_info"]
expect(ns.get("stock_info") == g, "Leave `stock_info` as it was.")
expect_var("updated_info", (g[0], g[1], 151.0), tuple)
""",
                    hints=["Delete the line that causes the error.", "Build a new tuple in round brackets: `(stock_info[0], stock_info[1], 151.0)`."]),
        ]),
        concept("dicts", "Dictionaries", """
A **dictionary** (`dict`) stores **key: value** pairs inside curly brackets. Instead of looking
an item up by position, you look it up by its key. Dictionaries are ideal for related
information such as symbols and their prices.

```
stock_prices = {"AAPL": 150.75, "GOOGL": 2800.50, "MSFT": 299.00}

stock_prices["AAPL"]              # read:    150.75
stock_prices["GOOGL"] = 2820.00   # modify an existing key
stock_prices["AMZN"] = 3400.00    # add a new key (same syntax)
del stock_prices["MSFT"]          # remove a key
```

Looking up a key that isn't there raises a `KeyError`. Test first with `in`:

```
if "TSLA" in stock_prices:
    print(stock_prices["TSLA"])
```

Or ask with `.get()`, which gives back a fall-back value of your choosing when the key is
missing, instead of raising an error:

```
stock_prices.get("AAPL", 0)     # 150.75: the key is there
stock_prices.get("TSLA", 0)     # 0: the key is missing, so you get the fall-back
stock_prices.get("TSLA")        # None: the fall-back when you don't give one
```

`.get(key, 0)` is the usual way to keep a running total per key: "what I have so far, or
zero if this is the first time".

`len(stock_prices)` gives the number of pairs, and `for symbol, price in stock_prices.items():`
loops over them. `stock_prices.keys()` and `stock_prices.values()` give just the keys or just
the values, so `sum(stock_prices.values())` adds up all the prices.
""", [
            problem("create", "Look up a price", """
Create a dictionary called `stock_prices` with these symbols and prices:

- `BHP` at 45.5
- `CBA` at 110.25
- `WES` at 62.0

Then create `cba_price` by looking up `"CBA"` in the dictionary.
""",
                    solution='stock_prices = {"BHP": 45.5, "CBA": 110.25, "WES": 62.0}\ncba_price = stock_prices["CBA"]',
                    check="""
expect_var("stock_prices", {"BHP": 45.5, "CBA": 110.25, "WES": 62.0})
expect(uses("Subscript"), 'Look the price up with `stock_prices["CBA"]`.')
expect_var("cba_price", 110.25)
""",
                    hints=['The pattern is `{"KEY": value, "KEY2": value2}`.', 'Look up with square brackets: `stock_prices["CBA"]`.']),
            problem("update", "Update the price board", """
Make three changes to the given `stock_prices` dictionary:

- change the price of `GOOGL` to `2820.0`
- add `AMZN` at `3400.0`
- remove `MSFT`
""",
                    setup='stock_prices = {"AAPL": 150.75, "GOOGL": 2800.5, "MSFT": 299.0}',
                    variants=['stock_prices = {"MSFT": 1.0, "GOOGL": 2.0}'],
                    solution='stock_prices["GOOGL"] = 2820.0\nstock_prices["AMZN"] = 3400.0\ndel stock_prices["MSFT"]',
                    check="""
want = dict(given["stock_prices"])
want["GOOGL"] = 2820.0
want["AMZN"] = 3400.0
del want["MSFT"]
expect_var("stock_prices", want, dict)
""",
                    hints=["Modifying and adding use the same syntax: `stock_prices[key] = value`.", 'Remove with `del stock_prices["MSFT"]`.']),
            problem("safe", "A safe lookup", """
Create `price` holding the price of `symbol` from `stock_prices`. If the symbol isn't in the
dictionary, set `price` to `None` instead of letting the program crash.

(`None` is Python's value for "nothing here". It is written without quotes.)
""",
                    setup='stock_prices = {"AAPL": 150.75, "GOOGL": 2800.5}\nsymbol = "TSLA"',
                    variants=['stock_prices = {"AAPL": 150.75, "GOOGL": 2800.5}\nsymbol = "GOOGL"'],
                    solution="if symbol in stock_prices:\n    price = stock_prices[symbol]\nelse:\n    price = None",
                    check="""
want = given["stock_prices"].get(given["symbol"])
value = var("price")
if isinstance(value, str) and value.strip().lower() == "none":
    fail("`price` is the text 'None', in quotes. Python's value for nothing-here is `None`, written without quotes.")
expect(value == want and type(value) is type(want), f"`price` should be {want!r} for this symbol, but it is {value!r}.")
""",
                    hints=["Test with `if symbol in stock_prices:`.", "In the `else` branch, `price = None`."],
                    wrong=["price = None"]),
            problem("top", "The most expensive stock", """
Loop over `stock_prices` to find the stock with the highest price. Store its symbol in
`top_symbol` and its price in `top_price`.
""",
                    setup='stock_prices = {"AAPL": 150.75, "GOOGL": 2800.5, "MSFT": 299.0}',
                    variants=['stock_prices = {"BHP": 45.5, "CBA": 110.25, "WES": 62.0, "CSL": 280.0}'],
                    solution="top_symbol = None\ntop_price = 0\nfor symbol, price in stock_prices.items():\n    if price > top_price:\n"
                             "        top_symbol = symbol\n        top_price = price",
                    check="""
d = given["stock_prices"]
best = max(d, key=d.get)
expect_var("top_symbol", best, str)
expect_var("top_price", d[best])
""",
                    hints=["Keep track of the best seen so far: start with `top_price = 0`.",
                           "Inside the loop, if this price beats `top_price`, update both `top_symbol` and `top_price`."]),
            problem("get", "Count shares per symbol with .get()", """
`trades` is a list of `(symbol, quantity)` tuples; a symbol can appear more than once. Build
a dictionary called `holdings` that maps each symbol to the total quantity traded in it.

Use `.get(symbol, 0)` so that the first trade in a symbol starts from zero. Do not use `if`.
""",
                    setup='trades = [("BHP", 100), ("CBA", 40), ("BHP", 50), ("WES", 30), ("CBA", 10)]',
                    variants=['trades = [("CSL", 5), ("CSL", 5), ("CSL", 1)]', 'trades = [("ANZ", 200), ("NAB", 300)]'],
                    starter="holdings = {}\n",
                    solution="holdings = {}\nfor symbol, quantity in trades:\n    holdings[symbol] = holdings.get(symbol, 0) + quantity",
                    check="""
want = {}
for s, q in given["trades"]:
    want[s] = want.get(s, 0) + q
expect_var("holdings", want, dict)
expect_calls("get", "Use `.get(symbol, 0)` to read the total so far.")
expect(not uses("If"), "This one can be done without `if`: `.get(symbol, 0)` already covers a symbol you have not seen.")
expect_uses("For", "Loop over `trades` rather than typing the totals in.")
""",
                    hints=["Loop with `for symbol, quantity in trades:`.",
                           "The total so far is `holdings.get(symbol, 0)`.",
                           "`holdings[symbol] = holdings.get(symbol, 0) + quantity`"],
                    wrong=["holdings = {}\nfor symbol, quantity in trades:\n    if symbol in holdings:\n        holdings[symbol] += quantity\n    else:\n        holdings[symbol] = quantity"]),
        ]),
        concept("sets", "Sets", """
A **set** is an unordered collection of **unique** items, written in curly brackets without
keys. Adding something that is already there has no effect, and because a set has no order,
you cannot ask for item `[0]`.

```
stock_symbols = {"AAPL", "GOOGL", "MSFT"}

stock_symbols.add("AMZN")
stock_symbols.remove("MSFT")
```

`set()` turns a list into a set, which removes any duplicates:

```
trades = ["AAPL", "MSFT", "AAPL"]
print(set(trades))         # {'AAPL', 'MSFT'} (the order may vary)
print(len(set(trades)))    # 2
```

Sets are the right tool when you care about *membership*: what is in a group, and how two
groups overlap.

```
a = {"AAPL", "GOOGL", "MSFT"}
b = {"AMZN", "GOOGL", "MSFT"}

a.union(b)            # in either:        {'AAPL', 'GOOGL', 'MSFT', 'AMZN'}
a.intersection(b)     # in both:          {'GOOGL', 'MSFT'}
a.difference(b)       # in a but not b:   {'AAPL'}
```
""", [
            problem("count", "How many different stocks?", """
`trades` lists the symbol of every trade made today, with repeats.

Create `symbols_traded`, a set of the different symbols traded, and `n_symbols`, how many
different symbols there are.
""",
                    setup='trades = ["AAPL", "MSFT", "AAPL", "TSLA", "MSFT", "AAPL"]',
                    variants=['trades = ["BHP", "BHP", "CBA", "RIO", "WES", "CBA", "NAB"]'],
                    solution="symbols_traded = set(trades)\nn_symbols = len(symbols_traded)",
                    check="""
expect_var("symbols_traded", set(given["trades"]), set)
expect_var("n_symbols", len(set(given["trades"])), int)
""",
                    hints=["`set(trades)` builds a set from the list.", "`len(...)` counts the items in a set."]),
            problem("unique", "All the symbols", """
Two trading desks (teams of traders) each give you a list of the symbols they hold, with
repeats. Create `all_symbols`,
a set of every different symbol across both lists.
""",
                    setup='list1 = ["AAPL", "GOOGL", "MSFT", "AAPL"]\nlist2 = ["AMZN", "GOOGL", "TSLA", "MSFT"]',
                    variants=['list1 = ["BHP"]\nlist2 = ["BHP", "RIO", "RIO"]'],
                    solution="all_symbols = set(list1).union(set(list2))",
                    check="""
expect_var("all_symbols", set(given["list1"]) | set(given["list2"]), set)
""",
                    hints=["Convert each list with `set(...)`.", "`set(list1).union(set(list2))`"]),
            problem("overlap", "Compare two portfolios", """
`fund_a` and `fund_b` are sets of the symbols held by two funds. Create:

- `common`: symbols held by both funds
- `only_a`: symbols held by fund A but not by fund B
- `n_total`: the number of different symbols held across the two funds
""",
                    setup='fund_a = {"AAPL", "GOOGL", "MSFT", "NVDA"}\nfund_b = {"AMZN", "GOOGL", "MSFT", "TSLA", "META"}',
                    variants=['fund_a = {"BHP", "RIO"}\nfund_b = {"CBA"}'],
                    solution="common = fund_a.intersection(fund_b)\nonly_a = fund_a.difference(fund_b)\nn_total = len(fund_a.union(fund_b))",
                    check="""
a, b = given["fund_a"], given["fund_b"]
expect_var("common", a & b, set)
expect_var("only_a", a - b, set)
expect_var("n_total", len(a | b), int)
""",
                    hints=["Both: `intersection`. A but not B: `difference`. Either: `union`.", "`len(...)` counts the items in a set."]),
        ]),
        concept("comprehensions", "List comprehensions", """
A **list comprehension** builds a new list from an existing collection in a single line.
Compare the loop you wrote earlier with the comprehension that does the same job:

```
returns_pct = []
for r in returns:
    returns_pct.append(r * 100)

returns_pct = [r * 100 for r in returns]      # the same, as a comprehension
```

Read it as "r times 100, for each r in returns". The expression at the front says what goes
into the new list; the `for` part says where the items come from.

An `if` at the end keeps only the items that pass a test:

```
big_moves = [r for r in returns if abs(r) > 0.02]
```

Comprehensions work over any collection, including a dictionary's `.items()`:

```
expensive = [symbol for symbol, price in prices.items() if price > 1000]
```

Use a comprehension when the result fits on one readable line. When the logic needs several
steps, an ordinary loop is clearer.
""", [
            problem("percent", "Returns as percentages", """
`returns` holds daily returns as fractions (0.0125 means 1.25%). Using a list comprehension,
create `returns_pct`, the same returns multiplied by 100.
""",
                    setup="returns = [0.0125, -0.004, 0.021, 0.0]",
                    variants=["returns = [0.5, -0.25]"],
                    solution="returns_pct = [r * 100 for r in returns]",
                    check="""
expect_uses("ListComp", "Build the list with a comprehension: `[... for r in returns]`.")
expect_var("returns_pct", [r * 100 for r in given["returns"]], list)
""",
                    hints=["The pattern is `[expression for item in collection]`.", "`[r * 100 for r in returns]`"],
                    wrong=["returns_pct = []\nfor r in returns:\n    returns_pct.append(r * 100)"]),
            problem("filter", "Prices above a threshold", """
Using a list comprehension with an `if`, create `above`, a list of the given `prices` that are
greater than `threshold`, in their original order. Then create `n_above`, how many there are.
""",
                    setup="prices = [150.75, 153.3, 149.5, 155.0, 157.25]\nthreshold = 152.0",
                    variants=["prices = [10.0, 9.5, 12.25, 8.0]\nthreshold = 9.75"],
                    solution="above = [p for p in prices if p > threshold]\nn_above = len(above)",
                    check="""
expect_uses("ListComp", "Build `above` with a comprehension: `[p for p in prices if ...]`.")
want = [p for p in given["prices"] if p > given["threshold"]]
expect_var("above", want, list)
expect_var("n_above", len(want), int)
""",
                    hints=["Add the test after the `for` part: `[p for p in prices if p > threshold]`.", "`len(above)` counts them."],
                    wrong=["above = []\nfor p in prices:\n    if p > threshold:\n        above.append(p)\nn_above = len(above)"]),
            problem("fromdict", "Pick symbols from a dictionary", """
`prices` maps symbols to prices. Using a list comprehension over `prices.items()`, create
`expensive`, a list of the **symbols** whose price is above `limit`, in the dictionary's order.
""",
                    setup='prices = {"AAPL": 150.75, "GOOGL": 2800.5, "MSFT": 299.0, "AMZN": 3400.0}\nlimit = 1000.0',
                    variants=['prices = {"BHP": 45.5, "CBA": 110.25, "WES": 62.0}\nlimit = 50.0'],
                    solution="expensive = [symbol for symbol, price in prices.items() if price > limit]",
                    check="""
expect_uses("ListComp", "Build `expensive` with a comprehension over `prices.items()`.")
expect_var("expensive", [s for s, p in given["prices"].items() if p > given["limit"]], list)
""",
                    hints=["`for symbol, price in prices.items()` unpacks each pair.", "Put `symbol` at the front, and `if price > limit` at the end."],
                    wrong=["expensive = []\nfor symbol, price in prices.items():\n    if price > limit:\n        expensive.append(symbol)"]),
        ]),
        concept("challenge", "Module challenge: value a portfolio", """
Choosing the right collection is half the work:

- **list**: an ordered series that may change, such as prices over time
- **tuple**: a fixed record, such as (symbol, shares)
- **dictionary**: looking things up by name, such as price by symbol
- **set**: unique items and membership

Real data usually combines them. This challenge uses a list of tuples and two dictionaries.
""", [
            problem("portfolio", "Position values", """
`holdings` is a list of `(symbol, shares)` tuples and `prices` is a dictionary of prices.

Build `position_values`, a dictionary mapping each held symbol to the value of that position
(shares × price), and `total_value`, the sum of all the position values.

Finally create `largest`, the symbol of the position with the greatest value.
""",
                    setup='holdings = [("AAPL", 10), ("GOOGL", 2), ("MSFT", 5)]\nprices = {"AAPL": 150.0, "GOOGL": 2800.0, "MSFT": 300.0, "AMZN": 3400.0}',
                    variants=['holdings = [("BHP", 1000), ("CBA", 20)]\nprices = {"CBA": 110.0, "BHP": 45.0}'],
                    solution="position_values = {}\nfor symbol, shares in holdings:\n    position_values[symbol] = shares * prices[symbol]\n"
                             "total_value = sum(position_values.values())\nlargest = None\nbest = 0\n"
                             "for symbol, value in position_values.items():\n    if value > best:\n        best = value\n        largest = symbol",
                    check="""
want = {s: n * given["prices"][s] for s, n in given["holdings"]}
expect_var("position_values", want, dict)
expect_var("total_value", sum(want.values()))
expect_var("largest", max(want, key=want.get), str)
""",
                    hints=["Start with an empty dictionary: `position_values = {}`.",
                           "`for symbol, shares in holdings:` unpacks each tuple as it loops.",
                           "Inside the loop: `position_values[symbol] = shares * prices[symbol]`.",
                           "For `largest`, loop over `position_values.items()` keeping track of the biggest value seen so far."]),
        ]),
    ])
