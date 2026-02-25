# Data Model: Todo In-Memory Console Application

## Overview
This document defines the data structures and models for the command-line Todo application.

## Task Entity

### Properties
- **id** (int): Unique sequential identifier starting from 1
  - Generated automatically when a new task is created
  - Used for identifying tasks in operations (update, delete, mark complete)
  
- **title** (str): Title or description of the task
  - Required field when creating a task
  - Can be updated via the update operation
  
- **description** (str): Detailed description of the task
  - Optional field, can be empty string if not provided
  - Can be updated via the update operation
  
- **completed** (bool): Status indicator for task completion
  - Default value: False (incomplete)
  - Can be toggled between complete/incomplete via dedicated operations

### Example Representation
```python
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, bread, eggs, fruits",
    "completed": False
}
```

## Todo List Container

### Properties
- **tasks** (list): Collection of Task entities
  - Maintains order of task creation
  - Provides methods for CRUD operations on tasks
  
- **next_id** (int): Counter for generating next unique ID
  - Starts at 1 and increments with each new task
  - Ensures sequential ID assignment

### Operations Supported
- Add new task to the list
- Retrieve all tasks
- Retrieve task by ID
- Update task by ID
- Delete task by ID
- Mark task as complete/incomplete by ID
- Check if task ID exists

## State Transitions

### Task Completion
- Initial state: `completed = False`
- Transition to complete: `completed = True` (via mark complete operation)
- Transition to incomplete: `completed = False` (via mark incomplete operation)

### Valid States
- A task can be either complete (`completed = True`) or incomplete (`completed = False`)
- Task ID remains constant throughout its lifecycle
- Task position in the list remains constant (though this shouldn't affect functionality)