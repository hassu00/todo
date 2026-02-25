"""
Unit tests for delete_task functionality in TodoService.
"""

import pytest
from src.services.todo_service import TodoService


def test_delete_task_success():
    """Test successfully deleting a task."""
    service = TodoService()
    task_id = service.add_task("Test Task")
    
    # Verify the task exists
    assert len(service.tasks) == 1
    assert service.tasks[0].id == task_id
    
    # Delete the task
    result = service.delete_task(task_id)
    
    # Verify the result and that the task was removed
    assert result is True
    assert len(service.tasks) == 0


def test_delete_task_nonexistent():
    """Test deleting a non-existent task raises ValueError."""
    service = TodoService()
    
    with pytest.raises(ValueError) as exc_info:
        service.delete_task(1)
    
    assert "Task with ID 1 does not exist" in str(exc_info.value)


def test_delete_task_invalid_id():
    """Test deleting a task with invalid ID raises ValueError."""
    service = TodoService()
    
    with pytest.raises(ValueError) as exc_info:
        service.delete_task("invalid")
    
    assert "Invalid task ID: invalid" in str(exc_info.value)
    
    with pytest.raises(ValueError) as exc_info:
        service.delete_task(-1)
    
    assert "Invalid task ID: -1" in str(exc_info.value)
    
    with pytest.raises(ValueError) as exc_info:
        service.delete_task(0)
    
    assert "Invalid task ID: 0" in str(exc_info.value)


def test_delete_middle_task():
    """Test deleting a task from the middle of the list."""
    service = TodoService()
    
    # Add multiple tasks
    id1 = service.add_task("Task 1")
    id2 = service.add_task("Task 2")
    id3 = service.add_task("Task 3")
    
    # Verify initial state
    assert len(service.tasks) == 3
    assert service.tasks[0].id == id1
    assert service.tasks[1].id == id2
    assert service.tasks[2].id == id3
    
    # Delete the middle task
    result = service.delete_task(id2)
    
    # Verify the result and state
    assert result is True
    assert len(service.tasks) == 2
    assert service.tasks[0].id == id1
    assert service.tasks[1].id == id3  # Task 3 should now be at index 1


def test_delete_first_task():
    """Test deleting the first task in the list."""
    service = TodoService()
    
    # Add multiple tasks
    id1 = service.add_task("Task 1")
    id2 = service.add_task("Task 2")
    id3 = service.add_task("Task 3")
    
    # Verify initial state
    assert len(service.tasks) == 3
    assert service.tasks[0].id == id1
    assert service.tasks[1].id == id2
    assert service.tasks[2].id == id3
    
    # Delete the first task
    result = service.delete_task(id1)
    
    # Verify the result and state
    assert result is True
    assert len(service.tasks) == 2
    assert service.tasks[0].id == id2  # Task 2 should now be at index 0
    assert service.tasks[1].id == id3  # Task 3 should now be at index 1


def test_delete_last_task():
    """Test deleting the last task in the list."""
    service = TodoService()
    
    # Add multiple tasks
    id1 = service.add_task("Task 1")
    id2 = service.add_task("Task 2")
    id3 = service.add_task("Task 3")
    
    # Verify initial state
    assert len(service.tasks) == 3
    assert service.tasks[0].id == id1
    assert service.tasks[1].id == id2
    assert service.tasks[2].id == id3
    
    # Delete the last task
    result = service.delete_task(id3)
    
    # Verify the result and state
    assert result is True
    assert len(service.tasks) == 2
    assert service.tasks[0].id == id1
    assert service.tasks[1].id == id2


def test_delete_all_tasks():
    """Test deleting all tasks one by one."""
    service = TodoService()
    
    # Add multiple tasks
    id1 = service.add_task("Task 1")
    id2 = service.add_task("Task 2")
    id3 = service.add_task("Task 3")
    
    # Verify initial state
    assert len(service.tasks) == 3
    
    # Delete all tasks
    service.delete_task(id1)
    service.delete_task(id2)
    service.delete_task(id3)
    
    # Verify all tasks are gone
    assert len(service.tasks) == 0


def test_delete_task_preserves_other_tasks():
    """Test that deleting one task doesn't affect others."""
    service = TodoService()
    
    # Add multiple tasks with different properties
    id1 = service.add_task("Task 1", "Description 1")
    id2 = service.add_task("Task 2", "Description 2")
    id3 = service.add_task("Task 3", "Description 3")
    
    # Mark task 2 as complete
    service.mark_task_complete(id2)
    
    # Verify initial state
    assert len(service.tasks) == 3
    assert service.tasks[1].completed is True  # Task 2 is complete
    
    # Delete task 1
    service.delete_task(id1)
    
    # Verify that other tasks are unaffected
    assert len(service.tasks) == 2
    assert service.tasks[0].id == id2  # Task 2 still exists
    assert service.tasks[0].completed is True  # Task 2 is still complete
    assert service.tasks[1].id == id3  # Task 3 still exists
    assert service.tasks[1].completed is False  # Task 3 is still incomplete


def test_delete_task_id_generation():
    """Test that deleting tasks doesn't affect ID generation for new tasks."""
    service = TodoService()
    
    # Add and delete some tasks
    id1 = service.add_task("Task 1")
    id2 = service.add_task("Task 2")
    service.delete_task(id1)
    
    # Add a new task - it should get the next available ID
    id3 = service.add_task("Task 3")
    
    # The new task should get ID 3 (the next in sequence)
    assert id3 == 3
    
    # Verify the state
    assert len(service.tasks) == 2
    assert service.tasks[0].id == id2  # Task 2 remains
    assert service.tasks[1].id == id3  # Task 3 was added