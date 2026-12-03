# 05 — What Does Git See? — Practice Drills

## Drill rule

**Predict → Run → Verify.**

Before each command, write down what you expect `git status` to show. Run the command. Compare. If you were wrong, investigate before moving on.

## Practice setup

Use a disposable folder. These drills create local repositories only; no GitHub account is needed.

For every mission, record:

```text
What I wanted:
What I expected:
What I saw:
What I verified:
What I learned:
```

---

## Mission 1 — Build the starting state

### Setup

```bash
mkdir git-see-lab
cd git-see-lab
git init -b main
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
printf 'Mon-Fri 08:00-17:00\n' > hours.txt
```

### Predict

Before running `git status`, write:

1. Will the files be listed?
2. Under which heading?
3. Will Git say the repository has commits?

### Do

```bash
git status
```

### Verify

You should see `No commits yet` and all three files under **Untracked files**.

If the branch is `master` instead of `main`, that is fine for this drill.

### If it goes wrong

- `fatal: not a git repository` → you are in the wrong folder or `git init` did not run.
- Only some files appear → check `pwd` and `ls -la`.
- Git reports commits you did not make → you are inside a different, older repository.

---

## Mission 2 — Read untracked state

### Setup

Stay in `git-see-lab`.

### Predict

Run:

```bash
git status --short
```

Write the exact lines you expect.

### Do

Run it, then answer:

- What does `??` mean?
- Are these files ignored?
- What would `git add README.md` change?

### Verify

You should see three `??` lines. Nothing is staged.

### Record

Explain the difference between **untracked** and **ignored** in one sentence.

---

## Mission 3 — Stage one file

### Predict

You run:

```bash
git add menu.txt
```

Before checking, write:

- Which heading will `menu.txt` move to?
- What will the short status code be?
- Will the other two files change state?

### Do

```bash
git status
git status --short
```

### Verify

`menu.txt` should appear under **Changes to be committed** as `new file`.

Short status should show:

```text
A  menu.txt
?? README.md
?? hours.txt
```

### If it goes wrong

- `pathspec 'menu.txt' did not match any files` → wrong folder or wrong filename. Run `ls`.
- `menu.txt` still shows `??` → the `git add` did not run.

---

## Mission 4 — Two states at once

### Setup

`menu.txt` is staged. Now change it:

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
```

### Predict

Write what you expect to see for `menu.txt`:

- one entry or two?
- under which headings?
- what short status code?

### Do

```bash
git status
git status --short
git diff
git diff --staged
```

### Verify

`menu.txt` should appear in **two** sections:

- staged: the old `Coffee 2.50` version;
- unstaged: the new `Coffee 3.00` version.

Short status should be `AM`.

`git diff` should show `2.50 → 3.00`.
`git diff --staged` should show the file as first added, with `2.50`.

### If it goes wrong

If `git diff` is empty, the working tree may already match the staging area. Check the file content with `cat menu.txt`.

### Record

Explain which version would be committed if you ran `git commit` now.

---

## Mission 5 — Commit and collapse the states

### Setup

Check your identity:

```bash
git config user.name
git config user.email
git config --global user.name
git config --global user.email
```

If all four are empty, set a local identity for this practice repository:

```bash
git config user.name "Practice User"
git config user.email "practice@example.com"
```

### Predict

Stage the current version and commit:

```bash
git add menu.txt
git commit -m "Add menu"
```

Write what `git status` will show for `menu.txt` afterwards.

### Do

```bash
git status
git status --short
git log --oneline
```

### Verify

`menu.txt` should disappear from status. The other two files remain untracked.

`git log --oneline` should show one commit.

### If it goes wrong

- Git asks for name/email → configure identity and retry.
- The commit contains `2.50` instead of `3.00` → you committed before re-staging. Check with `git show HEAD:menu.txt`.

---

## Mission 6 — Decode short status

### Part A — Paper first

For each line, write what happened:

```text
?? notes.txt
A  notes.txt
M  notes.txt
 M notes.txt
MM notes.txt
AM notes.txt
 D notes.txt
D  notes.txt
R  old.txt -> new.txt
```

### Part B — Prove three of them

Create the states in the repository:

1. Produce ` M` for a tracked file.
2. Produce `MM` for a tracked file.
3. Produce `R ` with `git mv`.

### Verify

Use `git status` and `git diff` to prove each state.

### Record

Which column means *staged*? Which column means *working tree*?

---

## Mission 7 — Deleted files

### Setup

Commit a file you can safely delete:

```bash
printf 'Draft\n' > old.txt
git add old.txt
git commit -m "Add old file"
```

### Predict

You run:

```bash
rm old.txt
git status --short
```

Write the expected code.

### Do

Run the commands. Then stage the deletion:

```bash
git add old.txt
git status --short
```

### Verify

- Before staging: ` D old.txt`
- After staging: `D  old.txt`

### If it goes wrong

`rm` on Windows PowerShell may behave differently. Use `del old.txt` if needed. The Git state is the same.

### Record

Explain why the space moved from the second column to the first.

---

## Mission 8 — What Git does not see

### Setup

In the repository root:

```bash
mkdir empty-folder
touch README.md
```

### Predict

Will `git status` change? Why or why not?

### Do

```bash
git status
git status --short
```

### Verify

The status output should be identical before and after. No line appears for `empty-folder`, and `touch` does not change the state of `README.md`.

### Prove the folder rule

```bash
printf 'placeholder\n' > empty-folder/note.txt
git status --short
```

Now the folder appears, but only because it contains a file.

### Record

In your own words: what does Git actually track?

---

## Mission 9 — Leave the repository

### Setup

From inside `git-see-lab`:

```bash
git rev-parse --show-toplevel
```

### Predict

You run:

```bash
cd ..
git status
```

Write what you expect.

### Do

Run it. Then return:

```bash
cd git-see-lab
```

### Verify

Outside the repository, Git reports `fatal: not a git repository` and searches parent folders.

Do **not** run `git init` to make the message disappear. Ask where you are first.

### Subfolder test

Create and commit a tracked file inside a subfolder:

```bash
mkdir -p sub/inner
printf 'x\n' > sub/inner/file.txt
git add sub/inner/file.txt
git commit -m "Add nested file"
printf 'y\n' >> sub/inner/file.txt
git status --short
```

At the root, status reports:

```text
 M sub/inner/file.txt
```

Now enter the folder:

```bash
cd sub/inner
git status --short
git rev-parse --show-toplevel
```

### Verify

Inside `sub/inner`, status reports:

```text
 M file.txt
```

The repository root is still `git-see-lab`.

### Record

Why can status paths differ from what you see at the repository root?

---

## Mission 10 — Boss: reproduce a mixed state

### Challenge

Start a fresh repository for this mission. If Git asks for an identity, reuse the setup from Mission 5. Create a repository whose `git status --short` output is exactly:

```text
MM notes.txt
 D old.txt
?? draft.txt
```

Rules:

- `notes.txt` must be staged and then modified again.
- `old.txt` must be tracked and deleted in the working tree, not staged.
- `draft.txt` must be untracked.
- No other lines may appear.

### Predict

Plan the order of operations before typing. Which state must be created first?

### Do

Build it. Check with:

```bash
git status --short
```

### Verify

The output matches the three lines. Explain each column.

### If it goes wrong

Use `git status` (full) to see which state is wrong, then correct only that file. Do not rebuild the whole repository.

### Record

Write the smallest sequence of commands that produced the state.

---

## Break-it exercise

1. Create a disposable folder outside any repository.
2. Run `git status`.
3. Read the message carefully.
4. Run `git rev-parse --show-toplevel`.
5. Explain why neither command created a repository.

Then, inside a disposable repository, delete `.git` and run `git status`. Explain what changed and why this is destructive.

Do not do this in a repository you care about.

---

## Troubleshooting drill

For each symptom, choose the **first** check. Do not guess a command.

| Symptom | Your first check |
|---|---|
| `fatal: not a git repository` | |
| A file you edited does not appear in status | |
| `git add` seemed to do nothing | |
| The same file appears twice | |
| `git commit` says there is nothing to commit | |
| A tracked file disappeared from status after `rm` | |
| Status is slow and noisy | |

Write the check and the reason before trying a fix.

---

## Independent challenge

Without following a recipe:

1. Create a repository with one commit.
2. Make one file staged and modified (`MM`).
3. Make one tracked file deleted but unstaged (` D`).
4. Add one untracked file (`??`).
5. Prove the state with `git status --short`.
6. Explain what a commit would record **right now**.

Do not use `git add -A` or `git add .` for this challenge. Select files deliberately.

---

## Reflection

Answer in your own words:

1. Why is `git status` described as a comparison rather than a file list?
2. Why can a file be both staged and modified?
3. Why does Git ignore empty folders?
4. What does `git status` not tell you about a remote repository?
5. When would `git status --short` be more useful than `git status`?

---

## Mastery check

- [ ] I created the starting state without help.
- [ ] I predicted a status output before running it.
- [ ] I explained `??`, `A `, `M `, ` M`, `AM`, `MM`, ` D`, `D `, and `R `.
- [ ] I proved which version of a file was staged.
- [ ] I committed and explained why the file disappeared from status.
- [ ] I demonstrated that Git ignores empty folders and timestamps.
- [ ] I found the repository root from a subfolder.
- [ ] I reproduced the boss mixed state and explained every line.
