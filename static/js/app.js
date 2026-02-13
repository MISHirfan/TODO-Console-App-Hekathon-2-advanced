// Client-side state management for filtering and sorting
class TaskStateManager {
    constructor() {
        this.filters = {
            status: '',
            priority: '',
            category: ''
        };
        this.sortBy = 'id';
        this.reverseOrder = false;
        this.searchQuery = '';
        
        this.loadStateFromUrl();
        this.setupEventListeners();
    }

    loadStateFromUrl() {
        const urlParams = new URLSearchParams(window.location.search);
        
        this.filters.status = urlParams.get('status') || '';
        this.filters.priority = urlParams.get('priority') || '';
        this.filters.category = urlParams.get('category') || '';
        this.sortBy = urlParams.get('sort_by') || 'id';
        this.reverseOrder = urlParams.get('reverse') === 'true';
        this.searchQuery = urlParams.get('search') || '';
        
        // Update UI elements to reflect current state
        this.updateFilterElements();
    }

    updateFilterElements() {
        document.getElementById('status-filter').value = this.filters.status;
        document.getElementById('priority-filter').value = this.filters.priority;
        document.getElementById('category-filter').value = this.filters.category;
        document.getElementById('sort-by').value = this.sortBy;
        document.querySelector('[name="reverse"]').checked = this.reverseOrder;
        document.querySelector('[name="search"]').value = this.searchQuery;
    }

    setupEventListeners() {
        // Add event listeners for filter changes
        document.getElementById('status-filter').addEventListener('change', () => {
            this.filters.status = document.getElementById('status-filter').value;
            this.applyFilters();
        });

        document.getElementById('priority-filter').addEventListener('change', () => {
            this.filters.priority = document.getElementById('priority-filter').value;
            this.applyFilters();
        });

        document.getElementById('category-filter').addEventListener('change', () => {
            this.filters.category = document.getElementById('category-filter').value;
            this.applyFilters();
        });

        document.getElementById('sort-by').addEventListener('change', () => {
            this.sortBy = document.getElementById('sort-by').value;
            this.applyFilters();
        });

        document.querySelector('[name="reverse"]').addEventListener('change', () => {
            this.reverseOrder = document.querySelector('[name="reverse"]').checked;
            this.applyFilters();
        });

        // Add debounced search
        const searchInput = document.querySelector('[name="search"]');
        let searchTimeout;
        searchInput.addEventListener('input', () => {
            clearTimeout(searchTimeout);
            searchTimeout = setTimeout(() => {
                this.searchQuery = searchInput.value;
                this.applyFilters();
            }, 300); // 300ms debounce
        });
    }

    applyFilters() {
        // Build query string
        const params = new URLSearchParams();
        if (this.filters.status) params.set('status', this.filters.status);
        if (this.filters.priority) params.set('priority', this.filters.priority);
        if (this.filters.category) params.set('category', this.filters.category);
        if (this.sortBy !== 'id') params.set('sort_by', this.sortBy);
        if (this.reverseOrder) params.set('reverse', 'true');
        if (this.searchQuery) params.set('search', this.searchQuery);

        // Reload page with new parameters
        window.location.search = params.toString();
    }
}

// Initialize the state manager when the page loads
document.addEventListener('DOMContentLoaded', function() {
    new TaskStateManager();
});

// Add interactive feedback for task items
document.querySelectorAll('.task-item').forEach(item => {
    // Add click effect
    item.addEventListener('click', function(e) {
        // Don't trigger if clicking on a button or form element
        if (e.target.tagName === 'BUTTON' || e.target.tagName === 'FORM' || e.target.tagName === 'INPUT') {
            return;
        }
        
        // Add temporary highlight effect
        this.style.transition = 'background-color 0.3s';
        this.style.backgroundColor = '#e3f2fd';
        
        setTimeout(() => {
            this.style.backgroundColor = '';
        }, 300);
    });
});

// Add keyboard navigation support
document.addEventListener('keydown', function(e) {
    // If user presses "/" key, focus on search input
    if (e.key === '/' && e.target.tagName !== 'INPUT') {
        e.preventDefault();
        const searchInput = document.querySelector('#search-input, [name="search"]');
        if (searchInput) {
            searchInput.focus();
        }
    }
});

// Add smooth scrolling for better UX
function scrollToElement(element) {
    element.scrollIntoView({
        behavior: 'smooth',
        block: 'nearest'
    });
}

// Toggle edit form visibility
function toggleEditForm(taskId) {
    const editForm = document.getElementById(`edit-form-${taskId}`);
    if (editForm.style.display === 'none' || editForm.style.display === '') {
        editForm.style.display = 'block';
    } else {
        editForm.style.display = 'none';
    }
}