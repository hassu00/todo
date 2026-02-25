"""
Additional integration tests for CLI functionality in the Todo Console Application.
"""

import io
import sys
from unittest.mock import patch, MagicMock
from src.cli.main import handle_update_command
from src.services.todo_service import TodoService


def test_handle_update_command_success():
    """Test handling the 'update' command successfully."""
    service = TodoService()
    task_id = service.add_task("Original Title", "Original Description")
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_update_command([str(task_id), "New Title", "New Description"], service)
        
        # Verify the correct output was printed
        mock_print.assert_called_once_with(f"Task {task_id} updated successfully")
    
    # Verify the task was updated
    assert service.tasks[0].title == "New Title"
    assert service.tasks[0].description == "New Description"


def test_handle_update_command_title_only():
    """Test handling the 'update' command with title only."""
    service = TodoService()
    task_id = service.add_task("Original Title", "Original Description")
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_update_command([str(task_id), "New Title"], service)
        
        # Verify the correct output was printed
        mock_print.assert_called_once_with(f"Task {task_id} updated successfully")
    
    # Verify the task was updated
    assert service.tasks[0].title == "New Title"
    assert service.tasks[0].description == "Original Description"  # Should remain unchanged


def test_handle_update_command_nonexistent():
    """Test handling the 'update' command with a non-existent task ID."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_update_command(["1", "New Title", "New Description"], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Task with ID 1 does not exist")


def test_handle_update_command_invalid_id():
    """Test handling the 'update' command with an invalid task ID."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_update_command(["invalid", "New Title", "New Description"], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Invalid task ID 'invalid'. Please provide a valid task ID.")


def test_handle_update_command_missing_args():
    """Test handling the 'update' command with missing arguments."""
    service = TodoService()
    task_id = service.add_task("Original Title")
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_update_command([str(task_id)], service)
        
        # Verify the correct error message was printed
        calls = mock_print.call_args_list
        assert any("Error: 'update' command requires ID, title, and optional description" in str(call) for call in calls)
        assert any('Usage: update id "title" "description"' in str(call) for call in calls)


def test_handle_update_command_empty_title():
    """Test handling the 'update' command with an empty title."""
    service = TodoService()
    task_id = service.add_task("Original Title")
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_update_command([str(task_id), ""], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Task title cannot be empty")


def test_handle_update_command_whitespace_only_title():
    """Test handling the 'update' command with a whitespace-only title."""
    service = TodoService()
    task_id = service.add_task("Original Title")
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_update_command([str(task_id), "   ", "New Description"], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Task title cannot be empty")