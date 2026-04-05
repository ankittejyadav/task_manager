# Flask API Plan

**Objective:** Create Flask REST APIs that expose the two TaskService methods as HTTP endpoints.

## APIs to Create

Based on `task_service.py`:
- `create_task(title, description)` → `POST /api/tasks`
- `get_all_tasks()` → `GET /api/tasks`

## Steps

- [x] **Step 1: Install Flask**
  Ensure Flask is available in the environment.

- [x] **Step 2: Create `taskManager/app.py` — Flask application**
  Create the Flask app with two routes:
  - `POST /api/tasks` — accepts JSON `{ title, description }`, calls `TaskService.create_task()`, returns created task as JSON (201) or error (400)
  - `GET /api/tasks` — calls `TaskService.get_all_tasks()`, returns task list as JSON (200)
  - Task serialization: convert Task objects to dicts (id, title, description, created_at as ISO string)
  - A single shared `TaskService` instance for the app
  **Decision:** `taskManager/app.py` — keeps the API layer in the same package for simplicity.

- [x] **Step 3: Verify the APIs**
  Start the Flask app and test both endpoints with `curl` commands.

- [x] **Step 4: Final review**
  Review the API against the component model's endpoint spec (Section 2.1 TaskRouter) for completeness.
