"""
Input validation utilities for the Todo Console Application.

This module provides functions to validate user inputs for the CLI.
"""


def validate_task_title(title):
    """
    Validates a task title.
    
    Args:
        title (str): The title to validate
        
    Returns:
        bool: True if title is valid, False otherwise
    """
    if not isinstance(title, str):
        return False
    return len(title.strip()) > 0


def validate_task_description(description):
    """
    Validates a task description.
    
    Args:
        description (str): The description to validate
        
    Returns:
        bool: True if description is valid, False otherwise
    """
    if description is None:
        return True  # Description is optional
    return isinstance(description, str)


def validate_task_id(task_id_str, todo_service):
    """
    Validates a task ID string against the current tasks.
    
    Args:
        task_id_str (str): The task ID string to validate
        todo_service (TodoService): The service to check ID existence
        
    Returns:
        tuple: (is_valid, task_id) where is_valid is a boolean and task_id is the integer ID if valid
    """
    try:
        task_id = int(task_id_str)
        if task_id <= 0:
            return False, None
        # Check if the task exists in the service
        if not todo_service.task_exists(task_id):
            return False, None
        return True, task_id
    except ValueError:
        return False, None


def validate_positive_integer(value_str):
    """
    Validates if a string represents a positive integer.
    
    Args:
        value_str (str): The string to validate
        
    Returns:
        tuple: (is_valid, value) where is_valid is a boolean and value is the integer if valid
    """
    try:
        value = int(value_str)
        return value > 0, value
    except ValueError:
        return False, None


def sanitize_input(user_input):
    """
    Sanitizes user input by stripping leading/trailing whitespace.
    
    Args:
        user_input (str): The input to sanitize
        
    Returns:
        str: The sanitized input
    """
    if isinstance(user_input, str):
        return user_input.strip()
    return user_input