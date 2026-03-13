"""
Todo App - Phase I: In-Memory Python Console App

All CRUD operations for task management.
Follows constitution principles: functions only, no external dependencies.
"""

from datetime import datetime


# Global state (per constitution data model)
tasks = []  # Global in-memory list of tasks
next_id = 1  # Global auto-increment counter


# Error message constants (from constitution)
ERROR_EMPTY_TITLE = "Error: Title cannot be empty."
ERROR_INVALID_ID = "Error: Task ID {id} not found."
ERROR_INVALID_MENU = "Error: Please enter 1-6."
ERROR_EMPTY_LIST = "No tasks found. Add one first!"
PROMPT_DELETE_CONFIRM = "Are you sure? (y/n):"

# Status indicators
STATUS_COMPLETE = "✓"
STATUS_INCOMPLETE = " "


def get_non_empty_string(prompt: str) -> str | None:
    """
    Get a non-empty string from user input.

    Args:
        prompt: The input prompt to display

    Returns:
        str: The validated non-empty string, or None if user entered empty
    """
    try:
        value = input(prompt).strip()
        if not value:
            return None
        return value
    except Exception:
        return None


def get_valid_task_id(tasks: list) -> int | None:
    """
    Get a valid task ID from user.

    Args:
        tasks: The global task list

    Returns:
        int: A valid task ID that exists in tasks, or None if invalid
    """
    try:
        id_str = input("Enter task ID: ").strip()
        task_id = int(id_str)
        for task in tasks:
            if task["id"] == task_id:
                return task_id
        print(ERROR_INVALID_ID.format(id=task_id))
        return None
    except ValueError:
        print(ERROR_INVALID_ID.format(id=id_str if 'id_str' in locals() else "invalid"))
        return None
    except Exception:
        return None


def format_task(task: dict) -> str:
    """
    Format a task for display with status indicator.

    Args:
        task: A task dictionary

    Returns:
        str: Formatted string with status, ID, title, and description
    """
    status = STATUS_COMPLETE if task["completed"] else STATUS_INCOMPLETE
    desc = f" - {task['description']}" if task["description"] else ""
    return f"[{status}] {task['id']}. {task['title']}{desc}"


def get_confirmation(prompt: str) -> bool:
    """
    Get yes/no confirmation from user.

    Args:
        prompt: The confirmation prompt to display

    Returns:
        bool: True if user entered 'y', False otherwise
    """
    try:
        response = input(prompt).strip().lower()
        return response == 'y'
    except Exception:
        return False


def add_task(tasks: list, next_id: int) -> tuple[list, int]:
    """
    Add a new task with title and optional description.

    Args:
        tasks: The global task list
        next_id: The current auto-increment ID counter

    Returns:
        tuple: (updated tasks list, incremented next_id)
    """
    print("\n--- Add Task ---")

    # Get and validate title
    title = get_non_empty_string("Enter task title: ")
    if title is None:
        print(ERROR_EMPTY_TITLE)
        return tasks, next_id

    # Get optional description
    description = input("Enter task description (optional): ").strip()

    # Create task with all fields
    new_task = {
        "id": next_id,
        "title": title,
        "description": description,
        "completed": False,
        "created_at": datetime.now().isoformat()
    }

    # Add to list and increment ID
    tasks.append(new_task)
    next_id += 1

    print(f"\nTask added successfully! (ID: {new_task['id']})")
    return tasks, next_id


def view_all_tasks(tasks: list) -> None:
    """
    Display all tasks with ID, title, description, and status.

    Args:
        tasks: The global task list
    """
    print("\n--- All Tasks ---")

    if not tasks:
        print(ERROR_EMPTY_LIST)
        return

    for task in tasks:
        print(format_task(task))


def update_task(tasks: list) -> None:
    """
    Update a task's title or description by ID.

    Args:
        tasks: The global task list
    """
    print("\n--- Update Task ---")

    # Get and validate task ID
    task_id = get_valid_task_id(tasks)
    if task_id is None:
        return

    # Find the task
    task_to_update = None
    for task in tasks:
        if task["id"] == task_id:
            task_to_update = task
            break

    if task_to_update is None:
        return

    # Get new title
    new_title = get_non_empty_string("Enter new title (or press Enter to keep current): ")
    if new_title is None:
        # Keep original title
        new_title = task_to_update["title"]

    # Get new description
    new_description = input("Enter new description (or press Enter to keep current): ").strip()
    if not new_description:
        new_description = task_to_update["description"]

    # Update task
    task_to_update["title"] = new_title
    task_to_update["description"] = new_description

    print(f"\nTask {task_id} updated successfully!")


def delete_task(tasks: list) -> list:
    """
    Delete a task by ID with confirmation prompt.

    Args:
        tasks: The global task list

    Returns:
        list: Updated tasks list (task removed if confirmed)
    """
    print("\n--- Delete Task ---")

    # Get and validate task ID
    task_id = get_valid_task_id(tasks)
    if task_id is None:
        return tasks

    # Find the task
    task_index = None
    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            task_index = i
            break

    if task_index is None:
        return tasks

    # Request confirmation
    if not get_confirmation(PROMPT_DELETE_CONFIRM):
        print("\nDelete cancelled.")
        return tasks

    # Remove task
    del tasks[task_index]
    print(f"\nTask {task_id} deleted successfully!")
    return tasks


def toggle_task_complete(tasks: list) -> None:
    """
    Toggle a task's completed status by ID.

    Args:
        tasks: The global task list
    """
    print("\n--- Mark Task Complete / Incomplete ---")

    # Get and validate task ID
    task_id = get_valid_task_id(tasks)
    if task_id is None:
        return

    # Find and toggle the task
    for task in tasks:
        if task["id"] == task_id:
            task["completed"] = not task["completed"]
            status = "complete" if task["completed"] else "incomplete"
            print(f"\nTask {task_id} marked as {status}!")
            return


def display_menu() -> None:
    """
    Display the main menu with options 1-6.

    Shows the formatted menu border, application title, and all 6 options.
    """
    print("\n" + "=" * 40)
    print("         TODO APP — PHASE I")
    print("=" * 40)
    print("1. Add Task")
    print("2. View All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Complete / Incomplete")
    print("6. Exit")
    print("=" * 40)


def get_menu_choice() -> str:
    """
    Get and validate user menu choice.

    Returns:
        str: A valid menu choice ('1' through '6')
    """
    while True:
        try:
            choice = input("Enter choice (1-6): ").strip()
            if choice in ['1', '2', '3', '4', '5', '6']:
                return choice
            print(ERROR_INVALID_MENU)
        except Exception:
            print(ERROR_INVALID_MENU)
