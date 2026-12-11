# Import functions from task_manager.task_utils package
None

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

        elif choice == "2":
         print("2. Mark Task as Complete")
            # None
        elif choice == "3":
         print("3. View Pending Tasks")
            # None
        elif choice == "4":
         print("4. View Progress")
            # None
        elif choice == "5":
            print("Exiting the program...")
            break
        else:
            print("Invalid choice. Please try again.")
        
if __name__ == "__main__":
    main()