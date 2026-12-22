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
    parts = re.split(r"(`[^`]+`)", text)
    out = []
    for part in parts:
        if len(part) > 1 and part.startswith("`") and part.endswith("`"):
            out.append("<code>" + html.escape(part[1:-1], quote=False) + "</code>")
        else:
            part = html.escape(part, quote=False)
            part = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", part)
            part = re.sub(r"(?<![\w*])\*([^*\s][^*]*?)\*(?![\w*])", r"<em>\1</em>", part)
            out.append(part)
    return "".join(out)


def markdown(text):
    """A deliberately small markdown subset: paragraphs, ### headings, - lists,
    ``` code blocks, `code`, **bold** and *italic*."""
    out, para, items = [], [], []
    lines = text.strip().splitlines()

    def flush():
        if para:
            out.append("<p>" + _inline(" ".join(para)) + "</p>")
            para.clear()
        if items:
            out.append("<ul>" + "".join(f"<li>{_inline(i)}</li>" for i in items) + "</ul>")
            items.clear()

    i = 0
    while i < len(lines):
        line = lines[i]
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
        elif line.startswith("- "):
            if para:
                flush()
            items.append(line[2:])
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


def build():
    modules = load_modules()
    validate(modules)
    data = []
    for m in modules:
        data.append({
            "id": m["id"], "title": m["title"], "source": m["source"], "intro": markdown(m["intro"]),
            "concepts": [{
                "id": c["id"], "title": c["title"], "text": markdown(c["text"]),
                "problems": [{
                    "id": f"{m['id']}.{c['id']}.{p['id']}", "title": p["title"],
                    "prompt": markdown(p["prompt"]), "starter": p["starter"], "setup": p["setup"],
                    "variants": p["variants"], "check": p["check"], "solution": p["solution"],
                    "hints": [_inline(h) for h in p["hints"]],
                } for p in c["problems"]],
            } for c in m["concepts"]],
        })
    out = APP / "lessons.json"
    out.write_text(json.dumps({"modules": data}, indent=1) + "\n")
    n_c = sum(len(m["concepts"]) for m in data)
    n_p = sum(len(c["problems"]) for m in data for c in m["concepts"])
    print(f"Wrote {out.name}: {len(data)} modules, {n_c} concepts, {n_p} problems")


if __name__ == "__main__":
    build()
