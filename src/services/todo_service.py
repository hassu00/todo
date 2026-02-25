"""
Business logic for todo operations in the Todo Console Application.

This module defines the TodoService class which handles all business logic
for todo operations (add, delete, update, etc.) using in-memory storage.
"""

from ..models.task import Task


class TodoService:
    """
    Handles business logic for todo operations (add, delete, update, etc.)
    using in-memory storage only.
    """
    
    def __init__(self):
        """Initialize the TodoService with an empty task list and ID counter."""
        self.tasks = []  # Collection of Task entities
        self.next_id = 1  # Counter for generating next unique ID
    
    def add_task(self, title, description=""):
        """
        Creates and stores a new task.
        
        Args:
            title (str): The task title
            description (str, optional): The optional task description. Defaults to "".
            
        Returns:
            int: The ID of the newly created task
            
        Raises:
            ValueError: If title is empty
        """
        # Create a new task with the next available ID
        # The Task constructor will validate the title
        task = Task(self.next_id, title, description, completed=False)
        self.tasks.append(task)
        
        # Increment the ID counter for the next task
        task_id = self.next_id
        self.next_id += 1
        
        return task_id
    
    def get_all_tasks(self):
        """
        Returns all stored tasks.
        
        Returns:
            List[dict]: List of task dictionaries with id, title, description, and completed status
        """
        return [task.to_dict() for task in self.tasks]
    
    def get_task_by_id(self, task_id):
        """
        Returns the task with the specified ID.
        
        Args:
            task_id (int): The ID of the task to retrieve
            
        Returns:
            dict: Task dictionary with id, title, description, and completed status
            
        Raises:
            ValueError: If task ID doesn't exist
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Invalid task ID: {task_id}")
        
        for task in self.tasks:
            if task.id == task_id:
                return task.to_dict()
        
        raise ValueError(f"Task with ID {task_id} does not exist")
    
    def update_task(self, task_id, title, description=None):
        """
        Updates the specified task.
        
        Args:
            task_id (int): The ID of the task to update
            title (str): The new task title
            description (str, optional): The new task description. If None, the description remains unchanged.
            
        Returns:
            bool: True if update was successful, False otherwise
            
        Raises:
            ValueError: If task ID doesn't exist
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Invalid task ID: {task_id}")
        
        # Validate the title before updating
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title must be a non-empty string")
        
        for task in self.tasks:
            if task.id == task_id:
                # If description is None, keep the current description
                if description is None:
                    task.update(title=title)
                else:
                    task.update(title=title, description=description)
                return True
        
        raise ValueError(f"Task with ID {task_id} does not exist")
    
    def delete_task(self, task_id):
        """
        Removes the specified task.
        
        Args:
            task_id (int): The ID of the task to delete
            
        Returns:
            bool: True if deletion was successful, False otherwise
            
        Raises:
            ValueError: If task ID doesn't exist
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Invalid task ID: {task_id}")
        
        for i, task in enumerate(self.tasks):
            if task.id == task_id:
                del self.tasks[i]
                return True
        
        raise ValueError(f"Task with ID {task_id} does not exist")
    
    def mark_task_complete(self, task_id):
        """
        Marks the specified task as complete.
        
        Args:
            task_id (int): The ID of the task to mark complete
            
        Returns:
            bool: True if operation was successful, False otherwise
            
        Raises:
            ValueError: If task ID doesn't exist
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Invalid task ID: {task_id}")
        
        for task in self.tasks:
            if task.id == task_id:
                task.mark_complete()
                return True
        
        raise ValueError(f"Task with ID {task_id} does not exist")
    
    def mark_task_incomplete(self, task_id):
        """
        Marks the specified task as incomplete.
        
        Args:
            task_id (int): The ID of the task to mark incomplete
            
        Returns:
            bool: True if operation was successful, False otherwise
            
        Raises:
            ValueError: If task ID doesn't exist
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError(f"Invalid task ID: {task_id}")
        
        for task in self.tasks:
            if task.id == task_id:
                task.mark_incomplete()
                return True
        
        raise ValueError(f"Task with ID {task_id} does not exist")
    
    def task_exists(self, task_id):
        """
        Checks if a task with the given ID exists.
        
        Args:
            task_id (int): The ID to check for existence
            
        Returns:
            bool: True if task exists, False otherwise
        """
        try:
            self.get_task_by_id(task_id)
            return True
        except ValueError:
            return False