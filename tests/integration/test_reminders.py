import unittest
import os
from src.services.task_service import TaskService


class TestReminders(unittest.TestCase):
    def setUp(self):
        self.test_storage_file = "test_tasks_reminders.json"
        # Clear test file if it exists
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)
        
        self.service = TaskService(storage_file=self.test_storage_file)

    def tearDown(self):
        # Clean up test file
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)

    def test_create_task_with_reminder(self):
        # Create a task with a reminder
        task = self.service.create_task(
            title="Task with reminder",
            due_date="2026-12-31",
            due_time="17:00",
            reminder_time=30
        )
        
        self.assertEqual(task.title, "Task with reminder")
        self.assertEqual(task.due_date, "2026-12-31")
        self.assertEqual(task.due_time, "17:00")
        self.assertEqual(task.reminder_time, 30)

    def test_get_upcoming_reminders(self):
        # Create a task with a future due date and reminder
        future_task = self.service.create_task(
            title="Future task with reminder",
            due_date="2030-12-31",  # Far future date
            due_time="17:00",
            reminder_time=30
        )
        
        # Create a task with a past due date and reminder
        past_task = self.service.create_task(
            title="Past task with reminder",
            due_date="2020-01-01",  # Past date
            due_time="17:00",
            reminder_time=30
        )
        
        # Create a task without a reminder
        no_reminder_task = self.service.create_task(
            title="Task without reminder",
            due_date="2030-12-31",
            due_time="17:00"
        )
        
        # Get upcoming reminders
        upcoming_reminders = self.service.get_upcoming_reminders()
        
        # Only the future task should have an upcoming reminder
        self.assertEqual(len(upcoming_reminders), 1)
        self.assertEqual(upcoming_reminders[0]['task'].title, "Future task with reminder")

    def test_completed_task_does_not_appear_in_upcoming_reminders(self):
        # Create a completed task with a future due date and reminder
        completed_task = self.service.create_task(
            title="Completed task with reminder",
            due_date="2030-12-31",  # Future date
            due_time="17:00",
            reminder_time=30
        )
        
        # Mark the task as completed
        completed_task.completed = True
        self.service.save_tasks()
        
        # Get upcoming reminders
        upcoming_reminders = self.service.get_upcoming_reminders()
        
        # The completed task should not appear in upcoming reminders
        self.assertEqual(len(upcoming_reminders), 0)


if __name__ == "__main__":
    unittest.main()