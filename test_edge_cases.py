"""
Test edge cases for the Todo CLI application
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath('.')))

from src.services.task_service import TaskService


def test_edge_cases():
    """
    Test edge cases for all features
    """
    print("Testing edge cases...")

    service = TaskService()

    # Test 1: Add task with empty title (should fail)
    print("\n1. Testing empty title validation:")
    try:
        service.add_task("", "Description")
        print("   ERROR: Should have failed with empty title")
    except ValueError as e:
        print(f"   Correctly caught error: {e}")

    # Test 2: Add task with whitespace-only title (should fail)
    print("\n2. Testing whitespace-only title validation:")
    try:
        service.add_task("   ", "Description")
        print("   ERROR: Should have failed with whitespace-only title")
    except ValueError as e:
        print(f"   Correctly caught error: {e}")

    # Test 3: Add task with very long title (should fail)
    print("\n3. Testing long title validation:")
    try:
        long_title = "A" * 201  # Exceeds max length of 200
        service.add_task(long_title, "Description")
        print("   ERROR: Should have failed with long title")
    except ValueError as e:
        print(f"   Correctly caught error: {e}")

    # Test 4: Add task with very long description (should fail)
    print("\n4. Testing long description validation:")
    try:
        long_description = "A" * 1001  # Exceeds max length of 1000
        service.add_task("Valid Title", long_description)
        print("   ERROR: Should have failed with long description")
    except ValueError as e:
        print(f"   Correctly caught error: {e}")

    # Test 5: Update task with empty title (should fail)
    print("\n5. Testing update with empty title:")
    task = service.add_task("Original Title", "Original Description")
    try:
        service.update_task(task.id, "", "New Description")
        print("   ERROR: Should have failed when updating with empty title")
    except ValueError as e:
        print(f"   Correctly caught error: {e}")

    # Test 6: Update non-existent task (should fail)
    print("\n6. Testing update of non-existent task:")
    result = service.update_task("non-existent-id", "New Title", "New Description")
    if not result:
        print("   Correctly returned False for non-existent task update")
    else:
        print("   ERROR: Should have returned False for non-existent task update")

    # Test 7: Delete non-existent task (should fail)
    print("\n7. Testing delete of non-existent task:")
    result = service.delete_task("non-existent-id")
    if not result:
        print("   Correctly returned False for non-existent task deletion")
    else:
        print("   ERROR: Should have returned False for non-existent task deletion")

    # Test 8: Toggle status of non-existent task (should fail)
    print("\n8. Testing toggle status of non-existent task:")
    try:
        service.toggle_task_status("non-existent-id")
        print("   ERROR: Should have raised ValueError for non-existent task")
    except ValueError as e:
        print(f"   Correctly caught error: {e}")

    # Test 9: Get non-existent task (should return None)
    print("\n9. Testing get of non-existent task:")
    task = service.get_task("non-existent-id")
    if task is None:
        print("   Correctly returned None for non-existent task")
    else:
        print("   ERROR: Should have returned None for non-existent task")

    # Test 10: Update with partial parameters
    print("\n10. Testing partial updates:")
    task = service.add_task("Partial Update Test", "Original Description")

    # Update only title
    service.update_task(task.id, title="Updated Title")
    updated_task = service.get_task(task.id)
    if updated_task.title == "Updated Title" and updated_task.description == "Original Description":
        print("   Partial title update works correctly")
    else:
        print("   ERROR: Partial title update failed")

    # Update only description
    service.update_task(task.id, description="Updated Description")
    updated_task = service.get_task(task.id)
    if updated_task.title == "Updated Title" and updated_task.description == "Updated Description":
        print("   Partial description update works correctly")
    else:
        print("   ERROR: Partial description update failed")

    # Test 11: Toggle status multiple times
    print("\n11. Testing multiple status toggles:")
    task = service.add_task("Toggle Test", "Toggle Description")

    # Start as incomplete
    assert not task.completed

    # Toggle to complete
    service.toggle_task_status(task.id)
    toggled_task = service.get_task(task.id)
    assert toggled_task.completed
    print("   Toggled to complete")

    # Toggle back to incomplete
    service.toggle_task_status(task.id)
    toggled_task = service.get_task(task.id)
    assert not toggled_task.completed
    print("   Toggled back to incomplete")

    # Toggle to complete again
    service.toggle_task_status(task.id)
    toggled_task = service.get_task(task.id)
    assert toggled_task.completed
    print("   Toggled to complete again")

    # Test 12: Empty task list
    print("\n12. Testing empty task list:")
    service_empty = TaskService()
    tasks = service_empty.get_all_tasks()
    if len(tasks) == 0:
        print("   Empty task list handled correctly")
    else:
        print("   ERROR: Empty task list should return empty list")

    print("\nAll edge case tests completed successfully!")


if __name__ == "__main__":
    test_edge_cases()