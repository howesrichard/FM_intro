# Git and GitHub practice exercises

## Overview

These hands-on exercises are for after class on Day 1. They practise the essential git and GitHub commands on the real GitHub: the first four cover the same ground as the pre-work app, and the fifth, with a partner, repeats the pull request and review from the team exercise. Complete them in order, as later exercises build on earlier ones. Keep the [git cheat sheet](git_cheat_sheet.md) open in another tab.

**Time required:** 2 to 3 hours (Exercise 5 needs a partner)
**Prerequisites:** a GitHub account, and the ability to open a GitHub Codespace (no local installation is needed)

Every command below is typed in the terminal of your Codespace (Terminal > New Terminal in VS Code). Where the exercise shows expected output, your dates, names and commit IDs (the strings of letters and digits such as `a4b7bb4`) will differ; the shape of the output should match.

Answers to the "Questions to answer" are at the [end of this file](#answers).

---

## Exercise 1: Creating your first repository

### Objective

Create a git repository using the browser, edit a file in a Codespace, and make your first commit.

### Tasks

1. Create a new repository for your practice work. In the browser: GitHub > the `+` menu at the top right > New repository. Settings:
   - Repository name: `{yourname}_finma_git_practice` (for example `jane_finma_git_practice`)
   - Visibility: Private
   - Tick "Add a README file"
   - Click "Create repository"

2. Create a Codespace on it: on the repository page click the green "Code" button > "Codespaces" tab > "Create codespace on main". This takes a few minutes the first time. When VS Code opens in the browser, open a terminal (Terminal > New Terminal).

3. Check the status:

```bash
git status
```

Expected output:

```
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

"Working tree clean" means every file matches the last commit. Nothing has changed yet.

4. Open `README.md` in VS Code (click it in the Explorer on the left) and add some lines below the existing title, for example:

```markdown
## This is a practice repo made by {your name} to practise using git.

About me: my favourite place to travel is {location}.
```

Save the file (Ctrl+S, or Cmd+S on a Mac).

5. Check the status again:

```bash
git status
```

Expected output:

```
On branch main
Your branch is up to date with 'origin/main'.

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   README.md

no changes added to commit (use "git add" and/or "git commit -a")
```

`README.md` is listed in red as **modified**: git already knows this file (it was in the first commit) and can see you have changed it. If you had created a brand-new file instead, it would be listed as **untracked**: a file git has never been told about. You will see an untracked file in Exercise 2. Either way, the change is not part of the repository's history until you stage it and commit it.

6. Add the README to the staging area:

```bash
git add README.md
```

7. Check the status once more:

```bash
git status
```

Expected output:

```
On branch main
Your branch is up to date with 'origin/main'.

Changes to be committed:
  (use "git restore --staged <file>..." to unstage)
	modified:   README.md
```

`README.md` has moved from red to green and from "Changes not staged" to "Changes to be committed". The staging area is the list of files that will go into your next commit. It lets you commit some changes and leave others for later.

8. Commit the file:

```bash
git commit -m "Add details to README"
```

Expected output (your commit ID and line count will differ):

```
[main 8293332] Add details to README
 1 file changed, 3 insertions(+)
```

The message after `-m` describes what you changed. Make it clear, not keyboard spam: its purpose is to let teammates (and future you) understand the change without reading the code.

If git asks "Please tell me who you are", run the two commands it shows with your name and the email address on your GitHub account, then repeat the commit.

9. Push the commit to GitHub:

```bash
git push
```

Expected output ends with a line like:

```
   42a2464..8293332  main -> main
```

The updated `README.md` is now in your repository on GitHub, on the `main` branch. Refresh the repository page in the browser to see it.

10. View the commit history:

```bash
git log
```

You should see two commits: yours at the top and GitHub's "Initial commit" below it. Press `q` to leave the log view if it fills the screen.

### Questions to answer

1. In step 5, why was `README.md` listed as "modified" and not as "untracked"?
2. What is the staging area for? Why does git not commit everything that changed?
3. What information is shown for each commit in the `git log` output?

---

## Exercise 2: Working with branches

### Objective

Create a branch in the terminal, commit to it, and publish it to GitHub.

### Tasks

1. Make sure you are on `main` with nothing uncommitted:

```bash
git status
```

The first line should say `On branch main` and the last `nothing to commit, working tree clean`.

2. Create a new branch and switch to it in one command:

```bash
git switch -c add-test-file
```

Expected output:

```
Switched to a new branch 'add-test-file'
```

(`git checkout -b add-test-file` is the older command that does the same thing. You will see it in a lot of online material.)

3. Verify you are on the new branch:

```bash
git branch
```

Expected output: the asterisk marks the branch you are on.

```
* add-test-file
  main
```

4. Create a new file on this branch. In VS Code: right-click in the Explorer > New File, name it `test.py`, and put this in it:

```python
print("Hello from test.py")
```

Save it. Then:

```bash
git status
```

Expected output:

```
On branch add-test-file
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	test.py

nothing added to commit but untracked files present (use "git add" to track)
```

This is the **untracked** state mentioned in Exercise 1: a file that exists in your folder but that git has never been asked to track.

5. Add and commit it:

```bash
git add test.py
git commit -m "Add test.py"
```

6. Push the new branch to GitHub. Because this branch was created in your Codespace, GitHub has never heard of it, so a plain `git push` stops with:

```
fatal: The current branch add-test-file has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin add-test-file
```

Do what it says (`-u` is short for `--set-upstream`):

```bash
git push -u origin add-test-file
```

Expected output ends with:

```
 * [new branch]      add-test-file -> add-test-file
branch 'add-test-file' set up to track 'origin/add-test-file'.
```

From now on, plain `git push` works on this branch.

7. List every branch, including the ones on GitHub:

```bash
git branch -a
```

Expected output:

```
* add-test-file
  main
  remotes/origin/add-test-file
  remotes/origin/main
```

The `remotes/origin/...` lines are GitHub's copies as your Codespace last saw them.

8. Verify in the browser that `test.py` is **not** on `main`: open your repository page (it shows `main` by default) and check the file list. Then use the branch dropdown at the top left of the file list to switch to `add-test-file`, and `test.py` appears.

**Aside: what if the branch was created in the browser instead?** You can also create a branch on GitHub (branch dropdown > type a name > "Create branch"). Your Codespace will not know about it until you tell git to look:

```bash
git fetch                 # Download the list of branches from GitHub
git branch -a             # Now shows remotes/origin/<name>
git switch <name>         # Creates a local copy that tracks the GitHub branch
```

If you skip the `git fetch` and `git switch`, you stay on `main`, and `git add`, `git commit` and `git push` will all quietly succeed on `main`, which is not what you wanted. Always check `git branch` before you start work.

### Questions to answer

1. Why use branches instead of working directly on `main`?
2. What happens to your files when you switch branches? (Try it: `git switch main`, look at the Explorer, then `git switch add-test-file`.)
3. How can you see all branches, including remote ones?

---

## Exercise 3: Pull requests and merging

### Objective

Change your branch, open a pull request on GitHub, merge it, and bring the result back to your Codespace.

### Tasks

1. Make sure you are on the branch from Exercise 2:

```bash
git switch add-test-file
git status
```

The first line of the status should be `On branch add-test-file`.

2. Add a second line to `test.py` so that it reads:

```python
print("Hello from test.py")
print("This line was added on the add-test-file branch")
```

Save the file.

3. Add and commit:

```bash
git add test.py
git commit -m "Add a second line to test.py"
```

4. Push to GitHub (tracking is already set up from Exercise 2, so plain `git push` works):

```bash
git push
```

5. Create a pull request from your branch to `main`. On GitHub:

   - Open your repository page. You will see a yellow banner: "add-test-file had recent pushes" with a "Compare & pull request" button. Click it. (If the banner is gone, click the "Pull requests" tab > "New pull request", set base to `main` and compare to `add-test-file`.)
   - Title: `Add test.py with a greeting`
   - Description: `Adds a small test script. Practice pull request for Exercise 3.`
   - Click "Create pull request".

6. Review your own pull request:

   - Click the "Files changed" tab.
   - Read the diff. Green lines are additions; red lines would be deletions.
   - Hover over a line and click the blue `+` to add a comment on that line, for example "This is the line I added in step 2". Click "Start a review".
   - Click "Finish your review" (top right) > choose **Comment** > "Submit review".

   You will notice that the "Approve" option is greyed out. GitHub does not let the author of a pull request approve their own work; a review has to come from someone else. In Exercise 5 you will approve a classmate's pull request for real.

7. Merge the pull request:

   - Click the "Conversation" tab.
   - Click "Merge pull request", then "Confirm merge".
   - Click "Delete branch". This deletes the branch on GitHub only; your Codespace still has its own copy.

8. Bring the merge back to your Codespace. GitHub's `main` now has your change, but your Codespace's `main` does not know yet:

```bash
git switch main
git pull
```

Expected output of `git pull` ends with something like:

```
Updating 8293332..a4b7bb4
Fast-forward
 test.py | 2 ++
 1 file changed, 2 insertions(+)
 create mode 100644 test.py
```

"Fast-forward" means `main` simply moved forward to the tip of your branch; there was nothing to combine because `main` had not changed in the meantime. `test.py` now appears in your Explorer.

9. Delete your local copy of the branch (it is merged, so nothing is lost):

```bash
git branch -d add-test-file
```

Expected output:

```
Deleted branch add-test-file (was a4b7bb4).
```

**If you see a warning here**, it is because you ran this step before `git pull`:

```
warning: deleting branch 'add-test-file' that has been merged to
         'refs/remotes/origin/add-test-file', but not yet merged to HEAD
```

It means "GitHub has merged this branch, but your local `main` is still behind and has not got the merge yet". The branch is deleted anyway and your work is safe on GitHub; just run `git pull` on `main` to catch up. If you tried to delete the branch while you were still on it, git refuses with `cannot delete branch ... used by worktree`: switch to `main` first.

10. Tidy up the list of remote branches. Your Codespace still remembers `remotes/origin/add-test-file` even though you deleted it on GitHub:

```bash
git fetch --prune
git branch -a
```

Expected output:

```
* main
  remotes/origin/HEAD -> origin/main
  remotes/origin/main
```

### Questions to answer

1. What does "fast-forward" mean in the output of step 8?
2. Why did `test.py` only appear in your Codespace's Explorer after step 8, even though the pull request was merged in step 7?
3. Why delete branches after merging?

---

## Exercise 4: Handling merge conflicts

### Objective

Create a merge conflict on purpose and resolve it.

A conflict happens when two branches change the same lines of the same file, and git cannot tell which version you want. You will make one branch and `main` disagree about `README.md`.

### Tasks

1. Start from an up-to-date `main`:

```bash
git switch main
git pull
git status
```

The last line should be `nothing to commit, working tree clean`.

2. Create a new branch:

```bash
git switch -c update-readme
```

3. Replace the **entire** contents of `README.md` with:

```markdown
## Portfolio Tools
This repository contains portfolio analysis tools.
```

Save the file.

4. Commit:

```bash
git add README.md
git commit -m "Add portfolio tools section to README"
```

5. Switch back to `main`:

```bash
git switch main
```

Look at `README.md` in VS Code: it has gone back to the old contents. Your "Portfolio Tools" version is safe on the `update-readme` branch.

6. Now, on `main`, replace the entire contents of `README.md` with something different:

```markdown
## Risk Analysis Tools
This repository contains risk analysis tools.
```

Save the file.

7. Commit:

```bash
git add README.md
git commit -m "Add risk analysis section to README"
```

8. Try to merge the branch into `main`:

```bash
git merge update-readme
```

Expected output:

```
Auto-merging README.md
CONFLICT (content): Merge conflict in README.md
Automatic merge failed; fix conflicts and then commit the result.
```

9. Look at the state git is in:

```bash
git status
```

Expected output (shortened):

```
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   README.md
```

10. View the conflicted file in the terminal:

```bash
cat README.md
```

You will see conflict markers:

```
<<<<<<< HEAD
## Risk Analysis Tools
This repository contains risk analysis tools.
=======
## Portfolio Tools
This repository contains portfolio analysis tools.
>>>>>>> update-readme
```

- Between `<<<<<<< HEAD` and `=======` is the version on the branch you are on (`main`).
- Between `=======` and `>>>>>>> update-readme` is the version coming in from `update-readme`.

11. Open `README.md` in VS Code and edit it to resolve the conflict. Keep both sections and delete the three marker lines, so the file reads:

```markdown
## Portfolio Tools
This repository contains portfolio analysis tools.

## Risk Analysis Tools
This repository contains risk analysis tools.
```

VS Code shows "Accept Current Change | Accept Incoming Change | Accept Both Changes" above the conflict; "Accept Both Changes" does most of this for you, but check the result and add the blank line. Save the file.

12. Mark the file as resolved and complete the merge with a commit:

```bash
git add README.md
git commit -m "Merge update-readme: combine tool descriptions"
```

Run `git status` again: `nothing to commit, working tree clean`. The conflict is over.

13. Push to GitHub:

```bash
git push
```

**If the push is rejected** with a message like this:

```
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/...'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. ... use 'git pull' before pushing again.
```

it is called a **non-fast-forward** rejection. It means GitHub's `main` has commits that your Codespace's `main` does not (most often a pull request that was merged in the browser and never pulled). Git refuses to overwrite them. The fix is the one the hint gives: `git pull`, which merges GitHub's commits into yours, then `git push` again. If `git pull` replies `Need to specify how to reconcile divergent branches`, run `git pull --no-rebase` instead. If you did step 1 of this exercise, you will not see the rejection.

14. Clean up:

```bash
git branch -d update-readme
git log --oneline --graph
```

The graph shows the two branches coming together at your merge commit. Press `q` to exit if needed.

### Questions to answer

1. What causes merge conflicts?
2. How do you know when a conflict is resolved?
3. Can conflicts be avoided?
4. What does a "non-fast-forward" rejection mean, and what fixes it?

---

## Exercise 5: Collaborating with a partner

### Objective

Work on someone else's repository: clone it, contribute on a branch, open a pull request, and have it reviewed and approved by the owner. This is how the equity research team exercise will work.

Find a partner. One of you is **Partner A (the owner)** and the other is **Partner B (the contributor)**. When you have finished, swap roles and do it again, so you both see both sides.

### Tasks

**Partner A: invite your partner**

1. On GitHub, open your `{yourname}_finma_git_practice` repository > Settings > Collaborators (under "Access") > "Add people". Type Partner B's GitHub username and send the invitation. Copy the repository URL (green "Code" button > HTTPS tab) and give it to Partner B.

**Partner B: accept and clone**

2. Accept the invitation (GitHub emails you a link; it is also under your notifications). You now have permission to push to A's repository.

3. In the terminal of **your own** Codespace (the one on your own practice repository is fine), go up one folder so that the clone does not land inside your own repository, then clone A's repository:

```bash
cd ..
git clone https://github.com/{partnerA}/{partnerA}_finma_git_practice.git
cd {partnerA}_finma_git_practice
git remote -v
```

`git clone` copies the whole repository, with its history, into a new folder named after it. `git remote -v` shows where it came from; the remote is called `origin` and points at A's repository on GitHub. (If git asks you to sign in, follow the prompt; Codespaces usually handle this for you.)

4. Create a branch for your contribution (replace `{yourname}` with your own name so the branch name is unique):

```bash
git switch -c add-{yourname}-note
```

5. Create a new file `contributors.md` (or add a line to it if it already exists from an earlier pair) containing:

```markdown
# Contributors

- {Partner B's name}: cloned this repository and opened a pull request in Exercise 5.
```

Save it, then:

```bash
git add contributors.md
git commit -m "Add {yourname} to contributors"
git push -u origin add-{yourname}-note
```

6. Open a pull request. Go to A's repository on GitHub (not your own), click "Compare & pull request" in the banner, check the base is `main` and the compare branch is yours, give it the title `Add {yourname} to contributors`, and click "Create pull request". On the right-hand side, under "Reviewers", click the cog and choose Partner A.

**Partner A: review, approve and merge**

7. Open the pull request (the "Pull requests" tab of your repository, or the email). Go to "Files changed", read the diff, and leave a comment on the new line. Click "Finish your review" > **Approve** > "Submit review". This time the Approve option is available, because you are not the author.

8. Go back to the "Conversation" tab, click "Merge pull request" > "Confirm merge" > "Delete branch".

9. Bring the change into your own Codespace:

```bash
git switch main
git pull
cat contributors.md
```

**Partner B: update your clone**

10. Your clone of A's repository is now behind. Switch to `main`, pull, and tidy up:

```bash
git switch main
git pull
git branch -d add-{yourname}-note
git fetch --prune
git log --oneline -n 3
```

The log shows A's merge commit at the top, with your commit below it.

**Both: swap roles** and repeat from step 1 with Partner B's repository.

### Questions to answer

1. What is the difference between cloning a repository and creating a Codespace on it?
2. In step 7, why could Partner A approve the pull request when you could not approve your own in Exercise 3?
3. After the pull request was merged, why did Partner B need to run `git pull` even though the merge happened to B's own branch?
4. What is the difference between adding someone as a collaborator and having them fork your repository?

---

## Additional practice

### Daily practice routine

1. Pull before starting work
2. Create a branch for each change
3. Commit with clear messages
4. Push regularly
5. Review your `git log`

### Common mistakes to avoid

1. Working directly on `main` in a team repository
2. Making huge commits with unrelated changes
3. Writing vague commit messages
4. Forgetting to pull before you push
5. Committing sensitive data such as API keys (see "Never commit secrets" in the cheat sheet)

### Good habits to develop

1. Commit often, in logical units of work
2. Write descriptive commit messages
3. Pull before starting work
4. Use branches for features
5. Review changes with `git status` and `git diff` before committing

---

## Next steps

1. **Use git for all your coursework** from here on: commit at the end of every notebook.
2. **Finish the after-class part of the team exercise** in [exercise_equity_research_with_git/](exercise_equity_research_with_git/), which uses everything above in a team of three.
3. **Explore GitHub features** such as Issues and Projects for organising team work.
4. **Later, learn advanced features** such as rebase, cherry-pick and bisect. You do not need them for this course.

**Remember:** the best way to learn git is to use it every day.

---

## Answers

### Exercise 1

1. **Modified, not untracked.** `README.md` was already in the repository (GitHub created it with the first commit), so git was tracking it and could see that its contents had changed. "Untracked" is for a file git has never been told about, such as `test.py` when you first created it in Exercise 2.
2. **The staging area** is the list of changes that will go into the next commit. It lets you choose: you might have edited three files but want to commit two of them now and the third separately with its own message. Git does not commit everything automatically because a commit should be one logical change, described by one message.
3. **`git log` shows, for each commit:** its ID (a 40-character hash, the first 7 characters of which are usually enough to refer to it), the author's name and email, the date and time, and the commit message. The most recent commit is at the top.

### Exercise 2

1. **Branches keep `main` working.** You can experiment, break things and commit half-finished work on a branch without affecting the version everyone else relies on. In a team, each person works on their own branch and the changes are combined through pull requests, where they can be reviewed first.
2. **Switching branches changes the files in your folder** to match the last commit on that branch. On `main`, `test.py` disappears from the Explorer; switch back to `add-test-file` and it returns. Nothing is lost: each branch's files are stored in the repository's history. (Git will refuse to switch if you have uncommitted changes that would be overwritten; commit or stash them first.)
3. **`git branch -a`** lists local branches and the `remotes/origin/...` branches your Codespace knows about on GitHub. Run `git fetch` first if a branch was created on GitHub recently.

### Exercise 3

1. **Fast-forward** means `main` had no new commits of its own since the branch was created, so git could simply move the `main` label forward to the tip of the branch. No merge commit was needed. (Compare Exercise 4, where both sides had new commits.)
2. **GitHub and your Codespace are two separate copies.** Merging on GitHub changed GitHub's `main`. Your Codespace's `main` did not change until you asked for the new commits with `git pull`.
3. **Deleting merged branches** keeps the branch list short so you can see what is still in progress. The commits are not lost: they are part of `main`'s history now.

### Exercise 4

1. **A conflict is caused by two branches changing the same lines of the same file** (or one deleting a file the other edited). Git can merge changes to different lines or different files on its own; it only stops when the two versions overlap and it cannot know which you want.
2. **A conflict is resolved when** the file contains the content you want with no `<<<<<<<`, `=======` or `>>>>>>>` lines left, you have run `git add` on it, and `git commit` has completed. `git status` then says `nothing to commit, working tree clean`.
3. **Conflicts can be reduced but not eliminated.** Pull before you start work, keep branches short-lived, commit and merge often, and agree with teammates who is editing which file. When they do happen they are normal, and fixing them is a routine skill.
4. **A non-fast-forward rejection** means GitHub's branch has commits that your local branch does not, so pushing would overwrite them and git refuses. `git pull` (or `git pull --no-rebase` if asked) merges GitHub's commits into yours, after which `git push` succeeds.

### Exercise 5

1. **Cloning** copies the repository onto whichever machine you run the command on, inside whatever folder you are in. **Creating a Codespace** on a repository does a clone for you, into a fresh cloud machine, and opens VS Code on it. Under the hood they are the same thing; a Codespace is just a clone with a computer attached.
2. **GitHub's rule is that you cannot approve your own pull request**, because a review is meant to be a second pair of eyes. Partner A was not the author of B's pull request, so A could approve it.
3. **Merging happens on GitHub, not in B's Codespace.** B's local `main` is a separate copy that only changes when B runs `git pull`. This is the same lesson as Exercise 3, question 2, seen from the other side.
4. **A collaborator** is given permission to push branches directly to your repository, which suits a small team working closely together. **A fork** is a separate copy of the repository under the other person's own account; they push to their fork and open a pull request from it, and you never have to give them write access. Forks are how contributions to open-source projects work. Both end in a pull request.
