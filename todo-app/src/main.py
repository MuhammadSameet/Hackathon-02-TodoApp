"""
Todo App - Phase I: In-Memory Python Console App

Entry point - runs the application loop.
Per constitution: only runs the app, all logic in todo.py.
"""

import todo


def main() -> None:
    """
    Run the main application loop.

    Displays the menu, gets user choice, and dispatches to appropriate
    handler functions. Continues until user selects Exit (option 6).

    Errors: Catches all exceptions and displays error messages without crashing.
    """
    print("\nWelcome to Todo App - Phase I!")

    while True:
        # Display menu
        todo.display_menu()

        # Get user choice
        choice = todo.get_menu_choice()

        # Dispatch to appropriate handler
        if choice == '1':
            # Add Task
            todo.tasks, todo.next_id = todo.add_task(todo.tasks, todo.next_id)
        elif choice == '2':
            # View All Tasks
            todo.view_all_tasks(todo.tasks)
        elif choice == '3':
            # Update Task
            todo.update_task(todo.tasks)
        elif choice == '4':
            # Delete Task
            todo.delete_task(todo.tasks)
        elif choice == '5':
            # Toggle Complete/Incomplete
            todo.toggle_task_complete(todo.tasks)
        elif choice == '6':
            # Exit
            print("\nGoodbye!")
            break


if __name__ == "__main__":
    main()
