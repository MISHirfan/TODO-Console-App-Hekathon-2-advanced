import unittest
import os
from src.services.task_service import TaskService
from src.models.task_model import Task


class TestRecurringWorkflow(unittest.TestCase):
    def setUp(self):
        self.test_storage_file = "test_tasks.json"
        # Clear test file if it exists
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)
        
        self.service = TaskService(storage_file=self.test_storage_file)

    def tearDown(self):
        # Clean up test file
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)

    def test_complete_recurring_task_creates_new_occurrence(self):
        # Create a recurring task
        task = self.service.create_task(
            title="Daily Standup",
            due_date="2026-02-13",
            due_time="10:00",
            is_recurring=True,
            repeat_type="daily"
        )
        
        original_task_id = task.id
        original_title = task.title
        
        # Complete the task
        completed_task = self.service.complete_task(original_task_id)
        
        # Verify the original task is marked as completed
        self.assertTrue(completed_task.completed)
        
        # Verify a new occurrence was created
        all_tasks = self.service.get_all_tasks()
        recurring_tasks = [t for t in all_tasks if t.title == original_title and not t.completed]
        self.assertEqual(len(recurring_tasks), 1)
        
        # Verify the new task has an updated due date
        new_task = recurring_tasks[0]
        self.assertNotEqual(new_task.id, original_task_id)
        self.assertEqual(new_task.due_date, "2026-02-14")  # Next day for daily recurrence
        self.assertEqual(new_task.due_time, "10:00")
        self.assertTrue(new_task.is_recurring)

    def test_complete_non_recurring_task(self):
        # Create a non-recurring task
        task = self.service.create_task(
            title="One-time Task",
            due_date="2026-02-13",
            due_time="15:00",
            is_recurring=False
        )
        
        original_task_id = task.id
        
        # Complete the task
        completed_task = self.service.complete_task(original_task_id)
        
        # Verify the task is marked as completed
        self.assertTrue(completed_task.completed)
        
        # Verify no new task was created
        all_tasks = self.service.get_all_tasks()
        incomplete_tasks = [t for t in all_tasks if not t.completed]
        self.assertEqual(len(incomplete_tasks), 0)


if __name__ == "__main__":
    unittest.main()