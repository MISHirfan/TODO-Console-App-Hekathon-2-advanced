"""
Main entry point for the Advanced Todo CLI Application
"""
import sys
import os

# Add the parent directory to the Python path to import from src
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, parent_dir)

from src.services.task_service import TaskService
from src.lib.utils import validate_date_format, validate_time_format, validate_repeat_type, validate_reminder_time

def display_menu():
    print("\n" + "="*50)
    print("           WELCOME TO TODO APP")
    print("="*50)
    print("Select an option:")
    print("1. Add a new task")
    print("2. Complete a task")
    print("3. List all tasks")
    print("4. View overdue tasks")
    print("5. View upcoming reminders")
    print("6. Update recurrence pattern")
    print("7. Pause recurring task")
    print("8. Stop recurring task")
    print("9. View tasks by status")
    print("10. Exit")
    print("="*50)

def get_user_choice():
    try:
        choice = int(input("Enter your choice (1-10): "))
        return choice
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 10.")
        return None

def handle_add_task(task_service):
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()
    
    if not title:
        print("Task title cannot be empty.")
        return
    
    # Ask for due date
    due_date_input = input("Enter due date (YYYY-MM-DD) or press Enter to skip: ").strip()
    due_date = None
    if due_date_input:
        if not validate_date_format(due_date_input):
            print("Invalid date format. Use YYYY-MM-DD.")
            return
        due_date = due_date_input
    
    # Ask for due time if due date was provided
    due_time = None
    if due_date:
        due_time_input = input("Enter due time (HH:MM) or press Enter to skip: ").strip()
        if due_time_input:
            if not validate_time_format(due_time_input):
                print("Invalid time format. Use HH:MM.")
                return
            due_time = due_time_input
    
    # Ask if it's a recurring task
    is_recurring_input = input("Is this a recurring task? (y/n): ").strip().lower()
    is_recurring = is_recurring_input in ['y', 'yes']
    
    repeat_type = None
    if is_recurring:
        print("Select recurrence pattern:")
        print("1. Daily")
        print("2. Weekly")
        print("3. Monthly")
        repeat_choice = input("Enter choice (1-3): ").strip()
        if repeat_choice == '1':
            repeat_type = 'daily'
        elif repeat_choice == '2':
            repeat_type = 'weekly'
        elif repeat_choice == '3':
            repeat_type = 'monthly'
        else:
            print("Invalid choice for recurrence pattern.")
            return
    
    # Ask for reminder time
    reminder_input = input("Enter reminder time in minutes before due (or press Enter to skip): ").strip()
    reminder_time = None
    if reminder_input:
        try:
            reminder_time = int(reminder_input)
            if reminder_time <= 0:
                print("Reminder time must be a positive integer.")
                return
        except ValueError:
            print("Invalid input. Reminder time must be a number.")
            return
    
    # Create the task
    task = task_service.create_task(
        title=title,
        due_date=due_date,
        due_time=due_time,
        is_recurring=is_recurring,
        repeat_type=repeat_type,
        reminder_time=reminder_time
    )
    
    print(f"Task created successfully with ID: {task.id}")
    if reminder_time:
        print(f"Reminder set for {reminder_time} minutes before due time")

def handle_complete_task(task_service):
    print("\n--- Complete Task ---")
    task_id = input("Enter task ID to complete: ").strip()
    
    if not task_id:
        print("Task ID cannot be empty.")
        return
    
    try:
        task_service.complete_task(task_id)
        print(f"Task {task_id} marked as completed")
    except ValueError as e:
        print(f"Error: {e}")

def handle_list_tasks(task_service):
    print("\n--- All Tasks ---")
    tasks = task_service.get_all_tasks()
    if not tasks:
        print("No tasks found.")
    else:
        for i, task in enumerate(tasks, 1):
            status = "✓" if task.completed else "○"
            overdue = " (OVERDUE)" if task.is_overdue and not task.completed else ""
            recurring = " (RECURRING)" if task.is_recurring else ""

            due_info = ""
            if task.due_date:
                due_info = f" | Due: {task.due_date}"
                if task.due_time:
                    due_info += f" at {task.due_time}"

            print(f"{i}. {status} [{task.id[:8]}...] {task.title}{due_info}{overdue}{recurring}")

def handle_view_overdue_tasks(task_service):
    print("\n--- Overdue Tasks ---")
    overdue_tasks = task_service.get_overdue_tasks()
    if not overdue_tasks:
        print("No overdue tasks.")
    else:
        for i, task in enumerate(overdue_tasks, 1):
            print(f"{i}. [{task.id[:8]}...] {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")

def handle_view_upcoming_reminders(task_service):
    print("\n--- Upcoming Reminders ---")
    upcoming = task_service.get_upcoming_reminders()
    if not upcoming:
        print("No upcoming reminders.")
    else:
        for i, item in enumerate(upcoming, 1):
            task = item['task']
            reminder_time = item['reminder_time'].strftime('%Y-%m-%d %H:%M')
            print(f"{i}. {reminder_time}: {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")

def handle_update_recurrence(task_service):
    print("\n--- Update Recurrence Pattern ---")
    task_id = input("Enter task ID to update: ").strip()
    
    if not task_id:
        print("Task ID cannot be empty.")
        return
    
    print("Select new recurrence pattern:")
    print("1. Daily")
    print("2. Weekly")
    print("3. Monthly")
    repeat_choice = input("Enter choice (1-3): ").strip()
    
    repeat_type = None
    if repeat_choice == '1':
        repeat_type = 'daily'
    elif repeat_choice == '2':
        repeat_type = 'weekly'
    elif repeat_choice == '3':
        repeat_type = 'monthly'
    else:
        print("Invalid choice for recurrence pattern.")
        return
    
    next_due_date_input = input("Enter next due date (YYYY-MM-DD) or press Enter to keep current: ").strip()
    next_due_date = None
    if next_due_date_input:
        if not validate_date_format(next_due_date_input):
            print("Invalid date format. Use YYYY-MM-DD.")
            return
        next_due_date = next_due_date_input
    
    try:
        task = task_service.update_recurrence_pattern(
            task_id=task_id,
            repeat_type=repeat_type,
            next_due_date=next_due_date
        )
        print(f"Recurrence pattern updated for task {task.id}")
    except ValueError as e:
        print(f"Error: {e}")

def handle_pause_recurring_task(task_service):
    print("\n--- Pause Recurring Task ---")
    task_id = input("Enter task ID to pause: ").strip()
    
    if not task_id:
        print("Task ID cannot be empty.")
        return
    
    try:
        task = task_service.pause_recurring_task(task_id)
        print(f"Recurring task {task.id} paused")
    except ValueError as e:
        print(f"Error: {e}")

def handle_stop_recurring_task(task_service):
    print("\n--- Stop Recurring Task ---")
    task_id = input("Enter task ID to stop: ").strip()
    
    if not task_id:
        print("Task ID cannot be empty.")
        return
    
    try:
        task = task_service.stop_recurring_task(task_id)
        print(f"Recurring task {task.id} stopped")
    except ValueError as e:
        print(f"Error: {e}")

def handle_view_tasks_by_status(task_service):
    print("\n--- View Tasks by Status ---")
    print("Select status to view:")
    print("1. Overdue tasks")
    print("2. Upcoming tasks")
    print("3. Active tasks")
    print("4. Completed tasks")
    print("5. All tasks")
    
    choice = input("Enter choice (1-5): ").strip()
    
    if choice == '1':
        tasks_by_status = task_service.get_tasks_by_status(include_completed=False, include_overdue=True, include_upcoming=False)
        overdue_tasks = tasks_by_status['overdue']
        if not overdue_tasks:
            print("No overdue tasks.")
        else:
            print("\nOverdue tasks:")
            for i, task in enumerate(overdue_tasks, 1):
                print(f"{i}. [{task.id[:8]}...] {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")
    
    elif choice == '2':
        tasks_by_status = task_service.get_tasks_by_status(include_completed=False, include_overdue=False, include_upcoming=True)
        upcoming_tasks = tasks_by_status['upcoming']
        if not upcoming_tasks:
            print("No upcoming tasks.")
        else:
            print("\nUpcoming tasks:")
            for i, task in enumerate(upcoming_tasks, 1):
                print(f"{i}. [{task.id[:8]}...] {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")
    
    elif choice == '3':
        tasks_by_status = task_service.get_tasks_by_status(include_completed=False, include_overdue=False, include_upcoming=False)
        active_tasks = tasks_by_status['active']
        if not active_tasks:
            print("No active tasks.")
        else:
            print("\nActive tasks:")
            for i, task in enumerate(active_tasks, 1):
                print(f"{i}. [{task.id[:8]}...] {task.title}")
    
    elif choice == '4':
        tasks_by_status = task_service.get_tasks_by_status(include_completed=True, include_overdue=False, include_upcoming=False)
        completed_tasks = tasks_by_status['completed']
        if not completed_tasks:
            print("No completed tasks.")
        else:
            print("\nCompleted tasks:")
            for i, task in enumerate(completed_tasks, 1):
                print(f"{i}. [{task.id[:8]}...] {task.title}")
    
    elif choice == '5':
        tasks_by_status = task_service.get_tasks_by_status(include_completed=True, include_overdue=True, include_upcoming=True)
        print("\nAll tasks by status:")
        for status, tasks in tasks_by_status.items():
            if tasks:
                print(f"\n{status.upper()}:")
                for i, task in enumerate(tasks, 1):
                    if status == 'overdue' or status == 'upcoming':
                        print(f"  {i}. [{task.id[:8]}...] {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")
                    else:
                        print(f"  {i}. [{task.id[:8]}...] {task.title}")
    else:
        print("Invalid choice.")

def main():
    # Initialize task service
    task_service = TaskService()
    
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            handle_add_task(task_service)
        elif choice == 2:
            handle_complete_task(task_service)
        elif choice == 3:
            handle_list_tasks(task_service)
        elif choice == 4:
            handle_view_overdue_tasks(task_service)
        elif choice == 5:
            handle_view_upcoming_reminders(task_service)
        elif choice == 6:
            handle_update_recurrence(task_service)
        elif choice == 7:
            handle_pause_recurring_task(task_service)
        elif choice == 8:
            handle_stop_recurring_task(task_service)
        elif choice == 9:
            handle_view_tasks_by_status(task_service)
        elif choice == 10:
            print("\nThank you for using TODO App. Goodbye!")
            break
        else:
            if choice is not None:  # Only show error if input was a number but out of range
                print("\nInvalid choice. Please enter a number between 1 and 10.")
        
        # Pause to let user see the result before showing menu again
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()