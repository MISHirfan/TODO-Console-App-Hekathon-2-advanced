"""
Main application file for the Console-based Todo Application (Phase I)
"""

import re
from src.services.task_service import TaskService
from src.utils.error_handler import (
    handle_task_not_found,
    handle_invalid_command, 
    handle_empty_description,
    handle_malformed_command
)


class TodoApp:
    def __init__(self):
        """Initialize the todo application"""
        self.task_service = TaskService()
        self.running = True
    
    def run(self):
        """Run the main application loop"""
        print("Welcome to the Console-based Todo Application!")
        print("Type 'help' for available commands or 'exit' to quit.")
        
        while self.running:
            try:
                command = input("\n> ").strip().lower()
                self.process_command(command)
            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break
    
    def process_command(self, command):
        """Process the user command"""
        if not command:
            return
        
        # Split command to get the action and arguments
        parts = command.split(' ', 1)
        action = parts[0]
        
        if action == 'add':
            if len(parts) < 2:
                print(handle_malformed_command("add", "add \"description\""))
                return
            
            # Extract description from quotes
            description_match = re.match(r'^add\s+"(.*)"$', command)
            if description_match:
                description = description_match.group(1)
                self.handle_add_task(description)
            else:
                print(handle_malformed_command("add", "add \"description\""))
        
        elif action == 'list':
            self.handle_list_tasks()
        
        elif action == 'complete':
            if len(parts) < 2:
                print(handle_malformed_command("complete", "complete <id>"))
                return
            
            try:
                task_id = int(parts[1])
                self.handle_complete_task(task_id)
            except ValueError:
                print(handle_malformed_command("complete", "complete <id>"))
        
        elif action == 'delete':
            if len(parts) < 2:
                print(handle_malformed_command("delete", "delete <id>"))
                return
            
            try:
                task_id = int(parts[1])
                self.handle_delete_task(task_id)
            except ValueError:
                print(handle_malformed_command("delete", "delete <id>"))
        
        elif action == 'help':
            self.handle_help()
        
        elif action == 'exit':
            self.handle_exit()
        
        else:
            print(handle_invalid_command(command))
    
    def handle_add_task(self, description):
        """Handle adding a new task"""
        try:
            task = self.task_service.add_task(description)
            print(f"Task added with ID: {task.id}")
        except ValueError:
            print(handle_empty_description())
    
    def handle_list_tasks(self):
        """Handle listing all tasks"""
        tasks = self.task_service.list_tasks()
        
        if not tasks:
            print("No tasks in the list.")
            return
        
        print("\nYour tasks:")
        for task in tasks:
            status_symbol = "✓" if task.status == "completed" else "○"
            print(f"{status_symbol} {task.id}. [{task.status}] {task.description}")
    
    def handle_complete_task(self, task_id):
        """Handle completing a task"""
        success = self.task_service.update_task_status(task_id, "completed")
        if success:
            print(f"Task {task_id} marked as completed")
        else:
            print(handle_task_not_found(task_id))
    
    def handle_delete_task(self, task_id):
        """Handle deleting a task"""
        success = self.task_service.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully")
        else:
            print(handle_task_not_found(task_id))
    
    def handle_help(self):
        """Handle displaying help information"""
        print("\nAvailable commands:")
        print("  add \"task description\"    - Add a new task with the specified description")
        print("  list                      - Display all tasks with their ID and status")
        print("  complete <task_id>        - Mark a task as completed (replace <task_id> with the actual number)")
        print("  delete <task_id>          - Remove a task from the list (replace <task_id> with the actual number)")
        print("  help                      - Show available commands")
        print("  exit                      - Quit the application")
    
    def handle_exit(self):
        """Handle exiting the application"""
        print("Goodbye!")
        self.running = False


if __name__ == "__main__":
    app = TodoApp()
    app.run()