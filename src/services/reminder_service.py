import threading
import time
from datetime import datetime, timedelta
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)


class ReminderService:
    def __init__(self, task_service):
        logger.info("Initializing ReminderService")
        self.task_service = task_service
        self.active_reminders = {}
        self.running = True

    def start_reminder_checker(self):
        """Start a background thread to check for reminders"""
        logger.info("Starting reminder checker thread")
        checker_thread = threading.Thread(target=self._check_reminders_loop, daemon=True)
        checker_thread.start()
        logger.info("Reminder checker thread started")
        return checker_thread

    def _check_reminders_loop(self):
        """Continuously check for tasks that need reminders"""
        logger.info("Started reminder checking loop")
        while self.running:
            # Check all tasks that have reminders set
            tasks = self.task_service.get_all_tasks()
            logger.debug(f"Checking reminders for {len(tasks)} tasks")
            
            for task in tasks:
                if task.reminder_time and not task.completed:
                    logger.debug(f"Scheduling reminder for task {task.id}")
                    self._schedule_reminder_for_task(task)

            # Sleep for 60 seconds before checking again
            logger.debug("Sleeping for 60 seconds before next check")
            time.sleep(60)
        logger.info("Reminder checking loop stopped")

    def _schedule_reminder_for_task(self, task):
        """Schedule a reminder for a specific task if needed"""
        logger.debug(f"Scheduling reminder for task {task.id}")
        if not task.due_date:
            logger.debug(f"Task {task.id} has no due date, skipping reminder scheduling")
            return

        # Combine due date and time if both exist
        if task.due_date and task.due_time:
            due_datetime = datetime.strptime(f"{task.due_date} {task.due_time}", "%Y-%m-%d %H:%M")
        elif task.due_date:
            due_date_obj = datetime.strptime(task.due_date, "%Y-%m-%d").date()
            due_datetime = datetime.combine(due_date_obj, datetime.max.time())  # End of day
        else:
            logger.debug(f"Task {task.id} has no due date, skipping reminder scheduling")
            return

        # Calculate when the reminder should trigger
        reminder_datetime = due_datetime - timedelta(minutes=task.reminder_time or 0)
        logger.debug(f"Calculated reminder time for task {task.id}: {reminder_datetime}")

        # Check if reminder is scheduled and hasn't been triggered yet
        task_key = f"reminder_{task.id}"
        if task_key not in self.active_reminders:
            # Schedule the reminder if it's in the future
            if datetime.now() < reminder_datetime:
                logger.info(f"Scheduling reminder for task {task.id} at {reminder_datetime}")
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
                logger.debug(f"Started reminder thread for task {task.id}")
            else:
                logger.debug(f"Reminder time for task {task.id} already passed, not scheduling")
        else:
            logger.debug(f"Reminder for task {task.id} already scheduled")

    def _wait_and_trigger_reminder(self, task, reminder_datetime):
        """Wait until the reminder time and trigger the notification"""
        logger.debug(f"Waiting for reminder time for task {task.id}: {reminder_datetime}")
        # Calculate sleep time
        sleep_duration = (reminder_datetime - datetime.now()).total_seconds()

        # Only sleep if the time is in the future
        if sleep_duration > 0:
            logger.debug(f"Sleeping for {sleep_duration} seconds for task {task.id}")
            time.sleep(sleep_duration)
        else:
            logger.debug(f"Reminder time already reached for task {task.id}")

        # Trigger the reminder
        logger.info(f"Triggering reminder for task {task.id}")
        self.trigger_reminder(task)

    def trigger_reminder(self, task):
        """Trigger the reminder notification for a task"""
        logger.info(f"Triggering reminder for task {task.id}: {task.title}")
        print(f"\n🔔 REMINDER: Task '{task.title}' is due soon!")
        print(f"Due: {task.due_date} at {task.due_time or 'end of day'}")

        # Mark the reminder as triggered
        task_key = f"reminder_{task.id}"
        if task_key in self.active_reminders:
            self.active_reminders[task_key]['triggered'] = True
            logger.info(f"Marked reminder for task {task.id} as triggered")

    def stop(self):
        """Stop the reminder service"""
        logger.info("Stopping reminder service")
        self.running = False