"""Task service for business logic operations."""
from typing import Optional
from ..models.task import Task, TaskStorage


class TaskService:
    """Service layer for task operations.

    Provides business logic for task CRUD operations
    and completion status management.
    """

    def __init__(self, storage: Optional[TaskStorage] = None):
        """Initialize the service with storage.

        Args:
            storage: Optional TaskStorage instance. Creates new if not provided.
        """
        self._storage = storage if storage is not None else TaskStorage()

    def add_task(self, description: str) -> Task:
        """Add a new task.

        Args:
            description: The task description

        Returns:
            The newly created Task
        """
        return self._storage.add(description)

    def get_all_tasks(self) -> list[Task]:
        """Get all tasks.

        Returns:
            List of all tasks
        """
        return self._storage.get_all()

    def get_task(self, task_id: int) -> Optional[Task]:
        """Get a specific task by ID.

        Args:
            task_id: The task ID to look up

        Returns:
            The Task if found, None otherwise
        """
        return self._storage.get_by_id(task_id)

    def update_task(self, task_id: int, description: str) -> Optional[Task]:
        """Update a task's description.

        Args:
            task_id: The task ID to update
            description: The new description

        Returns:
            The updated Task if found, None otherwise
        """
        return self._storage.update(task_id, description)

    def delete_task(self, task_id: int) -> bool:
        """Delete a task.

        Args:
            task_id: The task ID to delete

        Returns:
            True if deleted, False if not found
        """
        return self._storage.delete(task_id)

    def mark_complete(self, task_id: int) -> Optional[Task]:
        """Mark a task as complete.

        Args:
            task_id: The task ID to mark complete

        Returns:
            The updated Task if found, None otherwise
        """
        return self._storage.set_completed(task_id, True)

    def mark_incomplete(self, task_id: int) -> Optional[Task]:
        """Mark a task as incomplete.

        Args:
            task_id: The task ID to mark incomplete

        Returns:
            The updated Task if found, None otherwise
        """
        return self._storage.set_completed(task_id, False)
