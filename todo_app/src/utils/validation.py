"""Validation utilities for Todo Application."""


class ValidationError(Exception):
    """Raised when validation fails."""
    pass


def validate_task_id(task_id: str) -> int:
    """Validate and convert a task ID string to integer.

    Args:
        task_id: String representation of task ID

    Returns:
        The validated task ID as integer

    Raises:
        ValidationError: If the ID is not a positive integer
    """
    try:
        id_int = int(task_id)
        if id_int <= 0:
            raise ValidationError(f"Task ID must be a positive integer, got: {task_id}")
        return id_int
    except ValueError:
        raise ValidationError(f"Invalid task ID: {task_id}. Must be a positive integer.")


def validate_description(description: str) -> str:
    """Validate a task description.

    Args:
        description: The task description to validate

    Returns:
        The validated description (stripped)

    Raises:
        ValidationError: If the description is empty
    """
    if description is None:
        raise ValidationError("Task description cannot be None.")

    stripped = description.strip()
    if not stripped:
        raise ValidationError("Task description cannot be empty.")

    return stripped
