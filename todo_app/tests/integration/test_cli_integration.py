"""Integration tests for CLI commands."""
import pytest
import sys
from pathlib import Path
from io import StringIO
from unittest.mock import patch

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from src.main import main, get_service, EXIT_SUCCESS, EXIT_ERROR, EXIT_INVALID_ARGS
import src.main as main_module


@pytest.fixture(autouse=True)
def reset_service():
    """Reset the global service before each test."""
    main_module._service = None
    yield
    main_module._service = None


class TestCLIAdd:
    """Integration tests for CLI add command."""

    def test_add_task_success(self, capsys):
        """add command should create task and print confirmation."""
        exit_code = main(["add", "Buy groceries"])

        assert exit_code == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "Task added with ID: 1" in captured.out

    def test_add_task_empty_description(self, capsys):
        """add command should fail with empty description."""
        exit_code = main(["add", ""])

        assert exit_code == EXIT_INVALID_ARGS
        captured = capsys.readouterr()
        assert "empty" in captured.err.lower()

    def test_add_multiple_tasks(self, capsys):
        """add command should increment IDs."""
        main(["add", "Task 1"])
        main(["add", "Task 2"])
        exit_code = main(["add", "Task 3"])

        assert exit_code == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "Task added with ID: 3" in captured.out


class TestCLIList:
    """Integration tests for CLI list command."""

    def test_list_empty(self, capsys):
        """list command should show message when no tasks."""
        exit_code = main(["list"])

        assert exit_code == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "No tasks found" in captured.out

    def test_list_with_tasks(self, capsys):
        """list command should show all tasks."""
        main(["add", "Buy groceries"])
        main(["add", "Walk the dog"])

        exit_code = main(["list"])

        assert exit_code == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "1" in captured.out
        assert "[ ]" in captured.out
        assert "Buy groceries" in captured.out
        assert "2" in captured.out
        assert "Walk the dog" in captured.out

    def test_list_shows_completion_status(self, capsys):
        """list command should show completion status."""
        main(["add", "Buy groceries"])
        main(["complete", "1"])

        exit_code = main(["list"])

        assert exit_code == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "1" in captured.out
        assert "[X]" in captured.out
        assert "Buy groceries" in captured.out


class TestCLIUpdate:
    """Integration tests for CLI update command."""

    def test_update_task_success(self, capsys):
        """update command should change task description."""
        main(["add", "Buy groceries"])

        exit_code = main(["update", "1", "Buy vegetables"])

        assert exit_code == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "Task 1 updated successfully" in captured.out

        # Verify the change
        main(["list"])
        captured = capsys.readouterr()
        assert "Buy vegetables" in captured.out

    def test_update_task_not_found(self, capsys):
        """update command should fail for non-existent task."""
        exit_code = main(["update", "999", "New description"])

        assert exit_code == EXIT_ERROR
        captured = capsys.readouterr()
        assert "not found" in captured.err.lower()

    def test_update_task_invalid_id(self, capsys):
        """update command should fail for invalid ID."""
        exit_code = main(["update", "abc", "New description"])

        assert exit_code == EXIT_INVALID_ARGS
        captured = capsys.readouterr()


class TestCLIDelete:
    """Integration tests for CLI delete command."""

    def test_delete_task_success(self, capsys):
        """delete command should remove task."""
        main(["add", "Buy groceries"])

        exit_code = main(["delete", "1"])

        assert exit_code == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "Task 1 deleted successfully" in captured.out

        # Verify deletion
        main(["list"])
        captured = capsys.readouterr()
        assert "No tasks found" in captured.out

    def test_delete_task_not_found(self, capsys):
        """delete command should fail for non-existent task."""
        exit_code = main(["delete", "999"])

        assert exit_code == EXIT_ERROR
        captured = capsys.readouterr()
        assert "not found" in captured.err.lower()

    def test_delete_task_invalid_id(self, capsys):
        """delete command should fail for invalid ID."""
        exit_code = main(["delete", "-1"])

        assert exit_code == EXIT_INVALID_ARGS
        captured = capsys.readouterr()


class TestCLIComplete:
    """Integration tests for CLI complete command."""

    def test_complete_task_success(self, capsys):
        """complete command should mark task as complete."""
        main(["add", "Buy groceries"])

        exit_code = main(["complete", "1"])

        assert exit_code == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "Task 1 marked as complete" in captured.out

    def test_complete_task_not_found(self, capsys):
        """complete command should fail for non-existent task."""
        exit_code = main(["complete", "999"])

        assert exit_code == EXIT_ERROR
        captured = capsys.readouterr()
        assert "not found" in captured.err.lower()


class TestCLIIncomplete:
    """Integration tests for CLI incomplete command."""

    def test_incomplete_task_success(self, capsys):
        """incomplete command should mark task as incomplete."""
        main(["add", "Buy groceries"])
        main(["complete", "1"])

        exit_code = main(["incomplete", "1"])

        assert exit_code == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "Task 1 marked as incomplete" in captured.out

    def test_incomplete_task_not_found(self, capsys):
        """incomplete command should fail for non-existent task."""
        exit_code = main(["incomplete", "999"])

        assert exit_code == EXIT_ERROR
        captured = capsys.readouterr()
        assert "not found" in captured.err.lower()


class TestCLIHelp:
    """Integration tests for CLI help."""

    def test_no_command_shows_help(self, capsys):
        """No command should show help."""
        exit_code = main([])

        assert exit_code == EXIT_SUCCESS
        captured = capsys.readouterr()
        assert "usage:" in captured.out.lower() or "todo_app" in captured.out


class TestCLIEndToEnd:
    """End-to-end integration tests."""

    def test_full_workflow(self, capsys):
        """Test complete workflow from spec quickstart."""
        # Add some tasks
        assert main(["add", "Buy groceries"]) == EXIT_SUCCESS
        assert main(["add", "Walk the dog"]) == EXIT_SUCCESS
        assert main(["add", "Finish report"]) == EXIT_SUCCESS

        # View all tasks
        main(["list"])
        captured = capsys.readouterr()
        assert "1" in captured.out
        assert "[ ]" in captured.out
        assert "Buy groceries" in captured.out
        assert "2" in captured.out
        assert "Walk the dog" in captured.out
        assert "3" in captured.out
        assert "Finish report" in captured.out

        # Mark a task as complete
        assert main(["complete", "1"]) == EXIT_SUCCESS

        # Update a task
        assert main(["update", "2", "Walk the cat"]) == EXIT_SUCCESS

        # Delete a task
        assert main(["delete", "3"]) == EXIT_SUCCESS

        # View updated list
        main(["list"])
        captured = capsys.readouterr()
        assert "1" in captured.out
        assert "[X]" in captured.out  # Completed task shows [X]
        assert "Buy groceries" in captured.out
        assert "2" in captured.out
        assert "Walk the cat" in captured.out  # Updated task shows new description
        assert "Finish report" not in captured.out  # Deleted task is gone
