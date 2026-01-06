# Todo Console Application

A simple console-based Todo application built with Python, Rich for enhanced console output, and Prompt Toolkit for improved CLI interaction.

## Features

- Add tasks with auto-generated IDs
- View all tasks with their status in Rich-formatted tables
- Update task descriptions
- Mark tasks as complete or incomplete
- Delete tasks
- Enhanced console output with colors and formatting via Rich
- Optional improved CLI interaction via Prompt Toolkit

## Requirements

- Python 3.13 or higher
- UV package manager (recommended)

## Installation

Using UV (recommended):
```bash
cd todo_app
uv sync
uv run python -m todo_app --help
```

Using pip:
```bash
cd todo_app
pip install -e .
```

## Usage

### Add a Task
Using UV:
```bash
uv run python -m todo_app add "Task description here"
```

Using Python directly:
```bash
python -m todo_app add "Task description here"
```

### View All Tasks
Using UV:
```bash
uv run python -m todo_app list
```

Using Python directly:
```bash
python -m todo_app list
```

### Update a Task
Using UV:
```bash
uv run python -m todo_app update 1 "Updated task description"
```

Using Python directly:
```bash
python -m todo_app update 1 "Updated task description"
```

### Delete a Task
Using UV:
```bash
uv run python -m todo_app delete 1
```

Using Python directly:
```bash
python -m todo_app delete 1
```

### Mark Task as Complete
Using UV:
```bash
uv run python -m todo_app complete 1
```

Using Python directly:
```bash
python -m todo_app complete 1
```

### Mark Task as Incomplete
Using UV:
```bash
uv run python -m todo_app incomplete 1
```

Using Python directly:
```bash
python -m todo_app incomplete 1
```

### Help
Using UV:
```bash
uv run python -m todo_app --help
```

Using Python directly:
```bash
python -m todo_app --help
```

## Example Workflow

Using UV:
```bash
# Add some tasks
uv run python -m todo_app add "Buy groceries"
uv run python -m todo_app add "Walk the dog"
uv run python -m todo_app add "Finish report"

# View all tasks
uv run python -m todo_app list

# Mark a task as complete
uv run python -m todo_app complete 1

# Update a task
uv run python -m todo_app update 2 "Walk the cat"

# Delete a task
uv run python -m todo_app delete 3

# View updated list
uv run python -m todo_app list
```

Using Python directly:
```bash
# Add some tasks
python -m todo_app add "Buy groceries"
python -m todo_app add "Walk the dog"
python -m todo_app add "Finish report"

# View all tasks
python -m todo_app list

# Mark a task as complete
python -m todo_app complete 1

# Update a task
python -m todo_app update 2 "Walk the cat"

# Delete a task
python -m todo_app delete 3

# View updated list
python -m todo_app list
```

## Testing

Run all tests:
Using UV:
```bash
uv run pytest
```

Using pytest directly:
```bash
pytest
```

Run specific test type:
Using UV:
```bash
# Unit tests
uv run pytest tests/unit/

# Integration tests
uv run pytest tests/integration/
```

Using pytest directly:
```bash
# Unit tests
pytest tests/unit/

# Integration tests
pytest tests/integration/
```

## Project Structure

```
todo_app/
├── src/
│   ├── __init__.py
│   ├── __main__.py          # Module entry point
│   ├── main.py              # CLI entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task model and in-memory storage
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py  # Business logic for task operations
│   ├── cli/
│   │   ├── __init__.py
│   │   └── cli_controller.py # CLI command parsing and user interaction
│   ├── display/
│   │   ├── __init__.py
│   │   └── rich_display.py  # Rich library display formatting
│   └── utils/
│       ├── __init__.py
│       └── validation.py    # Input validation utilities
├── tests/
│   ├── __init__.py
│   ├── unit/
│   │   ├── __init__.py
│   │   ├── test_task.py
│   │   ├── test_task_service.py
│   │   └── test_rich_display.py # Tests for Rich display
│   ├── integration/
│   │   ├── __init__.py
│   │   └── test_cli_integration.py
│   └── conftest.py
├── pyproject.toml           # Project configuration with UV, Rich, Prompt Toolkit
├── README.md
└── .gitignore
```

## License

MIT License
