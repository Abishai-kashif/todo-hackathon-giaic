# Quickstart Guide: Interactive In-Memory Console Todo Application

**Feature**: Interactive In-Memory Console Todo Application
**Created**: 2026-02-06

## Prerequisites

- Python 3.13 or higher installed
- Command-line access (Terminal on macOS/Linux, Command Prompt or PowerShell on Windows)

## Installation & Setup

### 1. Environment Setup
```bash
# Verify Python version
python --version
# Should show Python 3.13.x or higher

# Clone or download the repository (if applicable)
# For this project, we'll create the file directly
```

### 2. Create the Application File
Create a file named `main.py` with the implementation based on the design specifications.

## Running the Application

### 1. Execute the Application
```bash
python main.py
```

### 2. Application Flow
1. Application starts and displays the main menu
2. User selects operations using numbers 1-6
3. Application performs requested operation
4. Application returns to main menu
5. Repeat until user selects option 6 to exit

## Basic Usage

### Adding a Todo
1. Select option `1` from the main menu
2. Enter your todo description when prompted
3. Press Enter to save
4. Application confirms the addition with the new item's ID

### Viewing Todos
1. Select option `2` from the main menu
2. All todos are displayed with their ID and completion status
3. Application returns to main menu

### Updating a Todo
1. Select option `3` from the main menu
2. Enter the ID of the todo you want to update
3. Enter the new description
4. Application confirms the update

### Deleting a Todo
1. Select option `4` from the main menu
2. Enter the ID of the todo you want to delete
3. Application confirms the deletion

### Marking a Todo as Completed
1. Select option `5` from the main menu
2. Enter the ID of the todo you want to mark as completed
3. Application confirms the completion

### Exiting the Application
1. Select option `6` from the main menu
2. Application terminates gracefully

## Example Session

```
=== Todo Application ===
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Todo as Completed
6. Exit
Choose an option (1-6): 1
Enter todo description: Buy groceries
Todo added successfully with ID: 1

=== Todo Application ===
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Todo as Completed
6. Exit
Choose an option (1-6): 1
Enter todo description: Walk the dog
Todo added successfully with ID: 2

=== Todo Application ===
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Todo as Completed
6. Exit
Choose an option (1-6): 2
Todo List:
[ ] 1. Buy groceries
[ ] 2. Walk the dog

=== Todo Application ===
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Todo as Completed
6. Exit
Choose an option (1-6): 5
Enter todo ID to mark as completed: 1
Todo 1 marked as completed successfully

=== Todo Application ===
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Todo as Completed
6. Exit
Choose an option (1-6): 2
Todo List:
[X] 1. Buy groceries
[ ] 2. Walk the dog

=== Todo Application ===
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Todo as Completed
6. Exit
Choose an option (1-6): 6
Goodbye!
```

## Troubleshooting

### Common Issues

**Issue**: Application crashes when entering invalid input
**Solution**: The application should handle invalid inputs gracefully. If crashes occur, verify that the input validation is properly implemented.

**Issue**: Menu doesn't appear after running
**Solution**: Verify that `python main.py` command is run from the correct directory where the file exists.

**Issue**: Data disappears after exiting
**Solution**: This is expected behavior - the application stores data only in memory and does not persist data after closing.

## Development

### File Structure
```
project/
├── main.py          # Main application entry point
└── README.md        # Documentation (optional)
```

### Code Organization
The application should be organized with:
- Data structures for Todo items
- Functions for each operation (add, view, update, delete, mark complete)
- Input handling and validation functions
- Main application loop