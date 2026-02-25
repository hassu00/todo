# Todo In-Memory Python Console App — Tasks (Version 1)

## Feature Overview
Build a basic in-memory command-line Todo application with core CRUD operations and status management.

## Implementation Strategy
- Implement MVP with basic functionality first
- Build layered architecture (Models → Services → UI)
- Focus on one user story at a time for incremental delivery
- Validate each user story independently before moving to the next

## Dependencies
- User Story 2 (View tasks) is foundational for other stories to show results
- User Story 5 (Mark complete/incomplete) depends on User Story 1 (Add tasks)

## Parallel Execution Examples
- Models and basic service layer can be developed in parallel
- UI components for different operations can be developed in parallel
- Testing can occur in parallel with implementation

## Phase 1: Setup (Project Initialization)

- [X] T001 Create project structure with src/, models/, services/, ui/ directories
- [X] T002 Create requirements.txt with Python version specification
- [X] T003 Create __init__.py files in all directories for proper module structure

## Phase 2: Foundational (Blocking Prerequisites)

- [X] T004 [P] Create Task model class in src/models/task.py with id, title, description, completed attributes
- [X] T005 [P] Create TaskService class skeleton in src/services/task_service.py with in-memory storage
- [X] T006 Create basic main.py entry point in src/main.py

## Phase 3: User Story 1 - Add Task (Core Feature)

Goal: User can add new tasks with title, description, unique ID, and default incomplete status

Independent Test Criteria:
- User can add a task through the console interface
- Task is stored in memory with unique ID
- Task has default incomplete status
- Required validation for title field

- [X] T007 [US1] Implement Task model validation for required fields in src/models/task.py
- [X] T008 [US1] Implement add_task method in TaskService in src/services/task_service.py
- [X] T009 [US1] Generate unique IDs for new tasks in src/services/task_service.py
- [X] T010 [US1] Create UI function to collect task input in src/ui/console_ui.py
- [X] T011 [US1] Add 'Add Task' option to main menu in src/main.py

## Phase 4: User Story 2 - View All Tasks (Core Feature)

Goal: User can view all tasks with their status in a readable format

Independent Test Criteria:
- User can view all tasks in the system
- Each task shows ID, title, description, and completion status
- Output is formatted in a readable manner

- [X] T012 [P] [US2] Implement get_all_tasks method in TaskService in src/services/task_service.py
- [X] T013 [P] [US2] Create UI function to display tasks in src/ui/console_ui.py
- [X] T014 [US2] Add 'View All Tasks' option to main menu in src/main.py

## Phase 5: User Story 3 - Update Task by ID (Core Feature)

Goal: User can update existing task properties (title, description, status) by ID

Independent Test Criteria:
- User can update a task by specifying its ID
- System validates that task exists before updating
- Partial updates are allowed (not all fields need to be changed)
- Invalid IDs are handled gracefully

- [ ] T015 [P] [US3] Implement update_task method in TaskService in src/services/task_service.py
- [ ] T016 [P] [US3] Create UI function to collect update input in src/ui/console_ui.py
- [ ] T017 [US3] Add 'Update Task' option to main menu in src/main.py

## Phase 6: User Story 4 - Delete Task by ID (Core Feature)

Goal: User can delete tasks by ID with validation and confirmation

Independent Test Criteria:
- User can delete a task by specifying its ID
- System validates that task exists before deletion
- Invalid IDs are handled gracefully
- Destructive operation has appropriate confirmation

- [ ] T018 [P] [US4] Implement delete_task method in TaskService in src/services/task_service.py
- [ ] T019 [P] [US4] Create UI function for delete confirmation in src/ui/console_ui.py
- [ ] T020 [US4] Add 'Delete Task' option to main menu in src/main.py

## Phase 7: User Story 5 - Mark Task Complete/Incomplete (Core Feature)

Goal: User can toggle or set completion status of a task by ID

Independent Test Criteria:
- User can mark a task as complete
- User can mark a task as incomplete
- System validates that task exists before changing status
- Both complete and incomplete transitions are supported

- [ ] T021 [P] [US5] Implement mark_complete method in TaskService in src/services/task_service.py
- [ ] T022 [P] [US5] Create UI function for status change in src/ui/console_ui.py
- [ ] T023 [US5] Add 'Mark Task Complete/Incomplete' option to main menu in src/main.py

## Phase 8: Polish & Cross-Cutting Concerns

- [ ] T024 Implement proper error handling and user feedback throughout the application
- [ ] T025 Add input validation for all user inputs
- [ ] T026 Improve UI formatting and user experience
- [ ] T027 Test all functionality end-to-end
- [ ] T028 Update README.md with usage instructions for all features