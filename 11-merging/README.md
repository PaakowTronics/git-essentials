# 11 — Bringing Work Together: Merging

Merging is the point where Git stops feeling like a solo tool.

You have a branch with work on it. `main` has moved on without you, or maybe it hasn't moved at all. Either way, you now have to decide how two lines of history become one.

Git calls that decision a merge. Most merges are quiet. A few ask you to settle a disagreement. This lesson covers both.

## Before you merge, look

Merging is easier to undo before it starts than after it finishes.

Three checks first:

```bash
git status --short
git branch --show-current
git log --oneline --graph --decorate --all
```

You want:

- a clean working tree, or at least no surprise edits;
- to be standing on the branch that should receive the work;
- a clear picture of where the two branches split.

The direction matters more than beginners expect. To bring `feature/tea` into `main`, you stand on `main` and merge the feature:

```bash
git switch main
git merge feature/tea
```

If you stand on `feature/tea` and merge `main`, you do the opposite: main's work comes into the feature branch. That is sometimes useful, but it is not the usual "finish the feature" move.

A useful preview:

```bash
git log --oneline main..feature/tea
git diff --stat main...feature/tea
```

That tells you which commits and files are about to arrive. If either output surprises you, stop and investigate.

---

## Fast-forward: main has not moved

Set up a small repository:

```bash
mkdir cafe-merge
cd cafe-merge
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add README.md menu.txt
git commit -m "Add cafe files"
```

Create a branch and add tea:

```bash
git switch -c feature/tea
printf 'Green tea 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add green tea"
```

Now bring it into `main`:

```bash
git switch main
git merge feature/tea
```

Git says something like:

```text
Updating 8a1f0e2..4b2a1c9
Fast-forward
 menu.txt | 1 +
 1 file changed, 1 insertion(+)
```

This is a **fast-forward**. `main` had not moved since the branch was created, so Git simply moved the `main` pointer forward to the feature commit.

```text
before:

A ─── B  main
      \
       C  feature/tea

after:

A ─── B ─── C  main, feature/tea
```

No merge commit was created. Nothing was combined, because there was nothing to reconcile. The feature commits are now part of main's history.

That is why fast-forward merges are common on small, short-lived branches. It is also why some teams force a merge commit anyway, which we will get to.

---

## Three-way: both sides moved

A fast-forward only happens when the target branch has no new commits.

Real projects are rarely that tidy. Create a feature branch, and meanwhile main gets a hotfix:

```bash
git switch -c feature/lunch
printf 'Sandwich 6.00\n' >> menu.txt
git add menu.txt
git commit -m "Add lunch sandwich"

git switch main
printf '# The Mountain Cafe\n' > README.md
git add README.md
git commit -m "Rename cafe in README"
```

Now merge:

```bash
git merge feature/lunch
```

Git opens an editor for a merge commit message, usually:

```text
Merge branch 'feature/lunch'

# Please enter a commit message...
```

Save and close the editor. In many terminals, `:wq` in Vim does it. If your editor is Nano, `Ctrl+O`, Enter, then `Ctrl+X`.

The result:

```text
*   e3b1c7a (HEAD -> main) Merge branch 'feature/lunch'
|\
| * a2d4f60 (feature/lunch) Add lunch sandwich
* | c9e8b21 Rename cafe in README
|/
* 8a1f0e2 Add cafe files
```

This is a **three-way merge**. Git compared:

- the common ancestor (`8a1f0e2`);
- the tip of `main`;
- the tip of `feature/lunch`.

Because the changes touched different lines, Git combined them automatically and recorded the result in a merge commit.

That merge commit has **two parents**. It is the only kind of ordinary commit with more than one. Its snapshot contains both sides of the work.

Check the parents if you are curious:

```bash
git show --no-patch --pretty=raw HEAD
```

The `parent` lines are the evidence.

---

## A merge commit is a decision, not a copy

It helps to stop thinking of a merge commit as "a commit containing both branches". It contains a snapshot, like every commit. What makes it special is that it records two parents.

That is why history after a merge is a graph, not a line:

```text
A ─── B ─── C ─── M
      \         /
       D ──────
```

`M` says: "the state after these two lines were integrated". Later, Git can use that information to answer questions about what came from where.

A fast-forward does not create `M`. It just moves a pointer along an existing line. Neither approach is universally better; they answer different questions about history.

---

## Forcing a merge commit with `--no-ff`

Sometimes a fast-forward is possible, but you want a visible record that a branch existed.

```bash
git switch main
git switch -c feature/docs
printf 'Opening hours\n' >> README.md
git add README.md
git commit -m "Document opening hours"

git switch main
git merge --no-ff feature/docs
```

Even though `main` could have fast-forwarded, Git creates a merge commit:

```text
*   b7c2a10 (HEAD -> main) Merge branch 'feature/docs'
|\
| * 5d9e3f1 (feature/docs) Document opening hours
|/
* e3b1c7a Merge branch 'feature/lunch'
```

Teams use `--no-ff` when they want each feature branch to remain visible as a unit. It also makes reverting an entire feature easier, because the merge commit groups the work.

The cost is a busier graph. On a tiny documentation change, that may be more ceremony than you need.

---

## Refusing anything but fast-forward

The opposite preference is also valid:

```bash
git merge --ff-only feature/docs
```

If a fast-forward is possible, it proceeds. If the branches have diverged, it refuses:

```text
fatal: Not possible to fast-forward, aborting.
```

That refusal is useful when your workflow says "main must stay linear". You then rebase or integrate deliberately instead of accepting a merge commit by accident.

So there are three useful behaviours:

| Command | Behaviour |
|---|---|
| `git merge feature` | fast-forward when possible, otherwise create a merge commit |
| `git merge --no-ff feature` | always create a merge commit |
| `git merge --ff-only feature` | only move the pointer; refuse if a merge commit would be needed |

Pick one per team, not per mood. Consistency makes the graph readable.

---

## When Git needs help

A conflict happens when both branches changed the same part of the same file in different ways. Git stops and asks you to decide.

You will see something like:

```text
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
Automatic merge failed; fix conflicts and then commit the result.
```

The working tree now contains conflict markers:

```text
<<<<<<< HEAD
Coffee 3.00
=======
Coffee 3.50
>>>>>>> feature/price
```

Git is not broken. It is refusing to guess which price is correct.

Full resolution is Lesson 12. For now, learn the safe exit:

```bash
git merge --abort
```

That returns the repository to the state before the merge started. It is the right move when you realise you merged the wrong branch, or when you are not ready to decide.

Do not "resolve" a conflict by deleting the markers and hoping. Read both sides, decide what the final content should be, then test it.

---

## After the merge

If the merge succeeded:

```bash
git log --oneline --graph --decorate --all
git status --short
```

The working tree should be clean. The graph should show the integration.

The feature branch still exists. It is now merged, so it is safe to delete:

```bash
git branch -d feature/tea
git branch --merged
```

If `git branch -d` refuses, the branch has work that is not on your current branch. Do not reach for `-D` until you have checked `git log main..<branch>` and know what you are discarding.

---

## Merge versus rebase, in one paragraph

A merge keeps both lines and records where they joined. A rebase moves your commits so they appear to have happened after the other branch, producing a straight line. Merges preserve the literal history of parallel work; rebases produce a cleaner-looking history at the cost of rewriting commit IDs. Lesson 14 covers rebase properly. For now, remember that both are integration strategies, and neither is a substitute for understanding the two branches.

---

## Where people get stuck

**"I merged but main did not change."**
Check which branch you were on. `git branch --show-current` should have been `main`. If you merged main into the feature, the feature moved, not main.

**"The merge created a commit I did not write."**
That is the merge commit. Git wrote it to record the integration. You can accept the default message or provide your own with `-m`.

**"Fast-forward lost my branch history."**
No commits were lost. The branch label moved forward along the same line. If you need the branch to remain visible as a unit, use `--no-ff` next time.

**"Git says there is a conflict, so I deleted the markers."**
Deleting the markers is not resolving the conflict. You still have to choose and verify the final content. Lesson 12.

**"I merged the wrong branch."**
If the merge is still in progress, `git merge --abort`. If it already completed, you may need to revert the merge commit. Do not rewrite shared history without thinking.

**"I merged with uncommitted changes."**
Git usually refuses if the merge would overwrite them. Commit or stash first. A clean `git status` before merging avoids most surprises.

---

## Commands worth remembering

| Command | Use it for |
|---|---|
| `git merge <branch>` | integrate a branch into the current one |
| `git merge --no-ff <branch>` | always record a merge commit |
| `git merge --ff-only <branch>` | refuse anything that is not a fast-forward |
| `git merge --abort` | cancel an in-progress conflicted merge |
| `git merge-base A B` | find the common ancestor |
| `git log --oneline A..B` | commits on B but not A |
| `git diff --stat A...B` | changes on B since divergence |
| `git log --oneline --graph --decorate --all` | see the integration |
| `git show --no-patch --pretty=raw <merge>` | inspect a merge's parents |
| `git branch -d <branch>` | delete a merged branch |
| `git branch --merged` | list branches already integrated |

---

## Check yourself

- [ ] I can explain the difference between fast-forward and three-way merge.
- [ ] I know which branch to stand on before merging.
- [ ] I can preview a merge with `log` and `diff`.
- [ ] I can force a merge commit with `--no-ff`.
- [ ] I can refuse a non-fast-forward with `--ff-only`.
- [ ] I can read a merge commit's two parents.
- [ ] I can abort a conflicted merge safely.
- [ ] I can delete a merged branch and explain why `-d` refuses an unmerged one.
- [ ] I can explain when merge is a better fit than rebase.

---

## Next

Lesson 16 moves from local Git to GitHub: accounts, identity, authentication, and the difference between "I can log in" and "I can push to this repository".
