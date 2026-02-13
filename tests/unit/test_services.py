import sys
import os
# Add the src directory to the path to allow imports
sys.path.append(os.path.join(os.path.dirname(__file__), '..', '..', 'src'))

import pytest
from models.task import Task
from services.search_service import SearchService
from services.filter_service import FilterService


class TestSearchService:
    def test_search_by_description(self):
        """Test searching tasks by description"""
        # Create test tasks
        task1 = Task(1, "Buy groceries", "pending", "high", "Personal")
        task2 = Task(2, "Finish report", "pending", "medium", "Work")
        task3 = Task(3, "Call mom", "completed", "low", "Personal")
        
        tasks = [task1, task2, task3]
        
        # Search for "groceries"
        results = SearchService.search_tasks(tasks, "groceries")
        assert len(results) == 1
        assert results[0].description == "Buy groceries"
        
    def test_search_by_category(self):
        """Test searching tasks by category"""
        # Create test tasks
        task1 = Task(1, "Buy groceries", "pending", "high", "Personal")
        task2 = Task(2, "Finish report", "pending", "medium", "Work")
        task3 = Task(3, "Call mom", "completed", "low", "Personal")
        
        tasks = [task1, task2, task3]
        
        # Search for "Work"
        results = SearchService.search_tasks(tasks, "Work")
        assert len(results) == 1
        assert results[0].category == "Work"
        
    def test_search_case_insensitive(self):
        """Test that search is case insensitive"""
        task1 = Task(1, "Buy Groceries", "pending", "high", "Personal")
        task2 = Task(2, "Finish report", "pending", "medium", "Work")
        
        tasks = [task1, task2]
        
        # Search for "groceries" in lowercase
        results = SearchService.search_tasks(tasks, "groceries")
        assert len(results) == 1
        assert results[0].description == "Buy Groceries"
        
    def test_empty_search_returns_all(self):
        """Test that empty search returns all tasks"""
        task1 = Task(1, "Buy groceries", "pending", "high", "Personal")
        task2 = Task(2, "Finish report", "pending", "medium", "Work")
        
        tasks = [task1, task2]
        
        results = SearchService.search_tasks(tasks, "")
        assert len(results) == 2
        
    def test_no_matches_returns_empty_list(self):
        """Test that search with no matches returns empty list"""
        task1 = Task(1, "Buy groceries", "pending", "high", "Personal")
        task2 = Task(2, "Finish report", "pending", "medium", "Work")
        
        tasks = [task1, task2]
        
        results = SearchService.search_tasks(tasks, "nonexistent")
        assert len(results) == 0


class TestFilterService:
    def test_filter_by_status(self):
        """Test filtering tasks by status"""
        task1 = Task(1, "Buy groceries", "pending", "high", "Personal")
        task2 = Task(2, "Finish report", "completed", "medium", "Work")
        task3 = Task(3, "Call mom", "pending", "low", "Personal")
        
        tasks = [task1, task2, task3]
        
        # Filter by pending status
        results = FilterService.filter_tasks(tasks, status="pending")
        assert len(results) == 2
        for task in results:
            assert task.status == "pending"
            
    def test_filter_by_priority(self):
        """Test filtering tasks by priority"""
        task1 = Task(1, "Buy groceries", "pending", "high", "Personal")
        task2 = Task(2, "Finish report", "completed", "medium", "Work")
        task3 = Task(3, "Call mom", "pending", "high", "Personal")
        
        tasks = [task1, task2, task3]
        
        # Filter by high priority
        results = FilterService.filter_tasks(tasks, priority="high")
        assert len(results) == 2
        for task in results:
            assert task.priority == "high"
            
    def test_filter_by_category(self):
        """Test filtering tasks by category"""
        task1 = Task(1, "Buy groceries", "pending", "high", "Personal")
        task2 = Task(2, "Finish report", "completed", "medium", "Work")
        task3 = Task(3, "Call mom", "pending", "low", "Personal")
        
        tasks = [task1, task2, task3]
        
        # Filter by Personal category
        results = FilterService.filter_tasks(tasks, category="Personal")
        assert len(results) == 2
        for task in results:
            assert task.category == "Personal"
            
    def test_combined_filters(self):
        """Test combining multiple filters"""
        task1 = Task(1, "Buy groceries", "pending", "high", "Personal")
        task2 = Task(2, "Finish report", "completed", "medium", "Work")
        task3 = Task(3, "Call mom", "pending", "high", "Personal")
        
        tasks = [task1, task2, task3]
        
        # Filter by pending status and high priority
        results = FilterService.filter_tasks(tasks, status="pending", priority="high")
        assert len(results) == 2
        for task in results:
            assert task.status == "pending" and task.priority == "high"
            
    def test_no_filters_returns_all(self):
        """Test that no filters returns all tasks"""
        task1 = Task(1, "Buy groceries", "pending", "high", "Personal")
        task2 = Task(2, "Finish report", "completed", "medium", "Work")
        
        tasks = [task1, task2]
        
        results = FilterService.filter_tasks(tasks)
        assert len(results) == 2


class TestSortService:
    def test_sort_by_priority(self):
        """Test sorting tasks by priority"""
        task1 = Task(1, "Low priority task", "pending", "low", "Personal")
        task2 = Task(2, "High priority task", "pending", "high", "Work")
        task3 = Task(3, "Medium priority task", "pending", "medium", "Personal")
        
        tasks = [task1, task2, task3]
        
        # Sort by priority (high to low by default)
        results = FilterService.sort_tasks(tasks, sort_by="priority")
        
        # High priority should come first
        assert results[0].priority == "high"
        assert results[1].priority == "medium"
        assert results[2].priority == "low"
        
    def test_sort_by_priority_reverse(self):
        """Test sorting tasks by priority in reverse order"""
        task1 = Task(1, "Low priority task", "pending", "low", "Personal")
        task2 = Task(2, "High priority task", "pending", "high", "Work")
        task3 = Task(3, "Medium priority task", "pending", "medium", "Personal")
        
        tasks = [task1, task2, task3]
        
        # Sort by priority in reverse (low to high)
        results = FilterService.sort_tasks(tasks, sort_by="priority", reverse=True)
        
        # Low priority should come first
        assert results[0].priority == "low"
        assert results[1].priority == "medium"
        assert results[2].priority == "high"
        
    def test_sort_by_description(self):
        """Test sorting tasks by description"""
        task1 = Task(3, "Zebra task", "pending", "low", "Personal")
        task2 = Task(1, "Apple task", "pending", "high", "Work")
        task3 = Task(2, "Mango task", "pending", "medium", "Personal")
        
        tasks = [task1, task2, task3]
        
        # Sort by description (A to Z)
        results = FilterService.sort_tasks(tasks, sort_by="description")
        
        # Should be in alphabetical order
        assert results[0].description == "Apple task"
        assert results[1].description == "Mango task"
        assert results[2].description == "Zebra task"
        
    def test_sort_by_id(self):
        """Test sorting tasks by ID"""
        task3 = Task(3, "Third task", "pending", "low", "Personal")
        task1 = Task(1, "First task", "pending", "high", "Work")
        task2 = Task(2, "Second task", "pending", "medium", "Personal")
        
        tasks = [task3, task1, task2]
        
        # Sort by ID
        results = FilterService.sort_tasks(tasks, sort_by="id")
        
        # Should be in ID order
        assert results[0].id == 1
        assert results[1].id == 2
        assert results[2].id == 3