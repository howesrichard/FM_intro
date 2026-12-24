# Git command quick reference cheat sheet

## Introduction

Git is a version control system that helps you track changes in your code. GitHub is a website for hosting git repositories online and collaborating with others.

### Why use git?

- Track changes in your code over time
- Collaborate with team members
- Back up your work to the cloud
- Revert to previous versions if something breaks
- Work on multiple features at the same time

## Basic concepts

### Repository (repo)

A folder that git tracks. It contains your project files and a hidden `.git` folder with all the version history.

### Commit

A snapshot of your project at a specific point in time. Like a save point in a video game.

### Branch

A separate line of development. It lets you work on a feature without affecting the main code. The default branch is called `main`.

### Remote

A copy of your repository hosted on GitHub (or another service). Git calls the remote it was cloned from `origin`, so `origin/main` means "the `main` branch as GitHub last saw it".

### How the pieces fit together

Your work moves through four places. Each arrow is one command.

```
 Working directory      Staging area        Local repository        Remote (GitHub)
 (the files you edit)   (what will be in    (the commit history     (the copy everyone
                         the next commit)    in your Codespace)      else can see)

        |                     |                     |                      |
        |----- git add ------>|                     |                      |
        |                     |---- git commit ---->|                      |
        |                     |                     |------ git push ----->|
        |                     |                     |<----- git pull ------|
        |<------------------- git pull (updates your files too) -----------|

 git status tells you what is in the first two columns.
 git log tells you what is in the third.
```

In words: edit a file, `git add` it to the staging area, `git commit` the staged files to your local history, `git push` that history to GitHub. `git pull` brings other people's commits from GitHub into your local repository and your working directory.

A longer visual reference: [Atlassian git cheat sheet (PDF)](https://www.atlassian.com/git/tutorials/atlassian-git-cheatsheet).

---

## Basic workflow with GitHub Codespaces

1. Create a repository in GitHub in the browser.

<img width="657" height="158" alt="New repo" src="https://github.com/user-attachments/assets/76c3fe19-8f7f-4ef1-8a08-951b4fc8b368" />
<img width="1590" height="752" alt="Repo setup" src="https://github.com/user-attachments/assets/9149f0bc-d5c3-47ba-b522-c08a76e838aa" />

2. Launch a Codespace on the new repository.

<img width="966" height="233" alt="Creating a codespace" src="https://github.com/user-attachments/assets/d6252168-ef59-4235-acea-7cbdb218bab8" />

3. Create or edit a file such as `README.md` directly in VS Code running in the Codespace.

Then start using git commands in the terminal (Terminal > New Terminal). The four commands below are the ones you will use every day: `git status`, `git add`, `git commit` and `git push`.

```bash
# Check status. Changed files are red until staged, then green.
git status
git status -s                    # Short format

# 1) Add files to the staging area
git add <file>                   # Add a specific file
git add .                        # Add all changes in this folder and below
git add *.py                     # Add all Python files
git add --all                    # Add everything, including deletions

# 2) Commit the staged files
git commit -m "message"          # Commit with a message. Make it clear, not keyboard spam.
git commit -am "message"         # Add and commit all tracked (already committed) files in one go
git commit --amend               # Change the last commit (only if you have not pushed it yet)

# 3) Push commits to GitHub
git push                         # To the tracking branch on GitHub
git push -u origin <branch>      # First push of a new branch (sets up tracking)
```

If you master the above, then you are 90% of the way there in your git learning journey!

---

## Branches

Git has two commands for moving between branches. `git switch` is the modern one and is used in the practice exercises. `git checkout` is older and does the same job (and more), so you will see it everywhere online. Both work.

```bash
# List branches
git branch                       # Local branches (* marks the one you are on)
git branch -a                    # Local and remote branches

# Create a branch and switch to it
git switch -c <name>             # Modern
git checkout -b <name>           # Older equivalent

# Switch to an existing branch
git switch <name>                # Modern
git checkout <name>              # Older equivalent
git switch -                     # Switch to the previous branch

# Create a branch without switching to it
git branch <name>

# Rename a branch
git branch -m <old> <new>

# Delete a branch
git branch -d <branch>           # Safe: refuses if the branch has unmerged work
git branch -D <branch>           # WARNING: deletes even if unmerged work would be lost
```

---

## Merging

```bash
# Merge another branch into the branch you are on
git merge <branch>

# Give up on a merge that has conflicts and go back to how things were
git merge --abort

# Continue after resolving conflicts
git add <resolved-files>
git commit
```

---

## Remote repositories

```bash
# Copy a repository from GitHub onto your machine (or into a Codespace)
git clone <url>                  # Creates a folder named after the repository
git clone <url> <folder>         # ... or with the folder name you choose

# See which remote(s) this repository talks to
git remote -v                    # Usually one, called origin

# Download new commits and branches from GitHub, but do not change your files
git fetch
git fetch --prune                # ... and forget remote branches that were deleted on GitHub

# Download and merge into the branch you are on (fetch + merge)
git pull                         # From the tracking branch
git pull origin main             # From a specific branch
git pull --no-rebase             # If git asks how to reconcile "divergent branches", use this

# Upload your commits
git push                         # To the tracking branch
git push -u origin <branch>      # First push of a new branch: publish it and set up tracking
```

**A branch created on GitHub does not appear in your Codespace by itself.** If you (or a teammate) created a branch in the browser, your Codespace does not know about it until you fetch:

```bash
git fetch                        # Now git branch -a shows remotes/origin/<name>
git switch <name>                # Creates a local copy that tracks the GitHub branch
```

The same applies in reverse: a branch you create in the terminal with `git switch -c` does not exist on GitHub until you run `git push -u origin <name>`.

---

## History and logs

```bash
# View commit history
git log                          # Full history
git log --oneline                # One line per commit
git log --oneline --graph --all  # Compact graph of every branch
git log -n 5                     # Last 5 commits
git log --since="2 weeks ago"    # Recent commits
git log --author="Name"          # By author

# View a specific commit
git show <commit>                # Show commit details and diff
git show HEAD                    # Show the last commit
git show HEAD~2                  # Show the commit 2 back from the last one

# File history
git log <file>                   # Commits affecting a file
git log -p <file>                # With the diff of each commit
```

---

## Undoing changes

Read this section carefully. Some of these commands throw work away and cannot be undone. The safe ones are listed first.

```bash
# Unstage a file (keeps your edits; only takes it out of the next commit)
git restore --staged <file>      # Modern
git reset <file>                 # Older equivalent
git reset                        # Unstage everything

# Undo the last commit but keep the changes (safe)
git reset --soft HEAD~1          # Changes stay staged
git reset HEAD~1                 # Changes stay in your files, unstaged

# Undo a commit that has already been pushed (safe: makes a new commit that reverses it)
git revert <commit>
git revert HEAD                  # Reverse the last commit

# WARNING: the commands below DELETE uncommitted work. There is no undo.
git restore <file>               # Throw away your edits to one file since the last commit
git checkout -- <file>           # Older equivalent of the line above
git reset --hard HEAD~1          # Delete the last commit AND all uncommitted changes
git clean -fd                    # Delete every untracked file and folder
```

Before running anything marked WARNING, run `git status` and make sure you really want to lose what it lists. If in doubt, `git stash` first (see "Common scenarios"): it puts your changes somewhere you can get them back from.

---

## Comparing

```bash
git diff                         # Working directory vs staging area
git diff --staged                # Staging area vs last commit
git diff HEAD                    # Working directory vs last commit
git diff <branch1> <branch2>     # Between branches
git diff <commit1> <commit2>     # Between commits
```

---

## Never commit secrets

API keys, passwords and tokens must never be committed. Once a commit is pushed to GitHub it is public to everyone who can see the repository, and deleting it later does not remove it from the history. Bots scan GitHub for leaked keys within minutes.

Keep secrets in a file called `.env` (one `NAME=value` per line) and tell git to ignore it:

```bash
echo ".env" >> .gitignore        # Add .env to the list of files git must ignore
git add .gitignore
git commit -m "Ignore .env"
git status                       # .env should NOT appear anywhere in this output
```

Then read the key from the file in Python instead of typing it into a notebook (notebook 5 of Day 1 shows how). If you do commit a key by accident, treat it as compromised: go to the service's website and generate a new one, then ask a tutor about cleaning the history.

---

## Common scenarios

### Add a new file and push it

```bash
git status                       # Clean
# Create hello.py in VS Code and put some code in it
git status                       # hello.py is listed under "Untracked files"
git add hello.py
git commit -m "Add hello.py"
git push
```

### Forgot to pull before making changes

You have edited files, but someone else has pushed commits to GitHub since you last pulled, and `git pull` refuses to run over your uncommitted edits.

```bash
git stash              # Put your uncommitted changes aside (safe)
git pull               # Get the remote changes
git stash pop          # Reapply your changes on top
# Resolve any conflicts (see Troubleshooting)
git add .
git commit -m "Your message"
git push
```

### Fix a merge conflict after a pull

```bash
git pull
# CONFLICT appears
# Edit the conflicted files (see Troubleshooting for what to look for)
git add <resolved-files>
git commit -m "Resolve merge conflict"
git push
```

### Undo the last commit (not yet pushed)

```bash
git reset --soft HEAD~1
# Make corrections
git add .
git commit -m "Corrected commit"
```

---

## Common patterns

```bash
# Start a work session
git switch main
git pull
git switch -c my-feature

# During work
git status                       # Check often
git diff                         # Review changes
git add <files>
git commit -m "message"

# End a work session
git push -u origin my-feature    # First time; plain git push after that

# After the pull request is merged on GitHub
git switch main
git pull
git branch -d my-feature
git fetch --prune
```

---

## Pro tips

1. **Commit early, commit often.** Small, logical commits are better.
2. **Write good messages.** Future you will thank present you.
3. **Pull before you push.** Avoid conflicts.
4. **Use branches.** Keep `main` stable.
5. **Review before you commit.** Use `git status` and `git diff`.
6. **Read error messages.** Git is usually telling you exactly what to do next.

**Good commit messages:**

```bash
git commit -m "Add Lab 5 on lists and dictionaries"
git commit -m "Fix bug in portfolio calculation function"
git commit -m "Update README with installation instructions"
git commit -m "Complete exercises 1-4 in Lab 7"
```

**Bad commit messages:**

```bash
git commit -m "stuff"          # Too vague
git commit -m "asdfgh"         # Meaningless
git commit -m "changes"        # Not descriptive
```

---

## Troubleshooting

### Problem: merge conflicts

When git cannot automatically merge two sets of changes to the same lines, it stops and asks you to decide.

```bash
# You will see something like:
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

Open the file. Git has written both versions into it between conflict markers:

```
<<<<<<< HEAD
## Risk Analysis Tools
This repository contains risk analysis tools.
=======
## Portfolio Tools
This repository contains portfolio analysis tools.
>>>>>>> update-readme
```

- Everything between `<<<<<<< HEAD` and `=======` is the version on the branch you are on.
- Everything between `=======` and `>>>>>>> update-readme` is the version coming from the branch named after the arrows.

Edit the file so it contains what you actually want (one version, the other, or both), and delete the three marker lines. VS Code also shows "Accept Current Change / Accept Incoming Change / Accept Both Changes" buttons above each conflict that do this for you. Then:

```bash
git add README.md
git commit -m "Resolve merge conflict in README"
```

If you get lost, `git merge --abort` puts everything back as it was before the merge.

### Problem: `git push` was rejected

```
 ! [rejected]        main -> main (fetch first)
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. ... use 'git pull' before pushing again.
```

This means GitHub has commits that your Codespace does not (for example a pull request that was merged in the browser). Run `git pull`, resolve any conflicts, then `git push` again.

### Problem: need to undo a push

```bash
# Safe: make a new commit that reverses the bad one, then push that
git revert HEAD
git push
```

You may see `git push --force` suggested online for this. Do not use it on `main` or on any branch another person has pulled: it overwrites GitHub's history and deletes other people's commits. If you think you need it, ask a tutor first.

### Problem: "The current branch has no upstream branch"

You created a branch in the terminal and ran `git push`. Git does not know where to send it yet. Run the command it suggests:

```bash
git push -u origin <branch>
```

---

**Online resources:**

- Official git docs: https://git-scm.com/doc
- GitHub docs: https://docs.github.com
- GitHub Education git cheat sheet (PDF): https://education.github.com/git-cheat-sheet-education.pdf

**Print this and keep it at your desk!**
