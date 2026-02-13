"""
Filter and sort service for task filtering and sorting functionality
"""

class FilterService:
    @staticmethod
    def filter_tasks(tasks, status=None, priority=None, category=None):
        """
        Filter tasks by status, priority, or category
        
        Args:
            tasks (list): List of task objects to filter
            status (str): Filter by status ("pending", "completed", or None)
            priority (str): Filter by priority ("high", "medium", "low", or None)
            category (str): Filter by category (string or None)
            
        Returns:
            list: List of filtered tasks
        """
        filtered_tasks = tasks

        if status:
            filtered_tasks = [task for task in filtered_tasks if task.status == status]
        if priority:
            filtered_tasks = [task for task in filtered_tasks if task.priority == priority]
        if category:
            filtered_tasks = [task for task in filtered_tasks if task.category.lower() == category.lower()]

        return filtered_tasks

    @staticmethod
    def sort_tasks(tasks, sort_by="id", reverse=False):
        """
        Sort tasks by specified attribute
        
        Args:
            tasks (list): List of task objects to sort
            sort_by (str): Attribute to sort by ("id", "priority", "description", "due_date")
            reverse (bool): Whether to sort in descending order
            
        Returns:
            list: Sorted list of tasks
        """
        if sort_by == "priority":
            priority_order = {"high": 3, "medium": 2, "low": 1}
            return sorted(tasks, key=lambda t: priority_order[t.priority], reverse=not reverse)
        elif sort_by == "due_date":
            # Sort by due_date, with None values at the end
            return sorted(
                tasks,
                key=lambda t: (t.due_date is None, t.due_date),
                reverse=reverse
            )
        elif sort_by == "description":
            return sorted(tasks, key=lambda t: t.description.lower(), reverse=reverse)
        else:  # Default sort by ID
            return sorted(tasks, key=lambda t: t.id, reverse=reverse)