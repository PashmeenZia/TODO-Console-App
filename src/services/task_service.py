"""
Task service for the Todo CLI application
Handles business logic for task operations
"""

from typing import Optional, List
from src.models.task import Task, TaskList


class TaskService:
    """
    Service class to handle task business logic
    """
    def __init__(self):
        self.task_list = TaskList()

    def add_task(self, title: str, description: str) -> Optional[Task]:
        """
        Add a new task with validation
        """
        if not title or not title.strip():
            raise ValueError("Task title cannot be empty")

        # Additional validation can be added here
        if len(title.strip()) > 200:  # Example: max title length
            raise ValueError("Task title is too long (max 200 characters)")

        if description and len(description) > 1000:  # Example: max description length
            raise ValueError("Task description is too long (max 1000 characters)")

        return self.task_list.add_task(title.strip(), description.strip() if description else "")

    def get_task(self, task_id: str) -> Optional[Task]:
        """
        Get a task by ID
        """
        return self.task_list.get_task(task_id)

    def get_all_tasks(self) -> List[Task]:
        """
        Get all tasks
        """
        return self.task_list.get_all_tasks()

    def update_task(self, task_id: str, title: str = None, description: str = None) -> bool:
        """
        Update a task with validation
        """
        if title is not None:
            if not title.strip():
                raise ValueError("Task title cannot be empty")
            if len(title.strip()) > 200:
                raise ValueError("Task title is too long (max 200 characters)")

        if description is not None and len(description) > 1000:
            raise ValueError("Task description is too long (max 1000 characters)")

        return self.task_list.update_task(task_id, title.strip() if title else None,
                                        description.strip() if description else None)

    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by ID
        """
        return self.task_list.delete_task(task_id)

    def toggle_task_status(self, task_id: str) -> bool:
        """
        Toggle the completion status of a task
        """
        task = self.get_task(task_id)
        if not task:
            raise ValueError(f"Task with ID '{task_id}' not found")

        return self.task_list.toggle_task_status(task_id)

    def validate_task_id(self, task_id: str) -> bool:
        """
        Validate if a task ID exists
        """
        return self.get_task(task_id) is not None