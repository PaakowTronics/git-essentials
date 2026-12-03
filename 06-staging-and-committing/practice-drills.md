# 06 — Staging & Committing: Choosing What to Record — Practice Drills

## Drill rule

**Predict → Run → Verify.**

Before each commit, answer:

> What exactly will this commit contain?

If you cannot answer, run `git diff --staged` before committing.

## Practice setup

Create a disposable repository with a small history:

```bash
mkdir git-commit-drills
cd git-commit-drills
git init -b main
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
printf 'Mon-Fri 08:00-17:00\n' > hours.txt
git add README.md menu.txt hours.txt
git commit -m "Add initial cafe files"
```

If Git asks for an identity, set it locally:

```bash
git config user.name "Practice User"
git config user.email "practice@example.com"
```

Record for every mission:

```text
What I wanted:
What I expected:
What I saw:
What I verified:
What I learned:
```

---

## Mission 1 — Stage one change, leave the rest

### Setup

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
printf 'Mon-Sat 08:00-17:00\n' > hours.txt
```

### Predict

You stage only `menu.txt`. Will `hours.txt` be in the next commit? What will `git diff --staged` show?

### Do

```bash
git add menu.txt
git diff --staged
git status --short
```

### Verify

`git diff --staged` shows only the coffee price.

`git status --short` shows:

```text
M  menu.txt
 M hours.txt
```

### If it goes wrong

If `hours.txt` appears in the staged diff, unstage it:

```bash
git restore --staged hours.txt
```

Then check again.

### Record

Which command proves what the commit will contain?

---

## Mission 2 — Commit and prove the contents

### Predict

You run:

```bash
git commit -m "Raise coffee price to 3.00"
```

Write what `git show --stat HEAD` will list.

### Do

```bash
git commit -m "Raise coffee price to 3.00"
git show --stat HEAD
git status --short
```

### Verify

The commit lists `menu.txt` only. `hours.txt` remains modified and unstaged.

### If it goes wrong

If the commit also contains `hours.txt`, you staged it by accident. Do not amend yet. Investigate with `git show HEAD -- hours.txt` and decide whether to amend or make a follow-up commit.

---

## Mission 3 — Split one file into two commits

### Setup

Create the old state first, including the misspelling:

```bash
printf 'Coffee 2.50\nTea 2.00\nCake 4.00\nCookie 2.50\nMuffin 3.00\nBrownie 3.50\nScone 3.00\nBagel 2.50\nCheescake 4.50\n' > menu.txt
git add menu.txt
git commit -m "Add menu items"
```

Now make two unrelated changes at once: correct the spelling and raise the coffee price.

```bash
printf 'Coffee 3.00\nTea 2.00\nCake 4.00\nCookie 2.50\nMuffin 3.00\nBrownie 3.50\nScone 3.00\nBagel 2.50\nCheesecake 4.50\n' > menu.txt
git diff
```

The diff should contain two hunks: the price change and the spelling fix.

### Predict

Can you commit the price change without committing the spelling fix? What command allows that?

### Do

Use:

```bash
git diff menu.txt
git add -p menu.txt
```

Choose `y` for the price hunk and `n` for the spelling hunk. Then:

```bash
git diff --staged
git diff
```

### Verify

The staged diff contains only the price change. The unstaged diff contains only the spelling fix.

Commit the price change:

```bash
git commit -m "Raise coffee price to 3.00"
```

Then stage and commit the spelling fix separately.

### If it goes wrong

If the hunks are too close to split, Git may offer one combined hunk. Use `s` to try splitting. If it still refuses, stage the whole file and make one honest commit that describes both changes.

### Record

Why is `git add -p` safer than `git add menu.txt` when a file contains unrelated edits?

---

## Mission 4 — Rewrite weak commit messages

### Setup

Look at this history:

```text
update
fix
changes
final
stuff
```

### Predict

Which of these could you investigate six months from now? Which ones would force you to open every commit?

### Do

For each weak message, write a better subject that could stand alone in `git log --oneline`.

Then create three commits in your practice repository using your improved messages.

### Verify

Run:

```bash
git log --oneline
```

The history should read like a list of decisions, not a list of vague actions.

### Record

What information does a subject line need? What belongs in the body?

---

## Mission 5 — Ignore noise and secrets

### Setup

Create:

```bash
printf 'debug line\n' > debug.log
printf 'API_KEY=not-a-real-key\n' > .env
printf '*.log\n.env\n' > .gitignore
```

### Predict

Will `debug.log` and `.env` appear in `git status --short`? Will `.gitignore` appear?

### Do

```bash
git status --short
git check-ignore -v debug.log
git check-ignore -v .env
git status --ignored
```

### Verify

`debug.log` and `.env` are ignored. `.gitignore` is untracked and visible.

### If it goes wrong

If an ignored file still appears, read the rule with `git check-ignore -v`. Check for a typo, a leading slash, or a parent folder rule.

### Record

Explain the difference between **untracked** and **ignored**.

---

## Mission 6 — A tracked file does not become ignored

### Setup

Commit the secret file by mistake. Because `.gitignore` already excludes it, Git needs `-f`:

```bash
git add -f .env
git commit -m "Add local environment file"
```

Now confirm `.gitignore` contains `.env`.

### Predict

Will `git status` stop showing `.env`? Will `git ls-files` still list it?

### Do

```bash
git status --short
git ls-files | grep '.env'
```

### Verify

`.env` is still tracked. `.gitignore` only affects untracked files.

Stop tracking it without deleting it:

```bash
git rm --cached .env
git commit -m "Stop tracking local environment file"
```

### Verify again

```bash
git ls-files | grep '.env'
git status --short
```

The file is on disk, no longer tracked, and now ignored.

### Record

Why is the secret still present in the earlier commit? What must you do about the credential?

---

## Mission 7 — Three ideas, three commits

### Setup

Make three unrelated changes:

```bash
printf 'Coffee 3.50\nTea 2.00\n' > menu.txt
printf 'Mon-Sun 08:00-17:00\n' > hours.txt
printf '# The Mountain Cafe\n' > README.md
```

### Predict

What is the smallest coherent set of commits that records these changes?

### Do

Stage and commit each change separately. Use a meaningful subject for each.

```bash
git add menu.txt
git commit -m "Raise coffee price to 3.50"

git add hours.txt
git commit -m "Open every day"

git add README.md
git commit -m "Rename cafe in README"
```

### Verify

```bash
git log --oneline -3
git show --stat HEAD~2
git show --stat HEAD~1
git show --stat HEAD
```

Each commit should touch one file.

### Record

Why is this history easier to revert or review than one commit containing all three files?

---

## Mission 8 — Review before you commit

### Setup

Change two tracked files and add one untracked file.

### Do

```bash
git status
git diff --staged
git diff
```

Before staging anything, write a one-line plan:

```text
Commit 1: <file> because <reason>
Commit 2: <file> because <reason>
Leave out: <file> because <reason>
```

Then execute the plan.

### Verify

After each commit, run:

```bash
git show --stat HEAD
```

No commit contains a file outside its stated purpose.

### Record

Which review step caught the most mistakes?

---

## Mission 9 — Boss: clean up a messy working tree

### Setup

Create this state:

```text
M  menu.txt          staged price change
 M hours.txt         unstaged hours change
?? notes.txt         untracked scratch notes
```

`debug.log` should be ignored and absent from the list.

Start from a clean working tree. If `git status --short` shows leftover practice changes, commit them or discard them before continuing.

Commands:

```bash
printf '*.log\n.env\n' > .gitignore
git add .gitignore
git commit -m "Ignore logs and environment files"

printf 'Coffee 3.50\nTea 2.00\n' > menu.txt
git add menu.txt
printf 'Mon-Sun 08:00-17:00\n' > hours.txt
printf 'scratch\n' > notes.txt
printf 'debug\n' > debug.log
```

### Challenge

Produce a clean history:

1. one commit for the price change;
2. one commit for the hours change;
3. `notes.txt` remains untracked;
4. `debug.log` is ignored;
5. no commit contains a file it should not.

### Predict

Write the exact commit plan before touching Git.

### Do

Execute the plan. Use `git status --short` between steps.

### Verify

```bash
git log --oneline -2
git show --stat HEAD
git show --stat HEAD~1
git status --short
```

The final status should show only the untracked scratch file, and the log should contain two focused commits.

### If it goes wrong

Do not rewrite history yet. Use `git show --stat HEAD` to find the bad commit and decide whether a follow-up commit is enough. Amending is covered in Lesson 09.

---

## Break-it exercise

1. In a disposable repository, commit a fake secret file.
2. Add the file to `.gitignore`.
3. Run `git rm --cached <file>` and commit.
4. Prove that the secret still exists in the earlier commit:

```bash
git show HEAD~1:<file>
```

5. Explain why rotating the credential is required.

Do not use a real secret.

---

## Troubleshooting drill

For each symptom, choose the first check:

| Symptom | Your first check |
|---|---|
| The commit contains a file you did not intend | |
| An ignored file still appears | |
| `git add -p` will not split a hunk | |
| `git commit` says nothing to commit | |
| A file is still tracked after adding it to `.gitignore` | |
| The staged version is older than the working file | |
| A commit message is wrong but the commit is already pushed | |

Write the check and the reason before trying a fix.

---

## Independent challenge

Without a recipe:

1. Create a repository with one initial commit.
2. Make three unrelated changes across two files.
3. Split one file's changes into two commits using `git add -p`.
4. Ignore one generated file and one secret.
5. Leave one untracked scratch file out of history.
6. Produce a final `git log --oneline` with four focused commits.
7. Prove each commit's contents with `git show --stat`.

---

## Reflection

1. Why does Git record snapshots instead of diffs, even though we review diffs?
2. When is `git add .` acceptable?
3. What makes a commit "coherent" rather than merely small?
4. Why does `.gitignore` not remove a file from history?
5. What is the risk of amending a shared commit?

---

## Mastery check

- [ ] I staged one file and left another unstaged.
- [ ] I reviewed `git diff --staged` before committing.
- [ ] I split a file's changes with `git add -p`.
- [ ] I wrote useful subjects and bodies.
- [ ] I ignored generated files and a fake secret.
- [ ] I proved that `.gitignore` does not untrack an existing file.
- [ ] I turned three unrelated changes into three commits.
- [ ] I verified every commit with `git show --stat`.
- [ ] I completed the boss cleanup without losing untracked work.
