"""Checks every problem: the reference solution must pass, and the starter code and any
listed wrong answers must not.

    python tools/selftest.py        (needs scipy for the Black-Scholes problem)
"""

import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(APP / "py"))
sys.path.insert(0, str(APP / "tools"))

import harness  # noqa: E402
from build import load_modules, validate  # noqa: E402


def main():
    modules = load_modules()
    validate(modules)
    problems = failures = 0
    for m in modules:
        for c in m["concepts"]:
            for p in c["problems"]:
                if p.get("kind") == "workspace":
                    continue  # checked by tools/selftest_workspace.js
                problems += 1
                key = f"{m['id']}.{c['id']}.{p['id']}"
                args = (p["setup"], p["check"], p["variants"])
                res = harness.check(p["solution"], *args)
                if not res["passed"]:
                    failures += 1
                    detail = res["error"]["text"] if res["error"] else res["feedback"]
                    print(f"FAIL {key}: the solution does not pass\n     {detail}")
                for label, code in [("starter", p["starter"] + "\n")] + [("wrong answer", w) for w in p["wrong"]]:
                    if harness.check(code, *args)["passed"]:
                        failures += 1
                        print(f"FAIL {key}: the {label} passes but should not\n{code}")
    print(f"{problems} Python problems checked, {failures} failures")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
