# Todo App - Phase I

A simple command-line todo application built using Spec-Driven Development (SDD).

## Prerequisites

- Python 3.13+ installed

## Setup

1. Navigate to project root:
   ```bash
   cd todo-app
   ```

2. Run the application:
   ```bash
   python src/main.py
   ```

## Usage

The app displays a menu with 6 options:

1. **Add Task** - Create a new task with title and optional description
2. **View All Tasks** - See all tasks with their status ([✓] = complete, [ ] = incomplete)
3. **Update Task** - Modify a task's title or description by entering its ID
4. **Delete Task** - Remove a task by ID (requires confirmation)
5. **Mark Task Complete / Incomplete** - Toggle task status by ID
6. **Exit** - Close the application

## Example Session

```text
========================================
         TODO APP — PHASE I
========================================
1. Add Task
2. View All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete / Incomplete
6. Exit
========================================
Enter choice (1-6): 1

--- Add Task ---
Enter task title: Buy groceries
Enter task description (optional): Milk, eggs, bread

Task added successfully! (ID: 1)
```

## Features

- ✅ Add tasks with title and optional description
- ✅ View all tasks with completion status
- ✅ Update task title or description by ID
- ✅ Delete tasks by ID (with confirmation)
- ✅ Toggle task completion status by ID
- ✅ Graceful error handling (never crashes on invalid input)
- ✅ In-memory storage (no external dependencies)

## Error Handling

The app handles invalid input gracefully:

| Situation | Error Message |
|-----------|---------------|
| Empty title | "Error: Title cannot be empty." |
| Invalid task ID | "Error: Task ID {id} not found." |
| Invalid menu choice | "Error: Please enter 1-6." |
| Empty task list | "No tasks found. Add one first!" |
| Delete confirmation | "Are you sure? (y/n):" |

## Notes

- **In-Memory Storage**: Tasks are stored in-memory only (lost when app exits)
- **Auto-Increment IDs**: Task IDs start at 1 and increment automatically
- **No ID Reuse**: Deleted task IDs are never reused
- **ISO Timestamps**: Creation timestamps use ISO 8601 format
- **Single User**: Application supports one user per session

## Project Structure

```text
src/
├── main.py          # Entry point - runs the app loop
└── todo.py          # All logic - CRUD functions, menu, input handling
```

## Development

This project follows Spec-Driven Development (SDD) principles:

- No code without a spec
- All implementation generated from specifications
- Constitution-compliant architecture

See `.specify/memory/constitution.md` for project principles.
