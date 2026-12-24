# A visual explanation of git and GitHub

## What is git

Git is a version control system. It tracks changes to files over time, allowing you to:

- Save snapshots (commits) of your project at any point
- Compare commits to see what has changed
- Revert to previous versions if needed
- See who changed what and when
- Work on multiple features at the same time (branches)
- Collaborate with others without overwriting each other's work

GitHub is a website that stores a copy of your git repository online, so you can back it up, share it and work on it with other people. Git is the tool; GitHub is the place.

The screenshots below come from the Source Control panel in VS Code, running in a GitHub Codespace. You can open the same panel yourself by clicking the branch icon in the left-hand bar of VS Code. Every action shown here can also be done with the terminal commands in the [git cheat sheet](git_cheat_sheet.md).

### Commits are a series of snapshots

![Git commit history](assets/git_commit_history.png)

## Screenshots of an illustrative workflow

Our initial commit contained only a README file. In our second commit we add a line to the README.

![Second commit: change to README](assets/m2_change_to_readme.png)

In our third commit we add another line. You can see the changes tracked between commits: a red line is what was removed and a green line is what was added. `git diff` is the terminal command that brings this up. Or you can click on the commit in the graph and then on the particular file you want to inspect.

![Third commit: new comment in README](assets/m3_new_comment_in_readme.png)

So far these commits exist only in the Codespace. Now we use `git push` (VS Code calls the same thing "Sync Changes") to publish the latest commit to GitHub. After the push, the label `origin/main` sits on the same commit as `main`, which tells you GitHub and your Codespace agree.

![Git push or sync](assets/git_push_OR_sync.png)

Now we create a new branch and call it `feature`. A branch is a separate line of development: commits made on `feature` do not change `main` until we choose to merge them.

![Create feature branch](assets/create_feature_branch.png)

On this branch we create a new Python file (we commit this as our fifth commit so far, but this time to the new branch). Then we enhance the function and commit this change to the `feature` branch as well.

![Sixth commit: enhance function](assets/m6_enhance_function.png)

Before anyone else can see the branch, it has to be pushed to GitHub. VS Code calls this "Publish Branch". The cloud icon next to the branch name in the graph shows that the branch has been published. (The screenshot below was taken a little later in the same project, after one more commit, but it shows what a published branch looks like.)

![Published branch](assets/published_branch.png)

Now we create a pull request on GitHub in order to merge our new feature into the `main` branch. A pull request is a request to the owners of a repository to pull your branch into theirs; it is where a team reviews and discusses changes before they are merged.

![Pull request](assets/pull_request.png)

And then we merge it with a merge commit.

![Merge pull request](assets/merge_PR.png)

Now we switch back to the `main` branch. Here you can see the history of our `feature` branch, which is now merged.

![Checkout main](assets/checkout_main.png)

Let's make another README change directly on `main`.

![Parallel README change](assets/parallel_readme_change.png)

Now we create a new branch, `tester`, to create a Jupyter notebook that tests the new function.

![Tester changes](assets/tester_changes.png)

And yet another branch, `another-feature`, to add another function to our `.py` file.

![Another function](assets/another_function.png)

After we do a pull request for each of these branches and merge them in, you can see the parallel development displayed on the graph. Three people could have done this work at the same time without getting in each other's way.

![Parallel changes](assets/parallel_changes.png)

## Next

Read the [git cheat sheet](git_cheat_sheet.md) for the terminal commands behind each of these steps, then, for more practice after class, work through the [practice exercises](git_practice_exercises.md).
