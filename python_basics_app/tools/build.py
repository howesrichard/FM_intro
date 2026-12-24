"""Builds lessons.json (what the web app loads) from the Python files in lessons_src/.

    python tools/build.py
"""

import html
import importlib
import json
import re
import sys
from pathlib import Path

APP = Path(__file__).resolve().parent.parent
SRC = APP / "lessons_src"
sys.path.insert(0, str(SRC))


def _inline(text):
    # Code spans are set aside first so that * inside them is left alone, then bold and italic
    # are applied to the whole line, so that **`code`** works, and the spans are put back.
    spans = []

    def keep(match):
        spans.append("<code>" + html.escape(match.group(1), quote=False) + "</code>")
        return f"\x00{len(spans) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep, text)
    text = html.escape(text, quote=False)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", text)
    return re.sub(r"\x00(\d+)\x00", lambda m: spans[int(m.group(1))], text)


def markdown(text):
    """A deliberately small markdown subset: paragraphs, ### headings, - lists, 1. lists,
    ``` code blocks, `code`, **bold** and *italic*."""
    out, para, items = [], [], []
    kind = ["ul"]
    lines = text.strip().splitlines()

    def flush():
        if para:
            out.append("<p>" + _inline(" ".join(para)) + "</p>")
            para.clear()
        if items:
            out.append(f"<{kind[0]}>" + "".join(f"<li>{_inline(i)}</li>" for i in items) + f"</{kind[0]}>")
            items.clear()

    i = 0
    while i < len(lines):
        line = lines[i]
        numbered = re.match(r"\d+\. ", line)
        if line.startswith("```"):
            flush()
            block = []
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                block.append(lines[i])
                i += 1
            out.append("<pre><code>" + html.escape("\n".join(block), quote=False) + "</code></pre>")
        elif line.startswith("### "):
            flush()
            out.append("<h3>" + _inline(line[4:]) + "</h3>")
        elif line.startswith("- ") or numbered:
            wanted = "ol" if numbered else "ul"
            if para or (items and kind[0] != wanted):
                flush()
            kind[0] = wanted
            items.append(line[numbered.end():] if numbered else line[2:])
        elif items and line.startswith("  ") and line.strip():
            items[-1] += " " + line.strip()
        elif not line.strip():
            flush()
        else:
            if items:
                flush()
            para.append(line.strip())
        i += 1
    flush()
    return "\n".join(out)


def load_modules():
    modules = []
    for path in sorted(SRC.glob("m[0-9]*.py")):
        modules.append(importlib.import_module(path.stem).MODULE)
    return modules


def validate(modules):
    seen = set()
    for m in modules:
        for c in m["concepts"]:
            assert c["problems"], f"{m['id']}.{c['id']} has no problems"
            for p in c["problems"]:
                key = f"{m['id']}.{c['id']}.{p['id']}"
                assert key not in seen, f"duplicate id {key}"
                seen.add(key)


# Where the course materials live; each module's source is linked to its page there.
COURSE_URL = "https://github.com/howesrichard/FM_intro/blob/main/"

TRACKS = [
    {"id": "python", "title": "Python basics", "note": ""},
    {"id": "tools", "title": "Terminal and Git", "note": "Recommended after Python basics"},
]


def export_problem(key, p):
    common = {"id": key, "title": p["title"], "prompt": markdown(p["prompt"]),
              "hints": [_inline(h) for h in p["hints"]], "solution": p["solution"]}
    if p.get("kind") == "workspace":
        return {**common, "kind": "workspace", "scenario": p["scenario"], "checks": p["checks"], "repo": p["repo"]}
    return {**common, "kind": "code", "starter": p["starter"], "setup": p["setup"],
            "variants": p["variants"], "check": p["check"]}


def build():
    modules = load_modules()
    validate(modules)
    data = []
    for m in modules:
        data.append({
            "id": m["id"], "title": m["title"], "source": m["source"], "track": m["track"],
            "source_note": m.get("source_note") or ("the notebook" if m["source"].endswith(".ipynb") else ""),
            "source_url": COURSE_URL + m["source"],
            "intro": markdown(m["intro"]),
            "concepts": [{
                "id": c["id"], "title": c["title"], "text": markdown(c["text"]),
                "problems": [export_problem(f"{m['id']}.{c['id']}.{p['id']}", p) for p in c["problems"]],
            } for c in m["concepts"]],
        })
    out = APP / "lessons.json"
    out.write_text(json.dumps({"tracks": TRACKS, "modules": data}, indent=1) + "\n")
    n_c = sum(len(m["concepts"]) for m in data)
    n_p = sum(len(c["problems"]) for m in data for c in m["concepts"])
    print(f"Wrote {out.name}: {len(data)} modules, {n_c} concepts, {n_p} problems")


if __name__ == "__main__":
    build()
