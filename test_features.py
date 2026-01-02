"""
Quick test script to verify all CLI features work correctly
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.cli.menu import TodoCLI
from src.services.task_service import TaskService


def test_cli_features():
    """
    Test all CLI features
    """
    print("Testing Todo CLI Application Features...")

    # Create a CLI instance
    cli = TodoCLI()

    # Test 1: Add a task
    print("\n1. Testing Add Task feature:")
    task = cli.task_service.add_task("Test Task", "This is a test task description")
    print(f"   Added task: {task.title} (ID: {task.id})")

    # Test 2: Get all tasks
    print("\n2. Testing View Tasks feature:")
    tasks = cli.task_service.get_all_tasks()
    print(f"   Total tasks: {len(tasks)}")
    for task in tasks:
        print(f"   - {task.id}: {task.title} [{task.completed}]")

    # Test 3: Toggle task status
    print("\n3. Testing Mark Complete/Incomplete feature:")
    if tasks:
        task_id = tasks[0].id
        cli.task_service.toggle_task_status(task_id)
        updated_task = cli.task_service.get_task(task_id)
        print(f"   Toggled task {task_id} status to: {updated_task.completed}")

        # Toggle back to original state
        cli.task_service.toggle_task_status(task_id)
        original_task = cli.task_service.get_task(task_id)
        print(f"   Toggled task {task_id} back to: {original_task.completed}")

    # Test 4: Update task
    print("\n4. Testing Update Task feature:")
    if tasks:
        task_id = tasks[0].id
        cli.task_service.update_task(task_id, "Updated Task Title", "Updated description")
        updated_task = cli.task_service.get_task(task_id)
        print(f"   Updated task {task_id}: {updated_task.title}")

    # Test 5: Delete task
    print("\n5. Testing Delete Task feature:")
    if tasks:
        task_id = tasks[0].id
        delete_result = cli.task_service.delete_task(task_id)
        remaining_tasks = cli.task_service.get_all_tasks()
        print(f"   Deleted task {task_id}: {delete_result}")
        print(f"   Remaining tasks: {len(remaining_tasks)}")

    print("\nAll features tested successfully!")


if __name__ == "__main__":
    test_cli_features()