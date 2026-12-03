# 07 — Reading Your Project's History — Practice Drills

## Drill rule

**Question → Evidence → Answer.**

Do not scroll through history hoping to recognise something. Start with a question, choose the narrowest log command, and answer from the output.

## Practice setup

Build a six-commit history:

```bash
mkdir git-history-drills
cd git-history-drills
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"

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

git mv menu.txt drinks.txt
git commit -m "Rename menu to drinks"

printf '# The Mountain Cafe\n' > README.md
git add README.md
git commit -m "Rename cafe in README"
```

Record for every mission:

```text
Question:
Command:
Evidence:
Answer:
```

---

## Mission 1 — Read the compact history

### Question

What are the six commits, newest first?

### Do

```bash
git log --oneline
```

### Verify

You should see six lines. The newest is `Rename cafe in README`.

Answer:

- Which commit is `HEAD`?
- Which commit is oldest?
- How many commits touched the cafe files?

### If it goes wrong

If you see fewer than six commits, check `git status` and `git branch --show-current`. You may be on a different branch or missing a commit.

---

## Mission 2 — Read one commit in full

### Question

What exactly did the price change commit do?

### Do

```bash
git log --oneline --grep="price"
git show <commit-id>
```

Use the ID from the first command.

### Verify

`git show` should display:

- the commit metadata;
- the message;
- the diff from `2.50` to `3.00`.

Answer:

- What file changed?
- What was the old value?
- Did the commit change anything else?

### Record

Which part of the output is the message, and which part is the diff?

---

## Mission 3 — Move backwards with `HEAD~`

### Question

What did the repository contain two commits ago?

### Do

```bash
git show --stat HEAD
git show --stat HEAD~1
git show --stat HEAD~2
```

### Verify

Each command shows a different commit. `HEAD~2` is two parents back.

Answer:

- Which commit is `HEAD~2`?
- What files did it change?
- Why is `HEAD~2` not necessarily "two days ago"?

---

## Mission 4 — Read a file at an older commit

### Question

What did the menu contain before cheesecake was added?

### Do

```bash
git log --oneline --follow -- drinks.txt
git show HEAD~3:menu.txt
```

### Verify

The file content should show only coffee and tea, without cheesecake.

### If it goes wrong

If Git reports `pathspec ... did not exist`, the file had a different name at that commit. Check the path used before the rename:

```bash
git log --follow --oneline -- drinks.txt
git show <commit>:<old-path>
```

### Record

Why does `git show <commit>:<path>` not modify your working tree?

---

## Mission 5 — Follow a rename

### Question

What happened to `menu.txt`?

### Do

```bash
git log --oneline -- drinks.txt
git log --follow --oneline -- drinks.txt
```

### Verify

Without `--follow`, the history begins at the rename. With `--follow`, it continues back through `menu.txt`.

Answer:

- Which commit renamed the file?
- How many commits touched the file under its old name?
- Why does Git need `--follow` here?

---

## Mission 6 — See the actual patch

### Question

Which lines changed in the hours file, and when?

### Do

```bash
git log -p -- hours.txt
```

Then narrow it:

```bash
git log --stat -- hours.txt
```

### Verify

You should see the addition of Saturday hours.

Answer:

- Which commit changed the hours?
- What exactly was added?
- Did the commit touch any other file?

---

## Mission 7 — Filter by author and date

### Question

Can you find the price change by author and date instead of by message?

### Do

```bash
git log --oneline --author="Practice"
git log --oneline --since="1 week ago"
git log --oneline --until="2099-01-01"
```

### Verify

All commits were made by the practice identity and within the last week, so each filter should return results.

Now try a filter that should return nothing:

```bash
git log --oneline --author="Nobody"
```

### Record

What is the difference between filtering by author and filtering by committer? (You do not need to configure a separate committer to answer.)

---

## Mission 8 — See the shape of history

### Question

What does the history look like when a branch exists?

### Do

```bash
git switch -c feature/tea
printf 'Green tea 2.50\n' >> drinks.txt
git add drinks.txt
git commit -m "Add green tea"

git switch main
printf 'Herbal tea 2.50\n' >> drinks.txt
git add drinks.txt
git commit -m "Add herbal tea"

git log --oneline --graph --decorate --all
```

### Verify

The graph should show two lines of development that share a common ancestor.

Answer:

- Where did the branch start?
- Which commit is only on `feature/tea`?
- Which commit is only on `main`?
- What does `--all` add to the output?

### If it goes wrong

If the graph is a straight line, check that both commits exist and that you are passing `--all`.

---

## Mission 9 — Filter by message

### Question

Which commits mention tea or price?

### Do

```bash
git log --oneline --all --grep="tea"
git log --oneline -i --grep="PRICE"
```

### Verify

`--grep` searches messages, not file contents. The uppercase search needs `-i`. `--all` includes the branch commit that is not on `main`.

Answer:

- Did `--grep="tea"` find the commits that added tea to the file? Why or why not?
- Which command would search the content instead? (Preview: Lesson 20.)

---

## Mission 10 — Boss: investigate a change

### Scenario

A customer says the coffee price changed without warning. Management asks:

1. When did it change?
2. What was the old price?
3. Which commit made the change?
4. Did that commit change anything else?
5. Was the reason recorded?

### Do

Investigate using only history commands.

Start broad:

```bash
git log --oneline --follow -- drinks.txt
```

Then narrow:

```bash
git log -p --follow -- drinks.txt
```

Inspect the suspect commit:

```bash
git show --stat <commit-id>
git show <commit-id>
```

Check the previous version. The file was still called `menu.txt` before the rename:

```bash
git show <commit-id>~1:menu.txt
```

### Verify

Your answer should cite:

- the commit ID;
- the commit message;
- the before and after values;
- any other files in the commit;
- whether the message explained why.

### If it goes wrong

If the price change is not visible in the current file history, check whether the file was renamed and use `--follow`.

---

## Break-it exercise

1. In a disposable repository, make five commits with messages such as `update`, `fix`, `changes`, `stuff`, and `final`.
2. Try to find the commit that changed a specific value using only `--grep`.
3. Explain why the investigation fails.
4. Rewrite the messages in a new repository and repeat the search.

Do not rewrite shared history for this exercise. Build a new repository instead.

---

## Troubleshooting drill

For each question, choose the narrowest command:

| Question | Your command |
|---|---|
| What changed in the last commit? | |
| What did this file look like three commits ago? | |
| Which commits touched this file? | |
| Which commits mention "login"? | |
| What changed on this branch but not on main? | |
| Which commit introduced this line? | |
| What does the whole graph look like? | |

Write the command and the reason before running it.

---

## Independent challenge

Without a recipe:

1. Build a history with at least six commits and one renamed file.
2. Answer these questions using only Git commands:
   - What is the oldest commit?
   - Which commit renamed the file?
   - What did the file contain before the rename?
   - Which commits mention a specific word in their message?
   - Which commit changed a specific value?
3. Present the evidence for each answer: commit ID, command, and relevant output.

---

## Reflection

1. Why is `git log` newest-first by default?
2. When is `--oneline` enough, and when do you need `-p`?
3. Why does `--follow` matter for renamed files?
4. What is the difference between searching messages and searching content?
5. Why is a commit message part of the evidence, not decoration?
6. What does `--all` change about the history you see?

---

## Mastery check

- [ ] I read both the full log and the compact log.
- [ ] I explained `HEAD`, `HEAD~1`, and a short commit ID.
- [ ] I inspected a commit's metadata, message, and diff.
- [ ] I found the history of one file.
- [ ] I followed a file across a rename.
- [ ] I viewed a file as it existed at an older commit.
- [ ] I filtered by message, author, and date.
- [ ] I drew a branch graph with `--graph --all`.
- [ ] I investigated a real change and proved the before and after state.
