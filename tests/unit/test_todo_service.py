"""
Unit tests for add_task functionality in TodoService.
"""

import pytest
from src.services.todo_service import TodoService


def test_add_task_success():
    """Test successfully adding a task."""
    service = TodoService()
    
    # Add a task with title only
    task_id = service.add_task("Test Title")
    
    assert task_id == 1
    assert len(service.tasks) == 1
    assert service.tasks[0].id == 1
    assert service.tasks[0].title == "Test Title"
    assert service.tasks[0].description == ""
    assert service.tasks[0].completed is False
    
    # Add another task with title and description
    task_id2 = service.add_task("Test Title 2", "Test Description")
    
    assert task_id2 == 2
    assert len(service.tasks) == 2
    assert service.tasks[1].id == 2
    assert service.tasks[1].title == "Test Title 2"
    assert service.tasks[1].description == "Test Description"
    assert service.tasks[1].completed is False


def test_add_task_with_description():
    """Test adding a task with description."""
    service = TodoService()
    
    task_id = service.add_task("Test Title", "Test Description")
    
    assert task_id == 1
    assert len(service.tasks) == 1
    assert service.tasks[0].title == "Test Title"
    assert service.tasks[0].description == "Test Description"


def test_add_task_invalid_title():
    """Test adding a task with invalid title raises ValueError."""
    service = TodoService()
    
    # Empty title
    with pytest.raises(ValueError):
        service.add_task("")
    
    # Whitespace-only title
    with pytest.raises(ValueError):
        service.add_task("   ")
    
    # Non-string title
    with pytest.raises(ValueError):
        service.add_task(None)
    
    # Non-string title
    with pytest.raises(ValueError):
        service.add_task(123)


def test_add_task_auto_increment_id():
    """Test that task IDs are auto-incremented."""
    service = TodoService()
    
    # Add first task
    id1 = service.add_task("First Task")
    assert id1 == 1
    
    # Add second task
    id2 = service.add_task("Second Task")
    assert id2 == 2
    
    # Add third task
    id3 = service.add_task("Third Task")
    assert id3 == 3
    
    # Verify all tasks exist with correct IDs
    assert len(service.tasks) == 3
    assert service.tasks[0].id == 1
    assert service.tasks[1].id == 2
    assert service.tasks[2].id == 3


def test_add_task_next_id_tracking():
    """Test that the next_id is properly tracked."""
    service = TodoService()
    
    # Initially, next_id should be 1
    assert service.next_id == 1
    
    # After adding one task, next_id should be 2
    service.add_task("First Task")
    assert service.next_id == 2
    
    # After adding another task, next_id should be 3
    service.add_task("Second Task")
    assert service.next_id == 3