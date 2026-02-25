"""
Console UI for the Todo application

This module provides the user interface for interacting with the task system.
"""

from typing import Optional
from ..services.task_service import TaskService
from ..models.task import Task


class ConsoleUI:
    """
    Console-based user interface for the Todo application.
    """

    def __init__(self, task_service: TaskService):
        """
        Initialize the Console UI with a task service.

        Args:
            task_service (TaskService): Service to handle task operations
        """
        self.task_service = task_service

    def display_menu(self):
        """
        Display the main menu options.
        """
        print("\n=== Todo Application ===")
        print("1. Add Task")
        print("2. View All Tasks")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task Complete/Incomplete")
        print("6. Exit")
        print("=" * 24)

    def get_user_choice(self) -> str:
        """
        Get the user's menu choice.

        Returns:
            str: The user's choice as a string
        """
        try:
            choice = input("Enter your choice (1-6): ").strip()
            return choice
        except (EOFError, KeyboardInterrupt):
            return "6"  # Treat as exit

    def add_task(self):
        """
        Collect task information from user and add the task.
        """
        print("\n--- Add New Task ---")

        title = input("Enter task title: ").strip()
        if not title:
            print("Error: Task title cannot be empty!")
            return

        description = input("Enter task description (optional): ").strip()

        try:
            task = self.task_service.add_task(title, description)
            print(f"✓ Task added successfully with ID: {task.id}")
        except ValueError as e:
            print(f"Error: {e}")

    def view_all_tasks(self):
        """
        Display all tasks in the system.
        """
        print("\n--- All Tasks ---")
        tasks = self.task_service.get_all_tasks()

        if not tasks:
            print("No tasks found.")
            return

        for task in tasks:
            status = "✓ Completed" if task.completed else "○ Pending"
            print(f"\nID: {task.id}")
            print(f"Title: {task.title}")
            print(f"Description: {task.description or '[No description]'}")
            print(f"Status: {status}")
            print("-" * 30)

    def update_task(self):
        """
        Update an existing task based on user input.
        """
        print("\n--- Update Task ---")

        task_id = input("Enter task ID to update: ").strip()
        if not task_id:
            print("Error: Task ID cannot be empty!")
            return

        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID '{task_id}' not found!")
            return

        print(f"Current task: {task.title}")

        # Get new values, keeping existing if not provided
        new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep): ").strip()
        if new_title == "":
            new_title = task.title

        new_description = input(f"Enter new description (current: '{task.description}', press Enter to keep): ").strip()
        if new_description == "":
            new_description = task.description

        print(f"Current status: {'Completed' if task.completed else 'Pending'}")
        status_input = input("Mark as (1) Completed, (0) Pending, or press Enter to keep current: ").strip()

        updates = {"title": new_title, "description": new_description}

        if status_input == "1":
            updates["completed"] = True
        elif status_input == "0":
            updates["completed"] = False
        else:
            updates["completed"] = task.completed

        try:
            updated_task = self.task_service.update_task(task_id, **updates)
            if updated_task:
                print("✓ Task updated successfully!")
            else:
                print("✗ Failed to update task.")
        except ValueError as e:
            print(f"Error: {e}")

    def delete_task(self):
        """
        Delete a task based on user input.
        """
        print("\n--- Delete Task ---")

        task_id = input("Enter task ID to delete: ").strip()
        if not task_id:
            print("Error: Task ID cannot be empty!")
            return

        confirmation = input(f"Are you sure you want to delete task '{task_id}'? (y/N): ").strip().lower()

        if confirmation in ['y', 'yes']:
            success = self.task_service.delete_task(task_id)
            if success:
                print("✓ Task deleted successfully!")
            else:
                print(f"✗ Task with ID '{task_id}' not found!")
        else:
            print("Deletion cancelled.")

    def mark_task_status(self):
        """
        Mark a task as complete or incomplete based on user input.
        """
        print("\n--- Mark Task Status ---")

        task_id = input("Enter task ID to update status: ").strip()
        if not task_id:
            print("Error: Task ID cannot be empty!")
            return

        task = self.task_service.get_task_by_id(task_id)
        if not task:
            print(f"Error: Task with ID '{task_id}' not found!")
            return

        print(f"Current task: {task.title}")
        print(f"Current status: {'Completed' if task.completed else 'Pending'}")

        status_choice = input("Mark as (1) Completed or (0) Pending: ").strip()

        if status_choice == "1":
            new_status = True
            status_text = "completed"
        elif status_choice == "0":
            new_status = False
            status_text = "pending"
        else:
            print("Invalid choice. Please enter 1 for completed or 0 for pending.")
            return

        updated_task = self.task_service.mark_complete(task_id, new_status)
        if updated_task:
            print(f"✓ Task marked as {status_text}!")
        else:
            print("✗ Failed to update task status.")

    def run(self):
        """
        Main loop to run the console UI.
        """
        print("Welcome to the Todo Application!")

        while True:
            self.display_menu()
            choice = self.get_user_choice()

            if choice == "1":
                self.add_task()
            elif choice == "2":
                self.view_all_tasks()
            elif choice == "3":
                self.update_task()
            elif choice == "4":
                self.delete_task()
            elif choice == "5":
                self.mark_task_status()
            elif choice == "6":
                print("Thank you for using the Todo Application. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 6.")

            input("\nPress Enter to continue...")