# 05 — What Does Git See?

## The problem

Learn to read a repository the way Git reads it.

By the end of this lesson, you should be able to look at a project and answer:

- which files does Git know about?
- which changes are staged for the next commit?
- which changes are only in the working tree?
- what is untracked?
- what is Git deliberately not seeing?

`git status` is the main tool, but the goal is not to memorise its output. The goal is to understand the three places Git compares.

## Before you start

From Lesson 04:

- how to create a folder and files;
- how to run `git init`;
- what the `.git` directory represents;
- how to run `git status`.

You do not need to have made a commit yet.

---

## The three places Git compares

Git does not store a folder. It stores snapshots of content.

At any moment, Git compares three places:

```text
Working tree            Staging area              Repository
(your files)            (the index)               (commits)

   edit  ──git add──▶   prepare  ──git commit──▶   record
```

| Place | What it holds | How `git status` reports it |
|---|---|---|
| Working tree | the files you can open and edit | `Changes not staged for commit` |
| Staging area | the changes selected for the next commit | `Changes to be committed` |
| Repository | the last commit on the current branch | the baseline Git compares against |

A file that is in none of these places is **untracked**.

The whole lesson is one idea:

> **`git status` is a comparison, not a file listing.**

---

## What `git status` actually compares

When you run `git status`, Git is really answering three questions:

1. **What is in the staging area that is not in the last commit?**
   → `Changes to be committed`

2. **What is in the working tree that is not in the staging area?**
   → `Changes not staged for commit`

3. **What file exists in the working tree but is in neither place?**
   → `Untracked files`

Everything else in the output is a hint about how to change one of those states.

This is why the same file can appear twice at once. The file in your folder and the copy in the staging area can differ.

---

## Start from a repository you understand

Use the practice repository from Lesson 04:

```text
mountain-cafe/
├── README.md
├── menu.txt
└── hours.txt
```

If you do not have it, create it now:

```bash
mkdir mountain-cafe
cd mountain-cafe
git init -b main
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
printf 'Mon-Fri 08:00-17:00\n' > hours.txt
```

Confirm where you are:

```bash
pwd
ls -la
```

Run:

```bash
git status
```

You should see something close to:

```text
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md
        hours.txt
        menu.txt

nothing added to commit but untracked files present (use "git add" to track)
```

The exact branch name may be `main` or `master`. The exact hint text can change between Git versions. The structure is what matters.

### What to notice

- `No commits yet` means the repository exists but has no history.
- All three files are listed under **Untracked files**.
- Git is not saying the files are wrong. It is saying: *I have not been told to include these in a snapshot.*

---

## Untracked files

An **untracked** file is a file that exists in the working tree but is not in the staging area and not in the last commit.

Git sees it, but it is not part of the project history.

```text
Untracked
   │
   ├── git add ──▶ staged ──git commit──▶ tracked in history
   │
   └── left alone ──▶ still untracked
```

### Untracked is not the same as ignored

- **Untracked**: Git shows the file and offers to track it.
- **Ignored**: a `.gitignore` rule tells Git to stop reporting the file.

Ignored files are covered in Lesson 06. For now, remember that `??` means *untracked*, not *ignored*.

### Short status

```bash
git status --short
```

Output:

```text
?? README.md
?? hours.txt
?? menu.txt
```

`??` means untracked.

---

## Staging selects what the next commit will contain

Stage one file:

```bash
git add menu.txt
```

Run status again:

```bash
git status
```

```text
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   menu.txt

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md
        hours.txt
```

Now `menu.txt` has moved from **untracked** to **staged**.

Short status:

```text
A  menu.txt
?? README.md
?? hours.txt
```

The first column is the staging area. `A` means *added*.

### Staging is a selection, not a save

`git add` does not save your work permanently. It copies the current content of the file into the staging area.

If you edit the file after staging it, the staging area still holds the old version.

That is the next part.

---

## One file, two states at once

Edit the staged file:

```bash
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
```

Run status:

```bash
git status
```

```text
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
        new file:   menu.txt

Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
        modified:   menu.txt

Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md
        hours.txt
```

This is the most important output in the lesson.

`menu.txt` appears **twice** because two different versions exist:

| Version | Where it lives | What Git will do |
|---|---|---|
| `Coffee 2.50` | staging area | included if you commit now |
| `Coffee 3.00` | working tree | **not** included until you stage it again |

Short status:

```text
AM menu.txt
?? README.md
?? hours.txt
```

`A` in the first column: the file is added to the staging area.
`M` in the second column: the working-tree copy has been modified since.

### See the difference

```bash
git diff
```

shows working tree versus staging area: the `2.50 → 3.00` change.

```bash
git diff --staged
```

shows staging area versus the last commit: the new file as it was first staged.

Lesson 08 goes deeper into `git diff`. For now, use these two commands to prove which version is which.

Stage the new version:

```bash
git add menu.txt
```

Then:

```bash
git status --short
```

```text
A  menu.txt
?? README.md
?? hours.txt
```

The `M` in the second column is gone because the working tree and staging area now agree.

---

## Committing records the staged snapshot

Before your first commit, Git needs to know who you are. If you have not configured an identity yet:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

Lesson 16 explains commit email and privacy. For now, a name and email are enough to make a local commit.

Commit:

```bash
git commit -m "Add menu"
```

Git records the staged content. Run status:

```bash
git status
```

```text
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
        README.md
        hours.txt

nothing added to commit but untracked files present (use "git add" to track)
```

`menu.txt` is gone from the output because all three places now agree about it:

- the working tree has the committed content;
- the staging area matches the commit;
- the commit contains the file.

The two other files are still untracked.

Confirm:

```bash
git log --oneline
```

```text
8c1f2ab Add menu
```

The exact commit ID will be different on your computer. That is normal.

### The three states after a commit

```text
             staged?     in a commit?     status
menu.txt       no            yes          clean
README.md      no            no           untracked
hours.txt      no            no           untracked
```

A tracked file is clean when the working tree, staging area, and last commit agree.

Lesson 06 covers committing as a workflow: choosing what to stage, writing useful messages, and keeping noise out of history.

---

## Reading short status

`git status --short` uses two columns:

```text
XY path
││
│└── working tree versus staging area
└─── staging area versus last commit
```

Common codes:

| Code | Meaning |
|---|---|
| `??` | untracked |
| `A ` | added to the staging area |
| `M ` | modified in the staging area |
| ` M` | modified in the working tree, not staged |
| `MM` | staged, then modified again |
| `AM` | added to the staging area, then modified again |
| `D ` | deletion staged |
| ` D` | deletion in the working tree, not staged |
| `R ` | rename staged |
| `!!` | ignored (only shown with `--ignored`) |

The space matters. `M ` and ` M` are different states.

---

## Deleted and renamed files

Deletion and rename only make sense for tracked files. Commit the two remaining files first:

```bash
git add README.md hours.txt
git commit -m "Add remaining files"
```

### Deleted

Remove a tracked file:

```bash
rm hours.txt
```

Status:

```text
Changes not staged for commit:
        deleted:    hours.txt
```

Short status:

```text
 D hours.txt
```

The space in the first column means the deletion is not staged yet. Stage it with:

```bash
git add hours.txt
```

or:

```bash
git rm hours.txt
```

Then:

```text
D  hours.txt
```

The deletion is now part of the next commit.

### Renamed

`menu.txt` is tracked, so it can be renamed with Git:

```bash
git mv menu.txt drinks.txt
```

Status:

```text
Changes to be committed:
        renamed:    menu.txt -> drinks.txt
```

Short status:

```text
R  menu.txt -> drinks.txt
```

Git does not store a special "rename" object. It records the old path as deleted and the new path as added, then **detects** the rename when the content is similar enough. This is why a heavily edited file may appear as a delete plus an add instead of a rename.

Commit both changes so the repository returns to a clean state:

```bash
git commit -m "Remove hours and rename menu"
```

---

## What Git does not see

This is where the lesson title becomes literal.

### Git does not see empty folders

```bash
mkdir empty-folder
git status
```

The folder does not appear. Git tracks file content, not directories. A folder exists in a commit only because a file inside it does.

If you need an empty folder in a repository, the usual convention is a placeholder file such as `.gitkeep`. Git has no special rule for that name; it is just a file.

### Git does not see timestamps

```bash
touch README.md
git status
```

No change is reported. `touch` updates the file's modification time, but the content is unchanged. Git compares content, not clocks.

### Git does not see ignored files

Once a `.gitignore` rule matches a file, `git status` stops reporting it. The file is still there; Git is deliberately quiet about it.

### Git does not see the remote

`git status` compares your working tree, staging area, and local commits. It does not contact GitHub. A repository can be clean locally and still be behind the remote. Fetching is a separate operation (Lesson 18).

---

## Repository boundaries

The `.git` directory marks the root of a repository. Git commands work anywhere inside that root.

Check the root:

```bash
git rev-parse --show-toplevel
```

Leave the repository:

```bash
cd ..
git status
```

```text
fatal: not a git repository (or any parent up to mount point /)
```

The exact wording varies, but the meaning is consistent: Git searched this folder and every parent folder and found no `.git`.

Do not respond by running `git init` in a random folder. First ask:

1. Where am I?
2. Is this the folder I meant to work in?
3. Where is the repository root?

### Status paths follow your current folder

Inside a subfolder, `git status` shows paths relative to that subfolder. Git is still reporting the whole repository. Use `git rev-parse --show-toplevel` when you need to reorient.

---

## Commands worth remembering

| Command | What it does | When to use |
|---|---|---|
| `git status` | full comparison of working tree, staging area, and commit | before and after every important operation |
| `git status --short` | compact two-column view | quick checks, scripts |
| `git status --branch` | also shows branch and ahead/behind information | when remotes are involved |
| `git status --ignored` | also lists ignored files | when a file seems to be missing |
| `git add <file>` | copy the current file content into the staging area | selecting the next commit |
| `git restore --staged <file>` | remove a file from the staging area | changing your selection |
| `git diff` | working tree versus staging area | seeing unstaged edits |
| `git diff --staged` | staging area versus last commit | seeing what a commit would record |
| `git rev-parse --show-toplevel` | print the repository root | when you are lost |
| `git log --oneline` | list commits, newest first | confirming a commit exists |

---

## Where people get stuck

### "Untracked means ignored"

No. Untracked files are shown by default. Ignored files are hidden by a `.gitignore` rule.

### "`git status` lists all my files"

No. It lists differences and untracked files. A tracked, unchanged file does not appear.

### "I staged it, so my later edits are staged too"

No. Staging copies the content at the moment you run `git add`. Later edits create a new unstaged difference.

### "Working tree clean means the project has no files"

No. It means there are no tracked changes and no untracked files to report. The project can still contain many tracked files, and ignored files may still exist.

### "`git init` is the fix for 'not a git repository'"

Only if this folder is genuinely meant to become a repository. Running it in the wrong folder creates a repository you did not intend.

### "Git tracks folders"

Git tracks file content. Empty folders are invisible. A folder appears in history because files inside it were committed.

### "`git status` compares me with GitHub"

No. It compares local state. Use `git fetch` and then status to see remote divergence.

---

## When it looks wrong

| Symptom | First check | Likely cause |
|---|---|---|
| `fatal: not a git repository` | `pwd`, `ls -la`, `git rev-parse --show-toplevel` | wrong folder, or repository not initialised |
| A file you expected is missing from status | `git status --ignored` | the file is ignored, or you are in a different folder |
| The same file appears in two sections | `git diff` and `git diff --staged` | working tree and staging area hold different versions |
| Changes you staged are not in the commit | `git show --stat HEAD` | you edited after staging, or committed before staging |
| `nothing to commit, working tree clean` but a file changed | `git status --ignored` | the file is ignored |
| Status is noisy in a large repository | `git status --short` | too many files for the full view |
| Paths look wrong from a subfolder | `git rev-parse --show-toplevel` | status paths are relative to your current folder |

---

## What you should be able to say

- the three places Git compares;
- the difference between tracked, untracked, staged, and modified;
- why one file can appear in two sections at once;
- what each column of `git status --short` means;
- why `touch` does not create a change;
- why an empty folder does not appear;
- what `git status` does **not** tell you about the remote;
- how to find the repository root.

---

## Check yourself

- [ ] I can read a full `git status` output without guessing.
- [ ] I can explain `??`, `A `, `M `, ` M`, `AM`, and `MM`.
- [ ] I can stage a file, edit it again, and prove which version is staged.
- [ ] I can explain why a clean working tree can still contain untracked files.
- [ ] I can explain why Git ignores empty folders and timestamps.
- [ ] I can find the repository root from a subfolder.
- [ ] I can explain what `git status` does not compare.

---

## Next

Lesson 06 turns this state model into a workflow: staging deliberately, writing useful commit messages, and keeping noise out of history with `.gitignore`.
