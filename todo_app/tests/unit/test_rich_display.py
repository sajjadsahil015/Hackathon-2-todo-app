"""Unit tests for Rich display functionality."""
import pytest
from src.display.rich_display import RichDisplay
from src.models.task import Task


class TestRichDisplay:
    """Test cases for RichDisplay class."""

    def setup_method(self):
        """Set up test fixtures before each test method."""
        self.display = RichDisplay()

    def test_display_message_with_style(self, capsys):
        """Test displaying a message with a specific style."""
        self.display.display_message("Test message", style="green")
        captured = capsys.readouterr()
        assert "Test message" in captured.out

    def test_display_success_message(self, capsys):
        """Test displaying a success message."""
        self.display.display_success_message("Success message")
        captured = capsys.readouterr()
        assert "Success message" in captured.out

    def test_display_error_message(self, capsys):
        """Test displaying an error message."""
        self.display.display_error_message("Error message")
        captured = capsys.readouterr()
        assert "Error message" in captured.err

    def test_display_warning_message(self, capsys):
        """Test displaying a warning message."""
        self.display.display_warning_message("Warning message")
        captured = capsys.readouterr()
        assert "Warning message" in captured.out

    def test_display_empty_task_list(self, capsys):
        """Test displaying an empty task list."""
        self.display.display_task_list([])
        captured = capsys.readouterr()
        assert "No tasks found." in captured.out

    def test_display_task_list_with_tasks(self, capsys):
        """Test displaying a list with tasks."""
        tasks = [
            Task(id=1, description="Test task 1", completed=False),
            Task(id=2, description="Test task 2", completed=True)
        ]
        self.display.display_task_list(tasks)
        captured = capsys.readouterr()
        assert "Test task 1" in captured.out
        assert "Test task 2" in captured.out
        assert "1" in captured.out
        assert "2" in captured.out

    def test_display_task_list_with_completed_task(self, capsys):
        """Test that completed tasks are displayed differently."""
        tasks = [
            Task(id=1, description="Completed task", completed=True)
        ]
        self.display.display_task_list(tasks)
        captured = capsys.readouterr()
        assert "[X]" in captured.out

    def test_display_task_list_with_incomplete_task(self, capsys):
        """Test that incomplete tasks are displayed differently."""
        tasks = [
            Task(id=1, description="Incomplete task", completed=False)
        ]
        self.display.display_task_list(tasks)
        captured = capsys.readouterr()
        assert "[ ]" in captured.out