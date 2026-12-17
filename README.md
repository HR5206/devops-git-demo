# DevOps Git Demo Project

A simple version-controlled DevOps project demonstrating **Git best practices** as part of the **Elevate Labs DevOps Internship – Task 4**.

## Project Overview

This repository demonstrates:

- Proper Git branching strategy (`main`, `dev`, `feature/*`)
- Meaningful and conventional commit history
- Pull Request workflow
- Use of `.gitignore`
- Git tags for versioning
- Clear project documentation

## Project Structure

```
devops-git-demo/
├── app/
│   └── main.py              # Simple Python application
├── docs/
│   └── TASK4_DOCUMENTATION.md  # Detailed task documentation
├── Dockerfile               # Containerization example
├── requirements.txt         # Python dependencies
├── .gitignore               # Files to ignore in Git
└── README.md                # Project documentation
```

## How to Run

### Locally
```bash
python app/main.py
```

### Using Docker
```bash
docker build -t devops-git-demo .
docker run --rm devops-git-demo
```

## Git Workflow Used

| Branch              | Purpose                          |
|---------------------|----------------------------------|
| `main`              | Production-ready / stable code   |
| `dev`               | Integration / development branch |
| `feature/*`         | Individual feature development   |

**Workflow steps followed:**
1. Created feature branch from `dev`
2. Made changes and committed with meaningful messages
3. Pushed feature branch and opened a Pull Request into `dev`
4. Merged PR after review
5. Created Pull Request from `dev` → `main`
6. Tagged the release (`v1.0.0`)

## Tags

- `v1.0.0` – First stable release

## Author

Harish Raghav
Elevate Labs – DevOps Internship  
Task 4: Build a Version-Controlled DevOps Project with Git

---

*This project was created to learn real-world Git workflows used in DevOps teams.*
