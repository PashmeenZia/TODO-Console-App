"""
Integration tests for CLI flow
"""
import pytest
from unittest.mock import patch, MagicMock
from src.cli.menu import TodoCLI
from src.services.task_service import TaskService


class TestCLIFlow:
    """Test the CLI integration flow"""

    def setup_method(self):
        """Set up a fresh TodoCLI for each test"""
        self.cli = TodoCLI()

    def test_add_task_flow(self):
        """Test the complete add task flow"""
        initial_count = len(self.cli.task_service.get_all_tasks())

        # Add a task
        task = self.cli.task_service.add_task("Integration Test Task", "Integration test description")

        # Verify task was added
        all_tasks = self.cli.task_service.get_all_tasks()
        assert len(all_tasks) == initial_count + 1
        assert task in all_tasks
        assert task.title == "Integration Test Task"
        assert task.description == "Integration test description"

    def test_view_tasks_flow(self):
        """Test the complete view tasks flow"""
        # Add some tasks
        task1 = self.cli.task_service.add_task("Task 1", "Description 1")
        task2 = self.cli.task_service.add_task("Task 2", "Description 2")

        # Get all tasks
        all_tasks = self.cli.task_service.get_all_tasks()

        # Verify both tasks are present
        assert len(all_tasks) == 2
        task_ids = [task.id for task in all_tasks]
        assert task1.id in task_ids
        assert task2.id in task_ids

    def test_mark_task_complete_flow(self):
        """Test the complete mark task complete flow"""
        # Add a task
        task = self.cli.task_service.add_task("Test Task", "Test Description")

        # Verify it starts as incomplete
        assert task.completed is False

        # Mark as complete
        success = self.cli.task_service.toggle_task_status(task.id)
        assert success is True

        # Verify it's now complete
        updated_task = self.cli.task_service.get_task(task.id)
        assert updated_task.completed is True

        # Mark as incomplete again
        success = self.cli.task_service.toggle_task_status(task.id)
        assert success is True

        # Verify it's now incomplete
        updated_task = self.cli.task_service.get_task(task.id)
        assert updated_task.completed is False

    def test_update_task_flow(self):
        """Test the complete update task flow"""
        # Add a task
        original_task = self.cli.task_service.add_task("Original Title", "Original Description")

        # Update the task
        success = self.cli.task_service.update_task(
            original_task.id,
            "Updated Title",
            "Updated Description"
        )
        assert success is True

        # Verify the update
        updated_task = self.cli.task_service.get_task(original_task.id)
        assert updated_task.title == "Updated Title"
        assert updated_task.description == "Updated Description"

    def test_delete_task_flow(self):
        """Test the complete delete task flow"""
        # Add a task
        task = self.cli.task_service.add_task("Test Task", "Test Description")

        # Verify it exists
        all_tasks = self.cli.task_service.get_all_tasks()
        assert len(all_tasks) == 1

        # Delete the task
        success = self.cli.task_service.delete_task(task.id)
        assert success is True

        # Verify it's gone
        all_tasks = self.cli.task_service.get_all_tasks()
        assert len(all_tasks) == 0
        assert self.cli.task_service.get_task(task.id) is None

    def test_multiple_operations_flow(self):
        """Test multiple operations in sequence"""
        # Start with no tasks
        assert len(self.cli.task_service.get_all_tasks()) == 0

        # Add multiple tasks
        task1 = self.cli.task_service.add_task("Task 1", "Description 1")
        task2 = self.cli.task_service.add_task("Task 2", "Description 2")
        task3 = self.cli.task_service.add_task("Task 3", "Description 3")

        # Verify all tasks exist
        all_tasks = self.cli.task_service.get_all_tasks()
        assert len(all_tasks) == 3

        # Mark one as complete
        success = self.cli.task_service.toggle_task_status(task2.id)
        assert success is True
        assert self.cli.task_service.get_task(task2.id).completed is True

        # Update another task
        success = self.cli.task_service.update_task(task1.id, "Updated Task 1", "Updated Description")
        assert success is True
        updated_task = self.cli.task_service.get_task(task1.id)
        assert updated_task.title == "Updated Task 1"

        # Delete one task
        success = self.cli.task_service.delete_task(task3.id)
        assert success is True

        # Verify final state: 2 tasks remain, one completed, one updated
        final_tasks = self.cli.task_service.get_all_tasks()
        assert len(final_tasks) == 2

        task_ids = [task.id for task in final_tasks]
        assert task1.id in task_ids
        assert task2.id in task_ids
        assert task3.id not in task_ids  # Should be deleted

        # Verify the updated task
        updated_task = self.cli.task_service.get_task(task1.id)
        assert updated_task.title == "Updated Task 1"

        # Verify the completed task
        completed_task = self.cli.task_service.get_task(task2.id)
        assert completed_task.completed is True


class TestCLIServiceIntegration:
    """Test integration between CLI and Service layers"""

    def test_cli_service_consistency(self):
        """Test that CLI and Service layer operations are consistent"""
        cli = TodoCLI()
        service = cli.task_service

        # Add task via service
        task = service.add_task("Service Task", "Added via service")

        # Verify via CLI (service layer)
        retrieved_task = service.get_task(task.id)
        assert retrieved_task is not None
        assert retrieved_task.title == "Service Task"

        # Verify via CLI's service reference
        all_tasks = service.get_all_tasks()
        assert len(all_tasks) == 1
        assert all_tasks[0].id == task.id

        # Update via service
        success = service.update_task(task.id, "Updated Service Task", "Updated description")
        assert success is True

        # Verify update via service
        updated_task = service.get_task(task.id)
        assert updated_task.title == "Updated Service Task"

        # Delete via service
        delete_success = service.delete_task(task.id)
        assert delete_success is True

        # Verify deletion via service
        final_tasks = service.get_all_tasks()
        assert len(final_tasks) == 0

    def test_error_handling_consistency(self):
        """Test that error handling is consistent across layers"""
        cli = TodoCLI()
        service = cli.task_service

        # Test invalid task ID handling
        with pytest.raises(ValueError, match="Task with ID 'invalid-id' not found"):
            service.toggle_task_status("invalid-id")

        # Test empty title handling
        with pytest.raises(ValueError, match="Task title cannot be empty"):
            service.add_task("", "Description")

        # Test long title handling
        with pytest.raises(ValueError, match="Task title is too long"):
            service.add_task("A" * 201, "Description")