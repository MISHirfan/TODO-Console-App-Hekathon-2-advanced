# API Contracts: Console-based Todo Application (Phase I)

Since this is a console application without an HTTP API, traditional API contracts don't apply. Instead, we define the command-line interface contracts:

## Command Interface

### Add Task Command
- **Command**: `add "task description"`
- **Input**: String containing the task description in quotes
- **Output**: Success message with assigned task ID or error message
- **Error Conditions**: 
  - Empty description: "Error: Task description cannot be empty"
  - Malformed command: "Error: Invalid command format. Use: add \"description\""

### List Tasks Command
- **Command**: `list`
- **Input**: None
- **Output**: Formatted list of all tasks with their ID, status, and description
- **Error Conditions**: None

### Complete Task Command
- **Command**: `complete <task_id>`
- **Input**: Integer representing the task ID
- **Output**: Success message confirming status change or error message
- **Error Conditions**:
  - Invalid ID: "Error: Task with ID <id> does not exist"
  - Malformed command: "Error: Invalid command format. Use: complete <id>"

### Delete Task Command
- **Command**: `delete <task_id>`
- **Input**: Integer representing the task ID
- **Output**: Success message confirming deletion or error message
- **Error Conditions**:
  - Invalid ID: "Error: Task with ID <id> does not exist"
  - Malformed command: "Error: Invalid command format. Use: delete <id>"

### Help Command
- **Command**: `help`
- **Input**: None
- **Output**: List of all available commands with usage examples
- **Error Conditions**: None

### Exit Command
- **Command**: `exit`
- **Input**: None
- **Output**: Goodbye message and application termination
- **Error Conditions**: None