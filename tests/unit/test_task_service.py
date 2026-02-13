import unittest
import os
from src.services.task_service import TaskService
from src.models.task_model import Task


class TestTaskService(unittest.TestCase):
    def setUp(self):
        self.test_storage_file = "test_tasks_management.json"
        # Clear test file if it exists
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)
        
        self.service = TaskService(storage_file=self.test_storage_file)

    def tearDown(self):
        # Clean up test file
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)

    def test_update_recurrence_pattern(self):
        # Create a recurring task
        task = self.service.create_task(
            title="Weekly Meeting",
            due_date="2026-02-16",
            due_time="10:00",
            is_recurring=True,
            repeat_type="weekly"
        )
        
        original_repeat_type = task.repeat_type
        self.assertEqual(original_repeat_type, "weekly")
        
        # Update the recurrence pattern
        updated_task = self.service.update_recurrence_pattern(
            task_id=task.id,
            repeat_type="daily",
            next_due_date="2026-02-14"
        )
        
        # Verify the pattern was updated
        self.assertEqual(updated_task.repeat_type, "daily")
        self.assertEqual(updated_task.next_due_date, "2026-02-14")
        self.assertEqual(updated_task.due_date, "2026-02-14")

    def test_update_recurrence_pattern_invalid_repeat_type(self):
        # Create a recurring task
        task = self.service.create_task(
            title="Weekly Meeting",
            due_date="2026-02-16",
            due_time="10:00",
            is_recurring=True,
            repeat_type="weekly"
        )
        
        # Try to update with an invalid repeat type
        with self.assertRaises(ValueError):
            self.service.update_recurrence_pattern(
                task_id=task.id,
                repeat_type="yearly",  # Invalid type
                next_due_date="2026-02-14"
            )

    def test_update_recurrence_pattern_invalid_date_format(self):
        # Create a recurring task
        task = self.service.create_task(
            title="Weekly Meeting",
            due_date="2026-02-16",
            due_time="10:00",
            is_recurring=True,
            repeat_type="weekly"
        )
        
        # Try to update with an invalid date format
        with self.assertRaises(ValueError):
            self.service.update_recurrence_pattern(
                task_id=task.id,
                repeat_type="daily",
                next_due_date="02-14-2026"  # Wrong format
            )

    def test_pause_recurring_task(self):
        # Create a recurring task
        task = self.service.create_task(
            title="Daily Task",
            due_date="2026-02-14",
            due_time="09:00",
            is_recurring=True,
            repeat_type="daily"
        )
        
        self.assertTrue(task.is_recurring)
        self.assertIsNotNone(task.repeat_type)
        
        # Pause the recurring task
        paused_task = self.service.pause_recurring_task(task.id)
        
        # Verify the task is no longer recurring
        self.assertFalse(paused_task.is_recurring)
        self.assertIsNone(paused_task.repeat_type)
        self.assertIsNone(paused_task.next_due_date)

    def test_stop_recurring_task(self):
        # Create a recurring task
        task = self.service.create_task(
            title="Monthly Task",
            due_date="2026-02-28",
            due_time="12:00",
            is_recurring=True,
            repeat_type="monthly"
        )
        
        self.assertTrue(task.is_recurring)
        self.assertIsNotNone(task.repeat_type)
        
        # Stop the recurring task
        stopped_task = self.service.stop_recurring_task(task.id)
        
        # Verify the task is no longer recurring (same as pause)
        self.assertFalse(stopped_task.is_recurring)
        self.assertIsNone(stopped_task.repeat_type)
        self.assertIsNone(stopped_task.next_due_date)

    def test_update_non_recurring_task_fails(self):
        # Create a non-recurring task
        task = self.service.create_task(
            title="One-time Task",
            due_date="2026-02-14",
            due_time="15:00",
            is_recurring=False
        )
        
        # Try to update its recurrence pattern (should fail)
        with self.assertRaises(ValueError):
            self.service.update_recurrence_pattern(
                task_id=task.id,
                repeat_type="daily"
            )

    def test_pause_non_recurring_task_fails(self):
        # Create a non-recurring task
        task = self.service.create_task(
            title="One-time Task",
            due_date="2026-02-14",
            due_time="15:00",
            is_recurring=False
        )
        
        # Try to pause it (should fail)
        with self.assertRaises(ValueError):
            self.service.pause_recurring_task(task.id)


if __name__ == "__main__":
    unittest.main()