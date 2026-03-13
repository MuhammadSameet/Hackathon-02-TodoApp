# Agent Guidelines (CLAUDE.md / AGENTS.md)

This file provides guidance for AI agents (Qwen Code, Claude, etc.) working on this project.

## Project Overview

**Todo App - Phase I**: In-memory Python console application for task management.

## Constitution Rules (MUST FOLLOW)

All agents MUST read and follow `.specify/memory/constitution.md` before writing any code.

### Key Principles

1. **Spec-First Development**
   - No code is written without a spec
   - Every function maps to a User Story in specs/001-task-crud/spec.md
   - If spec is unclear → update spec first, then code

2. **Technology Constraints**
   - Language: Python 3.13+ ONLY
   - Package Manager: UV
   - Storage: In-Memory ONLY (Python list)
   - No external libraries (Python stdlib only)
   - No database, no files, no JSON storage

3. **Code Quality**
   - Every function must have a docstring
   - No function longer than 30 lines
   - Meaningful variable names (no x, y, temp)
   - Handle all invalid user inputs gracefully
   - Never crash on bad input — show error message

4. **Architecture**
   - Single file: src/todo.py (all logic)
   - Entry point: src/main.py (only runs the app)
   - No classes required — functions only
   - One function per feature (add, view, update, delete, complete)

## Data Model (FROZEN - DO NOT CHANGE)

```python
task = {
    "id": int,           # Auto-increment, starts at 1
    "title": str,        # Required, cannot be empty
    "description": str,  # Optional, default = ""
    "completed": bool,   # Default = False
    "created_at": str    # datetime string, auto-generated
}

tasks = []               # Global in-memory list
next_id = 1              # Global auto-increment counter
```

## Menu Structure (FROZEN - DO NOT CHANGE)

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
Enter choice (1-6):
```

## Error Messages (EXACT TEXT - DO NOT CHANGE)

| Situation | Error Message |
|-----------|---------------|
| Empty title | "Error: Title cannot be empty." |
| Invalid ID | "Error: Task ID {id} not found." |
| Invalid menu choice | "Error: Please enter 1-6." |
| Empty task list | "No tasks found. Add one first!" |
| Delete confirmation | "Are you sure? (y/n):" |

## What NOT To Do

- ❌ Do NOT add external pip packages
- ❌ Do NOT use classes, OOP, or frameworks
- ❌ Do NOT add features not in the spec
- ❌ Do NOT use database or file storage
- ❌ Do NOT modify the frozen data model
- ❌ Do NOT change the menu structure
- ❌ Do NOT modify error message text

## File Locations

- **All logic**: src/todo.py
- **Entry point**: src/main.py
- **Specifications**: specs/001-task-crud/
- **Constitution**: .specify/memory/constitution.md

## Testing

Manual testing only - constitution prohibits external test frameworks.

Test scenarios:
1. Add task with title + description
2. View all tasks with [✓] / [ ] status
3. Update task title/description by ID
4. Delete task by ID (with confirmation)
5. Toggle complete/incomplete by ID
6. All error paths (empty title, invalid ID, invalid menu)

## Hierarchy (Conflict Resolution)

If any two files conflict in instructions:
**Constitution > Spec > Plan > Tasks > Code**

The constitution always wins.
