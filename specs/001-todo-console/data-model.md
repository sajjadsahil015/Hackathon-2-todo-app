# Data Model: Todo Console Application

## Task Entity

### Attributes
- **id** (int): Unique sequential identifier assigned when the task is created
  - Auto-incrementing starting from 1
  - Required, immutable once assigned
  - Used for all CRUD operations

- **description** (str): The text content of the task that describes what needs to be done
  - Required field
  - Can contain any valid string content
  - Modifiable via update operation

- **completed** (bool): A boolean value indicating whether the task is complete (true) or incomplete (false)
  - Default value: False (incomplete)
  - Modifiable via complete/incomplete toggle operation
  - Required field

### Validation Rules
- **id**: Must be a positive integer
- **description**: Must not be empty or None
- **completed**: Must be a boolean value

### State Transitions
- **Incomplete → Complete**: When user marks task as complete
- **Complete → Incomplete**: When user marks task as incomplete

## In-Memory Storage Model

### Task Repository
- **Implementation**: Python list containing task dictionaries
- **Structure**: List of dictionaries with keys: id, description, completed
- **ID Management**: Sequential integer assignment starting from 1
- **Persistence**: In-memory only, cleared when application exits

### Operations Supported
- **Create**: Add new task to the list with next sequential ID
- **Read**: Retrieve all tasks or specific task by ID
- **Update**: Modify task description by ID
- **Delete**: Remove task by ID
- **Toggle Completion**: Change completion status by ID