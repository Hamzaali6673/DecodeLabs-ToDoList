#!/usr/bin/env python3
"""
DecodeLabs Internship Project 1: Simple To-Do List
Core Requirements: Add tasks to a list and view them
Focus: Lists (append & print loops)
"""

def main():
    # Initialize an empty list to store tasks
    todo_list = []
    
    print("=== DECODELABS TO-DO LIST PROJECT 1 ===")
    print("Welcome to your personal task manager!")
    print("=====================================\n")
    
    while True:
        print("\nMENU:")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Exit")
        
        choice = input("\nEnter your choice (1-3): ").strip()
        
        if choice == '1':
            # Add task to the list
            task = input("Enter your task: ").strip()
            if task:  # Make sure task is not empty
                todo_list.append(task)
                print(f"✓ Task added: '{task}'")
            else:
                print("Error: Task cannot be empty!")
        
        elif choice == '2':
            # View all tasks in the list
            print("\n=== YOUR TO-DO LIST ===")
            if todo_list:
                print("All your tasks:")
                for i, task in enumerate(todo_list, 1):
                    print(f"{i}. {task}")
                print(f"\nTotal tasks: {len(todo_list)}")
            else:
                print("No tasks found. Your list is empty!")
            print("========================")
        
        elif choice == '3':
            print("\nThank you for using DecodeLabs To-Do List!")
            print("Project 1 completed successfully!")
            break
        
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")

if __name__ == "__main__":
    main()
