# Quickstart Guide: Todo Console Application

**Updated**: 2026-01-06 (Added Rich library and uv run commands)

## Prerequisites
- Python 3.13 or higher
- UV package manager (for dependency management)
- Terminal with ANSI color support (for Rich library output)

## Dependencies
- **Rich**: Enhanced console output (colored text, formatted tables)
- **Prompt Toolkit** (optional): Improved CLI interaction
- **pytest**: Testing framework

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. **Install dependencies**
   ```bash
   uv sync
   ```

3. **Run the application**
   ```bash
   uv run python -m todo_app
   ```

## Usage

### Add a Task
```bash
uv run python -m todo_app add "Task description here"
```
**Output**: Green colored message "Task added with ID: {id}"

### View All Tasks
```bash
uv run python -m todo_app list
```
**Output**: Rich formatted table with columns: ID, Status, Description
- Completed tasks shown in dim/strikethrough style
- Incomplete tasks shown in normal style

### Update a Task
```bash
uv run python -m todo_app update 1 "Updated task description"
```
**Output**: Green confirmation "Task {id} updated successfully."

### Delete a Task
```bash
uv run python -m todo_app delete 1
```
**Output**: Green confirmation "Task {id} deleted successfully."

### Mark Task as Complete
```bash
uv run python -m todo_app complete 1
```
**Output**: Green confirmation "Task {id} marked as complete."

### Mark Task as Incomplete
```bash
uv run python -m todo_app incomplete 1
```
**Output**: Green confirmation "Task {id} marked as incomplete."

### Help
```bash
uv run python -m todo_app --help
```

## Example Workflow

```bash
# Add some tasks
uv run python -m todo_app add "Buy groceries"
uv run python -m todo_app add "Walk the dog"
uv run python -m todo_app add "Finish report"

# View all tasks (displays Rich formatted table)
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

## Expected Output Format

### Task List Table
```
+----+--------+------------------------+
| ID | Status | Description            |
+----+--------+------------------------+
|  1 | [X]    | Buy groceries          |
|  2 | [ ]    | Walk the cat           |
+----+--------+------------------------+
```

## Testing

Run all tests:
```bash
uv run pytest
```

Run specific test type:
```bash
# Unit tests
uv run pytest tests/unit/

# Integration tests
uv run pytest tests/integration/
```
