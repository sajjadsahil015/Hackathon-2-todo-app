"""Unit tests for Task model and TaskStorage."""
import pytest
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent.parent / "src"))

from models.task import Task, TaskStorage


class TestTask:
    """Tests for Task dataclass."""

    def test_task_creation_with_defaults(self):
        """Task should be created with default completed=False."""
        task = Task(id=1, description="Test task")
        assert task.id == 1
        assert task.description == "Test task"
        assert task.completed is False

    def test_task_creation_with_completed(self):
        """Task should accept completed parameter."""
        task = Task(id=1, description="Test task", completed=True)
        assert task.completed is True

    def test_task_id_is_immutable_type(self):
        """Task ID should be an integer."""
        task = Task(id=1, description="Test")
        assert isinstance(task.id, int)


class TestTaskStorage:
    """Tests for TaskStorage class."""

    def test_storage_initializes_empty(self):
        """Storage should start empty."""
        storage = TaskStorage()
        assert storage.get_all() == []

    def test_add_creates_task_with_auto_id(self):
        """Add should create task with auto-incrementing ID."""
        storage = TaskStorage()
        task1 = storage.add("First task")
        task2 = storage.add("Second task")

        assert task1.id == 1
        assert task2.id == 2
        assert task1.description == "First task"
        assert task2.description == "Second task"

    def test_add_returns_task_with_defaults(self):
        """Added task should have completed=False."""
        storage = TaskStorage()
        task = storage.add("Test task")
        assert task.completed is False

    def test_get_all_returns_all_tasks(self):
        """get_all should return all added tasks."""
        storage = TaskStorage()
        storage.add("Task 1")
        storage.add("Task 2")
        storage.add("Task 3")

        tasks = storage.get_all()
        assert len(tasks) == 3
        assert tasks[0].description == "Task 1"
        assert tasks[1].description == "Task 2"
        assert tasks[2].description == "Task 3"

    def test_get_by_id_returns_correct_task(self):
        """get_by_id should return the task with matching ID."""
        storage = TaskStorage()
        storage.add("Task 1")
        storage.add("Task 2")

        task = storage.get_by_id(2)
        assert task is not None
        assert task.description == "Task 2"

    def test_get_by_id_returns_none_for_missing(self):
        """get_by_id should return None for non-existent ID."""
        storage = TaskStorage()
        storage.add("Task 1")

        assert storage.get_by_id(999) is None

    def test_update_changes_description(self):
        """update should change the task description."""
        storage = TaskStorage()
        storage.add("Original description")

        task = storage.update(1, "Updated description")
        assert task is not None
        assert task.description == "Updated description"

    def test_update_returns_none_for_missing(self):
        """update should return None for non-existent ID."""
        storage = TaskStorage()
        assert storage.update(999, "New description") is None

    def test_delete_removes_task(self):
        """delete should remove the task."""
        storage = TaskStorage()
        storage.add("Task to delete")

        result = storage.delete(1)
        assert result is True
        assert storage.get_by_id(1) is None
        assert storage.get_all() == []

    def test_delete_returns_false_for_missing(self):
        """delete should return False for non-existent ID."""
        storage = TaskStorage()
        assert storage.delete(999) is False

    def test_set_completed_marks_task_complete(self):
        """set_completed should mark task as complete."""
        storage = TaskStorage()
        storage.add("Test task")

        task = storage.set_completed(1, True)
        assert task is not None
        assert task.completed is True

    def test_set_completed_marks_task_incomplete(self):
        """set_completed should mark task as incomplete."""
        storage = TaskStorage()
        task = storage.add("Test task")
        task.completed = True

        updated_task = storage.set_completed(1, False)
        assert updated_task is not None
        assert updated_task.completed is False

    def test_set_completed_returns_none_for_missing(self):
        """set_completed should return None for non-existent ID."""
        storage = TaskStorage()
        assert storage.set_completed(999, True) is None
