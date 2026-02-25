"""
Additional integration tests for CLI functionality in the Todo Console Application.
"""

import io
import sys
from unittest.mock import patch, MagicMock
from src.cli.main import handle_delete_command
from src.services.todo_service import TodoService


def test_handle_delete_command_success():
    """Test handling the 'delete' command successfully."""
    service = TodoService()
    task_id = service.add_task("Test Task")
    
    # Verify the task exists
    assert len(service.tasks) == 1
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_delete_command([str(task_id)], service)
        
        # Verify the correct output was printed
        mock_print.assert_called_once_with(f"Task {task_id} deleted successfully")
    
    # Verify the task was deleted
    assert len(service.tasks) == 0


def test_handle_delete_command_nonexistent():
    """Test handling the 'delete' command with a non-existent task ID."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_delete_command(["1"], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Task with ID 1 does not exist")


def test_handle_delete_command_invalid_id():
    """Test handling the 'delete' command with an invalid task ID."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_delete_command(["invalid"], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Invalid task ID 'invalid'. Please provide a valid task ID.")


def test_handle_delete_command_missing_id():
    """Test handling the 'delete' command with a missing task ID."""
    service = TodoService()

    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_delete_command([], service)

        # Verify the correct error message was printed
        calls = mock_print.call_args_list
        assert any("Error: 'delete' command requires exactly one argument (task ID)" in str(call) for call in calls)
        assert any('Usage: delete id' in str(call) for call in calls)


def test_handle_delete_command_extra_args():
    """Test handling the 'delete' command with extra arguments."""
    service = TodoService()
    task_id = service.add_task("Test Task")

    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_delete_command([str(task_id), "extra"], service)

        # Verify the correct error message was printed
        calls = mock_print.call_args_list
        assert any("Error: 'delete' command requires exactly one argument (task ID)" in str(call) for call in calls)
        assert any('Usage: delete id' in str(call) for call in calls)