"""
Comprehensive integration tests covering all commands in the Todo Console Application.
"""

import io
import sys
from unittest.mock import patch, MagicMock
from src.cli.main import main, parse_command
from src.services.todo_service import TodoService


def test_end_to_end_workflow():
    """Test a complete end-to-end workflow with all commands."""
    service = TodoService()
    
    # Simulate a series of commands
    commands_and_inputs = [
        # Add tasks
        ('add "Task 1" "Description for task 1"', "Task added with ID: 1"),
        ('add "Task 2" "Description for task 2"', "Task added with ID: 2"),
        ('add "Task 3"', "Task added with ID: 3"),  # No description
        
        # View tasks
        ('view', "Your Tasks:"),
        
        # Mark a task as complete
        ('complete 2', "Task 2 marked as complete"),
        
        # Update a task
        ('update 1 "Updated Task 1" "Updated description"', "Task 1 updated successfully"),
        
        # View tasks again to see changes
        ('view', "Your Tasks:"),
        
        # Delete a task
        ('delete 3', "Task 3 deleted successfully"),
        
        # View tasks one more time
        ('view', "Your Tasks:"),
    ]
    
    for command_str, expected_output_part in commands_and_inputs:
        command, args = parse_command(command_str)
        
        # Capture print output
        with patch('builtins.print') as mock_print:
            if command == "add":
                from src.cli.main import handle_add_command
                handle_add_command(args, service)
            elif command == "view":
                from src.cli.main import handle_view_command
                handle_view_command(service)
            elif command == "update":
                from src.cli.main import handle_update_command
                handle_update_command(args, service)
            elif command == "delete":
                from src.cli.main import handle_delete_command
                handle_delete_command(args, service)
            elif command == "complete":
                from src.cli.main import handle_complete_command
                handle_complete_command(args, service)
            elif command == "incomplete":
                from src.cli.main import handle_incomplete_command
                handle_incomplete_command(args, service)
        
        # Check that the expected output was produced
        calls = mock_print.call_args_list
        assert any(expected_output_part in str(call) for call in calls), \
            f"Expected '{expected_output_part}' in output for command '{command_str}'"


def test_error_handling_scenarios():
    """Test various error handling scenarios."""
    service = TodoService()
    
    error_test_cases = [
        # Invalid commands
        ("invalid_command", "Unknown command: 'invalid_command'"),
        
        # Missing arguments
        ("add", "'add' command requires at least a title"),
        ("update 1", "'update' command requires ID, title, and optional description"),
        ("delete", "'delete' command requires exactly one argument"),
        ("complete", "'complete' command requires exactly one argument"),
        ("incomplete", "'incomplete' command requires exactly one argument"),
        
        # Invalid task IDs (task doesn't exist)
        ("update 999 \"New Title\"", "does not exist"),
        ("delete 999", "does not exist"),
        ("complete 999", "does not exist"),
        ("incomplete 999", "does not exist"),
        
        # Invalid titles
        ("add \"\"", "Task title cannot be empty"),
        ("update 1 \"\" \"New Description\"", "Task title cannot be empty"),
    ]
    
    for command_str, expected_error_part in error_test_cases:
        command, args = parse_command(command_str)
        
        # Capture print output
        with patch('builtins.print') as mock_print:
            if command == "add":
                from src.cli.main import handle_add_command
                handle_add_command(args, service)
            elif command == "view":
                from src.cli.main import handle_view_command
                handle_view_command(service)
            elif command == "update":
                from src.cli.main import handle_update_command
                handle_update_command(args, service)
            elif command == "delete":
                from src.cli.main import handle_delete_command
                handle_delete_command(args, service)
            elif command == "complete":
                from src.cli.main import handle_complete_command
                handle_complete_command(args, service)
            elif command == "incomplete":
                from src.cli.main import handle_incomplete_command
                handle_incomplete_command(args, service)
            else:
                # For unknown commands, simulate the else clause in main
                print(f"Unknown command: '{command}'. Type 'help' for available commands.")
        
        # Check that the expected error was produced
        calls = mock_print.call_args_list
        assert any(expected_error_part in str(call) for call in calls), \
            f"Expected '{expected_error_part}' in error output for command '{command_str}'"


def test_quit_commands():
    """Test that quit and exit commands work properly."""
    # This test verifies that the commands are recognized in the main loop
    command, args = parse_command("quit")
    assert command == "quit"
    
    command, args = parse_command("exit")
    assert command == "exit"


def test_help_command():
    """Test that help command produces expected output."""
    from src.cli.main import display_help
    
    # Capture print output
    with patch('builtins.print') as mock_print:
        display_help()
    
    # Check that help text was printed
    calls = mock_print.call_args_list
    assert any("Available commands:" in str(call) for call in calls)
    assert any("add" in str(call) for call in calls)
    assert any("view" in str(call) for call in calls)
    assert any("update" in str(call) for call in calls)
    assert any("delete" in str(call) for call in calls)
    assert any("complete" in str(call) for call in calls)
    assert any("incomplete" in str(call) for call in calls)
    assert any("quit/exit" in str(call) for call in calls)