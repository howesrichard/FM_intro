from _dsl import module, concept, problem

MODULE = module(
    "types", "Data types", "2_data_types.ipynb",
    """
Python stores different kinds of information in different **data types**. Knowing which type you
are holding, and what you can do with it, is the foundation for working with financial data.
""",
    [
        concept("variables", "Variables", """
A **variable** is a value stored in the computer's memory under a name. You create one with `=`:

```
shares_traded = 1500
print(shares_traded)
```

Read `=` as "is set to", not "equals". The name goes on the left, the value on the right.

A variable can be used in calculations, and can be given a new value later:

```
cash = 10000
cash = cash - 2500     # work out the right-hand side, then store it back in cash
print(cash)            # 7500
```

Names can contain letters, digits and underscores, cannot start with a digit, and are
case-sensitive: `Price` and `price` are different variables. The convention in Python is
lower-case words joined by underscores, such as `shares_traded`.
""", [
            problem("create", "Create a variable", """
Create a variable called `shares_traded` holding the number `1500`, then print it.
""",
                    solution="shares_traded = 1500\nprint(shares_traded)",
                    check="""
expect_var("shares_traded", 1500)
expect_output("1500")
""",
                    hints=["The pattern is `name = value`.", "Then `print(shares_traded)`: no quotes, because you want the variable's value, not the word."],
                    wrong=['shares_traded = 1500\nprint("shares_traded")']),
            problem("update", "Use and update variables", """
You start with some cash and buy a number of shares at a certain price. The three amounts are
given below as `cash`, `shares` and `price`.

Create a variable `cost` holding the total cost of the purchase, then update `cash` so that it
holds the cash left over.
""",
                    setup="cash = 10000\nshares = 40\nprice = 150",
                    variants=["cash = 5000\nshares = 10\nprice = 20"],
                    solution="cost = shares * price\ncash = cash - cost",
                    check="""
expect_var("cost", given["shares"] * given["price"])
expect_var("cash", given["cash"] - given["shares"] * given["price"])
""",
                    hints=["`cost = shares * price`", "To update: `cash = cash - cost`."],
                    wrong=["cost = 6000\ncash = 4000"]),
        ]),
        concept("numbers", "Integers and floats", """
Python has two main types of number.

- An **integer** (`int`) is a whole number: `1500`, `-3`, `0`. Use it for things you count,
  such as a number of shares.
- A **float** is a number with a decimal point: `123.45`, `0.05`. Use it for prices, rates
  and returns.

```
shares_traded = 1500      # int
stock_price = 123.45      # float
```

`type()` tells you what type a value is:

```
print(type(shares_traded))    # <class 'int'>
print(type(stock_price))      # <class 'float'>
```

Dividing with `/` always gives a float, even when the answer is whole: `10 / 2` is `5.0`.
You can convert between types with `int()` and `float()`; `int(7.9)` is `7` (it chops, it
does not round).

Floats are stored in binary, so some decimal results come out a hair off: `0.1 + 0.2` prints
`0.30000000000000004`. That is normal, not a mistake in your code. Every language has it, and
Excel just hides it. Round when you display a number, with `round(x, 2)`, or with the
formatting you'll meet in the strings module.

Don't put commas or dollar signs in numbers: write `1500000`, or `1_500_000` if you want it readable.
""", [
            problem("both", "One of each", """
Create:

- `shares_traded`, an integer equal to 200
- `stock_price`, a float equal to 123.45
- `trade_value`, the two multiplied together
""",
                    solution="shares_traded = 200\nstock_price = 123.45\ntrade_value = shares_traded * stock_price",
                    check="""
expect_var("shares_traded", 200, int)
expect_var("stock_price", 123.45, float)
expect_var("trade_value", 200 * 123.45, float)
""",
                    hints=["An int has no decimal point; a float has one."],
                    wrong=["shares_traded = 200.0\nstock_price = 123.45\ntrade_value = shares_traded * stock_price"]),
            problem("convert", "Whole shares only", """
You have `budget` dollars and a share costs `price`. Fractional shares aren't allowed.

Create `max_shares`, an **integer** holding the largest number of whole shares you can buy, and
`leftover`, the cash remaining after buying them.
""",
                    setup="budget = 10000\nprice = 123.45",
                    variants=["budget = 500\nprice = 60.0", "budget = 1000\nprice = 250.0"],
                    solution="max_shares = int(budget / price)\nleftover = budget - max_shares * price",
                    check="""
n = int(given["budget"] / given["price"])
expect_var("max_shares", n, int)
expect_var("leftover", given["budget"] - n * given["price"])
""",
                    hints=["`budget / price` gives a float such as 81.004...", "`int(...)` chops a float down to a whole number."]),
        ]),
        concept("strings", "Strings", """
A **string** (`str`) is a sequence of characters: text. Strings go inside quotes, either
double or single, as long as both ends match.

```
stock_symbol = "AAPL"
company_name = 'Apple Inc.'
```

Quotes are what distinguish text from a variable name: `"price"` is the five-letter word,
`price` is whatever is stored in the variable.

A number inside quotes is text, not a number: `"150"` is a string and `"150" + "150"` is
`"150150"`. Use `float("150.75")` or `int("150")` to turn text into a number, and `str(150)`
to turn a number into text.
""", [
            problem("create", "Symbol and name", """
Create `stock_symbol` holding the text `MSFT` and `company_name` holding the text
`Microsoft Corporation`.
""",
                    solution='stock_symbol = "MSFT"\ncompany_name = "Microsoft Corporation"',
                    check="""
expect_var("stock_symbol", "MSFT")
expect_var("company_name", "Microsoft Corporation")
""",
                    hints=["Put each piece of text in quotes."]),
            problem("textnum", "Text that should be a number", """
Data read from a file often arrives as text. `price_text` below is a string.

Create `price`, a float with the same value, and `doubled`, which is twice that price.
""",
                    setup='price_text = "150.75"',
                    variants=['price_text = "20.5"'],
                    solution="price = float(price_text)\ndoubled = price * 2",
                    check="""
p = float(given["price_text"])
expect_var("price", p, float)
expect_var("doubled", 2 * p, float)
""",
                    hints=["`float(price_text)` converts the text to a number."],
                    wrong=["price = price_text\ndoubled = price * 2"]),
        ]),
        concept("lists", "Lists", """
A **list** is an ordered collection of items, written in square brackets with commas between
the items. Use one for a series of values such as historical prices.

```
historical_prices = [120.34, 121.45, 119.56, 122.78]
stock_symbols = ["AAPL", "GOOGL", "MSFT"]
```

You get at one item by its position, counting **from zero**:

```
print(historical_prices[0])     # 120.34, the first item
print(historical_prices[1])     # 121.45, the second
print(len(historical_prices))   # 4, the number of items
```

There is much more on lists in module 5.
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
        ]),
        concept("tuples", "Tuples", """
A **tuple** is like a list but **immutable**: once created it cannot be changed. It is written
with round brackets. Use one for a fixed group of related values, such as a day's open, high,
low and close.

```
ohlc_prices = (120.34, 122.00, 119.50, 121.45)
print(ohlc_prices[1])      # 122.0, the high
```

Items are read by position exactly as with a list.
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
        ]),
        concept("dicts", "Dictionaries", """
A **dictionary** (`dict`) stores **key: value** pairs inside curly brackets. Instead of looking
an item up by position, you look it up by its key.

```
stock_prices = {
    "AAPL": 123.45,
    "GOOGL": 2345.67,
    "MSFT": 289.12
}
print(stock_prices["AAPL"])     # 123.45
```

Dictionaries are ideal for related information such as symbols and their prices.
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
        ]),
        concept("sets", "Sets", """
A **set** is an unordered collection of **unique** items, written in curly brackets without
keys. Adding something that is already there has no effect.

```
unique_symbols = {"AAPL", "GOOGL", "MSFT"}
```

`set()` turns a list into a set, which removes any duplicates:

```
trades = ["AAPL", "MSFT", "AAPL"]
print(set(trades))         # {'AAPL', 'MSFT'} (the order may vary)
print(len(set(trades)))    # 2
```

Because a set has no order, you cannot ask for item `[0]`.
""", [
            problem("unique", "How many different stocks?", """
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
        ]),
        concept("booleans", "Booleans", """
A **boolean** (`bool`) is one of two values: `True` or `False` (capital first letter, no quotes).

```
market_open = True
market_closed = False
```

Comparisons produce booleans:

- `>` greater than, `<` less than, `>=` at least, `<=` at most
- `==` equal to (two equals signs: one `=` assigns, two compare)
- `!=` not equal to

```
price = 150.75
print(price > 100)      # True
print(price == 100)     # False
```

Booleans drive every decision your code makes, as you will see in the next module.
""", [
            problem("compare", "Was the trade profitable?", """
Given a `buy_price` and a `sell_price`, create:

- `is_profitable`, which is `True` if the sale price is above the purchase price
- `broke_even`, which is `True` if the two prices are equal

Use comparisons, so that your code would work for any prices.
""",
                    setup="buy_price = 80.0\nsell_price = 92.0",
                    variants=["buy_price = 50.0\nsell_price = 50.0", "buy_price = 50.0\nsell_price = 40.0"],
                    solution="is_profitable = sell_price > buy_price\nbroke_even = sell_price == buy_price",
                    check="""
expect_var("is_profitable", given["sell_price"] > given["buy_price"], bool)
expect_var("broke_even", given["sell_price"] == given["buy_price"], bool)
""",
                    hints=["`is_profitable = sell_price > buy_price` stores the result of the comparison.", "Equality is tested with `==`."],
                    wrong=["is_profitable = True\nbroke_even = False"]),
        ]),
        concept("challenge", "Module challenge: describe a trade", """
Time to put the data types together. Remember that `type(x)` tells you the type of anything
you are unsure about, and **Run** lets you experiment before you **Check**.
""", [
            problem("trade", "One trade, six types", """
Record a trade using the right type for each piece of information:

- `symbol`: the text `CBA`
- `quantity`: 250, as an integer
- `price`: 110.4, as a float
- `is_buy`: a boolean, `True`
- `fills`: a list of the three fill quantities, 100, 100 and 50 (a large order is often
  *filled*, that is executed, in several parcels)
- `trade`: a dictionary with the keys `"symbol"`, `"quantity"` and `"price"`, whose values are
  the three variables above
- `value`: the quantity multiplied by the price

Finally, print `value`.
""",
                    solution='symbol = "CBA"\nquantity = 250\nprice = 110.4\nis_buy = True\nfills = [100, 100, 50]\n'
                             'trade = {"symbol": symbol, "quantity": quantity, "price": price}\nvalue = quantity * price\nprint(value)',
                    check="""
expect_var("symbol", "CBA")
expect_var("quantity", 250, int)
expect_var("price", 110.4, float)
expect_var("is_buy", True, bool)
expect_var("fills", [100, 100, 50])
expect_var("trade", {"symbol": "CBA", "quantity": 250, "price": 110.4})
expect_var("value", 250 * 110.4)
expect_printed_number(250 * 110.4)
""",
                    hints=["Work through the list one line at a time, pressing Check to see which variable to fix next.",
                           'The dictionary can use the variables as its values: `{"symbol": symbol, ...}`.']),
        ]),
    ])
