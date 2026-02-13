import unittest
import os
import sys
from datetime import datetime, timedelta
sys.path.insert(0, os.path.abspath('.'))

from src.services.task_service import TaskService
from src.models.task_model import Task


class TestEndToEnd(unittest.TestCase):
    def setUp(self):
        self.test_storage_file = "test_e2e_tasks.json"
        # Clear test file if it exists
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)
        
        self.service = TaskService(storage_file=self.test_storage_file)

    def tearDown(self):
        # Clean up test file
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)

    def test_complete_user_story_1_create_recurring_tasks(self):
        """Test User Story 1: Create recurring tasks"""
        # Create a recurring task
        task = self.service.create_task(
            title="Weekly Team Meeting",
            due_date="2026-02-16",
            due_time="10:00",
            is_recurring=True,
            repeat_type="weekly"
        )
        
        # Verify the task was created with correct properties
        self.assertTrue(task.is_recurring)
        self.assertEqual(task.repeat_type, "weekly")
        self.assertEqual(task.title, "Weekly Team Meeting")
        
        # Complete the task
        completed_task = self.service.complete_task(task.id)
        
        # Verify the original task is marked as completed
        self.assertTrue(completed_task.completed)
        
        # Verify a new occurrence was created
        all_tasks = self.service.get_all_tasks()
        incomplete_tasks = [t for t in all_tasks if not t.completed and t.title == "Weekly Team Meeting"]
        self.assertEqual(len(incomplete_tasks), 1)
        
        # Verify the new task has an updated due date
        new_task = incomplete_tasks[0]
        self.assertNotEqual(new_task.id, task.id)
        self.assertEqual(new_task.due_date, "2026-02-23")  # Next week for weekly recurrence

    def test_complete_user_story_2_set_due_dates_times(self):
        """Test User Story 2: Set due dates and times"""
        # Create a task with due date and time
        task = self.service.create_task(
            title="Submit Report",
            due_date="2026-12-31",
            due_time="23:59"
        )
        
        # Verify the task was created with correct due date and time
        self.assertEqual(task.due_date, "2026-12-31")
        self.assertEqual(task.due_time, "23:59")
        self.assertEqual(task.title, "Submit Report")
        
        # Verify it's not overdue (assuming current date is before due date)
        self.assertFalse(task.is_overdue)
        
        # Get overdue tasks - this one should not be included
        overdue_tasks = self.service.get_overdue_tasks()
        overdue_task_titles = [t.title for t in overdue_tasks]
        self.assertNotIn("Submit Report", overdue_task_titles)

    def test_complete_user_story_3_receive_time_based_reminders(self):
        """Test User Story 3: Receive time-based reminders"""
        # Create a task with a reminder
        future_datetime = datetime.now() + timedelta(days=1)
        future_date = future_datetime.strftime("%Y-%m-%d")
        future_time = future_datetime.strftime("%H:%M")
        
        task = self.service.create_task(
            title="Doctor Appointment",
            due_date=future_date,
            due_time=future_time,
            reminder_time=60  # 1 hour before
        )
        
        # Verify the task was created with correct reminder time
        self.assertEqual(task.title, "Doctor Appointment")
        self.assertEqual(task.reminder_time, 60)
        
        # Check upcoming reminders
        upcoming_reminders = self.service.get_upcoming_reminders()
        self.assertGreater(len(upcoming_reminders), 0)
        
        # Verify our task is in the upcoming reminders
        reminder_task_ids = [item['task'].id for item in upcoming_reminders]
        self.assertIn(task.id, reminder_task_ids)

    def test_complete_user_story_4_manage_recurring_task_patterns(self):
        """Test User Story 4: Manage recurring task patterns"""
        # Create a recurring task
        task = self.service.create_task(
            title="Daily Exercise",
            due_date="2026-02-14",
            due_time="07:00",
            is_recurring=True,
            repeat_type="daily"
        )
        
        # Verify initial recurrence pattern
        self.assertTrue(task.is_recurring)
        self.assertEqual(task.repeat_type, "daily")
        
        # Update the recurrence pattern
        updated_task = self.service.update_recurrence_pattern(
            task_id=task.id,
            repeat_type="weekly",
            next_due_date="2026-02-21"
        )
        
        # Verify the pattern was updated
        self.assertEqual(updated_task.repeat_type, "weekly")
        self.assertEqual(updated_task.next_due_date, "2026-02-21")
        
        # Pause the recurring task
        paused_task = self.service.pause_recurring_task(updated_task.id)
        
        # Verify the task is no longer recurring
        self.assertFalse(paused_task.is_recurring)
        self.assertIsNone(paused_task.repeat_type)

    def test_complete_user_story_5_view_overdue_and_upcoming_tasks(self):
        """Test User Story 5: View overdue and upcoming tasks"""
        # Create an overdue task
        overdue_task = self.service.create_task(
            title="Overdue Task",
            due_date="2020-01-01",  # Past date
            due_time="12:00"
        )
        
        # Create an upcoming task
        future_task = self.service.create_task(
            title="Upcoming Task",
            due_date="2030-12-31",  # Future date
            due_time="12:00"
        )
        
        # Create an active task without due date
        active_task = self.service.create_task(
            title="Active Task"
        )
        
        # Get tasks by status
        tasks_by_status = self.service.get_tasks_by_status(include_completed=True)
        
        # Verify categorization
        overdue_titles = {t.title for t in tasks_by_status['overdue']}
        self.assertIn("Overdue Task", overdue_titles)
        
        upcoming_titles = {t.title for t in tasks_by_status['upcoming']}
        self.assertIn("Upcoming Task", upcoming_titles)
        
        active_titles = {t.title for t in tasks_by_status['active']}
        self.assertIn("Active Task", active_titles)

    def test_integration_all_features_together(self):
        """Test integrating all features together"""
        # Create a recurring task with due date and reminder
        recurring_task = self.service.create_task(
            title="Weekly Review",
            due_date="2026-02-16",
            due_time="14:00",
            is_recurring=True,
            repeat_type="weekly",
            reminder_time=30
        )
        
        # Verify all properties are set correctly
        self.assertTrue(recurring_task.is_recurring)
        self.assertEqual(recurring_task.repeat_type, "weekly")
        self.assertEqual(recurring_task.due_date, "2026-02-16")
        self.assertEqual(recurring_task.due_time, "14:00")
        self.assertEqual(recurring_task.reminder_time, 30)
        
        # Check that it appears in upcoming reminders
        upcoming_reminders = self.service.get_upcoming_reminders()
        reminder_task_ids = [item['task'].id for item in upcoming_reminders]
        self.assertIn(recurring_task.id, reminder_task_ids)
        
        # Complete the task and verify next occurrence
        completed_task = self.service.complete_task(recurring_task.id)
        self.assertTrue(completed_task.completed)
        
        # Verify a new occurrence was created
        all_tasks = self.service.get_all_tasks()
        incomplete_tasks = [t for t in all_tasks if not t.completed and t.title == "Weekly Review"]
        self.assertEqual(len(incomplete_tasks), 1)
        
        new_occurrence = incomplete_tasks[0]
        self.assertEqual(new_occurrence.due_date, "2026-02-23")  # Next week


if __name__ == "__main__":
    unittest.main()