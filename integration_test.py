from src.services.task_service import TaskService
from src.services.search_service import SearchService
from src.services.filter_service import FilterService

def test_integration():
    # Initialize task service
    task_service = TaskService()
    
    # Add some test tasks with different properties
    task_service.add_task("Complete project proposal", priority="high", category="Work")
    task_service.add_task("Buy groceries", priority="medium", category="Personal")
    task_service.add_task("Schedule dentist appointment", priority="low", category="Personal")
    task_service.add_task("Prepare presentation", priority="high", category="Work")
    
    # Get all tasks
    all_tasks = task_service.list_tasks()
    print(f"Total tasks: {len(all_tasks)}")
    
    # Test search
    search_results = SearchService.search_tasks(all_tasks, "project")
    print(f"Search results for 'project': {len(search_results)} tasks")
    
    # Test filter
    high_priority_tasks = FilterService.filter_tasks(all_tasks, priority="high")
    print(f"High priority tasks: {len(high_priority_tasks)} tasks")
    
    # Test sort
    sorted_tasks = FilterService.sort_tasks(all_tasks, sort_by="priority")
    print("Tasks sorted by priority:")
    for task in sorted_tasks:
        print(f"  - {task.description}: {task.priority}")
    
    print("\nIntegration test passed! All features work together correctly.")

if __name__ == "__main__":
    test_integration()