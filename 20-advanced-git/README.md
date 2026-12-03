# 20 — Debugging, Tags & Advanced Git

History is only useful if you can interrogate it.

Up to now you have used `git log` to see what happened. This lesson is about asking harder questions:

- Which commit introduced this line?
- Which change made the tests fail?
- When did this string appear or disappear?
- What exactly is in this release?

Then it widens the lens to parts of Git you will meet in real projects: hooks, worktrees, submodules, large files, and signed commits. You do not need to master all of them today. You do need to recognise them and know where the official documentation lives.

## Blame is a starting point, not a verdict

`git blame` shows which commit last touched each line of a file:

```bash
git blame menu.txt
```

```text
4f2c1a9 (Practice User 2026-11-30 10:00:00 +0000 1) Coffee 3.00
9a8b7c6 (Practice User 2026-11-30 09:55:00 +0000 2) Tea 2.20
```

Limit it to the lines you care about:

```bash
git blame -L 1,10 menu.txt
```

Ignore whitespace-only changes:

```bash
git blame -w menu.txt
```

Blame tells you **who last changed the line**, not who caused the bug. A formatting commit, a rename, or a bulk replacement can own the blame for code someone else wrote. Use it to find a commit, then inspect that commit:

```bash
git show 4f2c1a9
```

If the line moved from another file, `-C` can sometimes follow it:

```bash
git blame -C menu.txt
```

Treat blame as a pointer into history, not as evidence of responsibility.

## Find the change, not the line

`git log -S` searches for commits where the number of occurrences of a string changed. This is the pickaxe.

```bash
git log --oneline -S "Coffee 3.00" -- menu.txt
```

That finds commits that added or removed that exact string. It is how you answer:

> When did this value first appear?

For a regular expression:

```bash
git log --oneline -G "Coffee [0-9]+\.[0-9]+" -- menu.txt
```

`-S` is literal-ish string counting. `-G` uses a regex against the diff. Both are useful; `-G` is broader and can be noisier.

Combine with a patch:

```bash
git log -p -S "Coffee 3.00" -- menu.txt
```

## Bisect: find the first bad commit

Suppose the site worked last week and is broken now. You have a range of commits. You could inspect each one. `git bisect` does a binary search instead.

Start:

```bash
git bisect start
git bisect bad
git bisect good <known-good-commit>
```

Git checks out a commit in the middle and asks you to test. After each test:

```bash
git bisect good
```

or:

```bash
git bisect bad
```

Git narrows the range until it finds the first bad commit. Then:

```bash
git bisect reset
```

That returns you to where you started.

### Define the test first

Bisect is only as good as your definition of "good" and "bad".

Before starting, write down:

```text
Good means: ...
Bad means: ...
How I test it: ...
```

If the test is vague, the result is vague. "The page looks wrong" is not a test. "`./checkout.sh` exits non-zero" is.

### Automate it

If you can express the test as a script that exits 0 for good and non-zero for bad:

```bash
git bisect run ./test-regression.sh
```

Exit code 125 tells Git to skip a commit it cannot test. That is useful when a build is broken for unrelated reasons.

Bisect is one of the highest-value Git skills in real debugging. It turns "somewhere in 200 commits" into a handful of tests.

## Tags: names for releases

A branch moves. A tag does not.

```bash
git tag v1.0
```

That is a lightweight tag: a name pointing at a commit.

Annotated tags store a tagger, date, and message:

```bash
git tag -a v1.0 -m "First public release"
```

Use annotated tags for releases. They carry information a lightweight tag does not.

List tags:

```bash
git tag --list
git tag --list "v1.*"
```

Inspect:

```bash
git show v1.0
```

A tag is a reference, like a branch, but it is not expected to move. If you tag the wrong commit, delete and recreate it deliberately.

### Push tags

Tags are not pushed by a normal `git push` unless configured.

```bash
git push origin v1.0
```

or all tags:

```bash
git push --tags
```

`--follow-tags` pushes annotated tags reachable from the commits being pushed, which is often what you want.

Delete a local tag:

```bash
git tag -d v1.0
```

Delete a remote tag:

```bash
git push origin --delete v1.0
```

### Tags versus releases

A Git tag marks a commit. A GitHub release is a platform object built around a tag: release notes, binaries, and a title. The tag is the Git part. The release page is the hosting part.

For a release, the usual sequence is:

```text
tag the commit → push the tag → create the release from the tag
```

## Beyond the core: things you will meet

You do not need to use these every day. You should recognise them and know where to read more.

### Hooks

Hooks are scripts Git runs at certain points:

- `pre-commit`: before a commit is created;
- `commit-msg`: validate the message;
- `pre-push`: before a push;
- `post-checkout`: after a checkout.

They live in `.git/hooks`, which is not cloned. A team that wants shared hooks usually uses a tool or a setup script, because hooks are local by default.

Hooks are powerful and easy to bypass (`--no-verify`). Do not treat them as a security boundary.

### Worktrees

A worktree lets you check out more than one branch at a time in separate directories, sharing one repository:

```bash
git worktree add ../cafe-hotfix hotfix/price
git worktree list
git worktree remove ../cafe-hotfix
```

Useful when you need to fix `main` while a long build or test runs on a feature branch.

### Submodules

A submodule is a Git repository embedded inside another repository at a specific commit.

```bash
git submodule add <url> vendor/library
git clone --recurse-submodules <url>
git submodule update --init --recursive
```

Submodules are useful for vendored dependencies and awkward for everything else. They pin a commit, not a branch. Read the documentation before adding one to a project that does not already use them.

### Large files and LFS

Git stores every version of every file. Large binaries bloat history.

Git LFS stores pointers in Git and the actual content elsewhere:

```bash
git lfs install
git lfs track "*.psd"
git add .gitattributes
```

LFS is a hosting-dependent workflow. Check that the remote supports it before committing large assets.

### Signed commits

A signed commit proves that the commit came from the key holder.

```bash
git config commit.gpgsign true
git config user.signingkey <key-id>
git log --show-signature
```

SSH signing is also supported in modern Git. Signing is about identity and integrity, not about whether the code is correct. It is common in open source and regulated environments.

### Line endings

`.gitattributes` can normalise line endings:

```gitattributes
* text=auto
*.sh text eol=lf
*.bat text eol=crlf
```

This prevents the classic "every line changed" diff when Windows and Linux developers share a repository.

## Where people get stuck

**"`git blame` says I wrote the bug."**
Blame shows the last commit that touched the line. It may be a rename, a formatter, or a bulk edit. Inspect the commit before assigning meaning.

**"`git log -S` finds nothing."**
The string may have changed slightly, or the file was renamed. Try a shorter string, `-G` for a regex, or `--follow`.

**"Bisect gives a confusing answer."**
The good/bad test was probably inconsistent, or an untestable commit was marked instead of skipped. Reset and define the test more precisely.

**"I pushed a tag to the wrong commit."**
Delete the local and remote tag, then recreate it. Coordinate if others already consumed the release.

**"`git push` did not push my tag."**
Normal push does not push tags by default. Use `git push origin <tag>`, `--tags`, or `--follow-tags`.

**"My hook is not running on a teammate's machine."**
Hooks are local and not cloned. Share them with a setup script or a hook manager.

**"The submodule is empty after clone."**
Use `git clone --recurse-submodules` or `git submodule update --init --recursive`.

## Commands worth remembering

| Command | Use it for |
|---|---|
| `git blame <file>` | last change per line |
| `git blame -L <start>,<end> <file>` | blame a line range |
| `git blame -w <file>` | ignore whitespace changes |
| `git log -S "text" -- <file>` | find commits that changed the count of a string |
| `git log -G "regex" -- <file>` | find commits matching a diff regex |
| `git bisect start` | begin a binary search |
| `git bisect good <sha>` | mark a known-good commit |
| `git bisect bad` | mark the current commit bad |
| `git bisect run <script>` | automate the search |
| `git bisect skip` | skip an untestable commit |
| `git bisect reset` | return to the starting point |
| `git tag <name>` | lightweight tag |
| `git tag -a <name> -m "message"` | annotated tag |
| `git tag --list` | list tags |
| `git show <tag>` | inspect a tag |
| `git push origin <tag>` | push one tag |
| `git push --follow-tags` | push reachable annotated tags |
| `git tag -d <tag>` | delete a local tag |
| `git push origin --delete <tag>` | delete a remote tag |
| `git worktree add <path> <branch>` | extra checkout |
| `git submodule update --init --recursive` | populate submodules |
| `git lfs track "*.psd"` | track large files |

## Check yourself

- [ ] I can use `git blame` and explain its limits.
- [ ] I can find when a string appeared with `git log -S`.
- [ ] I can run a manual bisect and reset afterwards.
- [ ] I can automate a bisect with a test script.
- [ ] I can create and inspect lightweight and annotated tags.
- [ ] I can push and delete tags locally and remotely.
- [ ] I can explain tag versus release.
- [ ] I can recognise hooks, worktrees, submodules, LFS, signing, and line-ending configuration.
- [ ] I know where to look up the official documentation for each.

## Lab

[Lab 09 — Regression Investigation](../labs/09-regression-lab/README.md) asks you to define a good/bad test and find the first bad commit with `git bisect`.

## Next

Lesson 21 is the final assessment: an unfamiliar repository, a business problem, and no command-by-command recipe.
