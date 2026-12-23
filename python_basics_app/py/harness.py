"""Runs and checks student code.

This one file is used in two places:
  * in the browser, inside Pyodide (loaded by js/worker.js)
  * on your own machine, by tools/selftest.py

A problem's ``check`` is a small piece of Python that runs after the student's
code and uses the helpers defined in ``_Checker`` below (``expect_var``,
``expect_output``, ``expect_call`` ...). See lessons_src/README.md.
"""

import ast
import contextlib
import io
import json
import math
import re

STUDENT_FILE = "<your code>"
MAX_OUTPUT = 20000

HINTS = {
    "NameError": "Python doesn't recognise a name. Check the spelling and capitalisation, "
                 "and that the name is given a value before the line that uses it. "
                 "Text needs quotes around it.",
    "SyntaxError": "Python couldn't understand this line. Look for a missing bracket, quote, "
                   "comma or colon on this line or the one before it. Text needs quotes around it.",
    "IndentationError": "The spacing at the start of a line is wrong. Lines inside a block (after a "
                        "line ending in a colon) must all be indented by the same amount, 4 spaces. "
                        "To leave the block, delete the indent (Backspace) before typing the next line.",
    "TypeError": "A value of the wrong type was used, for example adding a string to a number, "
                 "or calling a function with the wrong number of arguments.",
    "ZeroDivisionError": "Something was divided by zero.",
    "IndexError": "You asked for a position that doesn't exist. Positions start at 0, "
                  "so the last item is at `len(x) - 1` (or `-1`).",
    "KeyError": "That key isn't in the dictionary. Check its spelling and capitalisation.",
    "AttributeError": "That type of value doesn't have this method or attribute. "
                      "Check the spelling, and what type the variable really is.",
    "ValueError": "A function received a value it can't work with.",
    "UnboundLocalError": "A variable inside a function was used before it was given a value.",
    "RecursionError": "A function kept calling itself without stopping.",
    "ModuleNotFoundError": "That library isn't available here. Check the spelling of the import.",
    "FileNotFoundError": "Python couldn't find that file. A script looks for files starting from the folder "
                         "it was run from, so check where you are with `pwd`.",
}


class CheckFailed(Exception):
    pass


def _no_input(*args, **kwargs):
    raise RuntimeError("input() isn't available in this app. Put the value in a variable instead.")


def _format_error(exc, code):
    """Turn an exception from student code into a short, readable report."""
    lines = code.splitlines()
    name = type(exc).__name__
    parts = []
    if isinstance(exc, SyntaxError):
        if exc.filename == STUDENT_FILE and exc.lineno:
            parts.append(f"Line {exc.lineno}:")
            src = lines[exc.lineno - 1] if exc.lineno <= len(lines) else (exc.text or "")
            parts.append("    " + src.rstrip())
            if exc.offset:
                indent = len(src) - len(src.lstrip())
                parts.append("    " + " " * max(exc.offset - 1, indent) + "^")
        parts.append(f"{name}: {exc.msg}")
    else:
        tb = exc.__traceback__
        while tb is not None:
            if tb.tb_frame.f_code.co_filename == STUDENT_FILE:
                n = tb.tb_lineno
                parts.append(f"Line {n}:")
                if 0 < n <= len(lines):
                    parts.append("    " + lines[n - 1].strip())
            tb = tb.tb_next
        msg = str(exc)
        parts.append(f"{name}: {msg}" if msg else name)
    hint = _specific_hint(exc, name, code) or HINTS.get(name)
    if name == "TabError":
        hint = HINTS["IndentationError"]
    return {"type": name, "text": "\n".join(parts), "hint": hint}


_LIBRARIES = {"math", "random", "statistics", "datetime", "json", "csv", "os", "scipy", "numpy", "pandas", "np", "pd"}


def _specific_hint(exc, name, code):
    """A hint matched to the common beginner mistakes behind an error, or None for the generic one."""
    msg = str(exc)
    if name == "NameError":
        found = re.search(r"name '(\w+)' is not defined", msg)
        word = found.group(1) if found else ""
        if word in ("np", "pd"):
            return f"`{word}` is the usual short name for a library: it needs `import numpy as np` or `import pandas as pd` first."
        if word in _LIBRARIES:
            return f"`{word}` is a library: put `import {word}` at the top of your code before using it."
        if word.lower() in ("true", "false", "none"):
            right = {"true": "True", "false": "False", "none": "None"}[word.lower()]
            return f"Python spells it with a capital letter: `{right}`."
        if re.search(rf"print\s*\([^\"'()]*\b{re.escape(word)}\b", code):
            return (f"Python read `{word}` as the name of a variable. If you meant it as text, "
                    f"put quotes around the whole text: `print(\"...\")`.")
    elif name == "TypeError":
        if "^" in msg:
            return "In Python `^` is not \"to the power of\". Use `**`: `2 ** 3` is 8."
        if "NoneType" in msg:
            return ("One of the values here is `None`, which is what a function gives back when it has no "
                    "`return`. Check that the function returns its answer rather than printing it.")
    elif name == "ValueError" and "values to unpack" in msg:
        if re.search(r"for\s+\w+\s*,\s*\w+\s+in\b", code):
            return ("A loop with two names, `for key, value in ...`, needs pairs to unpack. Looping over a "
                    "dictionary gives only its keys: add `.items()` to get key and value together.")
        return "The number of names on the left doesn't match the number of values on the right."
    elif name == "SyntaxError" and "comma" in msg and re.search(r"print\s*\([^\"']*\)?\s*$", (exc.text or "").strip()):
        return "If this is text you want to show, it needs quotes around the whole of it: `print(\"Hello, world!\")`."
    return None


def execute(code, setup=""):
    """Run setup then code in a fresh namespace. Returns (namespace, stdout, error)."""
    ns = {"__name__": "__main__", "input": _no_input}
    buf = io.StringIO()
    error = None
    with contextlib.redirect_stdout(buf):
        try:
            if setup:
                exec(compile(setup, "<given>", "exec"), ns)
            exec(compile(code, STUDENT_FILE, "exec"), ns)
        except BaseException as exc:  # includes SystemExit and KeyboardInterrupt
            error = _format_error(exc, code)
    out = buf.getvalue()
    if len(out) > MAX_OUTPUT:
        out = out[:MAX_OUTPUT] + "\n... (output cut off)"
    return ns, out, error


def _show(value, limit=200):
    text = repr(value)
    return text if len(text) <= limit else text[:limit] + "..."


def _type_name(t):
    if isinstance(t, tuple):
        return " or ".join(x.__name__ for x in t)
    return t.__name__


def approx(a, b, tol=1e-6):
    """True if a and b are equal, allowing tiny differences in floats (also inside containers)."""
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return math.isclose(a, b, rel_tol=tol, abs_tol=tol)
    if isinstance(a, (list, tuple)) and isinstance(b, (list, tuple)):
        return type(a) is type(b) and len(a) == len(b) and all(approx(x, y, tol) for x, y in zip(a, b))
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(approx(a[k], b[k], tol) for k in a)
    return type(a) is type(b) and a == b


def _norm_output(text):
    lines = [ln.rstrip() for ln in text.strip().splitlines()]
    return "\n".join(lines)


class _Checker:
    """The helpers available to a problem's check code."""

    def __init__(self, code, ns, out, given):
        self.code = code
        self.ns = ns
        self.out = out
        self.given = given
        try:
            self.tree = ast.parse(code)
        except SyntaxError:
            self.tree = ast.parse("")

    # -- basics ---------------------------------------------------------
    def fail(self, msg):
        raise CheckFailed(msg)

    def expect(self, cond, msg):
        if not cond:
            raise CheckFailed(msg)

    # -- variables ------------------------------------------------------
    def var(self, name, types=None):
        """Return the student's variable, failing nicely if it's missing or the wrong type."""
        if name not in self.ns:
            self.fail(f"I couldn't find a variable called `{name}`. Check the spelling "
                      f"(Python is case-sensitive).")
        value = self.ns[name]
        if types is not None:
            ok = isinstance(value, types)
            wanted = types if isinstance(types, tuple) else (types,)
            if isinstance(value, bool) and bool not in wanted:
                ok = False
            if not ok:
                self.fail(f"`{name}` should be of type {_type_name(types)}, but it is "
                          f"{type(value).__name__} ({_show(value, 60)}).")
        return value

    def expect_var(self, name, expected, types=None, tol=1e-6):
        """Expected values are always shown: a student who can see the difference between
        their value and the right one learns the point faster than one left guessing."""
        if types is None and not isinstance(expected, (int, float)):
            types = type(expected)
        value = self.var(name, types)
        ok = approx(value, expected, tol) if not isinstance(expected, (int, float)) or isinstance(expected, bool) \
            else (isinstance(value, (int, float)) and not isinstance(value, bool) and approx(value, expected, tol))
        if not ok:
            self.fail(f"`{name}` should be {_show(expected)}, but it is {_show(value)}.")

    # -- printed output ---------------------------------------------------
    def out_lines(self):
        return [ln.strip() for ln in self.out.splitlines() if ln.strip()]

    def expect_output(self, expected):
        expected = str(expected)
        if not self.out.strip():
            self.fail("Your code didn't print anything. Use `print(...)` to show your answer.")
        if _norm_output(self.out) != _norm_output(expected):
            self.fail("The printed output isn't quite right.\nExpected:\n"
                      f"{_norm_output(expected)}\nYours:\n{_norm_output(self.out)}")

    def expect_in_output(self, text, msg=None):
        if str(text) not in self.out:
            self.fail(msg or f"I expected to see `{text}` in the printed output.")

    def expect_printed_number(self, expected, tol=1e-6, msg=None):
        """Pass if any printed line is (or ends with) a number close to expected."""
        for ln in self.out_lines():
            for token in (ln, ln.split()[-1]):
                try:
                    if approx(float(token.strip("$%,")), expected, tol):
                        return
                except ValueError:
                    pass
        if not self.out.strip():
            self.fail("Your code didn't print anything. Use `print(...)` to show your answer.")
        self.fail(msg or "I couldn't find the right number in the printed output. Check your calculation.")

    # -- code structure ---------------------------------------------------
    def uses(self, *node_names):
        wanted = tuple(getattr(ast, n) for n in node_names)
        return any(isinstance(node, wanted) for node in ast.walk(self.tree))

    def expect_uses(self, node_name, msg):
        if not self.uses(node_name):
            self.fail(msg)

    def calls(self, name):
        """True if the code calls a function or method with this name."""
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Call):
                f = node.func
                if (isinstance(f, ast.Name) and f.id == name) or (isinstance(f, ast.Attribute) and f.attr == name):
                    return True
        return False

    def expect_calls(self, name, msg=None):
        if not self.calls(name):
            self.fail(msg or f"Use `{name}()` in your answer.")

    # -- functions ----------------------------------------------------------
    def func(self, name):
        if name not in self.ns:
            self.fail(f"I couldn't find a function called `{name}`. Define it with `def {name}(...):`.")
        f = self.ns[name]
        if not callable(f):
            self.fail(f"`{name}` exists but it isn't a function. Define it with `def {name}(...):`.")
        return f

    def _call_text(self, name, args, kwargs):
        parts = [_show(a, 60) for a in args] + [f"{k}={_show(v, 60)}" for k, v in kwargs.items()]
        return f"{name}({', '.join(parts)})"

    def call_out(self, name, *args, **kwargs):
        """Call the student's function. Returns (return value, what it printed)."""
        f = self.func(name)
        buf = io.StringIO()
        try:
            with contextlib.redirect_stdout(buf):
                result = f(*args, **kwargs)
        except CheckFailed:
            raise
        except BaseException as exc:
            self.fail(f"When I called `{self._call_text(name, args, kwargs)}` your function raised "
                      f"{type(exc).__name__}: {exc}")
        return result, buf.getvalue()

    def call(self, name, *args, **kwargs):
        return self.call_out(name, *args, **kwargs)[0]

    def expect_call(self, name, args, expected, kwargs=None, tol=1e-6):
        kwargs = kwargs or {}
        result = self.call(name, *args, **kwargs)
        if not approx(result, expected, tol) and not (
                isinstance(expected, float) and isinstance(result, (int, float))
                and not isinstance(result, bool) and approx(float(result), expected, tol)):
            text = self._call_text(name, args, kwargs)
            if result is None:
                self.fail(f"`{text}` returned None. Did you forget to `return` the answer "
                          f"(printing it is not the same as returning it)?")
            self.fail(f"`{text}` should return {_show(expected)}, but it returned {_show(result)}.")


_PUBLIC = ["fail", "expect", "var", "expect_var", "out_lines", "expect_output", "expect_in_output",
           "expect_printed_number", "uses", "expect_uses", "calls", "expect_calls", "func",
           "call", "call_out", "expect_call"]


def _run_check(code, setup, check):
    """Returns (namespace, stdout, error, failure message or None) for one set of given values."""
    ns, out, error = execute(code, setup)
    if error:
        return ns, out, error, None
    given = {}
    if setup:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(setup, "<given>", "exec"), given)
    checker = _Checker(code, ns, out, given)
    env = {name: getattr(checker, name) for name in _PUBLIC}
    env.update(ns=ns, out=out, code=code, given=given, approx=approx, math=math)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(check, "<check>", "exec"), env)
    except CheckFailed as exc:
        return ns, out, None, str(exc)
    except Exception as exc:
        return ns, out, None, ("Your answer isn't in the form the question asks for "
                               f"({type(exc).__name__}: {exc}). Re-read the question.")
    return ns, out, None, None


def run(code, setup="", files=None):
    """Run code and report what it printed. With files ({relative path: text}), the code runs
    in a temporary folder containing them, as a script run from the practice terminal would."""
    if files is None:
        _, out, error = execute(code, setup)
        return {"stdout": out, "error": error}
    import os
    import shutil
    import tempfile
    before = os.getcwd()
    work = tempfile.mkdtemp()
    try:
        for path, text in files.items():
            full = os.path.join(work, path)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "w") as handle_:
                handle_.write(text)
        os.chdir(work)
        _, out, error = execute(code, setup)
    finally:
        os.chdir(before)
        shutil.rmtree(work, ignore_errors=True)
    return {"stdout": out, "error": error}


def _has_literals(code):
    """True if the code contains a number other than the small ones that appear in ordinary
    code (0, 1, 2, 100 and the like), which suggests a value was typed in from the question."""
    try:
        tree = ast.parse(code)
    except SyntaxError:
        return False
    return any(isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool)
               and n.value not in (0, 1, 2, 3, 4, 10, 100, 1000, 0.5) for n in ast.walk(tree))


# Code patterns that run without error but never do what the student meant. Explained in front
# of the check's own message when a check fails.
_TRAPS = [
    (r"==\s*(\"[^\"]*\"|'[^']*')\s+or\s+(\"[^\"]*\"|'[^']*')",
     "`x == \"a\" or \"b\"` doesn't do what it looks like. Python reads it as `(x == \"a\") or \"b\"`, "
     "and a non-empty string counts as true, so the condition is always true. Write `x == \"a\" or x == \"b\"`."),
    (r"\b(\w+)\s*=\s*\1\.(append|sort|reverse|extend|insert|remove|clear|update)\(",
     "`items = items.append(...)` replaces your list with `None`: `append` changes the list in place and "
     "returns nothing. Call it on its own line, without the `=`."),
]


def _with_traps(code, message):
    for pattern, explanation in _TRAPS:
        if re.search(pattern, code):
            return explanation + "\n\n" + message
    return message


def check(code, setup="", check="", variants=()):
    """Run the code and its checks: first with the given values shown to the student, then with
    each alternative set of given values (which catches typed-in answers)."""
    _, out, error, failure = _run_check(code, setup, check)
    result = {"stdout": out, "error": error, "passed": False, "feedback": None}
    if error:
        result["feedback"] = "Your code stopped with an error. Fix that first, then check again."
        return result
    if failure:
        result["feedback"] = _with_traps(code, failure)
        return result
    for alt in variants:
        _, _, alt_error, alt_failure = _run_check(code, alt, check)
        if alt_error or alt_failure:
            detail = alt_error["text"] if alt_error else alt_failure
            result["feedback"] = _with_traps(code, (
                "Your code works for the values shown, but I also check it with other given values. "
                "With these:\n" + alt.strip() + "\n\nit doesn't:\n" + detail +
                ("\n\nIf you typed the numbers from the question into your code, use the variables instead."
                 if _has_literals(code) else "")))
            return result
    result["passed"] = True
    result["feedback"] = "Correct!"
    return result


def handle(request_json):
    """Entry point used by the browser worker."""
    req = json.loads(request_json)
    if req.get("type") == "check":
        res = check(req["code"], req.get("setup", ""), req.get("check", ""), req.get("variants", []))
    else:
        res = run(req["code"], req.get("setup", ""), req.get("files"))
    return json.dumps(res)
