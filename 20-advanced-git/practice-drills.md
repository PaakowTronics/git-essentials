# 20 — Debugging, Tags & Advanced Git — Practice Drills

## Build a history with a regression

```bash
mkdir advanced-drills
cd advanced-drills
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"

cat > check.sh <<'EOF'
#!/usr/bin/env bash
grep -q 'Coffee 2.50' menu.txt
EOF
chmod +x check.sh

printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add menu.txt check.sh
git commit -m "Add menu and price check"

printf 'Green tea 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add green tea"

printf 'Mon-Sat 08:00-17:00\n' > hours.txt
git add hours.txt
git commit -m "Open on Saturdays"

printf 'Coffee 3.00\nTea 2.00\nGreen tea 2.50\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price"

printf 'Cookie 2.50\n' >> menu.txt
git add menu.txt
git commit -m "Add cookies"
```

The site worked until the coffee price changed. The check script exits 0 when the price is `2.50` and non-zero otherwise.

---

## 1. Blame a line

```bash
git blame menu.txt
git blame -L 1,2 menu.txt
```

Find the line with `Coffee`. Answer:

- Which commit last touched it?
- Which commit introduced the `3.00` value?
- Did the later cookie commit touch that line?

Inspect the commit blame points to:

```bash
git show <commit-id>
```

Answer:

- Does blame identify the original author of the value, or the last person to touch the line?
- Why can a formatting commit own the blame?

---

## 2. Find when a value appeared

```bash
git log --oneline -S "Coffee 3.00" -- menu.txt
git log -p -S "Coffee 3.00" -- menu.txt
```

Answer:

- Which commit introduced `3.00`?
- Did any later commit remove it?
- What is the difference between `-S` and a normal `git log`?

Try a regex:

```bash
git log --oneline -G "Coffee [0-9]+\.[0-9]+" -- menu.txt
```

---

## 3. Manual bisect

Start:

```bash
git bisect start
git bisect bad
git bisect good <first-commit-id>
```

Git checks out a commit in the middle. Test it:

```bash
./check.sh
echo $?
```

If the exit code is 0, mark it good. If non-zero, mark it bad:

```bash
git bisect good
# or
git bisect bad
```

Repeat until Git reports the first bad commit.

Then:

```bash
git bisect reset
```

Answer:

- Which commit is the first bad one?
- How many commits did you test?
- Why is this faster than checking every commit?

---

## 4. Automated bisect

```bash
git bisect start
git bisect bad
git bisect good <first-commit-id>
git bisect run ./check.sh
```

Git runs the script at each step and reports the first bad commit.

Then:

```bash
git bisect reset
```

Answer:

- What exit code means "good"?
- What does exit code 125 mean?
- Why should the test script be committed or otherwise available at every step?

---

## 5. Create tags

```bash
git tag v1.0
git tag -a v1.1 -m "Add weekend hours"
git tag --list
git show v1.1
```

Answer:

- What is the difference between the two tags?
- Which one stores a message and tagger?
- Do tags move when you commit?

Try describing the current commit:

```bash
git describe --tags
```

---

## 6. Push and delete tags

Create a bare remote and connect it:

```bash
cd ..
git init --bare -b main tag-remote.git
cd advanced-drills
git remote add origin ../tag-remote.git
git push -u origin main
```

Push one tag:

```bash
git push origin v1.1
git ls-remote --tags origin
```

Push all tags:

```bash
git push --tags
git ls-remote --tags origin
```

Delete a local tag:

```bash
git tag -d v1.0
```

Delete a remote tag:

```bash
git push origin --delete v1.0
git ls-remote --tags origin
```

Answer:

- Why did the first `git push` not send the tags?
- What is the difference between `--tags` and `--follow-tags`?
- What does a tag point to?

---

## 7. Try a worktree

Create a branch for a hotfix:

```bash
git switch -c hotfix/price
git switch main
git worktree add ../cafe-hotfix hotfix/price
git worktree list
```

Open the new directory and confirm it is a separate working tree on the hotfix branch.

Remove it:

```bash
git worktree remove ../cafe-hotfix
git worktree list
```

Answer:

- How is a worktree different from a clone?
- When would you use one?
- What happens to the branch when you remove the worktree?

---

## 8. Research the advanced topics

You do not need to configure these today. Read the official documentation and write a short note for each:

1. Git hooks: where they live, why they are not cloned, one risk.
2. Submodules: what they pin, one reason to avoid them.
3. Git LFS: what is stored in Git and what is stored elsewhere.
4. Signed commits: what a signature proves and what it does not prove.
5. `.gitattributes`: one line-ending rule and why it matters.

Use the official Git documentation, not a random tutorial. Cite the page you used.

---

## 9. Boss: find the regression and mark the release

You have a history with a regression. Your task:

1. Use `git bisect` to identify the first bad commit.
2. Reset the bisect.
3. Tag the last known-good commit as `v1.0` with an annotated tag.
4. Push the tag to the bare remote.
5. Write a short release note:

```text
Version:
Commit:
What changed:
Known issue:
```

Do not rewrite history. Do not move the tag after pushing it unless you explain why.

---

## 10. Break it: tag the wrong commit

In a disposable copy:

```bash
git tag -a v2.0 -m "Wrong release" HEAD~1
git show v2.0
```

Now delete and recreate it on the correct commit:

```bash
git tag -d v2.0
git tag -a v2.0 -m "Correct release" HEAD
git show v2.0
```

Ask:

- Why is deleting and recreating safer than moving a tag?
- What would happen if the wrong tag had already been pushed?
- Why should release tags be treated as immutable once published?

---

## Check yourself

- [ ] I can blame a line and inspect the commit it points to.
- [ ] I can find when a string appeared with `git log -S`.
- [ ] I can run a manual bisect.
- [ ] I can automate a bisect with a test script.
- [ ] I can create lightweight and annotated tags.
- [ ] I can push and delete tags locally and remotely.
- [ ] I can explain tag versus release.
- [ ] I can use a worktree.
- [ ] I can describe hooks, submodules, LFS, signing, and line-ending configuration.
- [ ] I can find the first bad commit and mark a release without rewriting history.
