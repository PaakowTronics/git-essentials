# 17 — Push & Remotes

Push is the first command in this course that can affect someone else.

Everything before this stayed on your computer. A push publishes commits to another repository. If you send the wrong thing, or rewrite a branch other people are using, the consequences leave your machine.

That is not a reason to be afraid of it. It is a reason to understand what it sends.

## A remote is another repository

A remote is a named URL pointing at another Git repository. It is not a backup service, and it is not a folder that mirrors your working tree.

```bash
git remote -v
```

```text
origin  git@github.com:OWNER/REPOSITORY.git (fetch)
origin  git@github.com:OWNER/REPOSITORY.git (push)
```

`origin` is a conventional name. It is not magic. You can have several remotes:

```text
origin
upstream
company
backup
```

Change an existing URL without recreating the remote:

```bash
git remote set-url origin git@github.com:OWNER/REPOSITORY.git
git remote -v
```

Do not change a URL just because a push failed. First determine whether the remote is wrong or the authentication is.

For this lesson you do not need GitHub. You can practise push against a local bare repository, which behaves like a server for the parts that matter here.

---

## Set up a practice remote

A bare repository has no working tree. It stores history and branches, which is exactly what a remote needs.

```bash
mkdir push-lab
cd push-lab
git init --bare cafe-remote.git
```

Now create a local repository and connect it:

```bash
mkdir cafe-local
cd cafe-local
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add README.md menu.txt
git commit -m "Add cafe files"

git remote add origin ../cafe-remote.git
git remote -v
```

The remote path is relative to the current directory. On a real project it would be an HTTPS or SSH URL from GitHub.

Push:

```bash
git push -u origin main
```

```text
Enumerating objects: 5, done.
...
To ../cafe-remote.git
 * [new branch]      main -> main
branch 'main' set up to track 'origin/main'.
```

The exact object count does not matter. The last two lines do.

---

## What `-u` actually did

`-u` is short for `--set-upstream`. It told Git:

> Remember that local `main` tracks `origin/main`.

That link is why you can later type:

```bash
git push
```

without naming the remote or branch.

Check it:

```bash
git branch -vv
```

```text
* main 3f2a1c9 [origin/main] Add cafe files
```

The bracketed part is the upstream. It also tells you whether you are ahead or behind.

Make a commit and look at `git status`:

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price"
git status
```

```text
On branch main
Your branch is ahead of 'origin/main' by 1 commit.
  (use "git push" to publish your local commits)
```

Now push:

```bash
git push
```

The remote branch moves forward. Your local `origin/main` reference updates too, so the "ahead" message disappears.

---

## Push sends commits, not files

A push sends the commits that the remote does not have yet. It does not send:

- uncommitted changes;
- untracked files;
- ignored files;
- your working tree as a folder.

If you edit a file and do not commit it, push has nothing new to send. If you stage a file and do not commit it, same result.

This is why the earlier lessons matter. Push is the last step of a chain:

```text
edit → stage → commit → push
```

Skipping the commit means skipping the content.

---

## Pushing a branch

Your local branch does not automatically exist on the remote.

```bash
git switch -c feature/tea
printf 'Green tea 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add green tea"

git push -u origin feature/tea
```

The remote now has a `feature/tea` branch. Other people can fetch it. It does not become part of `main` until someone merges it.

Check:

```bash
git branch -vv
git log --oneline --graph --decorate --all
```

You should see `origin/feature/tea` as a remote-tracking branch. That reference is your local memory of where the remote branch was the last time you fetched or pushed. It is not the remote itself.

---

## When the push is rejected

This is the message beginners fear:

```text
! [rejected]        main -> main (fetch first)
error: failed to push some refs to '../cafe-remote.git'
hint: Updates were rejected because the remote contains work that you do
hint: not have locally.
```

It usually means someone else pushed to the same branch after your last fetch. Your history and the remote history have diverged. Git will not overwrite their work silently.

The wrong response is:

```bash
git push --force
```

The right response is investigation:

```bash
git fetch
git status
git log --oneline HEAD..origin/main
git diff --stat HEAD...origin/main
```

Then integrate deliberately:

```bash
git merge origin/main
```

or, if the team uses rebase:

```bash
git rebase origin/main
```

After that, push normally. Lesson 18 goes deeper into fetch and pull. For now, remember the sequence:

```text
rejected → fetch → inspect → integrate → test → push
```

---

## Force, and the lease that saves you

Sometimes rewriting a branch is legitimate. For example, you rebased your own feature branch and the remote still has the old commits. A normal push is rejected because the histories no longer match.

`git push --force` says: "replace the remote branch with mine, no questions."

That is dangerous because it can erase commits someone else pushed after you last looked.

`git push --force-with-lease` is safer. It says: "replace the remote branch only if it is still where I last saw it."

```bash
git push --force-with-lease
```

If someone pushed in the meantime, the lease fails and Git refuses. You then fetch and decide what to do.

Use force-with-lease only on a branch you own, and only when the team expects rewritten history. Never force-push `main` in a shared repository as a shortcut for a rejected push.

A useful check before any force:

```bash
git fetch
git log --oneline HEAD..origin/main
```

If that shows commits you do not have, stop. You are about to overwrite someone's work.

---

## Deleting a remote branch

When a feature is merged and no longer needed:

```bash
git push origin --delete feature/tea
```

This deletes the branch name on the remote. It does not delete the commits if they are reachable from another branch, such as `main`.

Local cleanup is separate:

```bash
git branch -d feature/tea
```

If `-d` refuses, the local branch has unmerged work. Check `git log main..feature/tea` before forcing anything.

---

## A safe push routine

Before pushing:

```bash
git status --short
git log --oneline origin/main..HEAD
```

If the working tree is dirty, commit or stash. If the log shows commits you did not expect, investigate.

Then:

```bash
git push
```

After pushing, verify:

```bash
git status
git branch -vv
```

A clean status with no "ahead" message is your evidence that the remote has your commits.

---

## Where people get stuck

**"I pushed but my file is not on GitHub."**
The file was probably not committed, or it is ignored. Check `git status` and `git log --oneline -1`.

**"I pushed and now someone else's commit is gone."**
If you used `--force`, you may have overwritten their branch. Stop. Fetch, inspect, and coordinate. Recovery may involve their local copy or the reflog on the remote.

**"Push says 'no upstream branch'."**
The local branch has no tracking link. Use `git push -u origin <branch>` once.

**"I pushed a branch but `git branch` does not show it on the other computer."**
They need to fetch. Push updates the remote; it does not update someone else's working copy.

**"I pushed a secret."**
Treat it as exposed. Rotate the credential, remove it from future commits, and follow the repository's incident process. Deleting the file in a new commit does not erase the old one.

**"The push was rejected, so I forced it."**
That is how shared work gets lost. Fetch and inspect first. Force-with-lease exists for the narrow cases where rewriting is intentional.

---

## Commands worth remembering

| Command | Use it for |
|---|---|
| `git remote -v` | list remotes and URLs |
| `git remote add origin <url>` | connect a remote |
| `git remote set-url origin <url>` | change an existing remote URL |
| `git push -u origin <branch>` | first push and set upstream |
| `git push` | push the current branch to its upstream |
| `git push origin <branch>` | push without changing upstream |
| `git push --dry-run` | see what would be sent |
| `git fetch` | update remote-tracking refs without merging |
| `git status` | see ahead/behind information |
| `git branch -vv` | see upstream tracking |
| `git push --force-with-lease` | replace a branch only if it has not moved |
| `git push origin --delete <branch>` | delete a remote branch |
| `git log --oneline origin/main..HEAD` | commits not yet pushed |

---

## Check yourself

- [ ] I can explain the difference between a local branch and a remote-tracking branch.
- [ ] I can add a remote and push a branch.
- [ ] I can explain what `-u` sets.
- [ ] I can read ahead/behind information in `git status`.
- [ ] I can respond to a rejected push without forcing.
- [ ] I can explain when `--force-with-lease` is appropriate and when it is not.
- [ ] I can delete a remote branch without deleting merged history.
- [ ] I can verify a push with `git status` and `git branch -vv`.

---

## Next

Lesson 18 starts from the other side: cloning a repository you did not create, and orienting yourself before changing anything.
