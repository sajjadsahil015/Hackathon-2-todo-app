"""Pytest configuration and fixtures for Todo Application tests."""
import pytest
import sys
from pathlib import Path

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


@pytest.fixture
def fresh_storage():
    """Provide a fresh TaskStorage instance for each test."""
    from src.models.task import TaskStorage
    storage = TaskStorage()
    return storage


@pytest.fixture
def task_service(fresh_storage):
    """Provide a TaskService instance with fresh storage."""
    from src.services.task_service import TaskService
    return TaskService(storage=fresh_storage)


@pytest.fixture
def sample_tasks(task_service):
    """Provide a task service with some sample tasks."""
    task_service.add_task("Buy groceries")
    task_service.add_task("Walk the dog")
    task_service.add_task("Finish report")
    return task_service
