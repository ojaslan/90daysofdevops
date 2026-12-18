# 90 Days of DevOps 🚀

## Day 05 – Git & GitHub Complete Command Reference

**Objective:** Learn Git, GitHub, version control, branching, merging, and remote repository management through practical commands.

---

## 1. Git Configuration

```bash
git config --global user.name "Ojas Lanjekar"
git config --global user.email "your-email@example.com"
git config --list
git config --global --get user.name
git config --global --get user.email
```

## 2. Repository Initialization

```bash
git init
git status
git branch
git branch -M main
```

## 3. Git Basic Workflow

```bash
git status
git add .
git add filename
git add *.py
git commit -m "Initial commit"
git log
git log --oneline
git log --oneline -5
git show
git show <commit-id>
```

## 4. Checking Changes

```bash
git diff
git diff --staged
git diff --cached
git diff HEAD
```

## 5. Git Ignore

Create a `.gitignore` file.

Example:

```gitignore
__pycache__/
*.pyc
.venv/
venv/
.env
```

## 6. Branch Management

```bash
git branch
git branch feature-name
git branch -a
git switch main
git switch -c feature-name
git switch -
git branch -d feature-name
git branch -D feature-name
```

## 7. Git Merge

```bash
git switch main
git merge feature-name
git merge --abort
```

## 8. Remote Repository Management

```bash
git remote
git remote -v
git remote add origin https://github.com/username/repository.git
git remote get-url origin
git remote rename origin upstream
git remote remove upstream
```

## 9. Git Push

```bash
git push
git push origin main
git push -u origin main
git push origin feature-name
```

## 10. Git Pull

```bash
git pull
git pull origin main
git pull --rebase origin main
```

## 11. Git Clone

```bash
git clone https://github.com/username/repository.git
git clone https://github.com/username/repository.git custom-folder
```

## 12. Git Fetch

```bash
git fetch
git fetch origin
git fetch --all
git branch -r
git log --oneline main..origin/main
```

## 13. Git Reset

```bash
git reset filename
git reset
git reset --soft HEAD~1
git reset --mixed HEAD~1
git reset --hard HEAD~1
```

- `--soft`: Keeps changes staged.
- `--mixed`: Keeps changes in working directory but unstages them (default).
- `--hard`: Discards tracked changes and moves the branch pointer. Use carefully.

## 14. Git Restore

```bash
git restore filename
git restore .
git restore --staged filename
```

## 15. Git Revert

```bash
git revert <commit-id>
git revert HEAD
```

Creates a new commit to reverse an earlier commit.

## 16. Git Stash

```bash
git stash
git stash list
git stash apply
git stash pop
git stash drop
git stash clear
```

## 17. Git Tags

```bash
git tag
git tag v1.0
git tag -a v1.0 -m "Version 1.0"
git show v1.0
git push origin v1.0
git push origin --tags
git tag -d v1.0
```

## 18. GitHub Collaboration

```bash
git switch -c feature-name
git add .
git commit -m "Add new feature"
git push -u origin feature-name
```

Then create a Pull Request on GitHub to propose merging your branch into `main`.

## 19. Merge Conflict Resolution

```bash
git status
git diff
git add filename
git commit -m "Resolve merge conflict"
```

To cancel an unfinished merge:

```bash
git merge --abort
```

## 20. Git Cleanup and Inspection

```bash
git status
git log --graph --oneline --all
git show-branch
git ls-files
git check-ignore -v filename
git clean -n
```

`git clean -n` previews untracked files that would be removed. Use `git clean -f` only when you intentionally want to delete them.

## Practical Implementation

Built a Python-based Server Health Monitor that checks CPU, memory, and disk usage and generates alerts when resource usage exceeds defined thresholds.

Practised Git version control, branches, commits, and GitHub remote operations while managing this project.

## Day 05 Learning Outcomes

- Understand Git and distributed version control.
- Track and manage source-code changes.
- Work with branches and merges.
- Manage remote GitHub repositories.
- Understand reset, restore, and revert.
- Learn the basics of collaboration and conflict resolution.

**Day 05 – Git & GitHub completed as part of my 90 Days of DevOps challenge.**

#90DaysOfDevOps #Git #GitHub #DevOps #VersionControl #LearningByDoing
