"""
Simple test to verify the imports work correctly
"""
import sys
import os

# Add the parent directory to the Python path to import from src
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, parent_dir)

try:
    from src.services.task_service import TaskService
    from src.lib.utils import validate_date_format, validate_time_format, validate_repeat_type, validate_reminder_time
    print("SUCCESS: All imports work correctly!")
    
    # Test creating a TaskService instance
    service = TaskService()
    print("SUCCESS: TaskService instantiated successfully!")
    print("The TODO App is ready to use with the menu interface.")
    
except ImportError as e:
    print(f"IMPORT ERROR: {e}")
except Exception as e:
    print(f"OTHER ERROR: {e}")