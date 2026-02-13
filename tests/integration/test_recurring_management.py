import unittest
import os
from src.services.task_service import TaskService


class TestRecurringManagement(unittest.TestCase):
    def setUp(self):
        self.test_storage_file = "test_tasks_recurring_management.json"
        # Clear test file if it exists
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)
        
        self.service = TaskService(storage_file=self.test_storage_file)

    def tearDown(self):
        # Clean up test file
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)

    def test_full_recurring_task_lifecycle(self):
        # 1. Create a recurring task
        original_task = self.service.create_task(
            title="Weekly Team Meeting",
            due_date="2026-02-16",
            due_time="10:00",
            is_recurring=True,
            repeat_type="weekly",
            reminder_time=15
        )
        
        self.assertTrue(original_task.is_recurring)
        self.assertEqual(original_task.repeat_type, "weekly")
        self.assertEqual(original_task.title, "Weekly Team Meeting")
        
        # 2. Update the recurrence pattern
        updated_task = self.service.update_recurrence_pattern(
            task_id=original_task.id,
            repeat_type="daily",
            next_due_date="2026-02-15"
        )
        
        self.assertEqual(updated_task.repeat_type, "daily")
        self.assertEqual(updated_task.next_due_date, "2026-02-15")
        
        # 3. Complete the task and verify next occurrence is created with new pattern
        completed_task = self.service.complete_task(updated_task.id)
        self.assertTrue(completed_task.completed)
        
        all_tasks = self.service.get_all_tasks()
        incomplete_tasks = [t for t in all_tasks if not t.completed and t.title == "Weekly Team Meeting"]
        
        # Should have one incomplete task with the updated pattern
        self.assertEqual(len(incomplete_tasks), 1)
        new_occurrence = incomplete_tasks[0]
        self.assertEqual(new_occurrence.repeat_type, "daily")  # Should follow the updated pattern
        self.assertEqual(new_occurrence.due_date, "2026-02-16")  # Next day after 2026-02-15
        
        # 4. Pause the recurring task
        paused_task = self.service.pause_recurring_task(new_occurrence.id)
        self.assertFalse(paused_task.is_recurring)
        
        # 5. Complete the paused task and verify no new occurrence is created
        self.service.complete_task(paused_task.id)
        
        all_tasks_after_completion = self.service.get_all_tasks()
        incomplete_tasks_after_completion = [t for t in all_tasks_after_completion if not t.completed and t.title == "Weekly Team Meeting"]
        
        # Should have no incomplete tasks since it was paused
        self.assertEqual(len(incomplete_tasks_after_completion), 0)

    def test_multiple_recurring_tasks_management(self):
        # Create multiple recurring tasks with different patterns
        daily_task = self.service.create_task(
            title="Daily Habit",
            due_date="2026-02-14",
            due_time="08:00",
            is_recurring=True,
            repeat_type="daily"
        )
        
        weekly_task = self.service.create_task(
            title="Weekly Review",
            due_date="2026-02-16",
            due_time="14:00",
            is_recurring=True,
            repeat_type="weekly"
        )
        
        # Update only the weekly task to daily
        self.service.update_recurrence_pattern(
            task_id=weekly_task.id,
            repeat_type="daily"
        )
        
        # Verify the patterns are as expected
        all_tasks = self.service.get_all_tasks()
        incomplete_tasks = [t for t in all_tasks if not t.completed]
        
        # Find the updated weekly task (now daily)
        updated_weekly_task = next(t for t in incomplete_tasks if t.id == weekly_task.id)
        self.assertEqual(updated_weekly_task.repeat_type, "daily")
        
        # Find the original daily task
        original_daily_task = next(t for t in incomplete_tasks if t.id == daily_task.id)
        self.assertEqual(original_daily_task.repeat_type, "daily")


if __name__ == "__main__":
    unittest.main()