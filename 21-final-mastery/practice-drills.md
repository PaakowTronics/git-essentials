# 21 — Final Mastery Assessment — Practice Drills

## How to use this

These are preparation drills, not the official assessment. They use a local repository so you can practise the full decision cycle without affecting the real assessment environment.

The official brief is in [FINAL-MASTERY-CHALLENGE.md](FINAL-MASTERY-CHALLENGE.md).

Work without a command-by-command recipe. If you forget syntax, use `--help` or the official documentation. The point is to practise choosing the operation, not reciting it.

---

## 1. Self-audit

Rate yourself honestly from 1 to 5:

| Skill | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Orient in an unfamiliar repository | | | | | |
| Read and use project documentation | | | | | |
| Read status, history, branches, remotes | | | | | |
| Create isolated work | | | | | |
| Write a meaningful commit | | | | | |
| Integrate work | | | | | |
| Resolve a conflict | | | | | |
| Recover from a mistake | | | | | |
| Verify the final state | | | | | |
| Explain decisions in plain language | | | | | |

Any skill at 3 or below is a revision target. The matching lesson is listed in the course map.

---

## 2. Build a mock assessment repository

```bash
mkdir mock-assessment
cd mock-assessment
git init -b main
git config user.name "Candidate"
git config user.email "candidate@example.com"

cat > README.md <<'EOF'
# Service Desk Policy

Priority is based on business impact.

A P2 is a major internal team blocked from an important function,
or a significant customer-facing degradation where the service is still available.
EOF

printf 'Ticket 101: P3\nTicket 102: P2\n' > tickets.txt
git add README.md tickets.txt
git commit -m "Add service desk policy and tickets"

git switch -c feature/priority
cat >> README.md <<'EOF'

Priority must not be based on the job title of the requester.
EOF
git add README.md
git commit -m "Clarify priority policy"

git switch main
git switch -c hotfix/typo
printf 'Ticket 101: P3\nTicket 102: P2\nTicket 103: P1\n' > tickets.txt
git add tickets.txt
git commit -m "Add urgent ticket"

git switch main
cat >> README.md <<'EOF'

P2 is only for internal teams.
EOF
git add README.md
git commit -m "Narrow P2 definition"

git switch -c experiment/rewrite
printf 'Policy rewritten\n' > README.md
git add README.md
git commit -m "Rewrite policy from scratch"

git switch main
git branch -D experiment/rewrite
```

The mock repository now has:

- `main` with a change that narrows P2 incorrectly;
- `feature/priority` with the correct clarification;
- `hotfix/typo` with an additional ticket;
- a deleted experiment commit that may be recoverable.

---

## 3. Orient before changing anything

Answer:

1. What branch are you on?
2. Is the working tree clean?
3. What branches exist locally?
4. What is the latest commit on each?
5. Which branch contains the correct policy clarification?
6. Which branch contains the additional ticket?
7. Which branch was deleted?
8. What evidence will you use to decide what belongs in the final result?

Write a short starting-state report. Do not change files yet.

---

## 4. Build the candidate result

Your task:

- create a branch `candidate/final` from `main`;
- bring the correct policy clarification from `feature/priority`;
- bring only the additional ticket from `hotfix/typo`;
- remove or correct the narrowing statement from `main`;
- keep the history explainable;
- do not bring the deleted experiment.

You may choose merge, cherry-pick, or a manual edit, but explain why.

Suggested constraints:

- no force-push;
- no rewriting shared history;
- one coherent commit per decision;
- final `README.md` must state the policy correctly;
- final `tickets.txt` must contain the additional ticket;
- no unrelated changes.

---

## 5. Recover the deleted experiment

Find the commit that was deleted:

```bash
git reflog
git fsck --lost-found
```

Inspect it. Decide whether it belongs in the final result. In this scenario, it does not, but you must prove you looked rather than assuming.

Write down:

- the commit ID;
- the commit message;
- why you rejected it;
- how you would recover it if the business requirement changed.

---

## 6. Tag the result

Once the candidate branch satisfies the requirement:

```bash
git switch candidate/final
git tag -a v1.0 -m "Service desk policy release"
git show v1.0
```

Do not push. The tag is local practice.

---

## 7. Prove the final state

Write an evidence report:

```text
Branch:
Latest commit:
Files changed:
Policy requirement satisfied:
Tickets present:
Conflict resolution:
Recovery decision:
Verification commands:
Remaining risk:
```

Run the commands that prove each claim:

```bash
git status
git log --oneline --graph --decorate -15
git diff main...candidate/final
git show v1.0
```

A claim without evidence is not verification.

---

## 8. Explain it to another person

Without using a command-by-command script, explain:

- what state the repository was in;
- what the business requirement was;
- which branches you trusted and which you investigated;
- why you chose merge, rebase, or cherry-pick;
- how you resolved the conflict;
- what you did with the deleted experiment;
- how you proved the final state.

If you cannot explain a decision, you do not yet own it.

---

## 9. Readiness checklist

- [ ] I can orient in a repository without a recipe.
- [ ] I can read documentation before acting.
- [ ] I can create isolated work.
- [ ] I can write a meaningful commit.
- [ ] I can integrate work deliberately.
- [ ] I can resolve a conflict and prove the result.
- [ ] I can recover a lost commit with evidence.
- [ ] I can tag a release.
- [ ] I can verify the final state.
- [ ] I can explain my decisions in plain language.
- [ ] I can stay calm when something goes wrong.

If several boxes are unchecked, revisit the matching lesson before attempting the official assessment.

---

## 10. Official assessment handoff

When you are ready:

1. Open the official repository link in [FINAL-MASTERY-CHALLENGE.md](FINAL-MASTERY-CHALLENGE.md).
2. Read its README and the challenge document.
3. Follow the setup instructions.
4. Work on your own branch.
5. Keep the instructor answer key private.
6. Do not modify the prepared source repository directly.

The assessment is successful when your decisions are explainable, not merely when the terminal shows green text.
