"""Checks a student's completion code.

    python tools/verify_code.py "Jane Citizen" FM-7F-1A2B3C4D5E

The code is tied to the student's name and to the set of modules they completed. It is a
deterrent rather than real security: the app runs entirely in the student's browser, so a
determined student could work out how codes are made.
"""

import hashlib
import sys
from pathlib import Path

SALT = "fm-intro-2026"  # must match CODE_SALT in js/app.js

sys.path.insert(0, str(Path(__file__).resolve().parent))


def make_code(name, mask):
    clean = " ".join(name.strip().lower().split())
    mask_hex = f"{mask:02X}"
    digest = hashlib.sha256(f"{SALT}|{clean}|{mask_hex}".encode()).hexdigest()[:10].upper()
    return f"FM-{mask_hex}-{digest}"


def main():
    if len(sys.argv) != 3:
        print(__doc__)
        return 2
    name, code = sys.argv[1], sys.argv[2].strip().upper()
    try:
        mask = int(code.split("-")[1], 16)
    except (IndexError, ValueError):
        print("That doesn't look like a completion code.")
        return 1
    if make_code(name, mask) != code:
        print(f"NOT VALID for the name {name!r}. Check the spelling of the name against what the student typed.")
        return 1
    from build import load_modules
    titles = [m["title"] for m in load_modules()]
    done = [t for i, t in enumerate(titles) if mask & (1 << i)]
    print(f"Valid. {name} has completed {len(done)} of {len(titles)} modules:")
    for i, t in enumerate(titles):
        print(f"  [{'x' if mask & (1 << i) else ' '}] {i}. {t}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
