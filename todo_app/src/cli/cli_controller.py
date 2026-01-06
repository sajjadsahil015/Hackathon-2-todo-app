"""CLI controller for task display formatting."""
from models.task import Task


class CLIController:
    """Controller for CLI display operations."""

    @staticmethod
    def format_task(task: Task) -> str:
        """Format a single task for display.

        Args:
            task: The task to format

        Returns:
            Formatted string representation of the task
        """
        status = "[X]" if task.completed else "[ ]"
        return f"{task.id}. {status} {task.description}"

    @staticmethod
    def format_task_list(tasks: list[Task]) -> str:
        """Format a list of tasks for display.

        Args:
            tasks: List of tasks to format

        Returns:
            Formatted string representation of all tasks
        """
        if not tasks:
            return "No tasks found."

        lines = [CLIController.format_task(task) for task in tasks]
        return "\n".join(lines)

    @staticmethod
    def format_success(message: str) -> str:
        """Format a success message.

        Args:
            message: The success message

        Returns:
            Formatted success message
        """
        return message

    @staticmethod
    def format_error(message: str) -> str:
        """Format an error message.

        Args:
            message: The error message

        Returns:
            Formatted error message
        """
        return f"Error: {message}"
