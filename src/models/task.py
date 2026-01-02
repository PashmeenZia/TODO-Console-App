"""
Task model for the Todo CLI application
"""

from dataclasses import dataclass
from typing import Optional
import uuid
from datetime import datetime


@dataclass
class Task:
    """
    Represents a single todo task
    """
    id: str
    title: str
    description: str
    completed: bool = False
    created_at: datetime = None

    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()

    def mark_complete(self):
        """Mark the task as complete"""
        self.completed = True

    def mark_incomplete(self):
        """Mark the task as incomplete"""
        self.completed = False

    def update(self, title: Optional[str] = None, description: Optional[str] = None):
        """Update task details"""
        if title is not None:
            self.title = title
        if description is not None:
            self.description = description

    def __str__(self):
        status = "✓" if self.completed else "○"
        return f"[{status}] {self.id}: {self.title} - {self.description}"


class TaskList:
    """
    In-memory storage for tasks
    """
    def __init__(self):
        self.tasks = {}

    def add_task(self, title: str, description: str) -> Task:
        """Add a new task to the list"""
        task_id = str(uuid.uuid4())[:8]  # Short ID for user convenience
        task = Task(id=task_id, title=title, description=description)
        self.tasks[task_id] = task
        return task

    def get_task(self, task_id: str) -> Optional[Task]:
        """Get a task by ID"""
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> list:
        """Get all tasks"""
        return list(self.tasks.values())

    def update_task(self, task_id: str, title: str = None, description: str = None) -> bool:
        """Update a task by ID"""
        task = self.get_task(task_id)
        if task:
            task.update(title, description)
            return True
        return False

    def delete_task(self, task_id: str) -> bool:
        """Delete a task by ID"""
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def toggle_task_status(self, task_id: str) -> bool:
        """Toggle the completion status of a task"""
        task = self.get_task(task_id)
        if task:
            if task.completed:
                task.mark_incomplete()
            else:
                task.mark_complete()
            return True
        return False