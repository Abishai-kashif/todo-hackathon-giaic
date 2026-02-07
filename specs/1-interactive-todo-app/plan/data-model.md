# Data Model: Interactive In-Memory Console Todo Application

**Feature**: Interactive In-Memory Console Todo Application
**Created**: 2026-02-06
**Model Version**: 1.0

## Todo Item Entity

### Attributes

**id** (Primary Identifier)
- Type: Integer or String (UUID format)
- Constraints: Unique, Auto-generated on creation
- Description: Unique identifier for each todo item

**title** (Required)
- Type: String
- Constraints: Non-empty, Length 1-500 characters
- Description: The task description or title

**completed** (Required)
- Type: Boolean
- Constraints: True/False, Default False
- Description: Completion status of the todo item

**created_at** (Timestamp)
- Type: String (ISO 8601 format) or datetime object
- Constraints: Auto-populated on creation
- Description: Timestamp when the todo item was created

### Relationships
- None (standalone entity)

### Validation Rules
1. `id` must be unique within the collection
2. `title` must not be empty or whitespace-only
3. `completed` must be boolean value (defaults to False)
4. All fields are required (no null values allowed)

## Todo Collection

### Structure
- Type: In-memory list or dictionary
- Access: Index/key-based retrieval
- Lifetime: Application runtime only

### Operations
1. **Create**: Add new todo item to collection
   - Generate unique ID
   - Set completion status to False
   - Store with current timestamp

2. **Read**: Retrieve todo items from collection
   - Return all items for viewing
   - Return specific item by ID for operations

3. **Update**: Modify existing todo item
   - Update title only (ID and creation timestamp immutable)
   - Optionally update completion status

4. **Delete**: Remove todo item from collection
   - Remove by ID
   - Verify existence before deletion

5. **Query**: Search/filter operations
   - Find all completed items
   - Find all pending items
   - Count total items

## State Transitions

### Completion Status
- Initial state: `completed = False`
- Transition to: `completed = True` (via mark complete operation)
- No reverse transition (completed items remain completed)

## Data Integrity Rules

1. **Uniqueness**: No two todos may have the same ID
2. **Completeness**: All required fields must be present
3. **Consistency**: Data types must match defined schema
4. **Durability**: Within application lifetime (not persisted beyond runtime)

## Access Patterns

1. **Sequential Read**: Display all todos in list format
2. **Random Access**: Retrieve specific todo by ID
3. **Bulk Operations**: View all todos, mark all as complete (if implemented)
4. **Filtered Access**: View completed vs pending items separately

## Performance Characteristics

- **Storage**: In-memory only, limited by available RAM
- **Access Speed**: O(1) for ID-based access, O(n) for searches
- **Capacity**: Limited by system memory (no explicit limit imposed)
- **Concurrency**: Single-threaded access (console application)