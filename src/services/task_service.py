from datetime import datetime
import json
import os
import logging
from src.models.task_model import Task

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class TaskService:
    def __init__(self, storage_file="tasks.json"):
        self.storage_file = storage_file
        self.tasks = []
        self.load_tasks()
        # Import RecurrenceService here to avoid circular imports
        from src.services.recurrence_service import RecurrenceService
        self.recurrence_service = RecurrenceService()
        # Import ReminderService here to avoid circular imports
        from src.services.reminder_service import ReminderService
        self.reminder_service = ReminderService(self)

    def load_tasks(self):
        """Load tasks from storage file"""
        logger.info(f"Loading tasks from {self.storage_file}")
        if os.path.exists(self.storage_file):
            with open(self.storage_file, 'r') as f:
                tasks_data = json.load(f)
                self.tasks = [Task(**task_data) for task_data in tasks_data]
                logger.info(f"Loaded {len(self.tasks)} tasks from {self.storage_file}")
        else:
            self.tasks = []
            logger.info(f"No existing task file found at {self.storage_file}, starting with empty task list")

    def save_tasks(self):
        """Save tasks to storage file"""
        logger.info(f"Saving {len(self.tasks)} tasks to {self.storage_file}")
        with open(self.storage_file, 'w') as f:
            json.dump([task.to_dict() for task in self.tasks], f, indent=2)
        logger.info(f"Tasks saved successfully to {self.storage_file}")

    def create_task(self, title, due_date=None, due_time=None, is_recurring=False,
                   repeat_type=None, reminder_time=None):
        """Create a new task with optional due date, recurrence, and reminder"""
        from uuid import uuid4

        logger.info(f"Creating new task: '{title}' with due_date={due_date}, is_recurring={is_recurring}")
        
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
        logger.info(f"Task '{task.title}' created with ID: {task.id}")
        return task

    def complete_task(self, task_id):
        """Complete a task, with special handling for recurring tasks"""
        logger.info(f"Attempting to complete task with ID: {task_id}")
        task = self.get_task_by_id(task_id)
        if not task:
            logger.error(f"Task with ID {task_id} not found")
            raise ValueError(f"Task with ID {task_id} not found")

        if task.is_recurring:
            logger.info(f"Task {task_id} is recurring, creating next occurrence")
            # For recurring tasks, create the next occurrence
            next_task = self.recurrence_service.create_next_occurrence(task)
            self.tasks.append(next_task)
            logger.info(f"Created next occurrence of task: {next_task.id}")

            # Mark the current task as completed
            task.completed = True
            logger.info(f"Marked original recurring task {task_id} as completed")
        else:
            # For non-recurring tasks, just mark as completed
            task.completed = True
            logger.info(f"Marked non-recurring task {task_id} as completed")

        self.save_tasks()
        logger.info(f"Task completion processed successfully for ID: {task_id}")
        return task

    def get_task_by_id(self, task_id):
        """Get a task by its ID"""
        logger.debug(f"Searching for task with ID: {task_id}")
        for task in self.tasks:
            if task.id == task_id:
                logger.debug(f"Found task with ID: {task_id}")
                return task
        logger.debug(f"Task with ID {task_id} not found")
        return None

    def get_all_tasks(self):
        """Get all tasks"""
        logger.debug(f"Returning all {len(self.tasks)} tasks")
        return self.tasks

    def get_overdue_tasks(self):
        """Get all overdue tasks"""
        overdue_tasks = [task for task in self.tasks if task.is_overdue and not task.completed]
        logger.debug(f"Found {len(overdue_tasks)} overdue tasks")
        return overdue_tasks

    def get_upcoming_reminders(self):
        """Get tasks with upcoming reminders"""
        from datetime import datetime
        from datetime import timedelta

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

    def get_tasks_by_status(self, include_completed=False, include_overdue=True, include_upcoming=True):
        """Get tasks filtered by various statuses"""
        result = {
            'overdue': [],
            'upcoming': [],
            'completed': [],
            'active': []
        }

        now = datetime.now()

        for task in self.tasks:
            # Add to completed if applicable
            if task.completed:
                if include_completed:
                    result['completed'].append(task)
                continue  # Skip further checks for completed tasks

            # Check for overdue tasks
            if include_overdue and task.is_overdue:
                result['overdue'].append(task)
            # Check for upcoming tasks (due in the future)
            elif include_upcoming and task.due_date:
                # Combine due date and time if both exist
                if task.due_date and task.due_time:
                    due_datetime = datetime.strptime(f"{task.due_date} {task.due_time}", "%Y-%m-%d %H:%M")
                elif task.due_date:
                    due_date_obj = datetime.strptime(task.due_date, "%Y-%m-%d").date()
                    due_datetime = datetime.combine(due_date_obj, datetime.max.time())  # End of day
                else:
                    # Add to active if it has no due date
                    result['active'].append(task)
                    continue

                if now < due_datetime:
                    result['upcoming'].append(task)
            else:
                # Add to active if it's not overdue and has no specific due date
                result['active'].append(task)

        return result

    def update_recurrence_pattern(self, task_id, repeat_type, next_due_date=None):
        """Update the recurrence pattern of an existing recurring task"""
        logger.info(f"Updating recurrence pattern for task {task_id} to {repeat_type}, next_due_date={next_due_date}")
        task = self.get_task_by_id(task_id)
        if not task:
            logger.error(f"Task with ID {task_id} not found")
            raise ValueError(f"Task with ID {task_id} not found")
        
        if not task.is_recurring:
            logger.error(f"Task with ID {task_id} is not a recurring task")
            raise ValueError(f"Task with ID {task_id} is not a recurring task")
        
        # Validate the repeat type
        from src.lib.utils import validate_repeat_type
        if not validate_repeat_type(repeat_type):
            logger.error(f"Invalid repeat type: {repeat_type}")
            raise ValueError(f"Invalid repeat type: {repeat_type}. Must be daily, weekly, or monthly.")
        
        # Update the task's recurrence pattern
        old_repeat_type = task.repeat_type
        task.repeat_type = repeat_type
        if next_due_date:
            from src.lib.utils import validate_date_format
            if not validate_date_format(next_due_date):
                logger.error(f"Invalid date format for next_due_date: {next_due_date}")
                raise ValueError(f"Invalid date format for next_due_date: {next_due_date}. Use YYYY-MM-DD.")
            task.next_due_date = next_due_date
        
        # Update the task's due date if it's not completed
        if not task.completed and next_due_date:
            task.due_date = next_due_date
        
        self.save_tasks()
        logger.info(f"Updated recurrence pattern for task {task_id} from {old_repeat_type} to {repeat_type}")
        return task

    def pause_recurring_task(self, task_id):
        """Pause a recurring task by setting is_recurring to False"""
        logger.info(f"Pausing recurring task with ID: {task_id}")
        task = self.get_task_by_id(task_id)
        if not task:
            logger.error(f"Task with ID {task_id} not found")
            raise ValueError(f"Task with ID {task_id} not found")
        
        if not task.is_recurring:
            logger.error(f"Task with ID {task_id} is not a recurring task")
            raise ValueError(f"Task with ID {task_id} is not a recurring task")
        
        # Store old values for logging
        old_repeat_type = task.repeat_type
        old_next_due_date = task.next_due_date
        
        # Set the task to not recurring but keep other properties
        task.is_recurring = False
        task.repeat_type = None
        task.next_due_date = None
        
        self.save_tasks()
        logger.info(f"Paused recurring task {task_id}. Previous repeat_type: {old_repeat_type}, next_due_date: {old_next_due_date}")
        return task

    def stop_recurring_task(self, task_id):
        """Stop a recurring task by setting is_recurring to False (alias for pause_recurring_task)"""
        logger.info(f"Stopping recurring task with ID: {task_id}")
        result = self.pause_recurring_task(task_id)
        logger.info(f"Stopped recurring task with ID: {task_id}")
        return result