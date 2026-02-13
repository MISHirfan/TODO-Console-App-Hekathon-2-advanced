import unittest
from datetime import datetime
from src.services.recurrence_service import RecurrenceService
from src.models.task_model import Task


class TestRecurrenceService(unittest.TestCase):
    def test_calculate_next_daily_due_date(self):
        next_date = RecurrenceService.calculate_next_due_date("2026-02-13", "daily")
        self.assertEqual(next_date, "2026-02-14")

    def test_calculate_next_weekly_due_date(self):
        next_date = RecurrenceService.calculate_next_due_date("2026-02-13", "weekly")
        self.assertEqual(next_date, "2026-02-20")

    def test_calculate_next_monthly_due_date(self):
        next_date = RecurrenceService.calculate_next_due_date("2026-02-15", "monthly")
        self.assertEqual(next_date, "2026-03-15")

    def test_calculate_next_monthly_due_date_end_of_month(self):
        # Test case where the next month doesn't have the same day (e.g., Jan 31 -> Feb 28/29)
        next_date = RecurrenceService.calculate_next_due_date("2026-01-31", "monthly")
        self.assertEqual(next_date, "2026-02-28")  # Feb 31 doesn't exist, so it becomes Feb 28

    def test_create_next_occurrence(self):
        task = Task(
            id="test-id",
            title="Test Task",
            is_recurring=True,
            repeat_type="daily",
            due_date="2026-02-13",
            due_time="10:00"
        )
        
        next_task = RecurrenceService.create_next_occurrence(task)
        
        # Check that it's a new task with updated due date
        self.assertNotEqual(next_task.id, task.id)
        self.assertEqual(next_task.title, task.title)
        self.assertEqual(next_task.due_date, "2026-02-14")  # Next day
        self.assertEqual(next_task.due_time, task.due_time)
        self.assertEqual(next_task.is_recurring, task.is_recurring)
        self.assertEqual(next_task.repeat_type, task.repeat_type)
        self.assertFalse(next_task.completed)

    def test_create_next_occurrence_non_recurring_error(self):
        task = Task(
            id="test-id",
            title="Test Task",
            is_recurring=False
        )
        
        with self.assertRaises(ValueError):
            RecurrenceService.create_next_occurrence(task)


if __name__ == "__main__":
    unittest.main()