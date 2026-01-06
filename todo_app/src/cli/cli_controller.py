"""CLI controller for task display formatting."""
from typing import List
from ..models.task import Task
from ..display.rich_display import RichDisplay


class CLIController:
    """Controller for CLI display operations."""

    def __init__(self):
        """Initialize the CLI controller with Rich display."""
        self.display = RichDisplay()

    def display_task_list(self, tasks: List[Task]) -> None:
        """Display a formatted list of tasks using Rich.

        Args:
            tasks: List of tasks to display
        """
        self.display.display_task_list(tasks)

    def display_success_message(self, message: str) -> None:
        """Display a success message using Rich.

        Args:
            message: The success message
        """
        self.display.display_success_message(message)

    def display_error_message(self, message: str) -> None:
        """Display an error message using Rich.

        Args:
            message: The error message
        """
        self.display.display_error_message(message)

    def display_warning_message(self, message: str) -> None:
        """Display a warning message using Rich.

        Args:
            message: The warning message
        """
        self.display.display_warning_message(message)

    def get_input(self, prompt: str, password: bool = False) -> str:
        """Get input from user using Rich prompt.

        Args:
            prompt: The prompt message
            password: Whether to hide the input

        Returns:
            User input string
        """
        return self.display.get_input(prompt, password)
