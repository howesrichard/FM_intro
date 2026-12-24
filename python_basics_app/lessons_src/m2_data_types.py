from _dsl import module, concept, problem

MODULE = module(
    "types", "Data types", "every calculation in class uses these types. They are checked in the first half hour and not taught again.",
    """
Python stores different kinds of information in different **data types**. This module covers the
simple ones: whole numbers, decimal numbers, text and true/false values, together with the
arithmetic, conversions and built-in functions you use on them every day. Collections of values
(lists, tuples, dictionaries and sets) have a module of their own.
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
does not round). There is more on conversion later in this module.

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
                    variants=["budget = 500\nprice = 60.0", "budget = 1000\nprice = 250.0", "budget = 1000\nprice = 150.0"],
                    solution="max_shares = int(budget / price)\nleftover = budget - max_shares * price",
                    check="""
n = int(given["budget"] / given["price"])
expect_var("max_shares", n, int)
expect_var("leftover", given["budget"] - n * given["price"])
""",
                    hints=["`budget / price` gives a float such as 81.004...", "`int(...)` chops a float down to a whole number."],
                    wrong=["max_shares = round(budget / price)\nleftover = budget - max_shares * price"]),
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
        concept("arithmetic", "Arithmetic operators", """
Python has the usual arithmetic operators, plus a few you may not have met:

- `+`, `-`, `*`, `/` add, subtract, multiply and divide (`/` always gives a float)
- `**` raise to a power: `1.05 ** 10` is 1.05 to the tenth, the growth factor for ten years at 5%
- `//` whole-number division, dropping the remainder: `17 // 5` is `3`
- `%` the remainder after division (the *modulo*): `17 % 5` is `2`

The order of operations is as in maths: `**` first, then `*`, `/`, `//` and `%`, then `+` and
`-`. Use brackets to make the order explicit, as you would in Excel:

```
future_value = 1000 * (1 + 0.05) ** 10
```

Updating a variable by doing arithmetic on it is so common that there is a shorthand for it,
called **augmented assignment**:

```
cash = cash + dividend      # the long way
cash += dividend            # the same thing
```

`-=`, `*=` and `/=` work the same way: `balance *= 1.05` grows the balance by 5%.
""", [
            problem("compound", "Compound growth", """
An amount `principal` is invested at a yearly rate `rate` (as a fraction, so 0.05 is 5%) for
`years` years, with the interest reinvested each year.

Create `future_value`, the amount at the end, using the compound growth formula
principal × (1 + rate) to the power of years. Then create `interest`, the total interest earned.
""",
                    setup="principal = 10000\nrate = 0.05\nyears = 10",
                    variants=["principal = 2500\nrate = 0.08\nyears = 3", "principal = 1000\nrate = 0.0\nyears = 7"],
                    solution="future_value = principal * (1 + rate) ** years\ninterest = future_value - principal",
                    check="""
fv = given["principal"] * (1 + given["rate"]) ** given["years"]
expect_var("future_value", fv)
expect_var("interest", fv - given["principal"])
""",
                    hints=["Raise to a power with `**`.", "Brackets around `1 + rate` so the addition happens before the power: `principal * (1 + rate) ** years`."],
                    wrong=["future_value = principal * (1 + rate) * years\ninterest = future_value - principal"]),
            problem("lots", "Round lots and odd lots", """
On many exchanges shares are traded in *round lots* of a fixed size, and anything left over is
an *odd lot*. An order for 1,250 shares with a lot size of 100 is 12 full lots plus an odd lot of 50.

From the given `shares` and `lot_size`, create `full_lots`, the number of complete lots, and
`odd_lot`, the number of shares left over. Both should be integers.
""",
                    setup="shares = 1250\nlot_size = 100",
                    variants=["shares = 999\nlot_size = 100", "shares = 400\nlot_size = 50"],
                    solution="full_lots = shares // lot_size\nodd_lot = shares % lot_size",
                    check="""
expect_var("full_lots", given["shares"] // given["lot_size"], int)
expect_var("odd_lot", given["shares"] % given["lot_size"], int)
""",
                    hints=["`//` divides and drops the remainder.", "`%` gives just the remainder."],
                    wrong=["full_lots = shares / lot_size\nodd_lot = shares - full_lots * lot_size"]),
            problem("augment", "Update the cash balance", """
A dividend of `dividend` arrives in the account and a brokerage fee of `fee` is charged.

Update `cash` using **augmented assignment**: add the dividend, then subtract the fee, as two
separate statements.
""",
                    setup="cash = 10000.0\ndividend = 325.5\nfee = 19.95",
                    variants=["cash = 500.0\ndividend = 12.0\nfee = 9.5"],
                    solution="cash += dividend\ncash -= fee",
                    check="""
expect_uses("AugAssign", "Use augmented assignment (`+=` and `-=`) rather than writing `cash = cash + ...`.")
expect_var("cash", given["cash"] + given["dividend"] - given["fee"])
""",
                    hints=["`cash += dividend` adds the dividend to `cash` and stores the result back in `cash`.", "Then `cash -= fee`."],
                    wrong=["cash = cash + dividend - fee"]),
        ]),
        concept("conversion", "Type conversion and type()", """
Every value has a type, and `type()` tells you which:

```
print(type(1500))        # <class 'int'>
print(type(123.45))      # <class 'float'>
print(type("AAPL"))      # <class 'str'>
print(type(True))        # <class 'bool'>
```

A type can be compared like any other value: `type(value) == str` is `True` when `value` is a
string. Note that `str` has no quotes here: `"str"` would be a three-letter word, not the type.

Python will not silently mix text and numbers. `"Shares: " + 1500` is a `TypeError`, and so
is `"150" + 5`. You convert explicitly, with a function named after the type you want:

- `int(x)` to a whole number: `int("150")` is `150`; `int(7.9)` is `7` (it chops, it does not round)
- `float(x)` to a decimal number: `float("123.45")` is `123.45`; `float(7)` is `7.0`
- `str(x)` to text: `str(1500)` is `"1500"`, so `"Shares: " + str(1500)` works

Conversion fails if the text isn't a number: `int("abc")` raises a `ValueError`, and so does
`int("12.5")`, because `"12.5"` isn't a whole number (use `float` for it). Data from files
and the web almost always arrives as text, so these three functions get a lot of use.
""", [
            problem("fromtext", "A trade read from a file", """
A line from a trade file has been split into two strings, `shares_text` and `price_text`.

Create `shares`, an **integer** with the value in `shares_text`, and `price`, a **float** with
the value in `price_text`. Then create `value`, the shares multiplied by the price.
""",
                    setup='shares_text = "1500"\nprice_text = "123.45"',
                    variants=['shares_text = "40"\nprice_text = "9.5"'],
                    solution="shares = int(shares_text)\nprice = float(price_text)\nvalue = shares * price",
                    check="""
n = int(given["shares_text"])
p = float(given["price_text"])
expect_var("shares", n, int)
expect_var("price", p, float)
expect_var("value", n * p)
""",
                    hints=["`int(shares_text)` for the whole number, `float(price_text)` for the price.", "Multiply the converted numbers, not the text."],
                    wrong=["shares = float(shares_text)\nprice = float(price_text)\nvalue = shares * price",
                           "shares = shares_text\nprice = price_text\nvalue = shares * price"]),
            problem("label", "Text plus number", """
Run the starting code and read the error: Python refuses to add a number to text.

Fix it so that `label` holds text such as `AAPL: 1500 shares`, built from the given `symbol`
and `shares`, by converting the number to text with `str()`.
""",
                    setup='symbol = "AAPL"\nshares = 1500',
                    variants=['symbol = "BHP"\nshares = 275'],
                    starter='label = symbol + ": " + shares + " shares"',
                    solution='label = symbol + ": " + str(shares) + " shares"',
                    check="""
expect_var("label", f"{given['symbol']}: {given['shares']} shares", str)
expect_calls("str", "Convert the number with `str(shares)` before joining it to the text.")
""",
                    hints=["Only the number needs converting: `str(shares)`.", 'Then join the pieces with `+`: `symbol + ": " + str(shares) + " shares"`.']),
            problem("which", "What type is it?", """
Depending on where it came from, the given `value` could be an integer, a float or text.

Create `kind` holding the type of `value`, found with `type()`, and `is_text`, a boolean that is
`True` only if `value` is a string.
""",
                    setup="value = 1500",
                    variants=["value = 123.45", 'value = "1500"'],
                    solution="kind = type(value)\nis_text = kind == str",
                    check="""
expect_var("kind", type(given["value"]))
expect_var("is_text", isinstance(given["value"], str), bool)
expect_calls("type", "Use `type(value)` to find the type.")
""",
                    hints=["`type(value)` gives the type itself, which you can store in a variable.", "Compare it with the type you want: `kind == str`."],
                    wrong=["kind = int\nis_text = False"]),
        ]),
        concept("builtins", "Built-in functions: round, abs, min, max and len", """
Python comes with a set of **built-in functions** that are always available. You have already
used `print()`, `type()`, `int()`, `float()` and `str()`. Five more you'll use constantly:

- `round(x, n)` rounds `x` to `n` decimal places; `round(x)` rounds to a whole number and gives an int
- `abs(x)` the absolute value: `abs(-250.5)` is `250.5`
- `min(a, b, ...)` and `max(a, b, ...)` the smallest and largest of the values given
- `len(x)` the length of a string: `len("AAPL")` is `4` (it also counts the items in a collection)

```
print(round(123.456, 2))            # 123.46
print(abs(-250.5))                  # 250.5
print(max(150.75, 149.5, 155.0))    # 155.0
print(len("AAPL"))                  # 4
```

One surprise: Python rounds a half to the **even** neighbour, so `round(2.5)` is `2` and
`round(3.5)` is `4`, where Excel would give 3 and 4. This is called round-half-to-even (or
banker's rounding); over many numbers it avoids a bias upwards. And because floats are stored
in binary, `round(2.675, 2)` gives `2.67`, not `2.68`: the stored value is a hair below 2.675.
Neither matters for everyday work, but it is worth knowing when a figure comes out a cent
different from a spreadsheet.
""", [
            problem("pnl", "Profit or loss", """
You bought `shares` shares at `buy_price` and sold them at `sell_price`.

Create `pnl`, the profit (or loss, if negative) on the trade, rounded to 2 decimal places with
`round()`. Then create `pnl_size`, the size of the profit or loss ignoring its sign, using `abs()`.
""",
                    setup="buy_price = 80.33\nsell_price = 92.17\nshares = 7",
                    variants=["buy_price = 92.37\nsell_price = 88.19\nshares = 125"],
                    solution="pnl = round((sell_price - buy_price) * shares, 2)\npnl_size = abs(pnl)",
                    check="""
want = round((given["sell_price"] - given["buy_price"]) * given["shares"], 2)
expect_calls("round", "Round the profit or loss with `round(..., 2)`.")
expect_calls("abs", "Use `abs()` for the size ignoring the sign.")
expect_var("pnl", want)
expect_var("pnl_size", abs(want))
""",
                    hints=["Profit per share is `sell_price - buy_price`; multiply by `shares`.", "`round(x, 2)` rounds to 2 decimal places; `abs(pnl)` drops the sign."],
                    wrong=["pnl = (sell_price - buy_price) * shares\npnl_size = abs(pnl)"]),
            problem("range", "High, low and range", """
A stock traded at three prices during the day: `morning_price`, `midday_price` and
`closing_price`.

Create `highest` and `lowest` using `max()` and `min()`, and `day_range`, the difference between them.
""",
                    setup="morning_price = 150.75\nmidday_price = 153.3\nclosing_price = 149.5",
                    variants=["morning_price = 10.0\nmidday_price = 9.5\nclosing_price = 12.25"],
                    solution="highest = max(morning_price, midday_price, closing_price)\nlowest = min(morning_price, midday_price, closing_price)\nday_range = highest - lowest",
                    check="""
ps = (given["morning_price"], given["midday_price"], given["closing_price"])
expect_calls("max", "Use `max(...)` to find the highest price.")
expect_calls("min", "Use `min(...)` to find the lowest price.")
expect_var("highest", max(ps))
expect_var("lowest", min(ps))
expect_var("day_range", max(ps) - min(ps))
""",
                    hints=["`max(a, b, c)` takes any number of values separated by commas.", "`day_range = highest - lowest`"],
                    wrong=["highest = 153.3\nlowest = 149.5\nday_range = highest - lowest"]),
            problem("whole", "Whole dollars", """
Create `dollars`, the given `amount` rounded to the nearest whole dollar with `round()`, and
`symbol_length`, the number of characters in the given `symbol`.

Check answer also tests your code with `amount = 1251.5` and `amount = 1250.4`. Remember that
Python rounds a half to the even neighbour, so `round(1250.5)` is 1250 but `round(1251.5)` is
1252. To see it yourself, press Run with a line such as `print(round(1251.5))`.
""",
                    setup='amount = 1250.5\nsymbol = "AAPL"',
                    variants=['amount = 1251.5\nsymbol = "BHP"', 'amount = 1250.4\nsymbol = "GOOGL"'],
                    solution="dollars = round(amount)\nsymbol_length = len(symbol)",
                    check="""
expect_var("dollars", round(given["amount"]), int)
expect_var("symbol_length", len(given["symbol"]), int)
""",
                    hints=["`round(amount)` with no second argument rounds to a whole number.", "`len(symbol)` counts the characters."],
                    wrong=["dollars = int(amount)\nsymbol_length = len(symbol)"]),
        ]),
        concept("challenge", "Module challenge: describe a trade", """
Time to put the data types together. Remember that `type(x)` tells you the type of anything
you are unsure about, and **Run** lets you experiment before you **Check answer**.
""", [
            problem("trade", "One trade, four types", """
Record a trade using the right type for each piece of information:

- `symbol`: the text `CBA`
- `quantity`: 250, as an integer
- `price`: 110.4, as a float
- `is_buy`: a boolean, `True`
- `value`: the quantity multiplied by the price, rounded to 2 decimal places
- `is_large`: a boolean that is `True` when `value` is more than 25000, worked out with a
  comparison rather than typed in
- `summary`: the text `CBA x 250`, built from `symbol` and `quantity` using `str()`

Finally, print `value`.
""",
                    solution='symbol = "CBA"\nquantity = 250\nprice = 110.4\nis_buy = True\nvalue = round(quantity * price, 2)\n'
                             'is_large = value > 25000\nsummary = symbol + " x " + str(quantity)\nprint(value)',
                    check="""
expect_var("symbol", "CBA")
expect_var("quantity", 250, int)
expect_var("price", 110.4, float)
expect_var("is_buy", True, bool)
expect_var("value", round(250 * 110.4, 2))
expect(uses("Compare"), "Work out `is_large` with a comparison such as `value > 25000`.")
expect_var("is_large", True, bool)
expect_calls("str", "Build `summary` from the variables, converting `quantity` with `str()`.")
expect_var("summary", "CBA x 250", str)
expect_printed_number(round(250 * 110.4, 2))
""",
                    hints=["Work through the list one line at a time, pressing Check to see which variable to fix next.",
                           "`value = round(quantity * price, 2)`",
                           '`summary = symbol + " x " + str(quantity)`'],
                    wrong=['symbol = "CBA"\nquantity = 250\nprice = 110.4\nis_buy = True\nvalue = round(quantity * price, 2)\n'
                           'is_large = True\nsummary = "CBA x 250"\nprint(value)']),
        ]),
    ])
