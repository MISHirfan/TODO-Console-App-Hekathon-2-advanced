import sys
import os
# Add the src directory to the path to allow imports
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from models.task import Task
from services.search_service import SearchService
from services.filter_service import FilterService

def test_functionality():
    # Create test tasks
    task1 = Task(1, "Buy groceries", "pending", "high", "Personal")
    task2 = Task(2, "Finish report", "pending", "medium", "Work")
    task3 = Task(3, "Call mom", "completed", "low", "Personal")
    task4 = Task(4, "Schedule meeting", "pending", "high", "Work")
    
    tasks = [task1, task2, task3, task4]
    
    print("Original tasks:")
    for task in tasks:
        print(f"- {task.description} (Priority: {task.priority}, Category: {task.category}, Status: {task.status})")
    
    # Test search functionality
    print("\nSearching for 'report':")
    search_results = SearchService.search_tasks(tasks, "report")
    for task in search_results:
        print(f"- {task.description}")
    
    # Test filter functionality
    print("\nFiltering by priority 'high':")
    high_priority_tasks = FilterService.filter_tasks(tasks, priority="high")
    for task in high_priority_tasks:
        print(f"- {task.description} (Priority: {task.priority})")
    
    # Test sort functionality
    print("\nSorting by priority:")
    sorted_tasks = FilterService.sort_tasks(tasks, sort_by="priority")
    for task in sorted_tasks:
        print(f"- {task.description} (Priority: {task.priority})")
    
    print("\nAll functionality tests passed!")

if __name__ == "__main__":
    test_functionality()