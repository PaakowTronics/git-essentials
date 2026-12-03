# 21 — Final Mastery Assessment

You have reached the end of the guided course. The final lesson is not another command tutorial. It is a test of whether you can enter an unfamiliar repository, understand it, make decisions, recover from a problem, and prove the result.

That is the skill the course has been building since Lesson 01.

## What you have covered

```text
01  Terminal
02  Documentation
03  What is Git?
04  Your first repository
05  What Git sees
06  Staging and committing
07  Reading history
08  Comparing versions
09  Undoing mistakes
10  Branches
11  Merging
12  Merge conflicts
13  Stash
14  Rebase and cherry-pick
15  Recovery and reflog
16  GitHub identity and authentication
17  Push and remotes
18  Clone, fetch and pull
19  Collaboration
20  Debugging, tags and advanced Git
21  Final mastery
```

You are not expected to remember every option. You are expected to know:

- how to find out where you are;
- how to read the repository state;
- how to find the right operation;
- how to verify the result;
- how to recover when it goes wrong.

## The final assessment

The assessment is run in the **PaakowTronics Service Desk Final Mastery** repository:

**https://github.com/PaakowTronics/paakowtronics-service-desk-final-mastery**

The public repository is the instructor package. Do not work in the package root. The instructor generates the learner repository from the package and gives you:

- the generated `assessment-repository/` directory;
- the learner brief.

If you are running the assessment yourself, from the package directory run:

```bash
bash setup.sh
```

or on Windows:

```powershell
.\setup.ps1
```

Then work inside `assessment-repository/`. The full brief is also copied into that repository as [FINAL-MASTERY-CHALLENGE.md](FINAL-MASTERY-CHALLENGE.md). Read the version inside the generated repository before touching anything.

The assessment repository is intentionally not clean and obvious. It contains:

- an existing history;
- several branches with different purposes;
- project documentation;
- a change that may not satisfy the documented requirement;
- an integration problem;
- remote-tracking information;
- a controlled recovery exercise.

Some work is useful. Some is unrelated. At least one existing change must be investigated before you decide whether it belongs in the final result.

## What you must demonstrate

You should be able to:

- enter an unfamiliar repository and establish its state;
- read the project documentation before acting;
- translate a business requirement into a Git task;
- create isolated work and produce a meaningful commit;
- investigate branches and history instead of trusting branch names;
- identify which existing work is relevant and which is not;
- integrate work when appropriate;
- recognise and resolve a real conflict intentionally;
- detect an existing change that does not satisfy the documented requirement;
- recover from a deliberately introduced mistake using evidence rather than panic;
- bring one specific piece of history into your work without unnecessary unrelated work;
- understand the local/remote relationship;
- prove the final repository state with evidence;
- explain your decisions in plain language.

## The assessment mindset

Do not begin with:

> Which command do I need?

Begin with:

```text
What is the business problem?
        ↓
What state am I in?
        ↓
What evidence does Git already have?
        ↓
What result do I need?
        ↓
What is the smallest appropriate operation?
        ↓
How will I prove it worked?
```

If the repository does not behave as expected:

```text
STOP → INSPECT → UNDERSTAND → RECOVER → VERIFY
```

## Rules

You may use:

- the repository README and its documentation;
- Git's built-in help;
- official Git and GitHub documentation;
- your own notes.

You may ask the instructor to clarify a business requirement or an ambiguous task.

You may not ask:

> What exact command should I type?

The repository state and its documentation provide the evidence you need to choose the operation yourself.

## Before you start

Run this pre-flight check in a disposable repository or the assessment repository, as appropriate:

```bash
pwd
git status
git branch --show-current
git branch -a
git remote -v
git log --oneline --graph --decorate -20
```

Then read the repository's README and the assessment brief.

Ask yourself:

- Do I know where I am?
- Do I know what is clean and what is not?
- Do I know which branch I am on?
- Do I know which branches exist locally and remotely?
- Do I know what the business requirement is?
- Do I know how I will prove the final state?

If any answer is no, stop and investigate before editing.

## What not to do

- Do not start with a command and hope the state becomes clear.
- Do not force-push to "fix" a rejected push.
- Do not resolve a conflict by deleting markers without deciding.
- Do not rewrite shared history without a reason.
- Do not declare success because a command returned without an error.
- Do not hide a mistake. Recover from it and explain what happened.

## How the assessment is judged

The strongest evidence is not a clean terminal. It is:

- a repository state that matches the documented requirement;
- a history you can explain;
- a conflict resolved with a deliberate decision;
- a recovery you can describe;
- a final verification that another engineer could repeat.

The final question is not whether you remembered every command. It is whether you can **solve the Git problem and prove that you solved it safely**.

## After the assessment

If you pass, you are ready to work in a real repository with normal review and recovery expectations.

If you do not pass, the result is useful evidence. Identify which part broke:

```text
orientation
documentation
branching
integration
conflict resolution
recovery
verification
explanation
```

Then revisit the matching lesson and redo its drills. Do not simply memorise the assessment.

## The handoff

```text
Lessons 01–20
      ↓
Independent investigation and decision-making
      ↓
Official Final Mastery repository
      ↓
Realistic Service Desk problem
      ↓
Investigate → Decide → Integrate → Recover → Verify → Explain
```

The course ends here. The habit does not.
