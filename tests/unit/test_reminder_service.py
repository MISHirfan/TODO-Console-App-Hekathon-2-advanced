import unittest
from unittest.mock import Mock, patch
from datetime import datetime, timedelta
from src.services.reminder_service import ReminderService
from src.models.task_model import Task


class TestReminderService(unittest.TestCase):
    def setUp(self):
        self.mock_task_service = Mock()
        self.reminder_service = ReminderService(self.mock_task_service)

    def test_trigger_reminder_prints_correct_message(self):
        # Create a mock task
        task = Task(
            id="test-id",
            title="Test Task",
            due_date="2026-12-31",
            due_time="15:00"
        )
        
        # Capture the printed output
        with patch('builtins.print') as mock_print:
            self.reminder_service.trigger_reminder(task)
            
            # Check that the correct message was printed
            mock_print.assert_any_call(f"\n🔔 REMINDER: Task '{task.title}' is due soon!")
            mock_print.assert_any_call(f"Due: {task.due_date} at {task.due_time}")

    def test_trigger_reminder_marks_as_triggered(self):
        # Create a mock task
        task = Task(
            id="test-id",
            title="Test Task",
            due_date="2026-12-31",
            due_time="15:00"
        )
        
        # Add the task to active reminders
        task_key = f"reminder_{task.id}"
        self.reminder_service.active_reminders[task_key] = {
            'task_id': task.id,
            'scheduled_time': datetime.now(),
            'triggered': False
        }
        
        # Trigger the reminder
        self.reminder_service.trigger_reminder(task)
        
        # Check that the reminder is marked as triggered
        self.assertTrue(self.reminder_service.active_reminders[task_key]['triggered'])

    def test_schedule_reminder_for_task_with_valid_due_date(self):
        # Create a task with a future due date and reminder
        future_datetime = datetime.now() + timedelta(hours=1)
        future_date = future_datetime.strftime("%Y-%m-%d")
        future_time = future_datetime.strftime("%H:%M")
        
        task = Task(
            id="test-id",
            title="Test Task",
            due_date=future_date,
            due_time=future_time,
            reminder_time=30  # 30 minutes before
        )
        
        # Schedule the reminder
        self.reminder_service._schedule_reminder_for_task(task)
        
        # Check that the reminder was added to active reminders
        task_key = f"reminder_{task.id}"
        self.assertIn(task_key, self.reminder_service.active_reminders)

    def test_schedule_reminder_for_task_without_due_date(self):
        # Create a task without a due date
        task = Task(
            id="test-id",
            title="Test Task",
            reminder_time=30
        )
        
        # Schedule the reminder
        self.reminder_service._schedule_reminder_for_task(task)
        
        # Check that no reminder was added (since there's no due date)
        task_key = f"reminder_{task.id}"
        self.assertNotIn(task_key, self.reminder_service.active_reminders)

    def test_schedule_reminder_for_completed_task(self):
        # Create a completed task with a due date and reminder
        future_datetime = datetime.now() + timedelta(hours=1)
        future_date = future_datetime.strftime("%Y-%m-%d")
        future_time = future_datetime.strftime("%H:%M")
        
        task = Task(
            id="test-id",
            title="Test Task",
            due_date=future_date,
            due_time=future_time,
            reminder_time=30,
            completed=True  # Task is completed
        )
        
        # Schedule the reminder
        self.mock_task_service.get_all_tasks.return_value = [task]
        self.reminder_service._schedule_reminder_for_task(task)
        
        # Check that no reminder was added (since task is completed)
        task_key = f"reminder_{task.id}"
        self.assertNotIn(task_key, self.reminder_service.active_reminders)


if __name__ == "__main__":
    unittest.main()