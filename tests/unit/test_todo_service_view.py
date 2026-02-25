"""
Additional unit tests for get_all_tasks functionality in TodoService.
"""

import pytest
from src.services.todo_service import TodoService


def test_get_all_tasks_empty():
    """Test getting all tasks when the list is empty."""
    service = TodoService()
    
    tasks = service.get_all_tasks()
    
    assert tasks == []


def test_get_all_tasks_single_task():
    """Test getting all tasks when there is one task."""
    service = TodoService()
    service.add_task("Test Title", "Test Description")
    
    tasks = service.get_all_tasks()
    
    assert len(tasks) == 1
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Test Title"
    assert tasks[0]["description"] == "Test Description"
    assert tasks[0]["completed"] is False


def test_get_all_tasks_multiple_tasks():
    """Test getting all tasks when there are multiple tasks."""
    service = TodoService()
    
    # Add multiple tasks
    service.add_task("First Task", "Description 1")
    service.add_task("Second Task", "Description 2")
    service.add_task("Third Task")  # No description
    
    tasks = service.get_all_tasks()
    
    assert len(tasks) == 3
    
    # Check first task
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "First Task"
    assert tasks[0]["description"] == "Description 1"
    assert tasks[0]["completed"] is False
    
    # Check second task
    assert tasks[1]["id"] == 2
    assert tasks[1]["title"] == "Second Task"
    assert tasks[1]["description"] == "Description 2"
    assert tasks[1]["completed"] is False
    
    # Check third task
    assert tasks[2]["id"] == 3
    assert tasks[2]["title"] == "Third Task"
    assert tasks[2]["description"] == ""
    assert tasks[2]["completed"] is False


def test_get_all_tasks_after_modifications():
    """Test getting all tasks after various operations."""
    service = TodoService()
    
    # Add tasks
    service.add_task("Task 1")
    service.add_task("Task 2")
    service.add_task("Task 3")
    
    # Mark one as complete
    service.mark_task_complete(2)
    
    # Update one task
    service.update_task(1, "Updated Task 1", "Updated Description")
    
    tasks = service.get_all_tasks()
    
    assert len(tasks) == 3
    
    # Check updated task
    assert tasks[0]["id"] == 1
    assert tasks[0]["title"] == "Updated Task 1"
    assert tasks[0]["description"] == "Updated Description"
    assert tasks[0]["completed"] is False
    
    # Check completed task
    assert tasks[1]["id"] == 2
    assert tasks[1]["title"] == "Task 2"
    assert tasks[1]["description"] == ""
    assert tasks[1]["completed"] is True
    
    # Check unchanged task
    assert tasks[2]["id"] == 3
    assert tasks[2]["title"] == "Task 3"
    assert tasks[2]["description"] == ""
    assert tasks[2]["completed"] is False


def test_get_all_tasks_returns_copies():
    """Test that get_all_tasks returns copies of task data, not references."""
    service = TodoService()
    service.add_task("Test Title", "Test Description")
    
    tasks = service.get_all_tasks()
    original_task = tasks[0]
    
    # Modify the returned task
    original_task["title"] = "Modified Title"
    
    # Get tasks again to verify original wasn't modified
    tasks_again = service.get_all_tasks()
    
    assert tasks_again[0]["title"] == "Test Title"  # Original should be unchanged