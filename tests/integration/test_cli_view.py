"""
Additional integration tests for CLI functionality in the Todo Console Application.
"""

import io
import sys
from unittest.mock import patch, MagicMock
from src.cli.main import handle_view_command
from src.services.todo_service import TodoService


def test_handle_view_command_empty_list():
    """Test handling the 'view' command when the task list is empty."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_view_command(service)
        
        # Verify the correct output was printed
        mock_print.assert_called_once_with("Your task list is empty.")


def test_handle_view_command_single_task():
    """Test handling the 'view' command with a single task."""
    service = TodoService()
    service.add_task("Test Title", "Test Description")
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_view_command(service)
        
        # Check that the required outputs were called
        calls = mock_print.call_args_list
        # Should print "Your Tasks:" header
        assert any(call.args[0] == "\nYour Tasks:" for call in calls)
        # Should print the task
        assert any("1. [ ] Test Title - Test Description" in call.args[0] for call in calls if len(call.args) > 0)
        # Should print an empty line at the end
        assert any(len(call.args) > 0 and call.args[0] == "" for call in calls)


def test_handle_view_command_multiple_tasks():
    """Test handling the 'view' command with multiple tasks."""
    service = TodoService()
    service.add_task("First Task", "Description 1")
    service.add_task("Second Task")  # No description
    service.mark_task_complete(1)  # Mark first task as complete
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_view_command(service)
        
        # Check that the required outputs were called
        calls = mock_print.call_args_list
        # Should print "Your Tasks:" header
        assert any(call.args[0] == "\nYour Tasks:" for call in calls)
        # Should print the completed task
        assert any("1. [X] First Task - Description 1" in call.args[0] for call in calls if len(call.args) > 0)
        # Should print the incomplete task
        assert any("2. [ ] Second Task" in call.args[0] for call in calls if len(call.args) > 0)
        # Should print an empty line at the end
        assert any(len(call.args) > 0 and call.args[0] == "" for call in calls)


def test_handle_view_command_formatting():
    """Test that the view command formats tasks correctly."""
    service = TodoService()
    service.add_task("Task with [brackets]", "Description with [more brackets]")
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_view_command(service)
        
        # Check that the required outputs were called
        calls = mock_print.call_args_list
        # Should print the task with proper formatting
        task_output_found = False
        for call in calls:
            if len(call.args) > 0 and "Task with [brackets]" in call.args[0]:
                task_output_found = True
                # Verify the format: ID. [status] Title - Description
                assert "1. [ ] Task with [brackets] - Description with [more brackets]" in call.args[0]
                break
        
        assert task_output_found, "Task output was not found in print calls"