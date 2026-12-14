# Import functions and task storage from the task_manager package
from task_manager.task_utils import (
    add_task,
    calculate_progress,
    mark_task_as_complete,
    tasks,
    view_pending_tasks,
)

# Define the main function
def main():
    while True:
        print("Task Management System")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            print("1. Add Task")
            try:
                add_task(
                    title=input("Enter task title: "),
                    description=input("Enter task description: "),
                    due_date=input("Enter due date (YYYY-MM-DD): "),
                )
            except ValueError as error:
                print(f"Could not add task: {error}")

        elif choice == "2":
            print("2. Mark Task as Complete")
            try:
                task_id = int(input("Enter task ID: "))
                mark_task_as_complete(task_id=task_id)
            except ValueError as error:
                print(f"Could not mark task as complete: {error}")
            except IndexError as error:
                print(error)

        elif choice == "3":
            print("3. View Pending Tasks")
            view_pending_tasks(tasks=tasks)

        elif choice == "4":
            print("4. View Progress")
            print(f"Progress: {calculate_progress(tasks=tasks):.0f}%")

        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")
        
if __name__ == "__main__":
    main()