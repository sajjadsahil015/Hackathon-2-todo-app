"""Main entry point for the Todo Console Application."""
import argparse
import sys
from typing import Optional

from .services.task_service import TaskService
from .display.rich_display import RichDisplay
from .utils.validation import validate_task_id, validate_description, ValidationError


# Exit codes as per CLI contract
EXIT_SUCCESS = 0
EXIT_ERROR = 1
EXIT_INVALID_ARGS = 2


# Global service instance and display (in-memory storage)
_service: Optional[TaskService] = None
_display: Optional[RichDisplay] = None


def get_service() -> TaskService:
    """Get or create the global TaskService instance."""
    global _service
    if _service is None:
        _service = TaskService()
    return _service


def get_display() -> RichDisplay:
    """Get or create the global RichDisplay instance."""
    global _display
    if _display is None:
        _display = RichDisplay()
    return _display


def cmd_add(args) -> int:
    """Handle the 'add' command."""
    try:
        description = validate_description(args.description)
        task = get_service().add_task(description)
        get_display().display_success_message(f"Task added with ID: {task.id}")
        return EXIT_SUCCESS
    except ValidationError as e:
        get_display().display_error_message(str(e))
        return EXIT_INVALID_ARGS


def cmd_list(args) -> int:
    """Handle the 'list' command."""
    tasks = get_service().get_all_tasks()
    get_display().display_task_list(tasks)
    return EXIT_SUCCESS


def cmd_update(args) -> int:
    """Handle the 'update' command."""
    try:
        task_id = validate_task_id(args.id)
        description = validate_description(args.description)

        task = get_service().update_task(task_id, description)
        if task:
            get_display().display_success_message(f"Task {task_id} updated successfully.")
            return EXIT_SUCCESS
        else:
            get_display().display_error_message(f"Task with ID {task_id} not found.")
            return EXIT_ERROR
    except ValidationError as e:
        get_display().display_error_message(str(e))
        return EXIT_INVALID_ARGS


def cmd_delete(args) -> int:
    """Handle the 'delete' command."""
    try:
        task_id = validate_task_id(args.id)

        if get_service().delete_task(task_id):
            get_display().display_success_message(f"Task {task_id} deleted successfully.")
            return EXIT_SUCCESS
        else:
            get_display().display_error_message(f"Task with ID {task_id} not found.")
            return EXIT_ERROR
    except ValidationError as e:
        get_display().display_error_message(str(e))
        return EXIT_INVALID_ARGS


def cmd_complete(args) -> int:
    """Handle the 'complete' command."""
    try:
        task_id = validate_task_id(args.id)

        task = get_service().mark_complete(task_id)
        if task:
            get_display().display_success_message(f"Task {task_id} marked as complete.")
            return EXIT_SUCCESS
        else:
            get_display().display_error_message(f"Task with ID {task_id} not found.")
            return EXIT_ERROR
    except ValidationError as e:
        get_display().display_error_message(str(e))
        return EXIT_INVALID_ARGS


def cmd_incomplete(args) -> int:
    """Handle the 'incomplete' command."""
    try:
        task_id = validate_task_id(args.id)

        task = get_service().mark_incomplete(task_id)
        if task:
            get_display().display_success_message(f"Task {task_id} marked as incomplete.")
            return EXIT_SUCCESS
        else:
            get_display().display_error_message(f"Task with ID {task_id} not found.")
            return EXIT_ERROR
    except ValidationError as e:
        get_display().display_error_message(str(e))
        return EXIT_INVALID_ARGS


def create_parser() -> argparse.ArgumentParser:
    """Create and configure the argument parser."""
    parser = argparse.ArgumentParser(
        prog="todo_app",
        description="A simple console-based Todo application"
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("description", help="Task description")
    add_parser.set_defaults(func=cmd_add)

    # List command
    list_parser = subparsers.add_parser("list", help="List all tasks")
    list_parser.set_defaults(func=cmd_list)

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task description")
    update_parser.add_argument("id", help="Task ID")
    update_parser.add_argument("description", help="New task description")
    update_parser.set_defaults(func=cmd_update)

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", help="Task ID")
    delete_parser.set_defaults(func=cmd_delete)

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark a task as complete")
    complete_parser.add_argument("id", help="Task ID")
    complete_parser.set_defaults(func=cmd_complete)

    # Incomplete command
    incomplete_parser = subparsers.add_parser("incomplete", help="Mark a task as incomplete")
    incomplete_parser.add_argument("id", help="Task ID")
    incomplete_parser.set_defaults(func=cmd_incomplete)

    return parser


def main(argv: Optional[list[str]] = None) -> int:
    """Main entry point for the application.

    Args:
        argv: Command line arguments (defaults to sys.argv[1:])

    Returns:
        Exit code
    """
    parser = create_parser()
    args = parser.parse_args(argv)

    if args.command is None:
        parser.print_help()
        return EXIT_SUCCESS

    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
