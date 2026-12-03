# Git Essentials — Practical Labs

## Purpose

A lab gives the learner a reproducible starting state so they can practise one Git skill without building the whole scenario from scratch.

Labs are optional. Every lesson already contains practice drills; a lab is useful when the exercise needs a specific repository shape, several branches, or a controlled mistake.

---

# Lab Index

| Lab | Course lesson | Focus |
|---|---|---|
| [01 — Terminal Navigation](01-terminal-lab/README.md) | 01 | folders, paths, navigation |
| [02 — Documentation Mission](02-documentation-lab/README.md) | 02 | official docs, install, verify |
| [03 — First Repository](03-first-repository-lab/README.md) | 04 | `git init`, untracked files, no commit |
| [04 — History Investigation](04-history-lab/README.md) | 07–08 | read history, compare versions |
| [05 — Branch Investigation](05-branches-lab/README.md) | 10 | branches, commit graph, HEAD |
| [06 — Conflict Resolution](06-conflict-lab/README.md) | 12 | cause, resolve, verify a conflict |
| [07 — Recovery](07-recovery-lab/README.md) | 15 | `reflog`, lost commits, safety |
| [08 — Two Developers](08-two-clone-lab/README.md) | 18–19 | clone, fetch, integrate, conflict |
| [09 — Regression Investigation](09-regression-lab/README.md) | 20 | `git bisect`, good/bad test |

---

# What a Lab Should Do

A good lab:

- starts from a known state;
- is reproducible;
- states the objective;
- does not hide the Git state;
- allows mistakes;
- makes recovery possible;
- provides a way to reset the lab;
- states the expected final state.

---

# Recommended Lab Structure

```text
labs/
└── merge-conflict-lab/
    ├── README.md
    ├── setup.sh
    ├── reset.sh
    └── expected-state.md
```

On Windows, a corresponding PowerShell setup may be added where appropriate.

Do not add scripts merely for the sake of having scripts. A lab is useful only when it makes the exercise easier to reproduce.

---

# Lab Safety

Labs use disposable repositories. Avoid scripts that:

- modify the learner's normal projects;
- delete arbitrary directories;
- require administrator privileges unnecessarily;
- overwrite unrelated files;
- download unexplained scripts and execute them;
- hide what they are doing.

A learner should be able to inspect a setup script before running it.

---

# Reproducibility

A lab should state:

```text
Starting directory
Starting branch
Starting commits
Expected files
Expected problem
Expected final state
Reset procedure
```

If a lab depends on external software, its README must identify the requirement.

---

# Design Principle

The lab should never replace understanding. The learner should still answer:

```text
What is happening?
Why?
What do I expect?
What will I do?
How will I verify it?
```
