"""
Unit tests for update_task functionality in TodoService.
"""

import pytest
from src.services.todo_service import TodoService


def test_update_task_success():
    """Test successfully updating a task."""
    service = TodoService()
    task_id = service.add_task("Original Title", "Original Description")
    
    # Verify initial state
    assert service.tasks[0].title == "Original Title"
    assert service.tasks[0].description == "Original Description"
    
    # Update the task
    result = service.update_task(task_id, "New Title", "New Description")
    
    # Verify the result and state change
    assert result is True
    assert service.tasks[0].title == "New Title"
    assert service.tasks[0].description == "New Description"


def test_update_task_title_only():
    """Test updating only the title of a task."""
    service = TodoService()
    task_id = service.add_task("Original Title", "Original Description")
    
    # Update only the title
    result = service.update_task(task_id, "New Title")
    
    # Verify the result and state change
    assert result is True
    assert service.tasks[0].title == "New Title"
    assert service.tasks[0].description == "Original Description"  # Should remain unchanged


def test_update_task_description_only():
    """Test updating only the description of a task."""
    service = TodoService()
    task_id = service.add_task("Original Title", "Original Description")
    
    # Update only the description
    result = service.update_task(task_id, "Original Title", "New Description")
    
    # Verify the result and state change
    assert result is True
    assert service.tasks[0].title == "Original Title"  # Should remain unchanged
    assert service.tasks[0].description == "New Description"


def test_update_task_nonexistent():
    """Test updating a non-existent task raises ValueError."""
    service = TodoService()
    
    with pytest.raises(ValueError) as exc_info:
        service.update_task(1, "New Title", "New Description")
    
    assert "Task with ID 1 does not exist" in str(exc_info.value)


def test_update_task_invalid_id():
    """Test updating a task with invalid ID raises ValueError."""
    service = TodoService()
    
    with pytest.raises(ValueError) as exc_info:
        service.update_task("invalid", "New Title", "New Description")
    
    assert "Invalid task ID: invalid" in str(exc_info.value)
    
    with pytest.raises(ValueError) as exc_info:
        service.update_task(-1, "New Title", "New Description")
    
    assert "Invalid task ID: -1" in str(exc_info.value)
    
    with pytest.raises(ValueError) as exc_info:
        service.update_task(0, "New Title", "New Description")
    
    assert "Invalid task ID: 0" in str(exc_info.value)


def test_update_task_invalid_title():
    """Test updating a task with invalid title raises ValueError."""
    service = TodoService()
    task_id = service.add_task("Original Title")
    
    # Empty title
    with pytest.raises(ValueError) as exc_info:
        service.update_task(task_id, "")
    
    assert "Title must be a non-empty string" in str(exc_info.value)
    
    # Whitespace-only title
    with pytest.raises(ValueError) as exc_info:
        service.update_task(task_id, "   ")
    
    assert "Title must be a non-empty string" in str(exc_info.value)


def test_update_task_preserves_completion_status():
    """Test that updating a task preserves its completion status."""
    service = TodoService()
    task_id = service.add_task("Original Title")
    
    # Mark the task as complete
    service.mark_task_complete(task_id)
    assert service.tasks[0].completed is True
    
    # Update the task
    result = service.update_task(task_id, "New Title", "New Description")
    
    # Verify the result and that completion status is preserved
    assert result is True
    assert service.tasks[0].title == "New Title"
    assert service.tasks[0].description == "New Description"
    assert service.tasks[0].completed is True  # Should remain complete


def test_update_multiple_tasks():
    """Test updating different tasks in a list with multiple tasks."""
    service = TodoService()
    
    # Add multiple tasks
    id1 = service.add_task("Task 1", "Desc 1")
    id2 = service.add_task("Task 2", "Desc 2")
    id3 = service.add_task("Task 3", "Desc 3")
    
    # Update only the second task
    service.update_task(id2, "Updated Task 2", "Updated Desc 2")
    
    # Verify the states
    assert service.tasks[0].title == "Task 1"  # Task 1 unchanged
    assert service.tasks[0].description == "Desc 1"
    assert service.tasks[1].title == "Updated Task 2"  # Task 2 updated
    assert service.tasks[1].description == "Updated Desc 2"
    assert service.tasks[2].title == "Task 3"  # Task 3 unchanged
    assert service.tasks[2].description == "Desc 3"


def test_update_task_special_characters():
    """Test updating a task with special characters in title and description."""
    service = TodoService()
    task_id = service.add_task("Original Title")
    
    special_title = "Title with !@#$%^&*()"
    special_desc = "Description with []{}|;':\",./<>?"
    
    result = service.update_task(task_id, special_title, special_desc)
    
    assert result is True
    assert service.tasks[0].title == special_title
    assert service.tasks[0].description == special_desc