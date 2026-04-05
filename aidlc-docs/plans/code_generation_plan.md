# Code Generation Plan

**Objective:** Generate a simple Python implementation for the Task Management Component with two files in the `taskManager` directory: `task.py` (Task class) and `task_service.py` (TaskService class).

**Note:** The component model was designed with Node.js/React, but the task requests a Python implementation. This plan adapts the component model's data model and service logic to Python, using an in-memory list for storage to keep things simple.
**Decision:** In-memory list for storage (user confirmed). SQLite can be added later.

## Steps

- [x] **Step 1: Create the `taskManager` directory**
  Set up the project folder and add an `__init__.py` file so it can be used as a Python package.

- [x] **Step 2: Implement `task.py` — Task class**
  Create the Task data model class with:
  - Attributes: `id` (UUID, auto-generated), `title` (string, required), `description` (string, optional, defaults to empty), `created_at` (datetime, auto-generated)
  - Matches the data model from the component design (Section 1)

- [x] **Step 3: Implement `task_service.py` — TaskService class**
  Create the TaskService class with:
  - `create_task(title, description)` — validates title is non-empty, creates a Task, stores it, returns the task (maps to US-001)
  - `get_all_tasks()` — returns all tasks in reverse chronological order (maps to US-002)
  - Storage: in-memory list

- [x] **Step 4: Verify the code**
  Run a quick syntax check and basic import test to ensure the code is valid.

- [x] **Step 5: Final review**
  Review both files against the component model and user story acceptance criteria for completeness.
