"""
Unit tests for Task model
"""
import pytest
from src.models.task import Task, TaskList
from datetime import datetime


class TestTask:
    """Test the Task model"""

    def test_task_creation(self):
        """Test creating a new task"""
        task = Task(id="1", title="Test Task", description="Test Description")

        assert task.id == "1"
        assert task.title == "Test Task"
        assert task.description == "Test Description"
        assert task.completed is False
        assert isinstance(task.created_at, datetime)

    def test_task_mark_complete(self):
        """Test marking a task as complete"""
        task = Task(id="1", title="Test Task", description="Test Description")

        assert task.completed is False
        task.mark_complete()
        assert task.completed is True

    def test_task_mark_incomplete(self):
        """Test marking a task as incomplete"""
        task = Task(id="1", title="Test Task", description="Test Description")
        task.mark_complete()  # First mark as complete

        assert task.completed is True
        task.mark_incomplete()
        assert task.completed is False

    def test_task_update(self):
        """Test updating task details"""
        task = Task(id="1", title="Test Task", description="Test Description")

        task.update(title="Updated Title", description="Updated Description")
        assert task.title == "Updated Title"
        assert task.description == "Updated Description"

    def test_task_update_partial(self):
        """Test updating only title or description"""
        task = Task(id="1", title="Test Task", description="Test Description")

        # Update only title
        task.update(title="New Title")
        assert task.title == "New Title"
        assert task.description == "Test Description"

        # Update only description
        task.update(description="New Description")
        assert task.title == "New Title"
        assert task.description == "New Description"

    def test_task_str_representation(self):
        """Test string representation of task"""
        task = Task(id="1", title="Test Task", description="Test Description")

        expected_pending = "[○] 1: Test Task - Test Description"
        assert str(task) == expected_pending

        task.mark_complete()
        expected_complete = "[✓] 1: Test Task - Test Description"
        assert str(task) == expected_complete


class TestTaskList:
    """Test the TaskList model"""

    def test_add_task(self):
        """Test adding a task to the list"""
        task_list = TaskList()

        task = task_list.add_task("Test Title", "Test Description")

        assert task.id in task_list.tasks
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False

    def test_get_task(self):
        """Test getting a task by ID"""
        task_list = TaskList()
        added_task = task_list.add_task("Test Title", "Test Description")

        retrieved_task = task_list.get_task(added_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == added_task.id
        assert retrieved_task.title == "Test Title"

    def test_get_task_not_found(self):
        """Test getting a non-existent task"""
        task_list = TaskList()

        task = task_list.get_task("non-existent-id")

        assert task is None

    def test_get_all_tasks(self):
        """Test getting all tasks"""
        task_list = TaskList()
        task1 = task_list.add_task("Task 1", "Description 1")
        task2 = task_list.add_task("Task 2", "Description 2")

        all_tasks = task_list.get_all_tasks()

        assert len(all_tasks) == 2
        assert task1 in all_tasks
        assert task2 in all_tasks

    def test_update_task(self):
        """Test updating a task"""
        task_list = TaskList()
        task = task_list.add_task("Original Title", "Original Description")

        success = task_list.update_task(task.id, "New Title", "New Description")

        assert success is True
        updated_task = task_list.get_task(task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_not_found(self):
        """Test updating a non-existent task"""
        task_list = TaskList()

        success = task_list.update_task("non-existent-id", "New Title", "New Description")

        assert success is False

    def test_delete_task(self):
        """Test deleting a task"""
        task_list = TaskList()
        task = task_list.add_task("Test Title", "Test Description")

        success = task_list.delete_task(task.id)

        assert success is True
        assert task_list.get_task(task.id) is None
        assert len(task_list.get_all_tasks()) == 0

    def test_delete_task_not_found(self):
        """Test deleting a non-existent task"""
        task_list = TaskList()

        success = task_list.delete_task("non-existent-id")

        assert success is False

    def test_toggle_task_status(self):
        """Test toggling task status"""
        task_list = TaskList()
        task = task_list.add_task("Test Title", "Test Description")

        # Initially should be incomplete
        assert task.completed is False

        # Toggle to complete
        success = task_list.toggle_task_status(task.id)
        assert success is True
        assert task_list.get_task(task.id).completed is True

        # Toggle back to incomplete
        success = task_list.toggle_task_status(task.id)
        assert success is True
        assert task_list.get_task(task.id).completed is False

    def test_toggle_task_status_not_found(self):
        """Test toggling status of non-existent task"""
        task_list = TaskList()

        success = task_list.toggle_task_status("non-existent-id")

        assert success is False