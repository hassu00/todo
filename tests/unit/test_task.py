"""
Unit tests for the Task model in the Todo Console Application.
"""

import pytest
from src.models.task import Task


def test_task_creation_with_required_fields():
    """Test creating a task with required fields only."""
    task = Task(1, "Test Title")
    
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == ""
    assert task.completed is False


def test_task_creation_with_all_fields():
    """Test creating a task with all fields."""
    task = Task(1, "Test Title", "Test Description", True)
    
    assert task.id == 1
    assert task.title == "Test Title"
    assert task.description == "Test Description"
    assert task.completed is True


def test_task_creation_invalid_id():
    """Test creating a task with invalid ID raises ValueError."""
    with pytest.raises(ValueError):
        Task(0, "Test Title")  # ID must be positive
    
    with pytest.raises(ValueError):
        Task(-1, "Test Title")  # ID must be positive
    
    with pytest.raises(ValueError):
        Task("invalid", "Test Title")  # ID must be integer


def test_task_creation_invalid_title():
    """Test creating a task with invalid title raises ValueError."""
    with pytest.raises(ValueError):
        Task(1, "")  # Title cannot be empty
    
    with pytest.raises(ValueError):
        Task(1, "   ")  # Title cannot be whitespace only
    
    with pytest.raises(ValueError):
        Task(1, None)  # Title cannot be None


def test_task_creation_invalid_description():
    """Test creating a task with invalid description raises ValueError."""
    with pytest.raises(ValueError):
        Task(1, "Test Title", 123)  # Description must be string


def test_task_creation_invalid_completed():
    """Test creating a task with invalid completed status raises ValueError."""
    with pytest.raises(ValueError):
        Task(1, "Test Title", "Test Desc", "invalid")  # Completed must be boolean


def test_task_repr():
    """Test the string representation of a task."""
    task = Task(1, "Test Title", "Test Description", False)
    repr_str = repr(task)
    assert "[ ] 1. Test Title - Test Description" in repr_str
    
    task.mark_complete()
    repr_str = repr(task)
    assert "[X] 1. Test Title - Test Description" in repr_str


def test_task_to_dict():
    """Test converting a task to dictionary."""
    task = Task(1, "Test Title", "Test Description", True)
    task_dict = task.to_dict()
    
    expected = {
        "id": 1,
        "title": "Test Title",
        "description": "Test Description",
        "completed": True
    }
    
    assert task_dict == expected


def test_task_mark_complete():
    """Test marking a task as complete."""
    task = Task(1, "Test Title")
    assert task.completed is False
    
    task.mark_complete()
    assert task.completed is True


def test_task_mark_incomplete():
    """Test marking a task as incomplete."""
    task = Task(1, "Test Title", completed=True)
    assert task.completed is True
    
    task.mark_incomplete()
    assert task.completed is False


def test_task_update():
    """Test updating task title and description."""
    task = Task(1, "Original Title", "Original Description")
    
    # Update both title and description
    task.update("New Title", "New Description")
    assert task.title == "New Title"
    assert task.description == "New Description"
    
    # Update only title
    task.update("Another Title")
    assert task.title == "Another Title"
    assert task.description == "New Description"  # Should remain unchanged
    
    # Update only description
    task.update(description="Another Description")
    assert task.title == "Another Title"  # Should remain unchanged
    assert task.description == "Another Description"


def test_task_update_invalid_title():
    """Test updating task with invalid title raises ValueError."""
    task = Task(1, "Original Title")
    
    with pytest.raises(ValueError):
        task.update("")  # Title cannot be empty
    
    with pytest.raises(ValueError):
        task.update("   ")  # Title cannot be whitespace only


def test_task_update_invalid_description():
    """Test updating task with invalid description raises ValueError."""
    task = Task(1, "Original Title")
    
    with pytest.raises(ValueError):
        task.update(description=123)  # Description must be string