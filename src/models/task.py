"""
Task entity definition for the Todo Console Application.

This module defines the Task class which represents a single todo item
with properties including description text, completion status, and 
auto-generated unique identifier.
"""

class Task:
    """
    Represents a single todo item with properties including description text, 
    completion status (true/false), and auto-generated unique identifier/index starting from 1.
    """
    
    def __init__(self, task_id, title, description="", completed=False):
        """
        Initialize a new Task instance.

        Args:
            task_id (int): Unique sequential identifier starting from 1
            title (str): Title or description of the task (required)
            description (str, optional): Detailed description of the task. Defaults to "".
            completed (bool, optional): Status indicator for task completion. Defaults to False.
        """
        if not isinstance(task_id, int) or task_id <= 0:
            raise ValueError("Task ID must be a positive integer")
        
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Title must be a non-empty string")
        
        if not isinstance(description, str):
            raise ValueError("Description must be a string")
        
        if not isinstance(completed, bool):
            raise ValueError("Completed status must be a boolean")
        
        self.id = task_id
        self.title = title.strip()
        self.description = description.strip()
        self.completed = completed
    
    def __repr__(self):
        """Return a string representation of the Task."""
        status = "X" if self.completed else " "
        return f"[{status}] {self.id}. {self.title} - {self.description}"
    
    def to_dict(self):
        """Convert the Task instance to a dictionary representation."""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed
        }
    
    def mark_complete(self):
        """Mark the task as complete."""
        self.completed = True
    
    def mark_incomplete(self):
        """Mark the task as incomplete."""
        self.completed = False
    
    def update(self, title=None, description=None):
        """
        Update the task title and/or description.
        
        Args:
            title (str, optional): New title for the task
            description (str, optional): New description for the task
        """
        if title is not None:
            if not isinstance(title, str) or not title.strip():
                raise ValueError("Title must be a non-empty string")
            self.title = title.strip()
        
        if description is not None:
            if not isinstance(description, str):
                raise ValueError("Description must be a string")
            self.description = description.strip()