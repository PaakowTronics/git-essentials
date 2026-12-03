# 10 — Branches

One line of history is not enough.

You are halfway through a menu redesign when a customer reports a serious bug in the current release. You cannot ship the half-finished redesign just to fix the bug, and you cannot mix the redesign into the fix. You need two lines of work that share a past but do not contaminate each other.

That is what a branch is for.

## A branch is a pointer

A branch is a movable name pointing at a commit. It is not a folder, not a copy, and not a separate repository.

```text
A ─── B ─── C
              ▲
             main
              ▲
             HEAD
```

- `main` points at commit `C`.
- `HEAD` points at `main`.
- The working tree shows the snapshot at `C`.

Create a branch:

```bash
git switch -c feature/menu
```

```text
A ─── B ─── C
              ▲
        main  feature/menu
              ▲
             HEAD
```

Nothing was copied. A new name points at the same commit.

Commit on the new branch:

```text
A ─── B ─── C  main
             \
              D  feature/menu ▲ HEAD
```

`main` stays at `C`. `feature/menu` moves to `D`. The two lines can now evolve separately.

> A branch is a label that moves when you commit.

That is why creating a branch is instant even in a large repository. Git writes a reference, not a copy of your files.

## HEAD is where you are

`HEAD` is your current position. Usually it points at a branch:

```text
HEAD → main → commit C
```

When you commit, the branch moves and `HEAD` goes with it:

```text
HEAD → main → commit D
```

Check where you are:

```bash
git branch --show-current
git status
```

The first line of `git status` names the current branch.

`HEAD` can also point directly at a commit. That is detached HEAD, covered later in this lesson.

## See the map

Start with a small repository:

```bash
mkdir branch-lab
cd branch-lab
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

You are on `fix/price`. List the branches:

```bash
git branch
```

```text
  feature/tea
* fix/price
  main
```

The `*` is the current branch. More detail:

```bash
git branch -v
```

```text
  feature/tea 4b2a1c9 Add green tea
* fix/price  7c3d2a1 Raise coffee price
  main       8a1f0e2 Add cafe files
```

Each line shows the branch, its latest commit, and the subject. This is often enough to find where you left work.

Two filters matter when cleaning up:

```bash
git branch --merged
git branch --no-merged
```

`--merged` lists branches already contained in your current branch. `--no-merged` lists branches with work you have not integrated. Run them from `main` when deciding what is safe to delete.

## Create and switch

Create a branch and switch to it:

```bash
git switch -c feature/lunch
```

Create without switching:

```bash
git branch experiment/pricing
```

Switch to an existing branch:

```bash
git switch main
```

Return to the previous branch:

```bash
git switch -
```

The `-` is useful when you are bouncing between two lines of work.

### Choose the start point

By default, a new branch starts at your current commit.

You can start it somewhere else:

```bash
git switch -c hotfix/price main
git switch -c review/old-menu 8a1f0e2
```

The pattern is:

```text
git switch -c <new-branch> <start-point>
```

If you only give a name, the start point is `HEAD`. That is convenient, and also how people branch from the wrong place. Check `git branch --show-current` first if you are not certain.

## Watch the working tree change

Switch to the tea branch:

```bash
git switch feature/tea
cat menu.txt
```

`Green tea` is back.

Switch to main:

```bash
git switch main
cat menu.txt
```

It is gone.

The file did not change by magic. Git checked out a different snapshot of the same path. Each branch has its own commit history, and switching changes which history you are looking at.

## Diverge

`feature/tea` and `fix/price` now have different commits. They share the initial commit, then split:

```bash
git log --oneline --graph --decorate --all
```

```text
* 7c3d2a1 (HEAD -> fix/price) Raise coffee price
| * 4b2a1c9 (feature/tea) Add green tea
|/
* 8a1f0e2 (main) Add cafe files
```

Neither branch contains the other's work. `main` contains neither. This is normal. Integrating them is Lesson 11.

Branches give you:

- **isolation**: unfinished work does not contaminate a stable line;
- **parallel work**: two features can progress without blocking each other;
- **experiments**: try an idea without committing to it;
- **review**: a branch is a natural unit for a pull request;
- **recovery**: a mistaken line can be abandoned without rewriting main.

## Compare before you integrate or delete

When two branches diverge, `git log` answers "what commits are on one side?"

```bash
git log --oneline main..feature/tea
```

That reads: commits reachable from `feature/tea` but not from `main`.

The reverse:

```bash
git log --oneline feature/tea..main
```

For the content difference:

```bash
git diff --stat main...feature/tea
git diff main...feature/tea
```

Three dots compares the merge base to the feature tip. It answers "what did this branch change since it diverged?" That is usually the review question. Two dots compares the two tips directly, which can include deletions of work that only exists on the other branch. Lesson 08 covered the distinction.

A useful pre-merge routine:

```bash
git switch main
git log --oneline main..feature/tea
git diff --stat main...feature/tea
```

If the commit list or the diff surprises you, stop and investigate. Integrating is easier before you start than after.

## Rename

Rename the current branch:

```bash
git branch -m feature/menu
```

Rename another branch:

```bash
git branch -m old-name new-name
```

The commit does not move. Only the label changes.

The common real-world case is a repository created with `master` when the team uses `main`:

```bash
git branch -M main
```

Capital `-M` force-renames. Use it deliberately, especially if `main` already exists.

## Uncommitted work and switching

Uncommitted changes belong to the working tree, not to a branch.

If you switch while you have changes, Git tries to carry them across. That can be convenient, or it can refuse:

```text
error: Your local changes to the following files would be overwritten by checkout
```

Safe habit:

```text
git status --short
```

before switching. If the output is not empty, commit or stash the work first. Stash is Lesson 13.

Do not force a switch and lose track of unfinished work.

## Delete: read the warning

A merged branch is safe to remove:

```bash
git switch main
git branch -d feature/tea
```

Git refuses if the branch contains commits that are not merged into your current branch:

```text
error: the branch 'feature/tea' is not fully merged
```

That refusal is a guard. It asks: do you know this branch contains work that is not on `main`?

If the work is finished elsewhere, or you are discarding it on purpose:

```bash
git branch -D feature/tea
```

Capital `-D` deletes even when unmerged. Treat it like `rm -rf`: occasionally necessary, never reflexive.

If you force-delete and immediately regret it, stop. Lesson 15 shows how the reflog can still find the commit.

## Detached HEAD

You may see advice like this:

```bash
git checkout 8a1f0e2
```

That puts you in detached HEAD state: `HEAD` points directly at a commit instead of a branch.

```text
HEAD → 8a1f0e2
```

It is useful for inspecting an old version. It is a bad place to make a normal commit, because no branch moves with you. If you commit there, you must create a branch to keep the work.

Modern equivalent:

```bash
git switch --detach 8a1f0e2
```

If `git status` says `HEAD detached at ...`, do not panic. Look around, then return:

```bash
git switch main
```

If you committed while detached, create a branch before leaving:

```bash
git switch -c rescue/detached
```

Lesson 15 covers recovery properly.

## Default branch naming

Repositories usually have one primary branch. Common names:

- `main`;
- `master`;
- `trunk`;
- `develop`.

`main` is the modern default on GitHub and many teams. `master` is the historical default and still appears in older repositories and tutorials. Neither is technically special; it is a convention.

Set the default for new repositories:

```bash
git config --global init.defaultBranch main
```

Create a repository with a specific branch:

```bash
git init -b main
```

Rename the current branch:

```bash
git branch -M main
```

Check what you actually have:

```bash
git branch --show-current
git branch -a
```

Do not assume `main` exists. Read the repository.

## Branch names are communication

A branch name should tell a teammate what the line of work is for.

Useful patterns:

```text
feature/customer-search
fix/login-timeout
docs/install-guide
release/1.4
hotfix/payment-error
experiment/new-pricing
```

Guidelines:

- short but specific;
- one purpose per branch;
- lowercase with hyphens;
- use the team's prefix convention;
- avoid spaces and vague names such as `test`, `new`, or `work`.

A branch is not a person. `feature/login` means the login feature line, not "Alice's branch".

## Keep branches short-lived

Good branches are focused and short-lived. Merge or abandon them before they drift too far from `main`.

A branch is not a backup. If you need a permanent marker, use a tag or a deliberately named remote branch. A branch with no purpose becomes a name nobody dares delete.

## The old `checkout` commands

Older tutorials and teammates will use `git checkout`. You do not need to learn it as a new skill, but you should recognise it.

| Old command | Modern equivalent |
|---|---|
| `git checkout <branch>` | `git switch <branch>` |
| `git checkout -b <branch>` | `git switch -c <branch>` |
| `git checkout -- <file>` | `git restore <file>` |
| `git checkout <commit> -- <file>` | `git restore --source=<commit> <file>` |
| `git checkout <commit>` | `git switch --detach <commit>` |

`checkout` did two jobs: switching branches and restoring files. Git split it into `switch` and `restore` so the intent is clear. Both still work.

## A workflow that holds up

For a small change:

```bash
git switch main
git switch -c fix/login-timeout

# edit, stage and commit

git switch main
git log --oneline main..fix/login-timeout
git diff --stat main...fix/login-timeout
git merge fix/login-timeout
git branch -d fix/login-timeout
```

The important parts are not the exact commands. They are:

1. start from the branch you actually want to build on;
2. keep one purpose per branch;
3. compare before integrating;
4. delete the branch after it is merged.

Merging is next.

## Where people get stuck

**"I created a branch but my changes are on main."**
You probably committed before switching. Check `git log --oneline --graph --all` and see which branch points at the commit.

**"`git branch` does not show my remote branch."**
`git branch` lists local branches. Use `-a` after a clone or fetch.

**"`git switch` says the branch does not exist."**
Check the spelling and whether it is only a remote-tracking branch. `git branch -a` shows both.

**"`git branch -d` refuses."**
The branch has unmerged commits. Compare it with `git log main..branch`. Do not reach for `-D` until you know what you are deleting.

**"I am in detached HEAD."**
You checked out a commit, not a branch. `git switch main` gets you back. If you committed while detached, create a branch at that commit before leaving.

**"Switching branches changed files I did not edit."**
That is the point. Each branch checks out a different snapshot. Your edits were committed, carried across, or left behind as uncommitted changes. Check `git status`.

## Commands worth remembering

| Command | Use it for |
|---|---|
| `git branch` | list local branches |
| `git branch -v` | list branches with latest commit |
| `git branch -a` | include remote-tracking branches |
| `git branch --merged` | branches already integrated |
| `git branch --no-merged` | branches with work outside the current branch |
| `git switch <branch>` | move to a branch |
| `git switch -` | return to the previous branch |
| `git switch -c <branch>` | create and switch |
| `git switch -c <branch> <start>` | create from a specific commit |
| `git branch -m <new>` | rename the current branch |
| `git branch -m <old> <new>` | rename another branch |
| `git branch -d <branch>` | delete a merged branch |
| `git branch -D <branch>` | force-delete an unmerged branch |
| `git log --oneline A..B` | commits on B but not A |
| `git diff --stat A...B` | changes on B since it diverged from A |
| `git switch --detach <commit>` | inspect a commit without a branch |
| `git config --global init.defaultBranch main` | default name for new repositories |

## Check yourself

- [ ] I explained that a branch is a pointer, not a copy.
- [ ] I explained `HEAD` and the current branch.
- [ ] I can read `git branch`, `-v`, `--merged`, and `--no-merged`.
- [ ] I can create a branch from `main` and from an older commit.
- [ ] I can switch and return with `git switch -`.
- [ ] I observed the working tree change on switch.
- [ ] I created two diverging branches and drew the graph.
- [ ] I can compare branches with `git log A..B` and `git diff A...B`.
- [ ] I can explain `-d` versus `-D`.
- [ ] I handled uncommitted work before switching.
- [ ] I can recognise and leave detached HEAD.
- [ ] I can translate the common `checkout` forms.
- [ ] I explained `main` versus `master`.
- [ ] I chose a clear branch name for a real task.

## Lab

[Lab 05 — Branch Investigation](../labs/05-branches-lab/README.md) gives you three branches to inspect and draw.

## Next

Lesson 11 is about bringing a finished branch back into `main`, and what a merge commit actually represents.
