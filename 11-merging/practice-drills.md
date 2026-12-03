# 11 — Bringing Work Together: Merging — Practice Drills

## Set up once

```bash
mkdir merge-drills
cd merge-drills
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add README.md menu.txt
git commit -m "Add cafe files"
```

The exercises build on each other. If a merge goes wrong in a way you did not intend, `git merge --abort` is your first move. If the repository gets too tangled, start again with this setup. That is not failure; it is practice.

---

## 1. The easy merge

Make a branch and add tea:

```bash
git switch -c feature/tea
printf 'Green tea 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add green tea"

git switch main
git merge feature/tea
```

Before you look at the output, predict:

- Will Git create a merge commit?
- Which commit will `main` point to afterwards?

Check:

```bash
git log --oneline --graph --decorate --all
git status --short
```

You should see a straight line with no merge commit. This is a fast-forward.

Answer:

- Why was no merge commit necessary?
- Where did `feature/tea` point before the merge?
- Where does it point now?

---

## 2. The merge that needs a commit

Create a lunch branch:

```bash
git switch -c feature/lunch
printf 'Sandwich 6.00\n' >> menu.txt
git add menu.txt
git commit -m "Add lunch sandwich"
```

Now move `main` without touching the lunch branch:

```bash
git switch main
printf '# The Mountain Cafe\n' > README.md
git add README.md
git commit -m "Rename cafe in README"
```

Merge, telling Git not to open an editor:

```bash
git merge --no-edit feature/lunch
```

Check:

```bash
git log --oneline --graph --decorate --all
git show --no-patch --pretty=raw HEAD
```

Answer:

- How many parents does the new commit have?
- Which commit was the common ancestor?
- Did Git need a human decision? Why not?

`--no-edit` accepts the default merge message. Without it, Git opens your editor so you can write your own.

---

## 3. Force a visible merge commit

Create a tiny documentation branch:

```bash
git switch main
git switch -c feature/docs
printf 'Opening hours\n' >> README.md
git add README.md
git commit -m "Document opening hours"

git switch main
git merge --no-ff --no-edit feature/docs
```

`main` could have fast-forwarded here. It did not, because `--no-ff` says "record the branch as a unit".

Compare the graph with the previous exercise:

```bash
git log --oneline --graph --decorate --all
```

Answer:

- What did `--no-ff` add?
- When would that extra commit be useful?
- When would it be noise?

---

## 4. Refuse a merge that is not fast-forward

Create divergence on purpose:

```bash
git switch main
git switch -c feature/hours
printf 'Mon-Sat 08:00-17:00\n' > hours.txt
git add hours.txt
git commit -m "Open on Saturdays"

git switch main
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price"
```

Now try:

```bash
git merge --ff-only feature/hours
```

Git should refuse because both branches moved. Read the message.

Then merge normally:

```bash
git merge --no-edit feature/hours
```

Check the graph. You now have a merge commit where `--ff-only` would not allow one.

Answer:

- What does `--ff-only` protect?
- Why would a team choose it?
- What did you have to do instead?

---

## 5. Merge in the wrong direction

Create a branch and move both sides:

```bash
git switch main
git switch -c feature/promo
printf 'Promo: free cookie\n' >> README.md
git add README.md
git commit -m "Add promo note"

git switch main
printf 'Coffee 3.20\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price again"
```

Now stand on the feature branch and merge main:

```bash
git switch feature/promo
git merge --no-edit main
```

Check:

```bash
git log --oneline --graph --decorate --all
```

Answer:

- Which branch moved?
- Did `main` receive the promo note?
- What would you have done to bring the promo into main?

Then do it the other way:

```bash
git switch main
git merge --no-edit feature/promo
```

Now both lines contain both changes. Notice how the graph grows. This is why direction matters.

---

## 6. Cause a conflict, then back out

Create two branches that edit the same line differently.

```bash
git switch main
git switch -c feature/price-3
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 3.00"

git switch main
printf 'Coffee 3.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 3.50"
```

Merge:

```bash
git merge feature/price-3
```

Git stops with a conflict. Do not edit anything yet. Inspect:

```bash
git status
git diff
```

You should see markers such as:

```text
<<<<<<< HEAD
Coffee 3.50
=======
Coffee 3.00
>>>>>>> feature/price-3
```

Now back out:

```bash
git merge --abort
git status --short
git log --oneline --graph --decorate --all
```

Answer:

- Did the abort change either branch's commits?
- Which side was `HEAD` during the conflict?
- Why is deleting the markers not enough to resolve it?

Lesson 12 resolves this properly. The point here is knowing how to retreat.

---

## 7. Delete what is merged, keep what is not

Check which branches are safe:

```bash
git switch main
git branch --merged
git branch --no-merged
```

Delete the merged feature branches:

```bash
git branch -d feature/tea feature/lunch feature/docs feature/hours feature/promo
```

Now try the conflicting one:

```bash
git branch -d feature/price-3
```

Git refuses because `feature/price-3` has an unmerged commit. Confirm:

```bash
git log --oneline main..feature/price-3
```

Do not force-delete yet. The next exercise asks you to decide what to do with it.

---

## 8. Decide the fate of the unmerged branch

You have one branch left with a conflicting price change.

Two valid choices:

1. **Keep it** for Lesson 12, where you resolve the conflict properly.
2. **Discard it**, because the price decision has already been made on main.

If you keep it, write down why. If you discard it:

```bash
git branch -D feature/price-3
git log --all --oneline
```

Then check the reflog:

```bash
git reflog
```

Find the deleted commit. Explain why `-D` removed the name but did not necessarily destroy the commit.

There is no single correct answer here. The point is to make the decision consciously.

---

## 9. Merge with uncommitted changes

Start from a clean `main` and create a branch:

```bash
git switch main
git switch -c feature/contact
printf 'Contact: hello@example.com\n' >> README.md
git add README.md
git commit -m "Add contact details"
```

Return to main and leave an uncommitted edit in the same file:

```bash
git switch main
printf 'Temporary edit\n' >> README.md
git merge feature/contact
```

Read what Git says. Depending on the content, it may refuse or carry the change. If it refuses, commit or discard your edit first.

Clean up:

```bash
git merge --abort
git restore README.md
git status --short
```

The habit: `git status --short` before a merge. A clean tree removes a whole class of surprises.

---

## Boss: integrate two features

You have a repository with several branches, some merged, some not. The goal is a clean `main` and a short branch list.

Your task:

1. Inspect the graph and decide which branches belong on `main`.
2. Preview each merge with `git log main..<branch>` and `git diff --stat main...<branch>`.
3. Merge the safe ones.
4. Delete branches only after they are merged.
5. Leave or discard the conflicting price branch deliberately.
6. Prove the final state with `git log --oneline --graph --decorate --all` and `git branch`.

Write the plan before typing. A good plan looks like:

```text
Merge: <branch> because <reason>
Merge: <branch> because <reason>
Delete: <branch> because already merged
Leave: <branch> because it needs conflict resolution
```

Do not use `git merge` as a way to make the graph look clean. The graph should reflect decisions you can explain.

---

## Break it on purpose

Make a merge commit, then try to undo it with `git reset --hard HEAD~1` in a disposable copy.

Ask:

- What happened to the branch that was merged?
- Was its commit deleted?
- Could you find it with the reflog?
- Why is reverting a merge different from resetting one?

Do not do this in a repository you care about. Lesson 09 covers reset and revert properly; this is just to see why "undo the merge" is not as simple as it sounds.

---

## Check yourself

- [ ] I completed a fast-forward merge.
- [ ] I completed a three-way merge.
- [ ] I explained why the three-way merge needed a merge commit.
- [ ] I forced a merge commit with `--no-ff`.
- [ ] I refused a non-fast-forward with `--ff-only`.
- [ ] I merged in the wrong direction and corrected it.
- [ ] I caused a conflict, inspected it, and aborted.
- [ ] I deleted merged branches and respected the refusal on an unmerged one.
- [ ] I made a deliberate decision about the unmerged branch.
- [ ] I can read a merge graph without guessing.
