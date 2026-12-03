# 12 — Merge Conflicts: When Git Needs Your Help — Practice Drills

## Start clean

```bash
mkdir conflict-drills
cd conflict-drills
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf 'Coffee 2.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Add menu"
```

Keep this repository. Some exercises create and abort merges; others add new files. When a merge is in progress, read `git status` before doing anything else.

---

## 1. Create the argument

```bash
git switch -c feature/price
printf 'Coffee 3.00\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 3.00"

git switch main
printf 'Coffee 3.50\nTea 2.00\n' > menu.txt
git add menu.txt
git commit -m "Set coffee to 3.50"

git merge feature/price
```

Before reading the output, predict:

- Will Git merge cleanly?
- Which file will conflict?
- Which operation is now in progress?

You should see a conflict in `menu.txt`.

---

## 2. Read the evidence

```bash
git status
git diff --name-only --diff-filter=U
cat menu.txt
```

Write down:

- what `HEAD` means right now;
- which side is `main`;
- which side is `feature/price`;
- which line is disputed.

Now compare:

```bash
git diff --ours
git diff --theirs
git diff --base
```

The output is noisy because the working file contains markers. Focus on the values, not the diff formatting.

Answer:

- What was the base value?
- What did each branch change it to?
- Is either side obviously correct?

---

## 3. Decide a third value

Do not pick 3.00 or 3.50. Suppose the approved price is `3.25`.

Edit `menu.txt` to:

```text
Coffee 3.25
Tea 2.00
```

Then:

```bash
git add menu.txt
git status
git commit
```

In the editor, add a sentence explaining the decision:

```text
Merge branch 'feature/price'

Resolve coffee price at 3.25: supplier cost increased, but 3.50 was not approved.
```

Save and close. Verify:

```bash
cat menu.txt
git log --oneline --graph --decorate -5
git show --stat HEAD
```

Answer:

- How many parents does the merge commit have?
- Did either branch's original commit change?
- Where is the evidence for the 3.25 decision?

---

## 4. Back out of a conflict

Create another conflict on a new pair of branches:

```bash
git switch -c feature/tea
printf 'Coffee 3.25\nTea 2.50\n' > menu.txt
git add menu.txt
git commit -m "Set tea to 2.50"

git switch main
printf 'Coffee 3.25\nTea 2.20\n' > menu.txt
git add menu.txt
git commit -m "Set tea to 2.20"

git merge feature/tea
```

Now abort:

```bash
git merge --abort
git status
cat menu.txt
```

Verify that `main` is back at `3.25 / 2.20` and the merge is gone.

Answer:

- Did `feature/tea`'s commit disappear?
- What state is the working tree in?
- When is `--abort` the right move?

---

## 5. Take one side deliberately

Create the conflict again:

```bash
git merge feature/tea
```

This time, decide that the feature value is correct.

```bash
git restore --theirs menu.txt
git add menu.txt
git status
git commit --no-edit
```

Check:

```bash
cat menu.txt
```

Now repeat with a new conflict and choose ours:

```bash
git switch -c feature/hours
printf 'Mon-Sat 08:00-17:00\n' > hours.txt
git add hours.txt
git commit -m "Open on Saturdays"

git switch main
printf 'Mon-Fri 08:00-18:00\n' > hours.txt
git add hours.txt
git commit -m "Open until 18:00"

git merge feature/hours
git restore --ours hours.txt
git add hours.txt
git commit --no-edit
cat hours.txt
```

Answer:

- When is taking a whole side legitimate?
- Why should you still read the diff first?
- What do `--ours` and `--theirs` mean during a merge?

Do not assume the same meaning during a rebase. Lesson 14 revisits that.

---

## 6. Find a marker you missed

Create a conflict:

```bash
git switch -c feature/promo
printf 'Coffee 3.25\nTea 2.20\nPromo: free cookie\n' > menu.txt
git add menu.txt
git commit -m "Add promo"

git switch main
printf 'Coffee 3.25\nTea 2.20\nPromo: free tea\n' > menu.txt
git add menu.txt
git commit -m "Add tea promo"

git merge feature/promo
```

Edit the file to keep one promotion, but deliberately leave one marker behind. Then stage it anyway:

```bash
git add menu.txt
git grep -n '<<<<<<<'
git grep -n '======='
git grep -n '>>>>>>>'
```

Git does not stop you from staging a file that still contains markers. It is your job to find them.

Now fix the file, stage it, and complete the merge:

```bash
git add menu.txt
git commit --no-edit
```

Answer:

- Why does `git add` accept a file with markers?
- Why is `git diff --check` not the right tool for finding them?
- What should you run before committing a resolution?

---

## 7. Delete/modify conflict

This one is about a file that one branch deleted while the other changed it.

```bash
git switch main
printf 'Old policy\n' > policy.txt
git add policy.txt
git commit -m "Add policy"

git switch -c feature/remove-policy
git rm policy.txt
git commit -m "Remove old policy"

git switch main
printf 'Updated policy\n' > policy.txt
git add policy.txt
git commit -m "Update policy"

git merge feature/remove-policy
git status
```

Git reports a modify/delete conflict. Decide:

- keep the updated file: `git add policy.txt`
- accept the deletion: `git rm policy.txt`

Choose one, complete the merge, and verify with `git log --stat`.

Answer:

- Which side deleted the file?
- Why can Git not decide this automatically?
- What would you check before accepting the deletion?

---

## 8. Add/add conflict

Both branches create the same new file with different content.

```bash
git switch main
printf 'Main version\n' > faq.txt
git add faq.txt
git commit -m "Add FAQ"

git switch -c feature/faq
printf 'Feature version\n' > faq.txt
git add faq.txt
git commit -m "Add feature FAQ"

git switch main
printf 'Main FAQ version\n' > faq.txt
git add faq.txt
git commit -m "Add main FAQ"

git merge feature/faq
cat faq.txt
```

Resolve with a merged version that contains both useful parts, then stage and commit.

Answer:

- Why is this called add/add?
- What was the common ancestor? (There was no file.)
- Why is choosing one side sometimes wrong here?

---

## 9. Boss: two files, one decision

Create a conflict in both `menu.txt` and `hours.txt`:

```bash
git switch -c feature/weekend
printf 'Coffee 3.25\nTea 2.20\nWeekend special\n' > menu.txt
printf 'Sat-Sun 09:00-15:00\n' > hours.txt
git add menu.txt hours.txt
git commit -m "Add weekend service"

git switch main
printf 'Coffee 3.25\nTea 2.20\nWeekday special\n' > menu.txt
printf 'Mon-Fri 08:00-17:00\n' > hours.txt
git add menu.txt hours.txt
git commit -m "Add weekday service"

git merge feature/weekend
git status
git diff --name-only --diff-filter=U
```

Resolve both files so that:

- the menu mentions both specials in a sensible order;
- the hours file contains the weekend hours without deleting the weekday hours;
- no markers remain;
- the merge is committed.

Verify:

```bash
git grep -n '<<<<<<<'
git log --oneline --graph --decorate -6
git show --stat HEAD
cat menu.txt
cat hours.txt
```

---

## 10. Break it: markers are not a resolution

Create a fresh conflict in a disposable repository:

```bash
cd ..
mkdir marker-break
cd marker-break
git init -b main
git config user.name "Practice User"
git config user.email "practice@example.com"
printf 'A\n' > file.txt
git add file.txt
git commit -m "Add A"

git switch -c other
printf 'B\n' > file.txt
git add file.txt
git commit -m "Set B"

git switch main
printf 'C\n' > file.txt
git add file.txt
git commit -m "Set C"

git merge other
```

Now do the thing people do when they panic: delete the markers, keep one value, and commit without checking the behaviour.

```bash
git add file.txt
git commit --no-edit
cat file.txt
```

Now inspect the history:

```bash
git log --oneline --graph -5
git show HEAD
```

Ask:

- Did Git stop you?
- Does the result necessarily reflect the correct business decision?
- What evidence would have caught the mistake?

The answer is not "Git is unsafe". The answer is that Git asked a question and accepted your answer. The responsibility is yours.

---

## Check yourself

- [ ] I can cause a content conflict on purpose.
- [ ] I can read `git status` during a merge.
- [ ] I can explain the markers, including `HEAD` and the branch name.
- [ ] I can resolve with a third value.
- [ ] I can stage and complete a merge.
- [ ] I can abort a merge without losing branch history.
- [ ] I can use `--ours` and `--theirs` deliberately.
- [ ] I can handle delete/modify and add/add conflicts.
- [ ] I can find leftover markers.
- [ ] I can resolve multiple files and verify the final content.
