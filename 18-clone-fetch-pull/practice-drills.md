# 18 — Clone, Fetch & Pull — Practice Drills

## Set up a project and two developers

```bash
mkdir clone-sync-drills
cd clone-sync-drills
git init --bare -b main origin.git

git clone origin.git seed
cd seed
git config user.name "Seed"
git config user.email "seed@example.com"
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

cd ..
git clone origin.git dev-a
cd dev-a
git config user.name "Developer A"
git config user.email "a@example.com"

cd ..
git clone origin.git dev-b
cd dev-b
git config user.name "Developer B"
git config user.email "b@example.com"
```

Three things will get confused in this lesson:

```text
your branch      main
your memory      origin/main
the real remote  the bare repository
```

Fetch updates the middle one. Pull tries to update the first one.

---

## 1. Clone and orient

From `clone-sync-drills`, make a fresh clone:

```bash
git clone origin.git cafe
cd cafe
```

Before running anything else, answer:

- What branch are you on?
- Is the working tree clean?
- What remote do you have?
- Which branches exist locally?
- Which exist only as remote-tracking refs?

Check:

```bash
git status
git branch --show-current
git remote -v
git branch -a
git log --oneline --decorate -4
```

You should be on `main`, clean, with `origin` and both `origin/main` and `origin/feature/tea` visible.

Answer:

- What is the difference between `feature/tea` and `origin/feature/tea`?
- Why can you not commit directly to `origin/feature/tea`?

---

## 2. Clone a specific branch

From `clone-sync-drills`:

```bash
git clone -b feature/tea origin.git tea-copy
cd tea-copy
git branch --show-current
git status
```

Answer:

- Which branch is checked out?
- Which remote branch does it track?
- Does `main` exist locally? Check with `git branch`.

Create a local `main` if you want it:

```bash
git switch main
git branch -vv
```

Git should create a local branch tracking `origin/main`.

---

## 3. Shallow clone

From `clone-sync-drills`:

```bash
git clone --depth 1 "file://$PWD/origin.git" shallow
cd shallow
git log --oneline
git rev-list --count HEAD
```

You should see one commit, not the full history.

Try to inspect older commits:

```bash
git log --oneline -5
```

Notice where it stops.

Restore full history:

```bash
git fetch --unshallow
git rev-list --count HEAD
```

Answer:

- When is a shallow clone useful?
- Why is a full clone a better default for development?
- Why does a plain local path ignore `--depth`?

---

## 4. Fetch without changing files

In `dev-a`:

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price"
git push
```

In `dev-b`, before fetching:

```bash
git status
cat menu.txt
```

The coffee is still `2.50`. Now fetch:

```bash
git fetch
git status
cat menu.txt
```

The file still says `2.50`, but status says you are behind. That is fetch working correctly.

Inspect:

```bash
git log --oneline HEAD..origin/main
git diff --stat HEAD...origin/main
```

Answer:

- Which commit is on the remote but not on your branch?
- Did fetch change `menu.txt`?
- What would change it?

---

## 5. Fast-forward with `--ff-only`

Still in `dev-b`:

```bash
git pull --ff-only
cat menu.txt
git status
```

The file now shows `3.00`, and the branch fast-forwarded. No merge commit was created.

Answer:

- Why was a fast-forward possible?
- What would have happened if `dev-b` had its own commit?
- Why is `--ff-only` useful?

---

## 6. Diverge, then integrate deliberately

Make both sides move.

In `dev-a`:

```bash
printf 'Mon-Sat 08:00-17:00\n' > hours.txt
git add hours.txt
git commit -m "Open on Saturdays"
git push
```

In `dev-b`, make a different commit on a different file:

```bash
printf 'Cookie 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add cookies"
git fetch
git status
```

Try the safe pull:

```bash
git pull --ff-only
```

It should refuse because the branches have diverged.

Choose a strategy. For this exercise, merge:

```bash
git merge --no-edit origin/main
git log --oneline --graph --decorate -6
git push
```

Answer:

- Which commits were on each side?
- What did the merge commit record?
- Why did `--ff-only` refuse instead of guessing?

---

## 7. Prune a deleted remote branch

In `dev-a`:

```bash
git switch main
git push origin --delete feature/tea
```

In `dev-b`:

```bash
git branch -a
```

You may still see `remotes/origin/feature/tea`. That is stale local memory.

Now:

```bash
git fetch --prune
git branch -a
```

The remote-tracking reference should disappear.

Answer:

- Did `--prune` delete your local `feature/tea`?
- What command deletes the local branch?
- When does a stale remote-tracking ref become confusing?

---

## 8. Pull with uncommitted changes

In `dev-a`, sync before changing anything:

```bash
git switch main
git pull --ff-only
printf 'Coffee 3.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price again"
git push
```

In `dev-b`:

```bash
git switch main
printf 'Coffee 3.20\nTea 2.00\n' > menu.txt
git pull --ff-only
```

Git should refuse because the incoming change would overwrite your local edit.

Read the message. Then choose:

- keep your edit by committing;
- discard it with `git restore menu.txt`;
- stash it (Lesson 13).

For this drill, discard:

```bash
git restore menu.txt
git pull --ff-only
git status
```

Answer:

- Why did Git refuse instead of overwriting?
- What would a force option have done?
- Which command shows you have a local edit before pulling?

---

## 9. Boss: join and sync

Create a fresh clone and pretend it is your first day:

```bash
cd ..
git clone origin.git mystery
cd mystery
```

Without looking at the setup commands, answer:

1. What is the current branch?
2. Is the working tree clean?
3. What remote does this repository use?
4. What is the latest commit and what did it change?
5. Which branches exist locally?
6. Which branches exist on the remote?
7. Where does `feature/tea` point, if it exists?
8. What would you do before making your first change?

Then:

- fetch;
- inspect whether you are behind;
- create a local branch for a documentation change;
- make one commit;
- do not push;
- explain what you would do next in a shared project.

A strong answer includes the commands you used, not just the conclusions.

---

## Break it on purpose

In a disposable clone, delete a remote branch and then try to fetch without pruning:

```bash
git push origin --delete feature/tea
git fetch
git branch -a
git fetch --prune
git branch -a
```

Explain why the remote-tracking ref survived the first fetch and disappeared after the second.

Then, in another disposable clone, run:

```bash
git config pull.rebase false
git pull
```

on a diverged branch and inspect the merge commit it creates. Do not leave that config in a real repository.

---

## Check yourself

- [ ] I cloned a repository and inspected its remote.
- [ ] I distinguished local branches from remote-tracking branches.
- [ ] I cloned a specific branch.
- [ ] I saw the effect of `--depth 1` and restored history with `--unshallow`.
- [ ] I fetched without changing my working tree.
- [ ] I inspected `origin/main` with `log` and `diff`.
- [ ] I fast-forwarded with `--ff-only`.
- [ ] I recognised divergence and chose merge deliberately.
- [ ] I pruned a stale remote-tracking branch.
- [ ] I handled uncommitted changes before pulling.
- [ ] I oriented myself in an unfamiliar clone.
- [ ] I can explain why `git pull` is two operations.
