# Data Model: Task CRUD Operations

**Feature**: 001-task-crud  
**Source**: Constitution (frozen - do not change)

## Entity: Task

A single todo item representing something the user needs to accomplish.

### Fields

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | int | Yes | Auto-generated | Unique identifier, starts at 1, auto-increments |
| `title` | str | Yes | - | Task title, cannot be empty |
| `description` | str | No | `""` | Optional task description |
| `completed` | bool | Yes | `False` | Completion status |
| `created_at` | str | Yes | Auto-generated | ISO format datetime string |

### Validation Rules

1. **id**: Must be a positive integer (≥1), unique across all tasks, never user-provided
2. **title**: Must be a non-empty string after stripping whitespace
3. **description**: Can be any string including empty
4. **completed**: Boolean, toggles between True/False
5. **created_at**: ISO format (`YYYY-MM-DDTHH:MM:SS.ffffff`), generated at creation time

### Example Instance

```python
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Milk, eggs, bread",
    "completed": False,
    "created_at": "2026-03-13T10:30:00.123456"
}
```

## Global State

### tasks

**Type**: `list[dict]`  
**Scope**: Module-level global in `src/todo.py`  
**Purpose**: Holds all Task dictionaries in memory  
**Ordering**: Tasks are stored in creation order (by ID)

```python
tasks = []  # Empty list at application start
```

### next_id

**Type**: `int`  
**Scope**: Module-level global in `src/todo.py`  
**Purpose**: Auto-increment counter for generating unique task IDs  
**Initial Value**: 1

```python
next_id = 1  # Increments after each task creation
```

## State Transitions

### Create Task

```
Input: title (str), description (str)
Process:
  1. Validate title is non-empty
  2. Create task dict with all fields
  3. Append to tasks list
  4. Increment next_id
Output: New task added to tasks list
```

### Read Tasks

```
Input: None (view all) or task_id (view specific)
Process:
  1. Lookup task by ID (if specific)
  2. Format for display with status indicator
Output: Formatted task display
```

### Update Task

```
Input: task_id (int), new_title (str), new_description (str)
Process:
  1. Validate task_id exists
  2. Validate new_title is non-empty
  3. Update task fields in-place
Output: Task modified in tasks list
```

### Delete Task

```
Input: task_id (int), confirmation (bool)
Process:
  1. Validate task_id exists
  2. Request user confirmation
  3. If confirmed, remove from list
Output: Task removed from tasks list (if confirmed)
```

### Toggle Completion

```
Input: task_id (int)
Process:
  1. Validate task_id exists
  2. Flip completed boolean: task["completed"] = not task["completed"]
Output: Task completion status toggled
```

## Relationships

- **Task → Task List**: Many-to-one (multiple tasks exist in single list)
- **Task → ID Counter**: One-to-one (each task consumes one ID value)

## Constraints

1. **No Persistence**: All data lost when application exits
2. **Single Session**: No multi-user or multi-session support
3. **ID Immutability**: IDs never reused, even after deletion
4. **In-Memory Only**: No files, database, or external storage
