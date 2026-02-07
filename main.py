#!/usr/bin/env python3
"""
Interactive In-Memory Console Todo Application

An interactive terminal program that allows users to manage todo items
through a menu-driven interface. All data is stored in memory only.
"""

import sys
from datetime import datetime
from typing import Optional, Dict, List


# ===========================
# Constants and Configuration
# ===========================

TODO_LIST: List[Dict] = []  # Global in-memory storage for todos
NEXT_ID: int = 1  # Counter for generating unique IDs


# ===========================
# Data Model
# ===========================

class TodoItem:
    """Represents a single todo item with ID, title, completion status, and creation timestamp."""

    def __init__(self, todo_id: int, title: str, completed: bool = False):
        self.id = todo_id
        self.title = title
        self.completed = completed
        self.created_at = datetime.now().isoformat()


# ===========================
# Utility Functions
# ===========================

def generate_unique_id() -> int:
    """Generate a unique ID for a new todo item."""
    global NEXT_ID
    new_id = NEXT_ID
    NEXT_ID += 1
    return new_id


def find_todo_by_id(todo_id: int) -> Optional[TodoItem]:
    """Find a todo item by its ID."""
    for todo in TODO_LIST:
        if todo.id == todo_id:
            return todo
    return None


def validate_title(title: str) -> tuple[bool, str]:
    """Validate todo title and return (is_valid, error_message)."""
    if not title or not title.strip():
        return False, "Todo description cannot be empty"
    if len(title.strip()) > 500:
        return False, "Todo description is too long (max 500 characters)"
    return True, ""


def sanitize_input(input_str: str) -> str:
    """Sanitize user input by stripping whitespace."""
    return input_str.strip()


def get_integer_input(prompt: str) -> Optional[int]:
    """Get integer input from user with validation."""
    try:
        user_input = input(prompt)
        return int(user_input)
    except ValueError:
        return None


# ===========================
# Core Todo Operations
# ===========================

def add_todo(title: str) -> tuple[bool, str, Optional[int]]:
    """
    Add a new todo item.

    Args:
        title: The title/description of the todo

    Returns:
        Tuple of (success, message, todo_id)
    """
    is_valid, error_msg = validate_title(title)
    if not is_valid:
        return False, error_msg, None

    sanitized_title = sanitize_input(title)
    new_id = generate_unique_id()
    new_todo = TodoItem(new_id, sanitized_title, completed=False)
    TODO_LIST.append(new_todo)

    return True, f"Todo added successfully with ID: {new_id}", new_id


def view_todos() -> List[TodoItem]:
    """Return all todo items in the list."""
    return TODO_LIST


def update_todo(todo_id: int, new_title: str) -> tuple[bool, str]:
    """
    Update an existing todo item's title.

    Args:
        todo_id: The ID of the todo to update
        new_title: The new title for the todo

    Returns:
        Tuple of (success, message)
    """
    todo = find_todo_by_id(todo_id)
    if not todo:
        return False, f"Error: Todo with ID {todo_id} not found"

    is_valid, error_msg = validate_title(new_title)
    if not is_valid:
        return False, error_msg

    todo.title = sanitize_input(new_title)
    return True, f"Todo {todo_id} updated successfully"


def delete_todo(todo_id: int) -> tuple[bool, str]:
    """
    Delete a todo item by ID.

    Args:
        todo_id: The ID of the todo to delete

    Returns:
        Tuple of (success, message)
    """
    global TODO_LIST
    todo = find_todo_by_id(todo_id)
    if not todo:
        return False, f"Error: Todo with ID {todo_id} not found"

    TODO_LIST = [t for t in TODO_LIST if t.id != todo_id]
    return True, f"Todo {todo_id} deleted successfully"


def mark_completed(todo_id: int) -> tuple[bool, str]:
    """
    Mark a todo item as completed.

    Args:
        todo_id: The ID of the todo to mark as completed

    Returns:
        Tuple of (success, message)
    """
    todo = find_todo_by_id(todo_id)
    if not todo:
        return False, f"Error: Todo with ID {todo_id} not found"

    todo.completed = True
    return True, f"Todo {todo_id} marked as completed"


# ===========================
# Console Interface
# ===========================

def display_menu():
    """Display the main menu."""
    print("\n=== Todo Application ===")
    print("1. Add Todo")
    print("2. View Todos")
    print("3. Update Todo")
    print("4. Delete Todo")
    print("5. Mark Todo as Completed")
    print("6. Exit")
    print("Choose an option (1-6): ", end="")


def handle_add_todo():
    """Handle adding a new todo."""
    title = input("Enter todo description: ")
    success, message, todo_id = add_todo(title)

    if success:
        print(message)
    else:
        print(message)


def handle_view_todos():
    """Handle viewing all todos."""
    todos = view_todos()

    if not todos:
        print("\nTodo List:")
        print("(No todos found)")
    else:
        print("\nTodo List:")
        for todo in todos:
            status = "[X]" if todo.completed else "[ ]"
            print(f"{status} {todo.id}. {todo.title}")


def handle_update_todo():
    """Handle updating an existing todo."""
    todo_id = get_integer_input("Enter todo ID to update: ")
    if todo_id is None:
        print("Error: Invalid ID format")
        return

    # Check if todo exists
    todo = find_todo_by_id(todo_id)
    if not todo:
        print(f"Error: Todo with ID {todo_id} not found")
        return

    new_title = input("Enter new description: ")
    success, message = update_todo(todo_id, new_title)
    print(message)


def handle_delete_todo():
    """Handle deleting a todo."""
    todo_id = get_integer_input("Enter todo ID to delete: ")
    if todo_id is None:
        print("Error: Invalid ID format")
        return

    success, message = delete_todo(todo_id)
    print(message)


def handle_mark_completed():
    """Handle marking a todo as completed."""
    todo_id = get_integer_input("Enter todo ID to mark as completed: ")
    if todo_id is None:
        print("Error: Invalid ID format")
        return

    success, message = mark_completed(todo_id)
    print(message)


def handle_exit():
    """Handle application exit."""
    print("Goodbye!")
    sys.exit(0)


def handle_invalid_menu_selection():
    """Handle invalid menu selections."""
    print("Invalid option. Please choose 1-6.")


def main():
    """Main application loop."""
    while True:
        try:
            display_menu()
            choice = get_integer_input("")

            if choice == 1:
                handle_add_todo()
            elif choice == 2:
                handle_view_todos()
            elif choice == 3:
                handle_update_todo()
            elif choice == 4:
                handle_delete_todo()
            elif choice == 5:
                handle_mark_completed()
            elif choice == 6:
                handle_exit()
            else:
                handle_invalid_menu_selection()

        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            sys.exit(0)
        except Exception as e:
            print(f"An unexpected error occurred: {str(e)}")
            print("Please try again.")


if __name__ == "__main__":
    main()