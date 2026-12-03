# 18 — Clone, Fetch & Pull

Cloning is how you join a project you did not start. Fetching and pulling are how you stay current after you join.

They are related, but they are not the same move. A clone creates a repository. A fetch updates your knowledge of the remote. A pull fetches and then tries to integrate.

Mix those up and you will either think nothing happened when it did, or accept a merge you did not plan.

## What clone copies

```bash
git clone <url> <directory>
```

Git creates a new directory containing:

- the repository's objects and history;
- a local branch for the remote's default branch;
- remote-tracking branches under `origin/`;
- a remote named `origin`;
- a working tree checked out at the default branch.

It does not copy:

- remote hooks or configuration;
- other people's uncommitted work;
- secrets or ignored files that were never committed.

A clone is a new repository. It shares history with the original, not a filesystem.

### Clone is not ZIP

A ZIP download gives you the current files. A clone gives you the commits, the branch structure, and a remote connection. You can investigate, branch, commit, and push without starting over.

## Make a remote worth cloning

You can use any GitHub repository, but a local bare remote keeps the practice self-contained.

```bash
mkdir clone-sync-lab
cd clone-sync-lab
git init --bare -b main origin.git

git clone origin.git seed
cd seed
git config user.name "Practice User"
git config user.email "practice@example.com"
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
printf 'Mon-Fri 08:00-17:00\n' > hours.txt
git add README.md menu.txt hours.txt
git commit -m "Add cafe files"
git push -u origin main

git switch -c feature/tea
printf 'Green tea 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add green tea"
git push -u origin feature/tea
```

The remote now has `main` and `feature/tea`.

## Your first clone

```bash
cd ..
git clone origin.git cafe
cd cafe
```

Check what you received:

```bash
git status
git remote -v
git branch -a
git log --oneline --decorate -3
```

You should see:

- a clean working tree on `main`;
- `origin` pointing at `../origin.git`;
- local `main`;
- `remotes/origin/main` and `remotes/origin/feature/tea`;
- the history from the seed repository.

`remotes/origin/feature/tea` is a remote-tracking branch. It is your local memory of where that branch was at clone time. It is not a local branch you can commit to directly.

## Orient before you edit

A clone gives you files, but not context. Before changing anything, answer:

```text
Where am I?
What branch am I on?
Is the working tree clean?
What does the README say?
What does recent history look like?
Which branches exist locally and remotely?
```

Commands:

```bash
pwd
git status
git branch --show-current
git log --oneline --graph --decorate --all
git remote -v
```

Then read the project's README and contribution instructions. A clone is not an invitation to commit on `main` immediately.

A safe first move:

```bash
git switch -c docs/fix-typo
```

## Clone a specific branch

```bash
git clone -b feature/tea origin.git tea-copy
cd tea-copy
git branch --show-current
```

That local branch tracks `origin/feature/tea`.

You can also clone normally and switch later:

```bash
git clone origin.git cafe-two
cd cafe-two
git switch feature/tea
```

Modern Git creates a local branch that tracks the remote one if the name is unambiguous.

## Shallow clones

A full clone downloads all history. On a large repository, that can be slow.

```bash
git clone --depth 1 "file://$PWD/origin.git" shallow-copy
cd shallow-copy
git log --oneline
git rev-list --count HEAD
```

A depth of 1 means only the latest commit is present. History commands stop earlier than you expect, and some operations that need old commits fail or behave differently.

Restore full history:

```bash
git fetch --unshallow
```

Git ignores `--depth` when you clone a plain local path. The `file://` form makes it use the normal transport, so the shallow behaviour is real.

Shallow clones are useful on build machines and for quick inspections. They are a poor default for development, because debugging often needs history.

## Clone is not fork

| Clone | Fork |
|---|---|
| a local copy of a repository | a new repository on the hosting platform |
| done with `git clone` | done with the platform's Fork button |
| shares history with the original | has its own remote and permissions |
| you push to a remote you have access to | you push to your fork, then open a pull request |

You clone a fork to work on it. You do not fork by cloning. Lesson 19 covers the collaboration model.

## Fetch is the quiet command

`origin/main` is a remote-tracking branch. It is your local memory of where `main` was on the remote the last time you fetched or pushed.

```bash
git fetch
```

Fetch:

- contacts the remote;
- downloads commits and refs you do not have;
- updates `origin/*` references.

Fetch does **not**:

- change your current branch;
- change your working tree;
- merge anything;
- rebase anything.

After a fetch, your files can be unchanged while `origin/main` is several commits ahead. That is normal.

Check:

```bash
git status
git log --oneline HEAD..origin/main
git diff --stat HEAD...origin/main
```

The first tells you whether you are behind. The second lists the commits you do not have. The third summarises the content difference.

## Pull is fetch plus a decision

`git pull` is:

```text
git fetch
+ integrate origin/<current-branch> into the current branch
```

The integration can be a fast-forward, a merge commit, or a rebase. Which one happens depends on the branches and your configuration.

That is why a blind pull is risky. You are delegating a history decision to a default.

Modern Git often refuses to guess when branches have diverged:

```text
hint: You have divergent branches and need to specify how to reconcile them.
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
```

That refusal is good. It stops a merge commit or rebase from happening just because you typed `git pull` out of habit.

## The safe default: `--ff-only`

```bash
git pull --ff-only
```

This succeeds when your branch is behind and can fast-forward. It refuses when both sides have commits.

```text
fatal: Not possible to fast-forward, aborting.
```

The refusal tells you to investigate instead of accepting a merge commit you did not plan.

For a beginner, `--ff-only` is a good habit. It makes divergence visible.

## When the branches have diverged

Divergence means:

- you have commits the remote does not;
- the remote has commits you do not.

`git status` says something like:

```text
Your branch and 'origin/main' have diverged,
and have 1 and 2 different commits each, respectively.
```

You have two legitimate choices.

### Merge

```bash
git fetch
git merge origin/main
```

This creates a merge commit if both sides moved. It preserves both lines.

### Rebase

```bash
git fetch
git rebase origin/main
```

This replays your local commits on top of the remote branch. It produces a linear history and new commit IDs.

Lesson 14 covers rebase properly. The important point here is that **you** choose the strategy, not an unexamined default.

Inspection before either:

```bash
git log --oneline --left-right main...origin/main
```

The `<` side is yours. The `>` side is theirs. Read both before deciding.

## Configuring a default

Merge on pull:

```bash
git config pull.rebase false
```

Rebase on pull:

```bash
git config pull.rebase true
```

Fast-forward only:

```bash
git config pull.ff only
```

Use `--global` for every repository, or local config if the repository has its own convention.

Do not set a default just to silence the warning. Understand which history shape the team expects.

## Pulling with uncommitted changes

Git may refuse:

```text
error: Your local changes to the following files would be overwritten by merge
```

Or it may carry the changes if they do not conflict. Both outcomes are confusing if you were not paying attention.

The habit:

```bash
git status --short
```

before any pull. If the output is not empty, commit or stash first.

If a pull starts and you regret it:

- a conflicted merge can be aborted with `git merge --abort`;
- a conflicted rebase can be aborted with `git rebase --abort`;
- a completed merge needs a revert, not an abort.

`git status` tells you which operation is in progress.

## Pruning stale branches

When someone deletes a remote branch, your `origin/that-branch` reference can linger. Fetch does not remove it by default.

```bash
git fetch --prune
```

or:

```bash
git remote prune origin
```

Now `git branch -a` stops showing the dead remote branch.

`--prune` only removes remote-tracking refs. It does not delete your local branches. Local cleanup is still `git branch -d`.

## A routine that avoids surprises

Before starting work:

```bash
git fetch --prune
git status
git log --oneline HEAD..origin/main
```

If you are behind and have no local commits:

```bash
git pull --ff-only
```

If you have local commits and the remote moved:

```bash
git fetch
git log --oneline --left-right main...origin/main
git diff --stat main...origin/main
# then choose merge or rebase deliberately
```

After integrating:

```bash
git status
git log --oneline --graph --decorate -10
```

The point is not to memorise a ritual. It is to know which two histories you are combining before you combine them.

## Where people get stuck

**"I cloned, so I can push."**
A clone gives you history and a remote link. It does not give you write permission. Authentication and authorization are separate (Lesson 16).

**"The clone does not have my branch."**
Remote-tracking branches appear under `origin/`. Use `git branch -a`, then `git switch <branch>` to create a local tracking branch.

**"I fetched, but my files did not change."**
Correct. Fetch updates `origin/*`, not your branch or working tree. You still need to merge, rebase, or pull.

**"I pulled and got a merge commit I did not want."**
Your branch had diverged and the configuration allowed a merge. Use `--ff-only` or inspect before pulling.

**"`git pull` says I need to specify a strategy."**
Git is refusing to guess. Choose merge, rebase, or fast-forward-only, and set the config or pass a flag.

**"The shallow clone cannot show old commits."**
That is what shallow means. Run `git fetch --unshallow` if the remote allows it.

**"The remote branch is gone but I still see it."**
Fetch with `--prune`. Your local branch is separate; delete it with `git branch -d` if it is merged.

**"Can I recover a force-pushed remote branch?"**
Sometimes. Check your local reflog, other clones, and the hosting platform's history. There is no guaranteed remote reflog.

## Commands worth remembering

| Command | Use it for |
|---|---|
| `git clone <url>` | clone into a directory named after the repository |
| `git clone <url> <dir>` | clone into a specific directory |
| `git clone -b <branch> <url>` | clone and check out a branch |
| `git clone --depth 1 <url>` | shallow clone |
| `git fetch --unshallow` | restore full history |
| `git remote -v` | inspect the clone's remote |
| `git branch -a` | see local and remote-tracking branches |
| `git switch <branch>` | create a local branch from a remote-tracking one |
| `git fetch` | update remote-tracking refs only |
| `git fetch --all --prune` | update all remotes and remove stale refs |
| `git status` | see ahead/behind information |
| `git log HEAD..origin/main` | commits on the remote you do not have |
| `git diff HEAD...origin/main` | content difference since divergence |
| `git pull --ff-only` | update only when a fast-forward is possible |
| `git pull --no-rebase` | fetch and merge |
| `git pull --rebase` | fetch and rebase |
| `git merge origin/main` | integrate after a fetch |
| `git rebase origin/main` | replay local commits after a fetch |

## Check yourself

- [ ] I can explain why a clone is not a ZIP download.
- [ ] I can clone a repository and inspect its remote.
- [ ] I can see local and remote-tracking branches.
- [ ] I can create a local branch from a remote one.
- [ ] I can clone a specific branch.
- [ ] I can explain the trade-off of a shallow clone.
- [ ] I can explain what fetch changes and what it does not.
- [ ] I can inspect `origin/main` before integrating.
- [ ] I can use `--ff-only` safely.
- [ ] I can recognise divergence and choose merge or rebase deliberately.
- [ ] I can prune stale remote-tracking branches.
- [ ] I check for uncommitted changes before pulling.

## Lab

[Lab 08 — Two Developers](../labs/08-two-clone-lab/README.md) turns cloning and syncing into a two-person exercise.

## Next

Lesson 19 moves from syncing with a remote to several people working together: forks, pull requests, reviews, permissions, and the social side of Git.
