from task_manager.validation import (
    validate_due_date,
    validate_task_description,
    validate_task_title,
)

# Define tasks list
tasks = []

# Implement add_task function
def add_task(title, description, due_date):
    validate_task_title(title)
    validate_task_description(description)
    validate_due_date(due_date)
    tasks.append(
        {
            "title": title,
            "description": description,
            "due_date": due_date,
            "completed": False,
        }
    )
    print("Task added successfully!")

# Implement mark_task_as_complete function
def mark_task_as_complete(task_id, tasks=tasks):
    if task_id < 1 or task_id > len(tasks):
        raise IndexError("Invalid task ID.")
    tasks[task_id - 1]["completed"] = True
    print("Task marked as complete!")

# Implement view_pending_tasks function
def view_pending_tasks(tasks=tasks):
    pending_tasks = [
        (task_id, task)
        for task_id, task in enumerate(tasks, start=1)
        if not task.get("completed", False)
    ]
    if not pending_tasks:
        print("No pending tasks.")
        return
    print("Pending Tasks:")
    for task_id, task in pending_tasks:
        print(f"{task_id}. {task['title']} (due {task['due_date']})")

# Implement calculate_progress function
def calculate_progress(tasks=tasks):
    if not tasks:
        return 0
    completed_tasks = sum(1 for task in tasks if task.get('completed'))
    progress = (completed_tasks / len(tasks)) * 100
    return progress
