#!/usr/bin/env python3
"""
DecodeLabs Internship Project 1: To-Do List
A simple task management system using Python lists
"""

class ToDoList:
    def __init__(self):
        """Initialize the To-Do List with an empty list"""
        self.tasks = []
        self.task_id_counter = 1
    
    def add_task(self, task_description):
        """
        Add a new task to the list
        Args: task_description (str): Description of the task to add
        """
        if not task_description.strip():
            print("Error: Task description cannot be empty!")
            return False
        
        task = {
            'id': self.task_id_counter,
            'description': task_description.strip(),
            'completed': False
        }
        
        self.tasks.append(task)
        self.task_id_counter += 1
        print(f"✓ Task added: '{task_description}'")
        return True
    
    def view_tasks(self):
        """Display all tasks in the list"""
        if not self.tasks:
            print("No tasks found. Your to-do list is empty!")
            return
        
        print("\n" + "="*50)
        print("YOUR TO-DO LIST")
        print("="*50)
        
        for i, task in enumerate(self.tasks, 1):
            status = "✓" if task['completed'] else "○"
            print(f"{i}. [{status}] {task['description']}")
        
        print("="*50)
        print(f"Total tasks: {len(self.tasks)}")
    
    def mark_completed(self, task_number):
        """
        Mark a task as completed
        Args: task_number (int): The task number to mark as completed
        """
        if 1 <= task_number <= len(self.tasks):
            self.tasks[task_number - 1]['completed'] = True
            task_desc = self.tasks[task_number - 1]['description']
            print(f"✓ Task marked as completed: '{task_desc}'")
            return True
        else:
            print("Error: Invalid task number!")
            return False
    
    def remove_task(self, task_number):
        """
        Remove a task from the list
        Args: task_number (int): The task number to remove
        """
        if 1 <= task_number <= len(self.tasks):
            removed_task = self.tasks.pop(task_number - 1)
            print(f"✓ Task removed: '{removed_task['description']}'")
            return True
        else:
            print("Error: Invalid task number!")
            return False
    
    def clear_all(self):
        """Clear all tasks from the list"""
        if self.tasks:
            self.tasks.clear()
            print("✓ All tasks cleared!")
        else:
            print("No tasks to clear!")


def display_menu():
    """Display the main menu options"""
    print("\n" + "="*40)
    print("DECODELABS TO-DO LIST MANAGER")
    print("="*40)
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. Mark task as completed")
    print("4. Remove a task")
    print("5. Clear all tasks")
    print("6. Exit")
    print("="*40)


def main():
    """Main program function"""
    todo_list = ToDoList()
    
    print("Welcome to DecodeLabs To-Do List Manager!")
    print("Your personal task management system starts here!")
    
    while True:
        display_menu()
        
        try:
            choice = input("Enter your choice (1-6): ").strip()
            
            if choice == '1':
                # Add task
                task = input("Enter task description: ").strip()
                todo_list.add_task(task)
            
            elif choice == '2':
                # View tasks
                todo_list.view_tasks()
            
            elif choice == '3':
                # Mark task as completed
                todo_list.view_tasks()
                if todo_list.tasks:
                    try:
                        task_num = int(input("Enter task number to mark as completed: "))
                        todo_list.mark_completed(task_num)
                    except ValueError:
                        print("Error: Please enter a valid number!")
            
            elif choice == '4':
                # Remove task
                todo_list.view_tasks()
                if todo_list.tasks:
                    try:
                        task_num = int(input("Enter task number to remove: "))
                        todo_list.remove_task(task_num)
                    except ValueError:
                        print("Error: Please enter a valid number!")
            
            elif choice == '5':
                # Clear all tasks
                confirm = input("Are you sure you want to clear all tasks? (yes/no): ").lower()
                if confirm == 'yes':
                    todo_list.clear_all()
                else:
                    print("Operation cancelled.")
            
            elif choice == '6':
                # Exit
                print("\nThank you for using DecodeLabs To-Do List Manager!")
                print("Keep up the great work on your projects!")
                break
            
            else:
                print("Error: Invalid choice! Please enter a number between 1 and 6.")
        
        except KeyboardInterrupt:
            print("\n\nProgram interrupted. Goodbye!")
            break
        except Exception as e:
            print(f"An error occurred: {e}")


if __name__ == "__main__":
    main()
