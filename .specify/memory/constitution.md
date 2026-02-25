<!-- 
Sync Impact Report:
- Version change: 1.0.0 → 1.1.0
- Modified principles: Added specific principles for the Todo app project
- Added sections: Development Workflow, Scope, Constraints, Repository Requirements
- Removed sections: None
- Templates requiring updates: All ✅ updated
- Follow-up TODOs: None
-->
# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Agentic Development Workflow
All development follows the strict sequence: Write specification → Generate implementation plan → Break plan into tasks → Implement using Qwen → Iterate only via updated specs. No manual coding outside this process is permitted.

### II. Specification-First (NON-NEGOTIABLE)
Every feature and change must begin with a clear, detailed specification before any implementation work begins. Specifications must include user scenarios, requirements, success criteria, and testable acceptance scenarios.

### III. In-Memory Storage Only
All data storage must be in-memory only with no persistent storage to files, databases, or external systems. This ensures simplicity and avoids complexity of data persistence mechanisms.

### IV. Console-Based Interface
All user interaction must occur through a clean, menu-driven console interface. No GUI or web interfaces are permitted. The application must be usable entirely through command-line interaction.

### V. Minimal Dependencies
Only Python 3.13+ standard library is allowed with no external dependencies. This ensures portability, reduces security vulnerabilities, and maintains simplicity.

### VI. Modular Architecture
Code must follow a clean, modular structure with clear separation of concerns between models, services, and UI layers. Each component should have a single responsibility and be independently testable.

## Development Workflow
1. Write specification
2. Generate implementation plan
3. Break plan into tasks
4. Implement using Qwen
5. Iterate only via updated specs

## Scope (Mandatory Features)
- Add task (title, description, unique ID, default incomplete)
- View all tasks with status
- Update task by ID
- Delete task by ID
- Mark task complete/incomplete

## Constraints
- In-memory storage only (no database, no files)
- Console-based application
- Clean, modular Python structure
- Python 3.13+ with UV
- No external task libraries
- No GUI or web interface

## Repository Requirements
- constitution.txt
- specs-history/ (all spec versions)
- src/ (Python source files)
- README.md (setup and usage instructions)

## Evaluation Criteria
- All features correctly implemented
- Strict adherence to agentic workflow
- Clean and readable code
- Proper project structure
- Fully working console application

## Governance
This constitution supersedes all other development practices. All amendments must be documented with clear rationale and approval. All implementations must verify compliance with constitutional principles. Complexity must be justified with clear benefits.

**Version**: 1.1.0 | **Ratified**: 2025-01-01 | **Last Amended**: 2026-02-07


