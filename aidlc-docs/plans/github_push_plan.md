# GitHub Push Plan

**Objective:** Initialize a git repository, create supporting files (.gitignore, README.md), and push the project to GitHub.

## Steps

- [x] **Step 1: Install GitHub CLI (`gh`)**
  Install `gh` so we can create the repo and push from the command line.

- [x] **Step 2: Create `.gitignore`**
  Create a Python-appropriate .gitignore (bytecode, venv, __pycache__, .env, IDE files, etc.)

- [x] **Step 3: Create `README.md`**
  Write a project README with:
  - Project overview (personal task manager)
  - Setup instructions (referencing DEPLOYMENT/run-locally.md)
  - API documentation for both endpoints (POST /api/tasks, GET /api/tasks)
  - Project structure

- [x] **Step 4: Initialize git repo and make initial commit**
  `git init`, stage all project files, create initial commit.

- [x] **Step 5: Create GitHub repo and push**
  Use `gh repo create` to create a new remote repository and push.
  **Decisions:** Public repo, named `task_manager`, under personal GitHub account.
