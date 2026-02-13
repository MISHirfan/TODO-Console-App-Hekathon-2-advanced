import unittest
from datetime import datetime, timedelta
from src.models.task_model import Task


class TestTaskModel(unittest.TestCase):
    def test_task_creation_with_due_date(self):
        task = Task(id="1", title="Test task", due_date="2026-12-31")
        self.assertEqual(task.due_date, "2026-12-31")
        # Assuming current date is before due date, so it shouldn't be overdue
        self.assertFalse(task.is_overdue)

    def test_task_overdue_check_past_date(self):
        past_date = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        task = Task(id="1", title="Past due task", due_date=past_date)
        self.assertTrue(task.is_overdue)

    def test_task_overdue_check_past_datetime(self):
        past_datetime = (datetime.now() - timedelta(hours=1)).strftime("%Y-%m-%d %H:%M")
        date_part, time_part = past_datetime.split()
        task = Task(id="1", title="Past due task", due_date=date_part, due_time=time_part)
        self.assertTrue(task.is_overdue)

    def test_task_not_overdue_future_date(self):
        future_date = (datetime.now() + timedelta(days=1)).strftime("%Y-%m-%d")
        task = Task(id="1", title="Future task", due_date=future_date)
        self.assertFalse(task.is_overdue)

    def test_task_not_overdue_future_datetime(self):
        future_datetime = (datetime.now() + timedelta(hours=1)).strftime("%Y-%m-%d %H:%M")
        date_part, time_part = future_datetime.split()
        task = Task(id="1", title="Future task", due_date=date_part, due_time=time_part)
        self.assertFalse(task.is_overdue)

    def test_task_without_due_date_is_not_overdue(self):
        task = Task(id="1", title="Task without due date")
        self.assertFalse(task.is_overdue)

    def test_task_to_dict_includes_all_fields(self):
        task = Task(
            id="1",
            title="Test task",
            due_date="2026-12-31",
            due_time="15:00",
            is_recurring=True,
            repeat_type="daily",
            next_due_date="2026-12-31",
            reminder_time=30
        )
        task_dict = task.to_dict()
        
        self.assertEqual(task_dict['id'], "1")
        self.assertEqual(task_dict['title'], "Test task")
        self.assertEqual(task_dict['due_date'], "2026-12-31")
        self.assertEqual(task_dict['due_time'], "15:00")
        self.assertTrue(task_dict['is_recurring'])
        self.assertEqual(task_dict['repeat_type'], "daily")
        self.assertEqual(task_dict['next_due_date'], "2026-12-31")
        self.assertEqual(task_dict['reminder_time'], 30)


if __name__ == "__main__":
    unittest.main()