from taskManager.task import Task


class TaskService:
    def __init__(self):
        self._tasks = []

    def create_task(self, title, description=""):
        if not title or not title.strip():
            raise ValueError("Task title is required and cannot be empty.")
        task = Task(title=title.strip(), description=description)
        self._tasks.append(task)
        return task

    def get_all_tasks(self):
        return sorted(self._tasks, key=lambda t: t.created_at, reverse=True)
