import unittest
import os
from src.services.task_service import TaskService


class TestDueDates(unittest.TestCase):
    def setUp(self):
        self.test_storage_file = "test_tasks_due_dates.json"
        # Clear test file if it exists
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)
        
        self.service = TaskService(storage_file=self.test_storage_file)

    def tearDown(self):
        # Clean up test file
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)

    def test_create_task_with_due_date_and_time(self):
        task = self.service.create_task(
            title="Task with due date and time",
            due_date="2026-12-31",
            due_time="17:00"
        )
        
        self.assertEqual(task.title, "Task with due date and time")
        self.assertEqual(task.due_date, "2026-12-31")
        self.assertEqual(task.due_time, "17:00")
        # Assuming current time is before due date, so it shouldn't be overdue
        self.assertFalse(task.is_overdue)

    def test_create_task_with_only_due_date(self):
        task = self.service.create_task(
            title="Task with only due date",
            due_date="2026-12-31"
        )
        
        self.assertEqual(task.title, "Task with only due date")
        self.assertEqual(task.due_date, "2026-12-31")
        self.assertIsNone(task.due_time)
        self.assertFalse(task.is_overdue)

    def test_get_overdue_tasks(self):
        # Create a task with a past due date
        past_task = self.service.create_task(
            title="Past due task",
            due_date="2020-01-01",  # Past date
            due_time="12:00"
        )
        
        # Create a task with a future due date
        future_task = self.service.create_task(
            title="Future task",
            due_date="2030-12-31",  # Future date
            due_time="12:00"
        )
        
        # Create a task without due date
        no_due_task = self.service.create_task(
            title="Task without due date"
        )
        
        # Get overdue tasks
        overdue_tasks = self.service.get_overdue_tasks()
        
        # Only the past task should be overdue
        self.assertEqual(len(overdue_tasks), 1)
        self.assertEqual(overdue_tasks[0].title, "Past due task")
        self.assertTrue(overdue_tasks[0].is_overdue)

    def test_completed_tasks_not_in_overdue_list(self):
        # Create a completed task with a past due date
        completed_task = self.service.create_task(
            title="Completed past due task",
            due_date="2020-01-01",  # Past date
            due_time="12:00"
        )
        
        # Mark the task as completed
        completed_task.completed = True
        self.service.save_tasks()
        
        # Get overdue tasks
        overdue_tasks = self.service.get_overdue_tasks()
        
        # The completed task should not appear in overdue list
        self.assertEqual(len(overdue_tasks), 0)


if __name__ == "__main__":
    unittest.main()