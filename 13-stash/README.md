# 13 — Stash: Putting Work Aside Temporarily

You are halfway through a change when something urgent arrives. You cannot commit the half-finished work as if it were complete, and you cannot switch branches with a dirty working tree.

Stash is the shelf you put the work on while you deal with the interruption.

It is useful, temporary, and easy to forget. Treat it like a note on your desk, not a filing cabinet.

## What stash does

`git stash` takes your uncommitted changes, saves them in a special local stack, and restores the working tree to the last commit.

```text
working tree with edits
        │
    git stash
        ▼
working tree clean
stash stack: one entry
```

Later:

```bash
git stash pop
```

puts the changes back.

A stash is not a commit on a branch. It is a local convenience. It is not pushed, not shared, and not part of the project's history.

## The basic loop

Create a small repository:

```bash
mkdir stash-lab
cd stash-lab
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Add menu"
```

Change the menu:

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git status --short
```

Now stash it:

```bash
git stash push -m "coffee price experiment"
git status --short
cat menu.txt
```

The working tree is clean, and the file is back to `2.50`.

The change is on the stash stack:

```bash
git stash list
```

```text
stash@{0}: On main: coffee price experiment
```

Bring it back:

```bash
git stash pop
git status --short
cat menu.txt
```

The change returns, and the stash entry is removed.

## `push`, `list`, `show`

The modern form is:

```bash
git stash push -m "short description"
```

`git stash` without `push` still works and is common in older material.

List the stack:

```bash
git stash list
```

Inspect one entry:

```bash
git stash show stash@{0}
git stash show -p stash@{0}
```

`show` gives a summary. `-p` gives the patch.

The `stash@{n}` syntax is a reference. `stash@{0}` is the most recent. The numbers shift as you add and remove entries.

## Apply versus pop

Both put the changes back. The difference is what happens to the stash entry.

```bash
git stash apply
```

Applies the changes and **keeps** the stash.

```bash
git stash pop
```

Applies the changes and **drops** the stash if the apply succeeds.

Use `apply` when you are not sure. If something goes wrong, the stash is still there. Use `pop` when you are confident and want the stack clean.

## Untracked files

By default, stash does not include untracked files.

```bash
printf 'Draft note\n' > notes.txt
git stash push -m "only tracked changes"
git status --short
```

`notes.txt` is still there.

To include untracked files:

```bash
git stash push -u -m "tracked and untracked"
```

`-u` is `--include-untracked`.

Adding `-a` includes ignored files too. That is rarely what you want, and it can sweep a local `.env` into the stash. Use `-u`, not `-a`, unless you have a specific reason.

## When to use it

Good uses:

- an urgent branch switch;
- a pull or rebase that needs a clean tree;
- a quick experiment you are not ready to commit;
- checking whether the bug exists without your current edits.

Poor uses:

- as your only backup;
- as a place to keep work for weeks;
- instead of a commit when the work is actually meaningful;
- instead of a branch when the work belongs to a different line.

If the work matters, commit it or put it on a branch. Stash is a shelf, not a vault.

## Stash conflicts

If the working tree has changed since you stashed, applying the stash can conflict.

```bash
git stash apply
```

```text
CONFLICT (content): Merge conflict in menu.txt
```

The stash entry remains. Resolve the conflict as you would a merge, stage the file, and then drop the stash:

```bash
git add menu.txt
git stash drop
```

If the conflict is messy and you want to abandon the attempt:

```bash
git checkout --theirs .
git reset --hard
```

Be careful with those commands. They discard work. A safer approach is to create a branch from the stash and resolve there:

```bash
git stash branch rescue/stashed-work
```

That creates a branch at the commit where the stash was made and applies the stash to it. It is the cleanest way to deal with a stash that no longer applies to your current branch.

## Stashes are global, not per branch

A stash is stored in the repository, not attached to the branch where you made it.

You can apply a stash while on another branch. That can be useful, and it can also create conflicts because the base is different.

Always check:

```bash
git branch --show-current
git stash list
```

before applying.

## Drop and clear

Remove one entry:

```bash
git stash drop stash@{0}
```

Remove everything:

```bash
git stash clear
```

`clear` is not recoverable through the normal stash list. If the stash contains real work, think before running it.

A dropped stash may still be recoverable through the reflog or `fsck` for a while, but that is rescue work, not a plan. Lesson 15 covers it.

## Where people get stuck

**"I stashed and forgot."**
Run `git stash list` regularly. A stash with no message is hard to identify later. Use `-m`.

**"`git stash pop` says the stash still exists."**
The apply may have failed or conflicted. `pop` only drops the entry after a successful apply. Check `git status` and `git stash list`.

**"I applied the stash on the wrong branch."**
You can reset the changes or move them. If they conflict, `git stash branch` is often easier than fighting the current tree.

**"My untracked file disappeared."**
You probably used `-u` and then popped on another branch, or you dropped the stash. Check `git stash list` and the reflog.

**"The stash is not on GitHub."**
Correct. Stashes are local. They are not pushed.

**"I used stash as a backup and lost it."**
Stash is not a backup. Commit, branch, or push work you cannot afford to lose.

## Commands worth remembering

| Command | Use it for |
|---|---|
| `git stash` | stash tracked changes |
| `git stash push -m "message"` | stash with a label |
| `git stash push -u` | include untracked files |
| `git stash list` | list entries |
| `git stash show` | summarise an entry |
| `git stash show -p` | show the patch |
| `git stash apply` | apply and keep the entry |
| `git stash pop` | apply and drop on success |
| `git stash branch <name>` | create a branch and apply there |
| `git stash drop` | remove one entry |
| `git stash clear` | remove all entries |

## Check yourself

- [ ] I can stash a tracked change and restore it.
- [ ] I can explain `apply` versus `pop`.
- [ ] I can include untracked files without sweeping in ignored secrets.
- [ ] I can list and inspect stashes.
- [ ] I can resolve a stash conflict.
- [ ] I can use `git stash branch` when the stash no longer applies.
- [ ] I know stashes are local, global, and temporary.
- [ ] I know when to commit or branch instead of stashing.

## Lab

[Lab 08 — Two Developers](../labs/08-two-clone-lab/README.md) is a good place to practise stashing before switching between clones or branches.

## Next

Lesson 14 is about replaying commits: rebase for a cleaner line, and cherry-pick for bringing one commit across.
