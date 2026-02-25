# Quickstart Guide: Todo In-Memory Console Application

## Prerequisites
- Python 3.13 or higher
- UV package manager (optional, for dependency management)

## Setup Instructions

### 1. Clone the Repository
```bash
git clone <repository-url>
cd todo-console-app
```

### 2. Install Dependencies (if any)
Since this application uses only Python standard library, no additional dependencies are required:
```bash
# No installation needed as we're using only standard library
# If using UV for project management:
uv sync  # If pyproject.toml exists
```

### 3. Run the Application
```bash
cd src/cli
python main.py
```

Or from the project root:
```bash
python -m src.cli.main
```

## Usage Instructions

Once the application starts, you'll see a menu with the following options:

### Available Commands
- `add` - Add a new task
  - Usage: `add "Task title" "Optional description"`
  - Example: `add "Buy groceries" "Milk, bread, eggs"`

- `view` - View all tasks with their status
  - Usage: `view`
  - Shows all tasks with [ ] for incomplete and [X] for complete

- `update` - Update an existing task
  - Usage: `update <id> "New title" "Optional new description"`
  - Example: `update 1 "Updated title" "Updated description"`

- `delete` - Delete a task by ID
  - Usage: `delete <id>`
  - Example: `delete 1`

- `complete` - Mark a task as complete
  - Usage: `complete <id>`
  - Example: `complete 1`

- `incomplete` - Mark a task as incomplete
  - Usage: `incomplete <id>`
  - Example: `incomplete 1`

- `quit` or `exit` - Exit the application
  - Usage: `quit` or `exit`

### Example Session
```
Todo App> add "Buy groceries" "Milk, bread, eggs"
Task added with ID: 1
Todo App> add "Walk the dog"
Task added with ID: 2
Todo App> view
1. [ ] Buy groceries - Milk, bread, eggs
2. [ ] Walk the dog
Todo App> complete 1
Task 1 marked as complete
Todo App> view
1. [X] Buy groceries - Milk, bread, eggs
2. [ ] Walk the dog
Todo App> quit
Goodbye!
```

## Troubleshooting

### Common Issues
- **Command not recognized**: Ensure you're typing the command correctly. Available commands are: add, view, update, delete, complete, incomplete, quit, exit.
- **Invalid ID**: Make sure the task ID exists. Use `view` to see all tasks and their IDs.
- **Wrong number of arguments**: Some commands require specific number of arguments. Check the usage examples above.

## Development Setup

For developers wanting to contribute:

1. Fork and clone the repository
2. Make changes to the appropriate modules:
   - Models: `src/models/task.py`
   - Services: `src/services/todo_service.py`
   - CLI: `src/cli/main.py`
3. Run tests:
   ```bash
   python -m pytest tests/
   ```
4. Submit a pull request with your changes