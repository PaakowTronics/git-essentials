# 14 — Rebase & Cherry-Pick — Practice Drills

## Set up

```bash
mkdir replay-drills
cd replay-drills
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
printf 'Ginger tea 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add ginger tea"

git switch main
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price"
```

You are on `main`. `feature/tea` has two commits that `main` does not.

---

## 1. Rebase a clean feature branch

```bash
git switch feature/tea
git log --oneline --graph --decorate --all
git rebase main
git log --oneline --graph --decorate --all
```

Before the rebase, the branch diverged. After it, the tea commits should sit on top of main's coffee commit.

Answer:

- Did the content change?
- Did the commit IDs change?
- Which line of history is now linear?
- Where does `main` point?

---

## 2. Rebase with a conflict

Create a conflicting branch:

```bash
git switch main
git switch -c feature/price
printf 'Coffee 3.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 3.50"

git switch main
printf 'Coffee 3.80\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 3.80"

git switch feature/price
git rebase main
```

Git should stop with a conflict.

Inspect:

```bash
git status
cat menu.txt
```

Resolve to a deliberate value. Suppose `3.60` is approved:

```text
Coffee 3.60
Tea 2.00
```

Then:

```bash
git add menu.txt
git rebase --continue
```

If Git opens an editor for the commit message, save and close.

Verify:

```bash
git log --oneline --graph --decorate --all
cat menu.txt
```

Answer:

- Which commit was being replayed when the conflict happened?
- Did `main` change?
- Why did the rebase stop more than once, or not?

---

## 3. Abort a rebase

Create another conflict:

```bash
git switch main
git switch -c feature/price-2
printf 'Coffee 4.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 4.00"

git switch main
printf 'Coffee 4.20\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 4.20"

git switch feature/price-2
git rebase main
```

Now back out:

```bash
git rebase --abort
git status
git log --oneline -3
cat menu.txt
```

Answer:

- Where does `feature/price-2` point after the abort?
- Did the conflict resolution disappear?
- When is abort the right move?

---

## 4. Interactive squash

Create a branch with three small commits:

```bash
git switch main
git switch -c feature/docs
printf 'Opening hours\n' >> README.md
git add README.md
git commit -m "Add opening hours"

printf 'Contact details\n' >> README.md
git add README.md
git commit -m "Add contact details"

printf 'Parking note\n' >> README.md
git add README.md
git commit -m "Add parking note"
```

Now:

```bash
git rebase -i HEAD~3
```

Change the todo list so the first commit is `pick` and the next two are `squash`:

```text
pick <sha> Add opening hours
squash <sha> Add contact details
squash <sha> Add parking note
```

Save and close. Git combines them and opens an editor for the final message.

Write a message such as:

```text
Document cafe details

Add opening hours, contact details and parking information.
```

Verify:

```bash
git log --oneline --graph -5
git show --stat HEAD
```

Answer:

- How many commits exist now?
- What happened to the original commit IDs?
- Why is squash useful before review?

---

## 5. Reword and drop

Create another small branch:

```bash
git switch main
git switch -c feature/cleanup
printf 'Temporary line\n' >> README.md
git add README.md
git commit -m "temp"

printf 'Useful line\n' >> README.md
git add README.md
git commit -m "Add useful line"
```

Run:

```bash
git rebase -i HEAD~2
```

Change the first commit to `drop` and the second to `reword`. Save and close. Give the remaining commit a clear message.

Verify:

```bash
git log --oneline -3
git show --stat HEAD
```

Answer:

- Did the dropped commit disappear from the branch?
- Is it still in the reflog?
- Why should you be careful with `drop` on pushed commits?

---

## 6. Cherry-pick one commit

Find a commit on `feature/tea` that you want on `main`:

```bash
git switch main
git log --oneline feature/tea
```

Suppose you only want "Add green tea", not "Add ginger tea".

```bash
git cherry-pick <green-tea-commit-id>
git log --oneline -3
git show --stat HEAD
```

Answer:

- What is the new commit's ID compared with the original?
- Did `feature/tea` change?
- How is this different from merging the branch?

---

## 7. Cherry-pick a range

Use a branch with several commits:

```bash
git switch main
git switch -c feature/specials
printf 'Special A\n' >> menu.txt
git add menu.txt
git commit -m "Add special A"

printf 'Special B\n' >> menu.txt
git add menu.txt
git commit -m "Add special B"

printf 'Special C\n' >> menu.txt
git add menu.txt
git commit -m "Add special C"
```

Cherry-pick A and B only:

```bash
git log --oneline feature/specials
git switch main
git cherry-pick feature/specials~3..feature/specials~1
git log --oneline -3
```

Check which commits arrived.

Answer:

- Did the range include the first and last commit as you expected?
- What would `feature/specials~2..feature/specials` include?
- How would you include the first commit too?

Use `git log --oneline <range>` before picking when you are unsure.

---

## 8. Cherry-pick conflict

Create a commit on a branch that changes the same line as `main`:

```bash
git switch main
git switch -c feature/price-fix
printf 'Coffee 5.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 5.00"

git switch main
printf 'Coffee 5.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 5.50"

git cherry-pick <feature-price-fix-commit-id>
```

Git should conflict.

Inspect:

```bash
git status
cat menu.txt
```

Resolve to a deliberate value, stage, and continue:

```bash
git add menu.txt
git cherry-pick --continue
```

Or abort:

```bash
git cherry-pick --abort
```

Answer:

- Did the cherry-pick stop the whole command or just one commit?
- Where is the original commit?
- What does `-x` add to the message?

---

## 9. Boss: choose the tool

For each situation, write "merge", "rebase", or "cherry-pick", and why:

1. A finished feature branch should become part of `main`, and the team wants the branch visible in history.
2. A local feature branch is behind `main` and you want a linear history before review.
3. A release branch needs one urgent fix that already exists on `main`, but not the rest of `main`.
4. A local branch has three messy commits that should become one.
5. A published branch has diverged from `main`, and the team uses merge commits.
6. You accidentally committed a debug line and want it removed from your local history.

Then execute one of the safe ones in a disposable copy.

---

## 10. Break it: rebase a shared branch

In a disposable copy, imagine a branch has been pushed and someone else is using it. Rebase it anyway and try to push.

```bash
git rebase main
git push
```

The push should be rejected because the history changed.

Ask:

- What would `--force` do to the other person's clone?
- What would `--force-with-lease` check?
- Where can you find the old commit IDs?
- Why is the golden rule about shared history, not about the command itself?

Do not force-push in a real repository. This is a demonstration.

---

## Check yourself

- [ ] I rebased a local feature branch onto main.
- [ ] I resolved a rebase conflict and continued.
- [ ] I aborted a rebase safely.
- [ ] I used interactive rebase to squash commits.
- [ ] I used reword and drop.
- [ ] I cherry-picked one commit.
- [ ] I cherry-picked a range and checked it first.
- [ ] I resolved a cherry-pick conflict.
- [ ] I can choose merge, rebase, or cherry-pick deliberately.
- [ ] I can explain why rebasing shared history is dangerous.
