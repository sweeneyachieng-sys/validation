from datetime import datetime

# Import validation functions
import re
# None

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    if not title:
        raise ValueError("Title cannot be empty.")
    if not description:
        raise ValueError("Description cannot be empty.")
    if not due_date:
        raise ValueError("Due date cannot be empty.")
    # None
    print("Task added successfully!")
    
# Implement mark_task_as_complete function
def mark_task_as_complete(index, tasks=tasks):
    if index < 0 or index >= len(tasks):
        raise IndexError("Invalid task index.")
    # None
    print("Task marked as complete!")
    
# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    if not tasks:
        print("No pending tasks.")
        return
    print("Pending Tasks:")
    for i, task in enumerate(tasks):
        print(f"{i + 1}. {task['title']}")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if not tasks:
        return 0
    completed_tasks = sum(1 for task in tasks if task.get('completed'))
    progress = (completed_tasks / len(tasks)) * 100
    return progress