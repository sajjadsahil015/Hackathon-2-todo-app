"""
Rich display module for formatted console output.

This module provides Rich-based formatting for the Todo Console Application,
including styled messages, formatted tables, and color-coded output.
"""

from typing import List, Optional
from rich.console import Console
from rich.table import Table
from rich.text import Text
from rich.prompt import Prompt
from ..models.task import Task


class RichDisplay:
    """Class to handle all Rich-formatted display operations."""

    def __init__(self):
        """Initialize the Rich display console."""
        self.console = Console()

    def display_task_list(self, tasks: List[Task]) -> None:
        """Display a formatted table of tasks with Rich formatting."""
        if not tasks:
            self.display_message("No tasks found.", style="bold yellow")
            return

        table = Table(title="Todo List", show_header=True, header_style="bold magenta")
        table.add_column("ID", style="dim", width=5)
        table.add_column("Status", style="bold", width=10)
        table.add_column("Description", min_width=20)

        for task in tasks:
            status = "[green][X][/green]" if task.completed else "[red][ ][/red]"
            description_style = "strike" if task.completed else "none"
            table.add_row(
                str(task.id),
                status,
                Text(task.description, style=description_style)
            )

        self.console.print(table)

    def display_message(self, message: str, style: str = "green") -> None:
        """Display a styled message using Rich."""
        self.console.print(message, style=style)

    def display_success_message(self, message: str) -> None:
        """Display a success message in green."""
        self.display_message(message, style="green")

    def display_error_message(self, message: str) -> None:
        """Display an error message in red to stderr."""
        # Create a new console instance that prints to stderr
        error_console = Console(stderr=True)
        error_console.print(f"[red]{message}[/red]", markup=True)

    def display_warning_message(self, message: str) -> None:
        """Display a warning message in yellow."""
        self.display_message(message, style="yellow")

    def get_input(self, prompt: str, password: bool = False) -> str:
        """Get input from user using Rich prompt."""
        return Prompt.ask(prompt, password=password)