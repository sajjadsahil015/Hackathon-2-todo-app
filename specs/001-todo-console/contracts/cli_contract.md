# CLI Contract: Todo Console Application

**Updated**: 2026-01-06 (Added Rich library styled output requirements)

## Command Structure
```
todo_app [command] [arguments]
```

## Commands

### 1. Add Task
```
todo_app add [description]
```
- **Description**: Required string parameter
- **Success Response**: Green colored message "Task added with ID: {id}"
- **Error Response**: Red colored error message for invalid input

### 2. List Tasks
```
todo_app list
```
- **Description**: No arguments required
- **Success Response**: Rich formatted table with columns:
  - ID (right-aligned)
  - Status (checkbox: [X] for complete, [ ] for incomplete)
  - Description (left-aligned)
  - Completed tasks shown in dim/strikethrough style
  - Incomplete tasks shown in normal style
- **Empty List Response**: Styled message "No tasks found."

### 3. Update Task
```
todo_app update [id] [new_description]
```
- **ID**: Required integer parameter (positive)
- **New Description**: Required string parameter
- **Success Response**: Green colored confirmation "Task {id} updated successfully."
- **Error Response**: Red colored error for invalid ID or description

### 4. Delete Task
```
todo_app delete [id]
```
- **ID**: Required integer parameter (positive)
- **Success Response**: Green colored confirmation "Task {id} deleted successfully."
- **Error Response**: Red colored error for invalid ID

### 5. Complete Task
```
todo_app complete [id]
```
- **ID**: Required integer parameter (positive)
- **Success Response**: Green colored confirmation "Task {id} marked as complete."
- **Error Response**: Red colored error for invalid ID

### 6. Incomplete Task
```
todo_app incomplete [id]
```
- **ID**: Required integer parameter (positive)
- **Success Response**: Green colored confirmation "Task {id} marked as incomplete."
- **Error Response**: Red colored error for invalid ID

## Exit Codes
- `0`: Success
- `1`: General error
- `2`: Invalid arguments

## Output Styling (Rich Library)

### Color Scheme
- **Success messages**: Green (`[green]`)
- **Error messages**: Red (`[red]`)
- **Completed tasks**: Dim or strikethrough style
- **Incomplete tasks**: Normal style
- **Table headers**: Bold

### Table Format
```
+----+--------+------------------------+
| ID | Status | Description            |
+----+--------+------------------------+
|  1 | [X]    | Buy groceries          |
|  2 | [ ]    | Walk the dog           |
+----+--------+------------------------+
```
