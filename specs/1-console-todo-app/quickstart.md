# Quickstart Guide: Console-based Todo Application (Phase I)

## Running the Application

1. Ensure Python 3.8+ is installed on your system
2. Navigate to the project directory
3. Run the application: `python todo_app.py`
4. The application will start in interactive mode

## Available Commands

- `add "task description"` - Add a new task with the specified description
- `list` - Display all tasks with their ID and status
- `complete <task_id>` - Mark a task as completed (replace <task_id> with the actual number)
- `delete <task_id>` - Remove a task from the list (replace <task_id> with the actual number)
- `help` - Show available commands
- `exit` - Quit the application

## Example Usage

```
> add "Buy groceries"
Task added with ID: 1

> add "Walk the dog"
Task added with ID: 2

> list
1. [pending] Buy groceries
2. [pending] Walk the dog

> complete 1
Task 1 marked as completed

> list
1. [completed] Buy groceries
2. [pending] Walk the dog

> exit
Goodbye!
```

## Error Handling

The application will handle the following error cases gracefully:
- Invalid commands will show an error message
- Attempting to operate on non-existent task IDs will show an error
- Empty or invalid task descriptions will be rejected
- Malformed commands will prompt for correct usage