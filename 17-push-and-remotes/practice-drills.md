# 17 — Push & Remotes — Practice Drills

## Set up a fake server

You do not need GitHub for these drills. A bare repository behaves enough like a remote to practise the important parts.

```bash
mkdir push-drills
cd push-drills
git init --bare -b main remote.git

git clone remote.git dev-a
cd dev-a
git config user.name "Developer A"
git config user.email "a@example.com"
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
printf 'Mon-Fri 08:00-17:00\n' > hours.txt
git add README.md menu.txt hours.txt
git commit -m "Add cafe files"
git push -u origin main

cd ..
git clone remote.git dev-b
cd dev-b
git config user.name "Developer B"
git config user.email "b@example.com"
```

You now have two working copies and one bare remote. That is enough to create a real rejected push.

If `git clone` warns that the remote HEAD is missing, the remote was initialised without a default branch. Check with `git -C ../remote.git symbolic-ref HEAD`. It should point at `refs/heads/main`.

---

## 1. Read the connection

From `dev-a`:

```bash
git remote -v
git branch -vv
git status
```

Answer:

- What does `origin` point to?
- Which local branch tracks which remote branch?
- Is the local branch ahead, behind, or level with the remote?

Then compare with `dev-b`. The remote URL is the same; the local branch names are the same; the tracking information should look the same.

---

## 2. Push a normal commit

In `dev-a`:

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price"
git status
git push
```

Before the push, `git status` should say you are ahead by one commit. After the push, it should be clean.

Verify:

```bash
git branch -vv
git log --oneline --decorate -2
```

`origin/main` should now point at your new commit.

---

## 3. Push a new branch

In `dev-a`:

```bash
git switch -c feature/tea
printf 'Green tea 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add green tea"
git push -u origin feature/tea
```

Check the remote-tracking branch:

```bash
git branch -vv
git branch -a
```

Answer:

- Did `main` move? Why not?
- What does `origin/feature/tea` represent?
- Is the remote branch the same thing as your local branch?

---

## 4. Cause a rejected push

Stay in `dev-a` and make sure everything is pushed:

```bash
git switch main
git push
```

Now switch to `dev-b` and commit on the same branch:

```bash
cd ../dev-b
printf 'Mon-Sat 08:00-17:00\n' > hours.txt
git add hours.txt
git commit -m "Open on Saturdays"
git push
```

The push should be rejected because `dev-a` already pushed a commit that `dev-b` does not have.

Read the message. Do not force anything yet.

Answer:

- What does Git think is wrong?
- Which commits does `dev-b` not have?
- What would `--force` do to the remote branch?

---

## 5. Recover without force

Still in `dev-b`:

```bash
git fetch
git status
git log --oneline HEAD..origin/main
git diff --stat HEAD...origin/main
```

You should see the coffee price change from `dev-a`.

Integrate it:

```bash
git merge --no-edit origin/main
```

Then verify and push:

```bash
git log --oneline --graph --decorate --all
git push
```

Check in `dev-a`:

```bash
cd ../dev-a
git fetch
git log --oneline origin/main -3
```

The remote now contains both price changes. No force was needed.

---

## 6. Look before you push

In `dev-a`, make a commit and run a dry push:

```bash
git switch main
git pull --ff-only
printf 'Cookie 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add cookies"
git push --dry-run
```

A dry run shows what would be sent without changing the remote.

Then push for real:

```bash
git push
```

Answer:

- What did the dry run tell you?
- Did it update `origin/main`?
- When would a dry run be useful?

---

## 7. Force with a lease

This one is deliberately more advanced. `git commit --amend` is covered in Lesson 09; here it is just a way to rewrite a commit you already pushed.

In `dev-a`:

```bash
git switch -c feature/rewrite
printf 'Seasonal menu\n' >> README.md
git add README.md
git commit -m "Add seasonal menu"
git push -u origin feature/rewrite

git commit --amend -m "Add seasonal menu for winter"
git push
```

The normal push is rejected because the commit history changed.

Now try the lease:

```bash
git push --force-with-lease
```

It should succeed if the remote branch is still where you last saw it.

### See the lease fail

In `dev-b`:

```bash
cd ../dev-b
git fetch
git switch feature/rewrite
printf 'Spring menu\n' >> README.md
git add README.md
git commit -m "Add spring menu"
git push
```

Back in `dev-a`, amend again without fetching:

```bash
cd ../dev-a
git commit --amend -m "Add winter menu"
git push --force-with-lease
```

The lease should fail because `origin/feature/rewrite` is stale: someone else pushed after your last fetch.

That failure is the point. `--force` would have overwritten `dev-b`'s spring menu. `--force-with-lease` refused.

To continue, fetch, inspect, and decide:

```bash
git fetch
git log --oneline HEAD..origin/feature/rewrite
```

Do not force past this without understanding what you would delete.

---

## 8. Delete a remote branch

After a feature is merged, remove the remote name.

From `dev-a`:

```bash
git push origin --delete feature/tea
git branch -a
git ls-remote origin
```

`git ls-remote` shows the actual refs on the remote. The remote branch should be gone.

The local branch may still exist. Delete it separately:

```bash
git branch -d feature/tea
```

If the local branch has unmerged work, `-d` refuses. That is the same guard from Lesson 10.

---

## Boss: the rejected push

Set up a fresh pair of clones and create this situation:

- A and B both start from the same commit.
- A pushes a commit.
- B makes a different commit on the same branch and tries to push.
- B must end with both commits on the remote, without using `--force` or `--force-with-lease`.

Write the sequence before running it. The answer should look like:

```text
fetch → inspect → integrate → test → push
```

Then explain:

- Why the push was rejected.
- What would have happened if B had forced.
- Why fetching before integrating mattered.
- How B proved the final state was correct.

---

## Break it on purpose

In a disposable copy of this lab, force-push `main` from `dev-a` after `dev-b` has pushed a commit.

```bash
# in dev-a, after amending or resetting main
git push --force
```

Then in `dev-b`:

```bash
git fetch
git log --oneline
```

See what disappeared from the remote branch. Recover it from `dev-b`'s local branch or reflog, then push it back carefully.

Do this only in the disposable lab. The exercise is meant to show why a rejected push is not an invitation to force.

---

## Check yourself

- [ ] I created a bare remote and pushed to it.
- [ ] I explained what `-u` sets.
- [ ] I read ahead/behind information in `git status`.
- [ ] I pushed a new branch.
- [ ] I caused a rejected push and recovered without force.
- [ ] I used `git fetch` and inspected `origin/main` before integrating.
- [ ] I used `--force-with-lease` and saw it refuse a stale update.
- [ ] I deleted a remote branch and verified with `git ls-remote`.
- [ ] I can explain why force-pushing a shared branch is dangerous.
