# Advanced Todo Application

This is an advanced todo application with recurring tasks and time-based reminders functionality.

## Features

- Create, read, update, and delete tasks
- Set due dates and times for tasks
- Create recurring tasks (daily, weekly, monthly)
- Set reminders for tasks
- View overdue tasks
- View upcoming reminders

## Installation

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Run the application: `python -m src.cli.cli_interface`

## Usage

### Adding a task
```bash
python -m src.cli.cli_interface add "My task" --due-date 2026-12-31 --due-time 17:00 --reminder 30
```

### Adding a recurring task
```bash
python -m src.cli.cli_interface add "Weekly meeting" --due-date 2026-02-16 --due-time 10:00 --recurring --repeat-type weekly --reminder 15
```

### Completing a task
```bash
python -m src.cli.cli_interface complete TASK_ID
```

### Listing all tasks
```bash
python -m src.cli.cli_interface list
```

### Viewing overdue tasks
```bash
python -m src.cli.cli_interface overdue
```

### Viewing upcoming reminders
```bash
python -m src.cli.cli_interface reminders
```

### Updating recurrence pattern
```bash
python -m src.cli.cli_interface update-recurrence TASK_ID --repeat-type daily --next-due-date 2026-02-15
```

### Pausing a recurring task
```bash
python -m src.cli.cli_interface pause-recurring TASK_ID
```

### Stopping a recurring task
```bash
python -m src.cli.cli_interface stop-recurring TASK_ID
```

### Viewing tasks by status
```bash
python -m src.cli.cli_interface view-status --overdue
python -m src.cli.cli_interface view-status --upcoming
python -m src.cli.cli_interface view-status --active
python -m src.cli.cli_interface view-status --completed
```

## Architecture

The application follows a modular architecture with the following components:

- `models/` - Contains the Task model
- `services/` - Contains business logic for tasks, recurrence, and reminders
- `cli/` - Contains the command-line interface
- `lib/` - Contains utility functions
- `tests/` - Contains unit and integration tests