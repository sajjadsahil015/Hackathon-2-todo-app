"""Interactive Todo Console Application with menu-driven interface."""
import sys
from src.main import get_service, get_display
from src.utils.validation import validate_task_id, validate_description, ValidationError


def interactive_menu():
    """Display interactive menu and handle user choices."""
    display = get_display()
    service = get_service()

    while True:
        display.display_message("\n=== Todo Console Application ===", style="bold blue")
        display.display_message("1. Add a task")
        display.display_message("2. View all tasks")
        display.display_message("3. Update a task")
        display.display_message("4. Delete a task")
        display.display_message("5. Mark task as complete")
        display.display_message("6. Mark task as incomplete")
        display.display_message("7. Exit")

        try:
            choice = input("\nEnter your choice (1-7): ").strip()

            if choice == '1':
                add_task_interactive(service, display)
            elif choice == '2':
                view_tasks_interactive(service, display)
            elif choice == '3':
                update_task_interactive(service, display)
            elif choice == '4':
                delete_task_interactive(service, display)
            elif choice == '5':
                mark_complete_interactive(service, display)
            elif choice == '6':
                mark_incomplete_interactive(service, display)
            elif choice == '7':
                display.display_message("Goodbye!", style="bold green")
                break
            else:
                display.display_error_message("Invalid choice. Please enter 1-7.")

        except KeyboardInterrupt:
            display.display_message("\n\nGoodbye!", style="bold green")
            break
        except Exception as e:
            display.display_error_message(f"An error occurred: {str(e)}")


def add_task_interactive(service, display):
    """Interactive task addition."""
    try:
        description = input("Enter task description: ").strip()
        if not description:
            display.display_error_message("Task description cannot be empty.")
            return

        task = service.add_task(description)
        display.display_success_message(f"Task added with ID: {task.id}")
    except Exception as e:
        display.display_error_message(str(e))


def view_tasks_interactive(service, display):
    """Interactive task viewing."""
    tasks = service.get_all_tasks()
    display.display_task_list(tasks)


def update_task_interactive(service, display):
    """Interactive task updating."""
    try:
        task_id_str = input("Enter task ID to update: ").strip()
        task_id = validate_task_id(task_id_str)

        description = input("Enter new description: ").strip()
        description = validate_description(description)

        task = service.update_task(task_id, description)
        if task:
            display.display_success_message(f"Task {task_id} updated successfully.")
        else:
            display.display_error_message(f"Task with ID {task_id} not found.")
    except ValidationError as e:
        display.display_error_message(str(e))
    except Exception as e:
        display.display_error_message(f"Error updating task: {str(e)}")


def delete_task_interactive(service, display):
    """Interactive task deletion."""
    try:
        task_id_str = input("Enter task ID to delete: ").strip()
        task_id = validate_task_id(task_id_str)

        if service.delete_task(task_id):
            display.display_success_message(f"Task {task_id} deleted successfully.")
        else:
            display.display_error_message(f"Task with ID {task_id} not found.")
    except ValidationError as e:
        display.display_error_message(str(e))
    except Exception as e:
        display.display_error_message(f"Error deleting task: {str(e)}")


def mark_complete_interactive(service, display):
    """Interactive marking task as complete."""
    try:
        task_id_str = input("Enter task ID to mark complete: ").strip()
        task_id = validate_task_id(task_id_str)

        task = service.mark_complete(task_id)
        if task:
            display.display_success_message(f"Task {task_id} marked as complete.")
        else:
            display.display_error_message(f"Task with ID {task_id} not found.")
    except ValidationError as e:
        display.display_error_message(str(e))
    except Exception as e:
        display.display_error_message(f"Error marking task complete: {str(e)}")


def mark_incomplete_interactive(service, display):
    """Interactive marking task as incomplete."""
    try:
        task_id_str = input("Enter task ID to mark incomplete: ").strip()
        task_id = validate_task_id(task_id_str)

        task = service.mark_incomplete(task_id)
        if task:
            display.display_success_message(f"Task {task_id} marked as incomplete.")
        else:
            display.display_error_message(f"Task with ID {task_id} not found.")
    except ValidationError as e:
        display.display_error_message(str(e))
    except Exception as e:
        display.display_error_message(f"Error marking task incomplete: {str(e)}")


if __name__ == "__main__":
    interactive_menu()