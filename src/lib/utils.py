from datetime import datetime


def validate_date_format(date_str):
    """
    Validates if the date string is in YYYY-MM-DD format
    :param date_str: Date string to validate
    :return: True if valid, False otherwise
    """
    try:
        datetime.strptime(date_str, '%Y-%m-%d')
        return True
    except ValueError:
        return False


def validate_time_format(time_str):
    """
    Validates if the time string is in HH:MM format
    :param time_str: Time string to validate
    :return: True if valid, False otherwise
    """
    try:
        datetime.strptime(time_str, '%H:%M')
        return True
    except ValueError:
        return False


def validate_repeat_type(repeat_type):
    """
    Validates if the repeat type is one of the allowed values
    :param repeat_type: Repeat type to validate
    :return: True if valid, False otherwise
    """
    return repeat_type in ['daily', 'weekly', 'monthly']


def validate_reminder_time(reminder_time):
    """
    Validates if the reminder time is a positive integer
    :param reminder_time: Reminder time to validate
    :return: True if valid, False otherwise
    """
    return isinstance(reminder_time, int) and reminder_time > 0


def validate_recurrence_params(is_recurring, repeat_type, next_due_date):
    """
    Validates recurrence parameters
    :param is_recurring: Boolean indicating if task is recurring
    :param repeat_type: Type of recurrence (daily, weekly, monthly)
    :param next_due_date: Next due date for recurring task
    :return: True if valid, False otherwise
    """
    if is_recurring:
        if not repeat_type or not validate_repeat_type(repeat_type):
            return False
        if next_due_date and not validate_date_format(next_due_date):
            return False
    return True