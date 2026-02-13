from datetime import datetime, timedelta
import calendar
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class RecurrenceService:
    @staticmethod
    def calculate_next_due_date(current_due_date, repeat_type):
        """
        Calculate the next due date based on the recurrence pattern
        :param current_due_date: Current due date in YYYY-MM-DD format
        :param repeat_type: 'daily', 'weekly', or 'monthly'
        :return: Next due date in YYYY-MM-DD format
        """
        logger.info(f"Calculating next due date for {current_due_date} with repeat type {repeat_type}")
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
            logger.error(f"Invalid repeat type: {repeat_type}")
            raise ValueError(f"Invalid repeat type: {repeat_type}")

        result = next_date.strftime("%Y-%m-%d")
        logger.info(f"Calculated next due date: {result}")
        return result

    @staticmethod
    def create_next_occurrence(task):
        """
        Create the next occurrence of a recurring task
        :param task: Completed recurring task
        :return: New task instance with updated due date
        """
        logger.info(f"Creating next occurrence for task {task.id}")
        if not task.is_recurring:
            logger.error(f"Attempted to create next occurrence for non-recurring task {task.id}")
            raise ValueError("Task is not recurring")

        # Calculate next due date
        current_due_date = task.next_due_date or task.due_date
        logger.debug(f"Current due date for task {task.id}: {current_due_date}, repeat type: {task.repeat_type}")
        next_due_date = RecurrenceService.calculate_next_due_date(
            current_due_date,
            task.repeat_type
        )

        # Import Task inside the method to avoid circular import issues
        from src.models.task_model import Task

        # Create new task with updated due date
        new_task_id = f"{task.id}_rec_{datetime.now().timestamp()}"  # Generate unique ID
        new_task = Task(
            id=new_task_id,
            title=task.title,
            completed=False,
            due_date=next_due_date,
            due_time=task.due_time,
            is_recurring=task.is_recurring,
            repeat_type=task.repeat_type,
            next_due_date=next_due_date if task.is_recurring else None,
            reminder_time=task.reminder_time
        )

        logger.info(f"Created next occurrence for task {task.id} with new ID: {new_task.id}, due date: {next_due_date}")
        return new_task