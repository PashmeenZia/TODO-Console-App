# Data Model: Todo CLI Application

## Phase 1 Output

### Task Entity

#### Attributes
- **id** (string): Unique identifier for the task (auto-generated)
- **title** (string): Task title (required, max 200 characters)
- **description** (string): Task description (optional, max 1000 characters)
- **completed** (boolean): Completion status (default: false)
- **created_at** (datetime): Timestamp when task was created (auto-generated)

#### Relationships
- Part of a TaskList collection

#### Validation Rules
- Title cannot be empty or whitespace-only
- Title must be 200 characters or less
- Description must be 1000 characters or less

### TaskList Entity

#### Attributes
- **tasks** (dictionary): Collection of Task objects keyed by ID

#### Operations
- **add_task(title, description)**: Creates and adds a new task
- **get_task(task_id)**: Retrieves a task by ID
- **get_all_tasks()**: Returns all tasks
- **update_task(task_id, title, description)**: Updates task details
- **delete_task(task_id)**: Removes a task by ID
- **toggle_task_status(task_id)**: Toggles completion status

## Data Flow

### Creation
1. User provides title and description
2. System generates unique ID
3. Task object is created with provided data
4. Task is added to TaskList collection

### Retrieval
1. User requests to view tasks
2. System retrieves all tasks from TaskList
3. Tasks are formatted for display

### Update
1. User provides task ID and new data
2. System validates input
3. Task details are updated in place

### Deletion
1. User provides task ID
2. System removes task from TaskList
3. Task is no longer accessible

## Storage Model

### In-Memory Storage
- Tasks stored in Python dictionary during application session
- No persistent storage (as required by constitution)
- Data lost when application terminates
- Efficient O(1) lookup by ID