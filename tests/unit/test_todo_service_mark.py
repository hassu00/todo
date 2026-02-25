"""
Unit tests for mark_task_complete and mark_task_incomplete functionality in TodoService.
"""

import pytest
from src.services.todo_service import TodoService


def test_mark_task_complete_success():
    """Test successfully marking a task as complete."""
    service = TodoService()
    task_id = service.add_task("Test Task")
    
    # Initially, the task should be incomplete
    assert service.tasks[0].completed is False
    
    # Mark the task as complete
    result = service.mark_task_complete(task_id)
    
    # Verify the result and state change
    assert result is True
    assert service.tasks[0].completed is True


def test_mark_task_complete_nonexistent():
    """Test marking a non-existent task as complete raises ValueError."""
    service = TodoService()
    
    with pytest.raises(ValueError) as exc_info:
        service.mark_task_complete(1)
    
    assert "Task with ID 1 does not exist" in str(exc_info.value)


def test_mark_task_complete_invalid_id():
    """Test marking a task with invalid ID raises ValueError."""
    service = TodoService()
    
    with pytest.raises(ValueError) as exc_info:
        service.mark_task_complete("invalid")
    
    assert "Invalid task ID: invalid" in str(exc_info.value)
    
    with pytest.raises(ValueError) as exc_info:
        service.mark_task_complete(-1)
    
    assert "Invalid task ID: -1" in str(exc_info.value)
    
    with pytest.raises(ValueError) as exc_info:
        service.mark_task_complete(0)
    
    assert "Invalid task ID: 0" in str(exc_info.value)


def test_mark_task_incomplete_success():
    """Test successfully marking a task as incomplete."""
    service = TodoService()
    task_id = service.add_task("Test Task")
    
    # Mark the task as complete first
    service.mark_task_complete(task_id)
    assert service.tasks[0].completed is True
    
    # Now mark it as incomplete
    result = service.mark_task_incomplete(task_id)
    
    # Verify the result and state change
    assert result is True
    assert service.tasks[0].completed is False


def test_mark_task_incomplete_nonexistent():
    """Test marking a non-existent task as incomplete raises ValueError."""
    service = TodoService()
    
    with pytest.raises(ValueError) as exc_info:
        service.mark_task_incomplete(1)
    
    assert "Task with ID 1 does not exist" in str(exc_info.value)


def test_mark_task_incomplete_invalid_id():
    """Test marking a task with invalid ID raises ValueError."""
    service = TodoService()
    
    with pytest.raises(ValueError) as exc_info:
        service.mark_task_incomplete("invalid")
    
    assert "Invalid task ID: invalid" in str(exc_info.value)
    
    with pytest.raises(ValueError) as exc_info:
        service.mark_task_incomplete(-1)
    
    assert "Invalid task ID: -1" in str(exc_info.value)
    
    with pytest.raises(ValueError) as exc_info:
        service.mark_task_incomplete(0)
    
    assert "Invalid task ID: 0" in str(exc_info.value)


def test_mark_task_complete_already_complete():
    """Test marking an already complete task as complete."""
    service = TodoService()
    task_id = service.add_task("Test Task")
    
    # Mark the task as complete
    service.mark_task_complete(task_id)
    assert service.tasks[0].completed is True
    
    # Mark it as complete again
    result = service.mark_task_complete(task_id)
    
    # Should still return True and remain complete
    assert result is True
    assert service.tasks[0].completed is True


def test_mark_task_incomplete_already_incomplete():
    """Test marking an already incomplete task as incomplete."""
    service = TodoService()
    task_id = service.add_task("Test Task")
    
    # Task is initially incomplete
    assert service.tasks[0].completed is False
    
    # Mark it as incomplete again
    result = service.mark_task_incomplete(task_id)
    
    # Should still return True and remain incomplete
    assert result is True
    assert service.tasks[0].completed is False


def test_mark_task_complete_multiple_tasks():
    """Test marking specific tasks as complete in a list with multiple tasks."""
    service = TodoService()
    
    # Add multiple tasks
    id1 = service.add_task("Task 1")
    id2 = service.add_task("Task 2")
    id3 = service.add_task("Task 3")
    
    # Mark only the second task as complete
    service.mark_task_complete(id2)
    
    # Verify the states
    assert service.tasks[0].completed is False  # Task 1
    assert service.tasks[1].completed is True   # Task 2
    assert service.tasks[2].completed is False  # Task 3


def test_mark_task_incomplete_multiple_tasks():
    """Test marking specific tasks as incomplete in a list with multiple tasks."""
    service = TodoService()
    
    # Add multiple tasks
    id1 = service.add_task("Task 1")
    id2 = service.add_task("Task 2")
    id3 = service.add_task("Task 3")
    
    # Mark all as complete
    service.mark_task_complete(id1)
    service.mark_task_complete(id2)
    service.mark_task_complete(id3)
    
    # Now mark only the second task as incomplete
    service.mark_task_incomplete(id2)
    
    # Verify the states
    assert service.tasks[0].completed is True   # Task 1
    assert service.tasks[1].completed is False  # Task 2
    assert service.tasks[2].completed is True   # Task 3