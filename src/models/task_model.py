from datetime import datetime, date, timedelta
import json


class Task:
    def __init__(self, id, title, completed=False, created_at=None, due_date=None,
                 due_time=None, is_recurring=False, repeat_type=None, next_due_date=None,
                 reminder_time=None):
        self.id = id
        self.title = title
        self.completed = completed
        self.created_at = created_at or datetime.now().isoformat()
        self.due_date = due_date  # Format: YYYY-MM-DD
        self.due_time = due_time  # Format: HH:MM
        self.is_recurring = is_recurring
        self.repeat_type = repeat_type  # daily, weekly, monthly
        self.next_due_date = next_due_date  # Format: YYYY-MM-DD
        self.reminder_time = reminder_time  # Minutes before due time
        self.is_overdue = self._check_if_overdue()

    def _check_if_overdue(self):
        """Check if the task is overdue based on due date/time"""
        if not self.due_date:
            return False

        # Combine due date and time if both exist
        if self.due_date and self.due_time:
            due_datetime = datetime.strptime(f"{self.due_date} {self.due_time}", "%Y-%m-%d %H:%M")
        elif self.due_date:
            due_date_obj = datetime.strptime(self.due_date, "%Y-%m-%d").date()
            due_datetime = datetime.combine(due_date_obj, datetime.min.time())
        else:
            return False

        return datetime.now() > due_datetime

    def to_dict(self):
        """Convert task to dictionary for JSON serialization"""
        return {
            'id': self.id,
            'title': self.title,
            'completed': self.completed,
            'created_at': self.created_at,
            'due_date': self.due_date,
            'due_time': self.due_time,
            'is_recurring': self.is_recurring,
            'repeat_type': self.repeat_type,
            'next_due_date': self.next_due_date,
            'reminder_time': self.reminder_time,
            'is_overdue': self.is_overdue
        }