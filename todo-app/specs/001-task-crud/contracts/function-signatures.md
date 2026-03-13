# Function Contracts: Task CRUD Operations

**Feature**: 001-task-crud  
**Location**: `src/todo.py`

## Entry Point

```python
def main() -> None:
    """
    Run the main application loop.
    
    Displays the menu, gets user choice, and dispatches to appropriate
    handler functions. Continues until user selects Exit (option 6).
    
    Errors: Catches all exceptions and displays error messages without crashing.
    """
    pass
```

## Menu Functions

```python
def display_menu() -> None:
    """
    Display the main menu with options 1-6.
    
    Shows the formatted menu border, application title, and all 6 options:
    1. Add Task
    2. View All Tasks
    3. Update Task
    4. Delete Task
    5. Mark Task Complete / Incomplete
    6. Exit
    """
    pass


def get_menu_choice() -> str:
    """
    Get and validate user menu choice.
    
    Returns:
        str: A valid menu choice ('1' through '6')
        
    Errors:
        Displays "Error: Please enter 1-6." for invalid input and re-prompts.
    """
    pass
```

## CRUD Functions

```python
def add_task(tasks: list, next_id: int) -> tuple[list, int]:
    """
    Add a new task with title and optional description.
    
    Args:
        tasks: The global task list
        next_id: The current auto-increment ID counter
        
    Returns:
        tuple: (updated tasks list, incremented next_id)
        
    Process:
        1. Prompt for title (required)
        2. Validate title is non-empty
        3. Prompt for description (optional)
        4. Create task dict with id, title, description, completed=False, created_at
        5. Append to tasks list
        6. Increment next_id
        
    Errors:
        Displays "Error: Title cannot be empty." if title is empty.
    """
    pass


def view_all_tasks(tasks: list) -> None:
    """
    Display all tasks with ID, title, description, and status.
    
    Args:
        tasks: The global task list
        
    Output:
        Prints each task formatted as: [✓] or [ ] followed by ID, title, description
        
    Errors:
        Displays "No tasks found. Add one first!" if tasks list is empty.
    """
    pass


def update_task(tasks: list) -> None:
    """
    Update a task's title or description by ID.
    
    Args:
        tasks: The global task list
        
    Process:
        1. Prompt for task ID
        2. Validate ID exists in tasks
        3. Prompt for new title
        4. Validate new title is non-empty
        5. Prompt for new description
        6. Update task fields in-place
        
    Errors:
        Displays "Error: Task ID {id} not found." for invalid ID.
        Displays "Error: Title cannot be empty." for empty title.
    """
    pass


def delete_task(tasks: list) -> list:
    """
    Delete a task by ID with confirmation prompt.
    
    Args:
        tasks: The global task list
        
    Returns:
        list: Updated tasks list (task removed if confirmed)
        
    Process:
        1. Prompt for task ID
        2. Validate ID exists in tasks
        3. Prompt for confirmation: "Are you sure? (y/n):"
        4. If 'y', remove task from list
        5. If 'n', return unchanged list
        
    Errors:
        Displays "Error: Task ID {id} not found." for invalid ID.
    """
    pass


def toggle_task_complete(tasks: list) -> None:
    """
    Toggle a task's completed status by ID.
    
    Args:
        tasks: The global task list
        
    Process:
        1. Prompt for task ID
        2. Validate ID exists in tasks
        3. Flip completed boolean: task["completed"] = not task["completed"]
        
    Errors:
        Displays "Error: Task ID {id} not found." for invalid ID.
    """
    pass
```

## Helper Functions

```python
def get_non_empty_string(prompt: str) -> str | None:
    """
    Get a non-empty string from user input.
    
    Args:
        prompt: The input prompt to display
        
    Returns:
        str: The validated non-empty string, or None if user entered empty
        
    Process:
        1. Display prompt and get input
        2. Strip whitespace
        3. Return None if empty, otherwise return stripped string
    """
    pass


def get_valid_task_id(tasks: list) -> int | None:
    """
    Get a valid task ID from user.
    
    Args:
        tasks: The global task list
        
    Returns:
        int: A valid task ID that exists in tasks, or None if invalid
        
    Process:
        1. Prompt for task ID
        2. Parse as integer
        3. Check if ID exists in any task
        4. Return ID if valid, None otherwise
        
    Errors:
        Displays "Error: Task ID {id} not found." for invalid ID.
    """
    pass


def format_task(task: dict) -> str:
    """
    Format a task for display with status indicator.
    
    Args:
        task: A task dictionary
        
    Returns:
        str: Formatted string like "[✓] 1. Buy groceries - Milk, eggs, bread"
             or "[ ] 1. Buy groceries - Milk, eggs, bread" if incomplete
    """
    pass


def get_confirmation(prompt: str) -> bool:
    """
    Get yes/no confirmation from user.
    
    Args:
        prompt: The confirmation prompt to display
        
    Returns:
        bool: True if user entered 'y', False otherwise
        
    Process:
        1. Display prompt (e.g., "Are you sure? (y/n):")
        2. Get input and lowercase
        3. Return True for 'y', False for any other input
    """
    pass
```

## Error Message Constants

```python
# Exact error messages from constitution - do not change
ERROR_EMPTY_TITLE = "Error: Title cannot be empty."
ERROR_INVALID_ID = "Error: Task ID {id} not found."
ERROR_INVALID_MENU = "Error: Please enter 1-6."
ERROR_EMPTY_LIST = "No tasks found. Add one first!"
PROMPT_DELETE_CONFIRM = "Are you sure? (y/n):"
```

## Status Indicators

```python
STATUS_COMPLETE = "✓"  # Shown for completed tasks
STATUS_INCOMPLETE = " "  # Shown for incomplete tasks
```
