# Data Model: Recurring Tasks and Time-Based Reminders

## Task Entity

The existing Task entity will be extended with the following properties:

### Properties

- **id**: `string` - Unique identifier for the task
- **title**: `string` - The task description/title
- **completed**: `boolean` - Whether the task is completed
- **created_at**: `string` - ISO 8601 timestamp of creation
- **due_date**: `string` - Due date in YYYY-MM-DD format (optional)
- **due_time**: `string` - Due time in HH:MM format (optional, requires due_date)
- **is_overdue**: `boolean` - Whether the task is past its due date/time
- **is_recurring**: `boolean` - Whether the task repeats
- **repeat_type**: `string` - Recurrence pattern: 'daily', 'weekly', 'monthly' (optional, requires is_recurring=true)
- **next_due_date**: `string` - Next due date in YYYY-MM-DD format (optional, requires is_recurring=true)
- **reminder_time**: `integer` - Minutes before due time to trigger reminder (optional, requires due_date)

### Relationships

- A Task may have zero or one Reminder associated with it
- A Task may have zero or one Recurrence pattern associated with it

### Validation Rules

1. If `due_date` is set, it must be in YYYY-MM-DD format
2. If `due_time` is set, `due_date` must also be set and `due_time` must be in HH:MM format
3. If `is_recurring` is true, `repeat_type` must be one of ['daily', 'weekly', 'monthly']
4. If `is_recurring` is true, `next_due_date` must be in YYYY-MM-DD format
5. If `reminder_time` is set, it must be a positive integer
6. If `is_overdue` is true, the current time must be past the task's due date/time

### State Transitions

- When a recurring task is marked as completed:
  - The current task instance is marked as completed
  - A new task instance is created with updated due dates based on the recurrence pattern
- When a task's due date/time passes:
  - The `is_overdue` property is set to true
- When a task is edited to have a future due date/time:
  - The `is_overdue` property is set to false

## Reminder Entity

### Properties

- **task_id**: `string` - Reference to the associated task
- **scheduled_time**: `string` - ISO 8601 timestamp when the reminder should trigger
- **triggered**: `boolean` - Whether the reminder has been triggered

## Recurrence Pattern Entity

### Properties

- **task_id**: `string` - Reference to the associated task
- **repeat_type**: `string` - One of ['daily', 'weekly', 'monthly']
- **interval**: `integer` - Interval multiplier (e.g., every 2 weeks would have repeat_type='weekly' and interval=2)
- **end_condition**: `object` - Conditions for when recurrence should stop (optional)
  - **type**: `string` - One of ['never', 'after_occurrences', 'on_date']
  - **value**: `mixed` - Value depending on type (count for 'after_occurrences', date for 'on_date')

## JSON Schema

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