# Console Interface Contract: Interactive In-Memory Console Todo Application

**Feature**: Interactive In-Memory Console Todo Application
**Contract Version**: 1.0
**Created**: 2026-02-06

## Overview

This document defines the console interface contract for the interactive todo application. It specifies the menu structure, input/output formats, and interaction patterns.

## Entry Point

### Application Launch
- **Command**: `python main.py`
- **Expected Behavior**:
  - Application starts and displays main menu
  - Enters continuous loop awaiting user input
  - Continues running until user selects exit option
- **Standard Output**: Main menu display
- **Standard Error**: Error messages (if exceptions occur)

## Menu Interface

### Main Menu Display
```
=== Todo Application ===
1. Add Todo
2. View Todos
3. Update Todo
4. Delete Todo
5. Mark Todo as Completed
6. Exit
Choose an option (1-6):
```

### Menu Options

#### Option 1: Add Todo
- **Input**: User selects "1" then presses Enter
- **Sub-flow**:
  1. Prompt: "Enter todo description: "
  2. User enters description text
  3. System validates input
  4. System creates new todo item
  5. Confirmation message displayed
  6. Return to main menu
- **Success Response**: "Todo added successfully with ID: {id}"
- **Error Responses**:
  - "Error: Todo description cannot be empty" (on validation failure)
  - Return to main menu after error message

#### Option 2: View Todos
- **Input**: User selects "2" then presses Enter
- **Processing**: Retrieve all todos from memory
- **Success Response**:
```
Todo List:
[ ] 1. First todo item
[X] 2. Completed todo item
[ ] 3. Another todo item
(No todos found if empty)
```
- **State Indicators**:
  - `[ ]` - Not completed
  - `[X]` - Completed
- **Return**: Back to main menu after displaying todos

#### Option 3: Update Todo
- **Input**: User selects "3" then presses Enter
- **Sub-flow**:
  1. Prompt: "Enter todo ID to update: "
  2. User enters numeric ID
  3. Prompt: "Enter new description: "
  4. User enters new description
  5. System validates ID exists and description is not empty
  6. System updates todo
  7. Confirmation message displayed
  8. Return to main menu
- **Success Response**: "Todo {id} updated successfully"
- **Error Responses**:
  - "Error: Todo with ID {id} not found" (on invalid ID)
  - "Error: Todo description cannot be empty" (on validation failure)
  - Return to main menu after error message

#### Option 4: Delete Todo
- **Input**: User selects "4" then presses Enter
- **Sub-flow**:
  1. Prompt: "Enter todo ID to delete: "
  2. User enters numeric ID
  3. System validates ID exists
  4. System removes todo from memory
  5. Confirmation message displayed
  6. Return to main menu
- **Success Response**: "Todo {id} deleted successfully"
- **Error Response**: "Error: Todo with ID {id} not found"
- **Return**: Back to main menu after operation

#### Option 5: Mark Todo as Completed
- **Input**: User selects "5" then presses Enter
- **Sub-flow**:
  1. Prompt: "Enter todo ID to mark as completed: "
  2. User enters numeric ID
  3. System validates ID exists
  4. System updates completion status to True
  5. Confirmation message displayed
  6. Return to main menu
- **Success Response**: "Todo {id} marked as completed"
- **Error Response**: "Error: Todo with ID {id} not found"
- **Return**: Back to main menu after operation

#### Option 6: Exit
- **Input**: User selects "6" then presses Enter
- **Processing**: Terminate application gracefully
- **Success Response**: "Goodbye!"
- **Exit Code**: 0 (normal termination)

## Input Validation

### Menu Selection Validation
- **Acceptable Values**: Integers 1-6 only
- **Invalid Input Response**:
  - Display: "Invalid option. Please choose 1-6."
  - Return to main menu display without processing

### ID Validation
- **Format**: Positive integers only
- **Range**: Must exist in current todo collection
- **Invalid Input Response**:
  - Display appropriate error message
  - Return to main menu

### Text Input Validation
- **Minimum Length**: 1 character (after trimming whitespace)
- **Maximum Length**: 500 characters
- **Invalid Input Response**:
  - Display: "Error: {specific validation error}"
  - Return to main menu

## Error Handling Contract

### Application-Level Errors
- **Exception Handling**: Catch all exceptions to prevent application crash
- **Error Messages**: Display user-friendly messages without technical details
- **Recovery**: Return to main menu after error display

### User Input Errors
- **Validation Failures**: Display specific error message and return to menu
- **Invalid Format**: Handle gracefully without application termination
- **Non-Existing References**: Check before operations and handle appropriately

## Session Behavior

### Data Persistence
- **Scope**: Application runtime only
- **Lifetime**: Until application terminates
- **Reset**: Data cleared on application restart

### Concurrent Access
- **Support**: Single-user session only
- **Locking**: Not applicable (single-threaded console application)

## Output Format Specifications

### List Display Format
```
[{status}] {id}. {title}
```
Where:
- `{status}` is `[ ]` (not completed) or `[X]` (completed)
- `{id}` is the numeric identifier
- `{title}` is the todo description

### Confirmation Messages
- Format: "{Operation} {entity} {id} {result}"
- Example: "Todo 3 updated successfully"

### Error Messages
- Format: "Error: {descriptive message}"
- Must be prefixed with "Error: "

## Exit Conditions

### Normal Exit
- User selects option 6
- Application displays farewell message
- Exits with code 0

### Exception Exit
- Only if unrecoverable system error occurs
- Attempts graceful shutdown if possible
- May exit with non-zero code in rare cases