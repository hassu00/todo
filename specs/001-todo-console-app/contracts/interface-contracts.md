# Interface Contracts: Todo Console Application

## CLI Interface Contract

### Command Format
```
command [arguments...]
```

### Available Commands

#### ADD
- **Command**: `add`
- **Arguments**: `<title> [description]`
- **Description**: Adds a new task with the given title and optional description
- **Success Response**: "Task added with ID: {id}"
- **Error Response**: "Error: {error_message}"

#### VIEW
- **Command**: `view`
- **Arguments**: none
- **Description**: Displays all tasks with their completion status
- **Success Response**: 
  ```
  ID. [status] Title - Description
  ...
  ```
  Where status is `[ ]` for incomplete and `[X]` for complete
- **Error Response**: "Your task list is empty."

#### UPDATE
- **Command**: `update`
- **Arguments**: `<id> <title> [description]`
- **Description**: Updates the task with the given ID
- **Success Response**: "Task {id} updated successfully"
- **Error Response**: "Error: {error_message}"

#### DELETE
- **Command**: `delete`
- **Arguments**: `<id>`
- **Description**: Deletes the task with the given ID
- **Success Response**: "Task {id} deleted successfully"
- **Error Response**: "Error: {error_message}"

#### COMPLETE
- **Command**: `complete`
- **Arguments**: `<id>`
- **Description**: Marks the task with the given ID as complete
- **Success Response**: "Task {id} marked as complete"
- **Error Response**: "Error: {error_message}"

#### INCOMPLETE
- **Command**: `incomplete`
- **Arguments**: `<id>`
- **Description**: Marks the task with the given ID as incomplete
- **Success Response**: "Task {id} marked as incomplete"
- **Error Response**: "Error: {error_message}"

#### QUIT/EXIT
- **Command**: `quit` or `exit`
- **Arguments**: none
- **Description**: Exits the application
- **Success Response**: "Goodbye!"
- **Error Response**: N/A

## Service Layer Contract

### Task Service Interface

#### add_task(title: str, description: str = "") -> int
- **Purpose**: Creates and stores a new task
- **Parameters**: 
  - title: The task title
  - description: The optional task description
- **Returns**: The ID of the newly created task
- **Exceptions**: ValueError if title is empty

#### get_all_tasks() -> List[dict]
- **Purpose**: Returns all stored tasks
- **Returns**: List of task dictionaries with id, title, description, and completed status

#### get_task_by_id(task_id: int) -> dict
- **Purpose**: Returns the task with the specified ID
- **Parameters**: task_id: The ID of the task to retrieve
- **Returns**: Task dictionary with id, title, description, and completed status
- **Exceptions**: ValueError if task ID doesn't exist

#### update_task(task_id: int, title: str, description: str = "") -> bool
- **Purpose**: Updates the specified task
- **Parameters**: 
  - task_id: The ID of the task to update
  - title: The new task title
  - description: The new task description
- **Returns**: True if update was successful, False otherwise
- **Exceptions**: ValueError if task ID doesn't exist

#### delete_task(task_id: int) -> bool
- **Purpose**: Removes the specified task
- **Parameters**: task_id: The ID of the task to delete
- **Returns**: True if deletion was successful, False otherwise
- **Exceptions**: ValueError if task ID doesn't exist

#### mark_task_complete(task_id: int) -> bool
- **Purpose**: Marks the specified task as complete
- **Parameters**: task_id: The ID of the task to mark complete
- **Returns**: True if operation was successful, False otherwise
- **Exceptions**: ValueError if task ID doesn't exist

#### mark_task_incomplete(task_id: int) -> bool
- **Purpose**: Marks the specified task as incomplete
- **Parameters**: task_id: The ID of the task to mark incomplete
- **Returns**: True if operation was successful, False otherwise
- **Exceptions**: ValueError if task ID doesn't exist