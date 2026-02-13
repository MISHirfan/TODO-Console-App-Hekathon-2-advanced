# Data Model: Console-based Todo Application (Phase I)

## Task Entity

**Definition**: A user's todo item with properties: unique ID, description, and status

**Fields**:
- `id`: Integer, unique identifier for the task (auto-incrementing)
- `description`: String, the task description provided by the user
- `status`: String, current status of the task ("pending" or "completed")

**Relationships**: None (standalone entity)

**Validation Rules**:
- `id` must be unique across all tasks
- `description` must not be empty or whitespace-only
- `status` must be either "pending" or "completed"

**State Transitions**:
- From "pending" to "completed" only (no reverse transition in this implementation)
- Initial state is always "pending" when a task is created

## Data Storage

**Location**: In-memory using a Python list of Task dictionaries
**Lifetime**: Runtime only (data lost when application exits)
**Structure**: A list containing Task entities as dictionaries