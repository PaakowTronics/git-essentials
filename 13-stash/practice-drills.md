# 13 — Stash: Putting Work Aside Temporarily — Practice Drills

## Set up

```bash
mkdir stash-drills
cd stash-drills
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Add menu"
```

Keep this repository. Several exercises leave stashes behind on purpose so you can inspect them.

---

## 1. Stash and restore

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git status --short
git stash
git status --short
cat menu.txt
```

The working tree should be clean and the file back at `2.50`.

Now restore:

```bash
git stash pop
git status --short
cat menu.txt
```

Answer:

- Where did the change go while it was stashed?
- Was the stash a commit on `main`?
- Did `pop` leave anything on the stash list?

---

## 2. Use a message you can recognise

Create two stashes:

```bash
printf 'Coffee 3.10\nTea 2.00\n' > menu.txt
git stash push -m "coffee 3.10 experiment"

printf 'Coffee 3.20\nTea 2.00\n' > menu.txt
git stash push -m "coffee 3.20 experiment"

git stash list
```

Inspect both:

```bash
git stash show stash@{0}
git stash show -p stash@{1}
```

Answer:

- Which stash is newer?
- What does `stash@{0}` mean?
- Why is a message better than an unlabelled stash?

Clean up one entry:

```bash
git stash drop stash@{0}
git stash list
```

---

## 3. Apply versus pop

Create a stash:

```bash
printf 'Tea 2.20\n' > tea.txt
git add tea.txt
git stash push -m "tea price"
```

Now apply:

```bash
git stash apply
git status --short
git stash list
```

The change is back, and the stash is still there.

Now drop it deliberately:

```bash
git stash drop
git status --short
```

Answer:

- Why would you use `apply` instead of `pop`?
- When is `pop` safe?
- What happens if `pop` fails?

---

## 4. Include untracked files

```bash
printf 'Draft note\n' > notes.txt
git stash push -m "tracked only"
git status --short
```

`notes.txt` should still be there. The stash did not include it.

Now:

```bash
printf 'Draft note\n' > notes.txt
git stash push -u -m "with untracked"
git status --short
git stash show -p stash@{0}
```

The patch should include the new file.

Answer:

- What does `-u` add?
- Why is `-a` usually a bad idea?
- What could happen if a `.env` file is swept into a stash?

Restore the work:

```bash
git stash pop
```

---

## 5. Apply a stash that no longer fits

Create a stash against the current menu:

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git stash push -m "price 3.00"
```

Now change the same line and commit:

```bash
printf 'Coffee 4.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 4.00"
```

Apply the stash:

```bash
git stash apply
```

Git should report a conflict in `menu.txt`.

Inspect:

```bash
git status
cat menu.txt
git stash list
```

Answer:

- Why did the stash conflict?
- Did the stash entry disappear?
- What are your options now?

Do not resolve it yet. Back out to a clean state:

```bash
git checkout --theirs menu.txt
git reset --hard
git stash list
```

The stash should still be there.

---

## 6. Turn a stash into a branch

With the conflicted stash still available, use:

```bash
git stash branch rescue/stashed-price
git status
cat menu.txt
git stash list
```

`git stash branch` creates a branch at the commit where the stash was made and applies the stash there.

Answer:

- Why is this often cleaner than applying the stash on a moved branch?
- What happened to the stash entry after the successful branch creation?
- What branch are you on now?

You can keep or delete the rescue branch. If you keep it, make a commit:

```bash
git add menu.txt
git commit -m "Recover stashed price experiment"
```

---

## 7. Stashes are global

Create a stash on `main`:

```bash
git switch main
printf 'Seasonal menu\n' >> menu.txt
git stash push -m "seasonal idea"
```

Now switch to another branch:

```bash
git switch -c feature/test
git stash list
git stash apply
git status --short
```

The stash is visible and applies on the other branch.

Answer:

- Is the stash attached to `main`?
- Why can applying it elsewhere conflict?
- What should you check before applying?

Clean up:

```bash
git checkout -- .
git stash drop
git switch main
```

---

## 8. Boss: interrupted work

Set up a realistic interruption:

1. On `main`, start editing `menu.txt`.
2. Before committing, you must switch to `urgent/fix` and make a one-line fix.
3. After the fix, return to `main` and restore your work.
4. Prove the final state of both branches.

Write the sequence before running it. A good answer uses `git stash`, `git switch`, a commit on the urgent branch, `git switch` back, and `git stash pop`.

Then answer:

- Why was stash a better fit than committing the half-finished menu?
- When would a commit have been better?
- What would you do if the pop conflicted?

---

## 9. Break it: lose a stash on purpose

In a disposable repository:

```bash
git stash list
git stash clear
git stash list
```

Now check:

```bash
git status
git reflog
```

Ask:

- Did `clear` remove the stash from the list?
- Is the work necessarily gone forever?
- Why is `git stash clear` a bad habit when you are unsure?

Lesson 15 covers recovery if you need it. The point here is that `clear` is not a normal cleanup step.

---

## Check yourself

- [ ] I can stash a tracked change and restore it.
- [ ] I can explain `apply` versus `pop`.
- [ ] I can list and inspect stashes.
- [ ] I can include untracked files with `-u`.
- [ ] I can recognise and resolve a stash conflict.
- [ ] I can turn a stash into a branch.
- [ ] I know stashes are global and local.
- [ ] I can use stash for an interruption without treating it as a backup.
- [ ] I know what `clear` does.
