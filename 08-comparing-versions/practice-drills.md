# 08 — Comparing Versions: Finding Exactly What Changed — Practice Drills

## Drill rule

**Name the two versions before you run the diff.**

If you cannot say which snapshots you are comparing, the output will be hard to interpret.

## Practice setup

```bash
mkdir git-diff-drills
cd git-diff-drills
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add README.md menu.txt
git commit -m "Add cafe files"
```

Record for every mission:

```text
Left side:
Right side:
Command:
What changed:
Evidence:
```

---

## Mission 1 — Working tree versus staging area

### Setup

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
```

### Predict

Which side contains the new price: the working tree or the staging area?

### Do

```bash
git diff
```

### Verify

The diff should show `-Coffee 2.50` and `+Coffee 3.00`. Nothing is staged.

### Then stage and repeat

```bash
git add menu.txt
git diff
```

### Verify

The output is empty because both sides now agree.

### If it goes wrong

If `git diff` shows the change after staging, the `git add` did not run or you are in the wrong folder.

### Record

Why is an empty `git diff` not proof that the change disappeared?

---

## Mission 2 — Staging area versus last commit

### Do

```bash
git diff --staged
```

### Verify

The diff shows the price change. This is what the next commit will record.

Run the alias:

```bash
git diff --cached
```

### Verify

The output is identical. `--staged` and `--cached` are synonyms.

### Record

Which command would you run immediately before `git commit`? Why?

---

## Mission 3 — Working tree versus last commit

### Setup

Stage the price change, then edit the file again:

```bash
printf 'Coffee 3.00\nTea 2.50\n' > menu.txt
```

### Predict

What will `git diff`, `git diff --staged`, and `git diff HEAD` each show?

### Do

```bash
git diff
git diff --staged
git diff HEAD
```

### Verify

- `git diff` shows only the tea change.
- `git diff --staged` shows only the coffee change.
- `git diff HEAD` shows both.

### Record

Which command gives the total change since the last commit?

---

## Mission 4 — Make an untracked file visible

### Setup

```bash
printf 'Seasonal menu coming soon\n' > notes.txt
```

### Predict

Will `git diff` show `notes.txt`? Why or why not?

### Do

```bash
git diff
git status --short
```

### Verify

`notes.txt` is `??`, but `git diff` is silent.

Now preview it:

```bash
git add -N notes.txt
git diff
```

### Verify

The diff shows a new file with one added line.

Then remove the preview marker so the file does not pollute later diffs:

```bash
git restore --staged notes.txt
git status --short
```

`notes.txt` is `??` again.

### If it goes wrong

If `git add -N` is not supported by your Git version, stage the file normally and use `git diff --staged`.

### Record

Why does `git diff` ignore untracked files?

---

## Mission 5 — Compare two commits

### Setup

Commit the current change:

```bash
git add menu.txt
git commit -m "Update coffee and tea prices"
```

### Do

```bash
git log --oneline
git diff HEAD~1 HEAD
git diff HEAD HEAD~1
```

### Verify

The first diff shows what the last commit changed (both the coffee and tea prices). The reversed diff shows the old values being restored.

Answer:

- Which direction reads as "what changed in the last commit"?
- Which direction reads as "what would I undo"?

### Record

Why does argument order matter?

---

## Mission 6 — Compare one file across commits

### Do

```bash
git diff HEAD~2 HEAD -- menu.txt
git diff HEAD~2 HEAD -- README.md
```

### Verify

The first command shows menu changes. The second should be empty.

### If it goes wrong

If both are empty, check the path and the commit range with:

```bash
git log --oneline --stat HEAD~2..HEAD
```

### Record

What does `--` separate?

---

## Mission 7 — `..` versus `...`

### Setup

Create divergence with different files:

```bash
git switch -c feature/tea
printf 'Green tea 2.50\n' > tea.txt
git add tea.txt
git commit -m "Add green tea"

git switch main
printf 'Herbal tea 2.50\n' > coffee.txt
git add coffee.txt
git commit -m "Add herbal tea"
```

### Predict

Will `main..feature/tea` and `main...feature/tea` show the same files? Why or why not?

### Do

```bash
git diff --stat main..feature/tea
git diff --stat main...feature/tea
```

### Verify

`main..feature/tea` shows:

```text
 coffee.txt | 1 -
 tea.txt    | 1 +
```

`main...feature/tea` shows only:

```text
 tea.txt | 1 +
```

Answer:

- Why does two-dot show a deletion?
- Which view answers "what did the feature branch add since it diverged?"
- Which view answers "what would change if feature replaced main?"

### If it goes wrong

If both outputs are identical, the branches may not have diverged. Check:

```bash
git log --oneline --graph --all
```

### Record

Write the question each syntax answers in your own words.

---

## Mission 8 — Read a hunk

### Do

Run:

```bash
git diff HEAD~1 HEAD -- menu.txt
```

Copy the hunk header and annotate it:

```text
@@ -1,2 +1,2 @@
```

Answer:

- What does the first `1,2` describe?
- What does the second `1,2` describe?
- Which lines are old only?
- Which lines are new only?
- Which lines are context?

### If it goes wrong

If there is no hunk, the commit did not change that file. Choose a commit that did.

---

## Mission 9 — Narrow the output

### Do

```bash
git diff --stat HEAD~2 HEAD
git diff --name-only HEAD~2 HEAD
git diff --name-status HEAD~2 HEAD
git diff HEAD~2 HEAD -- menu.txt
```

### Verify

`--stat` gives line counts, `--name-only` gives paths, `--name-status` adds `M`/`A`/`D`/`R`, and the path filter limits the diff.

### Add a whitespace-only change

```bash
printf 'Coffee 3.00   \nTea 2.50\n' > menu.txt
git diff
git diff -w
```

### Verify

The normal diff shows the trailing spaces. `-w` hides the whitespace-only change.

### Record

When would `-w` help? When would it be dangerous?

---

## Mission 10 — Boss: find the bug-introducing change

### Scenario

A value in `menu.txt` is wrong. You have several commits. Find the commit that introduced the wrong value.

### Do

Start with history:

```bash
git log --oneline -- menu.txt
```

Inspect candidates:

```bash
git log -p -- menu.txt
```

Compare the suspect commit with its parent:

```bash
git diff <suspect>~1 <suspect> -- menu.txt
```

### Verify

Your answer must include:

- the commit ID;
- the exact line that changed;
- the old value;
- the new value;
- whether the commit message explained the change.

### If it goes wrong

If the file was renamed, use:

```bash
git log --follow --oneline -- <current-path>
```

---

## Break-it exercise

1. Stage a change.
2. Run `git diff` and conclude "nothing changed".
3. Run `git status` and see the staged change.
4. Explain the mistake.
5. Repeat with two branches that have not diverged, and explain why `..` and `...` look identical.

The lesson is not that the commands are broken. The lesson is that the question must be precise.

---

## Troubleshooting drill

For each question, choose the command:

| Question | Your command |
|---|---|
| What have I not staged? | |
| What will my next commit record? | |
| What changed since the last commit, staged or not? | |
| What did the last commit change? | |
| What did this branch add since it diverged? | |
| Which files changed between these commits? | |
| Why is my new file missing from the diff? | |

Write the command and the two sides it compares.

---

## Independent challenge

Without a recipe:

1. Build a repository with three commits and one branch.
2. Demonstrate all of these:
   - an unstaged diff;
   - a staged diff;
   - a commit-to-commit diff;
   - a two-dot branch diff;
   - a three-dot branch diff;
   - a path-limited diff.
3. For each, state the two versions being compared.
4. Find the commit that changed a specific line and show the exact hunk.

---

## Reflection

1. Why is a diff a comparison rather than a stored object?
2. Why can `git diff` be empty while `git status` is not clean?
3. Why are untracked files excluded from `git diff`?
4. What is the practical difference between `..` and `...`?
5. When is `--stat` more useful than a full diff?
6. Why should you review `git diff --staged` before every commit?

---

## Mastery check

- [ ] I compared the working tree with the staging area.
- [ ] I compared the staging area with `HEAD`.
- [ ] I compared the working tree with `HEAD`.
- [ ] I previewed an untracked file with `git add -N`.
- [ ] I compared two commits in both directions.
- [ ] I explained two-dot versus three-dot with diverged branches.
- [ ] I read a hunk header and identified old, new, and context lines.
- [ ] I narrowed diffs with `--stat`, `--name-only`, and a path.
- [ ] I used `-w` and explained when it is risky.
- [ ] I found a bug-introducing change using history and diff together.
