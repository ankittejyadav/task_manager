# MVP User Stories — Personal Task Manager

## User Persona

**Personal Task User:** A single individual using the app to manage their own tasks. No authentication or multi-user support required.

---

## US-001: Add a New Task

**As a** user, **I want to** add a new task with a title and optional description, **so that** I can capture things I need to do.

### Acceptance Criteria

1. The user can enter a task title (required)
2. The user can optionally enter a task description
3. The system prevents adding a task without a title
4. Upon successful addition, the user receives confirmation that the task was added
5. The newly added task appears in the task list

---

## US-002: View Task List

**As a** user, **I want to** view a list of all my tasks, **so that** I can see what I need to do.

### Acceptance Criteria

1. The user can see all previously added tasks in a list format
2. Each task displays its title and description (if provided)
3. Tasks are displayed in reverse chronological order (newest first)
4. If there are no tasks, the user sees a message indicating the list is empty
