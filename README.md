# Git Essentials

A hands-on, beginner-first Git course designed to take a learner from terminal basics to independent Git use.

## Core philosophy

The course teaches a way of thinking, not command memorisation:

**Understand → See → Predict → Try → Verify → Break → Fix → Explain**

The learner should eventually be able to enter an unfamiliar repository, determine its state, read documentation, choose an appropriate Git operation, recover from mistakes, and verify the result without needing a command-by-command recipe.

## Lesson format

Every lesson has two core learner-facing files:

```text
lesson-name/
├── README.md
└── practice-drills.md
```

`README.md` contains the detailed teaching material. `practice-drills.md` contains prediction drills, hands-on missions, break-it exercises, troubleshooting, independent challenges, and mastery checks.

Two lessons include one focused supplementary file where the topic needs a separate mission or assessment document:

- `02-documentation/DOCUMENTATION-MISSIONS.md`
- `21-final-mastery/FINAL-MASTERY-CHALLENGE.md`

There are no per-lesson CHECKLIST, ANSWER-GUIDANCE, or instructor files. Practical labs live in the top-level `labs/` directory.

## Curriculum

### Foundation
1. **Your Terminal: Starting From Zero**
2. **Documentation: Learning How to Figure Things Out**
3. **What Is Git?**
4. **Your First Git Repository**

### Git's Core Model
5. **What Does Git See?**
6. **Staging & Committing: Choosing What to Record**
7. **Reading Your Project's History**
8. **Comparing Versions: Finding Exactly What Changed**
9. **Undoing Everyday Mistakes**

### Branching & Integration
10. **Branches**
11. **Merging**
12. **Merge Conflicts**
13. **Stash: Putting Work Aside Temporarily**
14. **Rebase & Cherry-Pick**

### Recovery & Remotes
15. **Git Rescue: Recovery & Reflog**
16. **GitHub: Identity, Authentication & Repository Setup**
17. **Push & Remotes**
18. **Clone, Fetch & Pull**
19. **Working With Other People: Forks, Pull Requests, Reviews & GitHub Collaboration**

### Mastery
20. **Debugging, Tags & Advanced Git**
21. **Final Mastery Assessment**

Lesson 20 covers debugging with history, tags and releases, plus a tour of hooks, worktrees, submodules, LFS, signed commits, and line-ending configuration. Lesson 21 is the final assessment. The documentation missions live in Lesson 02.

## Course materials

- [Instructor guide](INSTRUCTOR-GUIDE.md)
- [Progress tracker](PROGRESS-TRACKER.md)
- [Assessment rubric](ASSESSMENT-RUBRIC.md)
- [Practical labs](labs/README.md)

The final assessment is generated from the [PaakowTronics Service Desk Final Mastery](https://github.com/PaakowTronics/paakowtronics-service-desk-final-mastery) instructor package. Learners receive the generated assessment repository and learner brief, not the package root.

Maintainers can run `python3 scripts/check_course.py` to check lesson numbering, links, code fences, lab numbering, and generated boilerplate.

## Progression

```text
Terminal confidence
      ↓
Documentation independence
      ↓
Git mental model
      ↓
First repository
      ↓
Repository state
      ↓
Staging and commits
      ↓
History and comparison
      ↓
Undo
      ↓
Branches
      ↓
Merging
      ↓
Conflicts
      ↓
Stash
      ↓
Rebase and cherry-pick
      ↓
Recovery and reflog
      ↓
GitHub identity and authentication
      ↓
Push and remotes
      ↓
Clone, fetch and pull
      ↓
Collaboration
      ↓
Debugging, tags and advanced Git
      ↓
Final mastery
```

## The habit that matters most

When you forget a command, do not guess. Ask:

1. What am I trying to accomplish?
2. What is the repository's current state?
3. What evidence do I have?
4. What does the official documentation say?
5. What could this operation change?
6. How will I verify the result?

**If I forget the command tomorrow, do I know how to figure out what I need to do?**

That is the skill this course is building.
