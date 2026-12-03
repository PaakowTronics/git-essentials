# 09 — Undoing Everyday Mistakes — Practice Drills

## Start with a clean small history

```bash
mkdir undo-drills
cd undo-drills
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add README.md menu.txt
git commit -m "Add cafe files"
```

The first several exercises use this repository. The destructive ones get their own directories so a mistake does not take the rest down with it.

---

## 1. Discard a working edit

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git diff
```

Now discard it:

```bash
git restore menu.txt
cat menu.txt
git status --short
```

`menu.txt` should be back to `2.50` and the working tree clean.

Before you run `git restore` next time, ask:

- Is this edit worthless?
- Or is it the only copy of something I need?

If the second answer is yes, commit it or stash it. `git restore` does not negotiate.

---

## 2. Unstage without discarding

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git status --short
```

You should see `M  menu.txt`: the change is staged.

Now unstage:

```bash
git restore --staged menu.txt
git status --short
cat menu.txt
```

You should see ` M menu.txt` and the file still says `3.00`.

Answer:

- What changed: the file, the index, or both?
- Why is this safer than `git restore menu.txt`?

Commit the change when you are done:

```bash
git add menu.txt
git commit -m "Raise coffee price to 3.00"
```

---

## 3. Restore a file from an older commit

Add a second change and commit it:

```bash
printf 'Coffee 3.00\nTea 2.50\n' > menu.txt
git add menu.txt
git commit -m "Raise tea price to 2.50"
```

Now look at the previous version:

```bash
git show HEAD~1:menu.txt
```

Restore that content into your working tree:

```bash
git restore --source=HEAD~1 -- menu.txt
git diff
```

The diff should show tea going from `2.50` back to `2.00`. The commit did not change; only the working tree did.

Discard the experiment:

```bash
git restore menu.txt
git status --short
```

Answer:

- Did `--source` move the branch?
- Did it create a commit?
- When would restoring an old file be useful?

---

## 4. Undo a commit and keep changes staged

Make a commit you want to reshape:

```bash
printf 'Coffee 3.50\nTea 2.50\n' > menu.txt
git add menu.txt
git commit -m "Change all prices"
```

Now undo the commit but keep its content staged:

```bash
git reset --soft HEAD~1
git status --short
git log --oneline -3
```

You should see `M  menu.txt` and the commit gone from the log.

Re-commit with a better message:

```bash
git commit -m "Raise coffee to 3.50 and tea to 2.50"
```

Answer:

- What moved: the branch, the index, the working tree?
- Why is `--soft` useful when splitting a commit?

---

## 5. Undo a commit and keep changes unstaged

```bash
printf 'Coffee 3.50\nTea 2.80\n' > menu.txt
git add menu.txt
git commit -m "Raise tea again"
```

Now:

```bash
git reset HEAD~1
git status --short
cat menu.txt
```

The commit is gone; the change is in the working tree, unstaged.

Stage only part of it if you like, then commit:

```bash
git add menu.txt
git commit -m "Raise tea to 2.80"
```

Answer:

- What is the difference between this and `--soft`?
- Which one would you use to split a commit into two?

---

## 6. Hard reset in a disposable repository

Do not run this in `undo-drills`.

```bash
cd ..
mkdir hard-reset-lab
cd hard-reset-lab
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf 'Version 1\n' > file.txt
git add file.txt
git commit -m "Version 1"

printf 'Version 2\n' > file.txt
git add file.txt
git commit -m "Version 2"

git log --oneline
cat file.txt
```

Now:

```bash
git reset --hard HEAD~1
cat file.txt
git log --oneline
```

`file.txt` should say `Version 1`, and the second commit should be gone from the branch.

Before you panic, look:

```bash
git reflog
```

Find the `Version 2` commit. You will use it properly in Lesson 15. For now, just notice that the commit still has a name in the reflog.

Answer:

- What did `--hard` discard that `--soft` and `--mixed` would have kept?
- Did it remove untracked files?
- Why is the reflog relevant?

---

## 7. Revert a published commit

Use a bare remote so "published" is real.

```bash
cd ..
mkdir revert-lab
cd revert-lab
git init --bare -b main remote.git

git clone remote.git work
cd work
git config user.name "Practice User"
git config user.email "practice@example.com"
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Add menu"
git push -u origin main

printf 'Coffee 9.99\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 9.99 by mistake"
git push
```

Now revert the bad commit:

```bash
git log --oneline
git revert HEAD --no-edit
cat menu.txt
git push
```

Verify the history:

```bash
git log --oneline --graph -4
```

You should see both the bad commit and the revert commit. The bad commit was not rewritten.

Answer:

- Why is this safer than `git reset --hard` after a push?
- What does the remote history look like?
- Could someone still find the old value in history? Why does that matter?

---

## 8. Amend before pushing

Back in `undo-drills`:

```bash
cd ../undo-drills
printf 'Coffee 3.50\nTea 2.80\n' > menu.txt
git add menu.txt
git commit -m "Raies tea price"
```

The message has a typo. Fix it:

```bash
git commit --amend -m "Raise tea price to 2.80"
git log --oneline -3
git reflog -5
```

The commit ID changed. The old commit is still visible in the reflog.

Answer:

- Why is the old commit still in the reflog?
- What would happen if you had already pushed the typo commit?
- Who would be affected by amending it then?

---

## 9. Clean untracked files safely

In `undo-drills`:

```bash
printf 'scratch\n' > scratch.txt
mkdir build
printf 'generated\n' > build/output.txt
git status --short
git clean -n
```

Read the dry run. It should list the file and the directory.

Now remove only files, not the directory:

```bash
git clean -f
```

Check:

```bash
ls
git status --short
```

If `build/` is still there, it is because `-f` did not include directories. To remove untracked directories too:

```bash
git clean -n -d
git clean -fd
```

Answer:

- Why is `-n` non-negotiable?
- What does `-x` add, and why is it dangerous?
- How is `git clean` different from `git reset --hard`?

---

## 10. Boss: choose the undo

For each situation, write the command before running it:

1. You edited `menu.txt`, hate the edit, and want the committed version back.
2. You staged a file that should not be in the next commit, but you want to keep the edit.
3. You committed locally with a bad message and have not pushed.
4. You committed and pushed a bad change to `main`.
5. You want to remove untracked build output but keep ignored `.env` files.
6. You deleted a tracked file and have not staged the deletion.
7. You ran `git reset --hard` and lost a commit.

Then execute the safe ones in a disposable copy. For 7, write "reflog" and continue to Lesson 15.

A strong answer explains **why** the command is safe for that situation, not just what it does.

---

## Break it on purpose

In a disposable repository:

```bash
git reset --hard HEAD~1
git log --oneline
```

The commit looks gone. Now:

```bash
git reflog
git reset --hard <lost-commit-id>
git log --oneline
```

You have just undone a hard reset. Lesson 15 explains why this works and when it stops working.

Do not use this as a routine. Use it as evidence that "gone from the branch" is not always "gone".

---

## Check yourself

- [ ] I can discard an unstaged edit without touching the commit.
- [ ] I can unstage without discarding.
- [ ] I can restore a file from an older commit.
- [ ] I can explain soft, mixed, and hard reset.
- [ ] I can revert a published commit.
- [ ] I can amend a local commit and explain the risk after pushing.
- [ ] I dry-run `git clean` and understand `-d`, `-x`, and `-X`.
- [ ] I can choose the right undo for seven different situations.
- [ ] I know that reflog is the next step after a bad reset.
