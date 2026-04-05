import uuid
from datetime import datetime


class Task:
    def __init__(self, title, description=""):
        self.id = str(uuid.uuid4())
        self.title = title
        self.description = description
        self.created_at = datetime.now()

    def __repr__(self):
        return f"Task(id={self.id}, title='{self.title}', created_at={self.created_at})"
