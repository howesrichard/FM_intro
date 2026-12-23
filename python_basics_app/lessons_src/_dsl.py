"""Small helpers for writing lessons. See README.md in this folder."""


def problem(id, title, prompt, solution, check, starter="", setup="", variants=(), hints=(), wrong=()):
    """One exercise.

    prompt    what the student is asked to do (markdown)
    solution  a reference answer; tools/selftest.py makes sure it passes
    check     Python run after the student's code, using the helpers in py/harness.py
    starter   code placed in the editor to begin with
    setup     "given" code, shown read-only and run before the student's code
    variants  other versions of setup; the answer must work for all of them
    hints     shown one at a time after failed attempts
    wrong     answers that must NOT pass (used only by the self-test)
    """
    return dict(id=id, title=title, prompt=prompt.strip(), solution=solution.strip() + "\n",
                check=check.strip() + "\n", starter=starter.strip("\n"), setup=setup.strip(),
                variants=[v.strip() for v in variants], hints=list(hints),
                wrong=[w.strip() + "\n" for w in wrong])


def concept(id, title, text, problems):
    return dict(id=id, title=title, text=text.strip(), problems=problems)


def task(id, title, prompt, checks, solution, files=None, folders=(), setup=(), cwd=None, remote=None,
         repo=None, hints=()):
    """One exercise done in the practice terminal (see README.md, "Terminal and git problems").

    prompt    what the student is asked to do (markdown)
    checks    a list of [check_name, arguments...] that must all hold afterwards
    solution  steps that solve it; tools/selftest_workspace.js makes sure they pass
    files     {path: text} present at the start, relative to the home folder
    folders   empty folders present at the start
    setup     steps performed before the student starts (commands, edits, a colleague's pushes)
    cwd       the folder the terminal starts in
    remote    {"url": ..., "steps": [...]}: a repository on the pretend GitHub
    repo      the repository's folder; turns on the git picture and is where git checks look
    """
    return dict(kind="workspace", id=id, title=title, prompt=prompt.strip(), checks=list(checks),
                solution=list(solution), hints=list(hints), repo=repo,
                scenario=dict(files=files or {}, folders=list(folders), setup=list(setup), cwd=cwd, remote=remote))


def module(id, title, source, intro, concepts, track="python", source_note=None):
    """source_note: how the module relates to its source, e.g. "the terminal section of notebook";
    the default is "the notebook" for an .ipynb source and nothing otherwise."""
    return dict(id=id, title=title, source=source, source_note=source_note, intro=intro.strip(),
                concepts=concepts, track=track)
