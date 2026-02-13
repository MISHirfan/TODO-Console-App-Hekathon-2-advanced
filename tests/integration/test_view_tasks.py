import unittest
import os
from src.services.task_service import TaskService
from datetime import datetime, timedelta


class TestViewTasks(unittest.TestCase):
    def setUp(self):
        self.test_storage_file = "test_tasks_view_integration.json"
        # Clear test file if it exists
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)
        
        self.service = TaskService(storage_file=self.test_storage_file)

    def tearDown(self):
        # Clean up test file
        if os.path.exists(self.test_storage_file):
            os.remove(self.test_storage_file)

    def test_comprehensive_task_view_scenarios(self):
        # Create various types of tasks
        # 1. Overdue tasks
        overdue_task1 = self.service.create_task(
            title="Overdue task 1",
            due_date="2020-01-01",
            due_time="09:00"
        )
        
        overdue_task2 = self.service.create_task(
            title="Overdue task 2",
            due_date="2020-01-02",
            due_time="15:00"
        )
        
        # 2. Upcoming tasks
        future_task1 = self.service.create_task(
            title="Upcoming task 1",
            due_date="2030-12-30",
            due_time="10:00"
        )
        
        future_task2 = self.service.create_task(
            title="Upcoming task 2",
            due_date="2030-12-31",
            due_time="16:00"
        )
        
        # 3. Active tasks (no due date)
        active_task1 = self.service.create_task(
            title="Active task 1"
        )
        
        active_task2 = self.service.create_task(
            title="Active task 2"
        )
        
        # 4. Completed tasks
        completed_task1 = self.service.create_task(
            title="Completed task 1",
            due_date="2020-01-03"
        )
        completed_task1.completed = True
        
        completed_task2 = self.service.create_task(
            title="Completed task 2",
            due_date="2030-01-01"
        )
        completed_task2.completed = True
        self.service.save_tasks()  # Save after marking tasks as completed
        
        # 5. Recurring tasks (both overdue and upcoming)
        recurring_overdue = self.service.create_task(
            title="Recurring overdue task",
            due_date="2020-01-04",
            due_time="11:00",
            is_recurring=True,
            repeat_type="daily"
        )
        
        recurring_upcoming = self.service.create_task(
            title="Recurring upcoming task",
            due_date="2030-12-29",
            due_time="14:00",
            is_recurring=True,
            repeat_type="weekly"
        )
        
        # Test the comprehensive view function
        all_tasks_by_status = self.service.get_tasks_by_status(include_completed=True)
        
        # Verify counts
        self.assertEqual(len(all_tasks_by_status['overdue']), 3)  # 2 regular + 1 recurring
        self.assertEqual(len(all_tasks_by_status['upcoming']), 3)  # 2 regular + 1 recurring
        self.assertEqual(len(all_tasks_by_status['active']), 2)    # 2 active
        self.assertEqual(len(all_tasks_by_status['completed']), 2) # 2 completed
        
        # Verify specific tasks are in the right categories
        overdue_titles = {task.title for task in all_tasks_by_status['overdue']}
        expected_overdue = {
            "Overdue task 1", 
            "Overdue task 2", 
            "Recurring overdue task"
        }
        self.assertEqual(overdue_titles, expected_overdue)
        
        upcoming_titles = {task.title for task in all_tasks_by_status['upcoming']}
        expected_upcoming = {
            "Upcoming task 1", 
            "Upcoming task 2", 
            "Recurring upcoming task"
        }
        self.assertEqual(upcoming_titles, expected_upcoming)
        
        active_titles = {task.title for task in all_tasks_by_status['active']}
        expected_active = {"Active task 1", "Active task 2"}
        self.assertEqual(active_titles, expected_active)
        
        completed_titles = {task.title for task in all_tasks_by_status['completed']}
        expected_completed = {"Completed task 1", "Completed task 2"}
        self.assertEqual(completed_titles, expected_completed)

    def test_view_with_different_filter_combinations(self):
        # Create tasks
        past_task = self.service.create_task(
            title="Past task",
            due_date="2020-01-01",
            due_time="12:00"
        )
        
        future_task = self.service.create_task(
            title="Future task",
            due_date="2030-12-31",
            due_time="12:00"
        )
        
        active_task = self.service.create_task(
            title="Active task"
        )
        
        # Test different combinations of filters
        # Only overdue
        result = self.service.get_tasks_by_status(
            include_completed=False,
            include_overdue=True,
            include_upcoming=False
        )
        self.assertEqual(len(result['overdue']), 1)
        self.assertEqual(len(result['upcoming']), 0)
        self.assertEqual(len(result['active']), 0)
        self.assertEqual(len(result['completed']), 0)
        
        # Only upcoming
        result = self.service.get_tasks_by_status(
            include_completed=False,
            include_overdue=False,
            include_upcoming=True
        )
        self.assertEqual(len(result['overdue']), 0)
        self.assertEqual(len(result['upcoming']), 1)
        self.assertEqual(len(result['active']), 0)
        self.assertEqual(len(result['completed']), 0)
        
        # Both overdue and upcoming, but not active
        result = self.service.get_tasks_by_status(
            include_completed=False,
            include_overdue=True,
            include_upcoming=True
        )
        self.assertEqual(len(result['overdue']), 1)
        self.assertEqual(len(result['upcoming']), 1)
        self.assertEqual(len(result['active']), 0)
        self.assertEqual(len(result['completed']), 0)


if __name__ == "__main__":
    unittest.main()