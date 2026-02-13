"""
Web application for the Enhanced Todo Application
"""
import sys
import os
# Add the project root directory to the Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from flask import Flask, render_template, request, redirect, url_for
from src.services.task_service import TaskService
from src.services.search_service import SearchService
from src.services.filter_service import FilterService
from datetime import datetime

# Define the template folder relative to this file
template_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'templates')
app = Flask(__name__, template_folder=template_dir)
task_service = TaskService()


@app.route('/')
def index():
    """Display the main todo list page"""
    # Get filter and sort parameters from query string
    status_filter = request.args.get('status', '')
    priority_filter = request.args.get('priority', '')
    category_filter = request.args.get('category', '')
    sort_by = request.args.get('sort_by', 'id')
    search_query = request.args.get('search', '')

    # Get all tasks
    tasks = task_service.list_tasks()

    # Apply search if query exists
    if search_query:
        tasks = SearchService.search_tasks(tasks, search_query)

    # Apply additional filters
    if status_filter or priority_filter or category_filter:
        tasks = FilterService.filter_tasks(
            tasks,
            status=status_filter if status_filter else None,
            priority=priority_filter if priority_filter else None,
            category=category_filter if category_filter else None
        )

    # Apply sorting
    reverse_sort = request.args.get('reverse', 'false') == 'true'
    tasks = FilterService.sort_tasks(tasks, sort_by=sort_by, reverse=reverse_sort)

    # Get unique categories for the filter dropdown
    all_categories = list(set(task.category for task in task_service.list_tasks() if task.category))

    return render_template(
        'index.html',
        tasks=tasks,
        status_filter=status_filter,
        priority_filter=priority_filter,
        category_filter=category_filter,
        sort_by=sort_by,
        search_query=search_query,
        all_categories=all_categories
    )


@app.route('/add', methods=['POST'])
def add_task():
    """Add a new task"""
    description = request.form.get('description', '').strip()
    priority = request.form.get('priority', 'medium')
    category = request.form.get('category', '').strip()
    due_date_str = request.form.get('due_date', '').strip()
    
    due_date = None
    if due_date_str:
        try:
            due_date = datetime.fromisoformat(due_date_str.replace('Z', '+00:00'))
        except ValueError:
            # If parsing fails, we'll store it as a string
            due_date = due_date_str
    
    if description:
        task_service.add_task(description, priority, category, due_date)
    
    return redirect(url_for('index'))


@app.route('/update_status/<int:task_id>', methods=['POST'])
def update_task_status(task_id):
    """Toggle task status between pending and completed"""
    task = task_service.storage.get_task_by_id(task_id)
    if task:
        new_status = 'completed' if task.status == 'pending' else 'pending'
        task_service.update_task_status(task_id, new_status)
    
    # Redirect back to the same page with current filters
    return redirect(request.referrer or url_for('index'))


@app.route('/edit/<int:task_id>', methods=['POST'])
def edit_task(task_id):
    """Edit task details"""
    description = request.form.get('description', '').strip()
    priority = request.form.get('priority', 'medium')
    category = request.form.get('category', '').strip()
    due_date_str = request.form.get('due_date', '').strip()
    
    due_date = None
    if due_date_str:
        try:
            due_date = datetime.fromisoformat(due_date_str.replace('Z', '+00:00'))
        except ValueError:
            due_date = due_date_str
    
    if description:
        task_service.update_task(
            task_id,
            description=description,
            priority=priority,
            category=category,
            due_date=due_date
        )
    
    return redirect(url_for('index'))


@app.route('/delete/<int:task_id>', methods=['POST'])
def delete_task(task_id):
    """Delete a task"""
    task_service.delete_task(task_id)
    return redirect(url_for('index'))


if __name__ == '__main__':
    # Create templates directory if it doesn't exist
    templates_dir = os.path.join(os.path.dirname(__file__), 'templates')
    os.makedirs(templates_dir, exist_ok=True)
    
    app.run(debug=True, host='0.0.0.0', port=5000)