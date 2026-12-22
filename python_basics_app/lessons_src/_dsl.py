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


def module(id, title, source, intro, concepts):
    return dict(id=id, title=title, source=source, intro=intro.strip(), concepts=concepts)
