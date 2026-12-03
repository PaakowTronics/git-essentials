# 06 — Staging & Committing: Choosing What to Record

## The problem

A commit is not a save button. It is a deliberate record of one coherent change.

This lesson teaches you to:

- stage only what belongs in the next commit;
- review the staged content before recording it;
- write a commit message another person can use;
- keep generated noise and secrets out of history with `.gitignore`;
- split unrelated work into separate commits.

By the end, you should be able to look at a messy working tree and turn it into a clean, readable history.

## Before you start

From Lesson 05:

- the working tree, staging area, and last commit are three different places;
- `git status` compares them;
- `??`, `A `, `M `, ` M`, and `MM` describe state;
- `git add` copies current file content into the staging area.

You also need a repository you can experiment in. The drills create one.

---

## The shape of a commit

A repository is a story told in commits.

A good commit answers one question:

> **What changed, and why?**

```text
working tree          staging area           history
many edits   ──add──▶  one chosen change ──commit──▶ one recorded change
```

The staging area is where you decide **which** of your current edits become the next sentence of that story.

You are not required to commit everything at once. You are required to commit something you can explain.

---

## A commit records the staging area, not the folder

If you edit three files, staging two, and committing, the third is not in the commit.

```text
edited:   menu.txt   hours.txt   notes.txt
staged:   menu.txt   hours.txt
commit:   menu.txt   hours.txt
left:     notes.txt  (still untracked)
```

That is the point of staging. It lets you separate work that happens to be sitting in the same folder.

A commit is also a snapshot, not a diff. Git stores the complete project state at that moment. Diffs are how Git shows you what changed between snapshots.

---

## See exactly what you are about to record

Create the practice project:

```bash
mkdir git-commit-lab
cd git-commit-lab
git init -b main
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
printf 'Mon-Fri 08:00-17:00\n' > hours.txt
git add README.md menu.txt hours.txt
git commit -m "Add initial cafe files"
```

If Git asks who you are, set an identity as shown in Lesson 05.

Now make two unrelated changes:

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
printf 'Mon-Sat 08:00-17:00\n' > hours.txt
```

Before staging, ask:

> Which change belongs to the next commit?

Suppose it is the price change. Stage only that file:

```bash
git add menu.txt
```

Now review the staged content:

```bash
git diff --staged
```

You should see only the `menu.txt` change:

```text
-Coffee 2.50
+Coffee 3.00
```

`hours.txt` is not there. It is still unstaged.

This is the habit that prevents accidental commits:

```text
edit → git status → git add <chosen files> → git diff --staged → commit
```

Never commit immediately after `git add .` without looking at `git diff --staged`.

---

## Stage files, not folders

These commands are not equivalent:

| Command | Stages |
|---|---|
| `git add menu.txt` | one file |
| `git add notes/` | everything under `notes/` |
| `git add .` | everything under the current folder |
| `git add -A` | every change in the repository |
| `git add -u` | changes to already tracked files only |

`git add .` is convenient and dangerous. In a large project it can sweep in logs, build output, editor files, and secrets.

Use it deliberately, after checking `git status`, or not at all.

---

## Stage part of a file

Sometimes one file contains two unrelated changes. You want two commits.

Git can stage selected hunks:

```bash
git add -p menu.txt
```

Git shows one change at a time and asks:

```text
Stage this hunk [y,n,q,a,d,j,J,g,/,e,?]?
```

Common answers:

| Key | Meaning |
|---|---|
| `y` | stage this hunk |
| `n` | do not stage this hunk |
| `s` | split into smaller hunks when possible |
| `q` | quit without staging the rest |
| `?` | show help |

This is how you keep a price change and a spelling fix in separate commits even though they touched the same file.

If `git add -p` feels awkward at first, use it on a disposable file until the rhythm is familiar. It is one of the highest-value Git skills.

---

## Write a message someone can use

A commit message is not a label for you. It is a message to the next person who investigates the history, including future you.

### A useful default

```text
Short imperative summary

Why the change was needed, if the summary does not explain it.
What behaviour changed, if it is not obvious from the code.
```

Example:

```bash
git commit -m "Raise coffee price to 3.00" -m "Supplier cost increased; tea stays unchanged."
```

The first `-m` is the subject. The second is the body.

### Good and weak subjects

| Weak | Better |
|---|---|
| `update` | `Raise coffee price to 3.00` |
| `fix` | `Reject empty password on login` |
| `changes` | `Move opening time to 08:00` |
| `final` | `Add weekend hours to menu` |

A good subject:

- is short;
- uses imperative mood ("Add", "Fix", "Remove", not "Added" or "Fixes");
- says what changed, not which files you touched;
- can stand alone in `git log --oneline`.

### Avoid

- `asdf`, `test`, `stuff`;
- "fixed the thing" with no object;
- a subject that describes ten unrelated changes;
- mixing formatting, refactoring, and behaviour in one commit.

Lesson 07 shows how these messages look when someone reads the history later.

---

## Keep noise out with `.gitignore`

Some files should never be committed:

- secrets: `.env`, keys, tokens;
- generated output: `dist/`, `build/`, `coverage/`;
- dependencies: `node_modules/`;
- logs and temporary files: `*.log`, `*.tmp`;
- editor and OS noise: `.DS_Store`, `.idea/`.

Create a `.gitignore`:

```bash
printf '*.log\n.env\nnode_modules/\nbuild/\n' > .gitignore
```

Now create examples:

```bash
printf 'debug line\n' > debug.log
printf 'API_KEY=not-a-real-key\n' > .env
```

Run:

```bash
git status --short
```

You should see `.gitignore` and the still-unstaged `hours.txt`, but not `debug.log` or `.env`.

Confirm why a file is ignored:

```bash
git check-ignore -v debug.log
```

```text
.gitignore:1:*.log	debug.log
```

To see ignored files anyway:

```bash
git status --ignored
```

### `.gitignore` patterns

| Pattern | Ignores |
|---|---|
| `*.log` | every file ending in `.log`, in every folder |
| `/debug.log` | only `debug.log` at the repository root |
| `build/` | the `build` folder |
| `**/temp/` | every `temp` folder at any depth |
| `!important.log` | re-includes a file excluded by an earlier rule |

Order matters. A later rule can override an earlier one.

### `.gitignore` is not a history eraser

If a file was already committed, adding it to `.gitignore` does not remove it from history. Git still tracks it.

Check with:

```bash
git ls-files | grep '.env'
```

If it is tracked, stop tracking it:

```bash
git rm --cached .env
```

Then commit the removal. The file stays on disk but leaves future commits. The old commit still contains the secret, so rotate the credential. Lesson 16 covers the security side.

---

## Commit, then verify

Commit the price change first, then the `.gitignore` on its own:

```bash
git commit -m "Raise coffee price to 3.00"

git add .gitignore
git commit -m "Ignore logs and local environment files"
```

Check:

```bash
git log --oneline
git status --short
```

The price change is recorded. `hours.txt` is still modified, `debug.log` and `.env` are ignored, and `notes.txt` (if you created one) remains untracked.

A useful check after every commit:

```bash
git show --stat HEAD
```

This shows the commit message and the files it actually touched. If you see a file you did not intend, investigate before continuing.

---

## One idea per commit

Suppose you changed:

- the coffee price;
- the opening hours;
- a typo in `README.md`.

Three unrelated ideas. Prefer three commits:

```bash
git add menu.txt
git commit -m "Raise coffee price to 3.00"

git add hours.txt
git commit -m "Open on Saturdays"

git add README.md
git commit -m "Fix cafe name typo"
```

Why this matters:

- a revert of one change does not drag the others with it;
- review is smaller and clearer;
- `git log` becomes a readable history;
- a future bug can be traced to one decision.

A commit does not need to be tiny. It needs to be **coherent**.

If you commit and then notice a mistake, Lesson 09 covers amending and the other undo options. Do not amend a commit that other people already have.

---

## Commands worth remembering

| Command | What it does | When to use |
|---|---|---|
| `git add <file>` | stage one file | normal selective commit |
| `git add -p <file>` | stage selected hunks | splitting one file into commits |
| `git add -u` | stage tracked-file changes | skipping untracked noise |
| `git add -A` | stage every change in the repository | rare, after careful review |
| `git diff --staged` | show what the next commit will record | before every commit |
| `git commit -m "subject"` | create the commit | normal workflow |
| `git commit -m "subject" -m "body"` | add a body | when the why needs explanation |
| `git show --stat HEAD` | verify the last commit | after committing |
| `git check-ignore -v <file>` | explain why a file is ignored | `.gitignore` debugging |
| `git rm --cached <file>` | stop tracking without deleting | already-committed file |
| `git ls-files` | list tracked files | checking whether a file is tracked |

---

## Where people get stuck

### "I staged the folder, so I staged the change"

`git add .` stages everything under the current folder, including files you have not reviewed. Check `git status` and `git diff --staged` first.

### "A commit message is just a label"

It is the primary evidence future investigators have. `update` tells them nothing.

### "`.gitignore` removes a file from history"

No. It only stops untracked files from being reported. A tracked file stays tracked until you `git rm --cached` it.

### "A secret removed in a later commit is safe"

No. The old commit still contains it. Rotate the credential and treat it as exposed.

### "One commit should contain all my work for the day"

Prefer one coherent idea per commit. A day of unrelated edits is hard to review, revert, or explain.

### "`git commit -a` is a shortcut for review"

`git commit -a` stages tracked-file changes and commits immediately. It skips the staging review and ignores untracked files. Use it only when you already know the state.

---

## When it looks wrong

| Symptom | First check | Likely cause |
|---|---|---|
| The commit contains an unexpected file | `git show --stat HEAD` | `git add .` or a stale staged file |
| `nothing to commit` but files changed | `git status --ignored` | files are ignored, or changes are untracked and unstaged |
| A file will not disappear from status after `.gitignore` | `git ls-files <file>` | the file is already tracked |
| `git add -p` is confusing | `git diff` first | decide which hunks belong together before staging |
| The commit message is wrong | `git log -1` | amend only if the commit is not shared |
| A secret was committed | `git log --all -- <file>` | rotate it; removal from history is a separate operation |
| Staged content is older than the file | `git diff --staged` | the file was edited after staging |

---

## What you should be able to say

- why a commit records the staging area, not the working tree;
- how to review a commit before creating it;
- the difference between `git add <file>`, `git add .`, `git add -u`, and `git add -A`;
- how to stage part of a file;
- what makes a commit message useful;
- how `.gitignore` works, and why it does not untrack an existing file;
- why one coherent change per commit matters;

---

## Check yourself

- [ ] I staged one file while leaving another modified.
- [ ] I reviewed `git diff --staged` before committing.
- [ ] I split a file's changes with `git add -p`.
- [ ] I wrote a subject and a body that explain the change.
- [ ] I ignored a log file and a secret, and proved it with `git check-ignore`.
- [ ] I demonstrated that `.gitignore` does not untrack an existing file.
- [ ] I turned three unrelated edits into three commits.
- [ ] I verified a commit with `git show --stat HEAD`.

---

## Next

Lesson 07 teaches you to read the history you just created: who changed what, when, and why.
