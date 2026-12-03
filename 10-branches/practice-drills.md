# 10 — Branches — Practice Drills

## Set up the map

```bash
mkdir branch-drills
cd branch-drills
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"

printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add README.md menu.txt
git commit -m "Add cafe files"

git switch -c feature/tea
printf 'Green tea 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add green tea"

git switch main
git switch -c fix/price
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price"
```

You are on `fix/price`. Keep a terminal open; you will switch a lot.

---

## 1. Read the branches

```bash
git branch
git branch -v
```

Write down:

- the current branch;
- the branch with the green tea commit;
- the branch with the price change;
- the branch still at the first commit.

Now ask which branches are contained in the current one:

```bash
git branch --merged
git branch --no-merged
```

From `fix/price`, `main` and `fix/price` should be merged. `feature/tea` should not.

Switch to `main` and run both again. The lists change because "merged" is relative to the branch you are standing on.

Answer:

- What does `--merged` actually mean?
- Why is it not a global answer?

---

## 2. Switch without losing your place

```bash
git switch feature/tea
cat menu.txt
git switch main
cat menu.txt
git switch -
cat menu.txt
```

The green tea line appears only on `feature/tea`. `git switch -` returns to the branch you were on before the last switch.

Answer, without looking:

- Which branch are you on after the final command?
- Which commit does it point to?
- Why did `menu.txt` change twice?

---

## 3. Commit on the feature branch

You should be on `feature/tea`. Add another tea:

```bash
printf 'Ginger tea 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add ginger tea"
```

Predict:

- Where does `main` point now?
- Where does `feature/tea` point?

Check:

```bash
git log --oneline --graph --decorate --all
git branch -v
```

`feature/tea` is one commit ahead. `main` did not move.

Answer:

- Which branch contains the ginger tea commit?
- Did `main` receive it automatically?

---

## 4. Switch back and watch the file

```bash
git switch main
cat menu.txt
git switch feature/tea
cat menu.txt
```

`Green tea` and `Ginger tea` should disappear on `main` and return on `feature/tea`.

If they do not, check `git branch --show-current` and `git log --oneline -1`.

Answer:

- Did Git edit the file when you switched?
- What did it actually change?
- Why is this not a merge?

---

## 5. Diverge two branches

From `main`, create a second line:

```bash
git switch main
git switch -c feature/lunch
printf 'Sandwich 6.00\n' >> menu.txt
git add menu.txt
git commit -m "Add lunch sandwich"
```

Check the shape:

```bash
git log --oneline --graph --decorate --all
```

Answer:

- Which commit is the common ancestor?
- Which branches contain the price change?
- Which branches contain the tea changes?
- Does `main` contain either?

---

## 6. Start from a specific place

Find the oldest commit:

```bash
git log --oneline --reverse
```

Create a branch there:

```bash
git switch -c review/initial <oldest-commit-id>
git log --oneline -3
```

The new branch points at the oldest commit, not at the tip of `main`.

Remove it safely when done:

```bash
git branch -d review/initial
```

Answer:

- What is the difference between `git switch -c new` and `git switch -c new <commit>`?
- Why did `-d` work here?

---

## 7. Rename a branch

Create a poorly named branch:

```bash
git switch main
git branch experiment
git branch -m experiment experiment/pricing
git branch
```

Now rename the current branch. Switch to it first:

```bash
git switch experiment/pricing
git branch -m experiment/menu-pricing
git branch --show-current
```

Answer:

- What moved: the branch, the commit, or both?
- When would you use `git branch -M main`?

---

## 8. Compare before you merge

From `main`, compare with the tea branch:

```bash
git log --oneline main..feature/tea
git diff --stat main...feature/tea
git diff main...feature/tea
```

Answer:

- Which commits are on `feature/tea` but not `main`?
- Which files changed?
- Did `main` lose anything in this comparison?

Then try two-dot:

```bash
git diff --stat main..feature/tea
```

With these branches, the result may look similar. Lesson 08 explains when two-dot and three-dot diverge.

---

## 9. Try to delete unmerged work

From `main`:

```bash
git branch -d feature/tea
```

Git should refuse because the tea commits are not on `main`.

Read the message. It is a guard, not a failure.

Confirm what would be lost:

```bash
git log --oneline main..feature/tea
```

Do not force-delete yet. The next exercise gives you a safe branch to delete.

---

## 10. Delete a branch that is already merged

```bash
git branch temp-cleanup main
git branch -d temp-cleanup
```

That succeeds because every commit on `temp-cleanup` is already reachable from `main`.

| Situation | `git branch -d` |
|---|---|
| no unique commits | deletes |
| unmerged commits | refuses |
| `-D` | deletes anyway |

The safe command is `-d`. Use lowercase unless you have a reason.

---

## 11. Switch with work in progress

Stay on `main` and create an untracked file:

```bash
printf 'Seasonal menu coming soon\n' > notes.txt
git status --short
git switch feature/tea
git status --short
```

Git may carry the untracked file across, because it does not conflict with either branch.

Now edit a tracked file and try to switch:

```bash
git switch main
printf 'Coffee 4.00\nTea 2.00\n' > menu.txt
git switch feature/tea
```

Read the message. Git may carry the change or refuse. Do not force it.

Clean up:

```bash
git restore menu.txt
rm notes.txt
git status --short
```

`git restore` is covered in Lesson 09. Here it removes your practice edit.

The habit: `git status --short` before every switch.

---

## 12. Detached HEAD

The tea branch has enough commits to detach from:

```bash
git switch feature/tea
git switch --detach HEAD~1
git status
```

The status says `HEAD detached at ...`. You are looking at a snapshot, not standing on a branch.

Return:

```bash
git switch main
```

If you want to see the risk, detach again, commit, and save the commit with a branch:

```bash
git switch feature/tea
git switch --detach HEAD~1
printf 'Detached note\n' > detached.txt
git add detached.txt
git commit -m "Add detached note"
git switch -c rescue/detached
git log --oneline --graph --decorate --all
```

Answer:

- What would have happened if you had switched away without creating a branch?
- Where would you look for the commit in Lesson 15?

---

## 13. Translate the old checkout commands

```bash
git switch main
git checkout -b old-style
git checkout main
printf 'Temporary edit\n' >> menu.txt
git checkout -- menu.txt
git status --short
```

The first two are branch operations. The last one restores a file, which is why the modern command is `git restore menu.txt`.

| Old | Modern |
|---|---|
| `git checkout main` | `git switch main` |
| `git checkout -b topic` | `git switch -c topic` |
| `git checkout -- menu.txt` | `git restore menu.txt` |
| `git checkout HEAD~1 -- menu.txt` | `git restore --source=HEAD~1 menu.txt` |

You do not need to use the old forms. You need to read them without confusion.

---

## Boss: choose the strategy first

You have three tasks:

1. an urgent production bug in the price calculation;
2. an experimental pricing model that may be abandoned;
3. a documentation update.

You are on `main`, which is releasable.

For each task, decide:

- the branch name;
- where it should start;
- whether it should be short-lived;
- how it will be integrated later.

Then create the branches:

```bash
git switch main
git switch -c hotfix/price-calculation
git switch main
git switch -c experiment/new-pricing
git switch main
git switch -c docs/pricing-guide
git log --oneline --graph --decorate --all
```

Why should the experiment not start from the hotfix branch?

## Boss: clean up the map

You have several branches. The goal is a clean repository with one integrated line and no leftover experiment names.

Plan before typing:

1. Which branches contain work you want on `main`?
2. Which are already merged?
3. Which are disposable?
4. What is the correct order: merge, then delete, or delete, then merge?

A reasonable sequence:

```bash
git switch main
git merge feature/tea
git merge feature/lunch
git merge fix/price
git branch -d feature/tea feature/lunch fix/price

git branch -d experiment/menu-pricing
git branch
```

If a delete refuses, stop and investigate with `git log --oneline main..<branch>`. Do not switch to `-D` just to make the output clean.

At the end, `git log --oneline --graph --decorate --all` should be simple, and `git branch` should show only the branches you still need.

---

## Break it on purpose

Create a branch, commit on it, switch away, and force-delete it:

```bash
git switch -c doomed/experiment main
printf 'Doomed\n' > doomed.txt
git add doomed.txt
git commit -m "Add doomed experiment"
git switch main
git branch -D doomed/experiment
git log --all --oneline
```

The commit may disappear from `git log --all` because no branch points to it.

Now look at the reflog:

```bash
git reflog
```

Find the commit and its message. You have not necessarily lost it, but it is no longer protected by a branch. Lesson 15 turns this into a proper recovery exercise.

---

## Check yourself

- [ ] I can read `git branch`, `-v`, `--merged`, and `--no-merged`.
- [ ] I can switch and return with `git switch -`.
- [ ] I can create a branch from a specific commit.
- [ ] I can rename current and non-current branches.
- [ ] I can explain why `-d` refuses and when `-D` is appropriate.
- [ ] I can compare branches with `git log A..B` and `git diff A...B`.
- [ ] I can handle uncommitted work before switching.
- [ ] I can recognise and leave detached HEAD.
- [ ] I can translate the common `checkout` forms.
- [ ] I cleaned up the branch map without losing work.
