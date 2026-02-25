# Todo In-Memory Python Console App — Specification (Version 1)

## Project Overview
Build a basic in-memory command-line Todo application using an agentic development workflow with Spec-Kit Plus. Manual coding is strictly prohibited.

## Scope (Mandatory Features)

### Core Features
1. **Add Task**
   - Accept title, description, unique ID, default incomplete status
   - Store task in memory with unique identifier
   - Validate required fields

2. **View All Tasks**
   - Display all tasks with their status (complete/incomplete)
   - Show title, description, ID, and completion status
   - Format output in a readable manner

3. **Update Task by ID**
   - Modify existing task properties (title, description, status)
   - Validate task exists before updating
   - Allow partial updates

4. **Delete Task by ID**
   - Remove task from memory storage
   - Validate task exists before deletion
   - Handle invalid IDs gracefully

5. **Mark Task Complete/Incomplete**
   - Toggle or set completion status of a task
   - Validate task exists before changing status
   - Support both complete and incomplete transitions

## Constraints
- In-memory storage only (no database, no files)
- Console-based application
- Clean, modular Python structure
- Python 3.13+ with UV
- No external task libraries
- No GUI or web interface

## Technical Requirements
- Use Python 3.13+
- Implement with UV package manager
- Follow clean, modular code structure
- Include proper error handling
- Implement user-friendly console interface

## User Interface Requirements
- Command-line interface with menu options
- Clear prompts and feedback
- Error messages for invalid inputs
- Help/usage information

## Architecture Requirements
- Separate concerns (models, services, UI)
- In-memory data storage implementation
- Task model with ID, title, description, status
- Service layer for business logic
- UI layer for user interaction