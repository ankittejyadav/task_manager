# Task Manager

A simple personal task manager API that allows you to add new tasks and view your task list.

## Project Structure

```
.
├── taskManager/          # Backend application
│   ├── __init__.py
│   ├── task.py           # Task data model
│   ├── task_service.py   # Business logic layer
│   └── app.py            # Flask API endpoints
├── DEPLOYMENT/           # Deployment artifacts
│   ├── cloudformation-template.yaml
│   ├── deployment-guide.md
│   ├── run-locally.md
│   └── validation-report.md
├── aidlc-docs/           # Project documentation
│   ├── plans/            # Work plans
│   ├── requirements/     # Requirements documents
│   ├── story-artifacts/  # User stories
│   ├── design-artifacts/ # Architecture & design docs
│   └── prompts.md        # Prompt log
├── requirements.txt
└── README.md
```

## Setup

See [DEPLOYMENT/run-locally.md](DEPLOYMENT/run-locally.md) for full local setup instructions.

### Quick Start

```bash
cd taskManager
pip install -r ../requirements.txt
python -m taskManager.app
```

## API Documentation

### Add a Task

**POST** `/api/tasks`

Request:
```json
{
  "title": "Learn AI-DLC",
  "description": "Complete the tutorial"
}
```

| Field       | Type   | Required | Description                |
|-------------|--------|----------|----------------------------|
| title       | string | yes      | Task title (non-empty)     |
| description | string | no       | Optional task description  |

Response (`201 Created`):
```json
{
  "id": "uuid-string",
  "title": "Learn AI-DLC",
  "description": "Complete the tutorial",
  "created_at": "2026-04-05T00:05:23.572511"
}
```

Error (`400 Bad Request`):
```json
{
  "error": "Task title is required and cannot be empty."
}
```

### Get All Tasks

**GET** `/api/tasks`

Response (`200 OK`):
```json
[
  {
    "id": "uuid-string",
    "title": "Learn AI-DLC",
    "description": "Complete the tutorial",
    "created_at": "2026-04-05T00:05:23.572511"
  }
]
```

Tasks are returned in reverse chronological order (newest first). Returns an empty array `[]` if no tasks exist.

## Deployment

See [DEPLOYMENT/deployment-guide.md](DEPLOYMENT/deployment-guide.md) for AWS CloudFormation deployment instructions.
