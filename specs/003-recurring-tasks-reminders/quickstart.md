# Quickstart Guide: Recurring Tasks and Time-Based Reminders

## Overview

This guide explains how to implement and use the recurring tasks and time-based reminders functionality in the todo application.

## Prerequisites

- Python 3.11+
- Basic understanding of the existing todo application structure

## Implementation Steps

### 1. Extend the Task Model

First, update the existing Task class to include new properties for due dates, recurrence, and reminders:

```python
from datetime import datetime, date, timedelta
import json

class Task:
    def __init__(self, id, title, completed=False, created_at=None, due_date=None, 
                 due_time=None, is_recurring=False, repeat_type=None, next_due_date=None, 
                 reminder_time=None):
        self.id = id
        self.title = title
        self.completed = completed
        self.created_at = created_at or datetime.now().isoformat()
        self.due_date = due_date  # Format: YYYY-MM-DD
        self.due_time = due_time  # Format: HH:MM
        self.is_recurring = is_recurring
        self.repeat_type = repeat_type  # daily, weekly, monthly
        self.next_due_date = next_due_date  # Format: YYYY-MM-DD
        self.reminder_time = reminder_time  # Minutes before due time
        self.is_overdue = self._check_if_overdue()
    
    def _check_if_overdue(self):
        """Check if the task is overdue based on due date/time"""
        if not self.due_date:
            return False
        
        # Combine due date and time if both exist
        if self.due_date and self.due_time:
            due_datetime = datetime.strptime(f"{self.due_date} {self.due_time}", "%Y-%m-%d %H:%M")
        elif self.due_date:
            due_date_obj = datetime.strptime(self.due_date, "%Y-%m-%d").date()
            due_datetime = datetime.combine(due_date_obj, datetime.min.time())
        else:
            return False
        
        return datetime.now() > due_datetime
    
    def to_dict(self):
        """Convert task to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'title': self.title,
            'completed': self.completed,
            'created_at': self.created_at,
            'due_date': self.due_date,
            'due_time': self.due_time,
            'is_recurring': self.is_recurring,
            'repeat_type': self.repeat_type,
            'next_due_date': self.next_due_date,
            'reminder_time': self.reminder_time,
            'is_overdue': self.is_overdue
        }
```

### 2. Create Recurrence Service

Create a service to handle recurring task logic:

```python
from datetime import datetime, timedelta
import calendar

class RecurrenceService:
    @staticmethod
    def calculate_next_due_date(current_due_date, repeat_type):
        """
        Calculate the next due date based on the recurrence pattern
        :param current_due_date: Current due date in YYYY-MM-DD format
        :param repeat_type: 'daily', 'weekly', or 'monthly'
        :return: Next due date in YYYY-MM-DD format
        """
        current_date = datetime.strptime(current_due_date, "%Y-%m-%d").date()
        
        if repeat_type == 'daily':
            next_date = current_date + timedelta(days=1)
        elif repeat_type == 'weekly':
            next_date = current_date + timedelta(weeks=1)
        elif repeat_type == 'monthly':
            # Handle month-end dates properly
            year = current_date.year
            month = current_date.month
            
            # Calculate next month
            if month == 12:
                next_year = year + 1
                next_month = 1
            else:
                next_year = year
                next_month = month + 1
            
            # Handle cases where the day doesn't exist in the next month (e.g., Jan 31 -> Feb 31 doesn't exist)
            max_day_next_month = calendar.monthrange(next_year, next_month)[1]
            next_day = min(current_date.day, max_day_next_month)
            
            next_date = current_date.replace(year=next_year, month=next_month, day=next_day)
        else:
            raise ValueError(f"Invalid repeat type: {repeat_type}")
        
        return next_date.strftime("%Y-%m-%d")
    
    @staticmethod
    def create_next_occurrence(task):
        """
        Create the next occurrence of a recurring task
        :param task: Completed recurring task
        :return: New task instance with updated due date
        """
        if not task.is_recurring:
            raise ValueError("Task is not recurring")
        
        # Calculate next due date
        next_due_date = RecurrenceService.calculate_next_due_date(
            task.next_due_date or task.due_date, 
            task.repeat_type
        )
        
        # Create new task with updated due date
        new_task = Task(
            id=f"{task.id}_rec_{datetime.now().timestamp()}",  # Generate unique ID
            title=task.title,
            completed=False,
            due_date=next_due_date,
            due_time=task.due_time,
            is_recurring=task.is_recurring,
            repeat_type=task.repeat_type,
            next_due_date=next_due_date if task.is_recurring else None,
            reminder_time=task.reminder_time
        )
        
        return new_task
```

### 3. Create Reminder Service

Create a service to handle reminder notifications:

```python
import threading
import time
from datetime import datetime, timedelta

class ReminderService:
    def __init__(self, task_service):
        self.task_service = task_service
        self.active_reminders = {}
        self.running = True
        
    def start_reminder_checker(self):
        """Start a background thread to check for reminders"""
        checker_thread = threading.Thread(target=self._check_reminders_loop, daemon=True)
        checker_thread.start()
        return checker_thread
    
    def _check_reminders_loop(self):
        """Continuously check for tasks that need reminders"""
        while self.running:
            # Check all tasks that have reminders set
            for task in self.task_service.get_all_tasks():
                if task.reminder_time and not task.completed:
                    self._schedule_reminder_for_task(task)
            
            # Sleep for 60 seconds before checking again
            time.sleep(60)
    
    def _schedule_reminder_for_task(self, task):
        """Schedule a reminder for a specific task if needed"""
        if not task.due_date:
            return
        
        # Combine due date and time if both exist
        if task.due_date and task.due_time:
            due_datetime = datetime.strptime(f"{task.due_date} {task.due_time}", "%Y-%m-%d %H:%M")
        elif task.due_date:
            due_date_obj = datetime.strptime(task.due_date, "%Y-%m-%d").date()
            due_datetime = datetime.combine(due_date_obj, datetime.max.time())  # End of day
        else:
            return
        
        # Calculate when the reminder should trigger
        reminder_datetime = due_datetime - timedelta(minutes=task.reminder_time or 0)
        
        # Check if reminder is scheduled and hasn't been triggered yet
        task_key = f"reminder_{task.id}"
        if task_key not in self.active_reminders:
            # Schedule the reminder if it's in the future
            if datetime.now() < reminder_datetime:
                self.active_reminders[task_key] = {
                    'task_id': task.id,
                    'scheduled_time': reminder_datetime,
                    'triggered': False
                }
                
                # Create a thread to wait for the reminder time
                reminder_thread = threading.Thread(
                    target=self._wait_and_trigger_reminder,
                    args=(task, reminder_datetime),
                    daemon=True
                )
                reminder_thread.start()
    
    def _wait_and_trigger_reminder(self, task, reminder_datetime):
        """Wait until the reminder time and trigger the notification"""
        # Calculate sleep time
        sleep_duration = (reminder_datetime - datetime.now()).total_seconds()
        
        # Only sleep if the time is in the future
        if sleep_duration > 0:
            time.sleep(sleep_duration)
        
        # Trigger the reminder
        self.trigger_reminder(task)
    
    def trigger_reminder(self, task):
        """Trigger the reminder notification for a task"""
        print(f"\n🔔 REMINDER: Task '{task.title}' is due soon!")
        print(f"Due: {task.due_date} at {task.due_time or 'end of day'}")
        
        # Mark the reminder as triggered
        task_key = f"reminder_{task.id}"
        if task_key in self.active_reminders:
            self.active_reminders[task_key]['triggered'] = True
    
    def stop(self):
        """Stop the reminder service"""
        self.running = False
```

### 4. Update Task Service

Update the main task service to handle the new functionality:

```python
from datetime import datetime
import json
import os

class TaskService:
    def __init__(self, storage_file="tasks.json"):
        self.storage_file = storage_file
        self.recurrence_service = RecurrenceService()
        self.reminder_service = ReminderService(self)
        self.load_tasks()
    
    def load_tasks(self):
        """Load tasks from storage file"""
        if os.path.exists(self.storage_file):
            with open(self.storage_file, 'r') as f:
                tasks_data = json.load(f)
                self.tasks = [Task(**task_data) for task_data in tasks_data]
        else:
            self.tasks = []
    
    def save_tasks(self):
        """Save tasks to storage file"""
        with open(self.storage_file, 'w') as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=2)
    
    def create_task(self, title, due_date=None, due_time=None, is_recurring=False, 
                   repeat_type=None, reminder_time=None):
        """Create a new task with optional due date, recurrence, and reminder"""
        from uuid import uuid4
        
        task = Task(
            id=str(uuid4()),
            title=title,
            due_date=due_date,
            due_time=due_time,
            is_recurring=is_recurring,
            repeat_type=repeat_type,
            next_due_date=due_date if is_recurring else None,
            reminder_time=reminder_time
        )
        
        self.tasks.append(task)
        self.save_tasks()
        return task
    
    def complete_task(self, task_id):
        """Complete a task, with special handling for recurring tasks"""
        task = self.get_task_by_id(task_id)
        if not task:
            raise ValueError(f"Task with ID {task_id} not found")
        
        if task.is_recurring:
            # For recurring tasks, create the next occurrence
            next_task = self.recurrence_service.create_next_occurrence(task)
            self.tasks.append(next_task)
            
            # Mark the current task as completed
            task.completed = True
        else:
            # For non-recurring tasks, just mark as completed
            task.completed = True
        
        self.save_tasks()
        return task
    
    def get_task_by_id(self, task_id):
        """Get a task by its ID"""
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None
    
    def get_all_tasks(self):
        """Get all tasks"""
        return self.tasks
    
    def get_overdue_tasks(self):
        """Get all overdue tasks"""
        return [task for task in self.tasks if task.is_overdue and not task.completed]
    
    def get_upcoming_reminders(self):
        """Get tasks with upcoming reminders"""
        now = datetime.now()
        upcoming = []
        
        for task in self.tasks:
            if task.reminder_time and not task.completed and task.due_date:
                # Combine due date and time if both exist
                if task.due_date and task.due_time:
                    due_datetime = datetime.strptime(f"{task.due_date} {task.due_time}", "%Y-%m-%d %H:%M")
                elif task.due_date:
                    due_date_obj = datetime.strptime(task.due_date, "%Y-%m-%d").date()
                    due_datetime = datetime.combine(due_date_obj, datetime.max.time())  # End of day
                else:
                    continue
                
                # Calculate when the reminder should trigger
                reminder_datetime = due_datetime - timedelta(minutes=task.reminder_time)
                
                # If reminder time is in the future, add to upcoming
                if now < reminder_datetime:
                    upcoming.append({
                        'task': task,
                        'reminder_time': reminder_datetime
                    })
        
        return upcoming
```

### 5. Update CLI Interface

Update the command-line interface to support the new functionality:

```python
import argparse
from datetime import datetime
import sys

def main():
    parser = argparse.ArgumentParser(description="Todo application with recurring tasks and reminders")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')
    
    # Add task command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Task title')
    add_parser.add_argument('--due-date', help='Due date in YYYY-MM-DD format')
    add_parser.add_argument('--due-time', help='Due time in HH:MM format')
    add_parser.add_argument('--recurring', action='store_true', help='Make task recurring')
    add_parser.add_argument('--repeat-type', choices=['daily', 'weekly', 'monthly'], 
                           help='Recurrence pattern for recurring tasks')
    add_parser.add_argument('--reminder', type=int, help='Reminder time in minutes before due')
    
    # Complete task command
    complete_parser = subparsers.add_parser('complete', help='Complete a task')
    complete_parser.add_argument('task_id', help='ID of task to complete')
    
    # List tasks command
    list_parser = subparsers.add_parser('list', help='List all tasks')
    
    # List overdue tasks command
    overdue_parser = subparsers.add_parser('overdue', help='List overdue tasks')
    
    # List upcoming reminders command
    reminders_parser = subparsers.add_parser('reminders', help='List upcoming reminders')
    
    args = parser.parse_args()
    
    # Initialize task service
    task_service = TaskService()
    
    if args.command == 'add':
        # Validate date/time formats
        if args.due_date:
            try:
                datetime.strptime(args.due_date, '%Y-%m-%d')
            except ValueError:
                print("Error: Invalid due date format. Use YYYY-MM-DD.")
                sys.exit(1)
        
        if args.due_time:
            if not args.due_date:
                print("Error: Due time requires a due date.")
                sys.exit(1)
            try:
                datetime.strptime(args.due_time, '%H:%M')
            except ValueError:
                print("Error: Invalid due time format. Use HH:MM.")
                sys.exit(1)
        
        if args.recurring and not args.repeat_type:
            print("Error: Recurring tasks require a repeat type (--repeat-type).")
            sys.exit(1)
        
        task = task_service.create_task(
            title=args.title,
            due_date=args.due_date,
            due_time=args.due_time,
            is_recurring=args.recurring,
            repeat_type=args.repeat_type,
            reminder_time=args.reminder
        )
        
        print(f"Task created with ID: {task.id}")
        if args.reminder:
            print(f"Reminder set for {args.reminder} minutes before due time")
    
    elif args.command == 'complete':
        try:
            task_service.complete_task(args.task_id)
            print(f"Task {args.task_id} marked as completed")
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)
    
    elif args.command == 'list':
        tasks = task_service.get_all_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                status = "✓" if task.completed else "○"
                overdue = " (OVERDUE)" if task.is_overdue and not task.completed else ""
                recurring = " (RECURRING)" if task.is_recurring else ""
                
                due_info = ""
                if task.due_date:
                    due_info = f" | Due: {task.due_date}"
                    if task.due_time:
                        due_info += f" at {task.due_time}"
                
                print(f"{status} [{task.id[:8]}...] {task.title}{due_info}{overdue}{recurring}")
    
    elif args.command == 'overdue':
        overdue_tasks = task_service.get_overdue_tasks()
        if not overdue_tasks:
            print("No overdue tasks.")
        else:
            print("Overdue tasks:")
            for task in overdue_tasks:
                print(f"- [{task.id[:8]}...] {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")
    
    elif args.command == 'reminders':
        upcoming = task_service.get_upcoming_reminders()
        if not upcoming:
            print("No upcoming reminders.")
        else:
            print("Upcoming reminders:")
            for item in upcoming:
                task = item['task']
                reminder_time = item['reminder_time'].strftime('%Y-%m-%d %H:%M')
                print(f"- {reminder_time}: {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")
    
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
```

## Running the Application

1. Save all the code in appropriate files in your project structure
2. Run the application with Python:

```bash
python cli_interface.py --help
```

3. Try adding a task with a due date:
```bash
python cli_interface.py add "Submit quarterly report" --due-date 2026-02-20 --due-time 17:00 --reminder 30
```

4. Add a recurring task:
```bash
python cli_interface.py add "Team meeting" --due-date 2026-02-16 --due-time 10:00 --recurring --repeat-type weekly --reminder 15
```

5. List all tasks:
```bash
python cli_interface.py list
```

6. Complete a task:
```bash
python cli_interface.py complete [TASK_ID]
```

## Testing

Create unit tests for the new functionality:

```python
import unittest
from datetime import datetime, timedelta
from task_model import Task
from recurrence_service import RecurrenceService
from reminder_service import ReminderService
from task_service import TaskService

class TestTaskModel(unittest.TestCase):
    def test_task_creation_with_due_date(self):
        task = Task(id="1", title="Test task", due_date="2026-12-31")
        self.assertEqual(task.due_date, "2026-12-31")
        self.assertFalse(task.is_overdue)  # Assuming current date is before due date
    
    def test_task_overdue_check(self):
        past_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        task = Task(id="1", title="Past due task", due_date=past_date)
        self.assertTrue(task.is_overdue)

class TestRecurrenceService(unittest.TestCase):
    def test_calculate_next_daily_due_date(self):
        next_date = RecurrenceService.calculate_next_due_date("2026-02-13", "daily")
        self.assertEqual(next_date, "2026-02-14")
    
    def test_calculate_next_weekly_due_date(self):
        next_date = RecurrenceService.calculate_next_due_date("2026-02-13", "weekly")
        self.assertEqual(next_date, "2026-02-20")

class TestTaskService(unittest.TestCase):
    def setUp(self):
        self.service = TaskService(storage_file="test_tasks.json")
        # Clear test file
        import os
        if os.path.exists("test_tasks.json"):
            os.remove("test_tasks.json")
    
    def test_create_task_with_reminder(self):
        task = self.service.create_task(
            title="Test task",
            due_date="2026-12-31",
            due_time="17:00",
            reminder_time=30
        )
        self.assertEqual(task.title, "Test task")
        self.assertEqual(task.due_date, "2026-12-31")
        self.assertEqual(task.due_time, "17:00")
        self.assertEqual(task.reminder_time, 30)

if __name__ == "__main__":
    unittest.main()
```

This implementation provides all the required functionality for recurring tasks and time-based reminders while maintaining the simplicity and beginner-friendly nature of the application.