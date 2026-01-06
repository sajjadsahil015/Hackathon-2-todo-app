"""Unit tests for TaskService."""
import pytest
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from src.services.task_service import TaskService
from src.models.task import TaskStorage


class TestTaskServiceAdd:
    """Tests for TaskService.add_task method."""

    def test_add_task_creates_task(self, task_service):
        """add_task should create a new task."""
        task = task_service.add_task("New task")

        assert task is not None
        assert task.id == 1
        assert task.description == "New task"
        assert task.completed is False

    def test_add_task_increments_id(self, task_service):
        """add_task should auto-increment IDs."""
        task1 = task_service.add_task("Task 1")
        task2 = task_service.add_task("Task 2")

        assert task1.id == 1
        assert task2.id == 2


class TestTaskServiceGetAll:
    """Tests for TaskService.get_all_tasks method."""

    def test_get_all_tasks_empty(self, task_service):
        """get_all_tasks should return empty list when no tasks."""
        tasks = task_service.get_all_tasks()
        assert tasks == []

    def test_get_all_tasks_returns_all(self, sample_tasks):
        """get_all_tasks should return all added tasks."""
        tasks = sample_tasks.get_all_tasks()

        assert len(tasks) == 3
        assert tasks[0].description == "Buy groceries"
        assert tasks[1].description == "Walk the dog"
        assert tasks[2].description == "Finish report"


class TestTaskServiceGet:
    """Tests for TaskService.get_task method."""

    def test_get_task_found(self, sample_tasks):
        """get_task should return task by ID."""
        task = sample_tasks.get_task(2)

        assert task is not None
        assert task.description == "Walk the dog"

    def test_get_task_not_found(self, task_service):
        """get_task should return None for missing ID."""
        task = task_service.get_task(999)
        assert task is None


class TestTaskServiceUpdate:
    """Tests for TaskService.update_task method."""

    def test_update_task_success(self, sample_tasks):
        """update_task should change description."""
        task = sample_tasks.update_task(1, "Buy vegetables")

        assert task is not None
        assert task.description == "Buy vegetables"

    def test_update_task_not_found(self, task_service):
        """update_task should return None for missing ID."""
        result = task_service.update_task(999, "New description")
        assert result is None


class TestTaskServiceDelete:
    """Tests for TaskService.delete_task method."""

    def test_delete_task_success(self, sample_tasks):
        """delete_task should remove task."""
        result = sample_tasks.delete_task(2)

        assert result is True
        assert sample_tasks.get_task(2) is None
        assert len(sample_tasks.get_all_tasks()) == 2

    def test_delete_task_not_found(self, task_service):
        """delete_task should return False for missing ID."""
        result = task_service.delete_task(999)
        assert result is False


class TestTaskServiceMarkComplete:
    """Tests for TaskService.mark_complete method."""

    def test_mark_complete_success(self, sample_tasks):
        """mark_complete should set completed=True."""
        task = sample_tasks.mark_complete(1)

        assert task is not None
        assert task.completed is True

    def test_mark_complete_not_found(self, task_service):
        """mark_complete should return None for missing ID."""
        result = task_service.mark_complete(999)
        assert result is None


class TestTaskServiceMarkIncomplete:
    """Tests for TaskService.mark_incomplete method."""

    def test_mark_incomplete_success(self, sample_tasks):
        """mark_incomplete should set completed=False."""
        # First mark complete
        sample_tasks.mark_complete(1)
        # Then mark incomplete
        task = sample_tasks.mark_incomplete(1)

        assert task is not None
        assert task.completed is False

    def test_mark_incomplete_not_found(self, task_service):
        """mark_incomplete should return None for missing ID."""
        result = task_service.mark_incomplete(999)
        assert result is None
