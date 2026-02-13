# API Contract: Recurring Tasks and Time-Based Reminders

## Overview

This document defines the API contracts for the recurring tasks and time-based reminders functionality. Since this is primarily a CLI application, the "API" refers to the internal interfaces between components.

## Task Model API

### Task Class Interface

#### Constructor
```python
Task(id, title, completed=False, created_at=None, due_date=None, due_time=None, 
     is_recurring=False, repeat_type=None, next_due_date=None, reminder_time=None)
```

**Parameters:**
- `id` (str): Unique identifier for the task
- `title` (str): The task description/title
- `completed` (bool): Whether the task is completed (default: False)
- `created_at` (str): ISO 8601 timestamp of creation (auto-generated if None)
- `due_date` (str): Due date in YYYY-MM-DD format (optional)
- `due_time` (str): Due time in HH:MM format (optional, requires due_date)
- `is_recurring` (bool): Whether the task repeats (default: False)
- `repeat_type` (str): Recurrence pattern: 'daily', 'weekly', 'monthly' (optional)
- `next_due_date` (str): Next due date in YYYY-MM-DD format (optional)
- `reminder_time` (int): Minutes before due time to trigger reminder (optional)

#### Methods

**`_check_if_overdue()`**
- **Purpose**: Check if the task is overdue based on due date/time
- **Returns**: bool - True if task is overdue, False otherwise

**`to_dict()`**
- **Purpose**: Convert task to dictionary for JSON serialization
- **Returns**: dict - Dictionary representation of the task

## Recurrence Service API

### RecurrenceService Class Interface

#### Static Methods

**`calculate_next_due_date(current_due_date, repeat_type)`**
- **Purpose**: Calculate the next due date based on the recurrence pattern
- **Parameters**:
  - `current_due_date` (str): Current due date in YYYY-MM-DD format
  - `repeat_type` (str): 'daily', 'weekly', or 'monthly'
- **Returns**: str - Next due date in YYYY-MM-DD format
- **Raises**: ValueError if invalid repeat_type

**`create_next_occurrence(task)`**
- **Purpose**: Create the next occurrence of a recurring task
- **Parameters**: 
  - `task` (Task): Completed recurring task
- **Returns**: Task - New task instance with updated due date
- **Raises**: ValueError if task is not recurring

## Reminder Service API

### ReminderService Class Interface

#### Constructor
```python
ReminderService(task_service)
```

**Parameters:**
- `task_service` (TaskService): Reference to the task service

#### Methods

**`start_reminder_checker()`**
- **Purpose**: Start a background thread to check for reminders
- **Returns**: Thread - The started checker thread

**`_check_reminders_loop()`**
- **Purpose**: Continuously check for tasks that need reminders (internal loop)

**`_schedule_reminder_for_task(task)`**
- **Purpose**: Schedule a reminder for a specific task if needed
- **Parameters**: 
  - `task` (Task): Task to schedule reminder for

**`_wait_and_trigger_reminder(task, reminder_datetime)`**
- **Purpose**: Wait until the reminder time and trigger the notification
- **Parameters**:
  - `task` (Task): Task to trigger reminder for
  - `reminder_datetime` (datetime): When to trigger the reminder

**`trigger_reminder(task)`**
- **Purpose**: Trigger the reminder notification for a task
- **Parameters**: 
  - `task` (Task): Task to trigger reminder for

**`stop()`**
- **Purpose**: Stop the reminder service

## Task Service API

### TaskService Class Interface

#### Constructor
```python
TaskService(storage_file="tasks.json")
```

**Parameters:**
- `storage_file` (str): Path to the storage file (default: "tasks.json")

#### Methods

**`load_tasks()`**
- **Purpose**: Load tasks from storage file

**`save_tasks()`**
- **Purpose**: Save tasks to storage file

**`create_task(title, due_date=None, due_time=None, is_recurring=False, repeat_type=None, reminder_time=None)`**
- **Purpose**: Create a new task with optional due date, recurrence, and reminder
- **Parameters**:
  - `title` (str): Task title
  - `due_date` (str): Due date in YYYY-MM-DD format (optional)
  - `due_time` (str): Due time in HH:MM format (optional)
  - `is_recurring` (bool): Whether task should recur (optional)
  - `repeat_type` (str): Recurrence pattern (optional)
  - `reminder_time` (int): Reminder time in minutes (optional)
- **Returns**: Task - The created task

**`complete_task(task_id)`**
- **Purpose**: Complete a task, with special handling for recurring tasks
- **Parameters**: 
  - `task_id` (str): ID of task to complete
- **Returns**: Task - The completed task
- **Raises**: ValueError if task not found

**`get_task_by_id(task_id)`**
- **Purpose**: Get a task by its ID
- **Parameters**: 
  - `task_id` (str): ID of the task to retrieve
- **Returns**: Task or None - The task if found, None otherwise

**`get_all_tasks()`**
- **Purpose**: Get all tasks
- **Returns**: List[Task] - List of all tasks

**`get_overdue_tasks()`**
- **Purpose**: Get all overdue tasks
- **Returns**: List[Task] - List of overdue tasks

**`get_upcoming_reminders()`**
- **Purpose**: Get tasks with upcoming reminders
- **Returns**: List[dict] - List of dicts containing task and reminder time

## CLI Interface API

### Command-Line Arguments

#### `add` command
```bash
add <title> [--due-date YYYY-MM-DD] [--due-time HH:MM] [--recurring] [--repeat-type daily|weekly|monthly] [--reminder MINUTES]
```

#### `complete` command
```bash
complete <task_id>
```

#### `list` command
```bash
list
```

#### `overdue` command
```bash
overdue
```

#### `reminders` command
```bash
reminders
```

## Data Schema

### Task Object Schema
```json
{
  "type": "object",
  "properties": {
    "id": {"type": "string"},
    "title": {"type": "string"},
    "completed": {"type": "boolean"},
    "created_at": {"type": "string", "format": "date-time"},
    "due_date": {"type": "string", "format": "date", "pattern": "^\\d{4}-\\d{2}-\\d{2}$"},
    "due_time": {"type": "string", "pattern": "^([01]\\d|2[0-3]):([0-5]\\d)$"},
    "is_overdue": {"type": "boolean"},
    "is_recurring": {"type": "boolean"},
    "repeat_type": {"type": "string", "enum": ["daily", "weekly", "monthly"]},
    "next_due_date": {"type": "string", "format": "date", "pattern": "^\\d{4}-\\d{2}-\\d{2}$"},
    "reminder_time": {"type": "integer", "minimum": 1}
  },
  "required": ["id", "title", "completed", "created_at"],
  "dependencies": {
    "due_time": ["due_date"],
    "is_recurring": ["repeat_type", "next_due_date"]
  }
}
```