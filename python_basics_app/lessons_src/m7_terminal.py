from _dsl import module, concept, task

PRICES = "date,close\n" + "".join(f"2024-06-{d:02d},{100 + d * 0.5:.2f}\n" for d in range(3, 29))

BASE = {
    "finma/README.md": "# FINMA practice folder\n\nFiles for practising the terminal.\n",
    "finma/notes.txt": "Remember to check the dividend dates.\n",
    "finma/.settings": "theme=dark\n",
    "finma/data/prices.csv": PRICES,
    "finma/data/dividends.csv": "date,amount\n2024-03-15,0.22\n2024-06-14,0.23\n",
    "finma/reports/summary.txt": "Q1 summary: portfolio up 4.2%.\n",
}


def files(extra=None, without=()):
    result = {k: v for k, v in BASE.items() if k not in without}
    result.update(extra or {})
    return result


MODULE = module(
    "terminal", "The terminal", "you use a real terminal in class, with these same commands, to run scripts and to use git.", track="tools", intro="""
The **terminal** is a window where you control the computer by typing commands rather than
clicking. It looks austere, but it is fast, precise and repeatable, and it is how you will run
Python scripts and use git throughout the course.

The terminal here is a practice one that lives in this page. It behaves like the one you will
be given on Day 1 of the course, so there is nothing to set up now. (That one is a Linux
terminal, and the program that reads your commands is called *bash*; neither name matters
yet.) The practice folder exists only in this page, so you cannot break anything: experiment
freely, and press **Reset** to start a problem again.
""",
    concepts=[
        concept("where", "Where am I, and what's here?", """
A terminal is always "in" one folder, called the **working directory**. (Folder and directory
mean the same thing.) The **prompt** shows where you are and waits for a command:

```
student ~/finma $
```

`student` is your user name and `~/finma` is the folder you are in. `~` is shorthand for your
**home folder**, here `/home/student`. Type a command after the `$` and press Enter.

- `pwd` (*print working directory*) shows the full path of the folder you are in
- `ls` (*list*) shows the files and folders it contains
- `ls -a` shows *all* of them, including **hidden** ones, whose names start with a dot

`-a` is an **option** (or *flag*): a short code after the command that changes how it behaves.
In `ls -a`, the entries `.` and `..` stand for "this folder" and "the folder above".

The **Files** panel beside the terminal shows the same folder as a picture, and updates as
you work.
""", [
            task("look", "Look around", """
Find out which folder you are in with `pwd`, then list its contents with `ls`.
""",
                 files=files(), cwd="~/finma",
                 checks=[["ran", r"^pwd$", "run `pwd`"], ["ran", r"^ls$", "run `ls` on its own"]],
                 solution=["pwd", "ls"],
                 hints=["Type `pwd` and press Enter, then `ls` and press Enter."]),
            task("hidden", "Find the hidden file", """
This folder contains a hidden file: one whose name starts with a dot, which plain `ls` leaves
out. (The Files panel on the left shows it.) List the folder again with the
option that shows hidden files too.
""",
                 files=files(), cwd="~/finma",
                 checks=[["ran", r"^ls\s+-\w*a", "listed the folder with the `-a` option"]],
                 solution=["ls -a"],
                 hints=["The option that shows hidden files is `-a`."]),
        ]),
        concept("moving", "Moving around", """
`cd` (*change directory*) moves you into another folder.

```
cd data         into the folder "data", inside the current folder
cd ..           up one level, to the folder that contains this one
cd ../reports   up one level, then down into "reports"
cd ~            straight to your home folder (plain cd does the same)
```

A **path** says where something is. There are two kinds:

- a **relative path** starts from where you are now: `data/prices.csv`
- an **absolute path** starts from the top of the file system with a `/`, and means the same
  thing wherever you are: `/home/student/finma/data/prices.csv`

Watch the prompt: it changes to show your new location.
""", [
            task("into", "Into a folder", """
Move into the `data` folder and list what is in it.
""",
                 files=files(), cwd="~/finma",
                 checks=[["cwd", "~/finma/data"], ["ran", r"^ls\b", "listed the folder with `ls`"]],
                 solution=["cd data", "ls"],
                 hints=["`cd data` moves you in. Then `ls`."]),
            task("across", "Up and across", """
You are deep inside the `data` folder. Move to the `reports` folder, which sits alongside
`data` inside `finma`.
""",
                 files=files({"finma/data/2024/june/trades.csv": "id,qty\n1,100\n"}), cwd="~/finma/data/2024/june",
                 checks=[["cwd", "~/finma/reports"]],
                 solution=["cd ../../../reports"],
                 hints=["`cd ..` goes up one level. You can repeat it, or chain the steps: `cd ../..`.",
                        "From `finma`, the folder you want is `reports`. In one go: `cd ../../../reports`.",
                        "An absolute path also works from anywhere: `cd ~/finma/reports`."]),
            task("home", "Home in one step", """
Wherever you are, one short command takes you to your home folder. Use it.
""",
                 files=files({"finma/data/2024/june/trades.csv": "id,qty\n1,100\n"}), cwd="~/finma/data/2024/june",
                 checks=[["cwd", "~"]],
                 solution=["cd"],
                 hints=["`cd ~`, or just `cd` on its own."]),
        ]),
        concept("making", "Making folders and files", """
- `mkdir models` (*make directory*) creates a folder
- `touch notes.txt` creates an empty file (or, if the file exists, leaves its contents alone)

Both accept paths, so `touch models/dcf.py` creates the file inside `models` without your
having to `cd` there first. You can also give several names at once: `mkdir data output`.

Avoid spaces in file and folder names. The terminal uses spaces to separate the parts of a
command, so `mkdir my models` creates *two* folders. Use an underscore or hyphen instead:
`my_models`.

To put something *into* a file, click it in the Files panel: it opens in an editor.
""", [
            task("create", "A folder and a file", """
Inside `finma`, create a folder called `models`, and inside that an empty file called `dcf.py`.
""",
                 files=files(), cwd="~/finma",
                 checks=[["is_dir", "~/finma/models"], ["is_file", "~/finma/models/dcf.py"]],
                 solution=["mkdir models", "touch models/dcf.py"],
                 hints=["`mkdir models` makes the folder.", "`touch models/dcf.py` makes the file inside it."]),
            task("skeleton", "A project skeleton", """
Set up the skeleton of a new project inside `finma`:

- a folder called `valuation`
- inside it, two folders: `data` and `output`
- inside it, an empty file called `README.md`
""",
                 files=files(), cwd="~/finma",
                 checks=[["is_dir", "~/finma/valuation/data"], ["is_dir", "~/finma/valuation/output"],
                         ["is_file", "~/finma/valuation/README.md"]],
                 solution=["mkdir valuation", "cd valuation", "mkdir data output", "touch README.md"],
                 hints=["Make `valuation` first, then `cd` into it.", "`mkdir data output` makes both folders in one command."]),
        ]),
        concept("reading", "Looking inside files", """
- `cat notes.txt` prints the whole of a file to the terminal
- `head prices.csv` prints just the first 10 lines, which is ideal for a quick look at a large
  data file
- `head -n 3 prices.csv` prints the first 3 lines

These commands only *show* a file; they never change it.
""", [
            task("todo", "Follow the instruction", """
The file `todo.txt` contains an instruction. Read it with `cat`, then do what it says.
""",
                 files=files({"finma/todo.txt": "Create an empty file called watchlist.txt inside the data folder.\n"}), cwd="~/finma",
                 checks=[["missing", "~/finma/watchlist.txt", {"msg": "`watchlist.txt` is in the `finma` folder, but the instruction says inside the `data` folder. Move it there with `mv`."}],
                         ["is_file", "~/finma/data/watchlist.txt", {"msg": "I couldn't find `data/watchlist.txt`. Read `todo.txt` with `cat todo.txt` and do exactly what it says."}]],
                 solution=["cat todo.txt", "touch data/watchlist.txt"],
                 hints=["`cat todo.txt` shows the instruction.", "You already know the command that creates an empty file."]),
            task("head", "Peek at a data file", """
`data/prices.csv` is a long file. Show only its first 3 lines.
""",
                 files=files(), cwd="~/finma",
                 checks=[["ran", r"^head\s+(-n\s*3|-3)\s+\S*prices\.csv$", "shown the first 3 lines of `data/prices.csv` with `head`"]],
                 solution=["head -n 3 data/prices.csv"],
                 hints=["The pattern is `head -n 3 path/to/file`."]),
        ]),
        concept("copying", "Copying, moving and renaming", """
- `cp source destination` copies a file
- `cp -r source destination` copies a whole folder (`-r` means *recursive*: the folder and
  everything inside it)
- `mv source destination` moves a file or folder

There is no separate rename command: renaming is just moving to a new name.

```
cp prices.csv prices_backup.csv     make a copy with a new name
mv draft.txt final.txt              rename
mv final.txt reports                move into the folder "reports"
mv draft.txt reports/final.txt      move and rename in one step
```

If the destination is an existing folder, the file goes *into* it and keeps its name.
Be careful: if the destination is an existing file, `cp` and `mv` replace it without asking.
""", [
            task("backup", "Make a backup", """
Make a copy of `data/prices.csv` called `prices_backup.csv`, in the same `data` folder.
""",
                 files=files(), cwd="~/finma",
                 checks=[["same_file", "~/finma/data/prices.csv", "~/finma/data/prices_backup.csv"]],
                 solution=["cp data/prices.csv data/prices_backup.csv"],
                 hints=["`cp data/prices.csv data/prices_backup.csv`"]),
            task("rename", "Rename and file away", """
`draft.txt` is finished. Rename it to `q1_report.txt` and put it in the `reports` folder.
""",
                 files=files({"finma/draft.txt": "Q1 report: revenue grew 8%.\n"}), cwd="~/finma",
                 checks=[["missing", "~/finma/draft.txt"], ["file_contains", "~/finma/reports/q1_report.txt", "revenue grew 8%"]],
                 solution=["mv draft.txt reports/q1_report.txt"],
                 hints=["`mv` can move and rename at the same time.", "`mv draft.txt reports/q1_report.txt`"]),
            task("archive", "Copy a whole folder", """
Copy the whole `data` folder, with everything in it, to a new folder called `data_archive`.
The original must stay where it is.
""",
                 files=files(), cwd="~/finma",
                 checks=[["is_dir", "~/finma/data"], ["same_file", "~/finma/data/prices.csv", "~/finma/data_archive/prices.csv"],
                         ["same_file", "~/finma/data/dividends.csv", "~/finma/data_archive/dividends.csv"]],
                 solution=["cp -r data data_archive"],
                 hints=["Plain `cp` refuses to copy a folder. Add the `-r` option."]),
        ]),
        concept("deleting", "Deleting, with no undo", """
- `rm notes.txt` (*remove*) deletes a file
- `rm -r scratch` deletes a folder and everything inside it
- `rm a.txt b.txt c.txt` deletes several things at once: `rm` takes as many names as you give it

**There is no recycle bin and no undo.** What `rm` deletes is gone, immediately and without a
confirmation. Two habits will save you one day:

- run `ls` first, so you can see exactly what you are about to delete
- read the command once more before pressing Enter, especially with `-r`

**Wildcards.** A `*` in a name stands for "anything here". So `*.tmp` means every name in the
folder that ends in `.tmp`, and `part*` means every name that starts with `part`. The terminal
swaps the pattern for the matching names *before* the command runs, so `rm *.tmp` is exactly
the same as typing out every `.tmp` file by hand. Wildcards work with any command, not just
`rm`: `ls *.csv` lists only the csv files.

Because a wildcard can match more than you meant, the `ls`-first habit matters most here: run
`ls *.tmp`, check that the list is exactly what you expect, and only then run `rm *.tmp`.

(In this practice terminal, **Reset** brings everything back. A real terminal has no such button,
which is one of the reasons to keep your work in git, which remembers every saved version of
your files. Git is the next module.)
""", [
            task("tidy", "Tidy up", """
Delete the file `old_notes.txt` and the whole `scratch` folder. Leave everything else alone.
""",
                 files=files({"finma/old_notes.txt": "out of date\n", "finma/scratch/test1.py": "print(1)\n", "finma/scratch/test2.py": "print(2)\n"}),
                 cwd="~/finma",
                 checks=[["missing", "~/finma/old_notes.txt"], ["missing", "~/finma/scratch"],
                         ["is_file", "~/finma/notes.txt", {"msg": "`notes.txt` should not have been deleted. Press Reset and try again."}],
                         ["is_file", "~/finma/data/prices.csv", {"msg": "The `data` folder should not have been touched. Press Reset and try again."}]],
                 solution=["rm old_notes.txt", "rm -r scratch"],
                 hints=["`rm old_notes.txt` deletes the file.", "A folder needs `rm -r`."]),
            task("selective", "Delete two files in one command", """
The `downloads` folder contains two temporary files ending in `.tmp` and one file you need.
Delete both temporary files with a **single** `rm` command, giving it both names, and keep
`prices_final.csv`. (Type the names out: save the wildcard for the next problem.)
""",
                 files=files({"finma/downloads/part1.tmp": "x\n", "finma/downloads/part2.tmp": "y\n", "finma/downloads/prices_final.csv": PRICES}),
                 cwd="~/finma",
                 checks=[["ran", r"(^|&&|;)\s*rm\s+(?!-)[^*\s]+\s+(?!-)[^*\s]+",
                          "deleted both files with one `rm` command (if you deleted them one at a time, press Reset and give `rm` both names at once)"],
                         ["missing", "~/finma/downloads/part1.tmp"], ["missing", "~/finma/downloads/part2.tmp"],
                         ["is_file", "~/finma/downloads/prices_final.csv", {"msg": "`prices_final.csv` should not have been deleted. Press Reset and try again."}]],
                 solution=["cd downloads", "ls", "rm part1.tmp part2.tmp"],
                 hints=["Look first: `ls downloads`.", "`rm` accepts several names: `rm downloads/part1.tmp downloads/part2.tmp`."]),
            task("wildcard", "Look first, then delete with a wildcard", """
The `exports` folder holds the results you need, `results.csv` and `run_log.txt`, mixed in
with six leftover `.tmp` files.

First use `ls` with a wildcard to see exactly which files end in `.tmp`. If the list is what
you expect, delete them all with one `rm` and the same wildcard.
""",
                 files=files({f"finma/exports/chunk_{n:02d}.tmp": f"chunk {n}\n" for n in range(1, 7)}
                             | {"finma/exports/results.csv": PRICES, "finma/exports/run_log.txt": "Backtest finished in 4.2s\n"}),
                 cwd="~/finma",
                 checks=[["ran", r"(^|&&|;)\s*ls\s+[^&;]*\*", "looked first with `ls` and a wildcard, such as `ls exports/*.tmp`"],
                         ["ran", r"(^|&&|;)\s*rm\s+[^&;]*\*", "deleted the files with `rm` and a wildcard"]]
                        + [["missing", f"~/finma/exports/chunk_{n:02d}.tmp"] for n in range(1, 7)]
                        + [["is_file", "~/finma/exports/results.csv", {"msg": "`results.csv` should not have been deleted. Press Reset and try again."}],
                           ["is_file", "~/finma/exports/run_log.txt", {"msg": "`run_log.txt` should not have been deleted. Press Reset and try again."}]],
                 solution=["cd exports", "ls *.tmp", "rm *.tmp"],
                 hints=["`ls exports/*.tmp` lists only the names that end in `.tmp`.",
                        "If that list is the six chunk files and nothing else, `rm exports/*.tmp` deletes exactly those."]),
        ]),
        concept("faster", "Working faster", """
Nobody types every command in full. Three habits make the terminal quick:

- **Tab completion.** Type the first few letters of a command, file or folder and press
  **Tab**: the terminal completes the name for you. If several names match, it completes as far
  as it can and shows the choices. This is faster, and it prevents typos: if Tab completes
  nothing, the name you have in mind probably doesn't exist.
- **History.** Press the **up arrow** to bring back your previous command, and again for the
  one before. Edit it if you need to, then press Enter.
- **`clear`** wipes the screen when it gets cluttered. Nothing is deleted.
""", [
            task("tab", "Let Tab do the typing", """
This folder contains a report with a very long name. Copy it to a file called `report.txt`.

Type `cp qu` and press **Tab** rather than typing the whole name.
""",
                 files=files({"finma/quarterly_portfolio_performance_report_2024_final_v2.txt": "Portfolio return: 8.4%\n"}), cwd="~/finma",
                 checks=[["same_file", "~/finma/quarterly_portfolio_performance_report_2024_final_v2.txt", "~/finma/report.txt"]],
                 solution=["cp quarterly_portfolio_performance_report_2024_final_v2.txt report.txt"],
                 hints=["After Tab completes the long name, type the new name `report.txt` and press Enter."]),
        ]),
        concept("unstuck", "Getting unstuck", """
Sooner or later the terminal will seem to freeze: no prompt, and nothing you type works.
Almost always it is simply waiting for something. The way out is nearly always the same:

**Ctrl+C** stops whatever is running and gives you the prompt back. (Hold Ctrl and press C.
There is also a Ctrl+C button above the terminal.)

Common ways to get stuck:

- a command that is waiting for input, such as `cat` with no file name
- an unfinished quote: the prompt changes to `>` because the terminal is waiting for the
  closing `"`
- the Python prompt `>>>`, which you get by typing `python` alone. Ctrl+C does not leave it;
  type `exit()` instead.
- on a real computer, commands with long output such as `git log` show it one page at a time
  and wait, with a `:` at the bottom. Press `q` to get the prompt back. The practice terminal
  prints everything at once.

The other skill is reading error messages. `No such file or directory` means exactly that:
the path you typed doesn't exist *from where you are*. Check where you are with `pwd` and
what is there with `ls`.
""", [
            task("ctrlc", "Escape with Ctrl+C", """
Type `cat` on its own and press Enter. The terminal now just repeats whatever you type: it is
stuck waiting for input.

Get the prompt back with **Ctrl+C**.
""",
                 files=files(), cwd="~/finma",
                 checks=[["interrupted", "cat"], ["idle"]],
                 solution=["cat", ["interrupt"]],
                 hints=["Click in the terminal first, then hold Ctrl and press C. Or use the Ctrl+C button above the terminal."]),
            task("python", "Leave the Python prompt", """
Type `python` on its own and press Enter. The prompt changes to `>>>`: you are now talking to
Python, not to the terminal, so commands such as `ls` no longer work.

Leave Python and get back to the terminal prompt.
""",
                 files=files(), cwd="~/finma",
                 checks=[["left_python"], ["idle"]],
                 solution=["python", "exit()"],
                 hints=["Type `exit()` and press Enter. The brackets are needed."]),
            task("nosuch", "No such file or directory", """
A colleague says: "Run `cat report/summary.txt` and copy that file into the `finma` folder as
`summary_copy.txt`."

Their command doesn't work. Find out why, and make the copy.
""",
                 files=files(), cwd="~/finma",
                 checks=[["same_file", "~/finma/reports/summary.txt", "~/finma/summary_copy.txt"]],
                 solution=[["fail", "cat report/summary.txt"], "ls", "cp reports/summary.txt summary_copy.txt"],
                 hints=["Run the colleague's command and read the error.", "Use `ls` to see what the folder is really called."]),
        ]),
        concept("python", "Running Python scripts", """
You run a Python program saved in a `.py` file by giving its name to `python`:

```
python example.py
```

Python reads the file and runs it from top to bottom. Two things trip people up:

- you must name the file with a path that is right *from where you are*:
  `python scripts/example.py` if it is in a subfolder
- a script that opens other files looks for them relative to the folder **you ran it from**,
  not the folder the script is in

So before running a script, check where you are.
""", [
            task("hello", "Run a script", """
The `scripts` folder contains `hello.py`. Run it with Python.
""",
                 files=files({"finma/scripts/hello.py": 'print("Hello from the terminal!")\nprint("2 + 3 =", 2 + 3)\n'}), cwd="~/finma",
                 checks=[["ran_python", "~/finma/scripts/hello.py"]],
                 solution=["python scripts/hello.py"],
                 hints=["`python scripts/hello.py`, or `cd scripts` and then `python hello.py`."]),
            task("where", "Where you run it matters", """
`average_price.py` reads `data/prices.csv` and prints the average closing price. You are
currently inside the `data` folder.

Try `python ../average_price.py` and read the error. It fails because the script looks for
`data/prices.csv` starting from the folder *you* are in, which is already `data`, and there is
no `data` folder inside `data`. Move to the folder the script expects to be run from, then run
it successfully.
""",
                 files=files({"finma/average_price.py":
                              'lines = open("data/prices.csv").read().splitlines()[1:]\n'
                              'prices = [float(line.split(",")[1]) for line in lines]\n'
                              'print(f"Average close over {len(prices)} days: {sum(prices) / len(prices):.2f}")\n'}),
                 cwd="~/finma/data",
                 checks=[["ran_python", "~/finma/average_price.py"]],
                 solution=["cd ..", "python average_price.py"],
                 hints=["The script looks for `data/prices.csv` starting from the folder you are in.",
                        "Move up to `finma` with `cd ..`, then run `python average_price.py`."]),
            task("challenge", "Module challenge: set up a project", """
Starting from your home folder, organise a new project using everything from this module.

1. Create a folder `valuation` in your home folder, containing two folders, `data` and `scripts`.
2. **Copy** `finma/data/prices.csv` into `valuation/data`.
3. **Move** `finma/average_price.py` into `valuation`.
4. Delete the folder `finma/scratch` and everything in it.
5. Finish inside `valuation`, and run `average_price.py` there.
""",
                 files=files({"finma/average_price.py":
                              'lines = open("data/prices.csv").read().splitlines()[1:]\n'
                              'prices = [float(line.split(",")[1]) for line in lines]\n'
                              'print(f"Average close over {len(prices)} days: {sum(prices) / len(prices):.2f}")\n',
                              "finma/scratch/junk.txt": "junk\n"}),
                 cwd="~",
                 checks=[["is_dir", "~/valuation/data"], ["is_dir", "~/valuation/scripts"],
                         ["same_file", "~/finma/data/prices.csv", "~/valuation/data/prices.csv"],
                         ["missing", "~/finma/average_price.py", {"msg": "`average_price.py` should be moved, not copied: it is still in `finma`."}],
                         ["is_file", "~/valuation/average_price.py"], ["missing", "~/finma/scratch"],
                         ["cwd", "~/valuation"], ["ran_python", "~/valuation/average_price.py"]],
                 solution=["mkdir valuation", "mkdir valuation/data valuation/scripts", "cp finma/data/prices.csv valuation/data",
                           "mv finma/average_price.py valuation", "rm -r finma/scratch", "cd valuation", "python average_price.py"],
                 hints=["Work through the steps in order, pressing Check to see what is still missing.",
                        "`cp finma/data/prices.csv valuation/data` copies the file into the folder.",
                        "`mv finma/average_price.py valuation`, then `rm -r finma/scratch`.",
                        "`cd valuation`, then `python average_price.py`."]),
        ]),
    ])
