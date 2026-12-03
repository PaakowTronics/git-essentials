# 07 — Reading Your Project's History

## The problem

History is evidence, not nostalgia.

A repository's commits answer practical questions:

- When did this behaviour change?
- Who changed it, and what did they say about it?
- What else changed in the same commit?
- Which commit introduced this file?
- What did the file look like before the change?

This lesson teaches you to investigate those questions with `git log` and `git show` instead of guessing.

## Before you start

From Lessons 05 and 06:

- how to read `git status`;
- how to stage and commit deliberately;
- how to write a useful commit message;
- what `HEAD` means: the commit your current branch points to.

---

## A commit is a labelled snapshot

A commit is a labelled snapshot with a parent.

```text
A ─── B ─── C ─── D
                    ▲
                   HEAD
```

Each commit stores:

- a unique ID;
- the complete project snapshot;
- the parent commit ID;
- the author and date;
- the commit message.

The history is the chain of parents. `git log` walks that chain backwards from `HEAD`.

> **`git log` answers: what happened before this point?**

---

## Read the default log

Create a practice history:

```bash
mkdir git-history-lab
cd git-history-lab
git init -b main
printf '# Mountain Cafe\n' > README.md
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
printf 'Mon-Fri 08:00-17:00\n' > hours.txt
git add README.md menu.txt hours.txt
git commit -m "Add initial cafe files"

printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Raise coffee price to 3.00"

printf 'Mon-Sat 08:00-17:00\n' > hours.txt
git add hours.txt
git commit -m "Open on Saturdays"

printf 'Cheesecake 4.50\n' >> menu.txt
git add menu.txt
git commit -m "Add cheesecake to menu"
```

If Git asks for an identity, set it locally:

```bash
git config user.name "Practice User"
git config user.email "practice@example.com"
```

Run:

```bash
git log
```

You will see one block per commit:

```text
commit 4f2c1a9b7d3e5f60718293a4b5c6d7e8f9012345 (HEAD -> main)
Author: Practice User <practice@example.com>
Date:   Mon Nov 30 10:00:00 2026 +0000

    Add cheesecake to menu

commit 9a8b7c6d5e4f30211f2e3d4c5b6a798807162534
Author: Practice User <practice@example.com>
Date:   Mon Nov 30 09:55:00 2026 +0000

    Open on Saturdays
```

The full ID is 40 hexadecimal characters. Yours will be different.

### What to notice

- The newest commit is first.
- `HEAD -> main` shows where the current branch points.
- The message is what you wrote.
- The author and date are stored in the commit.

---

## Compact history

The default log is verbose. For daily use:

```bash
git log --oneline
```

```text
4f2c1a9 Add cheesecake to menu
9a8b7c6 Open on Saturdays
2d1e0f4 Raise coffee price to 3.00
7c6b5a4 Add initial cafe files
```

`--oneline` shows:

- abbreviated commit ID;
- subject line.

Useful additions:

```bash
git log --oneline -3
git log --oneline --stat
git log --oneline -p
```

| Option | Shows |
|---|---|
| `-3` | only the three newest commits |
| `--stat` | files changed and line counts |
| `-p` | the actual patch |

Start with `--oneline`. Add detail only when the question requires it.

---

## Anatomy of a commit

Inspect the newest commit:

```bash
git show HEAD
```

`HEAD` means "the commit I am currently on".

The output has two parts:

1. commit metadata and message;
2. the diff from the parent.

To see only the metadata and changed files:

```bash
git show --stat HEAD
```

```text
commit 4f2c1a9...
Author: Practice User <practice@example.com>
Date:   ...

    Add cheesecake to menu

 menu.txt | 1 +
 1 file changed, 1 insertion(+)
```

To inspect an older commit, use its ID or a relative reference:

```bash
git show HEAD~1
git show HEAD~2
```

---

## Referring to commits

| Reference | Meaning |
|---|---|
| `HEAD` | current commit |
| `HEAD~1` | first parent of `HEAD` |
| `HEAD~2` | first parent of `HEAD~1` |
| `HEAD^` | same as `HEAD~1` for ordinary commits |
| `4f2c1a9` | abbreviated commit ID |
| `main` | the commit the branch currently points to |

`~` counts generations along the first-parent line. `^` selects a parent; for ordinary commits there is only one. Merges make the difference matter (Lesson 11).

### Short IDs

Git accepts the shortest unambiguous prefix:

```bash
git show 4f2c1a9
```

In a large repository, a very short prefix may be ambiguous. Git will tell you and ask for more characters. Copy the ID from `git log --oneline` when in doubt.

### A commit is not a branch

```text
main ──▶ D
HEAD ──▶ D
```

`main` is a pointer to `D`. `HEAD` points to `main`. Moving the branch moves what `HEAD` sees. The commits themselves do not change.

---

## History of one file

To see commits that touched a file:

```bash
git log --oneline -- menu.txt
```

The `--` separates commit options from the path. Without it, Git may interpret a filename as a branch name.

To follow a file across renames:

```bash
git log --follow --oneline -- menu.txt
```

The practice history above has no rename yet, so `--follow` shows the same commits. The drills add one so you can see the difference.

To see the actual changes to that file:

```bash
git log -p -- menu.txt
```

This is how you answer:

> When did the coffee price change, and what did the commit claim?

### See a file at an older commit

```bash
git show HEAD~2:menu.txt
```

This prints the file content at that commit. It does not change your working tree.

---

## Filter history by meaning

### By message

```bash
git log --oneline --grep="price"
```

`--grep` searches commit messages, not file contents. Add `-i` for case-insensitive matching:

```bash
git log --oneline -i --grep="coffee"
```

### By author

```bash
git log --oneline --author="Practice"
```

### By date

```bash
git log --oneline --since="2 weeks ago"
git log --oneline --until="2026-11-01"
```

### Oldest first

```bash
git log --oneline --reverse
```

### Custom format

```bash
git log --format="%h %ad %s" --date=short
```

| Placeholder | Meaning |
|---|---|
| `%h` | short commit ID |
| `%an` | author name |
| `%ad` | author date |
| `%s` | subject |

Filtering is only as good as the messages. A history full of `update` cannot be searched by meaning.

---

## See the shape of history

```bash
git log --oneline --graph --decorate --all
```

```text
* 4f2c1a9 (HEAD -> main) Add cheesecake to menu
* 9a8b7c6 Open on Saturdays
* 2d1e0f4 Raise coffee price to 3.00
* 7c6b5a4 Add initial cafe files
```

- `--graph` draws the parent relationships.
- `--decorate` shows branch and tag names.
- `--all` includes every ref, not just the current branch.

This becomes essential once branches exist (Lesson 10). For now, notice that the history is a line: each commit has one parent.

---

## Investigate a real question

Suppose a customer says the coffee price changed without warning.

Start broad:

```bash
git log --oneline -- menu.txt
```

Find a suspicious commit. In this four-commit history, the price change is `HEAD~2`:

```text
2d1e0f4 Raise coffee price to 3.00
```

Inspect it:

```bash
git show HEAD~2
```

Ask:

1. What exactly changed?
2. Did the message explain why?
3. Was anything else changed in the same commit?
4. What did the file look like before?

Check the previous version:

```bash
git show HEAD~3:menu.txt
```

Now you have evidence:

```text
Before: Coffee 2.50
After:  Coffee 3.00
Commit: Raise coffee price to 3.00
```

That is a history investigation. No guessing, no blame, no memory required.

---

## Commands worth remembering

| Command | What it does |
|---|---|
| `git log` | full history, newest first |
| `git log --oneline` | compact history |
| `git log --oneline -3` | three newest commits |
| `git log --stat` | files changed per commit |
| `git log -p` | patches per commit |
| `git log --oneline -- menu.txt` | history of one path |
| `git log --follow --oneline -- menu.txt` | history across renames |
| `git log --grep="text"` | search commit messages |
| `git log --author="name"` | filter by author |
| `git log --since="2 weeks ago"` | filter by date |
| `git log --oneline --reverse` | oldest first |
| `git log --oneline --graph --decorate --all` | graph of all refs |
| `git show <commit>` | metadata, message, and diff |
| `git show --stat <commit>` | metadata and changed files |
| `git show <commit>:<path>` | file content at that commit |

---

## Where people get stuck

### "`git log` shows all branches"

By default it shows the current branch's history. Add `--all` to include other refs.

### "`--grep` searches file contents"

No. It searches commit messages. Searching changes in content is a different tool (Lesson 20).

### "`HEAD~1` means yesterday"

No. It means one parent commit back, regardless of time.

### "A short commit ID is always unique"

Usually, but not guaranteed in a large repository. Git will complain if the prefix is ambiguous.

### "`git log -- file` and `git log file` mean the same thing"

Use `--`. Without it, Git may treat the word as a branch or revision.

### "History is only useful for blame"

History is evidence for debugging, review, release notes, and recovery. The goal is to answer questions, not to assign fault.

### "A commit message does not matter once the code is written"

It is the only explanation stored with the snapshot. A vague message makes every future investigation slower.

---

## When it looks wrong

| Symptom | First check | Likely cause |
|---|---|---|
| `git log` shows fewer commits than expected | `git branch --show-current`, `git log --all --oneline` | you are on a different branch |
| A file's history stops at a rename | `git log --follow -- <file>` | Git does not follow renames without `--follow` |
| `--grep` finds nothing | `git log --oneline -i --grep="text"` | case, or the text is not in a message |
| A commit ID is unknown | `git log --oneline --all` | wrong branch or mistyped prefix |
| `git show <file>` does nothing useful | `git show HEAD:<file>` | `git show` expects a commit unless told otherwise |
| Dates look wrong | `git log --format="%h %ad %s" --date=iso` | time zone or author date confusion |

---

## What you should be able to say

- what a commit stores;
- how `HEAD`, `HEAD~1`, and a commit ID refer to a commit;
- the difference between `git log`, `git show`, and `git log -p`;
- how to find the history of one file;
- why `--` matters before a path;
- how to filter by message, author, and date;
- why `--graph --all` matters once branches exist;
- how to prove when and why a value changed.

---

## Check yourself

- [ ] I can read `git log` and `git log --oneline`.
- [ ] I can explain `HEAD`, `HEAD~1`, and a short commit ID.
- [ ] I can inspect a commit with `git show`.
- [ ] I can find the history of one file, including across a rename.
- [ ] I can search commit messages with `--grep`.
- [ ] I can filter by author and date.
- [ ] I can view a file as it existed at an older commit.
- [ ] I can investigate a change and prove the before and after state.

---

## Practical Lab

For a reproducible history-investigation exercise, use [Lab 04 — History Investigation](../labs/04-history-lab/README.md).

## Next

Lesson 08 turns history inspection into comparison: reading diffs, comparing commits and branches, and finding exactly which lines changed.
