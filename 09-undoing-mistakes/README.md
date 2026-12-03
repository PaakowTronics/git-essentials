# 09 — Undoing Everyday Mistakes

The first rule of undo is: stop.

Most Git mistakes are recoverable. The ones that hurt are usually made in a hurry, after the first mistake, by running a destructive command without checking which state the repository is in.

So before you type anything, answer three questions:

1. What exactly do I want to undo?
2. Has this commit been shared?
3. Do I need to keep any of the current content?

The answer decides the command. The command is not the starting point.

## The undo map

| What you want | Command | Keeps your changes? |
|---|---|---|
| discard an unstaged edit | `git restore <file>` | no |
| unstage a file | `git restore --staged <file>` | yes, in working tree |
| fix the last commit message or contents | `git commit --amend` | yes, replaces the commit |
| undo the last commit, keep changes staged | `git reset --soft HEAD~1` | yes, staged |
| undo the last commit, keep changes unstaged | `git reset --mixed HEAD~1` | yes, unstaged |
| undo the last commit and discard changes | `git reset --hard HEAD~1` | no |
| undo a published commit | `git revert <commit>` | yes, adds a new commit |
| remove untracked files | `git clean -n` then `git clean -f` | no |
| recover after a bad reset | `git reflog` | depends |

The rest of this lesson explains when each one is appropriate.

---

## Working tree: discard an edit

You changed a file and want the committed version back:

```bash
git restore menu.txt
```

That restores `menu.txt` from the staging area. If the file was not staged, this is the last committed version.

Before running it, check what you are about to lose:

```bash
git diff -- menu.txt
```

`git restore` does not ask for confirmation. It discards the working-tree edit.

If the file was staged, `git restore` restores the staged version into the working tree, which may not be what you expect. To discard both staged and unstaged changes:

```bash
git restore --source=HEAD --staged --worktree menu.txt
```

That is the full reset for one file.

The old form still works:

```bash
git checkout -- menu.txt
```

Same effect. Prefer `restore`; it says what it does.

---

## Staging area: unstage a file

You ran `git add` too early:

```bash
git restore --staged menu.txt
```

The file leaves the staging area. The edit stays in the working tree. `git status` should now show ` M menu.txt` instead of `M  menu.txt`.

`git restore --staged` does **not** discard your edit. That is the point.

If you want to unstage and discard in one step, use the `--source=HEAD --staged --worktree` form above. Be sure that is what you mean.

---

## Last commit: amend

You committed, then noticed a typo in the message or forgot a file. If the commit has **not** been pushed:

```bash
git add forgotten.txt
git commit --amend
```

This replaces the last commit. The old commit is no longer on the branch, and a new commit with a new ID takes its place.

To change only the message:

```bash
git commit --amend -m "Clearer message"
```

### Do not amend shared history

If someone else already has the commit, amending creates a divergence. They will have the old commit; you will have a new one. Fixing that requires a force-push and coordination.

A simple rule:

```text
amend before push: usually fine
amend after push: ask first
```

---

## Last commit: reset

`git reset` moves the current branch pointer. What happens to your changes depends on the mode.

Suppose the history is:

```text
A ─── B ─── C  main ▲ HEAD
```

You want to undo `C`.

### Soft: keep changes staged

```bash
git reset --soft HEAD~1
```

```text
A ─── B  main ▲ HEAD
```

`C` is gone from the branch. Its changes are in the staging area, ready to recommit differently.

Use this when the commit was the right content but the wrong shape: too many files, wrong message, should be split.

### Mixed: keep changes unstaged

```bash
git reset --mixed HEAD~1
```

or simply:

```bash
git reset HEAD~1
```

The commit is gone from the branch. The changes remain in the working tree, unstaged.

Use this when you want to re-select what goes into the next commit.

### Hard: discard everything

```bash
git reset --hard HEAD~1
```

The commit is gone from the branch, the staging area, and the working tree. The files match `B`.

This is the command that eats work. It does **not** remove untracked files; `git clean` does that. But it does discard tracked changes, staged or not.

Before a hard reset:

```bash
git status
git log --oneline -3
git diff --stat
```

If you already ran it, do not run anything else. Go to Lesson 15 and use the reflog.

### Reset is a pointer move

A commit is not deleted the moment the branch stops pointing at it. It becomes unreachable. The reflog usually keeps it recoverable for a while.

That is why `reset --hard` is sometimes recoverable. It is also why "gone from `git log`" does not mean "gone forever".

---

## Published commit: revert

Once a commit is on a shared branch, do not rewrite it. Add a new commit that reverses it:

```bash
git revert <commit>
```

Git opens an editor with a message such as:

```text
Revert "Raise coffee price to 3.50"

This reverts commit 4f2c1a9...
```

Save and close. The result is a new commit that undoes the changes of the target commit. The original commit stays in history.

This is the safe way to undo something people already have.

### Reverting a merge

A merge commit has two parents. Git needs to know which side is the mainline:

```bash
git revert -m 1 <merge-commit>
```

`-m 1` means "treat the first parent as the mainline". Reverting merges is subtle; if the branch is later merged again, the reverted changes may not come back automatically. Treat it as an advanced operation and test carefully.

### Reverting several commits

You can revert a range:

```bash
git revert --no-commit HEAD~3..HEAD
git commit -m "Revert the last three changes"
```

`--no-commit` applies the reversions without creating one commit per revert. Inspect the result before committing.

---

## Deleted a file by accident

If the deletion is not staged:

```bash
git restore missing.txt
```

If the deletion is staged:

```bash
git restore --staged missing.txt
git restore missing.txt
```

Or restore from a specific commit:

```bash
git restore --source=HEAD~2 -- missing.txt
```

Check with:

```bash
git status
ls missing.txt
```

If the file was never committed and you deleted it, Git cannot restore it. That is why untracked work deserves a backup or a commit.

---

## Untracked files: clean

`git clean` removes files Git is not tracking.

Always dry-run first:

```bash
git clean -n
```

```text
Would remove debug.log
Would remove scratch/
```

Then, if the list is correct:

```bash
git clean -f
```

Common variants:

| Command | Removes |
|---|---|
| `git clean -n` | nothing; shows what would go |
| `git clean -f` | untracked files |
| `git clean -fd` | untracked files and directories |
| `git clean -fx` | untracked and ignored files |
| `git clean -fX` | only ignored files |

`git clean -fdx` is the "make it look like a fresh clone" command. It is also the one that deletes the local `.env` you forgot about. Read the dry run.

`git clean` does not touch tracked files. For those, use `restore` or `reset`.

---

## Where people get stuck

**"I ran `reset --hard` and lost my work."**
Stop. Do not run `git gc` or more resets. Use `git reflog` (Lesson 15). The commit is often still there.

**"I amended a pushed commit."**
Your local history now differs from the remote. You will need a force-push, and anyone who pulled the old commit needs to recover. Coordinate before doing it.

**"I reverted the wrong commit."**
A revert is itself a commit. You can revert the revert, or revert a different commit. Inspect `git log` first.

**"`git restore` did nothing."**
The file may be staged; `git restore` restores from the index, which may already match. Use `git diff --staged` and the `--source=HEAD --staged --worktree` form.

**"`git clean -f` deleted more than I expected."**
It removed every untracked file in the current directory tree. Use `-n` first, and run it from the directory you mean.

**"I want to undo a merge."**
If the merge is still in progress, `git merge --abort`. If it is committed and pushed, `git revert -m 1 <merge>`. If it is local and not shared, a reset may be appropriate. Choose based on whether it is published.

---

## Commands worth remembering

| Command | Use it for |
|---|---|
| `git restore <file>` | discard unstaged working-tree changes |
| `git restore --staged <file>` | unstage without changing the file |
| `git restore --source=HEAD --staged --worktree <file>` | reset one file to HEAD |
| `git restore --source=<commit> -- <file>` | restore a file from an older commit |
| `git commit --amend` | replace the last commit |
| `git reset --soft HEAD~1` | undo a commit, keep changes staged |
| `git reset --mixed HEAD~1` | undo a commit, keep changes unstaged |
| `git reset --hard HEAD~1` | undo a commit and discard changes |
| `git revert <commit>` | safely undo a published commit |
| `git revert -m 1 <merge>` | revert a merge relative to the first parent |
| `git revert --no-commit A..B` | batch reversions for one commit |
| `git clean -n` | preview untracked deletions |
| `git clean -fd` | remove untracked files and directories |
| `git reflog` | find a commit after a bad reset |

---

## Check yourself

- [ ] I can choose the right undo command for a working edit, a staged change, a commit, and a published commit.
- [ ] I can unstage without discarding.
- [ ] I can amend a local commit and explain why not to amend a shared one.
- [ ] I can explain soft, mixed, and hard reset.
- [ ] I can revert a published commit without rewriting history.
- [ ] I can restore a deleted file from HEAD or an older commit.
- [ ] I dry-run `git clean` before deleting anything.
- [ ] I know where to go after a bad reset.

---

## Next

Lesson 15 is the rescue lesson: reflog, detached HEAD, dangling commits, and how to recover work that looks gone.
