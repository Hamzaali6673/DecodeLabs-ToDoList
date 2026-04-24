#!/usr/bin/env python3
"""
Test script to verify To-Do List functionality
"""

def test_todo_list():
    # Initialize an empty list to store tasks
    todo_list = []
    
    print("=== TESTING TO-DO LIST ===")
    
    # Add first task
    task1 = "Finish Python assignment"
    todo_list.append(task1)
    print(f"Added: {task1}")
    print(f"List after adding task 1: {todo_list}")
    print(f"List length: {len(todo_list)}")
    
    # Add second task
    task2 = "Study for exam"
    todo_list.append(task2)
    print(f"Added: {task2}")
    print(f"List after adding task 2: {todo_list}")
    print(f"List length: {len(todo_list)}")
    
    # View all tasks
    print("\n=== VIEWING ALL TASKS ===")
    if todo_list:
        print("All your tasks:")
        for i, task in enumerate(todo_list, 1):
            print(f"{i}. {task}")
        print(f"\nTotal tasks: {len(todo_list)}")
    else:
        print("No tasks found. Your list is empty!")

if __name__ == "__main__":
    test_todo_list()
