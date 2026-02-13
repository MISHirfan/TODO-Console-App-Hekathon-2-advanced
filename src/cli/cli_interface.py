import argparse
from datetime import datetime
import sys
from src.services.task_service import TaskService
from src.lib.utils import validate_date_format, validate_time_format, validate_repeat_type, validate_reminder_time


def main():
    parser = argparse.ArgumentParser(description="Todo application with recurring tasks and reminders")
    subparsers = parser.add_subparsers(dest='command', help='Available commands')

    # Add task command
    add_parser = subparsers.add_parser('add', help='Add a new task')
    add_parser.add_argument('title', help='Task title')
    add_parser.add_argument('--due-date', help='Due date in YYYY-MM-DD format')
    add_parser.add_argument('--due-time', help='Due time in HH:MM format')
    add_parser.add_argument('--recurring', action='store_true', help='Make task recurring')
    add_parser.add_argument('--repeat-type', choices=['daily', 'weekly', 'monthly'],
                           help='Recurrence pattern for recurring tasks')
    add_parser.add_argument('--reminder', type=int, help='Reminder time in minutes before due')

    # Complete task command
    complete_parser = subparsers.add_parser('complete', help='Complete a task')
    complete_parser.add_argument('task_id', help='ID of task to complete')

    # List tasks command
    list_parser = subparsers.add_parser('list', help='List all tasks')

    # List overdue tasks command
    overdue_parser = subparsers.add_parser('overdue', help='List overdue tasks')

    # List upcoming reminders command
    reminders_parser = subparsers.add_parser('reminders', help='List upcoming reminders')

    # Update recurrence pattern command
    update_recurrence_parser = subparsers.add_parser('update-recurrence', help='Update recurrence pattern of a recurring task')
    update_recurrence_parser.add_argument('task_id', help='ID of task to update')
    update_recurrence_parser.add_argument('--repeat-type', required=True, choices=['daily', 'weekly', 'monthly'],
                                         help='New recurrence pattern for the task')
    update_recurrence_parser.add_argument('--next-due-date', help='Next due date in YYYY-MM-DD format')

    # Pause recurring task command
    pause_parser = subparsers.add_parser('pause-recurring', help='Pause a recurring task')
    pause_parser.add_argument('task_id', help='ID of recurring task to pause')

    # Stop recurring task command
    stop_parser = subparsers.add_parser('stop-recurring', help='Stop a recurring task')
    stop_parser.add_argument('task_id', help='ID of recurring task to stop')

    # View tasks by status command
    view_status_parser = subparsers.add_parser('view-status', help='View tasks by status')
    view_status_parser.add_argument('--overdue', action='store_true', help='Show overdue tasks')
    view_status_parser.add_argument('--upcoming', action='store_true', help='Show upcoming tasks')
    view_status_parser.add_argument('--active', action='store_true', help='Show active tasks')
    view_status_parser.add_argument('--completed', action='store_true', help='Show completed tasks')

    args = parser.parse_args()

    # Initialize task service
    task_service = TaskService()

    if args.command == 'add':
        # Validate date/time formats
        if args.due_date:
            if not validate_date_format(args.due_date):
                print("Error: Invalid due date format. Use YYYY-MM-DD.")
                sys.exit(1)

        if args.due_time:
            if not args.due_date:
                print("Error: Due time requires a due date.")
                sys.exit(1)
            if not validate_time_format(args.due_time):
                print("Error: Invalid due time format. Use HH:MM.")
                sys.exit(1)

        if args.recurring and not args.repeat_type:
            print("Error: Recurring tasks require a repeat type (--repeat-type).")
            sys.exit(1)
            
        if args.repeat_type and not validate_repeat_type(args.repeat_type):
            print("Error: Invalid repeat type. Use daily, weekly, or monthly.")
            sys.exit(1)

        if args.reminder is not None and not validate_reminder_time(args.reminder):
            print("Error: Reminder time must be a positive integer.")
            sys.exit(1)

        task = task_service.create_task(
            title=args.title,
            due_date=args.due_date,
            due_time=args.due_time,
            is_recurring=args.recurring,
            repeat_type=args.repeat_type,
            reminder_time=args.reminder
        )

        print(f"Task created with ID: {task.id}")
        if args.reminder:
            print(f"Reminder set for {args.reminder} minutes before due time")

    elif args.command == 'complete':
        try:
            task_service.complete_task(args.task_id)
            print(f"Task {args.task_id} marked as completed")
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)

    elif args.command == 'list':
        tasks = task_service.get_all_tasks()
        if not tasks:
            print("No tasks found.")
        else:
            for task in tasks:
                status = "✓" if task.completed else "○"
                overdue = " (OVERDUE)" if task.is_overdue and not task.completed else ""
                recurring = " (RECURRING)" if task.is_recurring else ""

                due_info = ""
                if task.due_date:
                    due_info = f" | Due: {task.due_date}"
                    if task.due_time:
                        due_info += f" at {task.due_time}"

                print(f"{status} [{task.id[:8]}...] {task.title}{due_info}{overdue}{recurring}")

    elif args.command == 'overdue':
        overdue_tasks = task_service.get_overdue_tasks()
        if not overdue_tasks:
            print("No overdue tasks.")
        else:
            print("Overdue tasks:")
            for task in overdue_tasks:
                print(f"- [{task.id[:8]}...] {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")

    elif args.command == 'reminders':
        upcoming = task_service.get_upcoming_reminders()
        if not upcoming:
            print("No upcoming reminders.")
        else:
            print("Upcoming reminders:")
            for item in upcoming:
                task = item['task']
                reminder_time = item['reminder_time'].strftime('%Y-%m-%d %H:%M')
                print(f"- {reminder_time}: {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")

    elif args.command == 'update-recurrence':
        try:
            task = task_service.update_recurrence_pattern(
                task_id=args.task_id,
                repeat_type=args.repeat_type,
                next_due_date=args.next_due_date
            )
            print(f"Recurrence pattern updated for task {task.id}")
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)

    elif args.command == 'pause-recurring':
        try:
            task = task_service.pause_recurring_task(args.task_id)
            print(f"Recurring task {task.id} paused")
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)

    elif args.command == 'stop-recurring':
        try:
            task = task_service.stop_recurring_task(args.task_id)
            print(f"Recurring task {task.id} stopped")
        except ValueError as e:
            print(f"Error: {e}")
            sys.exit(1)

    elif args.command == 'view-status':
        # Get tasks by status
        tasks_by_status = task_service.get_tasks_by_status(
            include_completed=args.completed,
            include_overdue=args.overdue,
            include_upcoming=args.upcoming
        )
        
        # Print tasks based on the flags provided
        if args.overdue:
            overdue_tasks = tasks_by_status['overdue']
            if not overdue_tasks:
                print("No overdue tasks.")
            else:
                print("Overdue tasks:")
                for task in overdue_tasks:
                    print(f"- [{task.id[:8]}...] {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")
        
        if args.upcoming:
            upcoming_tasks = tasks_by_status['upcoming']
            if not upcoming_tasks:
                print("No upcoming tasks.")
            else:
                print("Upcoming tasks:")
                for task in upcoming_tasks:
                    print(f"- [{task.id[:8]}...] {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")
        
        if args.active:
            active_tasks = tasks_by_status['active']
            if not active_tasks:
                print("No active tasks.")
            else:
                print("Active tasks:")
                for task in active_tasks:
                    print(f"- [{task.id[:8]}...] {task.title}")
        
        if args.completed:
            completed_tasks = tasks_by_status['completed']
            if not completed_tasks:
                print("No completed tasks.")
            else:
                print("Completed tasks:")
                for task in completed_tasks:
                    print(f"- [{task.id[:8]}...] {task.title}")
        
        # If no specific flag was provided, show all categories
        if not any([args.overdue, args.upcoming, args.active, args.completed]):
            print("All tasks by status:")
            for status, tasks in tasks_by_status.items():
                if tasks:
                    print(f"\n{status.upper()}:")
                    for task in tasks:
                        if status == 'overdue' or status == 'upcoming':
                            print(f"- [{task.id[:8]}...] {task.title} | Due: {task.due_date} at {task.due_time or 'end of day'}")
                        else:
                            print(f"- [{task.id[:8]}...] {task.title}")

    else:
        parser.print_help()


if __name__ == "__main__":
    main()