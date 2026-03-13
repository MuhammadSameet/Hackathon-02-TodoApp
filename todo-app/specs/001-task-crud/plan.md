# Implementation Plan: Task CRUD Operations

**Branch**: `001-task-crud` | **Date**: 2026-03-13 | **Spec**: [specs/001-task-crud/spec.md](spec.md)
**Input**: Feature specification for command-line todo application with CRUD operations

## Summary

Build a single-file Python console application for managing todo tasks with create, read, update, delete, and toggle completion operations. The application uses an in-memory list for storage, Python standard library only, and follows a strict menu-driven interface. Technical approach: function-based architecture with global state management, input validation at entry points, and deterministic ID/timestamp generation.

## Technical Context

**Language/Version**: Python 3.13+
**Primary Dependencies**: None (Python stdlib only)
**Storage**: In-memory Python list (runtime only, no persistence)
**Testing**: Manual testing via menu interaction (constitution prohibits external test frameworks)
**Target Platform**: Cross-platform (Windows, macOS, Linux terminals)
**Project Type**: Single console application
**Performance Goals**: Instant response for all operations (<100ms), support 1000+ tasks in memory
**Constraints**: No external pip packages, no classes/OOP, single file for logic (src/todo.py), functions ≤30 lines
**Scale/Scope**: Single user, single session, in-memory storage (data lost on exit)

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Constitution Principle | Compliance | Notes |
|------------------------|------------|-------|
| I. Spec-First Development | ✅ PASS | Spec created at specs/001-task-crud/spec.md before this plan |
| II. Technology Constraints | ✅ PASS | Python 3.13+, UV package manager, in-memory list, stdlib only |
| III. Code Quality | ✅ PASS | All functions will have docstrings, ≤30 lines, meaningful names, graceful error handling |
| IV. Architecture | ✅ PASS | Single file src/todo.py for logic, src/main.py for entry, functions only, one function per feature |
| Data Model (Frozen) | ✅ PASS | Will follow exact structure: task dict with id, title, description, completed, created_at |
| Menu Structure (Frozen) | ✅ PASS | Will implement exact 6-option menu as specified |
| Error Handling Rules | ✅ PASS | Will use exact error messages from constitution |

**GATE RESULT**: ✅ All principles pass. Proceed to Phase 0.

## Project Structure

### Documentation (this feature)

```text
specs/001-task-crud/
├── plan.md              # This file
├── research.md          # Phase 0 output (below)
├── data-model.md        # Phase 1 output (below)
├── quickstart.md        # Phase 1 output (below)
├── contracts/           # Phase 1 output (function signatures)
└── tasks.md             # Phase 2 output (/sp.tasks command)
```

### Source Code (repository root)

```text
src/
├── main.py              # Entry point - runs the app loop
└── todo.py              # All logic - CRUD functions, menu, input handling

tests/
└── (manual testing only - no external test frameworks per constitution)
```

**Structure Decision**: Single project structure with 2 files in src/ directory. This matches constitution Principle IV (Architecture) which mandates "Single file: src/todo.py (all logic)" and "Entry point: src/main.py (only runs the app)". No tests/ directory created as constitution prohibits external test frameworks and manual testing is the validation approach.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

No violations detected. All constitution principles pass. Complexity tracking not required.

---

## Phase 0: Research

### Research Findings

**Decision**: Use Python's `datetime` module from standard library for timestamp generation
- **Rationale**: Constitution mandates stdlib only. `datetime.now().isoformat()` provides ISO-format timestamps without external dependencies.
- **Alternatives considered**: `time.strftime()` - less readable, `time.time()` - returns Unix timestamp (less human-readable)

**Decision**: Use `input()` built-in for all user input capture
- **Rationale**: Python's `input()` is the standard way to capture console input. Works cross-platform.
- **Alternatives considered**: `sys.stdin` - more verbose, no advantage for this use case

**Decision**: Use try/except blocks for input validation at all entry points
- **Rationale**: Constitution mandates "never crash on bad input". Try/except with specific exception handling ensures graceful degradation.
- **Alternatives considered**: Pre-validation with `str.isdigit()` - less robust, doesn't handle all edge cases

**Decision**: Implement global `tasks` list and `next_id` counter at module level in todo.py
- **Rationale**: Constitution mandates in-memory storage with auto-increment IDs. Module-level globals provide simple state management without classes.
- **Alternatives considered**: Pass state as parameters - verbose, violates "one function per feature" simplicity

**Decision**: Use f-strings for all string formatting
- **Rationale**: Python 3.13+ native feature, most readable, no external dependencies.
- **Alternatives considered**: `.format()` - more verbose, `%` formatting - legacy style

**Output**: research.md complete. All NEEDS CLARIFICATION items resolved.

---

## Phase 1: Design & Contracts

### Data Model

**Reference**: Constitution defines frozen data model - must not change.

```python
# Task entity structure (from constitution)
task = {
    "id": int,           # Auto-increment, starts at 1
    "title": str,        # Required, cannot be empty
    "description": str,  # Optional, default = ""
    "completed": bool,   # Default = False
    "created_at": str    # datetime string, auto-generated (ISO format)
}

tasks = []               # Global in-memory list
next_id = 1              # Global auto-increment counter
```

**Validation Rules**:
- `id`: Must be positive integer, unique, auto-generated (never user-provided)
- `title`: Must be non-empty string after stripping whitespace
- `description`: String, can be empty (default "")
- `completed`: Boolean, default False
- `created_at`: ISO format datetime string, auto-generated on creation

**State Transitions**:
- Create: `tasks.append(new_task)` with next_id increment
- Update: Modify title/description in-place by ID lookup
- Delete: Remove task from list by ID (with confirmation)
- Toggle: Flip `completed` boolean value

### Function Contracts

**Location**: `src/todo.py`

```python
# Entry Point
def main() -> None:
    """Run the main application loop."""
    pass

# Menu Functions
def display_menu() -> None:
    """Display the main menu with options 1-6."""
    pass

def get_menu_choice() -> str:
    """Get and validate user menu choice (1-6)."""
    pass

# CRUD Functions
def add_task(tasks: list, next_id: int) -> tuple[list, int]:
    """Add a new task with title and optional description."""
    pass

def view_all_tasks(tasks: list) -> None:
    """Display all tasks with ID, title, description, and status."""
    pass

def update_task(tasks: list) -> None:
    """Update a task's title or description by ID."""
    pass

def delete_task(tasks: list) -> None:
    """Delete a task by ID with confirmation prompt."""
    pass

def toggle_task_complete(tasks: list) -> None:
    """Toggle a task's completed status by ID."""
    pass

# Helper Functions
def get_non_empty_string(prompt: str) -> str | None:
    """Get a non-empty string from user input. Returns None if empty."""
    pass

def get_valid_task_id(tasks: list) -> int | None:
    """Get a valid task ID from user. Returns None if invalid."""
    pass

def format_task(task: dict) -> str:
    """Format a task for display with status indicator."""
    pass

def get_confirmation(prompt: str) -> bool:
    """Get yes/no confirmation from user."""
    pass
```

**Error Handling Contract**:
- All functions catch exceptions and display appropriate error messages
- Invalid input never crashes - always returns to menu
- Error messages match constitution exactly:
  - Empty title: `"Error: Title cannot be empty."`
  - Invalid ID: `"Error: Task ID {id} not found."`
  - Invalid menu: `"Error: Please enter 1-6."`
  - Empty list: `"No tasks found. Add one first!"`
  - Delete confirm: `"Are you sure? (y/n):"`

### Quick Start Guide

**Location**: `quickstart.md`

```markdown
# Quick Start: Todo App Phase I

## Prerequisites

- Python 3.13+ installed
- UV package manager (optional, for project management)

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

## Error Handling

The app handles invalid input gracefully:
- Empty titles show an error and prompt again
- Invalid IDs show "Task ID {id} not found"
- Non-numeric menu choices show "Please enter 1-6"
- The app never crashes on bad input

## Notes

- Tasks are stored in-memory only (lost when app exits)
- Task IDs auto-increment and are never reused
- Timestamps are auto-generated in ISO format
```

---

## Constitution Check (Post-Design)

*Re-evaluation after Phase 1 design completion*

| Principle | Status | Evidence |
|-----------|--------|----------|
| Spec-First | ✅ | Spec created before plan, plan before code |
| Python 3.13+ | ✅ | All code targets Python 3.13+ |
| Stdlib Only | ✅ | Only `datetime` from standard library used |
| In-Memory | ✅ | Global `tasks` list, no persistence |
| Docstrings | ✅ | All functions have docstrings in contracts |
| ≤30 Lines | ✅ | Function design ensures single responsibility |
| Meaningful Names | ✅ | All function/variable names are descriptive |
| No Crash | ✅ | Try/except at all input points |
| Single File | ✅ | All logic in src/todo.py |
| Functions Only | ✅ | No classes, pure function architecture |

**GATE RESULT**: ✅ All principles pass. Design ready for task generation.

---

## Next Steps

**Ready for**: `/sp.tasks` command to generate implementation task list

**Task breakdown will include**:
1. Project structure setup
2. Helper function implementations
3. CRUD function implementations (P1 → P5 priority)
4. Menu system implementation
5. Main entry point
6. Manual testing validation

**Estimated complexity**: Low - single file, 5 user stories, no external dependencies
