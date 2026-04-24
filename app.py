#!/usr/bin/env python3
"""
DecodeLabs Project 1: To-Do List
Clean, professional implementation
"""

def main():
    """Main function for the To-Do List application"""
    tasks = []
    
    print("=== DECODELABS TO-DO LIST ===")
    print("Welcome to your task manager!")
    print("============================")
    
    while True:
        print("\nMENU:")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit")
        
        choice = input("\nSelect an option (1-3): ").strip()
        
        if choice == '1':
            task = input("Enter the task: ").strip()
            if task:
                tasks.append(task)
                print(f"✓ Task added: '{task}'")
            else:
                print("Error: Task cannot be empty!")
        
        elif choice == '2':
            print("\n--- YOUR TASKS ---")
            if not tasks:
                print("No tasks found. List is empty.")
            else:
                for index, task in enumerate(tasks, start=1):
                    print(f"{index}. {task}")
                print(f"\nTotal tasks: {len(tasks)}")
            print("-------------------")
        
        elif choice == '3':
            print("\nThank you for using DecodeLabs To-Do List!")
            print("Project completed successfully!")
            break
        
        else:
            print("Invalid option. Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()