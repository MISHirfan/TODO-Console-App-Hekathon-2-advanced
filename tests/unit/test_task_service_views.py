import unittest
import os
from src.services.task_service import TaskService
from datetime import datetime, timedelta


class TestTaskServiceViews(unittest.TestCase):
    def setUp(self):
        self.test_storage_file = "test_tasks_views.json"
        # Clear test file if it exists
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)
        
        self.service = TaskService(storage_file=self.test_storage_file)

    def tearDown(self):
        # Clean up test file
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)

    def test_get_tasks_by_status_categorizes_correctly(self):
        # Create tasks with different statuses
        # Overdue task
        past_task = self.service.create_task(
            title="Overdue task",
            due_date="2020-01-01",  # Past date
            due_time="12:00"
        )
        
        # Upcoming task
        future_task = self.service.create_task(
            title="Upcoming task",
            due_date="2030-12-31",  # Future date
            due_time="12:00"
        )
        
        # Active task (no due date)
        active_task = self.service.create_task(
            title="Active task without due date"
        )
        
        # Completed task
        completed_task = self.service.create_task(
            title="Completed task",
            due_date="2020-01-01"
        )
        completed_task.completed = True
        self.service.save_tasks()  # Manually save since we changed the property directly
        
        # Get tasks by status
        tasks_by_status = self.service.get_tasks_by_status(include_completed=True)
        
        # Verify categorization
        self.assertEqual(len(tasks_by_status['overdue']), 1)
        self.assertEqual(tasks_by_status['overdue'][0].title, "Overdue task")
        
        self.assertEqual(len(tasks_by_status['upcoming']), 1)
        self.assertEqual(tasks_by_status['upcoming'][0].title, "Upcoming task")
        
        self.assertEqual(len(tasks_by_status['active']), 1)
        self.assertEqual(tasks_by_status['active'][0].title, "Active task without due date")
        
        self.assertEqual(len(tasks_by_status['completed']), 1)
        self.assertEqual(tasks_by_status['completed'][0].title, "Completed task")

    def test_get_tasks_by_status_filters_correctly(self):
        # Create tasks with different statuses
        past_task = self.service.create_task(
            title="Overdue task",
            due_date="2020-01-01",  # Past date
            due_time="12:00"
        )
        
        future_task = self.service.create_task(
            title="Upcoming task",
            due_date="2030-12-31",  # Future date
            due_time="12:00"
        )
        
        active_task = self.service.create_task(
            title="Active task without due date"
        )
        
        completed_task = self.service.create_task(
            title="Completed task"
        )
        completed_task.completed = True
        self.service.save_tasks()  # Manually save since we changed the property directly
        
        # Test with filters
        # Only overdue tasks
        only_overdue = self.service.get_tasks_by_status(
            include_completed=False,
            include_overdue=True,
            include_upcoming=False
        )
        self.assertEqual(len(only_overdue['overdue']), 1)
        self.assertEqual(len(only_overdue['upcoming']), 0)
        self.assertEqual(len(only_overdue['active']), 0)
        self.assertEqual(len(only_overdue['completed']), 0)
        
        # Only upcoming tasks
        only_upcoming = self.service.get_tasks_by_status(
            include_completed=False,
            include_overdue=False,
            include_upcoming=True
        )
        self.assertEqual(len(only_upcoming['overdue']), 0)
        self.assertEqual(len(only_upcoming['upcoming']), 1)
        self.assertEqual(len(only_upcoming['active']), 0)
        self.assertEqual(len(only_upcoming['completed']), 0)
        
        # Include completed tasks
        with_completed = self.service.get_tasks_by_status(
            include_completed=True,
            include_overdue=True,
            include_upcoming=True
        )
        self.assertEqual(len(with_completed['completed']), 1)

    def test_get_tasks_by_status_excludes_completed_by_default(self):
        # Create a completed task
        completed_task = self.service.create_task(
            title="Completed task",
            due_date="2020-01-01"
        )
        completed_task.completed = True
        self.service.save_tasks()  # Manually save since we changed the property directly
        
        # Get tasks by status (without explicitly including completed)
        tasks_by_status = self.service.get_tasks_by_status()
        
        # Completed task should not appear in any category
        for status, tasks in tasks_by_status.items():
            self.assertEqual(len(tasks), 0, f"Found completed task in {status} category")


if __name__ == "__main__":
    unittest.main()