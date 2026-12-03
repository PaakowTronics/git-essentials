# 14 — Rebase & Cherry-Pick

Two ways to move work from one place to another.

**Rebase** replays a line of commits onto a new base. It is used to update a feature branch, tidy local history, or keep a pull request current.

**Cherry-pick** copies one specific commit onto the current branch. It is used when you need that change and not the rest of the branch.

Both rewrite commit IDs. Both can conflict. Both are easy to misuse on shared history. This lesson is about choosing deliberately.

## Rebase: replay your commits

Start with a feature branch that has moved away from main:

```bash
mkdir rebase-lab
cd rebase-lab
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

The graph has diverged:

```text
A ─── B  main
 \
  C ─── D  feature/tea
```

Rebase the feature onto main:

```bash
git switch feature/tea
git rebase main
```

Git replays `C` and `D` on top of `B`:

```text
A ─── B  main
       \
        C' ─── D'  feature/tea
```

The content is the same. The commit IDs are not. `C` and `D` are now `C'` and `D'` because their parent changed.

Check:

```bash
git log --oneline --graph --decorate --all
```

This is the main trade-off: a cleaner, linear history at the cost of rewritten commits.

## The golden rule

> Do not rebase commits that other people already have, unless the team has agreed.

If a branch is shared, rebasing it changes the IDs everyone else depends on. Their next pull will diverge, and someone will be tempted to force-push. That is how work gets lost.

A safer rule:

```text
local branch: rebase freely
published branch: ask first
main: do not rewrite
```

Lesson 17 covers force-with-lease for the narrow cases where rewriting a published branch is intentional.

## A clean rebase

If the changes do not overlap, the rebase completes without interruption.

```bash
git switch feature/tea
git rebase main
```

If Git stops, it will tell you why. Read `git status`.

## Conflict during rebase

Suppose both branches changed the same line.

```text
CONFLICT (content): Merge conflict in menu.txt
error: could not apply 4f2c1a9... Add green tea
```

Resolve the file as you did in Lesson 12. Then:

```bash
git add menu.txt
git rebase --continue
```

Git continues replaying the remaining commits. You may have to resolve more than one conflict, one commit at a time.

If you want out:

```bash
git rebase --abort
```

That returns the branch to where it was before the rebase started.

If a commit is no longer needed:

```bash
git rebase --skip
```

Use `--skip` carefully. It drops the current commit from the replay.

### A warning about ours and theirs

During a rebase, `HEAD` is the new base, not your original branch. `--ours` and `--theirs` can feel inverted compared with a merge. Read `git diff` and the commit being applied instead of choosing by label.

## Interactive rebase

Interactive rebase lets you edit a sequence of local commits:

```bash
git rebase -i HEAD~3
```

or:

```bash
git rebase -i main
```

The editor lists commits oldest first:

```text
pick 1a2b3c4 Add green tea
pick 5d6e7f8 Add ginger tea
pick 9a0b1c2 Fix typo
```

Common actions:

| Action | What it does |
|---|---|
| `pick` | keep the commit |
| `reword` | change the message |
| `edit` | stop so you can amend the commit |
| `squash` | combine into the previous commit, edit the message |
| `fixup` | combine into the previous commit, keep the previous message |
| `drop` | remove the commit |

You can reorder lines. Git replays them in the new order. That is powerful and easy to break; work on a disposable branch until you are comfortable.

### Squash example

```text
pick 1a2b3c4 Add green tea
squash 5d6e7f8 Fix tea typo
```

Git combines both into one commit and opens an editor for the final message.

### Drop example

```text
pick 1a2b3c4 Add green tea
drop 5d6e7f8 Debug print
```

The dropped commit is removed from the branch. If it was not pushed, the reflog can still find it if you change your mind.

## Rebase versus merge

| | Merge | Rebase |
|---|---|---|
| History shape | preserves both lines, adds a merge commit | linear, replays commits |
| Commit IDs | unchanged | rewritten |
| Shared branches | safe | avoid unless agreed |
| Conflict resolution | once, at the merge | possibly once per replayed commit |
| Best for | integrating finished work, public history | updating a local feature branch, tidying before review |

Neither is "better". They answer different questions. A team should choose a convention and apply it consistently.

## Cherry-pick: one commit, not a branch

Cherry-pick applies the change from one commit onto your current branch:

```bash
git switch main
git cherry-pick 4f2c1a9
```

Git creates a new commit on `main` with the same change and a new ID. The original commit stays where it was.

Use it when:

- a bug fix landed on the wrong branch and you need it on this one;
- a release branch needs one specific fix;
- you want one commit from an experiment without the rest.

Do not use it as a substitute for merging a whole feature. You will duplicate history and lose the relationship between the commits.

## Ranges and order

Multiple commits:

```bash
git cherry-pick A B C
```

A range:

```bash
git cherry-pick A..B
```

That includes commits after `A` up to and including `B`. To include `A` itself:

```bash
git cherry-pick A^..B
```

Check what you are about to copy:

```bash
git log --oneline A^..B
```

Order matters. Cherry-picking commits out of order can produce conflicts or a state that never existed on the source branch.

## Cherry-pick conflicts

A cherry-pick can conflict just like a merge or rebase.

```bash
git status
# resolve the file
git add <file>
git cherry-pick --continue
```

Or back out:

```bash
git cherry-pick --abort
```

To skip the current commit:

```bash
git cherry-pick --skip
```

### Stage without committing

```bash
git cherry-pick -n <commit>
```

`-n` applies the changes to the index and working tree without creating a commit. Useful when you want to combine several picks into one commit or edit the result first.

### Record the source

```bash
git cherry-pick -x <commit>
```

`-x` appends a line to the commit message:

```text
(cherry picked from commit 4f2c1a9...)
```

That makes the duplicate easier to trace later. It is a good default for fixes that are backported to release branches.

## When not to cherry-pick

- The commits depend on earlier commits you are not picking.
- The change belongs to a whole feature that should be merged.
- You are picking a merge commit without `-m` (cherry-picking merges needs a mainline, just like revert).
- The source branch will also be merged later; you may create duplicate changes and conflicts.

If you are unsure, compare:

```bash
git log --oneline main..feature
git diff --stat main...feature
```

and ask whether a merge or rebase is the real answer.

## Where people get stuck

**"Rebase changed my commit IDs."**
That is what rebase does. It replays commits onto a new parent. Do not rebase shared history without agreement.

**"I resolved a conflict during rebase and it stopped again."**
Each replayed commit can conflict. Resolve, `git add`, `git rebase --continue`, repeat.

**"`--ours` and `--theirs` look backwards."**
During a rebase, they refer to the new base and the commit being replayed. Read the diff instead of trusting the label.

**"I dropped the wrong commit in interactive rebase."**
If it was local, check `git reflog` (Lesson 15). If it was pushed, recovery is harder.

**"Cherry-pick created a duplicate commit."**
Yes. It copies the change, not the history. Use `-x` if you need a trace, and prefer merge/rebase when the whole branch belongs together.

**"Cherry-pick says the change is already applied."**
The target branch may already contain the same change. Inspect with `git log` and `git diff` before forcing anything.

## Commands worth remembering

| Command | Use it for |
|---|---|
| `git rebase <base>` | replay current branch onto a new base |
| `git rebase --continue` | continue after resolving a conflict |
| `git rebase --abort` | cancel the rebase |
| `git rebase --skip` | drop the current commit and continue |
| `git rebase -i HEAD~n` | edit the last n commits |
| `git rebase -i <base>` | edit commits since a base |
| `git cherry-pick <commit>` | copy one commit |
| `git cherry-pick A..B` | copy a range, excluding A |
| `git cherry-pick A^..B` | copy a range, including A |
| `git cherry-pick -n <commit>` | apply without committing |
| `git cherry-pick -x <commit>` | record the source commit |
| `git cherry-pick --continue` | continue after a conflict |
| `git cherry-pick --abort` | cancel the cherry-pick |
| `git cherry-pick --skip` | skip the current commit |
| `git log --oneline --graph` | inspect the result |

## Check yourself

- [ ] I can explain what rebase does to commit IDs.
- [ ] I can rebase a local feature branch onto main.
- [ ] I can resolve a rebase conflict and continue.
- [ ] I can abort a rebase safely.
- [ ] I can use interactive rebase to squash, reword, or drop commits.
- [ ] I can explain when rebasing shared history is dangerous.
- [ ] I can cherry-pick one commit and a range.
- [ ] I can resolve a cherry-pick conflict.
- [ ] I can explain when cherry-pick is the wrong tool.
- [ ] I can choose between merge, rebase, and cherry-pick deliberately.

## Next

Lesson 15 is the rescue lesson: reflog, detached HEAD, dangling commits, and how to recover after a bad rebase or reset.
