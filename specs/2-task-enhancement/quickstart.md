# Quickstart Guide: Task Enhancement - Priorities, Categories, Search & Sort

**Feature**: Task Enhancement - Priorities, Categories, Search & Sort
**Date**: 2026-02-09

## Getting Started

This guide will help you set up and start using the enhanced task management features including priorities, categories, search, filtering, and sorting.

## Prerequisites

- Python 3.8 or higher
- pip package manager
- Modern web browser

## Setup

1. Clone or navigate to your task management application directory:
   ```
   cd D:\hekathon-2-TODO
   ```

2. Install required dependencies (if any new ones were added):
   ```
   pip install -r requirements.txt
   ```

3. Start the application:
   ```
   python src/main.py
   ```

4. Open your browser and navigate to `http://localhost:5000` (or the port specified)

## Using Enhanced Features

### Setting Task Priority

1. When creating a new task or editing an existing one, you'll see a priority selection dropdown
2. Choose from High, Medium, or Low priority levels
3. The task will display with a visual indicator (color or icon) representing its priority level

### Adding Categories/Tags

1. When creating or editing a task, you'll see a category input field
2. Select from existing categories or create a new one (e.g., Work, Home, Study)
3. Tasks will display their assigned category for easy visual grouping

### Searching Tasks

1. Use the search bar at the top of the task list
2. Type any text that might appear in task titles or descriptions
3. The task list will automatically filter to show matching results

### Filtering Tasks

1. Use the filter controls to narrow down your task list:
   - Status: Show only completed or pending tasks
   - Priority: Filter by high, medium, or low priority tasks
   - Category: Show tasks belonging to specific categories
2. Multiple filters can be applied simultaneously

### Sorting Tasks

1. Use the sorting controls to reorder your tasks:
   - Due Date: Arrange by upcoming deadlines
   - Priority: Organize with highest priority first
   - Alphabetical: Sort by title A-Z
2. The task list will update immediately to reflect your chosen sorting method

## API Endpoints (for developers)

- `GET /tasks` - Retrieve all tasks with optional query parameters for filtering and sorting
- `POST /tasks` - Create a new task with priority and category
- `PUT /tasks/<id>` - Update an existing task's details, priority, or category
- `GET /tasks/search?q=<query>` - Search tasks by title or description

## Troubleshooting

- If new UI elements don't appear, refresh your browser or clear cache
- If filtering/sorting isn't working, ensure JavaScript is enabled in your browser
- If you encounter errors saving tasks with priority/category, check that values match allowed options