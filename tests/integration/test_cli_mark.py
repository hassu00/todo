"""
Additional integration tests for CLI functionality in the Todo Console Application.
"""

import io
import sys
from unittest.mock import patch, MagicMock
from src.cli.main import handle_complete_command, handle_incomplete_command
from src.services.todo_service import TodoService


def test_handle_complete_command_success():
    """Test handling the 'complete' command successfully."""
    service = TodoService()
    task_id = service.add_task("Test Task")
    
    # Initially, the task should be incomplete
    assert service.tasks[0].completed is False
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_complete_command([str(task_id)], service)
        
        # Verify the correct output was printed
        mock_print.assert_called_once_with(f"Task {task_id} marked as complete")
    
    # Verify the task was marked as complete
    assert service.tasks[0].completed is True


def test_handle_complete_command_nonexistent():
    """Test handling the 'complete' command with a non-existent task ID."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_complete_command(["1"], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Task with ID 1 does not exist")


def test_handle_complete_command_invalid_id():
    """Test handling the 'complete' command with an invalid task ID."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_complete_command(["invalid"], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Invalid task ID 'invalid'. Please provide a valid task ID.")


def test_handle_complete_command_missing_id():
    """Test handling the 'complete' command with a missing task ID."""
    service = TodoService()

    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_complete_command([], service)

        # Verify the correct error message was printed
        calls = mock_print.call_args_list
        assert any("Error: 'complete' command requires exactly one argument (task ID)" in str(call) for call in calls)
        assert any('Usage: complete id' in str(call) for call in calls)


def test_handle_complete_command_extra_args():
    """Test handling the 'complete' command with extra arguments."""
    service = TodoService()
    task_id = service.add_task("Test Task")

    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_complete_command([str(task_id), "extra"], service)

        # Verify the correct error message was printed
        calls = mock_print.call_args_list
        assert any("Error: 'complete' command requires exactly one argument (task ID)" in str(call) for call in calls)
        assert any('Usage: complete id' in str(call) for call in calls)


def test_handle_incomplete_command_success():
    """Test handling the 'incomplete' command successfully."""
    service = TodoService()
    task_id = service.add_task("Test Task")
    
    # Mark the task as complete first
    service.mark_task_complete(task_id)
    assert service.tasks[0].completed is True
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_incomplete_command([str(task_id)], service)
        
        # Verify the correct output was printed
        mock_print.assert_called_once_with(f"Task {task_id} marked as incomplete")
    
    # Verify the task was marked as incomplete
    assert service.tasks[0].completed is False


def test_handle_incomplete_command_nonexistent():
    """Test handling the 'incomplete' command with a non-existent task ID."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_incomplete_command(["1"], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Task with ID 1 does not exist")


def test_handle_incomplete_command_invalid_id():
    """Test handling the 'incomplete' command with an invalid task ID."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_incomplete_command(["invalid"], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Invalid task ID 'invalid'. Please provide a valid task ID.")


def test_handle_incomplete_command_missing_id():
    """Test handling the 'incomplete' command with a missing task ID."""
    service = TodoService()

    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_incomplete_command([], service)

        # Verify the correct error message was printed
        calls = mock_print.call_args_list
        assert any("Error: 'incomplete' command requires exactly one argument (task ID)" in str(call) for call in calls)
        assert any('Usage: incomplete id' in str(call) for call in calls)


def test_handle_incomplete_command_extra_args():
    """Test handling the 'incomplete' command with extra arguments."""
    service = TodoService()
    task_id = service.add_task("Test Task")

    # Mark the task as complete first
    service.mark_task_complete(task_id)

    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_incomplete_command([str(task_id), "extra"], service)

        # Verify the correct error message was printed
        calls = mock_print.call_args_list
        assert any("Error: 'incomplete' command requires exactly one argument (task ID)" in str(call) for call in calls)
        assert any('Usage: incomplete id' in str(call) for call in calls)