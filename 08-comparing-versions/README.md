# 08 — Comparing Versions: Finding Exactly What Changed

## The problem

A diff answers a precise question:

> **What is different between these two versions?**

The hard part is choosing the right two versions. This lesson teaches you to compare the working tree, the staging area, commits, and branches, and to read the result without guessing.

By the end, you should be able to review a change before committing, inspect a commit, compare two branches, and explain exactly which lines changed.

## Before you start

From Lessons 05–07:

- the working tree, staging area, and last commit are different places;
- `git status` summarises state;
- `git log` and `git show` inspect history;
- `HEAD` and `HEAD~1` refer to commits.

---

## A diff is always a comparison

A diff is always a comparison between two snapshots:

```text
snapshot A  ──── diff ────▶  snapshot B
```

The command decides which snapshots:

| Command | Left side | Right side |
|---|---|---|
| `git diff` | staging area | working tree |
| `git diff --staged` | last commit (`HEAD`) | staging area |
| `git diff HEAD` | last commit (`HEAD`) | working tree |
| `git diff A B` | commit A | commit B |
| `git diff A..B` | commit A | commit B |
| `git diff A...B` | merge base of A and B | commit B |

If the diff is empty, the two sides agree. That does **not** always mean nothing changed; it may mean you compared the wrong sides.

---

## Working tree versus staging area

Create the practice repository:

```bash
mkdir git-diff-lab
cd git-diff-lab
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add README.md menu.txt
git commit -m "Add cafe files"
```

Change the file:

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
```

Now compare:

```bash
git diff
```

```diff
diff --git a/menu.txt b/menu.txt
index b904412..c136188 100644
--- a/menu.txt
+++ b/menu.txt
@@ -1,2 +1,2 @@
-Coffee 2.50
+Coffee 3.00
 Tea 2.00
```

This is **working tree versus staging area**. The change is not staged.

If you stage it:

```bash
git add menu.txt
git diff
```

The output is empty. The working tree and staging area now agree.

That empty result is correct, but it can be misleading. The change still exists in the staging area. Use the next command to see it.

---

## Staging area versus last commit

```bash
git diff --staged
```

```diff
-Coffee 2.50
+Coffee 3.00
```

This shows what the next commit will record.

`--staged` and `--cached` are synonyms. Use whichever you remember; this course uses `--staged` because it describes the purpose.

### Review habit

Before every commit:

```bash
git status
git diff --staged
```

`git status` tells you which files. `git diff --staged` tells you which lines.

---

## Working tree versus last commit

```bash
git diff HEAD
```

This shows **all** changes since the last commit, staged and unstaged together.

It is useful when you want the total picture before deciding how to split a commit.

| Question | Command |
|---|---|
| What have I not staged? | `git diff` |
| What will the next commit contain? | `git diff --staged` |
| What changed since the last commit, staged or not? | `git diff HEAD` |

---

## Untracked files are invisible to `git diff`

`git diff` only compares content Git already knows about. A new, untracked file does not appear.

```bash
printf 'Seasonal menu coming soon\n' > notes.txt
git diff
```

No output for `notes.txt`.

Options:

```bash
git add notes.txt
git diff --staged
```

or, to preview without staging:

```bash
git add -N notes.txt
git diff
```

`-N` means "intent to add". It makes the file visible to diff without recording its content as staged for commit. This is a preview tool, not a substitute for reviewing the file.

---

## Commit to commit

Compare the last two commits:

```bash
git diff HEAD~1 HEAD
```

Or with IDs:

```bash
git diff 4f2c1a9 9a8b7c6
```

The order matters:

- `git diff A B` shows what changed going from A to B;
- `git diff B A` shows the reverse.

`git show <commit>` is usually friendlier for a single commit because it also shows metadata and the message. `git diff <commit>^ <commit>` is the pure comparison.

### Compare one file across commits

```bash
git diff HEAD~2 HEAD -- menu.txt
```

The `--` separates revisions from the path. Use it whenever a filename could be mistaken for a branch or option.

---

## Branch to branch: `..` versus `...`

Create two branches with different files:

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

Now compare:

```bash
git diff --stat main..feature/tea
git diff --stat main...feature/tea
```

```text
main..feature/tea
 coffee.txt | 1 -
 tea.txt    | 1 +

main...feature/tea
 tea.txt | 1 +
```

Why the difference?

- `main..feature/tea` compares the **two branch tips**. It shows everything that would change if `feature/tea` replaced `main`, including deleting `coffee.txt`, which only exists on `main`.
- `main...feature/tea` compares the **merge base** to `feature/tea`. It shows what the feature branch added since it diverged, without treating main's later work as a deletion.

### Which one do you want?

| Question | Use |
|---|---|
| What would change if I replaced main with this branch? | `main..branch` |
| What did this branch add since it diverged? | `main...branch` |
| What is the difference between these exact two commits? | `A B` |

For reviewing a pull request, `main...feature` is usually the useful view. For understanding the literal endpoint difference, use `main..feature`.

This is a common source of confusion. Write the question down before choosing the syntax.

---

## Read a unified diff

```diff
diff --git a/menu.txt b/menu.txt
index b904412..c136188 100644
--- a/menu.txt
+++ b/menu.txt
@@ -1,2 +1,2 @@
-Coffee 2.50
+Coffee 3.00
 Tea 2.00
```

| Part | Meaning |
|---|---|
| `diff --git a/... b/...` | which file is compared |
| `index ...` | internal blob IDs; usually ignore |
| `--- a/menu.txt` | old version |
| `+++ b/menu.txt` | new version |
| `@@ -1,2 +1,2 @@` | hunk header: old start/length, new start/length |
| `-Coffee 2.50` | line only in the old version |
| `+Coffee 3.00` | line only in the new version |
| ` Tea 2.00` | unchanged context line |

A hunk is one block of nearby changes. Git groups nearby lines so you can see them in context.

### Renames and binary files

Git detects renames when content is similar enough. A diff may show:

```text
rename from menu.txt
rename to drinks.txt
```

Binary files usually show:

```text
Binary files a/logo.png and b/logo.png differ
```

Git does not print binary content by default.

---

## Narrow the output

### Summary

```bash
git diff --stat
```

```text
 menu.txt | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

### Names only

```bash
git diff --name-only
git diff --name-status
```

`--name-status` adds `M`, `A`, `D`, or `R`:

```text
M	menu.txt
A	notes.txt
D	old.txt
R100	menu.txt	drinks.txt
```

### One path

```bash
git diff -- menu.txt
git diff HEAD~2 -- menu.txt
```

### Ignore whitespace

```bash
git diff -w
```

This hides changes that only add or remove spaces, tabs, or line endings. Use it when a reformat makes the real change hard to see, then inspect without `-w` before committing.

### Word-level diff

```bash
git diff --word-diff
```

This highlights changed words instead of whole lines. It is useful for prose and long lines.

---

## A review workflow

Before committing:

```bash
git status
git diff
git diff --staged
```

Before merging or reviewing a branch:

```bash
git fetch
git diff --stat main...origin/main
git diff main...origin/main
```

Before trusting a commit message:

```bash
git show --stat <commit>
git show <commit>
```

The pattern:

```text
choose two versions → diff → read → decide → verify
```

Never compare versions by memory when Git can show you the evidence.

---

## Commands worth remembering

| Command | Compares |
|---|---|
| `git diff` | staging area and working tree |
| `git diff --staged` | last commit and staging area |
| `git diff HEAD` | last commit and working tree |
| `git diff A B` | commit A and commit B |
| `git diff A..B` | commit A and commit B |
| `git diff A...B` | merge base of A and B, and B |
| `git diff --stat` | summary of changes |
| `git diff --name-only` | changed paths |
| `git diff --name-status` | changed paths with status letters |
| `git diff -- <path>` | limit to one path |
| `git diff -w` | ignore whitespace |
| `git diff --word-diff` | word-level changes |
| `git add -N <file>` | make an untracked file visible to diff |
| `git show <commit>` | metadata, message, and diff |

---

## Where people get stuck

### "`git diff` shows nothing, so nothing changed"

Probably the change is staged. Run `git diff --staged` or `git diff HEAD`.

### "`git diff --staged` shows the working tree"

No. It compares the last commit to the staging area. It does not include later unstaged edits.

### "`main..feature` and `main...feature` are the same"

Only when the branches have not diverged. With divergence, two-dot compares tips and three-dot compares merge base to tip.

### "`git diff` shows new files"

No. Untracked files are invisible until you stage them or use `git add -N`.

### "The diff is too big, so I will skip review"

Use `--stat`, `--name-only`, or a path filter first. Then review the important files. A large diff is a reason to review more carefully, not less.

### "A rename always appears as a rename"

Git detects renames by similarity. A heavily edited or split file may appear as a delete plus an add. That is a display decision, not data loss.

### "The `index` line matters"

It is internal object information. You can ignore it during review.

---

## When it looks wrong

| Symptom | First check | Likely cause |
|---|---|---|
| `git diff` is empty but status is not clean | `git diff --staged`, `git diff HEAD` | changes are staged |
| A new file is missing from the diff | `git status`, `git add -N <file>` | untracked files are excluded |
| A path filter shows nothing | `git diff --stat <ref>` | wrong ref, wrong path, or wrong branch |
| Two-dot and three-dot look identical | `git log --oneline --graph --all` | the branches have not diverged |
| The diff is enormous | `git diff --stat`, `git diff -- <path>` | review one file at a time |
| Whitespace hides the real change | `git diff -w` then `git diff` | formatting noise |
| A binary file shows no content | none | Git does not print binary diffs by default |

---

## What you should be able to say

- which two snapshots each diff command compares;
- why `git diff` can be empty while the repository is not clean;
- why untracked files do not appear in `git diff`;
- the difference between `A..B` and `A...B`;
- how to read a hunk header;
- how to compare one file across commits or branches;
- when to use `--stat`, `--name-only`, and `-w`;
- how to review a change before committing.

---

## Check yourself

- [ ] I compared the working tree with the staging area.
- [ ] I reviewed staged content before committing.
- [ ] I compared the working tree with `HEAD`.
- [ ] I made an untracked file visible to `git diff`.
- [ ] I compared two commits in both directions.
- [ ] I explained `main..feature` versus `main...feature`.
- [ ] I read a unified diff hunk line by line.
- [ ] I narrowed a diff by path and by summary.
- [ ] I used `-w` and `--word-diff` deliberately.

---

## Next

Lesson 10 explains why branches exist, what a branch pointer really is, and why Git can switch between complete lines of work almost instantly.
