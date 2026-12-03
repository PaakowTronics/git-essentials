# 15 — Git Rescue: Recovery & Reflog — Practice Drills

## Start a repository with a past

```bash
mkdir rescue-drills
cd rescue-drills
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"

printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add README.md menu.txt
git commit -m "Add cafe files"

printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price"

printf 'Mon-Sat 08:00-17:00\n' > hours.txt
git add hours.txt
git commit -m "Open on Saturdays"
```

Now look at the receipt:

```bash
git reflog
git reflog --date=iso
git log -g --oneline
```

Write down:

- which entry is the latest commit;
- which entry is the previous commit;
- what `HEAD@{1}` means;
- whether the reflog is pushed anywhere.

---

## 1. Delete a branch, then recover it

```bash
git switch -c feature/seasonal
printf 'Seasonal menu\n' >> menu.txt
git add menu.txt
git commit -m "Add seasonal menu"

git switch main
git branch -D feature/seasonal
git branch
```

The branch is gone. Find the commit:

```bash
git reflog
git log -g --oneline
```

Look for `Add seasonal menu`. Copy the commit ID from the reflog, or use the `HEAD@{n}` reference.

Inspect:

```bash
git show <commit-or-HEAD@{n}>
```

Now give it a name:

```bash
git branch rescue/seasonal <commit-or-HEAD@{n}>
git log --oneline --graph --decorate --all
```

Answer:

- Did the commit object disappear when the branch was deleted?
- What did `git branch -D` actually remove?
- Why is creating a branch safer than resetting immediately?

---

## 2. Recover after a hard reset

Create two commits you can lose:

```bash
git switch main
printf 'Coffee 3.20\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee to 3.20"

printf 'Coffee 3.40\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee to 3.40"

git log --oneline -3
```

Now reset hard, as if you made a mistake:

```bash
git reset --hard HEAD~2
git log --oneline -3
cat menu.txt
```

Both coffee commits are gone from the branch. Find them:

```bash
git reflog
git show HEAD@{1}
```

Recover by creating a branch at the lost tip:

```bash
git branch rescue/coffee HEAD@{1}
git log --oneline --graph --decorate --all
```

Answer:

- Which commit is `HEAD@{1}` after the reset?
- Did the working tree change when you created the rescue branch?
- What would `git reset --hard HEAD@{1}` have done differently?

---

## 3. Recover an amended commit

Create a commit with a message you will change:

```bash
printf 'Tea 2.20\n' > tea-price.txt
git add tea-price.txt
git commit -m "Tea price change"
```

Amend it:

```bash
git commit --amend -m "Raise tea price to 2.20"
git log --oneline -1
```

The commit ID changed. Find the old one:

```bash
git reflog -5
git show HEAD@{1}
```

Create a branch at the old version:

```bash
git branch rescue/old-message HEAD@{1}
git log --oneline --graph --decorate --all
```

Answer:

- What is different between the old and new commits?
- Which one is on `main` now?
- Why might you keep the old one instead of resetting?

---

## 4. Save a detached HEAD commit

Detach from the current branch and commit:

```bash
git switch --detach HEAD~1
git status
printf 'Detached work\n' > detached.txt
git add detached.txt
git commit -m "Add detached work"
```

You are on a commit, not a branch. Before leaving, give the commit a branch:

```bash
git switch -c rescue/detached
git log --oneline --graph --decorate --all
```

Answer:

- What would have happened if you had run `git switch main` without creating the branch?
- Is the commit gone in that case, or just unnamed?
- Where would you look for it?

---

## 5. Find a dangling commit

Create a detached commit and leave it behind on purpose:

```bash
git switch --detach HEAD~1
printf 'Orphan work\n' > orphan.txt
git add orphan.txt
git commit -m "Add orphan work"
git switch main
```

The commit has no branch. Try the reflog first:

```bash
git reflog
```

Then the object database:

```bash
git fsck --lost-found
```

Look for a line like:

```text
dangling commit 4f2c1a9...
```

Inspect it:

```bash
git show <dangling-commit-id>
```

If it is the orphan work, name it:

```bash
git branch rescue/orphan <dangling-commit-id>
git log --oneline --graph --decorate --all
```

Answer:

- What does "dangling" mean?
- Why should you inspect before recovering every dangling object?
- Why is `fsck` a second stop after the reflog?

---

## 6. Recover a commit by its message

Use `git log -g` to search the reflog:

```bash
git log -g --oneline | grep -i "coffee"
```

Pick a commit and inspect it:

```bash
git show <commit-id>
```

Answer:

- How is `git log -g` different from `git log`?
- Does it show commits that are no longer on any branch?
- What information does it preserve that `git log` does not?

---

## 7. Boss: the messy handover

Set up a deliberately messy repository:

```bash
cd ..
mkdir handover
cd handover
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf 'Base\n' > app.txt
git add app.txt
git commit -m "Base"

git switch -c feature/checkout
printf 'Checkout feature\n' >> app.txt
git add app.txt
git commit -m "Add checkout feature"

git switch main
printf 'Commit A\n' >> app.txt
git add app.txt
git commit -m "Add A"

printf 'Commit B\n' >> app.txt
git add app.txt
git commit -m "Add B"

git branch -D feature/checkout
git reset --hard HEAD~2
```

Your task:

1. Find the deleted `feature/checkout` commit.
2. Find the two main commits that were reset away.
3. Create branches or restore `main` so no work is lost.
4. Prove the final state with `git log --oneline --graph --decorate --all`.

Write the plan before typing. Use the reflog, not guesswork.

A strong answer explains which `HEAD@{n}` entries correspond to which losses.

---

## 8. Break it: destroy the reflog in a disposable copy

Do this only in a throwaway repository you do not need.

```bash
cd ..
mkdir reflog-destruction
cd reflog-destruction
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf 'One\n' > file.txt
git add file.txt
git commit -m "One"
printf 'Two\n' >> file.txt
git add file.txt
git commit -m "Two"

git reset --hard HEAD~1
git reflog
```

The second commit is still findable. Now destroy the safety net:

```bash
git reflog expire --expire=now --all
git gc --prune=now
git reflog
git fsck --lost-found
```

Ask:

- Did the reflog still have the commit?
- Did `fsck` find it?
- Why is this a last-resort demonstration, not a normal cleanup step?

The lesson is not that you should memorise these destructive commands. The lesson is that recovery depends on objects that garbage collection can remove.

---

## 9. Write the rescue checklist

Without running commands, write the first five actions you would take if a teammate said:

> "I deleted my branch and then ran reset --hard. My week of work is gone."

A good answer starts with "stop", not with a command. It mentions the reflog, inspection, naming the commit, and avoiding `gc`.

Then compare your list with the rescue checklist in the lesson.

---

## Check yourself

- [ ] I can read `git reflog` and explain `HEAD@{n}`.
- [ ] I can recover a deleted branch.
- [ ] I can recover after a hard reset.
- [ ] I can recover an amended commit.
- [ ] I can save a detached HEAD commit.
- [ ] I can find a dangling commit with `fsck`.
- [ ] I can search the reflog by message.
- [ ] I can explain why the reflog is local and temporary.
- [ ] I know not to run `gc` while investigating.
- [ ] I give a lost commit a branch before changing anything else.
