# Feature Specification: Task CRUD Operations

**Feature Branch**: `001-task-crud`
**Created**: 2026-03-13
**Status**: Draft
**Input**: User description: "Create a command-line todo application with task CRUD operations (add, view, update, delete, complete)"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add New Task (Priority: P1)

As a user, I want to add a new task with a title and optional description so that I can track things I need to do.

**Why this priority**: This is the foundational feature - without the ability to add tasks, the application has no value. It's the first action users take when starting to use a todo app.

**Independent Test**: Can be fully tested by launching the app, selecting "Add Task", entering a title and description, and verifying the task appears in the list with correct information.

**Acceptance Scenarios**:

1. **Given** the app is running, **When** user selects "Add Task" and enters a valid title, **Then** the task is created with auto-generated ID and timestamp
2. **Given** the app is running, **When** user enters an empty title, **Then** the system shows "Error: Title cannot be empty." and prompts again
3. **Given** the app is running, **When** user adds a task with description, **Then** the task stores both title and description

---

### User Story 2 - View All Tasks (Priority: P2)

As a user, I want to view all my tasks with their completion status so that I can see what I need to do and what I've accomplished.

**Why this priority**: Viewing tasks is essential for the app to provide value. Users need to see their tasks to know what to work on. This is the primary way users interact with their data.

**Independent Test**: Can be fully tested by adding multiple tasks and verifying they all display with correct IDs, titles, descriptions, and status indicators ([✓] for complete, [ ] for incomplete).

**Acceptance Scenarios**:

1. **Given** there are tasks in the list, **When** user selects "View All Tasks", **Then** all tasks display with ID, title, description, and status
2. **Given** the task list is empty, **When** user selects "View All Tasks", **Then** the system shows "No tasks found. Add one first!"
3. **Given** there are completed and incomplete tasks, **When** viewing all tasks, **Then** completed tasks show [✓] and incomplete show [ ]

---

### User Story 3 - Update Task (Priority: P3)

As a user, I want to update a task's title or description so that I can correct mistakes or add more details as my plans change.

**Why this priority**: Tasks often need updates as plans change or more details become clear. This feature adds flexibility without being required for basic functionality.

**Independent Test**: Can be fully tested by creating a task, updating its title or description, and verifying the changes are reflected when viewing tasks.

**Acceptance Scenarios**:

1. **Given** a task exists, **When** user selects "Update Task", enters the task ID, and provides a new title, **Then** the task title is updated
2. **Given** a task exists, **When** user enters an invalid task ID, **Then** the system shows "Error: Task ID {id} not found."
3. **Given** a task exists, **When** user enters an empty title during update, **Then** the system shows "Error: Title cannot be empty." and keeps the original title

---

### User Story 4 - Delete Task (Priority: P4)

As a user, I want to delete a task I no longer need so that my task list stays clean and relevant.

**Why this priority**: Deleting tasks is important for maintenance but is secondary to creating and viewing them. The confirmation step prevents accidental deletions.

**Independent Test**: Can be fully tested by creating a task, deleting it with confirmation, and verifying it no longer appears in the task list.

**Acceptance Scenarios**:

1. **Given** a task exists, **When** user selects "Delete Task", enters the task ID, and confirms with 'y', **Then** the task is removed from the list
2. **Given** a task exists, **When** user selects "Delete Task", enters the task ID, but declines with 'n', **Then** the task remains in the list
3. **Given** a task exists, **When** user enters an invalid task ID, **Then** the system shows "Error: Task ID {id} not found."

---

### User Story 5 - Toggle Task Completion (Priority: P5)

As a user, I want to mark a task as complete or incomplete so that I can track my progress and manage my workflow.

**Why this priority**: Marking tasks complete is a core satisfaction feature but can be implemented after basic CRUD. The toggle functionality allows users to correct mistakes.

**Independent Test**: Can be fully tested by creating a task, marking it complete (shows [✓]), then marking it incomplete (shows [ ]), and verifying the status changes correctly.

**Acceptance Scenarios**:

1. **Given** an incomplete task exists, **When** user selects "Mark Task Complete / Incomplete" and enters the task ID, **Then** the task status changes to complete and shows [✓]
2. **Given** a complete task exists, **When** user selects "Mark Task Complete / Incomplete" and enters the task ID, **Then** the task status changes to incomplete and shows [ ]
3. **Given** a task exists, **When** user enters an invalid task ID, **Then** the system shows "Error: Task ID {id} not found."

---

### Edge Cases

- What happens when user enters non-numeric input for menu choice? → System shows "Error: Please enter 1-6."
- What happens when user enters non-numeric input for task ID? → System shows "Error: Task ID {id} not found."
- How does system handle very long titles or descriptions? → Accept any length, display as entered
- What happens when user tries to update a non-existent task? → System shows "Error: Task ID {id} not found."
- How does the system handle rapid successive operations? → Process each operation in sequence

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST display a menu with options 1-6 for Add, View, Update, Delete, Mark Complete/Incomplete, and Exit
- **FR-002**: System MUST allow users to add a task with a required title and optional description
- **FR-003**: System MUST validate that task title is not empty and show "Error: Title cannot be empty." if it is
- **FR-004**: System MUST auto-generate a unique, auto-incrementing ID for each new task starting at 1
- **FR-005**: System MUST auto-generate a timestamp string when a task is created
- **FR-006**: System MUST display all tasks with their ID, title, description, and status indicator ([✓] or [ ])
- **FR-007**: System MUST show "No tasks found. Add one first!" when viewing an empty task list
- **FR-008**: System MUST allow users to update a task's title or description by entering the task ID
- **FR-009**: System MUST allow users to delete a task by ID with a confirmation prompt "Are you sure? (y/n):"
- **FR-010**: System MUST allow users to toggle a task's completion status (complete ↔ incomplete) by ID
- **FR-011**: System MUST show "Error: Task ID {id} not found." when user enters an invalid task ID
- **FR-012**: System MUST show "Error: Please enter 1-6." when user enters an invalid menu choice
- **FR-013**: System MUST never crash on invalid user input - always show an error message and return to menu
- **FR-014**: System MUST use only Python standard library (no external pip packages)
- **FR-015**: System MUST store all data in-memory using a Python list (no files, no database)

### Key Entities

- **Task**: A single todo item with an auto-incrementing integer ID, required string title, optional string description (default empty), boolean completed status (default false), and auto-generated datetime string for creation time
- **Task List**: A global in-memory list that holds all Task objects, ordered by creation time

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Users can add a new task with title and description in under 30 seconds
- **SC-002**: Users can view all tasks and identify completed vs incomplete tasks with 100% accuracy
- **SC-003**: System handles all invalid inputs (empty titles, invalid IDs, non-numeric menu choices) without crashing
- **SC-004**: Users can complete all 5 core operations (add, view, update, delete, toggle) through the menu interface
- **SC-005**: New users can understand and navigate the application using only the displayed menu

## Assumptions

- Users have Python 3.13+ installed on their system
- Users run the application from a command-line terminal
- Tasks persist only during the application session (in-memory, lost on exit)
- Single-user application (no authentication or multi-user support)
- Task IDs are never reused even if tasks are deleted
