"""
In-memory task storage implementation
"""

class InMemoryStorage:
    def __init__(self):
        """Initialize the in-memory storage with an empty list"""
        self.tasks = []
        self.next_id = 1

    def get_all_tasks(self):
        """
        Get all tasks from storage

        Returns:
            list: List of all tasks
        """
        return self.tasks

    def get_task_by_id(self, task_id):
        """
        Get a specific task by its ID

        Args:
            task_id (int): The ID of the task to retrieve

        Returns:
            Task or None: The task if found, None otherwise
        """
        for task in self.tasks:
            if task.id == task_id:
                return task
        return None

    def add_task(self, task):
        """
        Add a new task to storage

        Args:
            task: The task object to add
        """
        self.tasks.append(task)

    def update_task(self, task):
        """
        Update an existing task in storage

        Args:
            task: The updated task object
        """
        for i, existing_task in enumerate(self.tasks):
            if existing_task.id == task.id:
                self.tasks[i] = task
                return

    def delete_task(self, task_id):
        """
        Delete a task from storage by its ID

        Args:
            task_id (int): The ID of the task to delete
        """
        self.tasks = [task for task in self.tasks if task.id != task_id]

    def generate_next_id(self):
        """
        Generate the next unique ID for a task

        Returns:
            int: The next available ID
        """
        next_id = self.next_id
        self.next_id += 1
        return next_id

    def search_tasks(self, query):
        """
        Search tasks by description or category

        Args:
            query (str): Search query string

        Returns:
            list: List of tasks matching the query
        """
        query_lower = query.lower()
        return [
            task for task in self.tasks
            if query_lower in task.description.lower() or
               query_lower in task.category.lower()
        ]

    def filter_tasks(self, status=None, priority=None, category=None):
        """
        Filter tasks by status, priority, or category

        Args:
            status (str): Filter by status ("pending", "completed", or None)
            priority (str): Filter by priority ("high", "medium", "low", or None)
            category (str): Filter by category (string or None)

        Returns:
            list: List of filtered tasks
        """
        filtered_tasks = self.tasks

        if status:
            filtered_tasks = [task for task in filtered_tasks if task.status == status]
        if priority:
            filtered_tasks = [task for task in filtered_tasks if task.priority == priority]
        if category:
            filtered_tasks = [task for task in filtered_tasks if task.category.lower() == category.lower()]

        return filtered_tasks

    def sort_tasks(self, sort_by="id", reverse=False):
        """
        Sort tasks by specified attribute

        Args:
            sort_by (str): Attribute to sort by ("id", "priority", "description", "due_date")
            reverse (bool): Whether to sort in descending order

        Returns:
            list: Sorted list of tasks
        """
        if sort_by == "priority":
            priority_order = {"high": 3, "medium": 2, "low": 1}
            return sorted(self.tasks, key=lambda t: priority_order[t.priority], reverse=reverse)
        elif sort_by == "due_date":
            # Sort by due_date, with None values at the end
            return sorted(
                self.tasks,
                key=lambda t: (t.due_date is None, t.due_date),
                reverse=reverse
            )
        elif sort_by == "description":
            return sorted(self.tasks, key=lambda t: t.description.lower(), reverse=reverse)
        else:  # Default sort by ID
            return sorted(self.tasks, key=lambda t: t.id, reverse=reverse)