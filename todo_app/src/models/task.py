"""Task model and in-memory storage for Todo Application."""
from dataclasses import dataclass, field
from typing import Optional


@dataclass
class Task:
    """Represents a task in the todo list.

    Attributes:
        id: Unique sequential identifier assigned when the task is created
        description: The text content of the task
        completed: Boolean indicating whether the task is complete
    """
    id: int
    description: str
    completed: bool = False


class TaskStorage:
    """In-memory storage for tasks.

    Maintains a list of tasks with auto-incrementing IDs.
    All data is lost when the application exits.
    """

    def __init__(self):
        """Initialize empty storage with ID counter."""
        self._tasks: list[Task] = []
        self._next_id: int = 1

    def add(self, description: str) -> Task:
        """Add a new task with auto-incrementing ID.

        Args:
            description: The task description

        Returns:
            The newly created Task
        """
        task = Task(id=self._next_id, description=description)
        self._tasks.append(task)
        self._next_id += 1
        return task

    def get_all(self) -> list[Task]:
        """Get all tasks.

        Returns:
            List of all tasks
        """
        return list(self._tasks)

    def get_by_id(self, task_id: int) -> Optional[Task]:
        """Get a task by its ID.

        Args:
            task_id: The task ID to look up

        Returns:
            The Task if found, None otherwise
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None

    def update(self, task_id: int, description: str) -> Optional[Task]:
        """Update a task's description.

        Args:
            task_id: The task ID to update
            description: The new description

        Returns:
            The updated Task if found, None otherwise
        """
        task = self.get_by_id(task_id)
        if task:
            task.description = description
        return task

    def delete(self, task_id: int) -> bool:
        """Delete a task by its ID.

        Args:
            task_id: The task ID to delete

        Returns:
            True if deleted, False if not found
        """
        for i, task in enumerate(self._tasks):
            if task.id == task_id:
                self._tasks.pop(i)
                return True
        return False

    def set_completed(self, task_id: int, completed: bool) -> Optional[Task]:
        """Set the completion status of a task.

        Args:
            task_id: The task ID to update
            completed: The new completion status

        Returns:
            The updated Task if found, None otherwise
        """
        task = self.get_by_id(task_id)
        if task:
            task.completed = completed
        return task
