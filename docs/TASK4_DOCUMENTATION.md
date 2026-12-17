# Task 4 – Build a Version-Controlled DevOps Project with Git

**Internship:** Elevate Labs – DevOps Internship  
**Task:** TASK 4  
**Objective:** Manage a DevOps project using Git best practices.

---

## Tools Used
- Git
- GitHub

## Deliverables
- Project repository with proper commits
- Branching strategy
- Pull Requests
- README.md
- `.gitignore`
- Git tags
- Markdown documentation

---

## Steps Completed

### 1. Repository Initialization
- Created a new project directory
- Initialized Git repository with `git init`
- Created a remote repository on GitHub
- Pushed the code to GitHub

### 2. Branching Strategy
The following branches were created and used:

| Branch                    | Purpose                              |
|---------------------------|--------------------------------------|
| `main`                    | Stable / production-ready code       |
| `dev`                     | Development & integration branch     |
| `feature/add-dockerfile`  | Feature branch for adding Dockerfile |

### 3. Commits
Meaningful commit messages were used following a conventional style, for example:

- `chore: initial project structure with README, app, and .gitignore`
- `feat: add Dockerfile and basic Python application`
- `docs: improve README with project structure and workflow`
- `docs: add detailed task documentation`

### 4. Pull Requests
- Feature branch was merged into `dev` using a Pull Request
- `dev` branch was merged into `main` using a Pull Request
- This simulates real team collaboration and code review process

### 5. `.gitignore`
A comprehensive `.gitignore` file was added to exclude:
- Python cache files (`__pycache__/`, `*.pyc`)
- Virtual environments (`.venv/`, `venv/`)
- IDE settings (`.idea/`, `.vscode/`)
- OS files (`.DS_Store`)
- Log files and temporary files
- Secrets and environment files (`.env`)

### 6. Git Tags
An annotated tag was created for the first release:

```bash
git tag -a v1.0.0 -m "v1.0.0 – First stable release of DevOps Git Demo"
git push origin v1.0.0
```

### 7. Documentation
- A clear and professional `README.md` was written
- This detailed documentation file (`docs/TASK4_DOCUMENTATION.md`) was added

---

## Commands Summary

```bash
# Initialize
git init
git add .
git commit -m "chore: initial project structure"
git branch -M main

# Create branches
git checkout -b dev
git checkout -b feature/add-dockerfile

# After changes
git add .
git commit -m "feat: add Dockerfile and basic app"
git push -u origin feature/add-dockerfile

# After merging PRs
git checkout main
git pull origin main
git tag -a v1.0.0 -m "v1.0.0 – First stable release"
git push origin v1.0.0
```

---

## Learning Outcome
Successfully learned and practiced real-world version control workflows used in DevOps teams, including branching strategies, Pull Requests, tagging releases, and writing clean documentation.

---

**Completed by:** Harish Raghav  
**Date:** 17/12/26
