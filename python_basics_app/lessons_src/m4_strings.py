from _dsl import module, concept, problem

MODULE = module(
    "strings", "Working with strings", "every figure you print in class is formatted with an f-string, and tickers and dates arrive as text.",
    """
Financial data is full of text: tickers, company names, dates, headlines, lines of a CSV file
(a plain-text spreadsheet: one row per line, with commas between the values).
This module covers building strings, searching them, taking them apart and cleaning them up.
""",
    [
        concept("concat", "Joining strings", """
The `+` operator joins (concatenates) strings end to end:

```
company_name = "Apple Inc."
stock_symbol = "AAPL"

full_name = company_name + " (" + stock_symbol + ")"
print(full_name)          # Apple Inc. (AAPL)
```

Nothing is added for you: if you want a space or a bracket between the pieces, you must
include it as a string of its own.

`+` only joins strings to strings. To join a number, convert it first with `str()`:
`"Price: " + str(150.75)`.
""", [
            problem("fullname", "Name and ticker", """
Using the given variables, create `full_name` in the form `Company Name (SYMBOL)`.
With the values shown it should be `Apple Inc. (AAPL)`.
""",
                    setup='company_name = "Apple Inc."\nstock_symbol = "AAPL"',
                    variants=['company_name = "BHP Group"\nstock_symbol = "BHP"'],
                    solution='full_name = company_name + " (" + stock_symbol + ")"',
                    check="""
expect_var("full_name", given["company_name"] + " (" + given["stock_symbol"] + ")", str)
""",
                    hints=['You need four `+` signs joining five pieces: the name, `" ("`, the symbol and `")"`.'],
                    wrong=['full_name = "Apple Inc. (AAPL)"', 'full_name = company_name + "(" + stock_symbol + ")"']),
            problem("number", "Joining a number", """
Create `label` by joining the given `stock_symbol`, the text `" x "` and the given number of
`shares`. With the values shown it should be `AAPL x 200`.
""",
                    setup='stock_symbol = "AAPL"\nshares = 200',
                    variants=['stock_symbol = "CBA"\nshares = 15'],
                    solution='label = stock_symbol + " x " + str(shares)',
                    check="""
expect_var("label", given["stock_symbol"] + " x " + str(given["shares"]), str)
""",
                    hints=["Joining a string to an integer raises a `TypeError`.", "Convert the number with `str(shares)`."]),
        ]),
        concept("fstrings", "Formatting with f-strings", """
An **f-string** is the easiest way to build a string from variables. Put an `f` before the
opening quote, and write variables (or any calculation) inside curly brackets:

```
company_name = "Apple Inc."
stock_price = 150.75

message = f"The price of {company_name} is ${stock_price}"
```

After a colon inside the brackets you can say how a number should be formatted:

- `{x:.2f}` two decimal places: `150.75`
- `{x:,.2f}` two decimal places with thousands separators: `1,234,567.50`
- `{x:.1%}` as a percentage with one decimal place: `0.0532` becomes `5.3%`

```
print(f"Value: ${1234567.5:,.2f}")     # Value: $1,234,567.50
```

You will use f-strings constantly to present results.
""", [
            problem("message", "A price message", """
Using an f-string and the given variables, create `message` in this form, with the price to
two decimal places:

```
AAPL closed at $150.80
```
""",
                    setup='stock_symbol = "AAPL"\nclose_price = 150.8',
                    variants=['stock_symbol = "RIO"\nclose_price = 121.456'],
                    solution='message = f"{stock_symbol} closed at ${close_price:.2f}"',
                    check="""
expect_var("message", f"{given['stock_symbol']} closed at ${given['close_price']:.2f}", str)
""",
                    hints=['Start with `f"{stock_symbol} closed at ..."`.', "Two decimal places is `{close_price:.2f}`. The dollar sign is ordinary text in front of the bracket."]),
            problem("report", "A one-line report", """
Print one line reporting a portfolio's value and return in exactly this format: the value
with thousands separators and two decimals, the return as a percentage with one decimal.

```
Portfolio: $1,250,000.00 (return 8.4%)
```
""",
                    setup="portfolio_value = 1250000.0\nportfolio_return = 0.0837",
                    variants=["portfolio_value = 98765.432\nportfolio_return = -0.125"],
                    solution='print(f"Portfolio: ${portfolio_value:,.2f} (return {portfolio_return:.1%})")',
                    check="""
expect_output(f"Portfolio: ${given['portfolio_value']:,.2f} (return {given['portfolio_return']:.1%})")
""",
                    hints=["Thousands separators and two decimals: `{portfolio_value:,.2f}`.", "Percentage with one decimal: `{portfolio_return:.1%}`."]),
        ]),
        concept("split", "Splitting strings", """
`.split()` cuts a string into a list of pieces wherever a separator appears:

```
symbols = "AAPL, GOOGL, MSFT, AMZN"
symbol_list = symbols.split(", ")
print(symbol_list)        # ['AAPL', 'GOOGL', 'MSFT', 'AMZN']
```

The separator you give must match exactly: here it is a comma *and* a space.

Splitting is how you take apart a line of a data file. The pieces are always strings, so
convert any numbers with `float()` or `int()`. You pick out one piece by its position,
counting from zero: after `parts = line.split(",")`, `parts[0]` is the first piece and
`parts[1]` the second.
""", [
            problem("list", "Split a watchlist", """
Split the given `watchlist` string into a list of symbols called `symbol_list`, and store the
number of symbols in `n_symbols`.
""",
                    setup='watchlist = "AAPL, GOOGL, MSFT, AMZN"',
                    variants=['watchlist = "BHP, RIO"'],
                    solution='symbol_list = watchlist.split(", ")\nn_symbols = len(symbol_list)',
                    check="""
want = given["watchlist"].split(", ")
expect_var("symbol_list", want, list)
expect_var("n_symbols", len(want), int)
""",
                    hints=['The separator is a comma followed by a space: `", "`.'],
                    wrong=['symbol_list = watchlist.split(",")\nn_symbols = len(symbol_list)']),
            problem("csv", "Read a line of a CSV file", """
`line` is one row of a trades file in the form `symbol,price,quantity`.

Split it, then create `symbol` (a string), `price` (a float), `quantity` (an integer) and
`trade_value`, the price multiplied by the quantity.
""",
                    setup='line = "AAPL,150.75,200"',
                    variants=['line = "WES,62.5,1000"'],
                    solution='parts = line.split(",")\nsymbol = parts[0]\nprice = float(parts[1])\nquantity = int(parts[2])\ntrade_value = price * quantity',
                    check="""
s, p, q = given["line"].split(",")
expect_var("symbol", s, str)
expect_var("price", float(p), float)
expect_var("quantity", int(q), int)
expect_var("trade_value", float(p) * int(q))
""",
                    hints=['`parts = line.split(",")` gives a list of three strings.', "`parts[0]` is the symbol; convert `parts[1]` with `float()` and `parts[2]` with `int()`."]),
        ]),
        concept("search", "Searching within strings", """
The `in` keyword tests whether one string appears inside another, giving `True` or `False`:

```
symbols = "AAPL, GOOGL, MSFT, AMZN"

if "GOOGL" in symbols:
    print("GOOGL is in the list of symbols.")
```

`.find()` tells you *where* it appears: the position of its first character, counting from
zero, or `-1` if it isn't there.

```
print(symbols.find("MSFT"))     # 13
print(symbols.find("TSLA"))     # -1
```

Searching is case-sensitive: `"aapl" in symbols` is `False`.
""", [
            problem("headline", "Scan a headline", """
Given a news `headline` and a `keyword`, create:

- `mentioned`, a boolean that is `True` if the keyword appears in the headline
- `position`, the position at which the keyword starts (or `-1` if it doesn't appear)
""",
                    setup='headline = "Shares in Apple rise after record iPhone sales"\nkeyword = "Apple"',
                    variants=['headline = "Banks fall as rates hold"\nkeyword = "Apple"', 'headline = "Rio Tinto lifts dividend"\nkeyword = "Rio"'],
                    solution="mentioned = keyword in headline\nposition = headline.find(keyword)",
                    check="""
expect_var("mentioned", given["keyword"] in given["headline"], bool)
expect_var("position", given["headline"].find(given["keyword"]), int)
""",
                    hints=["`keyword in headline` is already a boolean; store it directly.", "`headline.find(keyword)`"]),
        ]),
        concept("elif", "Strings in decisions: elif", """
Strings are compared with `==`, and are often used to choose between several courses of
action. `elif` (short for "else if") adds further conditions to an `if`:

```
status = "up"

if status == "up":
    print("The stock price is going up.")
elif status == "down":
    print("The stock price is going down.")
else:
    print("The stock price is unchanged.")
```

Python tests the conditions in order and runs the **first** block whose condition is true,
then skips the rest. You can have as many `elif` branches as you need.
""", [
            problem("rating", "From rating to action", """
A broker's `rating` is a string. Create `action` according to this table:

- `"buy"` or `"strong buy"` gives `"Increase position"`
- `"hold"` gives `"No change"`
- `"sell"` gives `"Reduce position"`
- anything else gives `"Review manually"`
""",
                    setup='rating = "hold"',
                    variants=['rating = "buy"', 'rating = "strong buy"', 'rating = "sell"', 'rating = "outperform"'],
                    solution='if rating == "buy" or rating == "strong buy":\n    action = "Increase position"\nelif rating == "hold":\n    action = "No change"\n'
                             'elif rating == "sell":\n    action = "Reduce position"\nelse:\n    action = "Review manually"',
                    check="""
table = {"buy": "Increase position", "strong buy": "Increase position", "hold": "No change", "sell": "Reduce position"}
expect_var("action", table.get(given["rating"], "Review manually"), str)
""",
                    hints=['Start with `if rating == "buy" or rating == "strong buy":`.', "Use `elif` for hold and sell, and a final `else` for everything else."]),
            problem("direction", "Up, down or unchanged", """
Given yesterday's and today's closing prices, print `up`, `down` or `unchanged`.
""",
                    setup="yesterday = 101.5\ntoday = 103.0",
                    variants=["yesterday = 50.0\ntoday = 49.0", "yesterday = 7.0\ntoday = 7.0"],
                    solution='if today > yesterday:\n    print("up")\nelif today < yesterday:\n    print("down")\nelse:\n    print("unchanged")',
                    check="""
t, y = given["today"], given["yesterday"]
expect_output("up" if t > y else "down" if t < y else "unchanged")
""",
                    hints=["Three outcomes need `if`, `elif` and `else`."]),
        ]),
        concept("methods", "Common string methods", """
Strings come with built-in **methods**: functions you call with a dot after the string.

```
text = "  Apple Inc.  "

text.upper()                    # '  APPLE INC.  '
text.lower()                    # '  apple inc.  '
text.strip()                    # 'Apple Inc.'  (removes spaces from both ends)
text.replace("Apple", "Google") # '  Google Inc.  '
text.strip().startswith("Apple")  # True
text.strip().endswith("Inc.")     # True
```

Two things to remember:

- a method **returns a new string**; the original is unchanged unless you store the result,
  as in `text = text.strip()`
- methods can be chained, left to right: `text.strip().upper()`

Real-world data is rarely tidy, and these methods are how you clean it.
""", [
            problem("clean", "Clean a ticker", """
Tickers typed in by hand arrive with stray spaces and mixed case. Create `ticker`, a cleaned
version of `raw_ticker` with no spaces at either end and all letters in upper case.
""",
                    setup='raw_ticker = "  aapl "',
                    variants=['raw_ticker = "Msft   "'],
                    solution="ticker = raw_ticker.strip().upper()",
                    check="""
expect_var("ticker", given["raw_ticker"].strip().upper(), str)
""",
                    hints=["`.strip()` removes the spaces and `.upper()` capitalises.", "Chain them: `raw_ticker.strip().upper()`."]),
            problem("asx", "Count the ASX listings", """
In `tickers`, Australian listings end with `.AX`. Loop through the list and print each
Australian ticker **without** its `.AX` suffix, one per line. Then store how many there were
in `n_asx`.

With the values shown, the output is `BHP`, `CBA`, `WES` on three lines.
""",
                    setup='tickers = ["AAPL", "BHP.AX", "CBA.AX", "MSFT", "WES.AX"]',
                    variants=['tickers = ["RIO.AX", "AXON", "TSLA"]'],
                    solution='n_asx = 0\nfor t in tickers:\n    if t.endswith(".AX"):\n        print(t.replace(".AX", ""))\n        n_asx += 1',
                    check="""
want = [t[:-3] for t in given["tickers"] if t.endswith(".AX")]
expect_output("\\n".join(want))
expect_var("n_asx", len(want), int)
""",
                    hints=['`t.endswith(".AX")` is `True` for the Australian tickers.', 'Remove the suffix with `t.replace(".AX", "")`.'],
                    wrong=['n_asx = 0\nfor t in tickers:\n    if "AX" in t:\n        print(t.replace(".AX", ""))\n        n_asx += 1']),
        ]),
        concept("index", "Indexing, slicing and length", """
A string is a sequence of characters, and each character has a position starting from 0.

```
word = "Python"

len(word)     # 6
word[0]       # 'P'  first character
word[2]       # 't'  third character
word[-1]      # 'n'  last character (negative positions count from the end)
```

A **slice** takes a run of characters: `word[start:end]` runs from position `start` up to but
not including `end`. Leave one side out to go all the way to that end of the string.

```
date = "2021-01-03"
date[:4]      # '2021'
date[5:7]     # '01'
date[-2:]     # '03'
```

You can also loop through a string one character at a time with `for char in word:`, or by
position with `for i in range(len(word)):`.
""", [
            problem("ends", "First, last and length", """
For the given `company_name`, create `first_letter`, `last_letter` and `name_length`.
""",
                    setup='company_name = "Wesfarmers"',
                    variants=['company_name = "Qantas Airways"'],
                    solution="first_letter = company_name[0]\nlast_letter = company_name[-1]\nname_length = len(company_name)",
                    check="""
c = given["company_name"]
expect_var("first_letter", c[0], str)
expect_var("last_letter", c[-1], str)
expect_var("name_length", len(c), int)
""",
                    hints=["The first character is at position 0 and the last at position -1."]),
            problem("date", "Take a date apart", """
`trade_date` is a string in the form `YYYY-MM-DD`. Use slicing to create `year`, `month` and
`day` as **integers**.
""",
                    setup='trade_date = "2024-06-28"',
                    variants=['trade_date = "1999-12-01"'],
                    solution="year = int(trade_date[:4])\nmonth = int(trade_date[5:7])\nday = int(trade_date[8:])",
                    check="""
expect(not calls("split"), "`split` would work, but this problem is practising slicing: use `trade_date[:4]` and so on.")
y, m, d = (int(x) for x in given["trade_date"].split("-"))
expect_var("year", y, int)
expect_var("month", m, int)
expect_var("day", d, int)
""",
                    hints=["The year is `trade_date[:4]`.", "The month is `trade_date[5:7]`: position 4 is the hyphen.", "Wrap each slice in `int()`."]),
        ]),
        concept("chars", "Classifying characters", """
These methods test what kind of characters a string contains. Each returns `True` or `False`.

```
"A".isupper()     # True   upper-case letter
"a".islower()     # True   lower-case letter
"a".isalpha()     # True   a letter
"5".isdigit()     # True   a digit
"a5".isalnum()    # True   letters and digits only
" ".isspace()     # True   whitespace
```

Combined with a loop over the characters of a string, they let you inspect text one character
at a time:

```
for char in "BHP1":
    if char.isdigit():
        print(char, "is a digit")
```
""", [
            problem("digits", "Count the digits", """
Security codes mix letters and digits. Loop through the characters of `code_text` and count
how many are digits (`n_digits`) and how many are letters (`n_letters`).
""",
                    setup='code_text = "AU000000BHP4"',
                    variants=['code_text = "US-0378331005"'],
                    solution="n_digits = 0\nn_letters = 0\nfor char in code_text:\n    if char.isdigit():\n        n_digits += 1\n    elif char.isalpha():\n        n_letters += 1",
                    check="""
c = given["code_text"]
expect_var("n_digits", sum(ch.isdigit() for ch in c), int)
expect_var("n_letters", sum(ch.isalpha() for ch in c), int)
""",
                    hints=["`for char in code_text:` visits each character in turn.", "Use `char.isdigit()` and `char.isalpha()` to decide which counter to increase."]),
            problem("challenge", "Module challenge: tidy a data row", """
`row` is a messy line from a data file, with three fields separated by `|`: a company name, a
ticker and a price.

Produce `summary`, a clean one-line description in exactly this form:

```
BHP Group Ltd (BHP): $45.50
```

- the name with no surrounding spaces
- the ticker with no surrounding spaces, in upper case
- the price to two decimal places
""",
                    setup='row = "  BHP Group Ltd | bhp |45.5 "',
                    variants=['row = "Commonwealth Bank|  Cba|110.256"'],
                    solution='parts = row.split("|")\nname = parts[0].strip()\nticker = parts[1].strip().upper()\nprice = float(parts[2])\n'
                             'summary = f"{name} ({ticker}): ${price:.2f}"',
                    check="""
n, t, p = given["row"].split("|")
expect_var("summary", f"{n.strip()} ({t.strip().upper()}): ${float(p):.2f}", str)
""",
                    hints=['Split on `"|"` to get three pieces.', "Clean each piece with `.strip()`; `float()` copes with spaces around a number.",
                           'Assemble the result with an f-string: `f"{name} ({ticker}): ${price:.2f}"`.']),
        ]),
    ])
