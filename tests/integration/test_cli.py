"""
Integration tests for CLI functionality in the Todo Console Application.
"""

import io
import sys
from unittest.mock import patch, MagicMock
from src.cli.main import parse_command, handle_add_command
from src.services.todo_service import TodoService


def test_parse_command_add_basic():
    """Test parsing the 'add' command with basic arguments."""
    command, args = parse_command('add "Test Title"')
    
    assert command == "add"
    assert args == ["Test Title"]


def test_parse_command_add_with_description():
    """Test parsing the 'add' command with title and description."""
    command, args = parse_command('add "Test Title" "Test Description"')
    
    assert command == "add"
    assert args == ["Test Title", "Test Description"]


def test_parse_command_add_with_spaces():
    """Test parsing the 'add' command with spaces in arguments."""
    command, args = parse_command('add "Test Title with Spaces" "Test Description with Spaces"')
    
    assert command == "add"
    assert args == ["Test Title with Spaces", "Test Description with Spaces"]


def test_handle_add_command_success():
    """Test handling the 'add' command successfully."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_add_command(["Test Title"], service)
        
        # Verify the correct output was printed
        mock_print.assert_called_once_with("Task added with ID: 1")
    
    # Verify the task was added to the service
    assert len(service.tasks) == 1
    assert service.tasks[0].id == 1
    assert service.tasks[0].title == "Test Title"
    assert service.tasks[0].description == ""
    assert service.tasks[0].completed is False


def test_handle_add_command_with_description():
    """Test handling the 'add' command with description."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_add_command(["Test Title", "Test Description"], service)
        
        # Verify the correct output was printed
        mock_print.assert_called_once_with("Task added with ID: 1")
    
    # Verify the task was added to the service
    assert len(service.tasks) == 1
    assert service.tasks[0].id == 1
    assert service.tasks[0].title == "Test Title"
    assert service.tasks[0].description == "Test Description"
    assert service.tasks[0].completed is False


def test_handle_add_command_missing_title():
    """Test handling the 'add' command with missing title."""
    service = TodoService()

    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_add_command([], service)

        # Verify the correct error message was printed
        calls = mock_print.call_args_list
        assert any("Error: 'add' command requires at least a title" in str(call) for call in calls)
        assert any('Usage: add "title" "description"' in str(call) for call in calls)


def test_handle_add_command_empty_title():
    """Test handling the 'add' command with empty title."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_add_command([""], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Task title cannot be empty")


def test_handle_add_command_whitespace_only_title():
    """Test handling the 'add' command with whitespace-only title."""
    service = TodoService()
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        handle_add_command(["   "], service)
        
        # Verify the correct error message was printed
        mock_print.assert_called_once_with("Error: Task title cannot be empty")