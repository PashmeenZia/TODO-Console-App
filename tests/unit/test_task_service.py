"""
Unit tests for TaskService
"""
import pytest
from src.services.task_service import TaskService
from src.models.task import Task


class TestTaskService:
    """Test the TaskService class"""

    def setup_method(self):
        """Set up a fresh TaskService for each test"""
        self.service = TaskService()

    def test_add_task_success(self):
        """Test adding a valid task"""
        task = self.service.add_task("Test Title", "Test Description")

        assert isinstance(task, Task)
        assert task.title == "Test Title"
        assert task.description == "Test Description"
        assert task.completed is False
        assert task.id is not None

    def test_add_task_empty_title(self):
        """Test adding a task with empty title raises ValueError"""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            self.service.add_task("", "Test Description")

    def test_add_task_whitespace_only_title(self):
        """Test adding a task with whitespace-only title raises ValueError"""
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            self.service.add_task("   ", "Test Description")

    def test_add_task_long_title(self):
        """Test adding a task with title exceeding max length"""
        long_title = "A" * 201  # Exceeds max length of 200
        with pytest.raises(ValueError, match="Task title is too long"):
            self.service.add_task(long_title, "Test Description")

    def test_add_task_long_description(self):
        """Test adding a task with description exceeding max length"""
        long_description = "A" * 1001  # Exceeds max length of 1000
        with pytest.raises(ValueError, match="Task description is too long"):
            self.service.add_task("Test Title", long_description)

    def test_get_task(self):
        """Test getting a task by ID"""
        original_task = self.service.add_task("Test Title", "Test Description")

        retrieved_task = self.service.get_task(original_task.id)

        assert retrieved_task is not None
        assert retrieved_task.id == original_task.id
        assert retrieved_task.title == "Test Title"

    def test_get_task_not_found(self):
        """Test getting a non-existent task"""
        task = self.service.get_task("non-existent-id")

        assert task is None

    def test_get_all_tasks(self):
        """Test getting all tasks"""
        task1 = self.service.add_task("Task 1", "Description 1")
        task2 = self.service.add_task("Task 2", "Description 2")

        all_tasks = self.service.get_all_tasks()

        assert len(all_tasks) == 2
        task_ids = [task.id for task in all_tasks]
        assert task1.id in task_ids
        assert task2.id in task_ids

    def test_update_task_success(self):
        """Test updating a task successfully"""
        original_task = self.service.add_task("Original Title", "Original Description")

        success = self.service.update_task(original_task.id, "New Title", "New Description")

        assert success is True
        updated_task = self.service.get_task(original_task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_empty_title(self):
        """Test updating a task with empty title raises ValueError"""
        task = self.service.add_task("Original Title", "Original Description")

        with pytest.raises(ValueError, match="Task title cannot be empty"):
            self.service.update_task(task.id, "", "New Description")

    def test_update_task_long_title(self):
        """Test updating a task with title exceeding max length"""
        task = self.service.add_task("Original Title", "Original Description")

        long_title = "A" * 201  # Exceeds max length of 200
        with pytest.raises(ValueError, match="Task title is too long"):
            self.service.update_task(task.id, long_title, "New Description")

    def test_update_task_long_description(self):
        """Test updating a task with description exceeding max length"""
        task = self.service.add_task("Original Title", "Original Description")

        long_description = "A" * 1001  # Exceeds max length of 1000
        with pytest.raises(ValueError, match="Task description is too long"):
            self.service.update_task(task.id, "New Title", long_description)

    def test_update_task_partial(self):
        """Test updating only title or description"""
        original_task = self.service.add_task("Original Title", "Original Description")

        # Update only title
        success = self.service.update_task(original_task.id, title="New Title")
        assert success is True
        updated_task = self.service.get_task(original_task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "Original Description"

        # Update only description
        success = self.service.update_task(original_task.id, description="New Description")
        assert success is True
        updated_task = self.service.get_task(original_task.id)
        assert updated_task.title == "New Title"
        assert updated_task.description == "New Description"

    def test_update_task_not_found(self):
        """Test updating a non-existent task"""
        success = self.service.update_task("non-existent-id", "New Title", "New Description")

        assert success is False

    def test_delete_task_success(self):
        """Test deleting a task successfully"""
        task = self.service.add_task("Test Title", "Test Description")

        success = self.service.delete_task(task.id)

        assert success is True
        assert self.service.get_task(task.id) is None

    def test_delete_task_not_found(self):
        """Test deleting a non-existent task"""
        success = self.service.delete_task("non-existent-id")

        assert success is False

    def test_toggle_task_status_success(self):
        """Test toggling task status successfully"""
        task = self.service.add_task("Test Title", "Test Description")

        # Initially should be incomplete
        assert task.completed is False

        # Toggle to complete
        success = self.service.toggle_task_status(task.id)
        assert success is True
        updated_task = self.service.get_task(task.id)
        assert updated_task.completed is True

        # Toggle back to incomplete
        success = self.service.toggle_task_status(task.id)
        assert success is True
        updated_task = self.service.get_task(task.id)
        assert updated_task.completed is False

    def test_toggle_task_status_not_found(self):
        """Test toggling status of non-existent task raises ValueError"""
        with pytest.raises(ValueError, match="Task with ID 'non-existent-id' not found"):
            self.service.toggle_task_status("non-existent-id")

    def test_validate_task_id_exists(self):
        """Test validating an existing task ID"""
        task = self.service.add_task("Test Title", "Test Description")

        result = self.service.validate_task_id(task.id)

        assert result is True

    def test_validate_task_id_not_exists(self):
        """Test validating a non-existent task ID"""
        result = self.service.validate_task_id("non-existent-id")

        assert result is False