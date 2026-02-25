"""
Main entry point for the Todo application.

This module initializes the application and runs the console UI.
"""

from src.services.task_service import TaskService
from src.ui.console_ui import ConsoleUI


def main():
    """
    Main function to initialize and run the Todo application.
    """
    # Initialize the task service
    task_service = TaskService()

    # Initialize the console UI with the task service
    console_ui = ConsoleUI(task_service)

    # Run the application
    console_ui.run()


if __name__ == "__main__":
    main()