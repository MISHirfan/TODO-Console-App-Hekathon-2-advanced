"""
Task model representing a single todo item
"""
import re
from datetime import datetime

class Task:
    def __init__(self, task_id, description, status="pending", priority="medium", category="", due_date=None):
        """
        Initialize a Task object

        Args:
            task_id (int): Unique identifier for the task
            description (str): Description of the task
            status (str): Current status of the task ("pending" or "completed")
            priority (str): Priority level ("high", "medium", "low")
            category (str): Category or tag for the task
            due_date (datetime or str): Due date for the task
        """
        if not description or not description.strip():
            raise ValueError("Task description cannot be empty")

        if status not in ["pending", "completed"]:
            raise ValueError("Status must be either 'pending' or 'completed'")

        if priority not in ["high", "medium", "low"]:
            raise ValueError("Priority must be 'high', 'medium', or 'low'")

        if category and not re.match(r'^[a-zA-Z0-9\s\-_]+$', category):
            raise ValueError("Category can only contain alphanumeric characters, spaces, hyphens, and underscores")

        if category and len(category) > 50:
            raise ValueError("Category must be 50 characters or less")

        if description and len(description) > 200:
            raise ValueError("Description must be 200 characters or less")

        self.id = task_id
        self.description = description.strip()
        self.status = status
        self.priority = priority
        self.category = category
        self.due_date = due_date

    def to_dict(self):
        """
        Convert the Task object to a dictionary representation

        Returns:
            dict: Dictionary representation of the task
        """
        return {
            "id": self.id,
            "description": self.description,
            "status": self.status,
            "priority": self.priority,
            "category": self.category,
            "due_date": self.due_date.isoformat() if isinstance(self.due_date, datetime) else self.due_date
        }

    def __str__(self):
        """
        String representation of the task
        """
        return f"[{self.status}] {self.description} (ID: {self.id}) - Priority: {self.priority}, Category: {self.category}"