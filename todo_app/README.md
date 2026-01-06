# Todo Console Application

A simple console-based Todo application built with Python.

## Features

- Add tasks with auto-generated IDs
- View all tasks with their status
- Update task descriptions
- Mark tasks as complete or incomplete
- Delete tasks

## Requirements

- Python 3.13 or higher

## Installation

```bash
cd todo_app
pip install -e .
```

## Usage

### Add a Task
```bash
python -m todo_app add "Task description here"
```

### View All Tasks
```bash
python -m todo_app list
```

### Update a Task
```bash
python -m todo_app update 1 "Updated task description"
```

### Delete a Task
```bash
python -m todo_app delete 1
```

### Mark Task as Complete
```bash
python -m todo_app complete 1
```

### Mark Task as Incomplete
```bash
python -m todo_app incomplete 1
```

### Help
```bash
python -m todo_app --help
```

## Example Workflow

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
```bash
pytest
```

Run specific test type:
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
│   ├── main.py              # CLI entry point
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py          # Task model and storage
│   ├── services/
│   │   ├── __init__.py
│   │   └── task_service.py  # Business logic
│   ├── cli/
│   │   ├── __init__.py
│   │   └── cli_controller.py
│   └── utils/
│       ├── __init__.py
│       └── validation.py
├── tests/
│   ├── unit/
│   └── integration/
├── pyproject.toml
└── README.md
```

## License

MIT License
