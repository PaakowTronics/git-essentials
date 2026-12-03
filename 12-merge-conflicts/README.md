# 12 — Merge Conflicts: When Git Needs Your Help

A conflict is not a failure. It is Git refusing to guess.

Two branches changed the same part of the same file in different ways. Git could pick one. It will not, because picking the wrong price, permission check, or configuration value is worse than asking.

Your job is to make the decision and prove it.

## Cause one

Use a disposable repository:

```bash
mkdir conflict-lab
cd conflict-lab
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Add menu"

git switch -c feature/price
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 3.00"

git switch main
printf 'Coffee 3.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 3.50"
```

Now merge:

```bash
git merge feature/price
```

```text
Auto-merging menu.txt
CONFLICT (content): Merge conflict in menu.txt
Automatic merge failed; fix conflicts and then commit the result.
```

The repository is now in a merge state. `HEAD` is still `main`. Git has combined everything it could and left the overlapping part for you.

---

## The markers are a question

Open the file:

```text
<<<<<<< HEAD
Coffee 3.50
=======
Coffee 3.00
>>>>>>> feature/price
```

Read it like this:

```text
<<<<<<< HEAD          start of your side (main)
Coffee 3.50           your value
=======               divider
Coffee 3.00           their value (feature/price)
>>>>>>> feature/price  end of their side
```

Git is showing both candidates in place. The markers are not part of the file you want to keep. They are scaffolding for the decision.

If you want the common ancestor too:

```bash
git checkout --conflict=diff3 menu.txt
```

That adds a `|||||||` section with the base version. Useful when both sides look reasonable and you need to know what changed.

---

## Inspect before editing

```bash
git status
```

```text
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   menu.txt
```

List the unresolved files:

```bash
git diff --name-only --diff-filter=U
```

See what each side changed relative to the base:

```bash
git diff --ours
git diff --theirs
git diff --base
```

`--ours` is the current branch (`main` during this merge). `--theirs` is the branch being merged (`feature/price`).

A warning that saves pain later: during a **rebase**, "ours" and "theirs" refer to different sides than most people expect. Do not use `--ours`/`--theirs` by reflex. Read the diff.

---

## Make a decision

You are not required to choose one side. The correct final content can be a third value.

Suppose the supplier price justifies `3.25`. Edit `menu.txt` to:

```text
Coffee 3.25
Tea 2.00
```

No markers. Then:

```bash
git add menu.txt
git status
```

```text
All conflicts fixed but you are still merging.
  (use "git commit" to conclude merge)
```

Complete the merge:

```bash
git commit
```

or:

```bash
git merge --continue
```

Both work. The editor opens with a merge message. Add a sentence explaining the decision if it is not obvious:

```text
Merge branch 'feature/price'

Resolve coffee price at 3.25: supplier cost increased, but 3.50 was not approved.
```

Save and close. Then verify:

```bash
git log --oneline --graph --decorate -5
git show --stat HEAD
cat menu.txt
```

The commit has two parents. The file contains your decision. The branches are integrated.

---

## Backing out

If you realise you merged the wrong branch, or you are not ready to decide:

```bash
git merge --abort
```

That returns the repository to the state before the merge started. It does not change either branch's commits.

`--abort` only works while the merge is in progress. After you commit, the merge is part of history, and undoing it is a different operation (Lesson 09).

Do not use `git reset --hard` as your first response to a conflict. It can discard work you meant to keep, including edits you made while resolving.

---

## Choosing a whole side

Sometimes one side is simply correct. Git can restore that version:

```bash
git restore --ours menu.txt
```

or:

```bash
git restore --theirs menu.txt
```

That resolves the file to one side, but you still need to stage it and complete the merge.

Use this when the decision really is "keep ours" or "keep theirs". Do not use it to avoid reading the diff. The whole point of the conflict is that the two versions differ in a way someone must understand.

---

## Other kinds of conflict

Content conflicts are the common case. You may also meet:

### Delete/modify

One branch deleted a file; the other changed it. Git asks whether the file should exist. The final answer might be "keep the modified file", "delete it", or "move the content somewhere else".

### Add/add

Both branches created the same path with different content. Same markers, same decision.

### Rename/rename

Both branches renamed the same file differently. Git may leave one path and a conflict; inspect `git status` and `git log --merge`.

### Binary files

Git cannot merge binary content line by line. It presents a conflict and asks you to choose one version, regenerate the file, or resolve it outside Git.

For all of these, the routine is the same:

```text
inspect → decide → edit → test → stage → continue
```

---

## Find what is left

Before committing, search for markers you missed:

```bash
git grep -n '<<<<<<<'
git grep -n '======='
git grep -n '>>>>>>>'
```

`git diff --check` catches whitespace errors, not conflict markers. Do not rely on it for this.

Check the unresolved list again:

```bash
git diff --name-only --diff-filter=U
```

If it is empty, everything has been staged.

Then test the project. A merge that compiles but returns the wrong price is still a bad merge. Run the test, open the page, check the config. The conflict resolution is not finished until the behaviour is correct.

---

## Where people get stuck

**"I deleted the markers and committed."**
Deleting markers is not deciding. You may have left both values, half a value, or the wrong one. Read the diff and test the result.

**"I chose `--ours` because it was faster."**
That is a valid decision only if you know ours is correct. During a rebase, the labels can be reversed relative to your intuition.

**"`git merge --abort` does not work."**
The merge may already be committed, or you may be in a rebase or cherry-pick instead. Check `git status` for which operation is in progress.

**"The conflict is in a binary file."**
Git cannot line-merge it. Choose a version, regenerate it, or resolve it with the tool that owns the format.

**"I resolved it, but the tests fail."**
The conflict is a content decision, not just a text cleanup. Inspect the final behaviour, not only the absence of markers.

**"I have 40 conflicted files."**
Work one file at a time. Use `git diff --name-only --diff-filter=U` as the queue. Do not stage a file until you have read it. If the merge is too large, abort and split the work.

---

## Commands worth remembering

| Command | Use it for |
|---|---|
| `git status` | see which operation is in progress and which files are unmerged |
| `git diff --name-only --diff-filter=U` | list unresolved files |
| `git diff --ours` | compare the working file with your side |
| `git diff --theirs` | compare with the other side |
| `git diff --base` | compare with the common ancestor |
| `git checkout --conflict=diff3 <file>` | recreate markers with the base section |
| `git restore --ours <file>` | take your side of the file |
| `git restore --theirs <file>` | take their side of the file |
| `git add <file>` | mark a file resolved |
| `git merge --continue` | complete the merge after staging |
| `git commit` | complete the merge with a message |
| `git merge --abort` | cancel the merge |
| `git grep -n '<<<<<<<'` | find leftover markers |
| `git log --merge` | inspect commits involved in the conflict |

---

## Check yourself

- [ ] I can cause a content conflict on purpose.
- [ ] I can explain what `HEAD`, `=======`, and the branch name mean in the markers.
- [ ] I can resolve a conflict with a third value, not just one side.
- [ ] I can stage the resolution and complete the merge.
- [ ] I can abort a merge safely.
- [ ] I know when `--ours` and `--theirs` are appropriate.
- [ ] I know they can be misleading during a rebase.
- [ ] I can find leftover conflict markers.
- [ ] I test the result, not just the absence of markers.

---

## Lab

[Lab 06 — Conflict Resolution](../labs/06-conflict-lab/README.md) gives you a deliberate conflict to resolve from scratch.

## Next

Lesson 09 is the undo lesson: restoring files, moving commits, reverting published history, and knowing which of those is safe.
