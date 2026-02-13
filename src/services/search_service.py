"""
Search service for task searching functionality
"""

class SearchService:
    @staticmethod
    def search_tasks(tasks, query):
        """
        Search tasks by description or category
        
        Args:
            tasks (list): List of task objects to search through
            query (str): Search query string
            
        Returns:
            list: List of tasks matching the query
        """
        if not query:
            return tasks
            
        query_lower = query.lower().strip()
        results = []
        
        for task in tasks:
            # Check if query matches description or category
            if (query_lower in task.description.lower() or 
                (task.category and query_lower in task.category.lower())):
                results.append(task)
                
        return results