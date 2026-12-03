# 15 — Git Rescue: Recovery & Reflog

Git is reluctant to delete history.

When you delete a branch, reset a pointer, or amend a commit, Git usually removes the **name** that pointed at the work. The commit object often stays in the repository for a while. The reflog is the receipt that tells you where it went.

This lesson is about finding work that looks gone, and about the limits of that trick.

## Git keeps a receipt

Every time `HEAD` moves, Git writes a line to the reflog:

- commit;
- checkout or switch;
- reset;
- merge;
- rebase;
- cherry-pick;
- amend.

```bash
git reflog
```

```text
4f2c1a9 HEAD@{0}: commit: Raise coffee price
9a8b7c6 HEAD@{1}: reset: moving to HEAD~1
2d1e0f4 HEAD@{2}: commit: Add cheesecake
7c6b5a4 HEAD@{3}: checkout: moving from feature/tea to main
```

The `HEAD@{n}` syntax is a time-relative name for a previous position. `HEAD@{1}` is where `HEAD` was one move ago.

This is local history. It is not pushed. Each clone has its own reflog.

A branch has a reflog too:

```bash
git reflog show main
```

And a date view helps when you are reconstructing a sequence:

```bash
git reflog --date=iso
```

---

## Recover a deleted branch

Create a branch, commit on it, then delete it:

```bash
mkdir rescue-lab
cd rescue-lab
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Add menu"

git switch -c feature/doomed
printf 'Seasonal menu\n' >> menu.txt
git add menu.txt
git commit -m "Add seasonal menu"

git switch main
git branch -D feature/doomed
```

The branch name is gone. The commit is not necessarily gone.

```bash
git reflog
```

Find the line:

```text
... HEAD@{1}: commit: Add seasonal menu
```

Inspect it:

```bash
git show HEAD@{1}
```

If that is the work you want, give it a name:

```bash
git branch rescue/seasonal HEAD@{1}
git log --oneline --graph --decorate --all
```

Now the commit is reachable again. You can inspect it, merge it, cherry-pick it, or delete it deliberately.

You can also create and switch in one step:

```bash
git switch -c rescue/seasonal HEAD@{1}
```

---

## Recover after a bad reset

Suppose you committed useful work and then ran:

```bash
git reset --hard HEAD~1
```

The branch moved back. The commit is no longer in `git log`. The reflog still knows.

```bash
git reflog
git show HEAD@{1}
```

To restore the branch to that commit:

```bash
git reset --hard HEAD@{1}
```

That moves `main` forward again. It is a hard reset, so it discards whatever is currently in the working tree. If you are not sure, create a branch instead:

```bash
git branch rescue/lost-work HEAD@{1}
```

That preserves the current branch and gives the lost commit a name. It is usually the safer move.

---

## Recover an amended commit

Amending replaces the last commit. The old one is still in the reflog.

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price"

git commit --amend -m "Raise coffee price to 3.00"
```

Find the previous version:

```bash
git reflog -5
git show HEAD@{1}
```

If the amended message or content was wrong, you can move the branch back:

```bash
git reset --hard HEAD@{1}
```

Or keep both versions by branching from the old one:

```bash
git branch rescue/old-message HEAD@{1}
```

The second option is safer when you are not certain which version you want.

---

## Detached HEAD and the commit with no branch

A detached HEAD points directly at a commit:

```bash
git switch --detach HEAD~1
```

If you commit here, no branch moves with you. The commit exists, but it has no branch name.

```bash
printf 'Detached note\n' > detached.txt
git add detached.txt
git commit -m "Add detached note"
```

Before switching away, give it a branch:

```bash
git switch -c rescue/detached
```

If you switch away **without** creating a branch, the commit becomes harder to find. It may still be in `HEAD`'s reflog:

```bash
git reflog
git show HEAD@{1}
```

`HEAD`'s reflog is your first stop. `git fsck` is the second.

---

## Dangling commits with `fsck`

`git fsck` checks the object database for problems. With `--lost-found`, it also reports unreachable objects:

```bash
git fsck --lost-found
```

```text
dangling commit 4f2c1a9...
dangling blob 9a8b7c6...
```

A dangling commit is a commit no ref points to. It may be exactly the work you lost.

Inspect it:

```bash
git show 4f2c1a9
```

If it is the right one:

```bash
git branch rescue/dangling 4f2c1a9
```

Do not blindly recover every dangling object. Some are abandoned experiments. Read the commit message and diff first.

`fsck` is also useful when a repository is corrupt, but that is a separate repair job. Here it is a search tool.

---

## The limits of reflog

The reflog is not permanent.

- It is local. A fresh clone has no memory of your old branch.
- It expires. The default is usually around 90 days for reachable entries, and sooner for unreachable ones.
- Garbage collection can prune unreachable objects.
- `git reflog expire --expire=now --all` clears it.
- `git gc --prune=now` removes unreachable objects.
- A remote may not keep a reflog you can access.

So the honest rule is:

> The reflog usually saves you. It is not a backup strategy.

For work you cannot afford to lose, use commits, branches, tags, or a remote. Do not rely on "it will be in the reflog" as your only safety net.

### If the work was force-pushed away

Your local reflog may still have it if you had it locally. Another developer's clone may still have it. The remote's reflog may or may not be accessible. On hosted platforms, you may find the old commit through events or support, but there is no universal guarantee.

Act quickly, and avoid running `git gc` while you are investigating.

---

## A rescue checklist

When work appears lost:

1. Stop running commands that change history.
2. Do not run `git gc`, `git prune`, or `git reflog expire`.
3. Run `git reflog` and look for the commit message or operation.
4. Inspect candidates with `git show`.
5. Give the right commit a branch instead of resetting immediately.
6. Only then decide whether to merge, cherry-pick, or reset.
7. If the reflog is empty, try `git fsck --lost-found`.
8. If the repository is important, copy it before further surgery.

A branch is a name. A name is cheap. Give the lost commit a name before doing anything else.

---

## Where people get stuck

**"`git reflog` is empty."**
You may be in a different clone, or the reflog was cleared. Try `git fsck --lost-found`.

**"I found the commit but `git show` says it is unknown."**
The ID may be truncated or mistyped. Copy the full ID from the reflog. If the object was pruned, it is genuinely gone.

**"I recovered the commit but my files still look wrong."**
Recovering a branch does not change your working tree. Switch to the rescued branch, or reset the current branch if that is what you intend.

**"I ran `git gc` after losing the commit."**
You may have pruned it. Stop and check `git fsck`. If it is gone, recovery may depend on another clone, a remote, or a backup.

**"The reflog has the commit, but I am on a detached HEAD."**
Create a branch at the commit: `git switch -c rescue/name <sha>`. Do not just switch away.

**"Can I recover a force-pushed remote branch?"**
Sometimes. Check your local reflog, other clones, and the hosting platform's history. There is no guaranteed remote reflog.

---

## Commands worth remembering

| Command | Use it for |
|---|---|
| `git reflog` | list recent HEAD movements |
| `git reflog show <branch>` | list a branch's movements |
| `git reflog --date=iso` | read the reflog with timestamps |
| `git show HEAD@{n}` | inspect a previous position |
| `git show <sha>` | inspect a candidate commit |
| `git branch <name> <sha>` | give a lost commit a name |
| `git switch -c <name> <sha>` | create and switch to a lost commit |
| `git reset --hard <sha>` | move the current branch to a commit |
| `git fsck --lost-found` | find dangling objects |
| `git log -g --oneline` | view the reflog as a log |
| `git branch --contains <sha>` | see which branches contain a commit |

---

## Check yourself

- [ ] I can read a reflog and explain `HEAD@{n}`.
- [ ] I can recover a deleted branch.
- [ ] I can recover after `git reset --hard`.
- [ ] I can recover the previous version of an amended commit.
- [ ] I can save a detached HEAD commit with a branch.
- [ ] I can find a dangling commit with `git fsck`.
- [ ] I can explain why the reflog is not a backup.
- [ ] I know not to run `git gc` while investigating.
- [ ] I can give a lost commit a name before changing anything else.

---

## Lab

[Lab 07 — Recovery](../labs/07-recovery-lab/README.md) gives you a controlled history change and asks you to find the lost commit.

## Next

Lesson 13 is stash: putting work aside without committing it, and the ways that can go wrong.
