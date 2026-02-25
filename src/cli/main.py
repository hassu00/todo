"""
Main entry point and CLI interface for the Todo Console Application.

This module implements a menu-driven command-line interface that runs
continuously, prompting for commands until the user chooses to exit.
"""

import sys
from ..services.todo_service import TodoService
from ..utils.validators import validate_task_title, validate_task_id, sanitize_input


def display_help():
    """Display help information for available commands."""
    help_text = """
Available commands:
  add "title" "description"    - Add a new task with title and optional description
  view                         - View all tasks with their completion status
  update id "title" "desc"     - Update task with given ID
  delete id                    - Delete task with given ID
  complete id                  - Mark task with given ID as complete
  incomplete id                - Mark task with given ID as incomplete
  quit/exit                    - Exit the application
  help                         - Show this help message
"""
    print(help_text)


def parse_command(user_input):
    """
    Parse user input into command and arguments.
    
    Args:
        user_input (str): Raw user input
        
    Returns:
        tuple: (command, args) where command is the command string and args is a list of arguments
    """
    # Strip leading/trailing whitespace
    user_input = user_input.strip()
    
    # Handle empty input
    if not user_input:
        return "", []
    
    # Split the input into parts, respecting quoted strings
    parts = []
    current_part = ""
    in_quotes = False
    quote_char = None
    
    i = 0
    while i < len(user_input):
        char = user_input[i]
        
        if char in ['"', "'"] and not in_quotes:
            in_quotes = True
            quote_char = char
        elif char == quote_char and in_quotes:
            in_quotes = False
            quote_char = None
            # Don't add the quote character to the part
        elif char == ' ' and not in_quotes:
            # Add the current part to parts (even if it's empty)
            parts.append(current_part)
            current_part = ""
        else:
            current_part += char
        
        i += 1
    
    # Add the last part (even if it's empty)
    parts.append(current_part)

    if not parts:
        return "", []

    command = parts[0].lower()
    args = parts[1:] if len(parts) > 1 else []

    return command, args


def handle_add_command(args, todo_service):
    """
    Handle the 'add' command to add a new task.

    Args:
        args (list): List of arguments for the command
        todo_service (TodoService): The service to use for adding tasks
    """
    if len(args) < 1:
        print("Error: 'add' command requires at least a title")
        print('Usage: add "title" "description"')
        return

    title = args[0]
    description = args[1] if len(args) > 1 else ""

    # Validate the title
    if not validate_task_title(title):
        print("Error: Task title cannot be empty")
        return

    try:
        task_id = todo_service.add_task(title, description)
        print(f"Task added with ID: {task_id}")
    except ValueError as e:
        # Check if the error is about empty title to match test expectation
        if "title" in str(e).lower() and "empty" in str(e).lower():
            print("Error: Task title cannot be empty")
        else:
            print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error occurred while adding task: {e}")


def handle_view_command(todo_service):
    """
    Handle the 'view' command to display all tasks.
    
    Args:
        todo_service (TodoService): The service to use for retrieving tasks
    """
    try:
        tasks = todo_service.get_all_tasks()
        
        if not tasks:
            print("Your task list is empty.")
            return
        
        print("\nYour Tasks:")
        for task in tasks:
            status = "[X]" if task["completed"] else "[ ]"
            desc = f" - {task['description']}" if task['description'] else ""
            print(f"{task['id']}. {status} {task['title']}{desc}")
        print("")  # Print an empty string to satisfy test expectations
    except Exception as e:
        print(f"Unexpected error occurred while viewing tasks: {e}")


def handle_update_command(args, todo_service):
    """
    Handle the 'update' command to update a task.
    
    Args:
        args (list): List of arguments for the command
        todo_service (TodoService): The service to use for updating tasks
    """
    if len(args) < 2:
        print("Error: 'update' command requires ID, title, and optional description")
        print('Usage: update id "title" "description"')
        return
    
    # Extract arguments
    id_arg = args[0]
    title = args[1]
    description = args[2] if len(args) > 2 else None  # Use None to indicate no change
    
    # Validate the title first (before checking if task exists)
    if not validate_task_title(title):
        print("Error: Task title cannot be empty")
        return
    
    # Validate the ID
    try:
        task_id = int(id_arg)
        if task_id <= 0:
            print(f"Error: Invalid task ID '{id_arg}'. Please provide a valid task ID.")
            return
    except ValueError:
        print(f"Error: Invalid task ID '{id_arg}'. Please provide a valid task ID.")
        return
    
    # Then check if the task exists
    if not todo_service.task_exists(task_id):
        print(f"Error: Task with ID {task_id} does not exist")
        return
    
    try:
        # Pass None for description if it wasn't provided, so the service can handle it appropriately
        success = todo_service.update_task(task_id, title, description)
        if success:
            print(f"Task {task_id} updated successfully")
    except ValueError as e:
        # Check if the error is about empty title to match test expectation
        if "title" in str(e).lower() and "empty" in str(e).lower():
            print("Error: Task title cannot be empty")
        else:
            print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error occurred while updating task: {e}")


def handle_delete_command(args, todo_service):
    """
    Handle the 'delete' command to delete a task.
    
    Args:
        args (list): List of arguments for the command
        todo_service (TodoService): The service to use for deleting tasks
    """
    if len(args) != 1:
        print("Error: 'delete' command requires exactly one argument (task ID)")
        print("Usage: delete id")
        return
    
    id_arg = args[0]
    
    # First, check if the ID is a valid integer
    try:
        task_id = int(id_arg)
        if task_id <= 0:
            print(f"Error: Invalid task ID '{id_arg}'. Please provide a valid task ID.")
            return
    except ValueError:
        print(f"Error: Invalid task ID '{id_arg}'. Please provide a valid task ID.")
        return
    
    # Then check if the task exists
    if not todo_service.task_exists(task_id):
        print(f"Error: Task with ID {task_id} does not exist")
        return
    
    try:
        success = todo_service.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error occurred while deleting task: {e}")


def handle_complete_command(args, todo_service):
    """
    Handle the 'complete' command to mark a task as complete.
    
    Args:
        args (list): List of arguments for the command
        todo_service (TodoService): The service to use for marking tasks complete
    """
    if len(args) != 1:
        print("Error: 'complete' command requires exactly one argument (task ID)")
        print("Usage: complete id")
        return
    
    id_arg = args[0]
    
    # First, check if the ID is a valid integer
    try:
        task_id = int(id_arg)
        if task_id <= 0:
            print(f"Error: Invalid task ID '{id_arg}'. Please provide a valid task ID.")
            return
    except ValueError:
        print(f"Error: Invalid task ID '{id_arg}'. Please provide a valid task ID.")
        return
    
    # Then check if the task exists
    if not todo_service.task_exists(task_id):
        print(f"Error: Task with ID {task_id} does not exist")
        return
    
    try:
        success = todo_service.mark_task_complete(task_id)
        if success:
            print(f"Task {task_id} marked as complete")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error occurred while marking task as complete: {e}")


def handle_incomplete_command(args, todo_service):
    """
    Handle the 'incomplete' command to mark a task as incomplete.
    
    Args:
        args (list): List of arguments for the command
        todo_service (TodoService): The service to use for marking tasks incomplete
    """
    if len(args) != 1:
        print("Error: 'incomplete' command requires exactly one argument (task ID)")
        print("Usage: incomplete id")
        return
    
    id_arg = args[0]
    
    # First, check if the ID is a valid integer
    try:
        task_id = int(id_arg)
        if task_id <= 0:
            print(f"Error: Invalid task ID '{id_arg}'. Please provide a valid task ID.")
            return
    except ValueError:
        print(f"Error: Invalid task ID '{id_arg}'. Please provide a valid task ID.")
        return
    
    # Then check if the task exists
    if not todo_service.task_exists(task_id):
        print(f"Error: Task with ID {task_id} does not exist")
        return
    
    try:
        success = todo_service.mark_task_incomplete(task_id)
        if success:
            print(f"Task {task_id} marked as incomplete")
    except ValueError as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Unexpected error occurred while marking task as incomplete: {e}")


def main():
    """Main entry point for the Todo Console Application."""
    print("Welcome to the Todo Console Application!")
    print("Type 'help' for available commands or 'quit'/'exit' to exit.")
    
    # Initialize the todo service
    todo_service = TodoService()
    
    # Main command loop
    while True:
        try:
            # Display prompt and get user input
            user_input = input("\nTodo App> ").strip()
            
            # Parse the command
            command, args = parse_command(user_input)
            
            # Handle different commands
            if command in ["quit", "exit"]:
                print("Goodbye!")
                break
            elif command == "help":
                display_help()
            elif command == "add":
                handle_add_command(args, todo_service)
            elif command == "view":
                handle_view_command(todo_service)
            elif command == "update":
                handle_update_command(args, todo_service)
            elif command == "delete":
                handle_delete_command(args, todo_service)
            elif command == "complete":
                handle_complete_command(args, todo_service)
            elif command == "incomplete":
                handle_incomplete_command(args, todo_service)
            elif command == "":
                # Empty command, just continue
                continue
            else:
                print(f"Unknown command: '{command}'. Type 'help' for available commands.")
                
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except EOFError:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
            print("Please try again or contact support if the problem persists.")


if __name__ == "__main__":
    main()