# Todo Console Application

A simple command-line todo application with in-memory storage, designed for efficient task management through a menu-driven interface.

## Features

- Add new tasks with titles and descriptions
- View all tasks with completion status ([ ] for incomplete, [X] for complete)
- Mark tasks as complete/incomplete
- Update task titles and descriptions
- Delete tasks
- Auto-incrementing task IDs starting from 1
- Menu-driven interface with comprehensive error handling
- In-memory storage (no persistent storage)

## Setup

1. Ensure Python 3.13+ is installed
2. Clone the repository
3. Navigate to the project directory
4. Run the application using: `python -m src.cli.main`

## Usage

The application provides a menu-driven interface. Available commands:

### Adding Tasks
- `add "title" "description"` - Add a new task with title and optional description
  - Example: `add "Buy groceries" "Milk, bread, eggs"`

### Viewing Tasks
- `view` - View all tasks with their completion status
  - Example: `view`

### Updating Tasks
- `update id "title" "description"` - Update a task with the given ID
  - Example: `update 1 "Updated title" "Updated description"`

### Deleting Tasks
- `delete id` - Delete a task with the given ID
  - Example: `delete 1`

### Marking Tasks
- `complete id` - Mark a task with the given ID as complete
  - Example: `complete 1`
- `incomplete id` - Mark a task with the given ID as incomplete
  - Example: `incomplete 1`

### Exiting
- `quit` or `exit` - Exit the application
  - Example: `quit`

### Getting Help
- `help` - Show available commands
  - Example: `help`

## Example Session

```
Welcome to the Todo Console Application!
Type 'help' for available commands or 'quit'/'exit' to exit.

Todo App> add "Buy groceries" "Milk, bread, eggs"
Task added with ID: 1
Todo App> add "Walk the dog"
Task added with ID: 2
Todo App> view
Your Tasks:
1. [ ] Buy groceries - Milk, bread, eggs
2. [ ] Walk the dog

Todo App> complete 1
Task 1 marked as complete
Todo App> view
Your Tasks:
1. [X] Buy groceries - Milk, bread, eggs
2. [ ] Walk the dog

Todo App> quit
Goodbye!
```

## Architecture

This project follows a modular architecture with clear separation of concerns:

- `src/models/` - Data models (Task entity)
- `src/services/` - Business logic (TodoService)
- `src/cli/` - Command-line interface
- `src/utils/` - Utility functions (input validation)
- `tests/` - Unit and integration tests

## Development

The application is built using only Python 3.13+ standard library, with no external dependencies.

### Running Tests

Execute all tests with:
```
python -m pytest tests/
```

### Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Run the full test suite
6. Submit a pull request

## License

This project is licensed under the MIT License.