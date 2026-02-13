# Data Model: Task Enhancement - Priorities, Categories, Search & Sort

**Feature**: Task Enhancement - Priorities, Categories, Search & Sort
**Date**: 2026-02-09

## Task Entity

The Task entity will be extended to include priority, category, and other organizational features while maintaining backward compatibility with existing functionality.

### Fields

- **id** (string/UUID): Unique identifier for the task
  - Required: Yes
  - Unique: Yes
  - Generated: Automatically on creation
  
- **title** (string): The task title or name
  - Required: Yes
  - Max length: 200 characters
  - Validation: Non-empty string
  
- **description** (string): Detailed description of the task
  - Required: No
  - Max length: 1000 characters
  - Default: Empty string
  
- **status** (enum): Current status of the task
  - Required: Yes
  - Values: "pending", "completed"
  - Default: "pending"
  
- **priority** (enum): Priority level of the task
  - Required: No
  - Values: "low", "medium", "high"
  - Default: "medium"
  - Validation: Must be one of the allowed values
  
- **category** (string): Category or tag for organizing tasks
  - Required: No
  - Max length: 50 characters
  - Default: "General"
  - Validation: Alphanumeric with spaces and hyphens only
  
- **dueDate** (date): Deadline for completing the task
  - Required: No
  - Format: ISO 8601 date string (YYYY-MM-DD)
  - Default: null
  
- **createdAt** (datetime): Timestamp when the task was created
  - Required: Yes
  - Format: ISO 8601 datetime string
  - Generated: Automatically on creation
  
- **updatedAt** (datetime): Timestamp when the task was last modified
  - Required: Yes
  - Format: ISO 8601 datetime string
  - Updated: Automatically on any modification

### Validation Rules

1. Title must be provided and not exceed 200 characters
2. Status must be either "pending" or "completed"
3. Priority must be one of "low", "medium", or "high" if provided
4. Category must be alphanumeric with spaces and hyphens only, max 50 chars
5. Due date must be a valid date in the future if provided
6. createdAt and updatedAt must be valid ISO 8601 datetime strings

### State Transitions

- Status can transition from "pending" to "completed" and vice versa
- All other fields can be modified freely except id, createdAt

### Backward Compatibility

- Existing tasks without priority/category fields will default to "medium" priority and "General" category
- All new fields are optional to maintain compatibility with existing data
- Default values ensure consistent behavior for older tasks