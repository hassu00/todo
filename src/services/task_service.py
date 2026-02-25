"""
Task Service for the Todo application

This module handles all business logic related to tasks.
"""

import uuid
from typing import List, Optional
from ..models.task import Task


class TaskService:
    """
    Service class to manage tasks with in-memory storage.
    """

    def __init__(self):
        """
        Initialize the TaskService with an empty storage.
        """
        self._tasks = {}

    def add_task(self, title: str, description: str = "") -> Task:
        """
        Add a new task to the in-memory storage.

        Args:
            title (str): Title of the task
            description (str): Description of the task (optional)

        Returns:
            Task: The created Task object
        """
        task_id = str(uuid.uuid4())
        task = Task(task_id, title, description, completed=False)
        self._tasks[task_id] = task
        return task

    def get_all_tasks(self) -> List[Task]:
        """
        Retrieve all tasks from storage.

        Returns:
            List[Task]: List of all tasks
        """
        return list(self._tasks.values())

    def get_task_by_id(self, task_id: str) -> Optional[Task]:
        """
        Retrieve a specific task by its ID.

        Args:
            task_id (str): ID of the task to retrieve

        Returns:
            Optional[Task]: The task if found, None otherwise
        """
        return self._tasks.get(task_id)

    def update_task(self, task_id: str, **updates) -> Optional[Task]:
        """
        Update an existing task with the provided fields.

        Args:
            task_id (str): ID of the task to update
            **updates: Fields to update (title, description, completed)

        Returns:
            Optional[Task]: Updated task if found, None otherwise
        """
        task = self.get_task_by_id(task_id)
        if not task:
            return None

        # Update allowed fields
        if 'title' in updates:
            task.title = task._validate_title(updates['title'])
        if 'description' in updates:
            task.description = updates.get('description', '')
        if 'completed' in updates:
            task.completed = updates['completed']

        return task

    def delete_task(self, task_id: str) -> bool:
        """
        Delete a task by its ID.

        Args:
            task_id (str): ID of the task to delete

        Returns:
            bool: True if task was deleted, False if not found
        """
        if task_id in self._tasks:
            del self._tasks[task_id]
            return True
        return False

    def mark_complete(self, task_id: str, completed: bool = True) -> Optional[Task]:
        """
        Mark a task as complete or incomplete.

        Args:
            task_id (str): ID of the task to update
            completed (bool): Whether the task should be marked as complete (default: True)

        Returns:
            Optional[Task]: Updated task if found, None otherwise
        """
        return self.update_task(task_id, completed=completed)